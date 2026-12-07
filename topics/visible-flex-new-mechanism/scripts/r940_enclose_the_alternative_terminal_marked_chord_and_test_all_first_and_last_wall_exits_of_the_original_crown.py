"""All-phase marked chords and a directed two-exit distance bound on the same initial crown."""
import json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import directed as d
q=d.q
SCALE=10**6
def square(t):return t*t
def lo(a):
    f=math.floor(float(a.lower())*SCALE)-1
    while not q(F(f,SCALE))<a:f-=1
    return f
def hi(a):
    f=math.ceil(float(a.upper())*SCALE)+1
    while not q(F(f,SCALE))>a:f+=1
    return f
def bound(a,b):return a.union(b)
def norm2(a,b):return d.nonnegative_root(square(a)+square(b))
def native_range(x,lo0,hi0):
    # The first integral decreases and the second increases with lambda
    # since the unscaled polar tangent is prescribed independently of lambda.
    a,z,*_=d.native(x,q(lo0));b,w,*_=d.native(x,q(hi0))
    return bound(a,b),bound(z,w)
def marks(a,b):
    A,Z=native_range(d.E,a,b);C,W=native_range(d.CUT,a,b)
    h=bound(q(a),q(b))*d.P;c=d.nonnegative_root(1-square(h))
    eta=c*C+h*W+q(d.L/2);m=(h*A,eta-h*Z,c*A);D,Q,P=m
    return m,[2*(Q+P),2*(Q-P),2*norm2(Q,D),2*norm2(P,D)]
def rank(a,b,base,span0):
    m,dist=marks(a,b);S=dist[0];rms=d.nonnegative_root(sum(square(v-w) for v,w in zip(m,base)))
    return dict(full=[str(t) for t in dist],far_chord=[lo(S),hi(S)],far_mark_lower=lo((S-span0)/2),
            diameter_gap_lower=lo((S-q(F(9978000001,10**9)))/2),equal_weight_rms=[lo(rms),hi(rms)],
            six_lower=[lo(dist[k]) for k in (3,0,2,2,1,3)],six_upper=[hi(dist[k]) for k in (3,0,2,2,1,3)])
def isqrt_array(w):
    z=np.floor(np.sqrt(w.astype(float))).astype(np.int64)
    z-=z*z>w;z+=(z+1)*(z+1)<=w
    assert np.all(z*z<=w) and np.all((z+1)*(z+1)>w)
    return z
def wall_boxes(step):
    obj=d.Longitude(F(261125,262144));period=q(d.LH+2*d.H)
    marks=[q(d.END-d.E),q(d.LH-(d.END-d.E))]
    corners=[];lv=[];reach=d.rr
    for j,le in enumerate(obj.lengths):
        start=sum(obj.lengths[:j],q(0));num=int(np.ceil(float(le.upper())/step))+1
        dx=le/q(2*num)
        for v in range(num):
            par=F(2*v+1,2*num);c,t=obj.loc(j,par);Q=d.inner(c,t)
            rad=bound(-dx,dx);cr=[x+rad for x in c];qr=[x+(1+d.R)*rad for x in Q]
            h=d.nonnegative_root(d.S**2-square(qr[0])-square(qr[1]-d.CZ))
            if not h.is_finite():raise ArithmeticError(('wall height interval',j,v,str(h)))
            l=start+le*q(par)+rad;D=[]
            for tag in marks:
                u=abs(l-tag)
                dl=max(0,min(lo(u),lo(period-u)));D.append(dl)
            corners.append([lo(cr[0]),max(0,lo(h)),lo(cr[1]),hi(cr[0]),hi(h),hi(cr[1])]);lv.append(D)
    corners=np.asarray(corners,dtype=np.int64);lv=np.asarray(lv,dtype=np.int64)
    wing=isqrt_array(lv*lv+corners[:,1:2]**2)
    mn=10**15;win=None;Bcorners=corners
    for i in range(0,len(corners),48):
        a=corners[i:i+48]
        div=np.maximum(0,np.maximum(a[:,None,:3]-Bcorners[None,:,3:],Bcorners[None,:,:3]-a[:,None,3:]))
        mid=isqrt_array(np.sum(div*div,axis=2))
        lower=wing[i:i+len(a),:1]+mid+wing[None,:,1]
        k=np.unravel_index(np.argmin(lower),lower.shape)
        if lower[k]<mn:mn=int(lower[k]);win=(int(i+k[0]),int(k[1]))
    raw_floor=min(F(mn,SCALE),d.LH-2*(d.END-d.E))
    result=q(raw_floor)*(1-q(F(2,10**18))/q(F(997,1000)))
    return dict(cells=len(corners),ordered_pairs=len(corners)**2,two_exit_lower=mn/SCALE,
                all_raw_lower=str(raw_floor),all_smoothed_lower=str(result.lower()),weakest_cells=win)

def main():
    o=Path('out');o.mkdir(exist_ok=True);lam=F(261125,262144)
    base,dist0=marks(lam,lam);span0=dist0[0]
    fixed={str(a):rank(a,a,base,span0) for a in (F(1,50),F(3,10),F(2,5),F(1,2),F(27,50),F(11,20),lam)}
    coverage={};boxes=[]
    for a,b in ((F(1,50),F(11,50)),(F(6,25),F(27,50)),(F(11,20),lam)):
        segs=[];n=128
        for k in range(n):
            l=a+(b-a)*k/n;h=a+(b-a)*(k+1)/n
            row=rank(l,h,base,span0);segs.append(row);boxes.append(dict(a=str(l),b=str(h),**row))
        coverage[f'{a}..{b}']=dict(far=[min(d['far_chord'][0] for d in segs),max(d['far_chord'][1] for d in segs)],
          minimum_material=min(d['far_mark_lower'] for d in segs),minimum_unmarked=min(d['diameter_gap_lower'] for d in segs),
          six_upper=np.max([d['six_upper'] for d in segs],axis=0).tolist())
    data=dict(millionth_unit=True,fixed=fixed,coverage=coverage)
    (o/'all-interval-prices.json').write_text(json.dumps(dict(**data,boxes=boxes),indent=2))
    print('TRUE_CROWN_ALTERNATE_MARK_PHASES',json.dumps(data),flush=True)
    for h in (.10,.04,.015):
        row=wall_boxes(h);print('RIGOROUS_CROWN_FIRST_LAST_EXIT',h,json.dumps(row),flush=True)
        (o/f'two-wall-exits-{h}.json').write_text(json.dumps(row,indent=2))
if __name__=='__main__':main()
