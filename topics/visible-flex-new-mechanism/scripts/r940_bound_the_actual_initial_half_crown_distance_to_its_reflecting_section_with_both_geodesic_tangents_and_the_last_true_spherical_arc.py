"""Certified intrinsic distances for two mirror pairs on the fixed completed crown."""
import json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import directed as d
import rangegate as rg
q=d.q
scale=rg.SCALE
r=q(F(997,1000))
R0=d.S+d.R

def box(x):
    return np.array([rg.lo(t) for t in x]+[rg.hi(t) for t in x],dtype=np.int64)
def root(x):return d.nonnegative_root(x)
def unit_ball(u):return d.bnd(-u,u)
def coords(a,b):
    return [a[0],b,a[1]]
def interval(t):return d.bnd(q(t[0]),q(t[1]))
def outer_join(Q,h):
    n=[Q[0]/d.S,h/d.S,(Q[1]-d.CZ)/d.S]
    x=[R0*n[0],R0*n[1],d.CZ+R0*n[2]]
    xabs=n[0].max(q(0)).min(q(1))
    # Endpoint lies on the positive-x half. Enclose asin monotonically at
    # separate endpoints so a tiny negative enclosure at x=0 is harmless.
    xx=d.bnd(max(q(0),xabs.lower()),min(q(1),xabs.upper()))
    a=R0*xx.asin();hh=root(1-n[0]**2)
    t=[-hh,n[0]*n[1]/hh,n[0]*n[2]/hh]
    return x,t,max(0,rg.lo(a))
def wall_and_rim(obj,step):
    rows=[];roof=[]
    for j,le in enumerate(obj.lengths[:8]):
        if j==0:continue
        start=sum(obj.lengths[:j],q(0))
        aa=F(1,2) if j==1 else F(0)
        cnt=math.ceil(float(le.upper())*float(1-aa)/step)+1
        for i in range(cnt):
            p=aa+(1-aa)*F(2*i+1,2*cnt)
            rad=le*q((1-aa)/(2*cnt));u=unit_ball(rad)
            c,t=obj.loc(j,p);Q=d.inner(c,t)
            uv=unit_ball((1+d.R)*rad)
            Q=[v+uv for v in Q]
            h=root(d.S**2-Q[0]**2-(Q[1]-d.CZ)**2)
            if not h>0:raise ArithmeticError(('vertical lip',j,i,h))
            rows.append((coords([v+u for v in c],h),[v+u for v in t],start+le*q(p)+u,h))
            roof.append(outer_join(Q,h))
    return rows,roof
def mid_targets(obj,step):
    tg=[]
    for j,p in [(1,F(1,2)),(7,F(1))]:
        c,t=obj.loc(j,p);Q=d.inner(c,t);h=root(d.S**2-(Q[1]-d.CZ)**2)
        sg=1 if t[0]<0 else -1
        n=math.ceil(float(h.upper())/step)
        for i in range(n):
            y=h*interval((F(i,n),F(i+1,n)));tg.append(([q(0),y,c[1]],[-q(1),q(0),q(0)],0))
        phi=(sg*(Q[1]-d.CZ)/d.S).acos();n=math.ceil(float((d.R*phi).upper())/step)
        for i in range(n):
            th=phi*interval((F(i,n),F(i+1,n)))
            tg.append(([q(0),h+d.R*th.sin(),Q[1]+sg*d.R*th.cos()],[-q(1),q(0),q(0)],0))
    return tg
def shifted(c,t,a):
    return [x+a*v for x,v in zip(c,t)]
def bboxdist(a,b):
    gap=np.maximum(0,np.maximum(a[:,None,:3]-b[None,:,3:],b[None,:,:3]-a[:,None,3:]))
    return rg.isqrt_array(np.sum(gap*gap,axis=2))
def price(a,b):
    steps=[F(0),F(1,4),F(1,2),F(3,4),F(1),F(5,4)]
    A=np.array([[box(shifted(x,t,q(v))) for x,t,h in a] for v in steps])
    B=np.array([[box(shifted(x,t,-q(v))) for x,t,h in b] for v in steps])
    left=np.array([v[2] for v in a]);right=np.array([v[2] for v in b]);minimum=10**15;bare=10**15;arg=None
    for i in range(0,len(a),40):
        n=min(40,len(a)-i);l=left[i:i+n,None]+right[None,:]
        chord=bboxdist(A[0,i:i+n],B[0])
        bare=min(bare,int(np.min(l+chord)));best=chord.copy()
        for ia,ea in enumerate(steps):
            for ib,eb in enumerate(steps):
                if ea+eb==0:continue
                # Valid only if the true intervening geodesic is at least ea+eb.
                ok=chord>=math.ceil((ea+eb)*scale)
                if not ok.any():continue
                correction=rg.lo(q(ea+eb)-q(ea**2+eb**2)/(2*r))
                value=correction+bboxdist(A[ia,i:i+n],B[ib])
                best=np.maximum(best,np.where(ok,value,0))
        v=l+best;k=np.unravel_index(np.argmin(v),v.shape)
        if v[k]<minimum:minimum=int(v[k]);arg=[int(i+k[0]),int(k[1])]
    return dict(bare_half=int(bare),tangent_half=minimum,weakest=arg)
def run(step):
    obj=d.Longitude(F(261125,262144));row,roof=wall_and_rim(obj,step);mid=mid_targets(obj,step)
    ans={}
    for off in [F(59,25),F(7,2)]:
        l=d.LH+off;arr=[]
        for C,t,s,y in row:
            dl=s-q(l);u=root(dl**2+y*y)
            if not u>0:raise ArithmeticError('polar endpoint tangent')
            A=[dl*t[0]/u,y/u,dl*t[1]/u]
            arr.append((C,A,rg.lo(u)))
        bywall=min(l-d.LH/2,d.LH+d.H-l)
        alt={'axis_wall_or_fan':price(arr,mid),'last_spherical_arc':price(arr,roof),'entirely_wall':float(bywall)}
        best=min([rg.lo(q(bywall))]+[alt[k]['tangent_half'] for k in ('axis_wall_or_fan','last_spherical_arc')])
        alt.update(raw_half_lower=best,complete_smoothed_lower=rg.lo(2*q(F(best,scale))*(1-d.eps/r)))
        ans[str(off)]=alt
    return dict(units=scale,step=step,cells=[len(row),len(roof),len(mid)],bounds=ans)
def main():
    o=Path('out');o.mkdir(exist_ok=True)
    for step in (.055,.025,.012):
        z=run(step);(o/f'mirror-half-crown-{step}.json').write_text(json.dumps(z,indent=2))
        print('TRUE_REFLECTED_CROWN_WITH_TANGENT_AND_SPHERE',json.dumps(z),flush=True)
if __name__=='__main__':main()
