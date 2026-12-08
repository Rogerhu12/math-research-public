"""Physical focal and support inequalities for one full two-disk sphere, solved before metric fitting."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from scipy.spatial import cKDTree,distance,ConvexHull
import disks,star
from tensor import TensorBasis
from fit import grid,shape
from whole import local_basis,tx,timesvec
R=.44;DIAM=4.392;M=np.array([-.82,-1.50,1.22]);BULGE=2.
def center(t,mu):
    pt,a,b,_,_=disks.surface(np.array(-1.35),np.array(-1.35),mu)
    n=disks.unit(np.cross(b,a));mid=(pt+disks.Q)/2
    near=mid-.40*(n+disks.W);z=np.clip((t-.55)/.36,0,1);w=z**3*(10-15*z+6*z*z)
    return (1-w)*near+w*np.array([.08,-1.965,.525])
def relocate(t):
    m=10**(1-2*t);o=center(t,m);star.O=o;star.Z=disks.unit(disks.Q-o)
    star.E=disks.unit(np.cross(star.Z,[0.,0.,1.]));star.F=np.cross(star.Z,star.E)
    return m,o
def jetdata(W,o):
    Z=W.copy();Z[...,0,:]-=o
    d=[np.moveaxis(Z[...,j],-1,0) for j in range(3)]
    h=star.exp(-.5*star.log(sum(star.mul(a,a) for a in d)))
    sig=timesvec(Z,h);g=sig[...,1:3,:]@sig[...,1:3,:].swapaxes(-1,-2)
    ev,V=np.linalg.eigh(g);Q=(V/np.sqrt(ev)[...,None,:])@V.swapaxes(-1,-2)
    ch=np.linalg.solve(g,sig[...,1:3,:]@sig[...,3:,:].swapaxes(-1,-2))
    return np.moveaxis(h,0,-1),sig,Q,ch
def ops(B,Q,ch):
    # B(N,6,n) is applied to all independent unknowns simultaneously.
    v=B[:,0];q=Q@B[:,1:3]
    H=B[:,3:]-ch.swapaxes(-1,-2)@B[:,1:3]
    mat=np.stack([H[:,0],H[:,1],H[:,1],H[:,2]],1).reshape(len(B),2,2,-1)
    HH=np.einsum('nij,njkc,nkl->nilc',Q,mat,Q,optimize=True)
    HH[:,0,0]+=v;HH[:,1,1]+=v
    return np.concatenate([v[:,None],q,HH[:,0,0,None],HH[:,0,1,None],HH[:,1,1,None]],1)
def tensor_dense(y,a,spans,modes):
    b=TensorBasis(y,a,1.,spans,modes);k=spans-1;n=2*modes+1
    vals=[(b.radial[i][:,None,:,None]*b.angular[j][None,:,None,:]).reshape(len(y)*len(a),k*n) for i,j in b.derivatives]
    return np.stack(vals,1),b
def sep_radius(sig,o,p):
    v=o-(p+disks.Q)/2;sumlen=np.linalg.norm(p-o)+np.linalg.norm(disks.Q-o);d0=sumlen+.012-4.065
    A=(4.065+.5*(d0+np.hypot(d0,.025)))/2;d=(p-disks.Q)/(2*A)
    alpha=1-(sig@d)**2;beta=sig@(v-d*(d@v));c=A*A-.25*np.dot(p-disks.Q,p-disks.Q)-np.dot(v,v)+(d@v)**2
    return (np.sqrt(beta*beta+alpha*c)-beta)/alpha,2*A
class Cone:
    def __init__(self,t,ny,nu,spans,modes):
        self.t=t;self.mu,self.o=relocate(t);self.y,self.a=grid(ny,nu);self.yy,self.aa=np.meshgrid(self.y,self.a,indexing='ij')
        W,stat=star.at(self.yy,self.aa,self.mu,BULGE,False)
        self.chart=stat;hh,S,Q,ch=jetdata(W,self.o);self.hh=hh;self.sig=S;self.ny=ny;self.nu=nu
        self.Q=Q;self.ch=ch;self.W=W
        B,self.basis=tensor_dense(self.y,self.a,spans,modes)
        self.jetB=B;self.n=B.shape[-1];self.size=len(B)
        self.base=ops(hh.reshape(-1,6,1),Q.reshape(-1,2,2),ch.reshape(-1,2,3))[:,:,0]
        self.B=ops(B,Q.reshape(-1,2,2),ch.reshape(-1,2,3))
        ss=S[...,0,:].reshape(-1,3);k=(self.o-M)@ss.T;c=(DIAM/2)**2-np.dot(self.o-M,self.o-M)
        self.hfloor=(np.sqrt(k*k+c)+k)/c if t==0 else np.zeros_like(k)+.10
        self.hfloor=np.maximum(.1,self.hfloor)
        if t==0 and c<=0:raise ValueError('the moving star point lies outside the requested initial diameter ball')
        self.sep=np.where(abs(self.yy.ravel()-.5)<1e-10)[0]
        self.srad,self.L=sep_radius(ss[self.sep],self.o,disks.primary(self.mu))
    def eval(self,x):return self.base+np.einsum('nki,i->nk',self.B,x,optimize=True)
    def true(self,x):
        w=self.eval(x);u=w[:,0];q=w[:,1:3];V=np.stack([w[:,3],w[:,4],w[:,4],w[:,5]],1).reshape(-1,2,2)
        factor=np.sqrt(1+np.sum(q*q,axis=1)/u**2)
        target=factor[:,None,None]*(np.eye(2)[None]+q[:,:,None]*q[:,None,:]/u[:,None,None]**2)
        dd,VV=np.linalg.eigh(target);T=(VV/np.sqrt(dd)[:,None,:])@VV.swapaxes(1,2)
        k=np.linalg.eigvalsh(T@V@T);supp=1/np.linalg.norm(w[:,:3],axis=1)
        return dict(positive_u=float(u.min()),smallest_support=float(supp.min()),maximum_abs_curvature=float(abs(k).max()),
              max_true_focal=float(R*abs(k).max()-1),separator_violation=float(np.max(u[self.sep]-1/self.srad)),diameter_constraint_violation=float(np.max(self.hfloor-u)))
    def cuts(self,w,q0,H):
        u=w[:,0];q=w[:,1:3];N=self.size
        V=np.stack([w[:,3],w[:,4],w[:,4],w[:,5]],1).reshape(-1,2,2)
        f=np.sqrt(1+np.sum(q0*q0,axis=1)/H**2)
        lag=f+np.sum(q0*(q-q0),axis=1)/(f*H**2)
        # This affine matrix is a global lower support of sqrt(1+|q/u|^2)(I+qq^T/u^2)
        # throughout 0<u<=H. Positivity of the tangent matrix is not assumed.
        M=lag[:,None,None]*np.eye(2)[None]+(q[:,:,None]*q0[:,None,:]+q0[:,:,None]*q[:,None,:]-q0[:,:,None]*q0[:,None,:])/H[:,None,None]**2
        edge=(self.yy.ravel()==0)|(self.yy.ravel()==1)
        ve=q[edge];ue=u[edge];fac=np.sqrt(1+np.sum(ve*ve,axis=1)/ue**2)
        M[edge]=fac[:,None,None]*(np.eye(2)[None]+ve[:,:,None]*ve[:,None,:]/ue[:,None,None]**2)
        outs=[]
        for sign in [-1,1]:
            e,D=np.linalg.eigh(sign*R*V-M);v=D[:,:,1];g=np.zeros((N,6))
            g[:,1:3]=-q0/(f*H**2)[:,None]-2*v*(np.sum(v*q0,axis=1)/H**2)[:,None]
            g[:,3]=sign*R*v[:,0]**2;g[:,4]=sign*2*R*v[:,0]*v[:,1];g[:,5]=sign*R*v[:,1]**2
            outs.append((e[:,1],g))
        l=np.linalg.norm(w[:,:3],axis=1);g=np.zeros((N,6));g[:,:3]=R*w[:,:3]/np.maximum(l[:,None],1e-14);outs.append((R*l-1,g))
        return outs
def solve(t,spans=18,modes=8,ny=45,nu=64):
    P=Cone(t,ny,nu,spans,modes);x=np.zeros(P.n);history=[]
    def row(A,b,q):A.append(csr_matrix(np.c_[b,q]))
    # All level, separator and diameter constraints remain hard in every LP.
    stages=[]
    for stage in range(3):
        state=P.eval(x);q0=state[:,1:3].copy()
        n=np.linalg.norm(q0,axis=1);q0*=np.minimum(1,2/np.maximum(n,1e-12))[:,None]
        H=np.maximum(P.hfloor+.02,np.minimum(1/R,state[:,0]*(1+[1.8,.8,.36][stage])+.04))
        A=[];rhs=[]
        for ids,sg,bound in [(np.arange(P.size),-1.,-P.hfloor),(np.arange(P.size),1.,H),(P.sep,1.,1/P.srad+.00000001)]:
            row(A,sg*P.B[ids,0],np.zeros(len(ids)));rhs.extend(bound-sg*P.base[ids,0])
        last=1e8
        for iteration in range(33):
            w=P.eval(x);cuts=P.cuts(w,q0,H);peak=max(float(z[0].max()) for z in cuts)
            if iteration and peak<last+2e-4:break
            # The maximum in each of 48 disjoint geometric blocks supplies separated cutting directions.
            for vals,g in cuts:
                ids=vals.reshape(ny,nu);yy=np.linspace(0,ny,7,dtype=int);aa=np.linspace(0,nu,9,dtype=int);take=[]
                for y0,y1 in zip(yy,yy[1:]):
                    for a0,a1 in zip(aa,aa[1:]):
                        idx=np.unravel_index(ids[y0:y1,a0:a1].argmax(),(y1-y0,a1-a0));j=(y0+idx[0])*nu+a0+idx[1]
                        if iteration==0 or vals[j]>last+1e-4:take.append(j)
                take=np.unique(np.r_[take,np.argmax(vals)]).astype(int)
                mat=np.einsum('nk,nkj->nj',g[take],P.B[take],optimize=True);rhs.extend(-vals[take]+mat@x);row(A,mat,-np.ones(len(take)))
            sol=linprog(np.r_[np.zeros(P.n),1.],A_ub=vstack(A),b_ub=np.array(rhs),
                        bounds=[(-2.,2.)]*P.n+[(-.015,None)],method='highs',options={'time_limit':100})
            if not sol.success:
                history.append(dict(stage=stage,iteration=iteration,status=sol.message));break
            x=sol.x[:-1];last=sol.x[-1]
        tr=P.true(x);history.append(dict(stage=stage,lp_lower=float(last),full_work_conservative=max(float(z[0].max()) for z in P.cuts(P.eval(x),q0,H)),physical=tr));print('cone_stage',t,history[-1],flush=True)
        stages.append(x.copy())
    return P,x,history,np.array(stages)
def audit(P,x):
    ny,nu=89,144;y,a=grid(ny,nu);yy,aa=np.meshgrid(y,a,indexing='ij');mu,o=relocate(P.t)
    seed,_=star.at(yy,aa,mu,BULGE,False);hh,sig,Q,ch=jetdata(seed,o)
    h=hh+np.moveaxis(local_basis(yy,aa,x.reshape(P.basis.shape[:2]),P.basis.spans,P.basis.modes),0,-1)
    W=timesvec(sig,star.inv(np.moveaxis(h,-1,0)));W[...,0,:]+=o
    G,N,k=shape(W);X,n,tri=disks.physical_mesh(y,a,mu,W);T=cKDTree(X);cc=X-R*n;ee=X+R*n
    Hull=X[ConvexHull(X).vertices];dia=max(distance.cdist(z,Hull).max() for z in np.array_split(Hull,max(1,len(Hull)//150)))
    p=disks.primary(mu);mid=W[ny//2,:,0];cost=np.linalg.norm(mid-p,axis=1)+np.linalg.norm(mid-disks.Q,axis=1)
    six0=disks.rescale_radial(disks.lower(1,a,mu),.90);six1=disks.rescale_radial(disks.upper(1,a),-2.)
    return dict(positive_u=float(h[...,0].min()),sampled_D=float(dia),source_min_support=float(((X-o)*n).sum(1).min()),
            max_kappa=float(abs(k).max()),minimum_soft_metric_eigen=float(np.linalg.eigvalsh(G).min()),minimum_marked_separator_sum=float(cost.min()),
            hard_six_error=float(max(abs(W[0]-six0).max(),abs(W[-1]-six1).max())),inside=float(T.query(cc)[0].min()-R),
            outside=float(T.query(ee)[0].min()-R),opposite=float(cKDTree(cc).query(ee)[0].min()-2*R)),(X,n,tri,W)
def main(i):
    t=i/5;P,x,history,stages=solve(t);out,mesh=audit(P,x);path=Path('result');path.mkdir(exist_ok=True)
    print('held_physical_sphere_cone',t,out,flush=True)
    (path/'physical.json').write_text(json.dumps(dict(t=t,origin=P.o.tolist(),history=history,held=out,chart=P.chart,separator_target=P.L),indent=1)+'\n')
    X,N,F,W=mesh;np.savez_compressed(path/'actual-whole-bounded-radius-sphere.npz',t=t,inverse_radius=x.reshape(P.basis.shape[:2]),all_stages=stages,world=X,N=N,triangles=F,soft_six=W)
if __name__=='__main__':main(int(sys.argv[1]))
