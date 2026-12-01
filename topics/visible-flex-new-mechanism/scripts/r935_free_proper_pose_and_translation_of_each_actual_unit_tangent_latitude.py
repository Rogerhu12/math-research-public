"""Apply a radially varying proper frame and translation to each actual spatial Fourier latitude."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary,labels
from r935_the_two_polar_regular_unit_tangent_generators_on_a_closed_quartic import Spins
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import rotations
from r935_recover_the_returned_body_and_continue_the_whole_quartic_spin_coefficients import polar_target


class Carrier:
    def __init__(self,n,w,model):
        self.labels=n;self.weights=w;u=np.eye(3)[np.argmin(abs(n),axis=1)]
        u-=n*(n*u).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
        self.z=z;U=(1-model['b'])*jd(z,z);U[:,0]+=model['b']
        r=np.sqrt(U[:,0]);R=unary(U,r,.5/r,-.25/r**3)
        self.X=np.stack((model['aspect']*jd(R,x),model['aspect']*jd(R,y),z),axis=-1)
        t=self.X[:,1:3];self.L=np.linalg.inv(np.linalg.cholesky(t@t.swapaxes(1,2)))


class Posed(Spins):
    def __init__(self,reference,model,stages,degree,radial):
        super().__init__(reference,model,stages,degree)
        self.spin_count=self.qdim;self.radial=radial;self.qdim+=6*radial
        self.dim=1+9*(self.qdim-1)
        z=reference.z;self.pose_basis=[]
        for k in range(1,radial+1):
            f=Legendre.basis(k);b=unary(z,f(z[:,0])-f(0.),f.deriv()(z[:,0]),f.deriv(2)(z[:,0]))
            self.pose_basis.append(b)
        self.pose_basis=np.stack(self.pose_basis)

    def shape(self,q):
        n=self.spin_count;out=super().shape(q[:n]);co=q[n:].reshape(6,self.radial)
        a=np.einsum('ij,jnk->ink',co,self.pose_basis)
        X=out.transpose(2,0,1).copy()
        for axis in (0,1,2):
            v=a[axis];t=v[:,0];c=unary(v,np.cos(t),-np.sin(t),-np.cos(t));s=unary(v,np.sin(t),np.cos(t),-np.sin(t))
            j=(axis+1)%3;k=(axis+2)%3
            x=X[j].copy();y=X[k].copy();X[j]=jd(c,x)-jd(s,y);X[k]=jd(s,x)+jd(c,y)
        X+=a[3:]
        return X.transpose(1,2,0)


def setup(n,w,model,stages,degree,radial,mid):
    C=Posed(Carrier(n,w,model),model,stages,degree,radial)
    if np.any(mid):polar_target(C,mid)
    return C


def charts(model,grid,stages,degree,radial,mid,turn):
    n,w=labels(*grid);Q=rotations(float(turn))
    return setup(n,w,model,stages,degree,radial,mid),setup(n@Q,w,model,stages,degree,radial,mid),Q
