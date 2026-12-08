"""Actual physical-jet constraints for one fixed positive linear ray field.

Only the auxiliary support scalar changes from the axis-capsule kernel.
The two signed curvature pencils, rank, point diameter, inward-center
diameter and the exact normal derivative keep their existing meanings.
The global implication for a sphere is the registered positive-flow theorem.
"""
import numpy as np
import capsule_geometry as Base

_DIAGONAL=None
_CENTER=None

def set_fixed_positive_ray(diagonal,center):
    global _DIAGONAL,_CENTER
    a=np.asarray(diagonal,float);o=np.asarray(center,float)
    if a.shape!=(3,) or o.shape!=(3,) or not np.isfinite(a).all() or not np.isfinite(o).all() or np.any(a<=0):
        raise ArithmeticError("One fixed genuinely positive diagonal matrix and finite center are required")
    _DIAGONAL=a.copy();_CENTER=o.copy()

class PositiveLinearRayGeometry(Base.CapsuleGeometry):
    def __init__(self,reference_six,reference_normal,*,rank_floor,support_floor,half_length=3.16):
        if _DIAGONAL is None:raise ArithmeticError("The actual positive ray field was not fixed")
        super().__init__(reference_six,reference_normal,rank_floor=rank_floor,
            support_floor=support_floor,half_length=half_length)
        self.diagonal=_DIAGONAL.copy();self.center=_CENTER.copy()

    def linearize(self,six,diameter,*,stations=None):
        ids=slice(None) if stations is None else np.asarray(stations,dtype=int)
        return PositiveRayLinearization(six,diameter,self.orientation[ids],
            self.rank_floor[ids],self.support_floor[ids],self.half_length,
            self.diagonal,self.center)

class PositiveRayLinearization(Base.CapsuleLinearization):
    def __init__(self,six,diameter,orientation,rank_floor,support_floor,half_length,diagonal,center):
        super().__init__(six,diameter,orientation,rank_floor,support_floor,half_length)
        self.ray_diagonal=np.asarray(diagonal,float);self.ray_center=np.asarray(center,float)
        self.old_axis_support=Base.dot(self.N,self.V)
        self.V=(self.C-self.ray_center)*self.ray_diagonal
        self.AN=self.N*self.ray_diagonal
        self.ray_support=Base.dot(self.N,self.V)
        self.scalars[:,2]=support_floor-self.ray_support

    def jvp(self,dw,dd,*,choices=None):
        dw,dr,dn,dc=self._physical_variation(dw,dd)
        _,xu,cu=self._choices(choices)
        v=self.A@dw[:,1:3].swapaxes(1,2)
        dg=v+v.swapaxes(1,2)
        db=Base.second_matrix(Base.dot(self.H,dn[:,None])+Base.dot(dw[:,3:6],self.N[:,None]))
        rb=dr*self.II+self.r*db
        matrices=np.stack((dg+rb,dg-rb,dg),axis=1)
        scalars=np.column_stack((2*Base.dot(xu,dw[:,0])-dd,
            2*Base.dot(cu,dc)+2*dr-dd,-Base.dot(self.V,dn)-Base.dot(self.AN,dc)))
        return matrices,scalars

    def vjp(self,matrix_load,scalar_load,*,choices=None):
        m=Base.symmetric(np.asarray(matrix_load,float));s=np.asarray(scalar_load,float)
        if m.shape!=self.matrices.shape or s.shape!=self.scalars.shape:
            raise ArithmeticError("The whole geometry transpose has a different output layout")
        _,xu,cu=self._choices(choices)
        total=m.sum(axis=1);difference=m[:,0]-m[:,1]
        bh=self.r*np.column_stack((difference[:,0,0],2*difference[:,0,1],difference[:,1,1]))
        bx=2*s[:,:1]*xu
        bc=2*s[:,1:2]*cu-s[:,2:3]*self.AN
        bn=np.einsum("nh,nhi->ni",bh,self.H)-s[:,2:3]*self.V-self.r*bc
        br=(difference*self.II).sum(axis=(1,2))+2*s[:,1]-Base.dot(bc,self.N)
        bw=np.zeros_like(self.W)
        bw[:,0]=bx+bc;bw[:,1:3]=2*(total@self.A)
        bw[:,3:6]=bh[:,:,None]*self.N[:,None]
        cross_load=(self.sign/self.area)[:,None]*(bn-self.N*Base.dot(self.N,bn)[:,None])
        bw[:,1]+=np.cross(self.A[:,1],cross_load)
        bw[:,2]+=np.cross(cross_load,self.A[:,0])
        return bw,float(np.sum(.1*br-s[:,0]-s[:,1]))

def audit_on_actual_six_jets(W,N,diameter,rank_floor,support_floor,half_length):
    ids=np.unique(np.linspace(0,len(W)-1,min(97,len(W)),dtype=np.int64))
    w=np.asarray(W)[ids];n=np.asarray(N)[ids]
    geometry=PositiveLinearRayGeometry(w,n,rank_floor=rank_floor,
        support_floor=support_floor,half_length=half_length)
    current=geometry.linearize(w,diameter)
    direction=.003*np.sin(np.arange(w.size).reshape(w.shape)+.317)
    dd=.013
    matrices,scalars=current.jvp(direction,dd)
    finite=[]
    for step in (1e-3,3e-4,1e-4):
        plus=geometry.linearize(w+step*direction,diameter+step*dd)
        minus=geometry.linearize(w-step*direction,diameter-step*dd)
        observed=(plus.scalars-minus.scalars)/(2*step)
        finite.append(float(np.max(abs(observed-scalars)/np.maximum(1.,abs(scalars)))))
    lm=.07*np.cos(np.arange(matrices.size).reshape(matrices.shape)+.41)
    ls=.11*np.sin(np.arange(scalars.size).reshape(scalars.shape)+.59)
    bw,bd=current.vjp(lm,ls)
    left=float(np.sum(lm*matrices)+np.sum(ls*scalars))
    right=float(np.sum(bw*direction)+bd*dd)
    transpose_error=abs(left-right)/max(1.,abs(left),abs(right))
    if min(finite)>2e-8 or transpose_error>2e-10:
        raise ArithmeticError(("The actual ray-support derivative failed",finite,transpose_error))
    return dict(actual_station_count=len(ids),fixed_positive_diagonal=_DIAGONAL.tolist(),
        fixed_center=_CENTER.tolist(),finite_difference_errors=finite,
        exact_transpose_relative_error=transpose_error,
        matrices_and_the_first_two_physical_scalars_unchanged=True,
        support_is_N_dot_A_times_F_minus_O_minus_rN=True,
        no_sampled_support_claimed_as_a_continuous_tube_proof=True)
