"""Read an archived full-sphere chart, reference and physical Cartesian frame on its original quadrature."""
from pathlib import Path
import numpy as np

import r939_optimize_the_complete_two_spindle_cap_sphere_with_a_single_metric_and_two_fully_registered_angular_coordinates as physical
import r939_uniformize_the_whole_two_spindle_sphere_by_a_finite_cylinder_with_two_exact_fourier_ends as green

world=green.world;b=green.b


class Recovery:
    def __init__(self,root,cfg):
        archived=Path(root);self.data=np.load(archived/'recover.npz');self.operators=np.load(archived/'final_galerkin_operators.npz')
        physical.f.wide.setup(cfg['front']);physical.f.pr=physical.c.velocity
        self.p=b.Phase(4.72,np.pi);self.cylinder=green.Cylinder()
        self.reg=green.Functions(self.cylinder.end,*cfg['chart_basis'])
        self.scalar=green.Functions(self.cylinder.end,*cfg['scalar_basis'],scalar=True)
        self.z,self.h,self.old_phase=physical.parameters(self.data['shape'],self.data['reference'])
        self.times=self.data['times'];self.x=self.operators['x'];self.s=self.operators['s'];self.u=self.operators['u']
        self.X,self.U=np.broadcast_arrays(self.x[:,None],self.u)
        self.B0=self.reg.matrix(self.X,self.U).reshape(-1,self.reg.size)

    def chart(self,it):
        ch=green.Chart(self.reg,self.data['chart'][it]);ch.constant=self.data['shift'][it].copy()
        return ch

    def target(self,U,A):
        U,A=np.broadcast_arrays(U,A);s=self.cylinder.inverse(U);sh=s.shape
        radius=b.shape(s.ravel());r=radius[1].reshape(sh);dr=radius[3].reshape(sh)
        c=self.data['scalar']
        ell=2*np.log(r)+self.scalar.matrix(U,A)@c
        d_ell=np.stack([2*dr+self.scalar.matrix(U,A,1,0)@c,self.scalar.matrix(U,A,0,1)@c],axis=-1)
        return ell,d_ell

    def frame(self,it,dh=.018):
        t=self.times[it];j=world.change(self.z,t,self.s,self.u,self.p,self.h)[0]
        poses,_=physical.f.poses(self.z,t,self.s,self.p,dh)
        O=poses[:,None,:3,:3];center=poses[:,None,:3,3]
        _,r,_,dr,_,_=b.shape(self.s);r=r[:,None,None];dr=dr[:,None,None]
        Q,V,U,S2,M,D=j
        X=(O@Q[...,None])[...,0]+center
        P=O@np.stack([r*V,U],axis=-1)
        dxx=r*r*S2+r*dr*V;dxu=r*M
        second=np.stack([np.stack([dxx,dxu],axis=-1),np.stack([dxu,D],axis=-1)],axis=-1)
        dd=np.einsum('suij,sujab->suiab',np.broadcast_to(O,Q.shape[:-1]+(3,3)),second,optimize=True)
        I=P.swapaxes(-1,-2)@P
        archived_I=self.operators['physical_metric'][it]
        metric_gap=float(np.max(abs(I-archived_I)))
        if metric_gap>3e-8:raise RuntimeError(('restored Cartesian metric disagrees with archived core',it,metric_gap))
        return X,P,dd,metric_gap
