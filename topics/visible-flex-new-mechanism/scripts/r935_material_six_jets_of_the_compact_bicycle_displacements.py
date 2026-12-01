"""A C2 material-space Hermite trace of the fitted periodic position predictor, with its actual spatial jets."""
import numpy as np
from numpy.polynomial import polynomial as poly
from r935_independent_bearings_and_a_globally_regular_zero_mean_latitude import PhaseBody, Carrier
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import labels
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import rotations
from r935_recover_the_returned_body_and_continue_the_whole_quartic_spin_coefficients import polar_target


def column(n,field):
    y=n[:,2];low,high=field['low'],field['high'];h=(high-low)/2
    ix=np.flatnonzero((y>low)&(y<high));out=np.zeros((len(n),6,3))
    if not len(ix):
        return out
    n=n[ix];z=n[:,2];p=np.arctan2(n[:,1],n[:,0]);s=np.sqrt(1-z*z);v=(z-(low+high)/2)/h
    co=np.array(field['coeff']);gamma=(1-v*v)**3
    dgamma=-6*v*(1-v*v)**2/h
    ddgamma=(-6+36*v*v-30*v**4)/h**2
    def radial(j):
        return np.moveaxis(poly.polyval(v,poly.polyder(co,m=j,axis=0)), -1,0)/h**j
    A=radial(0);Az=radial(1);Azz=radial(2)
    B=gamma[:,None,None,None]*A
    Bz=dgamma[:,None,None,None]*A+gamma[:,None,None,None]*Az
    Bzz=ddgamma[:,None,None,None]*A+2*dgamma[:,None,None,None]*Az+gamma[:,None,None,None]*Azz
    k=np.arange(co.shape[1]);a=p[:,None]*k
    H=np.stack([np.cos(a),np.sin(a)],axis=-1)
    Hp=np.stack([-np.sin(a),np.cos(a)],axis=-1)*k[None,:,None]
    Hpp=-H*(k*k)[None,:,None]
    def pair(A,H):
        return np.einsum('nkad,nka->nd',A,H)
    X=pair(B,H);Z=pair(Bz,H);P=pair(B,Hp)
    ZZ=pair(Bzz,H);ZP=pair(Bz,Hp);PP=pair(B,Hpp)
    theta=-s[:,None]*Z
    T=np.stack((theta,P/s[:,None]),axis=1)
    mixed=-ZP-z[:,None]*P/s[:,None]**2
    H=np.stack((s[:,None]**2*ZZ-z[:,None]*Z,mixed,mixed,
                PP/s[:,None]**2+z[:,None]*theta/s[:,None]),axis=1).reshape(-1,2,2,3)
    U=np.eye(3)[np.argmin(abs(n),axis=1)];U-=n*np.sum(U*n,axis=1)[:,None];U/=np.linalg.norm(U,axis=1)[:,None]
    old=np.stack((U,np.cross(n,U)),axis=1)
    unit_theta=np.column_stack((z*np.cos(p),z*np.sin(p),-s))
    unit_angle=np.column_stack((-np.sin(p),np.cos(p),np.zeros_like(p)))
    M=old@np.stack((unit_theta,unit_angle),axis=-1)
    hess=np.einsum('nai,nbj,nijd->nabd',M,M,H)
    out[ix,0]=X;out[ix,1:3]=M@T;out[ix,3]=hess[:,0,0];out[ix,4]=hess[:,0,1];out[ix,5]=hess[:,1,1]
    return out


class Dressed(PhaseBody):
    def __init__(self,carrier,model,stages,deg,rad,ph,fields):
        super().__init__(carrier,model,stages,deg,rad,ph)
        self.before=self.qdim
        self.fields=np.stack([column(self.labels,f) for f in fields])
        self.qdim+=3*len(fields);self.dim=1+9*(self.qdim-1)

    def shape(self,q):
        X=super().shape(q[:self.before])
        return X+np.einsum('kfid,kd->fid',self.fields,q[self.before:].reshape(-1,3))

    def six(self,q):
        q=np.ascontiguousarray(q,dtype=float);key=q.tobytes()
        if key not in self.remember:
            self.remember[key]=self.shape(q)
            if len(self.remember)>14:self.remember.popitem(last=False)
        if self.linear and self.last!=key:
            eps=1e-20;old=q[:self.before].astype(complex)
            J=np.empty(self.remember[key].shape+(self.qdim,))
            for j in range(self.before):
                a=old.copy();a[j]+=1j*eps
                J[:,:,:,j]=super().shape(a).imag/eps
            for j,F in enumerate(self.fields):
                off=self.before+3*j
                J[:,:,:,off:off+3]=F[:,:,:,None]*np.eye(3)
            self.V=J[:,:,:,0]
            self.P=J[:,:,:,1:].swapaxes(2,3).reshape(len(self.labels),6,-1)
            self.last=key
        return self.remember[key]


def charts(model,grid,stages,degree,radial,ph,mid,turn,fields):
    n,w=labels(*grid);R=rotations(float(turn))
    def one(n):
        c=Dressed(Carrier(n,w,model),model,stages,degree,radial,ph,fields)
        if np.any(mid):polar_target(c,mid)
        return c
    return one(n),one(n@R),R
