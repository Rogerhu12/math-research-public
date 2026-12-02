"""Two independently neutral primary modes and deforming analytic constant-speed cylinder cuffs."""
import argparse
import hashlib
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.interpolate import make_interp_spline

PAR=np.array([-.4448499455481412,.3611263212249223,.8113252411180616,.7743037691375688])
P=.17
HEIGHT=.20
M=np.array([3,12])
AMP3=.000575
OUTER12=.0005


def prof(y):
    B0,B2,d,k=PAR
    yy=np.asarray(y)
    left=yy<=.5
    v=np.where(left,2*np.pi*yy,2*np.pi*(yy-.5))
    s,c=np.sin(v),np.cos(v)
    add=d+k*c+c*c
    phi=np.pi*yy**2*(3-2*yy)+np.where(left,0.,s**3*add)
    phip=6*np.pi*yy*(1-yy)+np.where(left,0.,2*np.pi*s*s*(3*c*add-s*s*(k+2*c)))
    pp2=6*np.pi*(1-2*yy)+np.where(left,0.,(2*np.pi)**2*(d*(6*s*c*c-3*s**3)+k*(6*s*c**3-10*s**3*c)+6*s*c**4-17*s**3*c*c+2*s**5))
    factor=np.where(left,np.exp(s*s*(B0+B2*c*c)),1.)
    ell=(.6+.1*np.hypot(phip,.5))*factor
    dlog=np.where(left,4*np.pi*s*c*(B0+B2*c*c-B2*s*s),0.)
    ellp=.1*phip*pp2*factor/np.hypot(phip,.5)+ell*dlog
    return phi,ell,phip,ellp


def shoot(y):
    r=P+quad(lambda t:prof(t)[1]*np.sin(prof(t)[0]),0,.5,epsabs=2e-13)[0]
    ph,L,pp,_=prof(.5)
    table=np.zeros((len(y),5))
    table[y==.5]=[r,0,1,0,1]
    def rhs(t,w):
        ph,ell,*_=prof(t)
        s,c=np.sin(ph),np.cos(ph)
        out=[ell*s]
        for m,A,H in zip(M,w[1::2],w[2::2]):
            ap=-ell*((m*m-1)*s*A+m*m*c*H)/w[0]
            out.extend((ap,-s/c*ap))
        return out
    for sg in (-1,1):
        e=sg*2e-7
        v=[r+L*e]
        for m in M:
            v.extend((L*m*m*pp/r*e*e/2,1+L*m*m*e/r+L**2*m*m*(m*m-1)*e**2/(4*r*r)))
        sol=solve_ivp(rhs,(.5+e,.5+.5*sg),v,method='DOP853',rtol=5e-12,atol=1e-14,
                      max_step=1/384,dense_output=True)
        if not sol.success:
            raise ValueError(sol.message)
        i=sg*(y-.5)>0
        table[i]=sol.sol(y[i]).T
    return table


def split(w):
    n=len(w)
    return np.stack((-w[:,1],w[:,0],np.zeros(n)),axis=1)


def harmonics(c,u,theta,order):
    z=np.zeros((len(u),3))
    for i,m in enumerate(M):
        phase=m*u+(theta if i==1 else 0.)+order*np.pi/2
        z+=m**order*c[3*i:3*i+3]*np.c_[np.cos(phase),np.sin(phase),np.cos(phase)]
    return z


def cuff(radius,amplitudes,theta,u):
    lam=(M-1/M)*amplitudes/radius
    vv=np.arange(3072)*2*np.pi/3072
    f=lam[0]*np.sin(3*vv)+lam[1]*np.sin(12*vv+theta)
    # C' = iR exp(iu+if), and threefold rotation fixes the integration constant.
    derivative=1j*radius*np.exp(1j*(vv+f))
    coeff=np.fft.fft(derivative)/len(vv)
    k=np.fft.fftfreq(len(vv),d=1/len(vv)).astype(int)
    ix=(k!=0)&(abs(k)<=150)&((k-1)%3==0)
    position=np.exp(1j*u[:,None]*k[ix])@(coeff[ix]/(1j*k[ix]))
    f=lam[0]*np.sin(3*u)+lam[1]*np.sin(12*u+theta)
    fp=3*lam[0]*np.cos(3*u)+12*lam[1]*np.cos(12*u+theta)
    dc=1j*radius*np.exp(1j*(u+f))
    dd=-radius*(1+fp)*np.exp(1j*(u+f))
    def native(v):
        v=v*np.exp(-1j*u)
        return np.c_[v.real,v.imag,np.zeros(len(v))]
    return [native(z) for z in (position,dc,dd)],(1+fp)/radius


def cut(y,width,sg):
    s=np.clip((y if sg<0 else 1-y)/width,0,1)
    p=1-10*s**3+15*s**4-6*s**5
    v=-30*s**2*(1-s)**2/width*(-sg)
    a=-60*s*(1-s)*(1-2*s)/width**2
    return p,v,a


class Family:
    def __init__(self):
        y=np.arange(257)/256
        t=shoot(y)
        scale=[AMP3,OUTER12/t[-1,3]]
        print('parameters',PAR,'inner/outer native A,H',t[[0,-1]],'physical primary scales',scale,flush=True)
        self.rim=[P,t[-1,0]]
        arrays=[]
        for i,(m,sc) in enumerate(zip(M,scale)):
            A=t[:,1+2*i]*sc
            H=t[:,2+2*i]*sc
            H[[0,-1]]=0
            arrays.extend((A,-A/m,H))
        data=np.array(arrays).T
        zero=np.zeros(6)
        sp=make_interp_spline(y,data,k=5,bc_type=([(1,zero),(2,zero)],[(1,zero),(2,zero)]))
        sp.c[:3]=data[0]
        sp.c[-3:]=data[-1]
        self.sp=sp
        print('physical two-primary spline',hashlib.sha256(sp.c.astype('<f8').tobytes()).hexdigest(),flush=True)
        def tangent(t,_):
            ph,ell,*_=prof(t)
            return [ell*np.sin(ph),ell*np.cos(ph)]
        self.rz=solve_ivp(tangent,(0,1),[P,HEIGHT],method='DOP853',rtol=5e-14,atol=1e-14,
                          max_step=1/512,dense_output=True).sol
        self.rim[1]=self.rz(1)[0]

    def windows(self,u,theta):
        out=[]
        for i,rr in enumerate(self.rim):
            c=self.sp(float(i))
            v=harmonics(c,u,theta,0)+[rr,0,0]
            p=harmonics(c,u,theta,1)
            old=[v,p+split(v),harmonics(c,u,theta,2)+2*split(p)+split(split(v))]
            real,k=cuff(rr,c[[0,3]],theta,u)
            out.append([a-b for a,b in zip(real,old)])
        return out

    def jets(self,y,u,theta,w):
        r,z=self.rz(y)
        ph,ell,pp,ellp=prof(y)
        s,c=np.sin(ph),np.cos(ph)
        base=([r,0,z],[ell*s,0,ell*c],[ellp*s+ell*c*pp,0,ellp*c-ell*s*pp])
        cf=[self.sp(y,nu=j) for j in range(3)]
        x,xy,xyy=[harmonics(v,u,theta,0)+v0 for v,v0 in zip(cf,base)]
        ju=harmonics(cf[0],u,theta,1)
        xu=ju+split(x)
        xyu=harmonics(cf[1],u,theta,1)+split(xy)
        xuu=harmonics(cf[0],u,theta,2)+2*split(ju)+split(split(x))
        jets=[x,xy,xu,xyy,xyu,xuu]
        for i,sw in enumerate(w):
            h,h1,h2=cut(y,.35 if i==0 else .30,2*i-1)
            d,e,f=sw
            for a,bb in zip(jets,(h*d,h1*d,h*e,h2*d,h1*e,h*f)):
                a+=bb
        return jets


def forms(j):
    x,a,b,aa,ab,bb=j
    dot=lambda a,b:np.sum(a*b,axis=1)
    E,F,G=dot(a,a),dot(a,b),dot(b,b)
    det=E*G-F*F
    N=np.cross(a,b)/np.sqrt(det)[:,None]
    l,m,n=(dot(N,v) for v in (aa,ab,bb))
    tr=(G*l+E*n-2*F*m)/det
    cur=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(l*n-m*m)/det)))/2
    return np.array((E,F,G)),cur,(l*n-m*m)/det


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--ny',type=int,default=257)
    p.add_argument('--nu',type=int,default=144)
    opt=p.parse_args()
    family=Family()
    y=np.unique(np.r_[(np.arange(opt.ny)+.271)/opt.ny,0,.35,.5,.7,1])
    u=2*np.pi*(np.arange(opt.nu)+.317)/opt.nu
    zero=family.windows(u,0.)
    baseline=[forms(family.jets(t,u,0.,zero))[0] for t in y]
    start=cuff(family.rim[1],family.sp(1)[[0,3]],0.,np.array([0.]))[0][0][0,:2]
    end=cuff(family.rim[1],family.sp(1)[[0,3]],np.pi,np.array([np.pi/3]))[0][0][0,:2]
    print('outer true constant-speed material triple displacement',abs(np.linalg.norm(start)-np.linalg.norm(end)),flush=True)
    for f in (0.,.125,.25,.5,.75,1.):
        angle=f*np.pi/3
        theta=f*np.pi
        w=family.windows(u+angle,theta)
        metricmax=0.;curmax=0.;normmax=0.;zmin=2.;hot=None
        for t,g in zip(y,baseline):
            j=family.jets(t,u+angle,theta,w)
            forms_now,cur,_=forms(j)
            # Generalized eigenvalues relative to the complete native material g0.
            E,F,G=g
            e,ff,gg=forms_now-g
            det=E*G-F*F
            tr=(G*e+E*gg-2*F*ff)/det
            val=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(e*gg-ff*ff)/det)))/2
            if val.max()>metricmax:
                metricmax=val.max();hot=(t,u[val.argmax()])
            curmax=max(curmax,cur.max())
            normmax=max(normmax,np.linalg.norm(j[0],axis=1).max())
            zmin=min(zmin,j[0][:,2].min())
        native=2*np.pi*np.arange(4096)/4096
        ks=[cuff(rr,family.sp(float(i))[[0,3]],theta,native)[1] for i,rr in enumerate(family.rim)]
        print('phase, full own g0 peak, hot, sampled DcurvatureZ, waist k ranges',f,metricmax,hot,2*normmax,curmax,zmin,
              [(float(v.min()),float(v.max())) for v in ks],flush=True)


if __name__=='__main__':
    main()
