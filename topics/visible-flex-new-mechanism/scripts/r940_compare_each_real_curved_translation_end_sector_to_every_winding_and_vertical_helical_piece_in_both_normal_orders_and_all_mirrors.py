"""Directed cross comparisons of the curved common-metric end sectors with the old winding pieces."""
import json
import sys
import time
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
from flint import ctx
import r940_extend_both_complete_curved_translation_disk_end_rims_into_positive_gaussian_curvature_sectors_with_the_same_actual_metric_at_every_phase as fan

Q=fan.Q;band=fan.band;r=fan.r
BOX=band.interval


def mag2(z):
    h=max(Q(0),abs(z).lower());return h*h


def gap(P,Q0):
    return mag2(P[0]-Q0[0])+mag2(abs(P[1])-abs(Q0[1]))+mag2(abs(P[2])-abs(Q0[2]))-r*r


@lru_cache(maxsize=32000)
def center_state(lo,hi,q,t):
    d=band.data(lo,hi);A=Q(lo);B=Q(hi);lam=d['lam']
    mlo=(1/(B*B)-fan.P*fan.P).sqrt()
    mhi=(1/(A*A)-fan.P*fan.P).sqrt()
    m=band.box(mlo,mhi);base=band.box((A*fan.P).asin(),(B*fan.P).asin())
    z=Q(1.015)+lam*d['CA']+fan.W*d['si'];x=d['ax']+fan.W*d['co']
    # Composite midpoint quadrature with a uniform genuine second derivative bound.
    mid=(q+t)/2
    slices=[(F(0),min(mid,F(1,20)),1),(F(1,20),min(mid,F(1,4)),12),(F(1,4),mid,12)]
    for l,h,n in slices:
        if h<=l:continue
        K=Q(.06)/mlo if l>=F(1,20) else Q(0)
        KK=Q(F(15,8))*K/Q(.2) if l==F(1,20) else Q(0)
        delta=Q(h-l);e=(K*K+KK)*delta**3/(24*n*n)
        for j in range(n):
            s=l+(h-l)*F(2*j+1,2*n);ang=base+fan.phi_int(s)/m
            x+=delta/n*ang.cos();z+=delta/n*ang.sin()
        x+=band.box(-e,e);z+=band.box(-e,e)
    angle=base+band.box(fan.phi_int(q)/mhi,fan.phi_int(t)/mlo)
    sw=angle.sin();cw=angle.cos();pad=Q((t-q)/2)
    x+=band.box(-pad*abs(cw).upper(),pad*abs(cw).upper())
    z+=band.box(-pad*abs(sw).upper(),pad*abs(sw).upper())
    return x,z,sw,cw,m


@lru_cache(maxsize=128000)
def fan_cloud(lo,hi,s,t,c,d):
    x,z,sw,cw,m=center_state(lo,hi,s,t);lam=BOX(lo,hi)
    y=BOX(c,d)
    # In [0,.999] the odd clipped argument lies between min(y,.85) and min(y,.86).
    # The true nonnegative material primitive is bounded by an antiderivative and its phase-independent Lipschitz bound.
    q=band.box((Q(.004)/Q(.3)*(Q(.3)*min(Q(c),Q(.85))).tanh()).lower(),
               (Q(.004)/Q(.3)*(Q(.3)*min(Q(d),Q(.86))).tanh()).upper())
    f_low=Q(.004)/Q(.3)**2*(Q(.3)*min(Q(c),Q(.85))).cosh().log()
    if c>F(85,100):
        f_low+=(Q(c)-Q(.85))*Q(.004)/Q(.3)*(Q(.3)*Q(.85)).tanh()
    f_high=Q(.004)/2*Q(d)**2
    f=band.box(f_low.lower(),f_high.upper())
    by=y*band.box((1-(fan.QM/Q(lo))**2).sqrt(),Q(1))
    w=(1-(fan.P*q)**2).sqrt();bt=(1-(q/lam)**2).sqrt()/w
    out=[]
    for a in (Q(0),r,-r):
        shift=m*f+a*bt
        out.append([x-shift*sw,by-a*m*q/w,z+shift*cw])
    return out


@lru_cache(maxsize=128000)
def coil_cloud(lo,hi,kind,a,b,c,d):
    X,N,_=band.state(band.data(lo,hi),kind,BOX(a,b),BOX(c,d),24)
    X=X.copy();X[2]+=Q(1.015)
    return [[v+sign*n for v,n in zip(X,N)] for sign in (Q(0),r,-r)]


def test(z,kind):
    (lo,hi),(s,t),(a,b),(v,w),(c,d)=z
    A=fan_cloud(lo,hi,s,t,c,d)
    B=coil_cloud(lo,hi,kind,a,b,v,w)
    return min(gap(B[0],A[1]).lower(),gap(B[0],A[2]).lower(),gap(A[0],B[1]).lower(),gap(A[0],B[2]).lower())


def domain(z):
    v=F(1)
    for a,b in z:v*=b-a
    return v


def main(cfg,out):
    ctx.prec=128;out.mkdir(exist_ok=True);rows=[];start=time.perf_counter()
    for kind in (1,2):
        full=((F(1,50),F(1)),(F(0),F(1)),(F(0),F(1)),(F(0),F(3,20)),(F(0),F(999,1000)))
        stack=[(full,0)];done=[];lost=[];n=0;volume=F(0);minimum=None
        while stack and n<cfg['box_budget']:
            z,j=stack.pop();n+=1
            try:
                y=test(z,kind);ok=y>0
            except (ValueError,ArithmeticError,ZeroDivisionError):
                ok=False;y=Q(-1000)
            if ok:
                volume+=domain(z);done.append([[str(a),str(b)] for a,b in z]);minimum=y if minimum is None else min(minimum,y)
            elif j>=28:lost.append((z,j))
            else:
                lengths=[float(b-a)*k for (a,b),k in zip(z,[8.,1.,3.3 if kind==1 else 2.,1.,1.])]
                axis=max(range(5),key=lengths.__getitem__);l,h=z[axis];m=(l+h)/2
                for pair in ((l,m),(m,h)):
                    zz=list(z);zz[axis]=pair;stack.append((tuple(zz),j+1))
        unresolved=lost+stack
        assert volume+sum((domain(z) for z,_ in unresolved),F(0))==domain(full)
        (out/f'certified-real-fan-versus-helix-{kind}.json').write_text(json.dumps(dict(done=done,remaining=[[[[str(a),str(b)] for a,b in z],j] for z,j in unresolved]))+'\n')
        row=dict(helical_part=kind,calls=n,certified_cells=len(done),remaining=len(unresolved),exact_covered_fraction=str(volume/domain(full)),
                 signed_margin=str(minimum),seconds=time.perf_counter()-start);rows.append(row);print('REAL_CURVED_FRONT_TWO_ORDERED_COILS',json.dumps(row),flush=True)
    (out/'summary.json').write_text(json.dumps(rows)+'\n')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
