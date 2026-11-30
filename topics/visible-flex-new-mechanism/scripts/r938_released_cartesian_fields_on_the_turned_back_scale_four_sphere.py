"""A full two-pole material sphere with independent Cartesian changes on both disks and the rounded shoulder."""
import numpy as np
from scipy.linalg import qr
from scipy.interpolate import BSpline
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import field,layout,R,EXT
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import lift_nodes,ball_table
from r938_two_rigid_parities_for_the_labelled_material_amplitude import registered
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import (
    initial,world,coordinates,constant,compose,prod,smooth)

def smooth_jet(x):
    return compose(x,*smooth(x[...,0]))

def reference(ns,na):
    s,p=lift_nodes(ns,na);k0,k1,k2,k3,end=layout()
    s=np.unique(np.r_[s,k3-5/32,k3,1.1237862870096171,1.6286796236979553])
    p=np.unique(np.r_[p,0.,np.pi,4.349897520355098,4.5110048359238055])
    F=field(s,p,0.).reshape(-1,6,3)
    poles=np.zeros((2,6,3));poles[0,1]=[1,0,0];poles[0,2]=[0,1,0];poles[0,3,2]=.5;poles[0,5,2]=-.5
    (cx,dx,ddx),(cz,dz,ddz)=initial(np.asarray(0.));poles[1,0]=[cx,0,cz]
    poles[1,1]=[0,1,0];poles[1,2]=[dx,0,dz];poles[1,5]=[ddx,0,ddz]
    S,P=np.meshgrid(s,p,indexing='ij');S=np.r_[S.ravel(),0.,end];P=np.r_[P.ravel(),0.,0.]
    w=[int(np.flatnonzero((S==a)&(P==b))[0]) for a,b in ((k3-5/32,0.),(k3-5/32,np.pi),(k3,0.))]
    return S,P,np.concatenate((F,poles)),w

def basis(F,s,fixed):
    X,Y,Z=np.moveaxis(F,-1,0);x=X/1.31;y=Y/1.31;c=constant(np.ones_like(s))
    x2=prod(x,x);y2=prod(y,y);xy=prod(x,y)
    angular=[c,x,y,x2,y2,xy,prod(x,x2-3*y2),prod(y,3*x2-y2),prod(x2,y2)]
    end=layout()[4];rs=constant(s);rs[:,1]=1.
    # Flatten the radial clock on genuine neighborhoods of both polar chart origins.
    v=prod(rs,smooth_jet((rs-constant(.04))/.14))
    v=constant(end)-prod(constant(end)-v,smooth_jet((constant(end-.04)-v)/.14))
    knots=np.r_[[0.]*4,[.35,.66,.96,1.2,1.5,1.8,2.12,layout()[3],2.7,3.05],[end]*4]
    bs=BSpline(knots,np.eye(len(knots)-4),3)
    radial=[bs(np.clip(v[:,0],0,end),nu=k) for k in range(3)]
    keep=c-prod(smooth_jet((constant(-.19)-X)/.22),smooth_jet((rs-constant(layout()[3]))/.18))
    base=[]
    for k in range(radial[0].shape[1]):
        z=prod(keep,compose(v,*[r[:,k] for r in radial]))
        base.extend(prod(z,a) for a in angular)
    B=np.stack(base,axis=2)
    M=B[fixed,0,:]
    _,_,pivot=qr(M,pivoting=True,mode='economic')
    piv=pivot[:len(fixed)];free=np.setdiff1d(np.arange(M.shape[1]),piv)
    if np.linalg.cond(M[:,piv])>1.e7:raise ValueError('dependent preserved material evaluations')
    return B[:,:,free]-B[:,:,piv]@np.linalg.solve(M[:,piv],M[:,free])

class Sphere:
    def __init__(self,nr,na):
        self.s,self.p,self.f,self.w=reference(nr,na);self.coords=coordinates(self.f)
        self.b=basis(self.f,self.s,self.w);self.nvar=self.b.shape[-1]
        self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g));self.primitives={};self.cache=None
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
    def label(self,i):
        return [float(self.s[i]),float(self.p[i])] if i<len(self.s)-2 else ['pole',int(i-len(self.s)+2)]
    def select(self,t):
        self.phase=float(t)
        if t not in self.primitives:self.primitives[t]=world(self.f,t,self.coords)
        self.cache=None
    def sample(self,q,dummy,tau):
        key=(self.phase,np.ascontiguousarray(q[0]).tobytes())
        if self.cache is not None and self.cache[0]==key:return self.cache[1]
        Y=self.primitives[self.phase]+self.b@q[0]
        T,V,A,B,C=np.moveaxis(Y[:,1:],1,0);n=np.cross(T,V);ar=np.linalg.norm(n,axis=1)
        if ar.min()<=1.e-14 or not np.isfinite(ar).all():raise ValueError('singular actual material chart')
        n/=ar[:,None];G=Y[:,1:3]@Y[:,1:3].transpose(0,2,1)
        E,U=np.linalg.eigh(self.W@G@self.W.transpose(0,2,1));eig=self.W.transpose(0,2,1)@U
        J=np.linalg.inv(np.linalg.cholesky(G));ii=np.einsum('nhi,ni->nh',Y[:,[3,4,4,5]],n).reshape(-1,2,2)
        cur,U=np.linalg.eigh(J@ii@J.transpose(0,2,1));aux=J.transpose(0,2,1)@U
        X=Y[:,0];balls,D,pair,zero=ball_table(X,n,tau,36)
        w0,w1,tip=self.w;witness=(np.linalg.norm(self.f[w0,0]-self.f[w1,0])-np.linalg.norm(X[w0]-X[w1]))/2
        r=float(abs(E-1).max());kt=float(abs(cur).max()*tau);ratio=balls[0][0]
        ic,jc=np.unravel_index(np.argmax(abs(cur)),cur.shape);im,jm=np.unravel_index(np.argmax(abs(E-1)),E.shape)
        gg=(G-self.g)/np.sqrt(self.g[:,[0,1],[0,1]][:,:,None]*self.g[:,[0,1],[0,1]][:,None,:])
        ki=np.unravel_index(np.argmax(abs(gg)),gg.shape);i,j,k=ki
        merit=1.7*np.log1p(r)+np.sqrt(np.mean((E-1)**2))+np.log(max(1.,kt))+1.45*np.log(max(1.,ratio))+2*max(0.,.6-np.sqrt(max(0.,E.min())))+8*len(zero)
        out=dict(time=self.phase,operator=r,component=[self.label(i),int(j),int(k),float(gg[ki])],
            gram_peak=[self.label(im),E[im].tolist()],minimum=[self.label(int(np.argmin(E[:,0]))),float(E.min())],
            curvature=[kt,self.label(ic),cur[ic].tolist(),E[ic].tolist()],balls=[float(ratio),self.label(balls[0][1]),self.label(balls[0][2]),balls[0][3]],
            D0=self.D0,D=D,diameter=[self.label(i) for i in pair],genuine_material_pair_lower=float(witness),
            preserved_tip_z=float(X[tip,2]),marked_fixed_error=float(np.max(np.linalg.norm((self.b@q[0])[self.w,0],axis=1))),
            D_gap_lower=max(0.,D-2.682)/2,coincidences=[[self.label(i),self.label(j)] for i,j in zero],
            finite_geometry=bool(max(r,float(abs(gg).max()))<=1e-6 and kt<=1 and ratio<=1 and not zero),merit=float(merit))
        answer=out,(Y,n,G,eig,E,aux,cur,balls,X,n)
        self.cache=(key,answer);return answer
    def parity(self,packet):
        return registered(self.f[:,0],packet[8],self.label,exact=True)
