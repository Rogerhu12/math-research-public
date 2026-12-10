"""Six actual derivatives of the selected space-time cap after its positive material disk."""
from pathlib import Path
import numpy as np
from r940_compose_the_two_attained_physical_time_segments_and_the_positive_material_disks_and_track_their_true_full_cap_extrema import Connected,unique,report
from r940_fit_positive_time_dependent_complete_material_disks_to_the_true_scattered_cap_worlds_with_one_fixed_initial_metric import TAU
from r940_join_the_two_attained_worlds_along_the_true_waist_homotopy_and_correct_the_interior_phases_in_one_fixed_material_metric import normalized
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import cardinal,disk_jets

def hessian(chart,y,z):
    x,dx,dxx=cardinal(chart.m*z[:,0,None]-chart.shape[:,0])
    b,db,dbb=cardinal(chart.m*z[:,1,None]-chart.shape[:,1])
    t=np.clip((y-chart.lo)/.24,0,1);h=t**3*(10-15*t+6*t*t)
    dy=30*t*t*(1-t)**2/.24;dyy=60*t*(1-t)*(1-2*t)/.24**2
    B=x*b-chart.B0
    g=chart.m*np.stack((dx*b,x*db),axis=1)
    H=chart.m**2*np.stack((np.stack((dxx*b,dx*db),axis=1),np.stack((dx*db,x*dbb),axis=1)),axis=1)
    dh=-2*dy[:,None]*z
    ddh=4*dyy[:,None,None]*z[:,:,None]*z[:,None,:]-2*dy[:,None,None]*np.eye(2)
    return h[:,None,None,None]*H+dh[:,:,None,None]*g[:,None]+dh[:,None,:,None]*g[:,:,None]+ddh[:,:,:,None]*B[:,None,None]

class Registered:
    def __init__(self,root,aux):
        self.Z=Connected(root,aux);self.S=self.Z.S
        v=np.load(unique(aux,'selected-spatial-and-material-coupling.npz'))
        self.strength=float(v['strength']);self.fade=float(v['fade']);self.scale=float(v['chart_fraction'])
        self.gate=bool(v['physical_gate'])
        if abs(float(v['end'])-self.S.extended)>1e-14:raise ValueError('unexpected time extent')
    def pole(self,t,ep):
        Z=self.Z
        J=np.eye(2)+Z.ch.d0@(self.scale*Z.coeff(t))
        return J@Z.frame(t,self.strength,self.fade,ep)
    def preimage(self,t,y,u):
        r=np.sqrt(1-y);goal=r[:,None]*np.stack((np.cos(u),np.sin(u)),axis=1)
        z=goal.copy();C=self.scale*self.Z.coeff(t)
        for _ in range(26):
            yy=1-np.einsum('ni,ni->n',z,z);uu=np.arctan2(z[:,1],z[:,0])%TAU
            _,B,_=self.Z.ch.fields(yy,uu)
            z=goal-B@C
        yy=1-np.einsum('ni,ni->n',z,z);uu=np.arctan2(z[:,1],z[:,0])%TAU
        _,B,_=self.Z.ch.fields(yy,uu)
        if abs(z+B@C-goal).max()>2e-13:raise ArithmeticError('material preimage of physical extremum')
        return yy,uu

    def evaluate(self,t,y,u):
        Z=self.Z;c=self.scale*Z.coeff(t)
        original=Z.S.patch(y,u)
        if t==0:return original.left
        if not np.any(c):return Z.sample(y,u).at(t,self.strength,self.fade)
        z,B,g=Z.ch.fields(y,u);v=B@c
        Y=y-2*np.einsum('ni,ni->n',z,v)-np.einsum('ni,ni->n',v,v)
        U=u+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],np.einsum('ni,ni->n',z,z+v))
        if Y.min()<-5e-14 or Y.max()>=1:raise ArithmeticError('spatial disk map escaped')
        Q=Z.sample(np.maximum(0,Y),U)
        X,T,H=Q.Q.disk(Q.at(t,self.strength,self.fade));J=np.eye(2)+g@c
        A=hessian(Z.ch,y,z)@c
        tang=J@T
        Hnew=np.einsum('nai,nijk,nbj->nabk',J,H,J,optimize=True)+np.einsum('nabj,njk->nabk',A,T)
        _,p,q,xx,xy,yy=disk_jets(original.sites,Z.S.world.d,slice(None))
        return normalized(X,tang,Hnew,np.stack((p,q),axis=1),np.stack((xx,xy,yy),axis=1))
