"""Move a two-jet surface by a horizontal affine map with variable height.

The radial spline and the symmetric horizontal control bounds use the height-section
construction of r938_change_the_whole_earlier_wide_world_by_height_dependent_affine_sections_and_a_positive_height_clock.
The horizontal center is fixed so half-turn symmetry and antipodal diameter witnesses persist.
Only the tangents and the original second form are needed for the new second form.
"""
import numpy as np
from scipy.interpolate import BSpline

MAT=np.array([[[1,0],[0,0]],[[0,0],[0,1]],[[0,1],[1,0]],[[0,-1],[1,0]],[[0,0],[0,0]]],float)

class Sections:
    def __init__(self,lo,hi,knots):
        self.lo=lo;self.hi=hi;self.t=np.r_[[0.]*6,knots,[1.]*6]
        self.count=len(self.t)-6
        self.b=BSpline(self.t,np.eye(self.count)[:,3:-3],5,extrapolate=False)
        self.n=(self.count-6)*5
        self.c=np.zeros(self.n)
    def controls(self,c):
        ab=np.pad(c.reshape(-1,5),((3,3),(0,0)))
        # Symmetric-part lower bound. The fourth coefficient is a skew term.
        low=1+np.minimum(ab[:,0],ab[:,1])-abs(ab[:,2])
        dz=5*np.diff(ab[:,4])/((self.hi-self.lo)*(self.t[6:-1]-self.t[1:-6]))
        return dict(horizontal_lower=float(low.min()),vertical_lower=float(1+dz.min()),vertical_upper=float(1+dz.max()))
    def values(self,z):
        x=(z-self.lo)/(self.hi-self.lo);s=np.clip(x,0,1);active=((x>0)&(x<1))[:,None]
        return [active*self.b(s,j)/(self.hi-self.lo)**j for j in range(3)]
    def coefficients(self,X,c):
        z=X[:,2];bb=self.values(z);C=c.reshape(-1,5)
        v=[b@C for b in bb]
        A,Az,Azz=[np.einsum('nk,kba->nba',d,MAT) for d in v];A+=np.eye(2)
        p,dp,ddp=[k[:,4] for k in v]
        D=np.zeros((len(X),3,3));D[:,:2,:2]=A;D[:,:2,2]=np.einsum('nij,nj->ni',Az,X[:,:2]);D[:,2,2]=1+dp
        Y=np.column_stack((np.einsum('nij,nj->ni',A,X[:,:2]),z+p))
        return Y,D,Az,Azz,ddp,bb
    @staticmethod
    def hessian(X,Az,Azz,ddp,e,v):
        s=e[:,2];t=v[:,2];st=s*t
        vec=e[:,:2]*t[:,None]+v[:,:2]*s[:,None]
        h=np.einsum('nij,nj->ni',Az,vec)+np.einsum('nij,nj->ni',Azz,X[:,:2])*st[:,None]
        return np.column_stack((h,ddp*st))
    def six(self,W,c=None):
        c=self.c if c is None else c
        Y,D,Az,Azz,ddp,_=self.coefficients(W[0],c)
        out=np.einsum('nij,pnj->pni',D,W)
        out[0]=Y
        for j,i,k in ((3,1,1),(4,1,2),(5,2,2)):out[j]+=self.hessian(W[0],Az,Azz,ddp,W[i],W[k])
        return out
    def read(self,F,c=None,derivative=False):
        c=self.c if c is None else c
        X=F['X'];N=F['N'];E=F['T'];S=F['II'];Y,D,Az,Azz,ddp,B=self.coefficients(X,c)
        EY=E@D.transpose(0,2,1)
        normal=np.linalg.solve(D.transpose(0,2,1),N[:,:,None])[:,:,0]
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        DFN=(D@N[:,:,None])[:,:,0];gamma=np.sum(normal*DFN,axis=1)
        h=np.zeros((len(X),2,2,3))
        for i,j in ((0,0),(0,1),(1,1)):h[:,i,j]=h[:,j,i]=self.hessian(X,Az,Azz,ddp,E[:,i],E[:,j])
        I=EY@EY.transpose(0,2,1);II=gamma[:,None,None]*S-np.einsum('nk,nijk->nij',normal,h)
        C=F.get('material_C',np.broadcast_to(np.eye(2),I.shape))
        U=C@EY;G=U@U.transpose(0,2,1)
        P=np.linalg.inv(np.linalg.cholesky(I));k,Q=np.linalg.eigh(P@II@P.transpose(0,2,1))
        V=P.transpose(0,2,1)@Q
        support=np.einsum('nk,nk->n',Y[:,:2],normal[:,:2])/np.linalg.norm(normal[:,:2],axis=1)
        out=dict(X=Y,N=normal,T=EY,I=I,II=II,g=G,U=U,K=k,horizontal_support=support)
        if not derivative:return out
        # The columns below differentiate the actual transformed position and tangent; they
        # stay affine in all the height-spline coefficients even when the base c is nonzero.
        M=len(X);Xh=X[:,:2];uX=np.einsum('aij,nj->nai',MAT,Xh)
        def reshape(t):return t.reshape(M,self.n,3).transpose(0,2,1)
        def first(v):
            val=np.zeros((M,B[0].shape[1],5,3))
            Mv=np.einsum('aij,nj->nai',MAT,v[:,:2])
            val[:,:,:,:2]=B[0][:,:,None,None]*Mv[:,None]+B[1][:,:,None,None]*uX[:,None]*v[:,None,None,2,None]
            val[:,:,4,2]=B[1]*v[:,2,None]
            return reshape(val)
        def second(v,w):
            a=v[:,2];b=w[:,2];ab=a*b
            Mw=np.einsum('aij,nj->nai',MAT,v[:,:2]*b[:,None]+w[:,:2]*a[:,None])
            val=np.zeros((M,B[0].shape[1],5,3))
            val[:,:,:,:2]=B[1][:,:,None,None]*Mw[:,None]+B[2][:,:,None,None]*uX[:,None]*ab[:,None,None,None]
            val[:,:,4,2]=B[2]*ab[:,None]
            return reshape(val)
        pos=np.zeros((M,B[0].shape[1],5,3))
        pos[:,:,:,:2]=B[0][:,:,None,None]*uX[:,None];pos[:,:,4,2]=B[0]
        dX=reshape(pos);dE=np.stack((first(E[:,0]),first(E[:,1])),axis=1)
        tangent_rhs=np.einsum('nibd,nb->nid',dE,normal)
        dN=-np.einsum('nij,njb->nib',EY.transpose(0,2,1),np.linalg.inv(I)@tangent_rhs)
        dg=np.einsum('nkd,nk->nd',dN,DFN)+np.einsum('nk,nkd->nd',normal,first(N))
        dI=np.einsum('nibd,njb->nijd',dE,EY);dI=dI+dI.swapaxes(1,2)
        dII=S[:,:,:,None]*dg[:,None,None,:]-np.einsum('nkd,nijk->nijd',dN,h)
        for i,j in ((0,0),(0,1),(1,1)):
            dII[:,i,j]-=np.einsum('nk,nkd->nd',normal,second(E[:,i],E[:,j]))
            if i!=j:dII[:,j,i]=dII[:,i,j]
        dk=np.einsum('nia,nijd,nja->nad',V,dII,V)-k[:,:,None]*np.einsum('nia,nijd,nja->nad',V,dI,V)
        dU=np.einsum('nij,njbd->nibd',C,dE)
        out.update(dX=dX,dN=dN,dk=dk,dU=dU,dg=np.einsum('nai,nijd,nbj->nabd',C,dI,C))
        return out
