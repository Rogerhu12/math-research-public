"""Interval proof of a uniform position norm for five actual frozen projected angular columns."""
import argparse
import hashlib
import numpy as np
from mpmath import iv
from two_cuff_source_basis import transform
from two_cuff_open_field import make_open_keys

iv.dps=35
Q=iv.mpf
I=iv.mpc(0,1)
def box(r):
    return iv.mpf([-1,1])*r

def bessel(k,b):
    n=abs(k);v=(b/2)**n/iv.fac(n);total=v
    for l in range(1,20):
        v=-v*(b/2)**2/(l*(n+l));total+=v
    # Alternating, decreasing terms for b=.23; the next magnitude <1e-70.
    total+=box(Q('1e-60'))
    return -total if k<0 and n%2 else total

def checked_radius(N):
    L=Q('2.2');p=Q('.7');w=Q('.08');h=Q(1)/N
    def chi(a):
        if a<=Q('.5'):return Q(1)
        if a>=1:return Q(0)
        q=2*a-1;return 1-10*q**3+15*q**4-6*q**5
    total=Q(0)
    for i in range(N):
        y=(i+Q('.5'))*h
        phi=iv.pi*(y*y*(3-2*y)-4*y*y*chi(y/w)+4*(1-y)**2*chi((1-y)/w))
        total+=iv.sin(phi)
    # Each point is in at most one changed endpoint. |chi'|<=3.75.
    phip=iv.pi*(Q('1.5')+4*w*(2+Q('3.75')))
    return p+L*(h*total+box(phip/(4*N)))

def data(N):
    L=Q('2.2');p=Q('.7');bi=Q('.23');bo=Q('.02')
    R=checked_radius(1024);bessel_co=[p*bessel(k,bi)/(1+2*k) for k in range(-14,15)]
    T0=transform(5,2.2,.08,.02)[0][:,33:38].copy()
    sha=hashlib.sha256(T0.astype('<f8').tobytes()).hexdigest()
    assert sha=='85488bbeff68bc6780569d02731fc426d6cb4ef54972650be01484bf2c603499'
    print('frozen transformation SHA',sha,flush=True)
    T=[[Q(float(s)) for s in row] for row in T0];fourier=make_open_keys(1,5);cols=[]
    for k in range(5):
        di,do=T[33][k],T[34][k];az=[]
        for q in (0,1):
            a,b,c=[T[35+3*q+n][k] for n in range(3)]
            d=10*a+65*b+246*c;di+=(-1)**q*d;do-=(-1)**q*d
            l3=(-1)**(q+1)*L*iv.pi/3;l4=(-1)**(q+1)*L*iv.pi/2
            az.extend((l3*a+(8*l3+l4)*b+(36*l3+8*l4)*c,L*iv.pi**2*c/10))
        cols.append((di,do,*az))
    nodes=[];prefix=[iv.mpc(0)];g=[]
    for j in range(N+1):
        u=j*iv.pi/N;t=Q(6*j)/N-3
        if abs(6*j-3*N)<N: # |6*j/N-3|<1, tested with exact integers
            z=1/(1-t*t);e=iv.exp(1-z);fo=t*e;fp=(6/iv.pi)*e*(1-2*t*t*z*z)
        else:fo=fp=Q(0)
        ei=iv.exp(I*bi*iv.sin(2*u));ki=1+2*bi*iv.cos(2*u)
        eo=iv.exp(I*bo*fo);ko=1+bo*fp
        nodes.append((u,ei/ki-1,1-1/ki**2,eo/ko-1,1-1/ko**2))
        g.append(I*iv.exp(I*u)*(eo-1))
    h=iv.pi/N
    for j in range(N):prefix.append(prefix[-1]+h*(g[j]+g[j+1])/2)
    # Each integral is for unit radius. |g''| <= .02+2*.02*8+.02*360+(.02*8)^2 < 8.
    # g vanishes outside [pi/3,2pi/3], which are mesh points.
    err=8*(iv.pi/3)*h*h/12
    delta=box(3*err/2)
    sup=[Q(0) for _ in range(5)]
    for j,(u,ai,zi,ao,zo) in enumerate(nodes):
        di=sum(a*iv.exp(2*I*k*u) for k,a in zip(range(-14,15),bessel_co))-p
        # Tail of full Bessel series beyond |k|=14 is <1e-23.
        di+=iv.mpc(box(Q('1e-23')),box(Q('1e-23')))
        do=R*iv.exp(-I*u)*(prefix[j]-prefix[-1]/2+iv.mpc(delta,delta))
        fs=[[],[],[]]
        trig=[(iv.cos(2*n*u),iv.sin(2*n*u)) for n in range(6)]
        for n,(_,m,c,tag) in enumerate(fourier):fs[c].append((n,trig[m][(c==1)^(tag==1)]))
        for k,(ci,co,cai,czi,cao,czo) in enumerate(cols):
            xx,yy,zz=[sum(T[n][k]*v for n,v in f) for f in fs]
            hor=ci*di+co*do+cai*ai+cao*ao
            v=iv.sqrt((xx+hor.real)**2+(yy+hor.imag)**2+(zz+czi*zi+czo*zo)**2)
            if v.b>sup[k]:sup[k]=v.b
    def bounds(b,f1,f2,f3):
        bot=1-b*f1
        return ((b*f1+b*f2/bot)**2+b*f2+b*f3/bot+(b*f2/bot)**2)/bot,6*(b*f2)**2/bot**4+2*b*f3/bot**3
    ui,uzi=bounds(bi,2,4,8);uo,uzo=bounds(bo,8,360,52000)
    # Native rotating-frame second derivative bounds of the two position differences.
    ddi=p*(bi+2*bi)+p*bi;ddo=R*(bo+8*bo)+iv.pi*R*bo/6
    limits=[]
    for k,(ci,co,cai,czi,cao,czo) in enumerate(cols):
        second=sum(abs(T[n][k])*(2*m)**2 for n,(_,m,c,tag) in enumerate(fourier))
        second+=abs(ci)*ddi+abs(co)*ddo+abs(cai)*ui+abs(czi)*uzi+abs(cao)*uo+abs(czo)*uzo
        # Error of vector-valued linear interpolation, measured in Euclidean norm.
        limit=sup[k]+second*h*h/8;limits.append(limit)
    print('grid',N,'radius upper',float(R.b),'node upper',[float(v.b) for v in sup],
          'interval supremum upper',[float(v.b) for v in limits],flush=True)
    for v in limits:assert v<2
    print('all five native vector suprema < 2',flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--angles',type=int,default=768);p=a.parse_args()
    assert p.angles%3==0
    data(p.angles)
