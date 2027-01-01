"""Research-only sampled contact acceptance reducer; no engine/runtime dependency.

The adapter must measure evaluated, deformed world-space geometry after ALL animation
layers, not skeleton joint heights. Input records are independent sample instants.
An accepted point must be close AND nonpenetrating; a nearest vertex is not full-hand
collision clearance. Test all furniture and relevant garment layers separately.
"""
from collections import defaultdict
from math import isfinite

def evaluate(samples, tolerance_mm=10.0):
    """Each sample: {frame, seats:[{seat, palm:{l/r:[near_count,min_gap_mm]},
    rest:{l/r:bool}, environment_pairs, seat_support:[near_count,min_gap_mm],
    feet_mm:{l/r:float}}], body_pairs:int}. Missing evidence fails closed.
    Pair counts are observed intersecting triangle pairs, not unique vertices.
    """
    if not samples or not 0 < tolerance_mm <= 10:
        raise ValueError("samples and bounded tolerance required")
    per_seat=defaultdict(lambda:{"rest":0,"near":0,"nonpenetrating":0,"pass":0})
    env=0;body=0;seats_seen=None;previous=-1;support_fail=0;foot_fail=0
    for sample in samples:
        if sample["frame"]<=previous:raise ValueError("unordered or duplicate frame")
        previous=sample["frame"];ids=[s["seat"]for s in sample["seats"]]
        if not ids or len(set(ids))!=len(ids):raise ValueError("empty/duplicate seat")
        if seats_seen is None:seats_seen=set(ids)
        if set(ids)!=seats_seen:raise ValueError("missing seat")
        body+=sample["body_pairs"]
        if sample["body_pairs"]<0:raise ValueError("invalid triangle-pair count")
        for s in sample["seats"]:
            if s["environment_pairs"]<0:raise ValueError("invalid triangle-pair count")
            env+=s["environment_pairs"]
            near,gap=s["seat_support"]
            support_fail+=int(not (near>0 and gap is not None and isfinite(gap) and 0<=gap<=tolerance_mm))
            foot_fail+=sum(not (v is not None and isfinite(v) and 0<=v<=tolerance_mm)for v in (s["feet_mm"][k] for k in ("l","r")))
            for k in ("l","r"):
                if not s["rest"][k]:continue
                r=per_seat[s["seat"]];r["rest"]+=1
                near,gap=s["palm"][k]
                close=near>0
                safe=gap is not None and isfinite(gap) and 0<=gap<=tolerance_mm
                r["near"]+=int(close);r["nonpenetrating"]+=int(safe);r["pass"]+=int(close and safe)
    total=sum(s["rest"]for s in per_seat.values());passing=sum(s["pass"]for s in per_seat.values())
    return {"sample_instants":len(samples),"per_seat":dict(per_seat),"resting_hands":total,
            "resting_hands_pass":passing,"environment_pairs":env,"body_pairs":body,
            "seat_support_failures":support_fail,"sole_clearance_failures":foot_fail,
            "pass":total>0 and set(per_seat)==seats_seen and passing==total and not(env or body or support_fail or foot_fail),
            "scope":"sampled geometric proxies only; no continuous collision, pressure or cloth acceptance"}

def self_test():
    from copy import deepcopy
    s={"frame":1,"body_pairs":0,"seats":[{"seat":1,"environment_pairs":0,"rest":{"l":True,"r":True},"palm":{"l":[1,1.0],"r":[1,2.0]},"seat_support":[3,1.5],"feet_mm":{"l":1.0,"r":1.0}}]}
    assert evaluate([s])["pass"]
    for gap in (-.01,10.01,None):
        x=deepcopy(s);x["seats"][0]["palm"]["l"][1]=gap
        assert not evaluate([x])["pass"]
    x=deepcopy(s);x["seats"][0]["environment_pairs"]=1
    assert not evaluate([x])["pass"]
    try:evaluate([s,s])
    except ValueError:pass
    else:raise AssertionError("duplicate sample accepted")
if __name__=="__main__":
    import argparse,json,sys
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("receipt",nargs="?",type=Path);p.add_argument("--self-test",action="store_true");a=p.parse_args()
    if a.self_test:self_test();print("SELF_TEST PASS")
    if a.receipt:
        result=evaluate(json.loads(a.receipt.read_text())["samples"]);print(json.dumps(result,indent=2));sys.exit(0 if result["pass"]else 1)
