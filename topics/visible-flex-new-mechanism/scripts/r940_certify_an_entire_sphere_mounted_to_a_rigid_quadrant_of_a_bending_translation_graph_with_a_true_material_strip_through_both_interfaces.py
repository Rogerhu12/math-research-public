"""Directed physical checks for a sphere mounted on a common planar quadrant of a moving saddle."""
import json,sys,math
from pathlib import Path
from functools import lru_cache
from flint import arb,ctx
ctx.prec=108
out=Path('mounted');out.mkdir(exist_ok=True)
def rat(a,b=1):return arb(a)/b
def box(a,b):return (a+b)/2+arb(0,(b-a)/2)
def sq(x):return rat(0).union(abs(x).upper()**2) if x.contains(0) else x**2
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def n2(a):return sum(sq(x) for x in a)
def v(a,b,c=1):return tuple(x+c*y for x,y in zip(a,b))
def sc(a,b):return tuple(b*x for x in a)
def un(a):return sc(a,1/n2(a).sqrt())
def cross(a,b):return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
L=arb.pi()/4;S=rat(23,25);A=rat(3,40);R=rat(93,200);B=rat(37,20);C=(rat(-19,20),rat(-5,4),rat(-1,10))
def sine(t):
    def f(x):
        if x<-L:return rat(-1)
        if x>L:return rat(1)
        return (2*x).sin()
    return f(t.lower()).union(f(t.upper()))
def scalar(m,x,i):
    l=m if i==0 else -1/m;U=abs(x)
    a=min(U.lower(),L.lower()).union(min(U.upper(),L.upper()))
    tail=max(rat(0),U.lower()-L.upper()).union(max(rat(0),U.upper()-L.lower()))
    n=48;I=rat(0)
    for j in range(n):
        z=l*A*(a*rat(2*j+1,n)).sin()
        I+=(1-sq(z)).sqrt()
    # Composite midpoint integration. Absolute second derivative is below eight.
    X=S*(a*I/n+tail*(1-sq(l*A)).sqrt()+arb(0,rat(8,24*n*n)*L**3))
    X=X if x>=0 else -X if x<=0 else (-X).union(X)
    h=S*l*A*((1-(2*a).cos())/2+tail);z=l*A*sine(x)
    return X,h,(1-sq(z)).sqrt(),z
def interval(lo,hi):return box(rat(lo,10**6),rat(hi,10**6))
@lru_cache(maxsize=250000)
def coord(ml,mh,xl,xh,i):return scalar(interval(ml,mh),interval(xl,xh),i)
@lru_cache(maxsize=5000)
def basis(ml,mh):
    m=interval(ml,mh);a,b=scalar(m,L,0),scalar(m,L,1)
    u=(a[2],rat(0),a[3]);w=(rat(0),b[2],b[3]);D=(1-A**4).sqrt()
    return (u,sc(v(w,u,A*A),1/D),sc(cross(u,w),1/D)),(a[0],b[0],a[1]+b[1])
def xyz(p):
    ml,mh,xl,xh,yl,yh=p
    a=coord(ml,mh,xl,xh,0);b=coord(ml,mh,yl,yh,1);F,H=basis(ml,mh)
    X=v((a[0],b[0],a[1]+b[1]),H,-1);N=sc((a[3]*b[2],a[2]*b[3],-a[2]*b[2]),1/(1-sq(a[3]*b[3])).sqrt())
    return tuple(dot(e,X) for e in F),tuple(dot(e,N) for e in F),N[2]
H=R-C[2];nu=(H+rat(25,1000))/B
D0=(rat(3,5)*(1-sq(nu)).sqrt(),rat(4,5)*(1-sq(nu)).sqrt(),nu)
W=un((rat(58,100),rat(-325,1000),rat(75,100)));Z=un(cross(D0,W));mid=v(D0,W);k0=1+dot(D0,W)
def okay(p,mode):
    P,N,nz=xyz(p);q=v(v(P,N,-R),C,-1);d=n2(q)
    if mode in ('hard','lane'):return d<(B-rat(1,100))**2
    if d>B*B:return True
    if mode=='terminal' and not n2(v(P,C,-1))>rat(1,2)**2:return False
    h=dot(q,N);E,_=basis(p[0],p[1]);vertical=tuple(a[2] for a in E);z=dot(q,vertical)
    if not d<B*B:
        if not dot(v(P,C,-1),N)>-rat(1,2) or not -d*nz+z*h>rat(1,2):return False
        if not (abs(dot(q,Z))>rat(8,10000)*B or dot(q,mid)<(k0-rat(2,1000))*B):return False
        if not dot(q,W)<rat(9996,10000)*B:return False
    return h-rat(41,25)*nz>rat(6,100)
def sweep(mode,slab):
    assert S*(1-rat(3,4)**2).sqrt()*min(6+L,8-L)>B+R+n2(C).sqrt()
    ms=[100000,125000,160000,200000,250000,320000,400000,500000,640000,800000,1000000,1250000,1600000,2000000,2500000,3200000,4000000,5000000,6400000,8000000,10000000]
    if mode=='hard':ranges=[(-720000,720000,-750000,750000)]
    elif mode=='lane':ranges=[(k,k+10000,k-5000,k+15000) for k in range(-1350000,820000,10000)]
    else:ranges=[(-6000000,8000000,-6000000,8000000)]
    idx=[0] if mode=='terminal' else range(2*slab,2*slab+2)
    work=[((ms[k],ms[k] if mode=='terminal' else ms[k+1],*rx),0) for k in idx for rx in ranges];n=dep=0
    while work:
        p,d=work.pop();n+=1;dep=max(dep,d)
        if okay(p,mode):continue
        if d>54:raise ArithmeticError((mode,p,d))
        h=[1.6*(p[1]-p[0])/p[0],(p[3]-p[2])*1e-6,(p[5]-p[4])*1e-6];i=2*h.index(max(h));a=(p[i]+p[i+1])//2
        if a==p[i]:raise ArithmeticError((p,'resolution'))
        for j in (0,1):
            q=list(p);q[i+j]=a;work.append((tuple(q),d+1))
    return dict(mode=mode,slab=slab,boxes=n,depth=dep)
def portal():
    amp=10*A;u=(3*amp**2-1)/(2*amp**2);hh=2*amp/S*((1-u)/(1-amp**2*u)**3).sqrt();assert hh<rat(39,20)
    dd=box(rat(-1,100),rat(1,100));ux=rat(3,5)*dd.cos()-rat(4,5)*dd.sin();uy=rat(4,5)*dd.cos()+rat(3,5)*dd.sin()
    h=box(H,H+rat(25,1000));k=(B*B-sq(h)).sqrt();xx=C[0]+k*ux;yy=C[1]+k*uy
    assert xx>rat(6,100) and yy>rat(8,100)
    assert ((1-rat(3,4)**2)*(1-A**4/rat(3,4)**2)/(1-A**4)).sqrt()>rat(65,100)
    Q=v(C,W,B+R);ds=[]
    for m in [10000000,100000]:
        P,N,_=xyz((m,m,-1350000,-1350000,-1350000,-1350000));ds.append(n2(v(P,Q,-1)).sqrt())
    gain=(ds[1]-ds[0])/2;assert gain>rat(144,100)
    P,N,_=xyz((10000000,10000000,25000,25000,-575000,-575000));assert n2(v(P,C,-1))<rat(44,100)**2 and n2(v(v(P,N,-R),C,-1))<B**2
    # A different rounding on the opposite rigid quadrant supplies a genuine shortcut.
    m=10000000;P,N,_=xyz((m,m,-1350000,-1350000,-1350000,-1350000));a=v(v(P,N,-R),C,-1);h=dot(a,N)
    er=v(sc(N,h),un(v(a,N,-h)),(B**2-sq(h)).sqrt());edge=v(C,er);pf=v(edge,N,R);E,_=basis(m,m)
    au=(1-(10*A)**2).sqrt();bv=(1-(A/10)**2).sqrt();u=tuple(dot(e,(au,rat(0),-10*A)) for e in E);w=tuple(dot(e,(rat(0),bv,A/10)) for e in E)
    z=v(pf,P,-1);ux=(dot(z,u)+A*A*dot(z,w))/(1-A**4);uy=(dot(z,w)+A*A*dot(z,u))/(1-A**4)
    assert rat(-135,100)+ux/S<-L and rat(-135,100)+uy/S<-L
    mr=v(edge,un(v(N,sc(er,1/B),3)),R);aa=n2(v(mr,P,-1)).sqrt();bb=n2(v(mr,Q,-1)).sqrt()
    assert max(aa,bb)<rat(72,100)
    route=2*R*((aa/(2*R)).asin()+(bb/(2*R)).asin());assert route<rat(166,100)
    ray=un(v(Q,P,-1));half=n2(v(Q,P,-1)).sqrt()/2
    eta=un(v(W,ray,-dot(W,ray)));kr=(4*R*R-sq(half)).sqrt()-rat(1,1000)
    lens=v(sc(v(P,Q),rat(1,2)),eta,kr)
    assert max(n2(v(lens,Q,-1)),n2(v(lens,P,-1)))<(2*R)**2
    above=dot(v(lens,Q,-1),W);excess=n2(v(lens,C,-1)).sqrt()-(B+R)
    assert above>rat(95,1000) and excess>rat(18,100)
    I=v(Q,W,-R)
    assert n2(v(I,P,-1))<(2*R)**2
    return dict(forced_lens_above_marker_plane=str(above),forced_lens_outside_ball=str(excess),real_strip_core_circle_width='.02',cap_disk_radius_radians='.025',Hessian_upper=str(hh),material_chords=list(map(str,ds)),delta_mat=str(gain),wrong_initial_route_upper=str(route),wrong_rounding_chords=[str(aa),str(bb)],positive_quadrant_xy=[str(xx),str(yy)])
if __name__=='__main__':
    mode=sys.argv[1]
    z=portal() if mode=='portal' else sweep(mode.split('-')[0],int(mode.split('-')[1]))
    print(json.dumps(z));(out/'certificate.json').write_text(json.dumps(z,indent=2))
