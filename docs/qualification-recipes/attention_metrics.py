"""Engine-independent sampled attention-receipt acceptance diagnostics.

The input must come from actual evaluated geometry, not commands or joint
orientation alone. Separate intended target from selected fallback target.
No assertion of human perceived eye contact or naturalness is made.
"""
from math import isfinite
from collections import Counter

def aligned(observation, angle_limit):
    e=observation.get("error_deg")
    return (observation.get("visible") is True and isinstance(e,dict)
            and set(e)=={"L","R"} and all(isinstance(v,(int,float)) and isfinite(v) and 0<=v<=angle_limit for v in e.values()))

def reduce_attention(samples, angle_limit=5., shared_limit=8., blink_limit=.10, settle_s=.45, shared_prefix="shared_"):
    if not samples or not 0<angle_limit<=180 or not 0<shared_limit<=180:
        raise ValueError("missing/invalid samples or angle limits")
    expected=None;previous=-1;open_count=0;direct_count=0;direct_hit=0;selected_count=0;selected_hit=0;selected_visible=0;settled_count=0;settled_hit=0;shared={};no_selection=0
    for sample in samples:
        if sample["frame"]<=previous:raise ValueError("duplicate/unordered sample")
        previous=sample["frame"];ids=[r["seat"]for r in sample["seats"]]
        if not ids or len(set(ids))!=len(ids):raise ValueError("empty/duplicate actors")
        if expected is None:expected=set(ids)
        if set(ids)!=expected:raise ValueError("missing actor sample")
        common=Counter()
        present=set()
        for r in sample["seats"]:
            target=r.get("intended")
            if isinstance(target,str)and target.startswith(shared_prefix):present.add(target)
            no_selection+=r.get("selected")is None
            blink=r.get("blink")
            if not isinstance(blink,(int,float)) or not isfinite(blink) or not 0<=blink<=1.00001:raise ValueError("missing or invalid blink")
            if blink>=blink_limit:continue
            open_count+=1
            sel=r["selected_metrics"];direct=r["direct"]
            selected_count+=1
            selected_visible+=sel.get("visible")is True
            selected_hit+=aligned(sel,angle_limit)
            age=r.get("target_age_s")
            if age is not None and age>=settle_s:
                settled_count+=1;settled_hit+=aligned(sel,angle_limit)
            if sample.get("active") and r["seat"]!=sample["active"] and isinstance(target,str) and target.startswith("seat_"):
                direct_count+=1;direct_hit+=aligned(direct,angle_limit)
            if target in present and aligned(direct,shared_limit):common[target]+=1
        for target in present:
            shared.setdefault(target,[]).append({"frame":sample["frame"],"aligned_actors":common[target]})
    return {"open_eyes":open_count,"direct_listener_cases":direct_count,"direct_aligned":direct_hit,
            "selected_cases":selected_count,"selected_visible":selected_visible,"selected_aligned":selected_hit,
            "settled_cases":settled_count,"settled_aligned":settled_hit,"unresolved_seat_samples":no_selection,
            "shared":{k:{"samples":len(v),"max_simultaneous":max(x["aligned_actors"]for x in v),"trace":v}for k,v in shared.items()},
            "scope":"sampled paired-ray and actual iris-axis proxies; not visual or live acceptance"}

def self_test():
    from copy import deepcopy
    good={"visible":True,"error_deg":{"L":1.,"R":2.}}
    r={"seat":1,"intended":"shared_x","selected":"shared_x","target_age_s":.5,"blink":0.,"direct":good,"selected_metrics":good}
    b={**r,"seat":2};s={"frame":1,"active":0,"seats":[r,b]}
    assert reduce_attention([s])["shared"]["shared_x"]["max_simultaneous"]==2
    x=deepcopy(s);x["seats"][1]["direct"]={"visible":False,"error_deg":{"L":1.,"R":2.}}
    assert reduce_attention([x])["shared"]["shared_x"]["max_simultaneous"]==1
    x=deepcopy(s);x["seats"][1]["blink"]=.95
    assert reduce_attention([x])["open_eyes"]==1
    assert not aligned({"visible":True,"error_deg":{"L":1.}},5)
    assert not aligned({"visible":True,"error_deg":{"L":1.,"R":float("nan")}},5)
    try:reduce_attention([s,{"frame":2,"seats":[r]}])
    except ValueError:pass
    else:raise AssertionError("missing actor accepted")
if __name__=="__main__":
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("receipt",nargs="?",type=Path);p.add_argument("--self-test",action="store_true");a=p.parse_args()
    if a.self_test:self_test();print("SELF_TEST PASS")
    if a.receipt:print(json.dumps(reduce_attention(json.loads(a.receipt.read_text())["samples"]),indent=2))
