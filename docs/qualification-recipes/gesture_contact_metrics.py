"""Manual receipt reducer. Strictly sampled results, not continuous collision proof."""
import json,math,sys
from gesture_contact import dynamics
def summarize(data,seats=None,floor_limit=10.,palm_limit=10.,seat_limit=10.):
    rows=data['samples'];joints=data['joints'];limbs=data['limbs']
    ids=set(seats or range(1,len(joints)+1))
    if not ids or not rows or not joints or not ids<=set(range(1,len(joints)+1)):raise ValueError('missing actors or samples')
    frame_count=len(joints[0])
    if frame_count<3 or any(len(a)!=frame_count for a in joints)or len(limbs)!=len(joints)or any(len(a)!=frame_count for a in limbs):raise ValueError('incomplete trajectory')
    if [r['frame']for r in rows]!=list(range(1,frame_count+1,3)):raise ValueError('incomplete 10Hz samples for 30Hz trajectory')
    def finite(x):
        if not isinstance(x,(float,int))or not math.isfinite(x):raise ValueError('nonfinite measurement')
        return x
    def contact(value,limit):
        n,g=value
        if not isinstance(n,int)or n<0:raise ValueError('invalid near vertex count')
        return n>0 and g is not None and 0<=finite(g)<=limit
    def count(x):
        if not isinstance(x,int)or x<0:raise ValueError('invalid overlap count')
        return x
    palms=[];feet=[];support=[];env=table=chairs=body=0
    for row in rows:
        if sorted(s['seat']for s in row['seats'])!=list(range(1,len(joints)+1)):raise ValueError('missing/duplicate actor')
        body+=count(row['body_pairs'])
        for s in row['seats']:
            if s['seat']not in ids:continue
            if not isinstance(s['rest_r'],bool):raise ValueError('invalid rest intent')
            for k in 'lr':
                if k=='l'or s['rest_r']:palms.append(contact(s['palm'][k],palm_limit))
                feet.append(finite(s['feet_mm'][k]))
            support.append(contact(s['seat_support'],seat_limit))
            env+=count(s['environment_pairs']);table+=count(s['table_pairs']);chairs+=count(s['chair_pairs'])
    velocities=[];footvel=[];length_drift=[]
    for i in ids:
        for k in ('hand_l','hand_r','foot_l','foot_r'):
            points=[tuple(finite(v)for v in p[k])for p in joints[i-1]]
            if any(len(p)!=3 for p in points):raise ValueError('expected 3D world positions')
            d=dynamics(points,30)
            (velocities if k.startswith('hand')else footvel).append(d)
        l=limbs[i-1];n=len(l[0])
        if n==0 or any(len(f)!=n for f in l):raise ValueError('missing segment length')
        length_drift.append(max(abs(finite(a)-finite(b))for f in l for a,b in zip(f,l[0])))
    return dict(actor_samples=len(support),rest_palms=[sum(palms),len(palms)],feet=[sum(0<=x<=floor_limit for x in feet),len(feet)],feet_range_mm=[min(feet),max(feet)],seat=[sum(support),len(support)],environment_pairs=env,table_pairs=table,chair_pairs=chairs,body_pairs_all_actors=body,peak_wrist_m_s=max(v[0]for v in velocities),peak_wrist_accel_m_s2=max(v[1]for v in velocities),peak_foot_m_s=max(v[0]for v in footvel),max_limb_length_variation_rig_units=max(length_drift))
def self_test():
    s=dict(seat=1,rest_r=True,palm={'l':[1,3],'r':[1,2]},feet_mm={'l':1,'r':1},seat_support=[2,1],environment_pairs=0,table_pairs=0,chair_pairs=0)
    d=dict(samples=[dict(frame=1,seats=[s],body_pairs=0)],joints=[[{k:[0,0,0]for k in ('hand_l','hand_r','foot_l','foot_r')}for _ in range(3)]],limbs=[[[1,2]for _ in range(3)]])
    assert summarize(d)['feet']==[2,2]
    s['feet_mm']['r']=-1;assert summarize(d)['feet']==[1,2]
    s['chair_pairs']=4;s['environment_pairs']=4;assert summarize(d)['environment_pairs']==4
    s['palm']['r']=[0,None];assert summarize(d)['rest_palms']==[1,2]
    s['feet_mm']['l']=float('nan')
    try:summarize(d);raise AssertionError('accepted NaN')
    except ValueError:pass
    s['feet_mm']['l']=1;d['samples'][0]['seats']=[]
    try:summarize(d);raise AssertionError('accepted missing actor')
    except ValueError:pass
    print('PASS valid, penetration, collision, missing surface, nonfinite, missing actor controls')
if __name__=='__main__':
    if len(sys.argv)==1 or sys.argv[1]=='--self-test':self_test()
    else:
        with open(sys.argv[1])as f:print(json.dumps(summarize(json.load(f)),indent=2))
