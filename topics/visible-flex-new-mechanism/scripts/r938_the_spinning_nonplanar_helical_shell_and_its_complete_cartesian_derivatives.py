"""The parent's genuine Cartesian coefficients with zero-parameter extension by the two rotation fields."""
import numpy as np
from r938_all_cartesian_controls_and_the_helical_axial_shear import (
    HelixSphere,field,grid,analytic_initial_gram,R,N0,theta,ball_table)
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import (
    L,chart,canonical,tip_labels,compose)
from r938_spatial_spin_and_eighteen_cartesian_section_modes_on_the_helical_plateau import radial_modes,prepared,apply,spatial_columns,NEW_LINEAR

from r938_integrated_ordered_balls_after_spatial_spin_of_the_helical_sections import IntegratedContacts
import r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere as spatial_sphere

class MobileSections(HelixSphere):
    def __init__(self,size,kind,hot,independent=False):
        self.kind=kind
        base,_,_=grid(size,independent)
        self.labels=sorted(set(base)|set(hot));self.material=chart(self.labels)
        self.ids=[self.labels.index(canonical(x)) for x in tip_labels()]
        self.s=np.arange(len(self.labels));self.w=[self.ids[2],self.ids[3],self.ids[0]]
        self.f=field(self.material,0.)
        self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g))
        gram=self.W@analytic_initial_gram(self.material)@self.W.transpose(0,2,1)
        self.reference_discrepancy=float(abs(np.linalg.eigvalsh(gram)-1).max())
        self.dh=self.material[:,1:3,2]
        self.b,self.coefficient_bound=spatial_columns(self.material,self.ids[2:])
        self.nvar=self.b.shape[2]
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.seed=(0.,0);self.primitives={0.:self.f};self.fields={};self.phase=None;self.cache=None
        u,y,h=np.moveaxis(self.material,-1,0)
        self.side=np.where(abs(u[:,0])<L/2-1.e-8)[0]
        ids=self.side
        du=u[ids,1:3]
        dp=(y[ids,0,None]*h[ids,1:3]-h[ids,0,None]*y[ids,1:3])/R**2
        inverse=np.linalg.inv(np.stack((du,dp),axis=1))
        k=theta(u[ids,0])[1]
        self.ax=(inverse[:,:,0]-N0*k[:,None]*inverse[:,:,1])/(1+k*h[ids,0])[:,None]
        self.tr=inverse[:,:,1]/R

        self.parent_n=self.nvar;self.old_cart=self.nvar-NEW_LINEAR;self.nvar+=6
        self.b=np.concatenate((self.b,np.zeros((len(self.s),6,6))),axis=2)
        self.radial=radial_modes(self.material);self.packets={};self.actual_key=None;self.derivative_key=None
        z=self.material[ids,:,1]+1j*self.material[ids,:,2]
        p=R*compose(z,np.log(z[:,0]),1/z[:,0],-1/z[:,0]**2).imag
        U=self.material[ids,:,0]
        inv=np.linalg.inv(np.stack((U[:,1:3],p[:,1:3]),axis=1))
        tr=inv[:,:,1];qt=np.stack((tr[:,0]**2,2*tr[:,0]*tr[:,1],tr[:,1]**2),axis=1)
        second=-np.einsum('nij,nj->ni',inv,np.stack((np.sum(qt*U[:,3:],axis=1),np.sum(qt*p[:,3:],axis=1)),axis=1))
        self.PP=np.concatenate((np.zeros((len(ids),1)),second,qt),axis=1)
        self.phases=(0.,0.)
        self.short=IntegratedContacts(self)
    def select(self,t):
        if self.phase!=float(t):self.actual_key=None;self.derivative_key=None
        super().select(t)
    def build_packet(self):
        k=(self.phase,self.seed,self.phases)
        if k not in self.packets:self.packets[k]=prepared(self.material,*k)
        return self.packets[k]
    def contact_derivatives(self):
        if self.derivative_key!=self.actual_key:
            self.D=apply(self.radial,self.build_packet(),self.actual_angles,True)
            self.derivative_key=self.actual_key
        return self.D
    def sample(self,q,dummy,tau):
        angles=np.asarray(q[0,-6:]).ravel()
        key=(self.phase,self.seed,self.phases,angles.tobytes())
        if self.actual_key!=key:
            original=self.fields[(self.phase,self.seed)]
            if np.any(angles):
                ids,d=apply(self.radial,self.build_packet(),angles)
                Y=original.copy();Y[ids]+=d
            else:Y=original
            self.primitives[self.phase]=Y
            self.actual_key=key;self.actual_angles=angles.copy();self.cache=None
        old_table=spatial_sphere.ball_table
        def physical_contacts(P,N,radius,count):
            return self.short.table(P,N,radius,count,q[0,:self.parent_n],self.phase,self.seed,angles)
        try:
            spatial_sphere.ball_table=physical_contacts
            row,pack=super().sample(q,dummy,tau)
        finally:
            spatial_sphere.ball_table=old_table
        row=dict(row);row['integrated_distinct_material_chords']=dict(self.short.last_summary)
        # Raw curve derivatives at fixed u, in the true reference transverse arclength.
        Y=pack[0][self.side]
        U=np.einsum('ni,nid->nd',self.ax,Y[:,1:3]);P=np.einsum('ni,nid->nd',self.tr,Y[:,1:3])
        PP=np.einsum('ni,nid->nd',self.PP,Y)
        tangent=tau*np.stack((np.sum(P*PP,axis=1),np.sum(U*PP,axis=1)),axis=1)
        i,j=np.unravel_index(np.argmax(abs(tangent)),tangent.shape)
        row['geodesic_tangential_acceleration']=[float(tangent[i,j]),int(j),self.label(self.side[i])]
        bound=self.coefficient_bound*float(np.linalg.norm(q[0,:self.parent_n],axis=1).max())
        modes=angles.reshape(3,6)
        shape_bound=R*np.pi/2*sum(np.max(abs(c)) for c in modes[:2])
        bound+=shape_bound+min(2.,np.max(abs(modes[2])))*R
        row['whole_displacement_bound_from_positive_partition_and_curve_speed']=float(bound)
        row.pop('whole_displacement_bound_from_positive_partition',None)
        row['terminal_image_lower_from_analytic_mother_before_position_error']=(.913-.768-2*float(bound))/2 if self.phase==1. else None
        row['actual_nonlinear_angles']=angles.tolist()
        row['merit']+=.13*np.log1p(float(np.max(abs(tangent))))+.11*float(np.mean(np.minimum(4,abs(tangent))))
        return row,pack
