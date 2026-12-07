"""Nonlinear shape coordinates on the two complete periodic saddle shoulders.

Initial normal-angle perturbations are supported strictly inside each strong
arc. Two compensating angles hold both endpoint position coordinates fixed.
The auxiliary regular Cauchy development contains the exact domain of
dependence of the changed arc and agrees with the original complete field on
an open surrounding strip. The external material chart keeps the original
taper and the original circular panel seat. A true quintic angular zero collar
lies outside the exact changed domain of dependence; it also removes the
finite Fourier remainder smoothly before the numerical active-set boundary.
"""
import os
import numpy as np
from numpy.polynomial.legendre import leggauss

def _bump(s,l,r):
    u=(s-l)/(r-l);inside=(u>0)&(u<1);v=np.clip(u,0,1);q=4*v*(1-v)
    return q**8,np.where(inside,32*q**7*(1-2*v)/(r-l),0.)

def _angles(s,half):
    t=np.abs(s);u=t/half;w=np.maximum(1-u*u,0.)
    theta=s*(1-.08*w**6)
    k=1-.08*w**5*(1-13*u*u)
    u=t/.48;w=np.maximum(1-u*u,0.);f=t*w**8;fp=w**7*(1-17*u*u)
    b,db=_bump(t,.36,1.12);bb=.2*(2*(t-.36)/.76-1)
    c,dc=_bump(t,.16,.63);d,dd=_bump(t,.75,1.20)
    B=np.stack([f,b*bb,c,d],axis=-1)*np.sign(s)[...,None]
    Bp=np.stack([fp,db*bb+b*(.4/.76),dc,dd],axis=-1)
    return theta,k,B,Bp

def _gauss(s,n=30):
    cuts=np.array([0.,.16,.36,.48,.63,.75,1.12,1.20]);x,w=leggauss(n)
    s=np.asarray(s).reshape(-1);mag=abs(s);bounds=np.minimum(mag[:,None],cuts[None,:])
    bounds=np.c_[bounds,mag]
    d=np.diff(bounds,axis=1)/2
    nodes=(bounds[:,:-1,None]+d[:,:,None]*(x+1))*np.sign(s)[:,None,None]
    weights=d[:,:,None]*w*np.sign(s)[:,None,None]
    return nodes.reshape(len(s),-1),weights.reshape(len(s),-1)

class _AngleFamily:
    def __init__(self,P,alpha,beta):
        self.half=P/4-3.22
        x,w=_gauss([1.2]);th,k,B,dB=_angles(x[0],self.half);w=w[0]
        c=np.array([alpha,beta,0.,0.])
        for i in range(12):
            z=th+B@c;dt=B@c
            # Difference-of-angle identities retain the small endpoint defect.
            res=np.array([np.sum(w*2*np.cos(th+dt/2)*np.sin(dt/2)),
                          -np.sum(w*2*np.sin(th+dt/2)*np.sin(dt/2))])
            jac=np.stack([w*np.cos(z),-w*np.sin(z)])@B
            if np.max(abs(res))<3e-15:break
            c[2:]-=np.linalg.solve(jac[:,2:],res)
        if np.max(abs(res))>3e-13 or abs(np.linalg.det(jac[:,2:]))<.004:
            raise ValueError("The two geometric closure corrections left their regular branch")
        self.coef=c
        self.derivative=np.vstack([np.eye(2),-np.linalg.solve(jac[:,2:],jac[:,:2])])
        self.closure_error=res;self.closure_derivative=jac@self.derivative
        self.determinant=float(np.linalg.det(jac[:,2:]))
    def field(self,s):
        t,k,B,Bp=_angles(s,self.half)
        return np.stack([t+B@self.coef,*(B@self.derivative).T],axis=-1),np.stack([k+Bp@self.coef,*(Bp@self.derivative).T],axis=-1)
    def position(self,s):
        nodes,w=_gauss(s);th,k=self.field(nodes.ravel());th=th.reshape(*nodes.shape,3)
        si=np.sin(th[:,:,0]);co=np.cos(th[:,:,0])
        out=np.zeros((len(s),3,3));out[:,0,0]=np.sum(-w*si,axis=1);out[:,2,0]=np.sum(w*co,axis=1)
        out[:,0,1:]=-np.einsum("ij,ij,ijk->ik",w,co,th[:,:,1:])
        out[:,2,1:]=-np.einsum("ij,ij,ijk->ik",w,si,th[:,:,1:])
        return out

def _mul(a,b):
    val=a[...,0]*b[...,0]
    d=a*b[...,0,None]+b*a[...,0,None];d[...,0]=val
    return d

def _inv(a):
    t=1/a[...,0];b=-t[...,None]**2*a;b[...,0]=t
    return b

def _J(v):
    term=1.;J=1.;dJ=0.
    for j in range(1,7):
        term*=.12**2*v**4/((4*j)*(4*j-1));J+=term
        if v:dJ+=4*j*term/v
    return J,dJ

class _Evolution:
    def __init__(self,P,alpha,beta,n,targets):
        self.angles=_AngleFamily(P,alpha,beta)
        self.u=np.linspace(-np.pi,np.pi,n,endpoint=False);self.n=n
        th,kk=self.angles.field(self.u);tt=th[:,0];r=1/kk[:,0]
        if np.min(kk[:,0])<.84 or np.max(kk[:,0])>1.10:
            raise ValueError("The new strong arc has left its retained local branch")
        self.curvature_range=[float(np.min(kk[:,0])),float(np.max(kk[:,0]))]
        state=np.zeros((n,14,3));state[:,0]=_inv(kk)
        ct=np.cos(tt);st=np.sin(tt)
        E=state[:,2:5];V=state[:,5:8];N=state[:,8:11]
        E[:,0,0]=-st;E[:,2,0]=ct;V[:,1,0]=1.;N[:,0,0]=ct;N[:,2,0]=st
        E[:,:,1:]=-N[:,:,0,None]*th[:,None,1:]
        N[:,:,1:]=E[:,:,0,None]*th[:,None,1:]
        self.state=state;self.v=0.;self.freq=np.arange(n//2+1)
        self.dfreq=(1j*self.freq);self.dfreq[-1]=0.
        ang=np.asarray(targets)+np.pi
        self.project=np.exp(1j*ang[:,None]*self.freq)/n
        self.project[:,1:-1]*=2.
        self.start=self.angles.position(targets)
    def rhs(self,Y,v):
        p=Y[:,0];q=Y[:,1];E=Y[:,2:5];V=Y[:,5:8];N=Y[:,8:11]
        spec=np.fft.rfft(Y[:,:2],axis=0)
        grad=np.fft.irfft(spec*self.dfreq[:,None,None],n=self.n,axis=0)
        ps=grad[:,0];qs=grad[:,1];J,Jp=_J(v);A=Jp/J;d2=(.12*v)**2
        p2=_mul(p,p);q2=_mul(q,q);one=np.zeros_like(p);one[:,0]=1
        k=_inv(p);m=_mul(q,k);n=_mul(q,m)-d2*p
        Z=np.empty_like(Y)
        Z[:,0]=(_mul(q,ps)-_mul(p,qs))/J+A*_mul(p,one-q2+d2*p2)
        Z[:,1]=(_mul(q,qs)-d2*_mul(p,ps))/J-A*_mul(q,one+q2-d2*p2)
        Z[:,2:5]=-_mul(m[:,None],N);Z[:,5:8]=-_mul(n[:,None],N)
        Z[:,8:11]=_mul(m[:,None],E)+_mul(n[:,None],V);Z[:,11:14]=V
        return Z
    def advance(self,to,max_step):
        count=max(1,int(np.ceil((to-self.v)/max_step)));ds=(to-self.v)/count
        for i in range(count):
            if not ds:break
            v=self.v;Y=self.state
            a=self.rhs(Y,v);b=self.rhs(Y+ds*a/2,v+ds/2);c=self.rhs(Y+ds*b/2,v+ds/2);d=self.rhs(Y+ds*c,v+ds)
            self.state=Y+ds*(a+2*b+2*c+d)/6;self.v+=ds
        self.v=to
    def six(self):
        Y=self.state;v=self.v;J,Jp=_J(v);p=Y[:,0];q=Y[:,1]
        E=Y[:,2:5];V=Y[:,5:8];N=Y[:,8:11];X=Y[:,11:14]
        k=_inv(p);m=_mul(q,k);n=_mul(q,m)-(.12*v)**2*p
        F=np.stack([X,J*E,V,-J*Jp*V-J**2*_mul(k[:,None],N),Jp*E-J*_mul(m[:,None],N),-_mul(n[:,None],N)],axis=1)
        coeff=np.fft.rfft(F.reshape(self.n,-1),axis=0)
        out=(self.project@coeff).real.reshape(-1,6,3,3);out[:,0]+=self.start
        return out

class ReleasedStrongWaistShoulders:
    def __init__(self,cache,angular_nodes=768,max_step=.0035):
        a=np.load(cache) if isinstance(cache,(str,bytes,os.PathLike)) else cache
        self.stations=int(a["all_station_count"]);self.P=float(a["material_period"]);self.active=a["strong_station_ids"]
        self.angles=a["unique_local_material_s"];self.levels=a["unique_shoulder_v"]
        self.angle_index=a["local_angle_index"];self.level_index=a["shoulder_level_index"]
        self.tr=a["native_world_reflection"];self.dv=a["physical_v_raw_derivative"]
        self.d2v=a["physical_v_raw_second_derivative"]
        self.lookup=np.full(self.stations,-1,dtype=int);self.lookup[self.active]=np.arange(len(self.active))
        self.n=int(angular_nodes);self.step=float(max_step)
        if np.any(abs(self.angles)>=1.24+1e-12):raise ValueError("Strong material stations exceed the true angular zero collar")
        self.baseline,self.base_report=self._full(0.,0.)
        self._key=None;self._value=None;self.last_report=None
    def _full(self,a,b):
        E=_Evolution(self.P,float(a),float(b),self.n,self.angles)
        raw=[]
        for v in self.levels:
            E.advance(float(v),self.step)
            raw.append(E.six())
        F=np.asarray(raw)[self.level_index,self.angle_index]
        report=dict(correction_angles=E.angles.coef.tolist(),angular_closure=E.angles.closure_error.tolist(),
                    angular_closure_jacobian=E.angles.closure_derivative.tolist(),closure_determinant=E.angles.determinant,
                    auxiliary_curvature=E.curvature_range)
        return F,report
    def _field(self,a,b):
        key=(float(a),float(b))
        if self._key==key:return self._value
        F,self.last_report=self._full(a,b)
        D=F.copy();D[:,:,:,0]-=self.baseline[:,:,:,0]
        if a==0. and b==0.:D[:,:,:,0]=0.
        vv=self.levels[self.level_index]
        u=np.clip((vv-.105)/.175,0.,1.)
        w=(1-u)**3*(1+3*u+6*u*u);dw=-30*u*u*(1-u)**2/.175
        d2w=-60*u*(1-u)*(1-2*u)/(.175**2)
        result=D*w[:,None,None,None]
        result[:,2]+=dw[:,None,None]*D[:,0];result[:,4]+=dw[:,None,None]*D[:,1]
        result[:,5]+=2*dw[:,None,None]*D[:,2]+d2w[:,None,None]*D[:,0]
        # The exact perturbation is zero before this surrounding strip.
        # Multiplication of every six-jet slot makes the finite representation
        # C2 at |s|=1.24 as well, rather than only zeroing exterior stations.
        ss=self.angles[self.angle_index]
        u=np.clip((abs(ss)-1.215)/.025,0.,1.)
        sw=(1-u)**3*(1+3*u+6*u*u)
        dsw=-30*u*u*(1-u)**2/.025*np.sign(ss)
        d2sw=-60*u*(1-u)*(1-2*u)/(.025**2)
        before=result
        result=before*sw[:,None,None,None]
        result[:,1]+=dsw[:,None,None]*before[:,0]
        result[:,3]+=2*dsw[:,None,None]*before[:,1]+d2sw[:,None,None]*before[:,0]
        result[:,4]+=dsw[:,None,None]*before[:,2]
        result[:,5]=result[:,5]*self.dv[:,None,None]**2+result[:,2]*self.d2v[:,None,None]
        result[:,2]*=self.dv[:,None,None];result[:,4]*=self.dv[:,None,None]
        result*=self.tr[:,None,:,None]
        self._key=key;self._value=result
        return result
    def evaluate(self,alpha,beta,stations=None):
        idx=np.arange(self.stations) if stations is None else np.asarray(stations,int).reshape(-1)
        if idx.size and (idx.min()<0 or idx.max()>=self.stations):raise IndexError("invalid complete material station")
        loc=self.lookup[idx];valid=loc>=0
        out=np.zeros((len(idx),6,3,3))
        if np.any(valid):out[valid]=self._field(alpha,beta)[loc[valid]]
        return tuple(out[:,:,:,i] for i in range(3))
    def jvp(self,alpha,beta,dalpha,dbeta,stations=None):
        _,A,B=self.evaluate(alpha,beta,stations)
        return float(dalpha)*A+float(dbeta)*B
