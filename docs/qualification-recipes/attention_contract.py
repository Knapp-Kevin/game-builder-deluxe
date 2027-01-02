"""Engine-neutral, offline qualification recipe; not a production gaze runtime.

Inputs: current-time speaker, authored shared cue, and current paired-ray/reach
observations. The adapter supplies real evaluated geometry; never infer visibility
from seat layout alone. Keys are actor IDs or focal point IDs.
"""
from math import isfinite, sqrt

def choose_target(preferred, candidates, observations, previous=None):
    """Choose only currently visible/reachable targets, preferred first.
    Keep the previous fallback if still valid to avoid needless switching.
    Return None instead of falsely reporting a clear target.
    """
    def valid(k):
        r=observations.get(k,{})
        return r.get("left_clear") is True and r.get("right_clear") is True and r.get("reachable") is True
    if valid(preferred):return preferred,"preferred"
    if previous in candidates and valid(previous):return previous,"retained_fallback"
    for k in candidates:
        if valid(k):return k,"fallback"
    return None,"unresolved"

def smooth5(x):
    x=min(1.,max(0.,x));return x*x*x*(10+x*(-15+6*x))

def gesture_phase(progress, pulses):
    """Map a turn-local normalized time to a calibrated single lift/return path.
    Each pulse = (begin,end,peak_source_fraction); no extrapolation.
    Chosen fractions and timings need post-composition contact measurements.
    """
    if not isfinite(progress):raise ValueError("nonfinite progress")
    previous=0.
    for begin,end,peak in pulses:
        if not 0<=previous<=begin<end<=1 or not 0<peak<=.5:raise ValueError("bad pulse")
        previous=end
    for begin,end,peak in pulses:
        if begin<=progress<=end:
            u=(progress-begin)/(end-begin)
            return peak*smooth5(2*u if u<=.5 else 2-2*u)
    return 0.

def bounded_velocity(previous, desired, dt, max_speed, max_acceleration):
    """Euclidean angular-velocity vector in degrees/sec (or linear analog).
    Limit vector speed and delta; caller must integrate orientation consistently.
    Does not guarantee target convergence, no overshoot, or perceived naturalness.
    """
    if len(previous)!=3 or len(desired)!=3 or not all(isfinite(x) for x in (*previous,*desired,dt,max_speed,max_acceleration)):
        raise ValueError("invalid vector")
    if min(dt,max_speed,max_acceleration)<=0:raise ValueError("invalid limits")
    def norm(v):return sqrt(sum(x*x for x in v))
    def limit(v,m):
        n=norm(v)
        return [x*min(1.,m/max(n,1e-15)) for x in v]
    if norm(previous)>max_speed+1e-8:raise ValueError("previous exceeds speed bound")
    goal=limit(desired,max_speed)
    change=limit([b-a for a,b in zip(previous,goal)],max_acceleration*dt)
    return limit([a+b for a,b in zip(previous,change)],max_speed)

def self_test():
    ok={"left_clear":True,"right_clear":True,"reachable":True}
    blocked={**ok,"right_clear":False}
    assert choose_target("speaker",["hatch","table"],{"speaker":blocked,"hatch":ok,"table":ok})==("hatch","fallback")
    assert choose_target("speaker",["hatch","table"],{"speaker":ok,"table":ok},"table")==("speaker","preferred")
    assert choose_target("speaker",["hatch","table"],{"speaker":blocked,"hatch":ok,"table":ok},"table")==("table","retained_fallback")
    assert choose_target("speaker",["hatch"],{"speaker":blocked,"hatch":blocked})==(None,"unresolved")
    v=bounded_velocity([0,0,0],[1000,0,0],1/30,85,300)
    assert abs(v[0]-10)<1e-9
    v=bounded_velocity([85,0,0],[-85,0,0],1/30,85,300)
    assert abs(v[0]-75)<1e-9
    v=bounded_velocity([85,0,0],[0,85,0],1/30,85,300)
    assert sqrt(sum((a-b)**2 for a,b in zip(v,[85,0,0])))<=10.00000001
    p=[(.1,.5,.4),(.55,.9,.25)]
    assert gesture_phase(0,p)==0 and abs(gesture_phase(.3,p)-.4)<1e-8 and gesture_phase(.53,p)==0
    assert abs(gesture_phase(.725,p)-.25)<1e-8 and gesture_phase(1,p)==0
    try:gesture_phase(.5,[(0,.7,.5),(.6,.9,.3)])
    except ValueError:pass
    else:raise AssertionError("overlap accepted")
if __name__=="__main__":
    self_test();print("SELF_TEST PASS")
