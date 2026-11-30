"""Whole Cartesian changes, circular material coordinates and the actual mixed coefficient."""
import numpy as np
from scipy.linalg import qr
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import Sphere
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import ball_table
from r938_true_spatial_directions_on_the_complete_rounded_strip import square,expjet
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import (
    L,R,EDGE,RAMP,N0,constant,prod,compose,field,analytic_initial_gram,grid,theta)

def spatial_columns(material,ids):
    u,y,h=np.moveaxis(material,-1,0)
    centers=[]
    for a in (-.46,-.38,-EDGE+RAMP/2,-.17,0.,.17,EDGE-RAMP/2,.38,.46):
        for p in np.arange(8)*np.pi/4:
            centers.append((a,R*np.cos(p),R*np.sin(p),.09,.095))
    for a in (-EDGE+RAMP/2,EDGE-RAMP/2):
        for p in np.arange(6)*np.pi/3:centers.append((a,R*np.cos(p),R*np.sin(p),.038,.065))
    raw=[-.5*(square((u-constant(a))/su)+square((y-constant(b))/sp)+square((h-constant(c))/sp))
         for a,b,c,su,sp in centers]
    sh=constant(np.stack([v[:,0] for v in raw],axis=1).max(axis=1))
    raw=np.stack([expjet(x-sh) for x in raw],axis=2)
    total=raw.sum(axis=2);v=total[:,0]
    inv=compose(total,1/v,-1/v**2,2/v**3)
    B=np.stack([prod(inv,raw[:,:,j]) for j in range(raw.shape[2])],axis=2)
    # Eliminate only two position values; their first derivatives and both entire caps stay free.
    M=B[ids,0,:]
    _,_,ip=qr(M,pivoting=True,mode='economic');pivot=ip[:2]
    rest=np.setdiff1d(np.arange(B.shape[-1]),pivot)
    if np.linalg.cond(M[:,pivot])>1.e6:raise ValueError('material amplitude evaluation is singular')
    X=np.linalg.solve(M[:,pivot],M[:,rest])
    return B[:,:,rest]-B[:,:,pivot]@X, max(1.,float(np.abs(X).sum(axis=1).max()))

class HelixSphere(Sphere):
    def __init__(self,size,kind,independent=False):
        self.kind=kind
        self.labels,self.material,self.ids=grid(size,independent)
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
    def label(self,i):return list(self.labels[int(i)])
    def choose(self,seed):
        self.seed=tuple(seed);self.phase=None;self.cache=None
    def select(self,t):
        t=float(t)
        if self.phase==t:return
        key=(t,self.seed)
        if key not in self.fields:self.fields[key]=self.f if t==0. else field(self.material,t,self.seed)
        self.primitives={t:self.fields[key]};self.phase=t;self.cache=None
    def sample(self,q,dummy,tau):
        data,pack=super().sample(q,dummy,tau);row=dict(data)
        Y=pack[0];ids=self.side
        T=np.einsum('ni,nid->nd',self.ax,Y[ids,1:3]);P=np.einsum('ni,nid->nd',self.tr,Y[ids,1:3])
        errors=np.column_stack(((T*T).sum(axis=1)-1,(T*P).sum(axis=1),(P*P).sum(axis=1)-1))
        vals=[]
        for j in range(3):
            i=int(np.argmax(abs(errors[:,j])));vals.append([float(errors[i,j]),self.label(ids[i])])
        row['relative_axial_mixed_and_circular_rows']=vals
        row['true_lower_witness_displacements']=np.linalg.norm((self.b@q[0])[self.ids[2:],0],axis=1).tolist()
        row['whole_displacement_bound_from_positive_partition']=self.coefficient_bound*float(np.linalg.norm(q[0],axis=1).max())
        row['initial_field_to_analytic_metric']=self.reference_discrepancy
        row['terminal_image_lower_from_analytic_mother_before_position_error']=(.913-.768-2*row['whole_displacement_bound_from_positive_partition'])/2 if self.phase==1. else None
        row['phase_seed']=list(self.seed)
        row['merit']+=.18*float(np.mean(np.sort(abs(errors[:,1]))[-min(len(ids),32):]))
        for k in ('D_gap_lower','marked_fixed_error','preserved_tip_z'):row.pop(k,None)
        return row,pack
