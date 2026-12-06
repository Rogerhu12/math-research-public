"""Compare actual spatial stages in the two material directions selected by the final surface."""
import numpy as np


def forms(W,reference_normal):
    tangent=W[1:3].transpose(1,0,2)
    cross=np.cross(tangent[:,0],tangent[:,1])
    length=np.linalg.norm(cross,axis=1)
    if np.any(length<=0.):raise ArithmeticError('Singular material chart')
    normal=cross/length[:,None]
    alignment=np.einsum('ni,ni->n',normal,reference_normal)
    if np.any(abs(alignment)<.5):raise ArithmeticError('The signed normal convention is ambiguous')
    normal*=np.where(alignment>=0,1.,-1.)[:,None]
    B=-np.einsum('ani,ni->na',W[3:],normal)
    II=np.stack((B[:,0],B[:,1],B[:,1],B[:,2]),axis=1).reshape(-1,2,2)
    return normal,tangent@tangent.transpose(0,2,1),II


def final_rays(metric,II):
    L=np.linalg.cholesky(metric)
    Linv=np.linalg.inv(L);k,V=np.linalg.eigh(Linv@II@Linv.transpose(0,2,1))
    return k,np.linalg.solve(L.transpose(0,2,1),V)


def contract(B,V):
    return np.einsum('nib,nij,njb->nb',V,B,V)


class CurvatureHistory:
    def __init__(self,W,normal):
        self.W=W
        self.N,self.G,self.II=forms(W,normal)
        self.first_II=self.II.copy()
        self.blocks=[]

    def step(self,name,apply,W_target,N_target):
        # The three affine input planes with first tangents N, dX/dx and
        # dX/du respectively use their own independent second tangent. The
        # call supplies both D(Phi)N and independent physical consistency
        # checks against already retained surface tangents.
        W=self.W;n=len(self.N);unit=W[1]/np.linalg.norm(W[1],axis=1)[:,None]
        test=np.zeros((6,3*n,3));test[0]=np.tile(W[0],(3,1))
        for g,(v,w) in enumerate(((self.N,unit),(W[1],self.N),(W[2],self.N))):
            sl=slice(g*n,(g+1)*n);test[1,sl]=v;test[2,sl]=w
        answer=apply(test)
        X=answer[0,:n]
        norm=lambda u,v:float(np.max(abs(u-v)/(1+abs(v)),initial=0.))
        source_error=max(norm(X,W_target[0]),norm(answer[0,n:2*n],X),norm(answer[0,2*n:],X))
        tangent_error=max(norm(answer[1,n:2*n],W_target[1]),norm(answer[1,2*n:],W_target[2]))
        normal_error=max(norm(answer[2,n:2*n],answer[1,:n]),norm(answer[2,2*n:],answer[1,:n]))
        if max(source_error,tangent_error,normal_error)>5.e-8:
            raise ArithmeticError(('The purported spatial stage did not reproduce a common material first jet',name,source_error,tangent_error,normal_error))
        N,G,II=forms(W_target,N_target)
        scale=np.einsum('ni,ni->n',N,answer[1,:n])
        if np.any(abs(scale)<1e-8):raise ArithmeticError(('The inspected spatial map is nearly singular',name))
        C=II-scale[:,None,None]*self.II
        perpendicular=np.einsum('ni,ni->n',N,answer[1,n:2*n])
        if abs(perpendicular).max()>1e-7:raise ArithmeticError('Mapped tangents do not belong to the target tangent plane')
        # A second, independent measurement of the two diagonal entries of C
        # uses D²(Phi)[T_a,T_a] on the same three affine planes.
        bxx=-np.einsum('ni,ni->n',N,answer[3,n:2*n])
        buu=-np.einsum('ni,ni->n',N,answer[3,2*n:])
        bending_error=max(norm(C[:,0,0],bxx),norm(C[:,1,1],buu))
        if bending_error>6e-8:raise ArithmeticError(('Old and new second forms failed the independent spatial-Hessian check',name,bending_error))
        self.blocks.append((name,scale,C,dict(position=source_error,tangent=tangent_error,normal_direction=normal_error,bending=bending_error)))
        self.W=W_target;self.N=N;self.G=G;self.II=II

    def result(self):
        eigen,V=final_rays(self.G,self.II)
        product=np.ones(len(eigen));parts=[]
        for name,a,C,audit in reversed(self.blocks):
            parts.append((name,product[:,None]*contract(C,V),audit));product*=a
        parts.append(('incoming second form',product[:,None]*contract(self.first_II,V),{}))
        parts.reverse()
        val=np.stack([v for _,v,_ in parts])
        err=float(abs(val.sum(axis=0)-eigen).max(initial=0.))
        if err>2e-8:raise ArithmeticError(('The final principal-ray contributions do not sum to its curvatures',err))
        return dict(names=[p[0] for p in parts],principal_values=eigen,rays=V,contributions=val,
                    audits=[p[2] for p in parts],closing_error=err)
