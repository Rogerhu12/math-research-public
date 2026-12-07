"""Regular whole-surface ambient scalar basis and exact material-marker elimination.

Every basis function is C-infinity on R^3. A positive background denominator
prevents uncovered atlas holes. True reference geodesic six-jets are pulled
through ambient derivatives, with no global disk parameterization.
"""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator


def farthest_indices(points,count):
    X=np.asarray(points,float);count=min(int(count),len(X))
    chosen=np.empty(count,dtype=int)
    selected=int(np.argmax(np.sum((X-X.mean(axis=0))**2,axis=1)))
    distance=np.full(len(X),np.inf)
    for j in range(count):
        chosen[j]=selected
        distance=np.minimum(distance,np.sum((X-X[selected])**2,axis=1))
        distance[chosen[:j+1]]=-1.
        selected=int(np.argmax(distance))
    return chosen


class WholeAmbientBasis:
    def __init__(self,six,centers,support_radius,*,origin=None,linear_scale=1.,background=1e-4):
        self.W=np.asarray(six,float);self.X=self.W[:,0];self.n=len(self.X)
        if self.W.shape!=(self.n,6,3):raise ValueError("True reference six-jets required")
        self.centers=np.asarray(centers,float)
        self.radius=float(support_radius);self.background=float(background)
        self.origin=self.X.mean(axis=0) if origin is None else np.asarray(origin,float)
        self.linear_scale=float(linear_scale)
        if min(self.radius,self.background,self.linear_scale)<=0:raise ValueError("Positive basis scales required")
        self.k=len(self.centers);self.size=self.k+5;self.shape=(self.size,3)
        lists=cKDTree(self.centers).query_ball_point(self.X,self.radius)
        lengths=np.array([len(z) for z in lists],int)
        rows=np.repeat(np.arange(self.n),lengths)
        cols=np.concatenate(lists).astype(int) if len(rows) else np.zeros(0,int)
        displacement=self.X[rows]-self.centers[cols]
        q=np.sum(displacement*displacement,axis=1)/self.radius**2
        good=q<1.
        rows=rows[good];cols=cols[good];displacement=displacement[good];q=q[good]
        t=1-q
        f=np.exp(-1/t)
        fp=-f/t**2
        fpp=f*(1/t**4-2/t**3)
        grad=2*fp[:,None]*displacement/self.radius**2
        Hess=(2*fp[:,None,None]*np.eye(3)[None]/self.radius**2+
              4*fpp[:,None,None]*displacement[:,:,None]*displacement[:,None,:]/self.radius**4)
        # The global background is one normalized member of the partition.
        rows=np.r_[rows,np.arange(self.n)];cols=np.r_[cols,np.full(self.n,self.k)]
        f=np.r_[f,np.full(self.n,self.background)]
        grad=np.concatenate((grad,np.zeros((self.n,3))))
        Hess=np.concatenate((Hess,np.zeros((self.n,3,3))))
        Z=np.bincount(rows,weights=f,minlength=self.n)
        Zg=np.zeros((self.n,3));ZH=np.zeros((self.n,3,3))
        np.add.at(Zg,rows,grad);np.add.at(ZH,rows,Hess)
        z=Z[rows];zg=Zg[rows];zh=ZH[rows]
        psi=f/z
        gpsi=grad/z[:,None]-f[:,None]*zg/z[:,None]**2
        Hpsi=(Hess/z[:,None,None]-
               (grad[:,:,None]*zg[:,None,:]+zg[:,:,None]*grad[:,None,:]+f[:,None,None]*zh)/z[:,None,None]**2+
               2*f[:,None,None]*zg[:,:,None]*zg[:,None,:]/z[:,None,None]**3)
        values=[psi]
        for j in (1,2):
            values.append(np.sum(gpsi*self.W[rows,j],axis=1))
        for j,a,b in ((3,1,1),(4,1,2),(5,2,2)):
            values.append(np.einsum("ni,nij,nj->n",self.W[rows,a],Hpsi,self.W[rows,b])+
                          np.sum(gpsi*self.W[rows,j],axis=1))
        self.matrices=[]
        affine_rows=np.repeat(np.arange(self.n),4)
        affine_cols=np.tile(np.arange(4),self.n)
        for j,value in enumerate(values):
            affine=np.zeros((self.n,4))
            if j==0:
                affine[:,0]=1.;affine[:,1:]=(self.X-self.origin)/self.linear_scale
            else:affine[:,1:]=self.W[:,j]/self.linear_scale
            r=np.r_[rows,affine_rows];c=np.r_[cols+4,affine_cols]
            data=np.r_[value,affine.ravel()]
            self.matrices.append(csr_matrix((data,(r,c)),shape=(self.n,self.size)))
        # This is a finite implementation audit, not a geometric validity claim.
        self.partition_error=[float(np.max(abs(M[:,4:].sum(axis=1).A.ravel()-(1 if j==0 else 0))))
                              for j,M in enumerate(self.matrices)]
        self.minimum_partition_sum=float(Z.min())

    def eval(self,C):
        C=np.asarray(C,float)
        if C.shape!=self.shape:raise ValueError((C.shape,self.shape))
        return np.stack([M@C for M in self.matrices],axis=1)

    def transpose(self,loads):
        L=np.asarray(loads,float)
        if L.shape!=self.W.shape:raise ValueError((L.shape,self.W.shape))
        return sum(M.T@L[:,j] for j,M in enumerate(self.matrices))

    def eval_times(self,C):
        C=np.asarray(C,float)
        if C.ndim!=3 or C.shape[1:]!=self.shape:raise ValueError(C.shape)
        nt=len(C);flat=C.transpose(1,0,2).reshape(self.size,nt*3)
        return np.stack([(M@flat).reshape(self.n,nt,3).transpose(1,0,2)
                         for M in self.matrices],axis=2)

    def transpose_times(self,L):
        L=np.asarray(L,float);nt=len(L)
        if L.shape!=(nt,self.n,6,3):raise ValueError(L.shape)
        flat=sum(M.T@L[:,:,j].transpose(1,0,2).reshape(self.n,nt*3)
                 for j,M in enumerate(self.matrices))
        return flat.reshape(self.size,nt,3).transpose(1,0,2)

    def report(self):
        return dict(points=self.n,centers=self.k,scalar_dofs=self.size,
             support_radius=self.radius,background=self.background,
             minimum_partition_sum=self.minimum_partition_sum,
             partition_six_errors=self.partition_error,
             six_nonzeros=[int(M.nnz) for M in self.matrices],
             closed_material_surface=True,hard_patch_preserved=False,
             continuous_geometric_validity_claimed=False)


class ExactMarkerSpace:
    """Affine coefficient space for exact XYZ at fixed true material points."""
    def __init__(self,marker_basis,scales=None):
        self.M=marker_basis.matrices[0].toarray()
        self.reference=marker_basis.X.copy()
        self.scales=np.ones(self.M.shape[1]) if scales is None else np.asarray(scales,float)
        if self.scales.shape!=(self.M.shape[1],) or np.any(self.scales<=0):raise ValueError("Coefficient scales")
        self.A=self.M*self.scales[None]
        gram=self.A@self.A.T
        e=np.linalg.eigvalsh(gram)
        if e.min()<=1e-13*e.max():raise ArithmeticError("Registered material marker constraints lose rank")
        self.inverse=np.linalg.inv(gram)
        self.condition=float(e.max()/e.min())

    def project(self,Z):
        Z=np.asarray(Z,float)
        if Z.ndim==2:return Z-self.A.T@(self.inverse@(self.A@Z))
        if Z.ndim==3:return np.stack([self.project(a) for a in Z])
        raise ValueError(Z.shape)

    def lift(self,targets):
        target=np.asarray(targets,float)
        if target.ndim==2:
            return self.scales[:,None]*(self.A.T@(self.inverse@(target-self.reference)))
        if target.ndim==3:return np.stack([self.lift(a) for a in target])
        raise ValueError(target.shape)

    def coefficients(self,Z,targets):
        return self.lift(targets)+self.scales[:,None]*self.project(Z)

    def variation(self,dZ):
        return self.scales[:,None]*self.project(dZ)

    def transpose(self,L):
        return self.project(self.scales[:,None]*L)


def temporal_matrix(nodes,times):
    x=np.asarray(nodes,float);t=np.asarray(times,float)
    weights=np.ones(len(x))
    for i in range(len(x)):weights[i]=1/np.prod(x[i]-np.delete(x,i))
    T=np.zeros((len(t),len(x)))
    for i,z in enumerate(t):
        close=np.where(abs(z-x)<2e-14)[0]
        if len(close):T[i,close[0]]=1
        else:
            a=weights/(z-x);T[i]=a/a.sum()
    return T
