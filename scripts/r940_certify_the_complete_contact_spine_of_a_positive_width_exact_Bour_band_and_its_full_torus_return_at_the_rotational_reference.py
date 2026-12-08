"""Directed geometric checks on the complete circular return around the actual Bour contact spine at the rotational reference."""
import json, math
from fractions import Fraction
from pathlib import Path
from flint import arb,ctx
ctx.prec=128
P=[9646528,3285036,-28732,332244,11825182,-2717264,-716508,-3530708,-263739,3132862,342478,63901,-117955,-147459,-113085]
p=[arb(k)/10**7 for k in P]
pi=arb.pi();Q=10**6;rho=625000
def UP(x):
    a=math.ceil(float(x.upper())*Q)+2
    assert arb(a)/Q>x
    return a
def DN(x):
    a=math.floor(float(x.lower())*Q)-2
    assert arb(a)/Q<x
    return a
def ceilroot(x):
    a=math.isqrt(x);return a+(a*a<x)
def sq(v):return sum(x*x for x in v)
def enclosed_norm(vector):
    low=arb(0);high=arb(0)
    for value in vector:
        a=value.lower();b=value.upper()
        small=a if a>0 else -b if b<0 else arb(0)
        large=max(abs(a),abs(b))
        low+=small*small;high+=large*large
    lower=low.sqrt().lower();upper=high.sqrt().upper()
    midpoint=(lower+upper)/2
    return arb(midpoint,((upper-lower)/2).upper())
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def calc(u):
    F,b,j,h3,ka,k2,k3,k4,k5,R,k6,k7,k8,k9,k10=p
    sn=[u.sin()]+[(k*u).sin() for k in range(2,6)];cs=[u.cos()]+[(k*u).cos() for k in range(2,6)]
    r=F+b*sn[1]+j*sn[3];d=2*b*cs[1]+4*j*cs[3];dd=-4*b*sn[1]-16*j*sn[3];ddd=-8*b*cs[1]-64*j*cs[3]
    z=cs[0]+h3*cs[2];w=-sn[0]-3*h3*sn[2];ww=-cs[0]-9*h3*cs[2];www=sn[0]+27*h3*sn[2]
    m=enclosed_norm([d,w]);mt=(d*dd+w*ww)/m;mtt=(dd*dd+d*ddd+ww*ww+w*www-mt*mt)/m
    def div(a,b,c):
        q=a/m;q1=(b-q*mt)/m;q2=(c-2*q1*mt-q*mtt)/m;return q,q1,q2
    A,Ap,App=div(w,ww,www);B,Bp,Bpp=div(d,dd,ddd)
    S=[ka,k2,k3,k7,k9];C=[k4,k5,k6,k8,k10]
    th=sum(S[k]*sn[k]+C[k]*cs[k] for k in range(5))
    a=sum((k+1)*(S[k]*cs[k]-C[k]*sn[k]) for k in range(5));aa=-sum((k+1)**2*(S[k]*sn[k]+C[k]*cs[k]) for k in range(5))
    ra=r+R*A;r1=d+R*Ap;r2=dd+R*App;zz=z-R*B;z1=w-R*Bp;z2=ww-R*Bpp
    D=[r1,ra*a,z1];DD=[r2-ra*a*a,2*r1*a+ra*aa,z2]
    sp=enclosed_norm(D);tp=[(r1*th.cos()-ra*a*th.sin())/sp,(r1*th.sin()+ra*a*th.cos())/sp,z1/sp]
    return [ra*th.cos(),ra*th.sin(),zz],tp,sp,enclosed_norm(cross(D,DD)).upper()/sp.lower()**3,abs((d*ww-w*dd)/m**3),abs(w/(r*m))
def all_cells(n):
    ang=2*pi/n;cells=[];mx=0;hard=0
    for k in range(n):
        center=(k*2+1)*pi/n;interval=center+arb(0,(pi/n).upper())
        X,T,s,kc,k1,k2=calc(interval)
        xd,td,*_=calc(center)
        ip=[round(float(x.mid())*Q) for x in xd];it=[round(float(t.mid())*Q) for t in td]
        assert all(abs(x-arb(i)/Q)<arb(1)/Q for x,i in zip(xd,ip))
        assert all(abs(t-arb(i)/Q)<arb(1)/Q for t,i in zip(td,it))
        delta=UP(s*pi/n)+2;en=UP(kc*s*pi/n)+2
        cells.append((ip,it,delta,en,UP(s*ang)));mx=max(mx,UP(kc));hard=max(hard,UP(k1),UP(k2))
    return cells,mx,hard
def check(n):
    cells,mx,hard=all_cells(n);summary=dict(n=n,curvatureQ=mx,hard_curvatureQ=hard)
    if mx*rho>=Q**2 or hard*300000>=Q**2:return summary
    pref=[0]
    for q in cells:pref.append(pref[-1]+q[-1])
    near=DN(pi*arb(rho)/(2*Q));Dmax=0;pending=0;tested=0
    for i,(X,T,ep,et,_) in enumerate(cells):
        for j in range(i,n):
            y,tt,eq,eqt,_=cells[j];d=[a-b for a,b in zip(X,y)];ds=sq(d);hi=ceilroot(ds);err=ep+eq
            Dmax=max(Dmax,hi+err)
            if min(pref[j+1]-pref[i],pref[n]-pref[j]+pref[i+1])<=near:continue
            lo=max(0,math.isqrt(ds)-err)
            if lo>=2*rho:continue
            tested+=1
            for tangent,en in [(T,et),(tt,eqt)]:
                # Cross has units Q². The error decomposition uses the true unit tangent in the position term.
                cr=ceilroot(sq(cross(d,tangent)))+hi*en+err*Q
                if lo*lo*Q<2*rho*cr:pending+=1;break
    summary.update(spine_diameter_Q=Dmax,whole_torus_diameter_Q=Dmax+2*UP(p[9]),pending=pending,tested=tested,rho_Q=rho);return summary
def main():
    out=Path('proof');out.mkdir(exist_ok=True);rows=[]
    for n in [1024,2048,4096,8192]:
        a=check(n);rows.append(a);print('directed_spine_all',a,flush=True)
        (out/'directed-contact-spine.json').write_text(json.dumps(dict(Q=Q,P=P,rows=rows),indent=1))
        if a.get('pending')==0:break
if __name__=='__main__':main()
