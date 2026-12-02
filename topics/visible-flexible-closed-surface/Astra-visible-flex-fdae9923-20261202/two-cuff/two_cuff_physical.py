"""Closed two-cuff torus jets with fixed cubic traces and a nested Legendre shell."""
from functools import lru_cache
import numpy as np
from numpy.polynomial import Legendre, Polynomial
from scipy.special import roots_legendre, jv
from two_arc_outer_cuff import cuff

P, BI, H = .70,.23,.11

def phase(y,w):
    def chi(x):
        q=np.clip(2*x-1,0,1)
        return 1-10*q**3+15*q**4-6*q**5, (-60*q**2+120*q**3-60*q**4)*((x>.5)&(x<1))
    f=np.pi*y*y*(3-2*y);df=6*np.pi*y*(1-y)
    if w:
        a,ap=chi(y/w);b,bp=chi((1-y)/w)
        f+=4*np.pi*(-y*y*a+(1-y)**2*b)
        df+=4*np.pi*(-2*y*a-y*y*ap/w-2*(1-y)*b-(1-y)**2*bp/w)
    return f,df

def meridian(y,length,width):
    nodes,weights=roots_legendre(28)
    cuts=sorted(set([0,width/2,width,1-width,1-width/2,1]))
    r=np.full_like(y,P);z=np.full_like(y,H)
    for l,h in zip(cuts,cuts[1:]):
        d=np.clip(y-l,0,h-l)
        t=l+d[:,None]*(nodes+1)/2
        f,_=phase(t,width)
        r+=length*d*(np.sin(f)@weights)/2
        z+=length*d*(np.cos(f)@weights)/2
    f,df=phase(y,width)
    return r,z,length*np.sin(f),length*np.cos(f),length*df*np.cos(f),-length*df*np.sin(f)

def xyz(a):
    return np.stack((a.real,a.imag,0*a.real),axis=-1)

def rot(a):
    return np.stack((-a[...,1],a[...,0],0*a[...,0]),axis=-1)

def inner(u):
    k=np.arange(-14,15);a=P*jv(k,BI)/(1+2*k)
    phase=np.exp(2j*u[:,None]*k[None,:])
    return xyz(phase@a-P),xyz(phase@(2j*k*a)),xyz(phase@(-(2*k)**2*a))

def trace(u,outer,b):
    if outer:
        x=6*(np.mod(u,np.pi)-np.pi/2)/np.pi
        active=np.abs(x)<1; q=x[active];t=1/(1-q*q);e=np.exp(1-t)
        l1=-2*q*t*t;l2=-2*t*t-8*q*q*t**3;l3=-24*q*t**3-48*q**3*t**4
        out=[]
        for j,g in enumerate((q*e,(1+q*l1)*e,(2*l1+q*(l2+l1*l1))*e,(3*(l2+l1*l1)+q*(l3+3*l1*l2+l1**3))*e)):
            row=np.zeros_like(u);row[active]=g*(6/np.pi)**j;out.append(row)
        f,fp,fpp,fppp=out
    else:
        f,fp,fpp,fppp=np.sin(2*u),2*np.cos(2*u),-4*np.sin(2*u),-8*np.cos(2*u)
    k=1+b*fp;a=np.exp(1j*b*f)/k
    l1=1j*b*fp-b*fpp/k
    l2=1j*b*fpp-b*fppp/k+(b*fpp/k)**2
    return xyz(a),xyz(a*l1),xyz(a*(l1*l1+l2))

def keys(radial,angular):
    return [(j,m,c) for j in range(radial) for m in range(angular+1) for c in range(3) if c!=1 or m>0]

class Shell:
    """Instantiate for one radial block. World derivatives are in the moving frame."""
    def __init__(self,jmax,mmax,y,u,length=2.2,width=.08,b=.02):
        self.y,self.u,self.length=y,u,length
        self.keys=keys(jmax,mmax);n=len(self.keys)
        r,z,ry,zy,ryy,zyy=meridian(y,length,width)
        R=meridian(np.array([1.]),length,width)[0][0]
        base=lambda a,c:np.broadcast_to(np.stack((a,0*a,c),axis=-1)[:,None,:],(len(y),len(u),3)).copy()
        x=base(r,z);v=base(ry,zy);vv=base(ryy,zyy)
        self.base=[x,v,rot(x),vv,rot(v),rot(rot(x))]
        def add(g,ws):
            a,az,azz=ws; aw=az+rot(a); aww=azz+2*rot(az)+rot(rot(a))
            p=g(y)[:,None,None];p1=g.deriv()(y)[:,None,None];p2=g.deriv(2)(y)[:,None,None]
            for dest,rad,ang in zip(self.base,(p,p1,p,p2,p1,p),(a,a,aw,a,aw,aww)):dest+=rad*ang
        q=Polynomial([1,0,0,-10,15,-6]);yi=Polynomial([0,1]);yo=Polynomial([1,-1])
        i=inner(u);o=cuff(R,b,u,order=96,mirror=True)[:3]
        add(q,i);add(Polynomial([1])-q,o)
        lam=length*np.pi*(-1/3 if width else 1)
        ti=trace(u,False,BI);to=trace(u,True,b)
        er=np.zeros_like(i[0]);er[:,0]=1
        di=[];do=[]
        for k in range(3):
            ref=er if k==0 else 0
            di.append(lam*(ti[k]-ref)+10*(i[k]-o[k]))
            do.append(-lam*(to[k]-ref)+10*(o[k]-i[k]))
        add(yi**3*yo**8,di);add(yi**8*yo**3,do)
        self.r=r[:,None]
        self.J=[np.empty((len(y),len(u),3,n)) for _ in range(6)]
        t=y*(1-y);td=1-2*y
        w=256*t**4;wd=1024*t**3*td;wdd=256*(12*t*t*td*td-8*t**3)
        pl=[]
        for j in range(jmax):
            f=Legendre.basis(j)
            a=f(2*y-1);ad=2*f.deriv()(2*y-1);add2=4*f.deriv(2)(2*y-1)
            pl.append((w*a,wd*a+w*ad,wdd*a+2*wd*ad+w*add2))
        for col,(j,m,c) in enumerate(self.keys):
            a,ad,add2=pl[j];v=np.zeros((len(u),3));vu=v.copy()
            if c==1:v[:,c]=np.sin(2*m*u);vu[:,c]=2*m*np.cos(2*m*u)
            else:v[:,c]=np.cos(2*m*u);vu[:,c]=-2*m*np.sin(2*m*u)
            fw=vu+rot(v);fww=-(2*m)**2*v+2*rot(vu)+rot(rot(v))
            for dest,rad,ang in zip(self.J,(a,ad,a,add2,ad,a),(v,v,fw,v,fw,fww)):dest[:,:,:,col]=rad[:,None,None]*ang
    def fields(self,coef):
        return [base+J@coef for base,J in zip(self.base,self.J)]

if __name__=='__main__':
    y=np.array([0.,.25,.5,.75,1.]);u=np.arange(31)*np.pi/31
    model=Shell(12,5,y,u)
    coef=np.zeros(len(model.keys));x,v,w,vv,vw,ww=model.fields(coef)
    R=meridian(np.array([1.]),2.2,.08)[0][0]
    print('control_count',len(coef),'outer_radius',R)
    print('seam speeds',np.linalg.norm(w[0],axis=-1).min(),np.linalg.norm(w[-1],axis=-1).min())
    print('seam radial acceleration',np.abs(vv[[0,-1]]).max())
