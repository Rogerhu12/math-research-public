"""Nonconformal three-coordinate changes of a closed quartic world and their intrinsic derivatives."""
import numpy as np
import exact_periods as hp
from density_mob import data
from true_density import hloads
from mobius import extrema
from normal_density import transform
from affine_prior import D

DEN=2**27
SHAPE_DIR=np.asarray(D)
K=np.array([[1.,-1.],[2.,0.]])


def choose_centers(a,b,count=14):
    """Disjoint ambient supports with dyadic centers selected on both endpoint worlds."""
    pts=np.rint(1024*np.vstack((a[::13],b[::13])))/1024
    c=[pts[0]];dist=np.sum((pts-c[0])**2,axis=1)
    for j in range(count-1):
        i=int(np.argmax(dist))
        if dist[i]<.65**2:break
        c.append(pts[i]);dist=np.minimum(dist,np.sum((pts-pts[i])**2,axis=1))
    c=np.asarray(c)
    if len(c)<4:raise ArithmeticError('few separated physical supports')
    # Every retained pair is more than 5/8 apart, while the sum of two radii is 5/8.
    Ci=np.rint(c*1024).astype(np.int64);dd=Ci[:,None]-Ci
    d2=(dd*dd).sum(2);np.fill_diagonal(d2,2**50)
    if d2.min()<=640**2:raise ArithmeticError('overlapping ambient supports')
    return Ci


def local_basis(W,ci,r):
    x=W[:,0,None,:]-ci[None,:,:]/1024;rs=r*r
    u=np.maximum(0.,1.-np.sum(x*x,axis=2)/rs)
    w=u**4;dx=-8*u[:,:,None]**3*x/rs
    dot=np.einsum('pki,pji->pjk',x,W[:,1:3]);t=W[:,1:3]
    out=np.empty((len(W),6,len(ci)));out[:,0]=w
    out[:,1:3]=np.einsum('pki,pji->pjk',dx,t)
    for i,(j,k) in enumerate([(0,0),(0,1),(1,1)]):
        g=np.sum(t[:,j]*t[:,k],axis=1)
        out[:,3+i]=np.einsum('pki,pi->pk',dx,W[:,3+i])+48*u**2*dot[:,j]*dot[:,k]/rs**2-8*u**3*g[:,None]/rs
    return out


def actual_jets(s,b):
    w=transform(s.spline_jets@s.return_matrix.T,s.old_pole)*s.old_scale
    return transform(w,b)*s.at(b)['scale']


def moments_and_loads(W,sh,need):
    o=hp.Periods(W[:,1:3].reshape(*sh,2,3));J=o.density;mass=J/J.mean()
    dc=np.linalg.det(o.D);d=dc/dc.mean()
    if d.min()<=0:raise ArithmeticError('harmonic chart changes orientation at sample')
    root=np.sqrt(mass*d);B=root.mean()
    angle=2*np.pi*np.einsum('...i,ki->...k',o.U,K)
    waves=np.exp(1j*angle);M=np.mean(mass[...,None]*waves,axis=(0,1))
    if min(abs(M))<1e-9:raise ArithmeticError('use the cycle amplitude subgradient at a zero')
    val=np.r_[o.H[0],B,abs(M)]
    if not need:return val,None
    inv=o.inverse;Dmat=o.D;area=J.size;rows=list(hloads(o).reshape(2,-1,2,3))
    for j in range(3):
        if j==0:
            ell=.5*(root-B*mass)
            co=.5*(root-B*d)[...,None,None]*np.linalg.inv(Dmat).swapaxes(-1,-2)
            rhs=[hp.minusdiv(co[...,i],o.k,o.l) for i in range(2)]
        else:
            z=waves[...,j-1]*np.conj(M[j-1])/abs(M[j-1])
            ell=mass*(z.real-abs(M[j-1]))
            rhs=[-mass*z.imag*(2*np.pi*k) for k in K[j-1]]
        zz=np.stack([hp.gradient(o.solve(v),o.k,o.l) for v in rhs],axis=-1)
        P=zz@Dmat.swapaxes(-1,-2);P=-(P+P.swapaxes(-1,-2))*.5
        co2=(ell+np.sum(P*o.C,axis=(-1,-2)))[...,None,None]*inv-2*J[...,None,None]*(inv@P@inv)
        rows.append((co2@o.T/area).reshape(-1,2,3))
    return val,np.array(rows)


class World:
    def __init__(self,s,b,ci,rad,target,sh,rho):
        self.sh=sh;self.W=actual_jets(s,b);self.t=float(s.t)
        self.basis=local_basis(self.W,ci,rad);self.ci=ci;self.rad=rad;self.ref=s.ref
        self.target=target;self.whit=np.linalg.inv(np.linalg.cholesky(target))
        self.rho=rho;self.n=len(ci)*3+len(SHAPE_DIR)

    def changed(self,c):
        Z=c[:-len(SHAPE_DIR)].reshape(-1,3);A=np.einsum('a,aij->ij',c[-len(SHAPE_DIR):],SHAPE_DIR)
        return self.W@(np.eye(3)+A).T+self.basis@Z

    def pull(self,loads):
        n=loads.shape[0]
        b=np.einsum('rpki,pkj->rji',loads,self.basis[:,1:3],optimize=True).reshape(n,-1)
        a=np.einsum('rpki,pkj->rij',loads,self.W[:,1:3],optimize=True)
        return np.column_stack((b,np.einsum('rij,sij->rs',a,SHAPE_DIR)))

    def dirs(self,idx):
        v=self.basis[idx]
        p,k,m=v.shape
        local=(v[:,:,:,None,None]*np.eye(3)[None,None,None,:,:]).reshape(p,k,m*3,3)
        affine=np.einsum('pkj,aij->pkai',self.W[idx],SHAPE_DIR)
        return np.concatenate((local,affine),axis=2)

    def state(self,c,need=False,allballs=True):
        W=self.changed(c);J,N,G,cur,_=data(W);s=np.sqrt(self.ref[1]/J.mean());T=W[:,1:3]
        val,laws=moments_and_loads(W,self.sh,need)
        V=self.whit@T;ev,Q=np.linalg.eigh(V@V.swapaxes(1,2));ev*=s*s
        err=np.column_stack((1-ev[:,0],ev[:,1]-1))
        focal=self.rho*abs(cur)/s
        feet=(self.rho/s)*extrema(W[:,0],N,cur).max(0) if allballs else focal.max()*np.ones(2)
        out=np.r_[err.max(0),focal.max(),feet,val]
        if not need:return out
        dh=self.pull(laws)
        inv=np.linalg.inv(G)
        dls=-.5*self.pull(((J/J.sum())[:,None,None]*(inv@T))[None])[0]
        count=min(14,len(W));ids=np.argsort(err,axis=0)[-count:, :]
        sides=[];geo=[]
        for k,sg in [(0,-1.),(1,1.)]:
            i=ids[:,k];v=np.einsum('pi,pij->pj',Q[i,:,k],self.whit[i])
            Tv=np.einsum('pi,pij->pj',v,T[i]);dT=self.dirs(i)[:,1:3]
            de=2*s*s*np.einsum('pi,piaj,pj->pa',v,dT,Tv)
            sides.append((sg*(de+2*ev[i,k,None]*dls),err[i,k]))
        A=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        B=np.einsum('pijd,pd->pij',A,N);L=np.linalg.inv(np.linalg.cholesky(G))
        vv,VV=np.linalg.eigh(L@B@L.swapaxes(1,2));idx,kk=np.unravel_index(np.argsort(focal.ravel())[-32:],focal.shape)
        v=np.einsum('pi,pij->pj',VV[idx,:,kk],L[idx]);directions=self.dirs(idx)
        dn=-np.einsum('pkac,pc,pkj,pjd->pad',directions[:,1:3],N[idx],inv[idx],T[idx])
        dd=directions[:,[3,4,4,5]].reshape(-1,2,2,self.n,3)
        d2=np.einsum('pi,pj,pijad,pd->pa',v,v,dd,N[idx])+np.einsum('pi,pj,pijd,pad->pa',v,v,A[idx],dn)
        dg=2*np.einsum('pi,pj,piad,pjd->pa',v,v,directions[:,1:3],T[idx])
        df=self.rho*np.sign(vv[idx,kk,None])*(d2-vv[idx,kk,None]*dg)/s-focal[idx,kk,None]*dls
        return out,dh,sides,(df,focal[idx,kk])
