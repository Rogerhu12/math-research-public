"""Enclose a fixed positive transition width, its actual matching constant,
and both complete cubic endpoint integrals. Only the compact ramps use
finite Picard polynomials; their analytic remainder is enclosed as well.
"""
import json,os
from pathlib import Path
from flint import arb,arb_poly,ctx
ctx.prec=128
A=arb
def rat(n,d=1):return A(n)/d
def finite(x):
    if not x.is_finite():raise ValueError("nonfinite enclosure")
    return x
def hull(x,y):return finite(x.union(y))
def val(x):return str(finite(x))
def magnitude(x):return finite(abs(x).upper())
ZERO=A(0);ONE=A(1);UNIT=hull(ZERO,ONE)
eta=rat(3,500);u=rat(21,50)
m=A(3).sqrt();w=A(15).sqrt()
def cubic(r,rp,a,ap,f,fp,q,qp,p0,p4,e,k,b,flow):
    bp=flow+e/r
    bq=(q/r-b)/4;bqp=((qp-rp*q/r)/r-bp)/4
    b0=-q/r;b0p=(-qp-rp*b0)/r
    bz=(-r*flow-15*rp*b)/16
    bzp=p4-rp*bp;bz0p=p0-rp*b0p
    p3=-ap*b0p-ap*bp/2+ap*bqp/4-fp*bz0p-fp*bzp/2
    q3=-3*a*(4*b+bq)/4-4*f*bz
    q3p=-3*(ap*(4*b+bq)+a*(4*bp+bqp))/4-4*(fp*bz+f*bzp)
    b3=(ap*(4*b+bq)/2+ap*(b0-(b+4*bq)/2)/2+2*fp*bz
        +3*a*(b0p-bp/2)/2+2*f*(bz0p-bzp/2))
    e3=q3p-2*rp*q3/r-2*b3
    return ((ap/r-a*rp/(r*r))*e3+4*a*p3/r)/k

def polytransfer(q,lam,c,d):
    # q is a cubic in v and |q| is at most max(1,J)<4 on this monotone ramp.
    base=arb_poly([c,eta*d]);acc=base;term=base
    for _ in range(9):
        term=(term*q).integral().integral()*(eta**2*lam)
        acc=acc+term
    beta=eta**2*abs(lam)*4/2
    if not beta<1:raise ValueError("Picard contraction")
    norm=magnitude(c)+eta*magnitude(d)
    err=finite(norm*beta**10/(1-beta)).upper()
    derr=finite(eta*4*abs(lam)*norm*beta**9/(1-beta)).upper()
    ep=hull(-err,err);eq=hull(-derr,derr)
    der=acc.derivative()*(1/eta)
    return lambda v:(acc(v)+ep,der(v)+eq)

def setup(J):
    if not J>0 or not J<4:raise ValueError("J interval")
    pairs=[(ONE,ZERO),(ONE,ZERO),(ONE,ZERO),(ZERO,ONE)]
    lambdas=[1,-3,-15,-15]
    pieces=[]
    start=ZERO
    for idx in range(3):
        length=eta if idx!=1 else u-eta
        if idx!=1:
            q=arb_poly([0,0,3,-2]) if idx==0 else arb_poly([1,0,-3*(1+J),2*(1+J)])
            ps=[polytransfer(q,la,c,d) for la,(c,d) in zip(lambdas,pairs)]
            def factory(fs,L):
                return lambda t:[g(t/L) for g in fs]
            sample=factory(ps,length)
        else:
            def factory(initial):
                def sample(t):
                    ch=t.cosh();sh=t.sinh()
                    co=(m*t).cos();si=(m*t).sin()
                    cw=(w*t).cos();sw=(w*t).sin()
                    (c,d),(a,b),(h,v),(g,l)=initial
                    return [(c*ch+d*sh,c*sh+d*ch),(a*co+b*si/m,-m*a*si+b*co),
                            (h*cw+v*sw/w,-w*h*sw+v*cw),(g*cw+l*sw/w,-w*g*sw+l*cw)]
                return sample
            sample=factory(pairs)
        pieces.append((length,sample));pairs=sample(length);start+=length
    return pieces,pairs

def select():
    def aim(J):
        _,((r,rp),(a,ap),_,_)=setup(J)
        return ap/a-rp/r+2*J.sqrt()
    lo=rat(1,4);hi=rat(3)
    if not aim(lo)<0 or not aim(hi)>0:raise ValueError("matching signs")
    for _ in range(65):
        mid=(lo+hi)/2;value=finite(aim(mid))
        if value<0:lo=mid
        elif value>0:hi=mid
        else:break
    if not hi-lo<rat(1,10**14):raise ValueError("J enclosure too wide")
    return hull(lo,hi)

def data(values,k):
    (r,rz),(a,az),(h,hp),(g,gp)=values
    rp=k*rz;ap=k*az;f=(-r*ap-3*rp*a)/4;fp=-rp*ap
    q=9*a*a/16+f*f;qp=9*a*ap/8+2*f*fp
    p4=-3*ap*ap/16-fp*fp/4;p0=-5*ap*ap/16-fp*fp/4
    e=qp-2*rp*q/r-3*a*ap-4*f*fp
    g1=e/(k*r);g2=(-16*p4/r+e*rp/r**2)/k**2
    return (gp*g1-g*g2,-hp*g1+h*g2),(r,rp,a,ap,f,fp,q,qp,p0,p4,e),(h,hp,g,gp)

def calc(k,n,J):
    pieces,end=setup(J);(re,rep),(am,amp),(h,hp),(g,gp)=end
    x=-rep/(re*J.sqrt());H=1/(k*J.sqrt()*(1-x**2));R=re/(1-x*x).sqrt()
    center=(rat(105,1000)+u+eta)/k-H*x
    we=(1-x)/(1+x);ae=am/(re*we)
    T=(-ae**2*we*(15*H**2*we**2+135*H**2*we+3*R**2*we**3+13*R**2*we**2
        -75*R**2*we+75*R**2)/(20*H**2*(we+1)))
    def boxes():
        for j,(length,ev) in enumerate(pieces):
            count=n if j==1 else n//32
            for i in range(count):
                dt=length/count
                yield dt,data(ev(dt*(i+UNIT)),k)
    ic=ZERO;isn=ZERO
    for dt,((c,s),_,_) in boxes():ic+=dt*c;isn+=dt*s
    coef=4/(H*(1-x*x))-k*rep/re
    alpha=(re*T/(H*(1-x*x))-k*(hp*ic+gp*isn)-coef*(h*ic+g*isn))/(k*hp+coef*h)
    be=h*(alpha+ic)+g*isn
    D=be/(re*we**2)-ae**2*R**2*(we**2-15)/(80*H**2*we)
    zero=ZERO
    # The exact outer integrand was reduced in run 48529762930.
    # It is ae^2 R^2 sum_l C_l w^(l+1)/(320 H^5(1+w)^2).
    h2=H**2;r2=R**2
    C=[1080*ae**2*r2**2,
       6075*ae**2*h2*r2-1890*ae**2*r2**2-3600*D*h2*r2,
       8910*ae**2*h2**2-2430*ae**2*h2*r2+324*ae**2*r2**2-12000*D*h2**2+480*D*h2*r2,
       10170*ae**2*h2**2-5100*ae**2*h2*r2+1128*ae**2*r2**2-16800*D*h2**2+4160*D*h2*r2,
       2790*ae**2*h2**2+1158*ae**2*h2*r2-612*ae**2*r2**2-6240*D*h2**2+160*D*h2*r2,
       1125*ae**2*h2*r2-150*ae**2*r2**2-1200*D*h2*r2,
       120*ae**2*r2**2]
    K=(1+we).log();outer=zero
    for ell,cj in enumerate(C):
        j=ell+1
        M=j*K-we**j/(1+we)
        outer+=cj*M
        K=we**j/j-K
    outer*=ae**2*r2/(320*H**5)

    ic=ZERO;isn=ZERO;inte=ZERO
    for dt,((c,s),geom,(h,hp,g,gp)) in boxes():
        i0=ic+UNIT*dt*c;i1=isn+UNIT*dt*s
        bend=h*(alpha+i0)+g*i1;flow=k*(hp*(alpha+i0)+gp*i1)
        inte+=dt*cubic(*geom,k,bend,flow)
        ic+=dt*c;isn+=dt*s
    res=finite(inte+outer)
    Qmax=max(ONE.upper(),J.upper())
    # For every point of the two ramps and the cosh segment, verify both
    # principal curvature bounds by the actual finite-cell position and slope.
    mx=0.;Dupper=2*R*(1+center**2/(R**2-H**2)).sqrt()
    for j,(length,ev) in enumerate(pieces):
        for ll in range(512):
            t=length*(ll+UNIT)/512;(rr,rt),_,_,_=ev(t);rp=k*rt
            if not rr>0:raise ValueError("positive internal radius")
            vmin=(1+abs(rp).lower()**2).sqrt()
            v=t/length
            pot=3*v**2-2*v**3 if j==0 else ONE if j==1 else 1-(1+J)*(3*v**2-2*v**3)
            C1=magnitude(k**2*pot*rr)/vmin**3;C2=1/(rr*vmin)
            mx=max(mx,float(finite(C1).upper()),float(finite(C2).upper()))
    emax=max(float(finite(R/H**2).upper()),float(finite(H/R**2).upper()))
    return dict(n=n,J=val(J),cubic=val(res),lower=val(res.lower()),upper=val(res.upper()),
                sign=1 if res>0 else -1 if res<0 else 0,
                ellipseD=val(Dupper),innerCFloat=mx,ellipseCFloat=emax,H=val(H),R=val(R),c=val(center))

def main():
    word=int(os.environ["SCIENCE_INPUT"]);k=rat(word,100)
    J=select()
    records=[]
    for n in (8192,32768,131072):
        row=calc(k,n,J);records.append(row)
        print("POSITIVE_WIDTH_CUBIC",word,json.dumps(row),flush=True)
        Path("positive.json").write_text(json.dumps(records)+"\n")
        if row["sign"]:break
if __name__=="__main__":main()
