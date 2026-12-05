"""Recover either corrected whole-time spindle at arbitrary common material points using the same true initial metric."""
from pathlib import Path
import numpy as np
import r939_restore_just_the_bounded_initial_spindle_and_its_original_material_registration_from_ten_retained_arrays as initial
import r939_change_the_entire_continuous_spindle_and_its_two_material_coordinates_using_complete_curvature_and_area_variations_at_eight_times as coupled_fit
import r939_vary_the_actual_horizontal_sections_of_a_single_entire_marked_spindle_under_both_dirichlet_energy_orders_the_area_and_every_sampled_principal_bend as horizontal_fit

motion=coupled_fit.old


def full_horizontal_jet(F,C,knots):
    """Apply the whole physical map, including tangential components of the material Hessian."""
    X,T,H=F['X'],F['T'],F['acc']
    basis=horizontal_fit.SectionField(X[:,2],knots)
    A,B,D=[np.einsum('nl,lab->nab',tab,C,optimize=True) for tab in basis.table]
    A+=np.eye(2)
    horizontal=X[:,:2];tz=T[:,:,2]
    BX=np.einsum('nij,nj->ni',B,horizontal)
    DX=np.einsum('nij,nj->ni',D,horizontal)
    BT=T[:,:,:2]@B.transpose(0,2,1)
    Y=X.copy();Y[:,:2]=np.einsum('nij,nj->ni',A,horizontal)
    U=T.copy();U[:,:,:2]=T[:,:,:2]@A.transpose(0,2,1)+tz[:,:,None]*BX[:,None,:]
    V=H.copy();V[:,:,:,:2]=(np.einsum('nab,nijb->nija',A,H[:,:,:,:2])+H[:,:,:,2,None]*BX[:,None,None,:]
                  +tz[:,:,None,None]*BT[:,None,:,:]+tz[:,None,:,None]*BT[:,:,None,:]
                  +tz[:,:,None,None]*tz[:,None,:,None]*DX[:,None,None,:])
    return motion.cap.form(dict(X=Y,T=U,acc=V),F)


class RestoredMovie:
    """Select 'joint' (475316), 'horizontal' (ed744), or 'source' (the tightened uncorrected motion).

    cfg is the selected run's JSON. folder contains the ten initial-world arrays,
    whole-interval-tangent-screened-polar-definition.npz and the selected correction file.
    eval receives a real time and nonempty broadcastable one-dimensional material coordinates.
    It returns X,T,frame,I,N,K and, when requested, acc in those very coordinates.
    """
    def __init__(self,cfg,folder,stage):
        self.initial=initial.restore_initial(cfg,folder)
        self.motion=motion.Motion(self.initial,cfg['single_movie'])
        self.stage=stage
        folder=Path(folder)
        with np.load(folder/'whole-interval-tangent-screened-polar-definition.npz') as pars:
            self.parameters={k:float(pars[k]) for k in ('h','yaw','phase','lift')}
        if stage=='joint':
            op=cfg['whole_correction']
            self.space=coupled_fit.ambient.Ambient(op['bottom'],op['top'],op['spatial_knots'],op['angular'],op['radial'])
            self.layer=coupled_fit.root.Layer(op['label_knots'],op['label_angular'],op['label_entry'])
            with np.load(folder/'complete-common-time-physical-and-material-controls.npz') as controls:
                self.C,self.A,self.stations=(controls[k] for k in ('shape','labels','time_knots'))
                if not np.array_equal(self.stations,op['time_stations']) or not np.array_equal(self.space.knots,controls['spatial_knots']) or not np.array_equal(self.layer.k,controls['label_knots']):
                    raise ValueError('The physical or material spline definition has changed')
            if self.C.shape!=(len(self.stations)-1,)+self.space.shape or self.A.shape!=(len(self.stations)-1,)+self.layer.c.shape:
                raise ValueError('The retained physical and material controls have incompatible dimensions')
            for c,a in zip(self.C,self.A):
                self.layer.c[:]=a
                if max(self.space.bound(c)[0],self.layer.norm_bound())>=1:raise ValueError('An anchor lost global invertibility')
        elif stage=='horizontal':
            with np.load(folder/'whole-time-horizontal-shape.npz') as controls:
                self.C,self.knots=controls['C'],controls['knots']
                if not np.allclose(controls['ease_parameters'],[self.parameters['h'],self.parameters['lift']],rtol=0,atol=1e-15):
                    raise ValueError('The horizontal field belongs to another physical motion')
            if np.linalg.svd(self.C,compute_uv=False)[:,0].max()>=1:raise ValueError('A horizontal section can lose invertibility')
        elif stage!='source':raise ValueError('Unknown whole-time spindle correction')

    def hard(self,time):
        return self.motion.hard(time,self.parameters)

    def eval(self,time,x,u,second=True):
        x,u=np.broadcast_arrays(np.atleast_1d(np.asarray(x,dtype=float)),np.atleast_1d(np.asarray(u,dtype=float)))
        if x.ndim!=1 or len(x)==0 or not 0<=time<=1:raise ValueError('Expected a time in [0,1] and a nonempty radial/angle vector')
        if time==0:
            F=motion.stack_read(self.initial,x,u,self.motion.chunk)
        elif self.stage=='joint':
            w=coupled_fit.clock(time,self.stations)
            c=np.tensordot(w,self.C,axes=1)
            self.layer.c[:]=np.tensordot(w,self.A,axes=1)
            q,b,J,H=initial.registered.material_inverse(self.layer,x,u,0.,(0.,1.))
            W=self.motion.eval(time,q,b,self.parameters)
            W=self.space.make(W).read(c)
            inv=np.linalg.inv(J)
            T=inv@W['T'];rem=W['acc']-np.einsum('nabk,nkd->nabd',H,T)
            acc=np.einsum('nia,njb,nabd->nijd',inv,inv,rem)
            F=dict(X=W['X'],T=T,I=T@T.transpose(0,2,1),acc=acc,N=W['N'],K=W['K'],
                   native_x=q,native_u=b,forward_J=J)
        else:
            F=self.motion.eval(time,x,u,self.parameters)
            if self.stage=='horizontal':F=full_horizontal_jet(F,motion.ease(time)*self.C,self.knots)
        F['frame']=F['T']
        if not second:F.pop('acc',None)
        return F
