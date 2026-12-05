"""Two-sided scalar energy brackets and shape derivatives on one actual non-mirror spindle bridge."""
import numpy as np
from scipy import sparse
from scipy.linalg import eigh
import r939_compare_true_initial_annular_dirichlet_energies_under_the_simultaneous_hard_circle_rotations_forced_by_two_spatial_mirrors as dn
import r939_apply_a_genuine_height_dependent_rotation_and_linear_horizontal_deformation_to_the_registered_spindle_sphere_with_all_cartesian_derivatives as phys

class Cache:
    """Keep the exact material quadrature points requested once by the original finite-element assembler."""
    def __init__(self,surface,height,c,phase):
        self.surface=surface;self.frames=[];self.height=height;self.c=c;self.phase=phase;self.coords=[]
    def eval(self,x,u,second=False):
        F=self.surface.eval(x,u,False)
        X=F['X'];T=F['frame'];self.frames.append((X,T));self.coords.append((x.copy(),u.copy()))
        P=physical_tangents(X,T,self.height.table(X[:,2]),self.c,self.phase)[0]
        return dict(frame=P)
    def finish(self,initial,na,pressure):
        K,v,mass,tri,grad,area,means,meta=initial
        self.tri=tri;self.grad=grad;self.area=area;self.na=na;self.P=pressure
        self.X=np.concatenate([f[0] for f in self.frames]);self.T=np.concatenate([f[1] for f in self.frames])
        self.q=np.concatenate([f[0] for f in self.coords]);self.u=np.concatenate([f[1] for f in self.coords]);self.frames.clear();self.coords.clear()
        self.tab=self.height.table(self.X[:,2]);self.nq=len(self.X)//len(tri)
        self.rows=np.repeat(tri,3,axis=1).ravel();self.cols=np.tile(tri,(1,3)).ravel();self.n=K.shape[0]
        self.weights=np.repeat(area/self.nq,self.nq)
    def solve(self,c):
        T,_=physical_tangents(self.X,self.T,self.tab,c,self.phase)
        G=T@T.transpose(0,2,1);inv=np.linalg.inv(G);d=np.sqrt(np.linalg.det(G))
        A=inv*d[:,None,None];means=A.reshape(len(self.tri),self.nq,2,2).mean(axis=1)
        local=self.area[:,None,None]*np.einsum('nik,nkl,njl->nij',self.grad,means,self.grad)
        K=sparse.coo_matrix((local.ravel(),(self.rows,self.cols)),shape=(self.n,self.n)).tocsc()
        v=np.zeros(self.n);np.add.at(v,self.tri.ravel(),(self.area[:,None]*np.einsum('nik,nk->ni',self.grad,means[:,:,1])).ravel())
        mass=self.area@means[:,1,1];U,L,pot,stream,flux,info=dn.solve(K,v,mass,self.P,self.na)
        return dict(U=U,L=L,pot=pot,stream=stream,flux=flux,inv=inv,d=d,T=T,info=info)
    def stress(self,R,vec,dual):
        if dual:
            psi=R['stream']@vec
            force=np.einsum('ni,nij->nj',psi[self.tri],self.grad)
            force[:,1]+=R['flux']@vec
        else:
            p=R['pot']@vec;force=np.einsum('ni,nij->nj',p[self.tri],self.grad)
        g=np.repeat(force,self.nq,axis=0)
        aff=np.einsum('nij,nj->ni',R['inv'],g)
        Q=(.5*np.sum(g*aff,axis=1)[:,None,None]*R['inv']-aff[:,:,None]*aff[:,None,:])
        Q*=(((-1.) if dual else 1.)*self.weights*R['d'])[:,None,None]
        return 2*Q@R['T']
    def covector(self,c,S):
        # Tangents are read in the output frame rotating by theta. Its derivative cancels from the true Gram.
        _,h=physical_tangents(self.X,self.T,self.tab,c,self.phase);X=self.X[:,:2];P=self.T[:,:,:2];a=self.T[:,:,2]
        z=self.tab[0];Sxy=S[:,:,:2];JX=phys.apply(np.broadcast_to(phys.J,(len(X),2,2)),h['BX'])
        result=np.zeros_like(c)
        result[:,0]=z[1].T@np.einsum('nri,nr,ni->n',Sxy,a,JX)
        v=h['v']
        for j,e in enumerate(phys.E):
            ex=X@e.T;ep=P@e.T;jex=ex@phys.J.T
            first=np.einsum('nri,nri->n',Sxy,ep+v[:,None,None]*a[:,:,None]*jex[:,None,:])
            second=np.einsum('nri,nr,ni->n',Sxy,a,ex)
            result[:,j+1]=z[0].T@first+z[1].T@second
        result[:,4]=z[1].T@np.sum(S[:,:,2]*a,axis=1)
        return result

def physical_tangents(X,T,tab,c,phase):
    base,yaw=tab;s=np.einsum('knb,bj->knj',base,c);v=s[1,:,0]+phase*yaw[1]
    B=np.eye(2)+np.einsum('ni,ijk->njk',s[0,:,1:4],phys.E)
    Bp=np.einsum('ni,ijk->njk',s[1,:,1:4],phys.E)
    C=Bp+v[:,None,None]*np.einsum('ij,njk->nik',phys.J,B)
    a=T[:,:,2];q=phys.apply(B,T[:,:,:2])+a[:,:,None]*phys.apply(C,X[:,:2])[:,None,:]
    P=np.concatenate((q,((1+s[1,:,4])[:,None]*a)[:,:,None]),axis=-1)
    return P,dict(BX=phys.apply(B,X[:,:2]),v=v)

def spectrum(R,U0,L0,cache=None,c=None,top=3):
    vals,vec=eigh(R['L'],U0);rev,vec0=eigh(L0,R['U']);rows=[]
    for which,lam,Q in (('moving_dual',vals,vec),('moving_primal',rev,vec0)):
        for j in range(len(lam)-1,max(-1,len(lam)-top-1),-1):
            d=dict(branch=which,value=float(lam[j]),v=Q[:,j])
            if cache is not None:
                dual=which=='moving_dual'
                S=cache.stress(R,Q[:,j],dual);g=cache.covector(c,S)
                d['grad']=g if dual else -lam[j]*g
            rows.append(d)
    return max(vals[-1],rev[-1]),rows
