"""Research-only context envelope; adapter supplies target-specific calibrated controls.

Input phones from the actual rendered PCM's alignment, not predicted text durations.
Times are seconds on one audio clock. Does not perform phonetic alignment or rigging.
"""
from bisect import bisect_right
from math import isfinite

def smooth5(x):
    x=max(0.,min(1.,x));return x*x*x*(10+x*(-15+6*x))

def control_at(t, segments, controls, classify, duration, release=None, release_s=.14):
    """Evaluate piecewise neighboring visemes and bounded release.

    No mouth anticipation before the turn, no queued mouth motion after release.
    Controls must be calibrated to the particular renderer/rig and geometry.
    """
    if release is None:release=duration
    rest=list(controls["REST"])
    if not segments or not (0<=release<=duration) or release_s<=0:
        raise ValueError("invalid duration or empty alignment")
    if t<0 or t>=release+release_s:return rest,"REST"
    def raw(x):
        if not 0<=x<duration:return rest,"REST"
        idx=min(len(segments)-1,bisect_right([s["end"]for s in segments],x))
        cl=classify(segments[idx]["phone"]);v=list(controls[cl])
        for j in (idx-1,idx):
            if not 0<=j<len(segments)-1:continue
            a,b=segments[j:j+2];ca,cb=classify(a["phone"]),classify(b["phone"]);at=a["end"]
            pre=min(.075 if cb in ("OO","OH")else .052,.43*(at-a["start"]))
            post=min(.035 if cb=="MBP"else .052,.43*(b["end"]-b["start"]))
            if at-pre<=x<=at+post and pre+post>0:
                u=smooth5((x-at+pre)/(pre+post))
                v=[aa*(1-u)+bb*u for aa,bb in zip(controls[ca],controls[cb],strict=True)]
        return v,cl
    if t>=release:
        v,_=raw(max(0,release-1e-6));u=smooth5((t-release)/release_s)
        return [a*(1-u)+b*u for a,b in zip(v,rest,strict=True)],"RELEASE"
    return raw(t)

def self_test():
    s=[{"start":0.,"end":.2,"phone":"AA"},{"start":.2,"end":.4,"phone":"MBP"}]
    c={"AA":[10.],"MBP":[0.],"REST":[0.]}
    f=lambda t,release=None:control_at(t,s,c,str,.4,release)
    assert f(-.1)==([0.],"REST") and f(.1)[0]==[10.] and f(.3)[0]==[0.]
    assert 0<f(.19)[0][0]<10 and f(.15,.12)[1]=="RELEASE"
    assert f(.27,.12)==([0.],"REST")
if __name__=="__main__":
    self_test();print("SELF_TEST PASS")
