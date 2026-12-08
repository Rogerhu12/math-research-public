"""True two-jets in the inverse harmonic chart of the repaired twelve-step moving torus."""
import numpy as np
import geometry as E
from harmonic_world import grid,wrapcoef,pull
from normal_density import Samples

class InverseHarmonicWorld:
    def __init__(self,phase,coef):
        h=coef[:-2]
        o,_,L,_,err=phase.linear(h)
        self.shift=phase.shift+coef[-2:]
        self.c=phase.c;self.n=phase.n;self.h=h;self.b=phase.b
        self.L=L.T*np.sqrt(phase.ref.A/o.density.mean())
        self.shape=phase.sh
        self.chart=wrapcoef(o.U-grid(*self.shape),*self.shape)
        self.hodge_error=err
        self.grid_determinant=float(np.linalg.det(o.D).min())

    def jets(self,z,third=False):
        if third:raise ValueError('This canonical world supplies two actual spatial jets')
        x,DU=pull(self.chart,z-self.shift)
        K=np.linalg.inv(DU)
        W=Samples(self.c,x,self.n,self.b).field(self.h)@self.L
        T=K.swapaxes(1,2)@W[:,1:3]
        M=W[:,[3,4,4,5]].reshape(-1,2,2,3)
        Q=E.Basis(x,*self.shape,2).jets(self.chart)[:,[3,4,4,5]].reshape(-1,2,2,2)
        # Differentiate Y_x = U_x Y_z. U_xx contributes to the actual inverse-chart Hessian.
        R=M-np.einsum('pabi,pic->pabc',Q,T)
        H=np.einsum('pai,pabc,pbj->pijc',K,R,K)
        return {(0,0):W[:,0],(1,0):T[:,0],(0,1):T[:,1],(2,0):H[:,0,0]/2,(1,1):H[:,0,1],(0,2):H[:,1,1]/2}

    def gram(self,z,J):
        x,DU=pull(self.chart,z-self.shift)
        K=np.linalg.inv(DU)
        W=Samples(self.c,x,self.n,self.b).field(self.h)[:,1:3]@self.L
        T=(K@J).swapaxes(1,2)@W
        return T@T.swapaxes(1,2)
