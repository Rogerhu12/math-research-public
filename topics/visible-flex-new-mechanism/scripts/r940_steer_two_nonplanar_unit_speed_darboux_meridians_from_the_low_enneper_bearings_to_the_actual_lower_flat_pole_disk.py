"""Two nonplanar, half-turn-related unit-speed Fermi rays with physical balls and endpoint frames."""
import json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree,distance
from scipy.optimize import least_squares
import template as mother
Q=1.15;RAD=.49;A=.25;H=-2.5;MAX=2.032
ROT=np.diag([-1.,-1.,1.]);OUT=Path('out')
def curve_core(n,nt):
    rr,th=np.meshgrid(np.linspace(0,Q,n),2*np.pi*np.arange(nt)/nt,indexing='ij')
    W,N=mother.enneper(rr,th)
    x=W[0];X=np.vstack((x[0,:1],x[1:].reshape(-1,3)));Nt=np.vstack((N[0,:1],N[1:].reshape(-1,3)))
    rr,th=np.meshgrid(np.linspace(0,A,6),2*np.pi*np.arange(nt//2)/(nt//2),indexing='ij')
    d=np.stack((rr*np.cos(th),rr*np.sin(th),rr*0+H),axis=-1)
    d=np.vstack((d[0,:1],d[1:].reshape(-1,3)));dn=0*d;dn[:,2]=-1
    return np.vstack((X,d)),np.vstack((Nt,dn))
def skew(v):
    a=np.zeros(v.shape[:-1]+(3,3),dtype=v.dtype)
    a[...,0,1]=-v[...,2];a[...,0,2]=v[...,1];a[...,1,0]=v[...,2]
    a[...,1,2]=-v[...,0];a[...,2,0]=-v[...,1];a[...,2,1]=v[...,0]
    return a
def steps(k,m,h):
    vec=np.stack((m,-k,k*0),axis=-1)*h
    W=skew(vec);u=np.einsum('ij,ij->i',vec,vec);W2=W@W
    def poly(s):
        a=np.array([(-1)**j/math.factorial(2*j+s) for j in range(9)],float)
        return np.polynomial.polynomial.polyval(u,a)[:,None,None]
    p,q,r=map(poly,(1,2,3));I=np.eye(3)
    E=I+p*W+q*W2;J=I+q*W+r*W2
    V=np.zeros((len(k),4,4),dtype=vec.dtype);V[:,:3,:3]=E;V[:,:3,3]=h*J[:,:,0];V[:,3,3]=1
    return V
class MaterialRod:
    def __init__(self,n,num,L,az=0.,dense=False):
        self.n=n;self.K=num;self.L=L;self.nvar=2*(num-2);self.eye=np.eye(self.nvar);self.az=az
        B=BSpline(np.r_[np.zeros(4),np.arange(1,num-3)/(num-3),np.ones(4)],np.eye(num),3)
        self.B=B((np.arange(n)+.5)/n)
        theta=np.array([np.pi/2]);W,N=mother.enneper(Q,theta);W=W[:,0,:];N=N[0]
        frame=np.stack((W[1],W[2]/np.linalg.norm(W[2]),N),axis=1)
        self.ini=np.eye(4);self.ini[:3,:3]=frame;self.ini[:3,3]=W[0]
        kn=np.array([W[3]@N,W[4]@N/np.linalg.norm(W[2])]);self.w0=kn/np.sqrt(MAX*MAX-kn@kn)
        V=mother.outer(A,H,theta+az)[:,0,:]
        self.goal=np.eye(4);self.goal[:3,3]=V[0]
        self.goal[:3,:3]=np.stack((V[1],V[2]/np.linalg.norm(V[2]),[0.,0.,-1.]),axis=1)
        self.hard,self.hN=curve_core(25 if dense else 11,104 if dense else 40)
    def integrate(self,x):
        c=np.vstack((self.w0,x.reshape(-1,2),np.zeros(2)))
        v=self.B@c
        d=1+np.einsum('ij,ij->i',v,v);k=MAX*v/np.sqrt(d[:,None])
        K=MAX*(np.eye(2)[None,:,:]/np.sqrt(d[:,None,None])-v[:,:,None]*v[:,None,:]/d[:,None,None]**1.5)
        M=steps(*k.T,self.L/self.n)
        deriv=[]
        for i in range(2):
            t=k.astype(complex);t[:,i]+=1e-25j;deriv.append(steps(*t.T,self.L/self.n).imag/1e-25)
        MC=np.einsum('gnij,ngh->nhij',np.stack(deriv),K)
        state=[self.ini.copy()];jac=[np.zeros((self.nvar,4,4))];b=self.B[:,1:-1]
        for i in range(self.n):
            g=state[-1];j=jac[-1]
            l=g@MC[i];extra=(b[i,:,None,None,None]*l[None,:,:,:]).reshape(-1,4,4)
            jac.append(j@M[i]+extra);state.append(g@M[i])
        return np.array(state),np.array(jac),k
    def evaluate(self,x,phase,save=False):
        G,J,k=self.integrate(x);n=len(G);X=G[:,:3,3];N=G[:,:3,2];dx=J[:,:,:3,3].transpose(0,2,1);dn=J[:,:,:3,2].transpose(0,2,1)
        Y=np.vstack((X,X@ROT,self.hard));B=np.vstack((N,N@ROT,self.hN));T=len(Y);nv=self.nvar
        Z=np.zeros((len(self.hard),3,nv));dY=np.concatenate((dx,np.einsum('ab,nbk->nak',ROT,dx),Z));dB=np.concatenate((dn,np.einsum('ab,nbk->nak',ROT,dn),Z))
        I=np.arange(T);mi=Y-RAD*B;po=Y+RAD*B
        dm=dY-RAD*dB;dp=dY+RAD*dB
        residual=[];deriv=[];diag={}
        def linear(r,j,w):
            residual.append(w*np.ravel(r));deriv.append(w*j.reshape(-1,nv))
        wgoal,wb,wd,wsm=phase
        err=G[-1,:3,:]-self.goal[:3,:];goalj=J[-1,:,:3,:].transpose(1,2,0)
        linear(err,goalj,wgoal);diag['end_position']=np.linalg.norm(err[:,3]);diag['end_frame']=np.linalg.norm(err[:,:3]);diag['max_kn']=np.linalg.norm(k,axis=1).max()
        def ball(name,src,tgt,ds,dt,dist,cap):
            j=cKDTree(tgt).query(src,k=1)[1];v=src-tgt[j]
            value=(dist**2-np.einsum('ij,ij->i',v,v))/(2*dist)
            D=-np.einsum('ij,ijk->ik',v,ds-dt[j])/dist
            weight=wb/np.sqrt(n);turn=(value>0)[:,None]
            linear(np.maximum(value,0),turn*D,weight);i=int(np.argmax(value));diag[name]=[float(value[i]),i,int(j[i])]
        for ss,ds,name in [(po,dp,'plus'),(mi,dm,'minus')]:
            ball(name,ss,Y,ds,dY,RAD,RAD)
        ball('cross_plus',po,mi,dp,dm,2*RAD,RAD);ball('cross_minus',mi,po,dm,dp,2*RAD,RAD)
        # The fixed hard centers have their own previously certified complete diameter.
        for name,P,dP,extra in [('in_D',mi,dm,2*RAD),('point_D',Y,dY,0)]:
            z=distance.cdist(P[:2*n],P,'sqeuclidean');j=np.argmax(z,axis=1)
            v=P[:2*n]-P[j];vnorm=np.linalg.norm(v,axis=1)
            score=vnorm+extra-4.90;grad=np.einsum('ij,ijk->ik',v,dP[:2*n]-dP[j])/np.maximum(1e-12,vnorm[:,None])
            linear(np.maximum(score,0),(score>0)[:,None]*grad,wd/np.sqrt(n))
            i=int(np.argmax(score));diag[name]=[float(score[i])+4.9,i,int(j[i])]
        c=np.vstack((self.w0,x.reshape(-1,2),np.zeros(2)))
        JJ=np.zeros((self.K,2,nv));JJ[1:-1]=self.eye.reshape(self.K-2,2,nv)
        linear(np.diff(c,n=2,axis=0),np.diff(JJ,n=2,axis=0),wsm)
        diag['out_of_initial_meridian_plane']=float(np.abs(X[:,0]).max())
        diag['min_separation_between_mirrored_rays']=float(np.min(distance.cdist(X,X@ROT)))
        if save:return diag,G,J,k
        vv=np.concatenate(residual);jj=np.concatenate(deriv)
        return vv,jj
class Cache:
    def __init__(self,m,stage):
        self.m=m;self.stage=stage;self.x=None
    def val(self,x):
        if self.x is None or not np.array_equal(self.x,x):
            self.x=x.copy();self.v,self.j=self.m.evaluate(x,self.stage)
    def fun(self,x):self.val(x);return self.v
    def jac(self,x):self.val(x);return self.j
def init(K,typ):
    t=np.arange(1,K-1)/(K-1)
    if typ==0:k=-.65+.70*np.cos(2*np.pi*t);m=1.35*np.sin(2*np.pi*t)
    if typ==1:k=1.55*np.cos(2*np.pi*t)-.65;m=-1.2*np.sin(np.pi*t)+.7*np.sin(3*np.pi*t)
    if typ==2:k=-1.2*np.cos(2*np.pi*t)-.1;m=2.*np.sin(2*np.pi*t)+.5
    if typ==3:k=1.4*np.sin(2*np.pi*t);m=1.6*np.cos(2*np.pi*t)-.3
    return np.c_[k,m].ravel()
def main():
    OUT.mkdir(exist_ok=True);cfg=json.loads(Path('input.json').read_text())
    case=int(sys.argv[1]);length,az,typ=cfg['cases'][case]
    model=MaterialRod(52,12,length,az);x=init(model.K,typ);history=[]
    for j,phase in enumerate([(7.,2.,2.,.02),(16.,8.,4.,.008),(45.,28.,15.,.003),(110.,70.,45.,.0008)]):
        work=Cache(model,phase)
        if j==0:
            d=np.random.default_rng(9300+case).normal(size=len(x));d/=np.linalg.norm(d)
            z=x+.0123*d;fd=(work.fun(z+2e-6*d).copy()-work.fun(z-2e-6*d).copy())/4e-6;ad=work.jac(z)@d
            tests=np.linalg.norm(fd-ad)/max(1,np.linalg.norm(fd));print('ROD_REAL_WORLD_FD',case,tests,flush=True)
        ans=least_squares(work.fun,x,jac=work.jac,max_nfev=100 if j==0 else 160,ftol=1e-9,xtol=1e-9,gtol=1e-9)
        x=ans.x;diag,G,J,k=model.evaluate(x,phase,True);diag['nfev']=int(ans.nfev)
        history.append(diag)
        print('ACTUAL TWO NONPLANAR FERMI RAYS',case,j,json.dumps(diag),flush=True)
        np.savez_compressed(OUT/f'case{case}-stage{j}-actual-two-rays.npz',controls=x,L=length,az=az,state=G,dk=k,complete_jacobian=J)
    V=MaterialRod(312,model.K,length,az,True);diag,G,J,k=V.evaluate(x,(1,1,1,0),True)
    diag['core_normals']=len(V.hard);print('FINELY REINTEGRATED BOTH RAYS',case,json.dumps(diag),flush=True)
    np.savez_compressed(OUT/f'case{case}-full-independent-ray.npz',controls=x,state=G,L=length,az=az,dk=k,
        hard_world=V.hard,hard_normals=V.hN)
    (OUT/f'case{case}-complete-gates.json').write_text(json.dumps(dict(work=history,held=diag),indent=1))
if __name__=='__main__':main()
