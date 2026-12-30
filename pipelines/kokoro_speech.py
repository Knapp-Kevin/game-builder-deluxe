#!/usr/bin/env python3
"""Isolated Kokoro NPC speech adapter; only local pinned model and voice files."""
import argparse
import array
import json
import os
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

if __package__:
    from .external_assets import REGISTRY, check_source, sha256, _output_path, _publish
else:
    from external_assets import REGISTRY, check_source, sha256, _output_path, _publish

# Run in the operator's external Python environment, not the orchestrator.
WORKER = """
import sys, wave
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import spacy
if not spacy.util.is_package('en_core_web_sm'):
    raise RuntimeError('Install the reviewed en_core_web_sm model first; automatic download refused')
import torch
from kokoro import KModel, KPipeline
torch.set_num_threads(2)
folder = Path(sys.argv[2])
model = KModel(repo_id='hexgrad/Kokoro-82M', config=str(folder/'config.json'),
               model=str(folder/'kokoro-v1_0.pth')).to('cpu').eval()
pipeline = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M', model=model, device='cpu')
text = Path(sys.argv[3]).read_text(encoding='utf-8')
with wave.open(sys.argv[4], 'wb') as out:
    out.setnchannels(1); out.setsampwidth(2); out.setframerate(24000)
    for result in pipeline(text, voice=str(folder/'voices/af_heart.pt')):
        if result.audio is not None:
            out.writeframes((result.audio.clamp(-1,1)*32767).to(torch.int16).numpy().astype('<i2').tobytes())
"""


def validate_wav(path):
    with wave.open(str(path), "rb") as audio:
        frames = audio.getnframes()
        if (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) != (1, 2, 24000):
            raise ValueError("Expected 24 kHz mono PCM16")
        if not 2400 <= frames <= 24000 * 120:
            raise ValueError("Unexpected speech duration")
        raw = audio.readframes(frames)
    if len(raw) != frames * 2:
        raise ValueError("Truncated WAV")
    samples = array.array("h", raw)
    if sys.byteorder != "little":
        samples.byteswap()
    peak = max(abs(x) for x in samples)
    if peak < 100:
        raise ValueError("Speech output silent")
    return {"frames": frames, "sample_rate": 24000, "duration_seconds": frames / 24000, "peak": peak}


def synthesize(source, runtime_python, model, text, output):
    entry = json.loads(REGISTRY.read_text())["kokoro"]
    source = check_source(source, entry)
    model = model.resolve(strict=True)
    for name, digest in entry["model"]["files"].items():
        if sha256(model / name) != digest:
            raise ValueError(f"Unrecognized model/voice artifact: {name}")
    text = text.resolve(strict=True)
    if not 1 <= text.stat().st_size <= 2048 or not text.read_text(encoding="utf-8").strip():
        raise ValueError("Expected short, nonempty UTF-8 dialogue")
    output = _output_path(output, ".wav")
    runtime_python = runtime_python.absolute()
    with tempfile.TemporaryDirectory(prefix="gbd-kokoro-") as work:
        target = Path(work) / "dialogue.wav"
        env = dict(os.environ, HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1",
                   CUDA_VISIBLE_DEVICES="", TOKENIZERS_PARALLELISM="false")
        subprocess.run([str(runtime_python), "-I", "-c", WORKER, str(source), str(model),
                        str(text), str(target)], cwd=work, env=env, timeout=180, check=True)
        info = validate_wav(target)
        _publish(target, output)
    return {"source": entry["commit"], "model_revision": entry["model"]["revision"],
            "sha256": sha256(output), **info}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "python", "model", "text", "output"):
        p.add_argument("--" + name, type=Path, required=True)
    a = p.parse_args()
    try:
        print(json.dumps(synthesize(a.source, a.python, a.model, a.text, a.output), indent=2))
    except (ValueError, OSError, subprocess.SubprocessError, wave.Error) as exc:
        p.exit(1, f"Speech adapter failed: {exc}\n")


if __name__ == "__main__":
    main()
