"""Research-only, dependency-free offline dialogue acceptance helper.

No device playback, voice synthesis, engine binding or runtime activation.
Receipts must use one exclusive generation ID per turn and one sample clock.
"""
from dataclasses import dataclass
import math
import wave
from array import array
from pathlib import Path
import sys
@dataclass
class GenerationGate:
    active: int | None = None
    high: int = 0
    def start(self, generation: int) -> bool:
        if generation <= self.high or self.active is not None:
            return False
        self.high, self.active = generation, generation
        return True
    def accepts(self, generation: int) -> bool:
        return self.active == generation
    def finish(self, generation: int) -> bool:
        if not self.accepts(generation):
            return False
        self.active = None
        return True
    cancel = finish

def verify_wav(timeline: dict, path: Path, tail_limit_ms: float = 10.0) -> dict:
    """Check real signed 16-bit mono PCM against nonoverlapping half-open sample ranges."""
    with wave.open(str(path), "rb") as wav:
        if (wav.getnchannels(), wav.getsampwidth(), wav.getframerate()) != (1, 2, timeline["sample_rate"]):
            raise ValueError("expected native mono PCM16 at declared sample rate")
        pcm = array("h", wav.readframes(wav.getnframes()))
    if sys.byteorder != "little":
        pcm.byteswap()
    rate = timeline["sample_rate"]
    last = 0
    quiet_nonzero = 0
    tails = []
    gate = GenerationGate()
    for turn in timeline["turns"]:
        a, b, g = (turn[k] for k in ("start_sample", "end_sample", "generation"))
        if not (last <= a < b <= len(pcm)) or not gate.start(g):
            raise ValueError("overlapping, invalid or stale turn")
        quiet_nonzero += sum(x != 0 for x in pcm[last:a])
        if not any(pcm[a:b]):
            raise ValueError("empty/silent turn")
        cancel = turn.get("cancel_sample")
        if cancel is not None:
            if not a <= cancel < b:
                raise ValueError("cancel outside turn")
            tail = max((i + 1 for i,v in enumerate(pcm[cancel:b]) if v), default=0)
            tails.append(tail * 1000 / rate)
            if not gate.cancel(g) or gate.accepts(g):
                raise ValueError("stale generation accepted after cancel")
        elif not gate.finish(g):
            raise ValueError("finish rejected")
        last = b
    quiet_nonzero += sum(x != 0 for x in pcm[last:])
    return {"turns": len(timeline["turns"]), "sample_count": len(pcm),
            "quiet_nonzero_samples": quiet_nonzero, "cancel_tail_ms": tails,
            "pass": quiet_nonzero == 0 and all(x <= tail_limit_ms for x in tails),
            "scope": "offline PCM and declared ownership, not device or streaming latency"}

def self_test():
    gate = GenerationGate()
    assert gate.start(1) and not gate.start(2) and gate.accepts(1)
    assert gate.cancel(1) and not gate.accepts(1) and not gate.start(1)
    assert gate.start(2) and not gate.finish(1) and gate.accepts(2)
    assert gate.finish(2) and not gate.accepts(2)
    # Negative fixture: contaminated silent gap and overlap must not pass.
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "test.wav"
        with wave.open(str(p), "wb") as w:
            w.setparams((1,2,1000,8,"NONE","not compressed"))
            w.writeframes(b"\x01\x00"*8)
        t = {"sample_rate":1000,"turns":[{"generation":1,"start_sample":2,"end_sample":6}]}
        assert not verify_wav(t,p)["pass"]
        t["turns"].append({"generation":2,"start_sample":5,"end_sample":8})
        try: verify_wav(t,p)
        except ValueError: pass
        else: raise AssertionError("overlap accepted")

if __name__ == "__main__":
    import argparse, json
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("timeline",nargs="?",type=Path)
    a.add_argument("wav",nargs="?",type=Path)
    a.add_argument("--self-test",action="store_true")
    args=a.parse_args()
    if args.self_test:
        self_test();print("SELF_TEST PASS")
    if args.timeline and args.wav:
        r=verify_wav(json.loads(args.timeline.read_text()),args.wav);print(json.dumps(r,indent=2));sys.exit(0 if r["pass"] else 1)
