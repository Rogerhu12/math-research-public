"""Directed root family, macroscopic material orbit and whole initial diameter on
the actual selected nonrigid closed torus. All turning and centering calculations use
the same exact binary coefficients, independent of the screening quadrature."""
import sys,math,json
import numpy as np
from flint import arb,ctx
import os,hashlib
from pathlib import Path
ctx.prec=128
vp=np.array([1.6352470111022877,0.914222060971791,-0.2320870607474939,-0.15341138918710653,0.9878768741037031,1.0405746525377746,0.0279666884158205,5.212008817013445,2.855208641428336,0.19998150013571186,0.34487165696918964,-0.0806102210681115,-0.034286973109827784,0.04939262481508607,6,0.005236458234369279,-0.5585982496875705,-0.03414464955079331,0.027617311787509837,0.012]);v=[arb(float(z)) for z in vp]
T,pt,b6,dp,aa,bb,cc,pp,off,jit,rad,gain,sw,turn,m,rq,rphase,camb,free2,d=v
M=int(vp[14]);PI=arb.pi();L=PI/2;ONE=arb(1);Z=arb(0)
def scale(a,x):return [a*y for y in x]
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def normU(a):
    z=sum(abs(x).upper()**2 for x in a).sqrt().upper()
    assert z.is_finite();return z

def hull(x,y):return x.union(y)
def sq(x):
    a=abs(x)
    l=a.lower() if a>0 else Z
    return hull(l*l,a.upper()**2)
def mag(x):return (sq(x[0])+sq(x[1])+sq(x[2])).sqrt()
def J(x):return [-x[1],x[0],Z]
def O(x,k,t):return [-k*x[1],k*x[0]-t*x[2],t*x[1]]
def rotate(x,c,s):return [c*x[0]-s*x[1],s*x[0]+c*x[1],x[2]]

def section(q,h):
    z=4*q-pp;u=z-off
    ref=arb(.43);k4=4*q-arb(.7)
    a=aa*(z.cos()+cc*(2*z+arb(.2)).cos())
    b=bb*(u.cos()+cc*(2*u-arb(.2)).cos())
    j=jit*k4.cos()
    k0=(1-h)*a+h*b+j*(PI*h).sin()
    tau=T*((2*q-pt).cos()+b6*(6*q-3*pt+dp).cos())
    kh=b-a+j*PI*(PI*h).cos()
    k=k0+arb('1.5335')-arb('.4')*h
    base=k0+arb('1.11')
    R=rad*(1+rq*(4*q-rphase).cos())
    Rq=-4*rad*rq*(4*q-rphase).sin()
    eta=gain*((1-ref)*aa*(z.sin()/4+cc*(2*z+arb(.2)).sin()/8)+ref*bb*(u.sin()/4+cc*(2*u-arb(.2)).sin()/8)+jit*(PI*ref).sin()*k4.sin()/4)+camb*z.cos()
    eq=gain*((1-ref)*a+ref*b+(PI*ref).sin()*j)-4*camb*z.sin()

    g=sw*(1+arb(.4)*(4*q).cos());gq=-sw*arb(.4)*4*(4*q).sin()
    l=free2*(z+arb(.4)).cos();lq=-4*free2*(z+arb(.4)).sin()
    A=h+arb(.2)*(PI*h).sin();Ah=1+arb(.2)*PI*(PI*h).cos()
    return tau,k,base,kh-arb('.4'),(R,Rq,eta,eq,g*A+l*h,gq*A+lq*h,g*Ah+l,gq*Ah+lq)

def mer(t,j,sec):
    R,Rq,eta,eq,f,fq,fh,fqh=sec
    if j in (0,4):
        v=arb(.08) if j==0 else -arb(.08)
        return [[Z,Z,v],[Z,Z,Z],[Z,Z,Z],[Z,Z,Z]]
    if j==2:
        width=PI*R-d;wq=PI*Rq
        a=PI*t+(ONE/2-t)*d/R
        aq=(t-ONE/2)*d*Rq/(R**2)
    else:
        width=d;wq=Z
        if j==3:t=1-t
        # increasing beta ramp and its terminal reflection
        b=t**4*(arb(5)/2-3*t+t*t)*d/R
        a=b if j==1 else PI-b
        aq=(-1 if j==1 else 1)*b*Rq/R
    s=a.sin();c=a.cos()
    dens=1+turn*c**(2*M)
    D=width*dens
    Dq=wq*dens-width*turn*2*M*c**(2*M-1)*s*aq
    m=s**3;mq=3*sq(s)*c*aq
    ang=m*f;Q=mq*f+m*fq;H=m*fh;QH=mq*fh+m*fqh

    raw=[-s*eta,-s,c];rawq=[-s*eq-c*eta*aq,-c*aq,-s*aq]
    cs=ang.cos();sn=ang.sin()
    v=scale(D,rotate(raw,cs,sn))
    vq=add(rotate(add(scale(D,rawq),scale(Dq,raw)),cs,sn),scale(Q,J(v)))
    vh=scale(H,J(v))
    vqh=add(scale(QH,J(v)),scale(H,J(vq)))
    return v,vq,vh,vqh

def grid(N):
    out=[]
    for j,n in enumerate((3,N//12,N,N//12,3)):
        for i in range(n):out.append((ONE/n,(arb(i)+arb(.5,.5))/n,j))
    return out

import zipfile
with zipfile.ZipFile("original.zip") as f:raw=f.read("trial.json")
assert hashlib.sha256(raw).hexdigest()=="66df4c0d05152c4ad2c939d54563d03b9030e3212cf87f39f8f33c4eb59101b2"
trials=json.loads(raw)['dyadic']
def freq(variant):
    for j in range(3):
        for k in range(3):
            odd=(j+variant)%2
            if not k and odd:continue
            if not (k or j):continue
            for phase in range(1+(j>0)):
                yield k,odd,2*j,phase

def mode(h,q):
    angular=1-h
    names=list(freq(h))
    coeff=trials[2*h+angular]
    assert len(coeff)==len(names)
    wp=[[Z,Z] for _ in range(5)]
    for z,(k,odd,j,p) in zip(coeff,names):
        a=j*q-p*L
        b=arb(z)/(2**26)
        wp[2*k-odd][0]-=b*k*PI*a.cos()
        wp[2*k-odd][1]-=b*j*a.sin()
    return wp

def grad(r,coef,half):
    alpha=PI*r
    c=alpha.cos();s=alpha.sin()
    if half:c,s=-c,-s
    c2=c*c-s*s;s2=2*c*s
    C=[ONE,s,c,s2,c2];S=[Z,-c,s,-c2,s2]
    return sum(z[0]*y for z,y in zip(coef,S))+h*ONE/2,sum(z[1]*y for z,y in zip(coef,C))+(1-h)/(2*PI)

def local(j,t,sec):
    R,Rq=sec[:2]
    f=arb(.08)/(1+turn)
    b=2*f+PI*R+d
    l=[Z,f,f+d,f+PI*R,f+PI*R+d][j]
    lq=PI*Rq if j>2 else Z
    w=[f,d,PI*R-d,d,f][j]
    wq=PI*Rq if j==2 else Z
    r=(l+w*t)/b
    return r,w/b,(lq+wq*t-r*PI*Rq)/b

def segment(q,nodes):
    tau,ks,base,kt,sec=section(q,arb(h))
    # Both enclosures follow from the certified R1628 root tube.
    c=(hull(arb('1.1121'),arb('1.1172')) if h else hull(arb('1.53086'),arb('1.53099')))
    k=base-arb('1.11')+c
    coef=mode(h,q)
    arr=[(dt,mer(t,j,sec)[:2],local(j,t,sec)) for dt,t,j in nodes]
    energy=basic=Z
    for half in (0,1):
        F=[[Z,Z,Z],[Z,Z,Z]]
        for dt,vals,(r,rt,rq) in (reversed(arr) if half else arr):
            X=[]
            for i in range(2):
                nxt=add(F[i],scale(dt,vals[i]))
                X.append([hull(x,y) for x,y in zip(F[i],nxt)])
                F[i]=nxt
            W=add([ONE,Z,Z],add(X[1],O(X[0],k,tau)))
            V=scale(-1,vals[0]) if half else vals[0]
            fr,fq=grad(r,coef,half)
            ft=fr*rt
            fq+=fr*rq
            vv=dot(V,V)
            assert vv>0
            a=dot(W,V)/vv
            H=mag(sub(W,scale(a,V)))/vv.sqrt()
            assert H>0
            energy+=dt*(H*sq(ft)+sq(fq-a*ft)/H)
            basic+=dt/H
    return energy,basic/(4*PI**2)

word=int(os.environ["PERIOD_TEST"])
p=14
h=word//p
Q=2520;N=2160
grid1=grid(N)
v=[Z,Z]
for i in range(word%p,Q,p):
    a=L*i/Q;b=L*(i+1)/Q
    v=add(v,scale((b-a)*4,segment(hull(a,b),grid1)))
out=dict(word=word,h=h,Q=Q,N=N,upper=[str(x.upper()) for x in v],lower=[str(x.lower()) for x in v])
print("PERIOD",json.dumps(out))
data=json.dumps(out).encode()
Path("integral.json").write_bytes(data)
print("DIGEST","integral.json",len(data),hashlib.sha256(data).hexdigest())
