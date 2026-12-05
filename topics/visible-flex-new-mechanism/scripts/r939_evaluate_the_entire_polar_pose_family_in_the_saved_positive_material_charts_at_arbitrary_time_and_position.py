"""The complete two-jet on the canonical material cylinder for the moving cap-pose experiment."""
from pathlib import Path

import numpy as np

import r939_transport_all_physical_donor_cloud_points_through_the_recorded_ambient_fields_and_measure_the_registered_spherical_disk_separately as donor
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as material
import r939_restore_either_fresh_or_archived_full_material_jets_of_the_timed_oblique_strain_repairs_on_the_same_bounded_initial_sphere as previous
import r939_rotate_the_whole_marked_spindle_cap_in_three_dimensions_about_its_translated_true_pole_and_differentiate_the_complete_annulus as spatial


def blend(nodes,values,t):
    if not nodes[0]<=t<=nodes[-1]:
        raise ValueError('Time outside the complete saved interval')
    j=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
    v=(t-nodes[j])/(nodes[j+1]-nodes[j])
    w=v**3*(10+v*(-15+6*v))
    return (1-w)*values[j]+w*values[j+1]


class Movie:
    def __init__(self,cfg,folder):
        self.parent=previous.Movie(cfg,folder);self.initial=self.parent.initial
        with np.load(Path(folder)/'new-angular-world-complete-material-family.npz') as f:
            self.C=f['coeff'];self.times=f['times'];self.knots=f['knots']
            self.angular=int(f['angular']);self.bound=float(f['entry_bound'])
        with np.load(Path(folder)/'whole-time-rigid-cap-pose-and-open-collar-world.npz') as f:
            self.controls=f['controls'];self.height=f['height'];self.radii=f['radii']
        if np.any(self.C[0]) or np.any(self.controls[0]):
            raise ValueError('The saved spatial or material field changes the initial metric')
        if self.C.shape[0]!=5 or self.controls.shape!=(5,2*len(self.height)+3*len(self.radii)):
            raise ValueError('Unexpected time anchors or pose dimension')
        if len(self.times)!=5 or np.any(np.diff(self.times)<=0):
            raise ValueError('Invalid material time anchors')

    def parameters(self,t):
        if not 0<=t<=1:raise ValueError('Time outside [0,1]')
        s=t**3*(10+t*(-15+6*t))
        vertical=self.parent.parent.parent.parent
        balanced=vertical.parent
        _,rates=vertical.parameters(t)
        z=balanced.parent.motion.H+s*balanced.parent.parameters['lift']+balanced.spline(s)+vertical.masses@(rates-1.)
        return spatial.coefficients(s,self.controls),dict(pole=np.array([0.,0.,z]),height=self.height,radii=self.radii)

    def hard(self,t):
        c,pose=self.parameters(t)
        s=t**3*(10+t*(-15+6*t))
        return spatial.hard(*donor.recover(self.parent,t,s),c,**pose)

    def eval(self,t,x,u,second=True):
        x,u=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(u,dtype=float))
        if x.ndim!=1 or not len(x):raise ValueError('Supply nonempty one-dimensional material coordinates')
        if t==0:return self.initial.eval(x,u,second)
        c,pose=self.parameters(t)
        C=blend(self.times,self.C,t)
        layers=[]
        for coefficients in C:
            if np.any(coefficients):
                layer=material.Layer(self.knots,self.angular,self.bound)
                layer.c[:]=coefficients;layers.append(layer)
        # Keep the outward orientation of the true physical parent, independently
        # of the chosen native order for the two material tangent columns.
        source={}
        class Traced:
            def eval(inner,q,a):
                F=self.parent.eval(t,q,a,True);source['normal']=F['N']
                return F
        old=material.compose(Traced(),layers,x,u)
        Y=spatial.frame(spatial.pose(old,c,**pose))
        orient=np.sign(np.einsum('ni,ni->n',np.cross(old['T'][:,1],old['T'][:,0]),source['normal']))
        if np.any(orient==0):raise ArithmeticError('Singular original immersion')
        Y['N']*=orient[:,None];Y['II']*=orient[:,None,None]
        Y['K']=np.sort(Y['K']*orient[:,None],axis=1)
        Y.update(frame=Y['T'],I=Y['G'],q=old['q'],angle=old['a'],J=old['J'])
        if not second:Y.pop('acc',None)
        return Y
