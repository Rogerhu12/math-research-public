"""Developed lower curves with a monotone change of the true normal height and complete donor shape controls."""
import numpy as np
from r938_released_cartesian_sections_of_the_graded_sphere_and_the_official_weak_shape import GradedSphere
from r938_one_weakly_bent_reference_and_its_polynomial_planar_velocity_fields import clock_jet,WEAK,LEFT,RIGHT
from r938_arclength_on_nested_turning_curves_and_the_complete_cartesian_second_jet import shifted_argument,field
from r938_convex_developed_lower_rings_and_their_finite_angular_clock import overview
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import S,IS,layout
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,compose,prod
from r938_released_cartesian_fields_on_the_turned_back_scale_four_sphere import smooth_jet
from r938_a_warm_cartesian_turned_back_sphere_with_resolved_ramp_and_two_quarter_constraints import blend

def integral_smooth(j):
    x=j[:,0];t=np.clip(x,0.,1.)
    d=30*t*t*(1.-t)**2*((x>0)&(x<1))
    return compose(j,IS(x),S(x),d)

class SupportedSphere(GradedSphere):
    def __init__(self,nr,na,hot,donor,graded_donor,independent=False):
        super().__init__(nr,na,hot,donor,independent)
        self.alphas=np.asarray(graded_donor['time_nodes'])
        self.earlier=np.asarray(graded_donor['node_coefficients'],dtype=float)
        self.mode=graded_donor['selected_layer_family']
        self.original_columns=self.nvar
        if self.earlier.shape!=(len(self.alphas),self.original_columns,3):
            raise ValueError('official graded shape does not match its original physical basis')
        self.nvar+=3+3+3+3+3
        self.mix=1.;self.boost=0.;self.oval_packets={}
        self.lastkey=None
        self.early_labels=np.flatnonzero((self.s<layout()[3])&(self.s>=layout()[3]-.18)
            &((self.p==0.)|(self.p==np.pi)))
        self.lowring=np.flatnonzero(self.s==layout()[3]-5/32)

    def choose(self,mix,boost):
        self.mix=float(mix);self.boost=float(boost);self.lastkey=None;self.cache=None

    def oval(self,t):
        if t in self.oval_packets:return self.oval_packets[t]
        G=self.raw;U,Y,Z=np.moveaxis(G,-1,0);H=Z+constant(1.);a=WEAK+(1.-WEAK)*S(t)
        A=constant(np.full(len(U),a))
        developed=U+np.pi*WEAK*prod(H,clock_jet(U)[0]-constant(.5))
        v,res=shifted_argument(U,H,A,developed)
        th=np.pi*a*clock_jet(v)[0];e=np.exp(-1j*th[:,0]);n=1j*compose(th,e,-1j*e,-e)
        base=field(G,t,'shear')[0]
        patches,errs=overview(self.s,self.p,t)
        for ids,shape,local,nn in patches:base[ids]=shape;v[ids]=local;n[ids]=nn
        if t==0:
            self.zero_oval_correction=self.initial_weak-base
            base=self.initial_weak.copy()
        else:
            if not hasattr(self,'zero_oval_correction'):self.oval(0.)
            base+=(1.-S(t))*self.zero_oval_correction
        # A finite diffeomorphism of normal coordinates, identical at both real witness ends.
        strip=prod(smooth_jet((v-constant(LEFT))/.12),smooth_jet((constant(RIGHT)-v)/.12))
        height=H-.05*integral_smooth((H-constant(.05))/.05)-.075*smooth_jet((H-constant(.12))/.30)
        dh=S(t)*prod(strip,height)
        shift=prod(n,dh)
        motion=np.stack((shift.real,np.zeros_like(H),shift.imag),axis=-1)
        packet=(base,motion,dh,n,v,float(max(res,*errs)))
        self.oval_packets[t]=packet
        return packet

    def select(self,t):
        t=float(t);key=(self.mix,self.boost,t)
        if self.lastkey==key:return
        # Restore the actual former basis on these exact labels before reading the earlier correction.
        self.phase=None;GradedSphere.select(self,t)
        parent=self.primitives[t];base_columns=self.b
        old=self.earlier[0] if t==0 else blend(self.alphas,self.earlier,t)
        old_motion=base_columns@old
        X,move,dh,nn,v,self.inverse_error=self.oval(t)
        G=self.raw;U,Y,Z=np.moveaxis(G,-1,0);H=Z+constant(1.)
        # Three actual component shapes provide independent changes of normal height across the deep turn.
        scale=max(1.,abs(RIGHT-LEFT));mid=constant((LEFT+RIGHT)/2)
        bend=(v-mid)/scale
        hh=prod(dh,H);yy=prod(dh,Y)
        extras=[self.null(old_motion),
                self.null(parent-X),self.null(move)]
        profiles=[]
        for x in (dh,prod(dh,bend),yy,hh,prod(yy,bend),prod(dh,prod(Y,Y))):
            profiles.append(x)
        self.b=np.concatenate([base_columns,*extras,self.null(np.stack(profiles,axis=2))],axis=2)
        if self.b.shape[2]!=self.nvar:raise ArithmeticError('supported full-space column layout mismatch')
        self.primitives={t:parent if self.mix==0. else parent+self.mix*(X+self.boost*move-parent)}
        self.lastkey=key;self.phase=t;self.cache=None

    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        row=dict(row);Y=packet[0];E=packet[4]
        if len(self.early_labels):
            ids=self.early_labels
            row['low_quarter_two_meridian_max_gram']=float(np.max(abs(E[ids]-1.)))
        if len(self.lowring):
            ids=self.lowring
            v=Y[ids,2];ref=self.g[ids,1,1]
            diff=np.sum(v*v,axis=1)/ref-1;i=int(np.argmax(abs(diff)))
            row['entire_sampled_five_thirtyseconds_ring_angular_error']=[self.label(int(ids[i])),float(diff[i])]
        row['core_normal_height_multiplier_before_free_corrections']=1+self.boost*S(self.phase)
        return row,packet
