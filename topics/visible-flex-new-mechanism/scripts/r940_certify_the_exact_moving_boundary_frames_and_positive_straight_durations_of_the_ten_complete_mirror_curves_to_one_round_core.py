"""Certify positive exact duration solutions and the authentic positions of the ten retained mirror meridians between the ruled rim and the separate positive hemisphere."""
import json
import sys
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
from flint import arb,arb_mat,ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band
Q=band.Q
K=1/Q(.997);W=Q(.15);R=Q(1.05);ramp=Q(.008)
def vec(a):return [a.cos(),a.sin()]
def zero():return [Q(0),Q(0)]
def vecsum(v,w):return [v[i]+w[i] for i in (0,1)]
def mul(k,v):return [k*x for x in v]
def primitive(x):return x**4*(Q(2.5)-3*x+x*x)
def trueframe(lam,p):
    d=band.data(lam,lam)
    if p==0:
        return [d['ax']+W*d['co'],Q(1.015)+d['lam']*d['CA']+W*d['si']],(d['si']/d['co']).atan()
    x,n,_=band.state(d,2,Q(1),W,12)
    return [x[0],x[1]],(-n[0]/n[1]).atan()
def panels(fun,width,num):
    v=zero();envelopes=[]
    for j in range(num):
        u=band.interval(F(j,num),F(j+1,num));p=mul(width/num,vec(fun(u)))
        v=vecsum(v,p)
    return v
def curve(a,b):
    delta=b-a
    if delta==0:return Q(0),zero(),Q(0)
    assert delta>0 or delta<0
    sign=1 if delta>0 else -1;k=sign*K
    length=abs(delta)/K;width=ramp if length>ramp else length
    assert length>ramp or length<ramp
    cruise=length-width
    lim=a+k*width/2;end=b-k*width/2
    v1=panels(lambda u:a+k*width*primitive(u),width,32)
    v3=panels(lambda u:end+k*width*(u-primitive(u)),width,32)
    v2=[(end.sin()-lim.sin())/k,(lim.cos()-end.cos())/k]
    # For a monotone heading a..b in (-pi/2,pi/2), the only interior minimum
    # of the radial coordinate is at the crossing from negative to positive.
    mini=min(Q(0),v1[1].lower(),(v1[1]+v2[1]).lower(),(v1[1]+v2[1]+v3[1]).lower())-width
    if sign==1 and not (lim>0 or end<0):
        mini=min(mini,(v1[1]+(lim.cos()-1)/k).lower())
    return length+width,vecsum(vecsum(v1,v2),v3),mini
def test(w,L):
    lam=F(str(w['lam']));p=w['plane'];pos,g=trueframe(lam,p)
    a=[g]+list(map(Q,w['head'][1:-1]))+[ramp/(2*R)]
    c=Q(w['center']);target=[L,c-pos[0],R-pos[1]]
    assert all(abs(v)<arb.pi()/2 for v in a)
    turns=[curve(x,y) for x,y in zip(a,a[1:])]
    tail=panels(lambda v:a[-1]-ramp/R*primitive(v),ramp,32)
    turns.append((ramp,tail,Q(0)))
    for dt,v,m in turns:
        target=[target[0]-dt,target[1]-v[0],target[2]-v[1]]
    V=[[Q(1),*vec(x)] for x in a]
    cand=[]
    for piv in combinations(range(5),3):
        A=arb_mat([[V[i][j] for i in piv] for j in range(3)])
        other=[k for k in range(5) if k not in piv]
        rem=[target[j]-sum((Q(w['duration'][k])*V[k][j] for k in other),Q(0)) for j in range(3)]
        if not (A.det()>0 or A.det()<0):continue
        z=A.solve(arb_mat([[y] for y in rem]));d=list(map(Q,w['duration']))
        for j,k in enumerate(piv):d[k]=z[j,0]
        lo=min(float(t.lower()) for t in d)
        cand.append((lo,piv,d))
    lo,piv,d=max(cand,key=lambda q:q[0])
    rad=pos[1];minimum=rad.lower();ax=pos[0];maximum=rad.upper()
    for k,((dt,v,mi),du) in enumerate(zip(turns,d)):
        ax+=du*a[k].cos();rad+=du*a[k].sin();minimum=min(minimum,rad.lower());maximum=max(maximum,rad.upper())
        minimum=min(minimum,(rad+mi).lower());maximum=max(maximum,(rad+dt).upper());ax+=v[0];rad+=v[1]
    return dict(plane=p,lam=float(lam),piv=piv,min_dwell=lo,all_dwell_positive=all(t>0 for t in d),duration=[str(t) for t in d],radial_lower=str(minimum),radial_upper=str(maximum),positive_radial=bool(minimum>0),end_x=str(ax),end_rad=str(rad),min_heading_cos=str(min([t.cos().lower() for t in a])),heads=[str(t) for t in a])
def main(cfg,out):
    out.mkdir(exist_ok=True);ctx.prec=144
    import os
    src=json.loads((Path(os.environ['RUNNER_TEMP'])/'registered'/'five-anchor-turns-and-dwells.json').read_text())
    rows=[test(w,Q(src['shared_lengths'][w['plane']])) for w in src['witnesses']]
    for r in rows:
        print('DIRECTED_MIRROR_WITNESS',json.dumps({k:v for k,v in r.items() if k not in ('heads','duration')}),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(rows=rows,radius='1.05',turn_radius='.997',material_lengths=src['shared_lengths']))+'\n')
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
