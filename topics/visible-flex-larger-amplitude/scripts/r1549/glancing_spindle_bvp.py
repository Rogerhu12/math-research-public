"""A free terminal flat circle with a genuine vanishing and sign-changing curvature tail.
Develop the complete stationary-radius annulus inward from the flat mouth.
The fitted incoming cap has one proper rigid pose for its full physical rim.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad,cumulative_simpson
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from spindle_low_p import disk
from spindle_true_mixed_cauchy import stepjet,dtheta,dot,norm
from actual_spherical_cylinder import dmat

def cut(x):
    return stepjet(x)[0]

def integrate_gate(a,b,fun):
    if a>=b:return 0.
    return quad(fun,a,b,epsabs=1e-13,epsrel=1e-12,limit=100)[0]

def sine_slope(r,e,R,top,cone):
    d=1/np.sin(e);t0=1/d;germ=.004
    d1=2*d*(top-(1+germ)/d)
    assert d1>0
    u=r-1
    if u<=germ:return r/d,1/d
    u-=germ
    if u<d1:
        v=u/d1
        return (1+germ)/d+d1/d*integrate_gate(0,v,lambda x:1-cut(x)),(1-cut(v))/d
    u-=d1
    if u<=cone:return top,0.
    u-=cone
    outer=.023;D=R-1-germ-d1-cone-outer
    if u>=D:return 0.,0.
    x=u/D;h=.10
    kernel=lambda y:cut(y/h)*cut((1-y)/h)
    area=1-h;t=top*integrate_gate(x,1,kernel)/area;tp=-top*kernel(x)/(D*area)
    # The rapidly oscillating true tail has infinitely many alternating signs
    # of its derivative near the open flat cuff, while t and every jet vanish.
    if x>.92 and t>0:
        z=(1-x)/.08;chi,cp,_=stepjet((1-z)/.65);A=.018
        phase=3/z**2;scale=1+A*chi*np.sin(phase)
        ds=A*(cp*np.sin(phase)/(.65*.08)+chi*np.cos(phase)*6/(.08*z**3))/D
        return t*scale,tp*scale+t*ds
    return t,tp

def spindle(e,b,sc,q):
    d=1/np.sin(e);sl0=np.sin(sc);y0=np.cos(sc)
    def rim(l):
        sx=np.cos(l)*sl0+np.sin(l)*np.cos(q)*y0;sy=np.sin(l)*np.sin(q)
        y=np.cos(l)*y0-np.sin(l)*np.cos(q)*sl0;sl=np.hypot(sx,sy);vv=np.sqrt(1-b*b*y*y)
        ph=np.arctan2(sy,sx)/b;v0=np.sqrt(1-b*b*y0*y0)
        S=np.stack((b*y*np.cos(ph),b*y*np.sin(ph),vv),axis=1)
        C=np.stack((-np.sin(ph),np.cos(ph),0*q),axis=1)
        O=np.array([[b*y0,0,v0],[0,1,0],[v0,0,-b*y0]])
        S=S@O.T;C=C@O.T
        su=(np.sin(l)*y0+np.cos(l)*np.cos(q)*sl0)/sl
        cu=(sx*np.cos(l)*np.sin(q)-sy*(-np.sin(l)*sl0+np.cos(l)*np.cos(q)*y0))/sl
        U=su[:,None]*S+cu[:,None]*C;T=-cu[:,None]*S+su[:,None]*C;N=np.cross(U,T)
        k1=b*sl/(d*vv);k2=vv/(d*b*sl)
        n=-(k1*cu**2+k2*su**2);m=(k1-k2)*cu*su
        ell=-(k1*su**2+k2*cu**2)
        return n,m,ell,U,T,N
    return rim

def fit_pose(P,Q,source,target):
    ca=P.mean(axis=0);cb=Q.mean(axis=0);A=(P-ca).T@(Q-cb)
    for a,b in zip(source,target):A+=.28*a.T@b
    u,_,v=np.linalg.svd(A);u[:,-1]*=np.linalg.det(u@v);R=u@v
    return R,cb-ca@R

class System:
    def __init__(self,word,n,Q,J,H):
        e,b,sc,R,top,cone=word
        self.word=word;self.R=R;self.J=J;self.H=H;self.q=q=2*np.pi*np.arange(Q)/Q
        self.r=r=np.linspace(1,R,n);self.d=dr=dmat(n,1)/(R-1);self.powers=np.polynomial.legendre.legvander(2*(r-1)/(R-1)-1,H-1)
        t,tp=np.array([sine_slope(z,e,R,top,cone) for z in r]).T
        self.t=t[:,None];self.tp=tp[:,None];self.p=np.sqrt(1-self.t**2)
        self.proper=cumulative_simpson(1/self.p[:,0],x=r,initial=0.)
        self.src=spindle(e,b,sc,q)
        self.sp0=self.src(e)
        P,N,_,_=disk(e,b,sc,2,Q);self.points=P.reshape(2,Q,3)[-1]
        cosang=np.cos(np.arange(J+1)[:,None]*q);sinang=np.sin(np.arange(1,J+1)[:,None]*q)
        self.ca=cosang;self.sa=sinang
        gd=np.array([1-cut((z-1-.003)/.065) for z in r])[:,None];D=1/np.sin(e)
        vf=[];bb=[]
        for z in r:
            n,m,*_=self.src(np.arcsin(min(np.sin(e+.04),z/D)));vf.append(np.log(-D*n));bb.append(m/n)
        self.vin=np.array(vf)*gd;self.bin=np.array(bb)*gd;self.free=1-gd
        self.rad=np.column_stack((np.cos(q),np.sin(q),0*q));self.tan=np.column_stack((-np.sin(q),np.cos(q),0*q))
        self.normal=np.tile([0.,0.,1.],(Q,1));self.nvar=H*(2*J+1)+J+1
    def dQ(self,x):
        return np.stack([dtheta(z) for z in x])
    def calc(self,a,price=False):
        h,j=self.H,self.J;i=h*(j+1);k=i+h*j
        v=self.vin+self.free*(self.powers@a[:i].reshape(h,j+1)@self.ca)
        B=self.bin+self.free*(self.powers@a[i:k].reshape(h,j)@self.sa)
        # True angular powers, not just a finite Fourier height at the glancing end.
        u=(self.r-1)/(self.R-1);gate=np.array([cut((x-.60)/.25) for x in u])
        gam=1+.55*gate[:,None]*np.tanh((a[k:]@self.ca)[None,:])
        t=self.t;r=self.r[:,None];p=self.p
        logt=np.log(np.maximum(t,1e-280))
        n=-np.exp(v+gam*logt)/r;m=n*B
        ell=-self.tp*np.exp(-v+(1-gam)*logt)+n*B*B
        n=np.where(t>0,n,0.);m=np.where(t>0,m,0.);ell=np.where(t>0,ell,0.)
        cd1=p*(self.d@(r*n))-self.dQ(m)-p*ell
        cd2=p*(self.d@(r*r*m))-r*self.dQ(ell)
        formC=abs((ell+n)/2)+np.sqrt(((ell-n)/2)**2+m*m)
        X=self.R*self.rad;F=np.stack((self.rad,self.tan,self.normal),axis=-1)
        xx=[X.copy()];uu=[F[:,:,0].copy()];tt=[F[:,:,1].copy()];nn=[F[:,:,2].copy()]
        eye=np.broadcast_to([1.,0.,0.],X.shape)
        for l in range(len(r)-2,-1,-1):
            ds=self.proper[l]-self.proper[l+1]
            rv=ds*np.column_stack(((m[l]+m[l+1])/2,-(ell[l]+ell[l+1])/2,0*self.q))
            mod=norm(rv);coef=.5*np.sinc(mod/(2*np.pi))**2
            beta=np.where(mod<.02,1/6-mod**2/120+mod**4/5040,(1-np.sinc(mod/np.pi))/np.maximum(1e-18,mod**2))
            cross=np.cross(rv,eye);U=eye+coef[:,None]*cross+beta[:,None]*np.cross(rv,cross)
            X=X+ds*np.einsum('qij,qj->qi',F,U);F=F@Rotation.from_rotvec(rv).as_matrix()
            xx.append(X.copy());uu.append(F[:,:,0].copy());tt.append(F[:,:,1].copy());nn.append(F[:,:,2].copy())
        X,U,T,NN=[np.array(z[::-1]) for z in [xx,uu,tt,nn]]
        V=self.dQ(X);Uq=self.dQ(U);W=self.dQ(V);Nact=np.cross(U,V);ar=np.maximum(norm(Nact),1e-14);Nact=Nact/ar[:,:,None]
        E=dot(U,U);F=dot(U,V)/r;G=dot(V,V)/r**2;det=E*G-F*F
        A=ell*dot(Nact,NN);M=dot(Nact,Uq)/r;C=dot(Nact,W)/r**2
        hh=(A*G+C*E-2*M*F)/(2*np.maximum(det,1e-14));pr=abs(hh)+np.sqrt(np.maximum(0,hh*hh-(A*C-M*M)/np.maximum(det,1e-14)))
        n0,m0,l0,U0,T0,N0=self.sp0
        R,Z=fit_pose(self.points,X[0],[U0,T0,N0],[U[0],T[0],NN[0]])
        parts=[X[0]-self.points@R-Z,U[0]-U0@R,V[0]-T0@R,
               ell[0,:,None]*NN[0]-l0[:,None]*(N0@R),Uq[0]-(np.cos(self.word[0])*T0+m0[:,None]*N0)@R,
               W[0]-(-np.cos(self.word[0])*U0+n0[:,None]*N0)@R]
        if price:
            return dict(word=list(self.word),proper=float(self.proper[-1]),E=float(np.max(abs(E-1))),F=float(np.max(abs(F))),
                       G=float(np.max(abs(G-1))),realC=float(pr.max()),formalC=float(formC.max()),minArea=float(np.min(ar)),
                       codazzi=[float(np.max(abs(c))) for c in [cd1,cd2]],seam=[float(np.max(norm(z))) for z in parts],
                       inferredPole=Z.tolist(),inferredPoleNormal=(np.array([0,0,1])@R).tolist(),
                       maxRefC=float(np.max(np.maximum(abs(self.tp),self.t/r))))
        w=np.sqrt(len(r));out=[.85*np.arcsinh(cd1),.85*np.arcsinh(cd2)/r,F,G-1,.16*np.arcsinh(np.maximum(0,pr-1.95)),
                                .18*np.maximum(0,formC-1.95)]
        out.extend(w*(1.4 if k<3 else .25)*z for k,z in enumerate(parts))
        return np.concatenate([x.ravel() for x in out]+[.009*a])

def main():
    rows=[]
    for e,b,sc in [(1.2,.965,np.pi/2+.105),(1.11,.982,np.pi/2+.04)]:
        for R,top,cone in [(1.75,.972,.13),(1.98,.987,.25),(2.18,.995,.35)]:
            word=(e,b,sc,R,top,cone)
            for Q,n,J,h,bud in [(32,37,4,3,24),(48,57,6,4,30)]:
                M=System(word,n,Q,J,h);A=System(word,139,128,J,h)
                zero=np.zeros(M.nvar);z=least_squares(M.calc,zero,bounds=(-1.25,1.25),max_nfev=bud,
                                    ftol=1e-10,xtol=1e-10,gtol=1e-10)
                d=dict(Q=Q,N=n,J=J,H=h,budget=bud,nfev=int(z.nfev),status=int(z.status),nvar=M.nvar,
                       zero=A.calc(zero,True),coarse=M.calc(z.x,True),fine=A.calc(z.x,True))
                rows.append(dict(d,controls=z.x.tolist()));print('GLANCING_RIM '+json.dumps(d),flush=True)
    Path('full_glancing_rim.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
