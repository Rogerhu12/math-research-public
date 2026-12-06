"""Certify positive exact duration solutions and the authentic positions of the ten newly constructed mirror meridians between the ruled rim and the separate positive hemisphere."""
import json
import sys
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
from flint import arb,arb_mat,ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band
Q=band.Q
K=1/Q(.997);W=Q(.15);S=Q(2);alpha=Q(.54);R=S*alpha.sin();ramp=Q(.008)
def vec(a):return [a.cos(),a.sin()]
def zero():return [Q(0),Q(0)]
def vecsum(v,w):return [v[i]+w[i] for i in (0,1)]
def mul(k,v):return [k*x for x in v]
def primitive(x):return x**4*(Q(2.5)-3*x+x*x)
def trueframe(lam,p):
    d=band.data(lam,lam)
    if p==0:
        return [d['ax']+W*d['co'],Q(1.015)+d['lam']*d['CA']+W*d['si']],(d['si']/d['co']).atan()
    d=d.copy();d['start']=d['start'].copy()
    v=Q(.3)*Q(.85);p=Q(.004)/Q(.3)/d['lam'];b=(1-p*p).sqrt();sh=v.sinh()
    by=(b*(b*sh).asinh()+p*(p*sh/(1+(b*sh)**2).sqrt()).atan())/Q(.3)
    by+=Q(.02)*band.box((1-(d['qm']/d['lam'])**2).sqrt(),(1-(d['qs']/d['lam'])**2).sqrt())+(d['y']-Q(.87))*(1-(d['qs']/d['lam'])**2).sqrt()
    d['start'][1]=by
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
    out=vecsum(vecsum(v1,v2),v3)
    if a>=0 and b>=0:mini=Q(0)
    if a<=0 and b<=0:mini=out[1].lower()
    return length+width,out,mini
def test(w,L):
    lam=F(str(w['lam']));p=w['plane'];pos,g=trueframe(lam,p)
    a0,b0=map(Q,w['angles']);a=[g,a0,(a0+b0)/2,b0,alpha-arb.pi()/2+ramp/(2*S)]
    c=Q(w['center'])+S*alpha.cos();target=[L,c-pos[0],R-pos[1]]
    assert all(abs(v)<arb.pi()/2 for v in a)
    turns=[curve(x,y) for x,y in zip(a,a[1:])]
    tail=panels(lambda v:a[-1]-ramp/S*primitive(v),ramp,32)
    turns.append((ramp,tail,tail[1].lower()))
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
    return dict(plane=p,lam=float(lam),piv=piv,min_dwell=lo,all_dwell_positive=all(t>0 for t in d),duration=[str(t) for t in d],radial_lower=str(minimum),radial_upper=str(maximum),positive_radial=bool(minimum>Q(.991)),end_x=str(ax),end_rad=str(rad),min_heading_cos=str(min([t.cos().lower() for t in a])),heads=[str(t) for t in a])
def width_obstruction(out):
    out.mkdir(exist_ok=True);ctx.prec=144
    r=Q(F(9879,10000));D=Q(F(9941,1000))
    old,g=trueframe(F(1),1);moving,b=trueframe(F(1,5),1)
    enter=-r*g.sin()
    assert old[0]+enter>Q(4.34) and g<0 and b<0 and moving[1]-Q(2.62)>r*(arb.pi()+b)
    assert ((Q(4.34)**2+Q(4.4)**2).sqrt()+Q(1.15))**2+Q(.2)**2>(D-Q(2.62))**2
    # Initial and terminal tangents, endpoint ordinates and the receiver apply before any meridian optimization.
    safety=r*(1-g.sin()-g.cos()+g)
    origin=F(9879,10000);top=F(262,100)
    stack=[(origin,top,0)];passed=[];left=[];calls=0
    def f(x):
        return 2*r*(1-(1-(x/(2*r))**2).sqrt())
    while stack:
        lo,hi,depth=stack.pop();calls+=1;R=band.interval(lo,hi)
        c=((( (D-R)**2-Q(.2)**2).sqrt()-Q(1.15))**2-Q(4.4)**2).sqrt()
        X=c-old[0];U=X-enter
        if U<0:passed.append([str(lo),str(hi),'insufficient-x']);continue
        # Keep max(0,U) since negative width is already impossible.
        u=U.upper()
        if u>0 and u<4*r:
            A=R-r+f(u/2)
            if u<2*r:A=min(A.upper(),f(u).upper())
            late=moving[1]-R+r*(arb.pi()+b-b.cos()-1)
            early=X+old[1]-R+2*A-safety
            if late>Q(1.003)*early and late-early>Q(.02):
                e=int(float(early.upper())*1e6)+1;l=int(float(late.lower())*1e6)-1
                assert early<Q(F(e,10**6)) and late>Q(F(l,10**6))
                passed.append([str(lo),str(hi),'gap',e,l]);continue
        if depth>=25:left.append([str(lo),str(hi)]);continue
        mid=(lo+hi)/2;stack.extend([(lo,mid,depth+1),(mid,hi,depth+1)])
    rep=dict(calls=calls,certified=len(passed),remaining=left,old_xy=[str(z) for z in old],late_xy=[str(z) for z in moving],
             old_angle=str(g),late_angle=str(b),receiver_diameter_budget='9.941',necessary_radius='.9879',candidate_R_max='2.62',
             length_ratio='>1.003',absolute_gap='>.02')
    print('ALL_ROUND_CORE_RADII',json.dumps(rep),flush=True)
    (out/'exact-side-geodesic-radius-partition.json').write_text(json.dumps(passed)+'\n')
    (out/'all-round-core-radius-obstruction.json').write_text(json.dumps(rep)+'\n')

def main(cfg,out):
    out.mkdir(exist_ok=True);ctx.prec=144
    width_obstruction(out)
    rows=[test(w,Q(w['length'])) for w in cfg['witnesses']]
    for r in rows:
        print('DIRECTED_MIRROR_WITNESS',json.dumps({k:v for k,v in r.items() if k not in ('heads','duration')}),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(rows=rows,spherical_radius='2',polar_angle='.54',turn_radius='.997',material_lengths=[7.24,5.72]))+'\n')
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
