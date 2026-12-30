#!/usr/bin/env python3
"""Explicit isolated DCC Buddy core bridge screening, never connects to a live host."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

PIN = "696e96494ecb779b6052f0dd4bf5e90dd6bf324b"
LICENSE_HASH = "b497f43f3f2affae408c4926dfcef62b5725e231a2976f2f24ee4aa3f2e152a7"


def probe(checkout):
    root = Path(checkout).resolve(strict=True)
    def git(*args):
        return subprocess.check_output(["git","-C",str(root),*args],text=True).strip()
    if git("rev-parse","HEAD") != PIN or git("status","--porcelain") or hashlib.sha256((root/"LICENSE").read_bytes()).hexdigest()!=LICENSE_HASH:
        raise ValueError("DCC core checkout pin, cleanliness or license hash mismatch")
    # Trusted source explicitly supplied; no install and no global gateway startup.
    sys.path.insert(0,str(root/"python"))
    import dcc_mcp_core
    from dcc_mcp_core.bridge import DccBridge
    import websockets
    from websockets.sync.client import connect
    if not Path(dcc_mcp_core.__file__).resolve().is_relative_to(root):
        raise ValueError("Unexpected module source")
    bridge=DccBridge(host="127.0.0.1",port=0,timeout=3,server_name="gbd-isolated-fixture")
    acknowledged=False
    try:
        bridge.connect(wait_for_dcc=False)
        with connect(bridge.endpoint,origin="https://fixture.invalid",open_timeout=3,close_timeout=1) as peer:
            peer.send(json.dumps({"type":"hello","client":"fixture-only","version":"0","instance_id":"fake","ready":True}))
            acknowledged=json.loads(peer.recv(timeout=3)).get("type")=="hello_ack"
    finally:
        bridge.disconnect()
    return {"commit":PIN,"license_sha256":LICENSE_HASH,"websockets":websockets.__version__,
            "unauthenticated_unrelated_origin_acknowledged":acknowledged,"admission":"held",
            "reason":"Peer authentication and origin gate not established; no live editor or binary package tested"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--trusted-checkout",type=Path,required=True)
    a=p.parse_args()
    try:
        print(json.dumps(probe(a.trusted_checkout),indent=2))
    except (ValueError,OSError,ImportError,subprocess.SubprocessError) as exc:
        p.error(str(exc))


if __name__=="__main__":
    main()
