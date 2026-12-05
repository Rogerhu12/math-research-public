"""Coupled derivatives when the reference is the first physical surface and is itself displaced.

The fifth-degree spherical cutoff freezes the boundary of the original containing ball.
All variations are computed from fixed Cartesian directions and from actual fitted potential fields.
"""
import numpy as np
from scipy.linalg import eigh
import r939_control_a_true_three_component_ambient_deformation_on_the_spindle_by_a_compact_height_and_bearing_spline_and_its_global_differential as ambient
import r939_select_joint_cartesian_and_material_changes_by_both_physical_curvatures_two_rolling_balls_and_both_hard_energy_orders as previous


class BallField(ambient.Ambient):
    """A physical Cartesian displacement compactly supported inside an ambient ball and a height interval."""
    def __init__(self,lo,hi,t,na,radial,budget,width):
        super().__init__(lo,hi,t,na,radial)
        if not 0 < width < budget:
            raise ValueError('Invalid ball and cutoff width')
        self.budget,self.width=budget,width

    def matrices(self,X,T,A,second):
        B=super().matrices(X,T,A,second)
        length=np.linalg.norm(X,axis=1)
        direction=X/np.maximum(length,self.budget-self.width)[:,None]
        t=np.clip((self.budget-length)/self.width,0.,1.)
        gate=t**3*(10+t*(-15+6*t))
        dg=-30*t**2*(1-t)**2/self.width
        ddg=60*t*(1-t)*(1-2*t)/self.width**2
        radius_gradient=np.einsum('ni,nji->nj',direction,T)
        grad=dg[:,None]*radius_gradient
        mul=lambda field,c:field.multiply(c[:,None]).tocsr()
        result=[mul(B[0],gate),mul(B[1],gate)+mul(B[0],grad[:,0]),
                mul(B[2],gate)+mul(B[0],grad[:,1])]
        if second:
            I=T@T.transpose(0,2,1)
            gg=radius_gradient[:,:,None]*radius_gradient[:,None,:]
            radius_hess=np.einsum('ni,nkli->nkl',direction,A)+(I-gg)/np.maximum(length,self.budget-self.width)[:,None,None]
            hess=ddg[:,None,None]*gg+dg[:,None,None]*radius_hess
            for i,(k,l) in enumerate(((0,0),(0,1),(1,1))):
                result.append(mul(B[3+i],gate)+mul(B[1+l],grad[:,k])+mul(B[1+k],grad[:,l])+mul(B[0],hess[:,k,l]))
        return result

    def bound(self,c):
        old,terms=super().bound(c)
        extra=1.875*float(np.linalg.norm(c,axis=1).max())/self.width
        return old+extra,[*terms,extra]


def registered_gradient(field,W,j,v):
    """Derivative of v-transpose I v on the fixed marked chart of this actual field."""
    scalar=v[0]*field.single(1,j)+v[1]*field.single(2,j)
    return 2*scalar[:,None]*(v@W['T'][j])


class MarkedPair:
    def __init__(self,i,source,target,J):
        self.i,self.source,self.target,self.J=i,source,target,J

    def read(self,c0,c4,rays=False):
        A=self.source.read(c4) if self.i==4 else self.source
        B=self.target.read(c0)
        reference=self.J@B['T']
        G=reference@reference.transpose(0,2,1)
        C=np.linalg.inv(np.linalg.cholesky(G))
        vals,V=np.linalg.eigh(C@A['I']@C.transpose(0,2,1))
        if not rays:return vals
        return A,B,vals,C.transpose(0,2,1)@V

    def row(self,A,B,vals,V,j,k):
        v=V[j,:,k]
        d0=-vals[j,k]*registered_gradient(self.target,B,j,v@self.J[j])
        d4=registered_gradient(self.source,A,j,v) if self.i==4 else None
        return d0,d4


def full_energy_rows(mesh0,mesh4,R0,R4,top=3):
    """Use both derivatives of each generalized eigenvalue, including the dual period on its own side."""
    stress=previous.metrics.energy.Cache.stress
    for direction,L,U in ((1,R4['L'],R0['U']),(-1,R0['L'],R4['U'])):
        val,V=eigh(L,U)
        for k in range(1,top+1):
            lam=val[-k];v=V[:,-k]
            if direction==1:
                a=-lam*mesh0.pull(stress(mesh0,R0,v,False))
                b=mesh4.pull(stress(mesh4,R4,v,True))
            else:
                a=mesh0.pull(stress(mesh0,R0,v,True))
                b=-lam*mesh4.pull(stress(mesh4,R4,v,False))
            yield lam,a,b,v,direction


def two_forms(mesh0,mesh4,R0,R4):
    a0,a4=R0['area'],R4['area'];c0,c4=R0['U'][0,0],R4['U'][0,0]
    area=lambda m,R:m.pull((m.weights*R['d'])[:,None,None]*(R['inv']@R['T']))
    v=np.zeros(len(R0['U']));v[0]=1.
    cap=lambda m,R:m.pull(previous.metrics.energy.Cache.stress(m,R,v,False))
    return [(a4/a0-1,-a4/a0**2*area(mesh0,R0),area(mesh4,R4)/a0),
            (c4/c0-1,-c4/c0**2*cap(mesh0,R0),cap(mesh4,R4)/c0)]
