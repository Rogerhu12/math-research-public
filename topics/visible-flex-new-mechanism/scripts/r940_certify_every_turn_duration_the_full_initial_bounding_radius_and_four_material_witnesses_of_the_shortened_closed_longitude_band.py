"""All-phase duration signs, complete initial bounding ball, and four-mark inequalities."""
import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import r940_certify_both_initial_bounding_balls_of_the_obliquely_reflected_disk_pair_by_finite_directed_coordinate_norms as core

Q=core.Q
E=F(47,20);CUT=E+F(7,100);END=E+F(3,125);L=F(31,10)
H=F(51,5);R=F(128,125);e=F(9,1000);Y=F(23,50)
P=(Q(.99)*Q(E)).tanh()
co0=(1-P**2).sqrt()
def hull(a,b):return core.bound(a,b)
def I(a,b):return core.band.interval(a,b)
def sq(x):return core.band.sq(x)
def sinc(x):
    v=Q(1);s=Q(1)
    for n in range(1,14):
        v=-v*x*x/((2*n)*(2*n+1));s+=v
    return s+I(-F(1,10**20),F(1,10**20)) # |x|<2, 2^28/29!<1e-20
def coords(u,l0,l1):
    alo,zlo=core.positive_primitive(u,E,.99,Q(l0));ahi,zhi=core.positive_primitive(u,E,.99,Q(l1))
    return hull(ahi,alo),hull(zlo,zhi)
def arc(a,b):
    delta=b-a
    length=Q(R)*abs(delta)/Q(1-e)
    sigma=Q(e/(2*(1-e)))
    x=delta*(1-2*sigma)/2
    assert abs(x)<2
    f=Q(1-2*e)*sinc(x)+Q(2*e)*(delta*hull(Q(F(1,2))-sigma,Q(F(1,2)))).cos()
    mid=(a+b)/2
    return length,length*f*mid.cos(),length*f*mid.sin()
def pose(l0,l1):
    lam=I(l0,l1);h=lam*P;c=(1-sq(h)).sqrt()
    ax,az=coords(CUT,l0,l1);bx,bz=coords(END,l0,l1)
    eta=c*ax+h*az+Q(L/2)
    d=eta+c*bx-h*bz;z=h*bx+c*bz
    phi=2*h.asin();rel=phi/(2*P.asin());psi=Q(F(21,50))*rel;beta=Q(F(7,20))*rel
    pairs=[(phi,psi),(psi,arb.pi()+beta),(arb.pi()+beta,arb.pi())]
    turns=[arc(*p) for p in pairs]
    spare=Q(H)-sum(t[0] for t in turns);cb=beta.cos();cs=psi.cos()
    A=(spare*cb-d-sum(t[1] for t in turns))/(cb+cs)
    return A,spare-A,d,z,pairs,turns,eta
def S(t):
    def ramp(x):return x**4*(Q(F(5,2))-3*x+sq(x))
    if t<e:return Q(e)*ramp(Q(t/e))/Q(1-e)
    if t>1-e:return 1-Q(e)*ramp(Q((1-t)/e))/Q(1-e)
    return Q((t-e/2)/(1-e))
def initial_radius():
    A,B,d,z,parts,turns,eta=pose(F(1),F(1));zc=Q(3)
    vals=[Q(0),Q(0)]
    def take(x,y,Z,nx,ny,nz):
        for i in (0,1):
            obj=core.vec_norm(x+i*nx,y+i*ny,Z-zc+i*nz).upper()
            if not obj.is_finite() or obj<0:raise ArithmeticError('invalid norm')
            vals[i]=max(obj,vals[i])
    pp=(Q(.99)*Q(E+F(1,100))).tanh()
    q=I(-F(3,2000),F(3,2000))
    f=I(0,F(3,16000))
    by=I(-1,1);b=hull((1-Q(F(3,2000))**2).sqrt(),Q(1))
    for sign in [-1,1]:
        for i in range(420):
            lo=CUT*i/420;hi=CUT*(i+1)/420
            a,zz=coords(lo,F(1),F(1));aa,zz1=coords(hi,F(1),F(1))
            p0=(Q(.99)*Q(min(lo,E))).tanh()
            p1=pp if hi>=E and lo<=E+F(1,50) else (Q(.99)*Q(min(hi,E))).tanh()
            p=sign*hull(p0,p1);cx=(1-sq(p)).sqrt()
            ax=sign*hull(a,aa);Z=hull(zz,zz1)+f
            W=hull((1-(pp*Q(F(3,2000)))**2).sqrt(),Q(1))
            nx=-p*b/W;ny=-cx*q/W;nz=cx*b/W
            take(co0*ax+P*Z-eta,by,-P*ax+co0*Z,co0*nx+P*nz,ny,-P*nx+co0*nz)
    # In the bridge X+rN interpolates its two actual native cut values at each y.
    X=d;Z=z
    for j,((a,b),(length,dx,dz)) in enumerate(zip(parts,turns)):
        x=X;zz=Z
        for n in range(1024):
            s0=S(F(n,1024));s1=S(F(n+1,1024))
            ang=a+(b-a)*hull(s0,s1);tx=ang.cos();tz=ang.sin()
            ds=length/1024
            take(x+ds*I(0,1)*tx,I(-Y,Y),zz+ds*I(0,1)*tz,-tz,Q(0),tx)
            x+=ds*tx;zz+=ds*tz
        # The exact symmetric integral enclosure avoids accumulating previous arc interval widths.
        X+=dx;Z+=dz
        if j<2:
            dist=(A,B)[j];tx=b.cos();tz=b.sin()
            # Norm is convex on every affine generator, including the entire offset.
            take(X,I(-Y,Y),Z,-tz,Q(0),tx)
            X+=dist*tx;Z+=dist*tz
            take(X,I(-Y,Y),Z,-tz,Q(0),tx)
    return 2*vals[0],2+2*vals[1]
def marks(l):
    A,Z=coords(E,l,l);B,W=coords(CUT,l,l);h=Q(l)*P;c=(1-h*h).sqrt();eta=c*B+h*W+Q(L/2)
    return [A*h,eta-Z*h,A*c],2*(eta+c*A-h*Z)
def main(out):
    ctx.prec=160;t=time.perf_counter();out.mkdir(exist_ok=True)
    pending=[(F(1,50)+F(49,50)*i/64,F(1,50)+F(49,50)*(i+1)/64,0) for i in range(64)]
    accepted=[];depth=0
    while pending:
        lo,hi,k=pending.pop();A,B,*_=pose(lo,hi)
        if A>Q(F(1,100)) and B>1:
            accepted.append((lo,hi,A.lower(),B.lower()));depth=max(depth,k)
        else:
            if k>=12:raise ArithmeticError((lo,hi,A,B))
            m=(lo+hi)/2;pending.extend(((lo,m,k+1),(m,hi,k+1)))
    assert sum(hi-lo for lo,hi,*_ in accepted)==F(49,50)
    D,inner=initial_radius()
    m0,start=marks(F(1));m1,span=marks(F(1,50))
    # All three squared differences are strictly away from zero.
    rms=sum(sq(a-b) for a,b in zip(m0,m1)).sqrt()
    assert all(v.is_finite() for v in (D,inner,rms,span))
    partial=dict(phase_intervals=len(accepted),maximum_depth=depth,
        minimum_duration_A=str(min(row[2] for row in accepted)),minimum_duration_B=str(min(row[3] for row in accepted)),
        full_initial_Dupper=str(D),inward_unit_ball_union_Dupper=str(inner),
        marked_lower=str(rms.lower()),terminal_chord_lower=str(span.lower()),elapsed=time.perf_counter()-t)
    (out/'summary.json').write_text(json.dumps(partial,indent=2)+'\n')
    print('SHORT_CONTINUUM',json.dumps(partial),flush=True)
    assert 8<D<10 and 8<inner<10 and rms>Q(F(16,5)) and span>12
if __name__=='__main__':main(Path(sys.argv[3]))
