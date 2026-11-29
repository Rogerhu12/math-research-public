"""True shape column fields, including a common static component and both active weighted-area roots."""
import numpy as np
from numpy.polynomial import Polynomial,Chebyshev
from area_lip_physical_root import profile

def mode_keys(count):
    modes=[(r,k,p,t) for r in range(5) for k in range(6) for p in range(1+(k>0)) for t in range(4)]
    modes.sort(key=lambda a:(a[0]+a[1]+a[3],a[1],a[0],a[3],a[2]))
    return modes[:count]

class Shape:
    def __init__(self,origin,patches,sp):
        object.__setattr__(self,"foundation",origin)
        object.__setattr__(self,"patches",patches)
        modes=mode_keys(sp["rolling_physical_modes_per_axis"])
        object.__setattr__(self,"modes",modes)
        z=Polynomial([0.,1.]);b=64*z**3*(1-z)**3
        pol=[b*Chebyshev.basis(r).convert(kind=Polynomial)(2*z-1) for r in range(5)]
        object.__setattr__(self,"radials",[[p.deriv(j) for j in range(3)] for p in pol])
        object.__setattr__(self,"words",np.zeros((2,len(modes),3)))
    def __getattr__(self,k):return getattr(self.foundation,k)
    def __setattr__(self,k,v):
        if k in self.__dict__:object.__setattr__(self,k,v)
        else:setattr(self.foundation,k,v)
    def columns(self,side,x,q,t,indices):
        x=np.asarray(x).ravel();q=np.asarray(q).ravel();P=self.patches[side]
        lo=P.rc[0]-.5*P.dr;length=P.dr*P.nr
        z=(x-lo)/length;inside=(z>0)&(z<1);z=np.clip(z,0,1)
        rr=[[p(z)*inside/length**j for j,p in enumerate(row)] for row in self.radials]
        time=Chebyshev.basis
        tensor=np.zeros((len(x),len(indices),6,3))
        for j,ind in enumerate(indices):
            owner,m,a=np.unravel_index(ind,self.words.shape)
            if owner!=side:continue
            r,k,p,h=self.modes[m];factor=time(h)(2*t-1)
            theta=k*q-p*np.pi/2
            ang=[factor*k**n*np.cos(theta+n*np.pi/2) for n in range(3)]
            for n,(i,l) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                tensor[:,j,n,a]=rr[r][i]*ang[l]
        return tensor
    def chart(self,piece,x,q,t):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));j=self.foundation.chart(piece,x,q,t)
        if piece in (0,2) or not np.any(self.words):return j
        side=(piece-1)//2;indices=np.flatnonzero(self.words.ravel())
        # Evaluate tile-sized blocks, retaining tensor evaluation of the real foundation.
        out=j.reshape(-1,6,3).copy();xf=x.ravel();qq=q.ravel()
        for start in range(0,len(xf),256):
            sl=slice(start,start+256)
            d=self.columns(side,xf[sl],qq[sl],t,indices)
            out[sl]+=np.einsum("nkic,k->nic",d,self.words.ravel()[indices])
        return out.reshape(x.shape+(6,3))

def patch_columns(P,x,q,dirs):
    i=np.clip(np.floor((x-P.rc[0])/P.dr+.5).astype(int),0,P.nr-1)
    q=np.mod(q,2*np.pi);j=np.clip((q/P.da).astype(int),0,P.nq-1)
    a=profile((x-P.rc[i])/P.rx);b=profile((q-P.qc[j])/P.rq)
    weights=np.stack((a[0]*b[0],a[1]*b[0]/P.rx,a[0]*b[1]/P.rq,a[2]*b[0]/P.rx**2,
                      a[1]*b[1]/(P.rx*P.rq),a[0]*b[2]/P.rq**2),axis=1)
    return ((1-2*((i+j)%2))[:,None,None]*weights[:,:,None])[:,None,:,:]*dirs[i,j][:,:,None,:]

def crossvar(U,V):
    return np.cross(V[:,:,1],U[:,None,2])+np.cross(U[:,None,1],V[:,:,2])

class Columns:
    def __init__(self,rooted,indices):
        self.w=rooted;self.origin=rooted.origin;self.indices=np.asarray(indices,dtype=int);self.data={}
    def root_response(self,side,t):
        key=side,float(t)
        if key in self.data:return self.data[key]
        P=self.w.patches[side];s,E,facts=self.w.root(side,t)
        der=facts["weighted_area_derivative"]
        if not der>0:raise ArithmeticError("frozen physical area root has no positive measured derivative")
        ax,aq=np.meshgrid(P.rc,P.qc,indexing="ij")
        J=self.origin.chart(P.piece,ax,aq,t).reshape(-1,6,3)
        D=self.origin.columns(side,ax.ravel(),aq.ravel(),t,self.indices)
        U=np.cross(J[:,1],J[:,2]);mass=np.linalg.norm(U,axis=-1);normal=U/mass[:,None]
        du=crossvar(J,D)
        dE=(du-np.sum(du*normal[:,None,:],axis=-1)[:,:,None]*normal[:,None,:])/mass[:,None,None]
        dE=dE.reshape(ax.shape+(len(self.indices),3))
        z=self.w.chart(P.piece,P.xx,P.qq,t).reshape(-1,6,3)
        U=np.cross(z[:,1],z[:,2]);normal=U/np.linalg.norm(U,axis=-1)[:,None]
        x=P.xx.ravel();q=P.qq.ravel();w=P.weights.ravel()
        partial=np.zeros(len(self.indices));Dsize=0.
        for j in range(0,len(x),128):
            sl=slice(j,j+128)
            field=self.origin.columns(side,x[sl],q[sl],t,self.indices)+s*patch_columns(P,x[sl],q[sl],dE)
            change=crossvar(z[sl],field)
            partial+=np.einsum("n,nc,nkc->k",w[sl],normal[sl],change,optimize=True)
            Dsize=max(Dsize,float(np.max(abs(change),initial=0.)))
        ds=-partial/der
        data=dict(s=s,E=E,dE=dE,ds=ds,actual_positive_derivative=der,
                  maximum_linearized_fixed_area_residual=float(np.max(abs(partial+der*ds),initial=0.)),
                  maximum_fixed_area_amplitude_derivative=float(np.max(abs(ds),initial=0.)),
                  maximum_sampled_area_vector_derivative=Dsize)
        self.data[key]=data
        return data
    def __call__(self,t,x,q):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));r=np.mod(x.ravel(),4.);q=q.ravel()
        out=np.zeros((len(r),len(self.indices),6,3))
        for side in (0,1):
            piece=1+2*side;ids=np.flatnonzero(r.astype(int)==piece)
            if not len(ids):continue
            xx=r[ids]-piece;qq=q[ids];P=self.w.patches[side]
            # Each geometric field and its parameter differential vanish off
            # this open central support, including both actual marked collars.
            lo=P.rc[0]-.5*P.dr;hi=P.rc[-1]+.5*P.dr;use=(xx>lo)&(xx<hi)
            ids=ids[use];xx=xx[use];qq=qq[use]
            if not len(ids):continue
            a=self.root_response(side,t)
            direct=self.origin.columns(side,xx,qq,t,self.indices)
            ep=patch_columns(P,xx,qq,a["dE"]);p=P.jet(xx,qq,a["E"])
            out[ids]=direct+a["s"]*ep+p[:,None,:,:]*a["ds"][None,:,None,None]
        return out
