"""Certify the unique total-torsion root of a finite analytic contact curve."""
from pathlib import Path
import hashlib,json,sys,math
import numpy as np
from flint import arb,acb,ctx
ctx.prec=150
def exact(t):
    a,b=float(t).as_integer_ratio();return arb(a)/b
def comp(z):return acb(exact(z.real),exact(z.imag))
def norm(v):return sum(a*a for a in v).sqrt()
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    ds=np.load(f);c=np.array([[comp(z) for z in row] for row in ds['base']],object);d=np.array([[comp(z) for z in row] for row in ds['control']],object)
    R=exact(cfg['bracket']);N=cfg['grid'];m=len(c)-1
    def grid(co,order):
        res=[]
        for axis in range(3):
            z=[acb(0)]*N
            for j in range(1,m+1):
                w=co[j,axis]*acb(0,j)**order;z[j]=w;z[-j]=w.conjugate()
            res.append([v.real*N for v in acb.dft(z,inverse=True)])
        return res
    a,b,e=(grid(c,k) for k in (1,2,3));dv=grid(d,1)
    spmin=arb(1e6);cpmin=arb(1e6);amax=arb(0);vcmax=arb(0);rmax=arb(0);tint=arb(0);der=arb(0);nmin=arb(1e6)
    for j in range(N):
        A=[v[j] for v in a];B=[v[j] for v in b];C=[v[j] for v in e];D=[v[j] for v in dv]
        V=cross(A,B);sp=norm(A);vp=norm(V);WT=norm(cross(A,C));q=WT/vp
        spmin=min(spmin,sp.lower());cpmin=min(cpmin,vp.lower());vcmax=max(vcmax,WT.upper());rmax=max(rmax,q.upper());amax=max(amax,sp.upper())
        nmin=min(nmin,(vp/sp**3).lower())
        tint+=dot(V,C)*sp/(vp*vp);der+=dot(V,D)/sp**3
    tint*=2*arb.pi()/N;der*=2*arb.pi()/N
    cj=[2*sum(abs(x) for x in row) for row in c];dj=[2*sum(abs(x) for x in row) for row in d]
    def fourier(k,y,cc):
        return sum(cc[j]*j**k*(j*y).exp() for j in range(1,m+1)).upper()
    choices=[]
    for den in [128,256,384,512,640,768,1024,1280,1536,2048,3072,4096,8192,16384]:
        y=arb(1)/den;ell=y+arb.pi()/N
        A1,A2,A3,A4=[fourier(k,y,cj) for k in (1,2,3,4)]
        sa=A2*ell/spmin;sv=ell*rmax+(A2*A3+A1*A4)*ell**2/(2*cpmin)
        speed2=spmin**2*(1-2*sa-sa**2);cross2=cpmin**2*(1-2*sv-sv**2)
        if not (speed2>0 and cross2>0):continue
        MT=A1*A2*A3*A1/cross2;MD=A1*A2*fourier(1,y,dj)/speed2**arb('1.5')
        scale=4*arb.pi()/((N*y).exp()-1)
        choices.append((float((MT*scale).upper()),den,(MT*scale).upper(),(MD*scale).upper(),speed2,cross2))
    if not choices:raise ValueError("no certified complex strip")
    _,den,et,ed,speed2,cross2=min(choices,key=lambda z:z[0])
    A1,A2,A3=[fourier(k,arb(0),cj) for k in [1,2,3]]
    u1,u2=[fourier(k,arb(0),dj) for k in [1,2]];sreal=spmin-A2*(arb.pi()/N)-R*u1
    L1=A1+R*u1;L2=A2+R*u2
    dd=(u1*L2+L1*u2)*u1/sreal**3+3*L1*L2*u1**2/sreal**4
    change=2*arb.pi()*R*dd
    D=tint+arb(0,et);D1=der+arb(0,ed+change)
    if not D1>0:raise ValueError(("unoriented or singular border",str(D1)))
    lam=-D/D1
    # Curvature on every REAL address throughout the original broad bracket.
    real_h=arb.pi()/N
    dvmax=vcmax*real_h+(A2*A3+A1*fourier(4,arb(0),cj))*real_h**2/2+R*(u1*A2+A1*u2)+R**2*u1*u2
    ka=(cpmin-dvmax)/(amax+A2*real_h+R*u1)**3
    ans=dict(degree=m,nodes=N,strip_denominator=den,analytic_torsion_quadrature_error=str(et),
       analytic_derivative_quadrature_error=str(ed),initial_total_torsion=str(D),uniform_torsion_derivative=str(D1),
       unique_root=str(lam),root_inside_declared_bracket=bool(abs(lam)<R),whole_curve_curvature_lower=str(ka),
       positive_normal_angle=bool(ka>abs(exact(ds['geodesic_curvature']))),coarse_frame_curvature=str(nmin))
    (out/'true-periodic-torsion-border-and-frenet-angle.json').write_text(json.dumps(ans));print(json.dumps(ans),flush=True)
if __name__=='__main__':main()
