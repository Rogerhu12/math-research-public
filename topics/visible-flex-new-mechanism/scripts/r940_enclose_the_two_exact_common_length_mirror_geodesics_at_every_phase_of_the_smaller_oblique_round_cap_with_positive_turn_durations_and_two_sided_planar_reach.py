"""Directed continuum verification for a fixed pair of continuously varying multiple-turn profiles and core poses.

Use exact positive durations solving the original three endpoint equations, glued on overlapping feasible parameter neighborhoods.
"""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from flint import arb,arb_mat,ctx
import r940_enclose_the_periodic_rectifying_strip_against_its_other_half_rims_both_mirrors_and_both_ordered_receiver_balls_throughout_the_motion as band
Q=band.Q
K=1/Q(.997);r=Q(.991);S=Q(2);alpha=Q(.26);R=S*alpha.sin();dx=S*alpha.cos()
gEnd=alpha-arb.pi()/2;bw=Q(.008);W=Q(.15)
def mix(a,b,v):return Q(a)+(Q(b)-Q(a))*v
def quart(z):return z**4*(Q(2.5)-3*z+z*z)
def vint(f,T,n=10):
    x=Q(0);y=Q(0)
    for j in range(n):
        t=f(band.interval(F(j,n),F(j+1,n)))
        x+=T/n*t.cos();y+=T/n*t.sin()
    return x,y
def clipped(x,a,b):
    l=max(a,x.lower());u=min(b,x.upper())
    if x<a:return a
    if x>b:return b
    return band.box(l,u)
def pos(x):
    if x<0:return Q(0)
    return band.box(max(Q(0),x.lower()),max(Q(0),x.upper()))
def turn(a,b):
    d=b-a;k=clipped(d/bw,-K,K);cr=pos(abs(d)/K-bw)
    l=a+k*bw/2
    v1=vint(lambda t:a+k*bw*quart(t),bw)
    v3=vint(lambda t:b-k*bw/2+k*bw*(t-quart(t)),bw)
    # A zero-turn neighborhood has positive fixed duration, with curvature vanishing continuously.
    if (k>0 or k<0) and not(cr==0):
        h=l+k*cr;u=((h.sin()-l.sin())/k,(l.cos()-h.cos())/k)
    elif cr==0:u=(Q(0),Q(0))
    else:u=vint(lambda t:l+k*cr*t,cr)
    x=v1[0]+u[0]+v3[0];y=v1[1]+u[1]+v3[1]
    # The derivative of y-r*cos(g) is sin(g)*(1+r*kappa). It has the same sign as sin(g).
    if a>=0 and b>=0:m=-r*a.cos()
    elif a<=0 and b<=0:m=y-r*b.cos()
    else:
        m=min((-r*a.cos()).lower(),(y-r*b.cos()).lower())
        if not (a>0 or b<0):
            # If the zero is in a short end ramp its y lies within bw of that end;
            # the constant-curvature interior has its explicit zero-angle primitive.
            if not l<0:m=min(m,(-bw-r).lower())
            if not l+k*cr>0:m=min(m,(y-bw-r).lower())
            if not(k>0):m=min(m,(-2*bw-cr-r).lower())
            if k>0 and not (l>0 or l+k*cr<0):
                m=min(m,(v1[1]+(l.cos()-1)/k-r).lower())
    return 2*bw+cr,x,y,m
def frame(lo,hi,p):
    d=band.data(lo,hi).copy()
    if p==0:
        return d['ax']+W*d['co'],Q(1.015)+d['lam']*d['CA']+W*d['si'],(d['si']/d['co']).atan()
    d['start']=d['start'].copy();v=Q(.3)*Q(.85);amp=Q(.004)/Q(.3)/d['lam']
    b=(1-amp**2).sqrt();sh=v.sinh()
    by=(b*(b*sh).asinh()+amp*(amp*sh/(1+(b*sh)**2).sqrt()).atan())/Q(.3)
    by+=Q(.02)*band.box((1-(d['qm']/d['lam'])**2).sqrt(),(1-(d['qs']/d['lam'])**2).sqrt())+(d['y']-Q(.87))*(1-(d['qs']/d['lam'])**2).sqrt()
    d['start'][1]=by
    x,n,_=band.state(d,2,Q(1),W,4)
    if not n[1]>0:raise ArithmeticError('nonpositive-heading-denominator')
    return x[0],x[1],(-n[0]/n[1]).atan()
def box(lo,hi,k,p,L,seq):
    l0,c0,a0,b0,d0=seq[k];l1,c1,a1,b1,d1=seq[k+1]
    lam=band.interval(lo,hi);v=(Q(l0)-lam)/(Q(l0)-Q(l1));x,y,g=frame(lo,hi,p)
    a=mix(a0,a1,v);b=mix(b0,b1,v);c=mix(c0,c1,v)
    heads=[g,a,(a+b)/2,b,gEnd+bw/(2*S)]
    if not all(abs(z)<arb.pi()/2 for z in heads):return None
    turns=[turn(z,w) for z,w in zip(heads,heads[1:])]
    tx,ty=vint(lambda t:heads[-1]-bw/S*quart(t),bw);turns.append((bw,tx,ty,ty-r*gEnd.cos()))
    target=[L-sum(t[0] for t in turns),c+dx-x-sum(t[1] for t in turns),R-y-sum(t[2] for t in turns)]
    V=[[Q(1),z.cos(),z.sin()] for z in heads];saved=[mix(a,b,v) for a,b in zip(d0,d1)]
    for piv in combinations(range(5),3):
        A=arb_mat([[V[i][j] for i in piv] for j in range(3)])
        if not (A.det()>0 or A.det()<0):continue
        other=[i for i in range(5) if i not in piv];f=[target[j]-sum((saved[i]*V[i][j] for i in other),Q(0)) for j in range(3)]
        try:t=A.solve(arb_mat([[y] for y in f]))
        except (ValueError,ZeroDivisionError):continue
        z=saved.copy()
        for n,i in enumerate(piv):z[i]=t[n,0]
        if not all(j>0 for j in z):continue
        yy=y;minimum=(y-r*g.cos()).lower()
        for du,h,turning in zip(z,heads,turns):
            yy+=du*h.sin()
            minimum=min(minimum,(yy+turning[3]).lower())
            yy+=turning[2]
        if not minimum>0:continue
        dmin=min(q.lower() for q in z)
        bounds=[int(float(j)*10**8)-1 for j in (dmin,minimum)]
        if dmin<=Q(F(bounds[0],10**8)) or minimum<=Q(F(bounds[1],10**8)):raise ArithmeticError('quantization enclosure')
        return [str(lo),str(hi),piv,*bounds]
    return None
def main(cfg,out):
    ctx.prec=112;out.mkdir(exist_ok=True);rows=[]
    for p,seq in enumerate(cfg['paths']):
        L=Q(cfg['lengths'][p]);agenda=[];split=cfg.get('resume')
        if split:
            import os
            f=Path(os.environ['RUNNER_TEMP'])/'registered'/f'every-phase-side-{p}.json'
            old=json.loads(f.read_text());agenda=[(F(x),F(y),k,0) for x,y,k,*_ in old['remaining']+old['queue']]
        else:
            agenda=[(F(str(seq[k+1][0])),F(str(seq[k][0])),k,0) for k in range(len(seq)-1)]
        cnt=0;passed=[];holes=[]
        while agenda and cnt<cfg['budget']:
            lo,hi,k,dep=agenda.pop();cnt+=1
            try:res=box(lo,hi,k,p,L,seq)
            except (ValueError,ZeroDivisionError,ArithmeticError):res=None
            if res is not None:passed.append(res);continue
            if dep>=cfg['depth']:
                holes.append([str(lo),str(hi),k,dep]);continue
            mid=(lo+hi)/2;agenda.extend(((lo,mid,k,dep+1),(mid,hi,k,dep+1)))
        row=dict(plane=p,tests=cnt,accepted=len(passed),remaining=len(holes),queue=len(agenda),
                 phase_certified=str(sum((F(b)-F(a) for a,b,*_ in passed),F(0))),
                 min_1e8=[min((q[i] for q in passed),default=None) for i in (-2,-1)])
        (out/f'every-phase-side-{p}.json').write_text(json.dumps(dict(passed=passed,remaining=holes,queue=[[str(a),str(b),k,d] for a,b,k,d in agenda]))+'\n')
        rows.append(row);print('CONTINUOUS_TRUE_MIRROR_LENGTH',json.dumps(row),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(rows=rows))+'\n')
if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
