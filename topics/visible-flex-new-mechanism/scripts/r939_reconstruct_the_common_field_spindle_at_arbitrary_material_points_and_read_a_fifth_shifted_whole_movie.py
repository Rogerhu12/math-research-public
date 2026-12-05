"""Recover the entire accepted physical construction at new material points, including both actual polar normals."""
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
import r939_change_all_spindle_frames_by_one_rotated_integrable_cartesian_field_so_that_the_full_metric_difference_is_exactly_affine as design

old=design.old
five=old.five
prev=old.prev
cap=old.cap


class Current:
    def __init__(self,X,cfg):
        self.X=X
        self.base=old.restore(X,cfg)
        self.controls=prev.loadz('group/accepted-controls.npz')['coefficients']
        self.normal_plan=cfg['normal_plan'];self.shared=cfg['source_common_plan']
        z=prev.loadz('chosen/selected-common-field.npz')
        self.c=z['parent_controls'];self.clock=z['clock']
        self.amp=float(z['amplitude_numerator'])/float(z['denominator'])
        self.polar=prev.loadz('new/family-0-controls.npz')['coefficients']

    def read(self,t,s,u):
        J=five.full_jet_fields(self.base,self.X,self.normal_plan,self.controls,t,s,u)
        B=five.outer_basis(self.X,s,u,self.shared)
        d=np.stack([b@self.c for b in B.fields])
        return J+self.amp*(d@design.rigid(t,self.clock).T)

    def poles(self,t):
        x,n=self.X.pole_data(float(t))
        T=np.array([(1-t)**2,2*t*(1-t),t*t])
        n=n.copy()
        for i in range(len(self.X.polar)):
            w=T@self.polar[12*i:12*i+12].reshape(3,4)[:,:3]
            n[i]=Rotation.from_rotvec(w).apply(n[i])
        return x,n

    def check(self,models):
        err=np.zeros(6);ep=0.;en=0.
        for z in models:
            for it in (0,len(z['times'])//2,len(z['times'])-1):
                t=z['times'][it];ii=np.unique(np.linspace(0,len(z['s'])-1,23).astype(int))
                j=self.read(t,z['s'][ii],z['u'][ii]);p,n=self.poles(t)
                err=np.maximum(err,abs(j-z['world'][it][:,ii]).max(axis=(1,2)))
                ep=max(ep,float(abs(p-z['poles'][it]).max()))
                en=max(en,float(abs(n-z['pole_normals'][it]).max()))
        if max(max(err),ep,en)>2e-8:raise ValueError(('true parent reconstruction',err.tolist(),ep,en))
        return dict(six=err.tolist(),poles=ep,pole_normals=en)

    def independent(self,cfg):
        nr,na,nt=cfg['fresh_layout'];i=np.arange(nr);j=np.arange(na)
        s=np.repeat(-self.X.pole+2*self.X.pole*(i+.413)/nr,na)
        u=(2*np.pi*((j[None,:]+.317+.247*np.sin(.817*i[:,None]))/na)).ravel()
        times=np.unique(np.r_[0.,.5,1.,(np.arange(nt)+.367)/nt])
        J=np.stack([self.read(float(t),s,u) for t in times])
        pairs=[self.poles(float(t)) for t in times]
        P=cap.tangent(J[np.flatnonzero(times==.5)[0]])
        return dict(s=s,u=u,times=times,world=J,reference=cap.transpose(P)@P,
                    poles=np.stack([p[0] for p in pairs]),pole_normals=np.stack([p[1] for p in pairs]))
