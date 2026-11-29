"""Five physical turns with the full original word and independent symmetric additions."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from continuous_dwell_material_jets import Jet,add,scale
from continuous_dwell_cartesian_position import vec,norm
from continuous_dwell_positive_fibre import ANCHORS
from mixed_type_lip_waypoints import hull_margin
from prescribed_exit_dwell_position import Model as Planar
from symmetric_tail_arclength_arc import SymmetricArc

def extra(sp):
    return 5*(sp["normal_modes_per_turn"]+sp["symmetric_modes_per_turn"])


class Model(Planar):
    def __init__(self,w,side,collar,q,raw,phase):
        modes = w.sp["normal_modes_per_turn"]
        added = w.sp["symmetric_modes_per_turn"]
        offset = len(raw)-extra(w.sp)
        super().__init__(w,side,collar,q,raw[:offset])
        old = list(self.dwell)
        reciprocal = 1/(1/old[0]+1/old[-1])
        previous = self.arcs
        self.arcs = []
        for i,arc in enumerate(previous):
            words = raw[offset+i*modes:offset+(i+1)*modes]
            begin = offset+5*modes+i*added
            self.arcs.append(SymmetricArc(arc,self.sc,reciprocal,w.central,words,raw[begin:begin+added],phase))
        self.deduction = sum(x.half_cost for x in self.arcs)
        self.dwell[0] = old[0]-self.deduction
        self.dwell[-1] = old[-1]-self.deduction
        if np.any(self.dwell[0].v.real<=0) or np.any(self.dwell[-1].v.real<=0):
            raise ArithmeticError("actual positive R932 endpoint dwell was not representable")
        self.end_ratios = [self.dwell[0]/old[0],self.dwell[-1]/old[-1]]
        zero = 0*self.theta
        s=zero
        x=[zero]*3
        self.segments=[]
        for i,(mass,V) in enumerate(zip(self.dwell,self.V)):
            self.segments.append((s,x,mass,None,V))
            s=s+mass
            x=add(x,scale(mass,V))
            if i<len(self.arcs):
                arc=self.arcs[i]
                m,y=arc.full(self.sc)
                self.segments.append((s,x,m,arc,None))
                s=s+m
                x=add(x,y)
        self.end_length=s
        self.end_position=x
        self.closure=np.maximum(abs(s.v.real-w.central),norm(vec(x)-vec(self.goal)))
        self._statistics={}

    def stats(self,count):
        if count in self._statistics:return self._statistics[count]
        q=self.q;Q=len(q);index=np.arange(Q);V=np.stack([vec(v) for v in self.V],axis=1)
        dw=np.stack([v.v.real for v in self.dwell],axis=-1)
        first=np.einsum("qi,qij->qj",dw,V);second=np.einsum("qi,qij,qik->qjk",dw,V,V)
        M=dw.sum(axis=1);mins=np.full(Q,np.inf);max_k=np.zeros(Q)
        nodes,weights=leggauss(count)
        nq = len(q)
        t = np.repeat((1+nodes)/2,nq)
        ix = np.tile(index,count)
        weights = weights[:,None]/2
        max_lift = 0.
        max_inverse = 0.
        for arc in self.arcs:
            v=Jet(t)
            _,T,acc,err,speed=arc.physical(v,ix,self.sc)
            T=vec(T).reshape(count,nq,3)
            speed=speed.real.reshape(count,nq)
            bending=norm(np.stack(acc,axis=-1).real).reshape(count,nq)
            mins=np.minimum(mins,np.min(speed,axis=0))
            max_k=np.maximum(max_k,np.max(bending,axis=0))
            weight=weights*speed
            M+=np.sum(weight,axis=0)
            first+=np.einsum("nq,nqi->qi",weight,T)
            second+=np.einsum("nq,nqi,nqj->qij",weight,T,T)
            max_lift=max(max_lift,float(np.max(abs(2*arc.c.v[ix]*arc.J.value(t,ix)),initial=0.)))
            max_inverse=max(max_inverse,err)
        mean=first/M[:,None];cov=second/M[:,None,None]-mean[:,:,None]*mean[:,None,:]
        full=np.linalg.eigvalsh(cov)[:,0]
        scaled=np.array([1.,1.,1.])/np.stack([np.ones(Q),np.cos(self.theta.v.real),np.sin(self.theta.v.real)],axis=-1)
        scaled_cov=scaled[:,:,None]*cov*scaled[:,None,:]
        scaled_min=np.linalg.eigvalsh(scaled_cov)[:,0]
        chosen=V[:,ANCHORS,:];ctr=chosen-chosen.mean(axis=1,keepdims=True)
        scatter=np.linalg.eigvalsh(np.einsum("qij,qik->qjk",ctr,ctr))[:,0]
        lower=dw[:,ANCHORS].min(axis=1)*scatter/self.w.central
        scaled_target=vec(self.rhs[1:])*scaled/self.rhs[0].v.real[:,None]
        margin=hull_margin(np.swapaxes(V*scaled[:,None,:],0,1),scaled_target)
        mat=np.concatenate((np.ones((Q,4,1)),chosen),axis=-1)
        moment_singular=np.linalg.svd(mat,compute_uv=False)[:,-1]
        mass_q=self.end_length.d;mass_qq=self.end_length.dd
        residual=[x-y for x,y in zip(self.end_position,self.goal)]
        qerr=norm(np.stack([x.d.real for x in residual],axis=-1))
        qqerr=norm(np.stack([x.dd.real for x in residual],axis=-1))
        result=dict(minimum_unscaled_four_anchor_moment_singular=float(min(moment_singular)),
             maximum_terminal_first_angular_moment_residual=float(max(np.max(abs(mass_q)),max(qerr))),
             maximum_terminal_second_angular_moment_residual=float(max(np.max(abs(mass_qq)),max(qqerr))),
             minimum_unscaled_covariance_around_returned_mean=float(min(full)),
             minimum_scaled_physical_length_covariance=float(min(scaled_min)),
             minimum_covariance_material_psi=float(q[np.argmin(full)]),
             minimum_true_dwell_covariance_bound=float(min(lower)),
             minimum_covariance_minus_same_angle_bound=float(min(full-lower)),
             minimum_physical_anchor_dwell=float(np.min(dw[:,ANCHORS])),
             minimum_sampled_four_base_mass=float(min(np.min(v.v.real) for v in self.base)),
             minimum_sampled_transformed_four_mass=float(min(np.min(v.v.real) for v in self.after)),
             four_corner_count=int(sum(self.chi.v.real==1)),full_six_corner_count=int(sum(self.chi.v.real<1)),
             minimum_free_positive_fraction=float(min(self.alpha.v.real)),actual_full_six_hull_minimum=float(min(margin)),
             minimum_actual_positive_speed=float(min(mins)),maximum_true_transverse_curvature=float(max(max_k)),
             actual_endpoint_error=float(max(self.closure)),maximum_physical_length_quadrature_error=float(max(abs(M-self.w.central))),
             maximum_physical_vector_quadrature_error=float(max(norm(first-vec(self.goal)))),
             minimum_reserved_length=float(min(self.reserved.v.real)),maximum_reserved_length=float(max(self.reserved.v.real)),
             minimum_yaw=float(min(self.theta.v.real)),maximum_yaw=float(max(self.theta.v.real)),
             maximum_world_axis_yaw_excursion=float(max(np.max(abs(np.arctan2(vec(self.V[i])[:,2],vec(self.V[i])[:,1])-
                     sign*self.theta.v.real)) for i,sign in ((1,1),(4,-1)))),
             quadrature_order=count)
        result.update(self.retention)
        result.update(minimum_true_endpoint_dwell_retained_ratio=float(min(np.min(a.v.real) for a in self.end_ratios)),
                      maximum_actual_each_end_dwell_deduction=float(np.max(self.deduction.v.real)),
                      maximum_sampled_arc_out_of_plane_height=max_lift,
                      maximum_true_arc_curvature_analytic_upper=float(max(np.max(a.curvature_bound.v.real) for a in self.arcs)),
                      minimum_physical_lift_scale=float(min(np.min(a.beta.v.real) for a in self.arcs)),
                      maximum_old_clock_physical_inverse_residual=max_inverse)
        result["minimum_symmetric_scale"]=float(min(np.min(a.gamma.v.real) for a in self.arcs))
        result["minimum_continuous_squared_slope_room"]=float(min(np.min(a.squared_room.v.real) for a in self.arcs))
        for j,key in enumerate(("amplitude","curvature","signed_cross_integral","added_squared_integral")):
            result["maximum_scale_cost_"+key]=float(max(np.max(a.response_terms[j]) for a in self.arcs))
        self._statistics[count]=result
        return result
