"""One actual Cartesian position on each material label, blended between complete mobile helical shells."""
import numpy as np
from r938_free_chord_comparisons_and_both_rigid_parities_on_the_entire_material_sample import endpoint_comparisons
from r938_all_real_helical_geodesic_latitudes_their_binormals_and_true_cross_section_columns import FrenetShell
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import field as original_field

def proper_fit(a,b):
    u,_,vt=np.linalg.svd(a.T@b)
    signs=np.array([1.,1.,np.sign(np.linalg.det(u@vt))])
    return (u*signs)@vt

REFERENCE_TIMES=(0.,.16,.34,.53,.72,.86,1.)

def parameter(t):
    i=int(np.clip(np.searchsorted(REFERENCE_TIMES,t,side='right')-1,0,len(REFERENCE_TIMES)-2))
    a,b=REFERENCE_TIMES[i:i+2]
    z=(t-a)/(b-a)
    return float(a+(b-a)*z**3*(10.+z*(-15.+6.*z)))

def geometric_time(nodes,physical_time):
    """A common scalar C2 clock, flat through second order at every current keyframe."""
    if not nodes[0] <= physical_time <= nodes[-1]:
        raise ValueError('physical time outside the closed unit interval')
    index=int(np.clip(np.searchsorted(nodes,physical_time,side='right')-1,0,len(nodes)-2))
    a,b=nodes[index:index+2]
    v=(physical_time-a)/(b-a)
    z=min(v,1.-v)
    weight=z**3*(10.+z*(-15.+6.*z))
    return float(a+(b-a)*weight if v<=.5 else b-(b-a)*weight)

def physical_time_for(nodes,t):
    if t in nodes:return float(t)
    i=int(np.searchsorted(nodes,t)-1)
    a,b=map(float,nodes[i:i+2])
    for _ in range(54):
        m=(a+b)/2
        if geometric_time(nodes,m)<t:a=m
        else:b=m
    return (a+b)/2

def physical_position(mesh,nodes,controls,tau):
    t=geometric_time(nodes,tau)
    mesh.select(t)
    return mesh.primitives[t]+mesh.b@pair_field(nodes,controls,t)

def interval_time(a,b,h):
    wanted=(1.-h)*parameter(a)+h*parameter(b)
    for _ in range(48):
        mid=(a+b)/2
        if parameter(mid)<wanted:a=mid
        else:b=mid
    return float((a+b)/2)

def bracket(nodes,t):
    i=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
    lo,hi=parameter(nodes[i]),parameter(nodes[i+1])
    return i,float((parameter(t)-lo)/(hi-lo))

def pair_field(nodes,controls,t):
    i,h=bracket(nodes,t)
    return (1.-h)*controls[i]+h*controls[i+1]

def bound_interval(t0,t1):
    """Lower bound at every blend fraction; upper bound follows by convexity of the Gram matrix."""
    eig0=np.linalg.eigvalsh(t0@t0.transpose(0,2,1))
    eig1=np.linalg.eigvalsh(t1@t1.transpose(0,2,1))
    dif=t1-t0
    d=np.linalg.eigvalsh(dif@dif.transpose(0,2,1))[:,-1]
    l0,l1=eig0[:,0],eig1[:,0]
    s=np.clip(np.divide(l0+d-l1,2*d,out=np.zeros_like(d),where=d>0),0,1)
    lower=(1-s)*l0+s*l1-s*(1-s)*d
    return lower,np.maximum(eig0[:,1],eig1[:,1]),s

def select_pose(mesh,endpoint):
    f=mesh.f
    tang0=mesh.W@f[:,1:3]
    tang1=mesh.W@endpoint[:,1:3]
    p0=f[:,0];p1=endpoint[:,0]
    rotations=[('world',np.eye(3)),('positions',proper_fit(p1-p1.mean(axis=0),p0-p0.mean(axis=0))),
               ('tangents',proper_fit(tang1.reshape(-1,3),tang0.reshape(-1,3)))]
    for tag,idx in [('central belt',mesh.side),('left cap',mesh.caprows[0]),('right cap',mesh.caprows[1])]:
        rotations.append((tag,proper_fit(tang1[idx].reshape(-1,3),tang0[idx].reshape(-1,3))))
    rows=[];chosen=None
    for tag,rotation in rotations:
        translation=p0.mean(axis=0)-p1.mean(axis=0)@rotation
        t1=tang1@rotation
        lower,upper,arg=bound_interval(tang0,t1)
        # This sufficient lower estimate can be negative. Also compare rank on actual interior positions.
        minimum=1.;index=0;fraction=0.
        for t in (.10,.25,.40,.50,.60,.75,.90):
            tang=(1.-t)*tang0+t*t1
            eig=np.linalg.eigvalsh(tang@tang.transpose(0,2,1))
            i=np.argmin(eig[:,0])
            if eig[i,0]<minimum:minimum=float(eig[i,0]);index=int(i);fraction=t
        rows.append(dict(source=tag,determinant=float(np.linalg.det(rotation)),orthogonality_residual=float(abs(rotation.T@rotation-np.eye(3)).max()),
             lower_gram_for_every_fraction=float(lower.min()),upper_gram_for_every_fraction=float(upper.max()),
             observed_minimum=minimum,where=[mesh.label(index),fraction],rotation=rotation.tolist(),translation=translation.tolist()))
        key=(minimum,float(np.quantile(lower,.025)),float(lower.min()))
        if chosen is None or key>chosen[0]:chosen=(key,rotation,translation,tag)
    return chosen[1],chosen[2],chosen[3],rows

class StraightMoments:
    def __init__(self,base,seed,coeff,rotation):
        self.B=base.B;self.base=base
        self.start=base.reduce(np.concatenate([original_field(base.raw[i:i+1500],0.) for i in range(0,len(base.raw),1500)]))
        self.terminal=np.stack(base.moments(1.,seed,coeff[-6:].ravel(),coeff[:-6]),axis=1)
        self.end=self.terminal@rotation
        self.progress=0.
    def moments(self,phase,seed,angles,coef):
        if np.any(angles):raise ValueError('this Cartesian interval uses only its actual spatial columns')
        z=(1.-self.progress)*self.start+self.progress*self.end+self.B@coef
        return z[:,0],z[:,1],z[:,2]
    def angle_moments(self,phase,seed,angles):
        return np.broadcast_to(0.,(len(self.start),3,18,3))

class CartesianPath(FrenetShell):
    def receive_endpoint(self,coeff,seed,angle_phases,radius):
        self.choose(seed);self.phases=angle_phases
        super().select(1.)
        old_q=np.stack((coeff,np.zeros_like(coeff)))
        record,pack=super().sample(old_q,1.,radius)
        self.endpoint=pack[0].copy()
        self.origin_endpoint_row=dict(operator=record['operator'],curvature=record['curvature'],ball=record['balls'],
            diameter=record['D'],chords=record['genuine_material_pair_lower'],terminal_nonlinear_angles=coeff[-6:].ravel().tolist())
        return self.origin_endpoint_row

    def set_path(self,coeff,rotation,translation,knots):
        self.nodes=np.asarray(knots);self.rotated=self.endpoint@rotation
        self.rotated[:,0]+=translation
        if not getattr(self,'straight',False):
            self.short.tables=[StraightMoments(tab,self.seed,coeff,rotation) for tab in self.short.tables]
        else:
            for tab in self.short.tables:tab.end=tab.terminal@rotation
        self.straight=True;self.phase=None;self.actual_key=None;self.derivative_key=None
        self.cache=None;self.frenet_key=None
        # A single constant proper rotation and translation were applied to the six true endpoint jets.
        self.fields={};self.registration_key=None
    def select(self,t):
        if not getattr(self,'straight',False):return super().select(t)
        phase=float(t)
        if phase==self.phase:return
        s=parameter(phase)
        base=(1.-s)*self.f+s*self.rotated
        self.fields={(phase,self.seed):base}
        self.primitives={phase:base}
        self.phase=phase;self.actual_key=None;self.derivative_key=None;self.cache=None
        for tab in self.short.tables:tab.progress=s

    def sample(self,q,dummy,tau):
        if getattr(self,'straight',False) and np.any(q[0,-6:]):
            raise ValueError('six unused nonlinear slots must remain zero on the Cartesian interval field')
        row,packet=super().sample(q,dummy,tau)
        if getattr(self,'straight',False):
            row=dict(row)
            for key in ('whole_displacement_bound_from_positive_partition_and_curve_speed',
                        'terminal_image_lower_from_analytic_mother_before_position_error','actual_nonlinear_angles'):
                row.pop(key,None)
            row['terminal_shape_source_angles']=self.origin_endpoint_row['terminal_nonlinear_angles']
            row['true_lower_witness_displacements']=np.linalg.norm((packet[8]-self.f[:,0])[self.ids[2:]],axis=1).tolist()
            if self.phase==1.:
                key=np.ascontiguousarray(q[0]).tobytes()
                if self.registration_key!=key:
                    self.registration=endpoint_comparisons(self,packet[8])
                    self.registration_key=key
                result=self.registration
                row['registered_trial_lower_millionths']=result['combined_binary_lower_millionths']
                row['greatest_contraction_millionths']=result['all_labelled_chord_shortening']['lower_millionths']
                row['chord_record']=result['all_labelled_chord_comparison']
                row['shortening_record']=result['all_labelled_chord_shortening']
                row['merit']+=34.*(max(0.,.283-result['combined_binary_lower_millionths']/1.e6)-max(0.,.283-row['genuine_material_pair_lower']))
                row['merit']+=4.*max(0.,.58-result['all_labelled_chord_shortening']['lower_millionths']/1.e6)
        return row,packet
    def parity(self,packet):
        if getattr(self,'straight',False) and self.phase==1.:
            return self.registration
        return super().parity(packet)
    def contact_derivatives(self):
        if not getattr(self,'straight',False):return super().contact_derivatives()
        return np.broadcast_to(0.,(len(self.s),6,18,3))
