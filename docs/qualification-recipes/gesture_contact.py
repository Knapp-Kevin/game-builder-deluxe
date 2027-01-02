"""Pure Python qualification primitive: bounded pulse schedule and two-link reach.
Coordinates are meters, time seconds. No engine or model dependencies.
"""
import math
def smooth5(x):
    x=max(0.,min(1.,x));return x*x*x*(10+x*(-15+6*x))
def phase(t,pulses):
    return sum(amp*smooth5(2*min((t-a)/(b-a),(b-t)/(b-a))) for a,b,amp in pulses if a<=t<=b)
def lerp_path(path,p):
    pos=max(0.,min(1.,p))* (len(path)-1);i=min(int(pos),len(path)-2);f=pos-i
    return tuple(a+(b-a)*f for a,b in zip(path[i],path[i+1]))
def dynamics(points,fps):
    velocities=[tuple((b-a)*fps for a,b in zip(x,y)) for x,y in zip(points,points[1:])]
    return (
       max((math.sqrt(sum(x*x for x in v))for v in velocities),default=0),
       max((math.sqrt(sum(((b-a)*fps)**2 for a,b in zip(x,y)))for x,y in zip(velocities,velocities[1:])),default=0))
def choose_pulses(path,start,stop,fps=30,velocity=.36,acceleration=6.,beats=1,peak=.85,offset=0.):
    if len(path)<2 or any(len(p)!=3 or any(not math.isfinite(v) for v in p) for p in path):
        raise ValueError("expected finite sampled 3D path")
    if not all(math.isfinite(x) for x in (start,stop,fps,velocity,acceleration,peak,offset)) or stop<start or fps<=0 or velocity<=0 or acceleration<=0 or not 0<=peak<=1 or offset<0 or not isinstance(beats,int) or beats<1:
        raise ValueError("invalid timing or speed constraints")
    # path describes rest->peak of full pose chain. Search amplitude; never
    # compress a pulse past its speed budget merely to fill a short utterance.
    start+=.04+offset;stop-=.04
    if stop-start<.18:return []
    for n in range(beats,0,-1):
        for pct in range(round(100*peak),24,-5):
            width=(stop-start)/n
            pulses=[(start+j*width,start+(j+1)*width,pct/100)for j in range(n)]
            pts=[lerp_path(path,phase(k/fps,pulses))for k in range(math.floor(start*fps)-2,math.ceil(stop*fps)+3)]
            v,a=dynamics(pts,fps)
            if v<=velocity and a<=acceleration:return pulses
    return []
def reach_law(a,b,d,eps=1e-7):
    if not all(math.isfinite(v)for v in (a,b,d,eps)) or min(a,b)<=eps or d<0 or eps<=0:raise ValueError("invalid limb length or distance")
    lo=abs(a-b)+eps;hi=a+b-eps
    if lo>hi:raise ValueError("degenerate limb")
    clamped=min(hi,max(lo,d));along=(a*a-b*b+clamped*clamped)/(2*clamped)
    return clamped,along,math.sqrt(max(0,a*a-along*along)),abs(clamped-d)
if __name__=='__main__':
    p=[(i/100*.30,0.,0.)for i in range(101)]
    for duration in (.05,.3,.9,1.7,3.0):
        ps=choose_pulses(p,0,duration,beats=2)
        pts=[lerp_path(p,phase(i/30,ps))for i in range(-2,math.ceil(duration*30)+3)]
        v,a=dynamics(pts,30);assert v<=.36+1e-8 and a<=6+1e-8
        assert phase(0,ps)==phase(duration,ps)==0
    assert not choose_pulses(p,0,.05)
    slow=choose_pulses(p,0,2,velocity=.2,beats=2)
    fast=choose_pulses(p,0,2,velocity=.6,beats=2)
    assert len(slow)<len(fast) and max(a for _,_,a in slow)<max(a for _,_,a in fast)
    for bad in ([p[0]],[(float('nan'),0,0),p[1]]):
        try:choose_pulses(bad,0,2);raise AssertionError("accepted malformed path")
        except ValueError:pass
    d,x,h,res=reach_law(.3,.4,.5);assert abs(x*x+h*h-.09)<1e-9 and res<1e-8
    assert reach_law(.3,.4,.9)[3]>.19
    try:reach_law(.3,.4,-1);raise AssertionError("accepted negative distance")
    except ValueError:pass
    print("PASS pulse limits, variable speed budgets, short-turn suppression, endpoints, two-link reach, unreachable and malformed targets")
