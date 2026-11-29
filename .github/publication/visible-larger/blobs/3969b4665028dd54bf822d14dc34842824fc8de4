"""Paired R987 end payments, all eleven segments and fixed-material Cartesian derivatives."""
import numpy as np
from continuous_dwell_material_jets import add,scale
from continuous_dwell_cartesian_position import vec,norm
from curved_dwell_four_moment_position import Model as Curved,extra as previous_extra
from strong_end_clamped_normal_profiles import EndDwell,END_WORDS,EXTRA

def extra(sp):
    return previous_extra(sp)+EXTRA


class Model(Curved):
    def __init__(self,w,side,collar,q,raw,phase,*,column_base=None,physical_kick=None):
        super().__init__(w,side,collar,q,raw[:-EXTRA],phase,column_base=column_base,physical_kick=physical_kick)
        self.raw=raw
        self.before=list(self.dwell)
        previous=list(self.curved)
        self.curved=list(previous)
        self.curved[0]=EndDwell(previous[0],self.before[5],raw[-EXTRA:-END_WORDS],phase,w.central,w.sp)
        self.curved[5]=EndDwell(previous[5],self.before[0],raw[-END_WORDS:],phase,w.central,w.sp)
        a,b=self.curved[0],self.curved[5]
        h=(self.before[0]*(previous[0].k-a.k)-self.before[5]*(previous[5].k-b.k))/(a.k+b.k)
        self.end_payment=h
        self.dwell[0]=self.before[0]+h
        self.dwell[5]=self.before[5]-h
        self.strong_retention=[self.dwell[i]/self.before[i] for i in (0,5)]
        self.end_ratios=[a*b for a,b in zip(self.end_ratios,self.strong_retention)]
        for i in (0,5):
            self.curved[i].bind(self.dwell[i])
            if not np.all(self.dwell[i].v.real>0):
                raise ArithmeticError("nonpositive post-compensation end interval")
        zero=0*self.theta;position=[zero]*3;start=zero;self.segments=[]
        for i,curve in enumerate(self.curved):
            mass=self.dwell[i]
            self.segments.append((start,position,mass,curve,None))
            start=start+mass;position=add(position,scale(mass*curve.k,self.V[i]))
            if i<len(self.arcs):
                arc=self.arcs[i];length,disp=arc.full(self.sc)
                self.segments.append((start,position,length,arc,None))
                start=start+length;position=add(position,disp)
        self.end_length=start;self.end_position=position
        self.closure=np.maximum(abs(start.v.real-w.central),norm(vec(position)-vec(self.goal)))
        self.physical_position_error=[sum(ax[j]*v for ax,v in zip(self.axes,position))-
                        sum(ax[j]*v for ax,v in zip(self.original_axes,self.original_goal)) for j in range(3)]
        self._statistics={}

    def stats(self,count):
        if count in self._statistics:return self._statistics[count]
        out=super().stats(count)
        ends=[self.curved[i] for i in (0,5)]
        out.update(minimum_strong_end_retained_fraction=float(min(np.min(a.v.real) for a in self.strong_retention)),
            maximum_strong_end_energy=float(max(np.max(a.added_energy.v.real) for a in ends)),
            maximum_measured_projection_minus_exact_orthogonal_energy=float(max(np.max(abs(a.projection_energy_error.v)) for a in ends)),
            maximum_strong_end_length_exchange=float(np.max(abs(self.end_payment.v))),
            maximum_strong_end_first_angular_exchange=float(np.max(abs(self.end_payment.d))),
            maximum_strong_end_second_angular_exchange=float(np.max(abs(self.end_payment.dd))),
            minimum_strong_end_true_curvature_reserve=float(min(np.min(a.curvature_reserve.v.real) for a in ends)),
            maximum_strong_end_used_curvature_derivative_reserve=float(max(np.max(abs(a.added_derivative_bound.v/a.curvature_reserve.v)) for a in ends)))
        return out

    def fibre_at(self,index):
        out=super().fibre_at(index)
        def row(a):return [float(v[index].real) for v in (a.v,a.d,a.dd)]
        out["R987_before_end_pair_lengths"]=[row(self.before[i]) for i in (0,5)]
        out["R987_two_paid_lengths"]=[row(self.dwell[i]) for i in (0,5)]
        out["R987_energy"]=[row(self.curved[i].added_energy) for i in (0,5)]
        out["R987_signed_end_exchange"]=row(self.end_payment)
        return out

    def arclength_site_response(self,index,local):
        ix=np.array([index])
        words=[x.at(ix) for x in self.raw]
        h=1.e-24
        B=[]
        mark=np.array([local])
        pos=self.read(mark,ix).real[0]
        for axis in range(3):
            kick=[0.,0.,0.];kick[axis]=1j*h
            model=Model(self.w,self.side,self.collar,self.q[ix],words,self.phase,
                        column_base=self,physical_kick=kick)
            B.append(model.read(mark,np.array([0])).imag[0,0]/h)
        cols=np.array(B)
        segment=next((i for i,(b,_,m,_,_) in enumerate(self.segments)
                      if local<(b.v[index]+m.v[index]).real),10)
        return dict(segment=segment,actual_response_includes_R974_four_moments_and_moving_material_inverse=True,
            R971_common_rotation_and_two_physical_lengths=dict(actual_physical_response_columns=cols.tolist(),
                actual_absolute_physical_three_column_determinant=float(abs(np.linalg.det(cols))),
                actual_physical_three_column_singular_values=np.linalg.svd(cols,compute_uv=False).tolist(),
                mixed_angular_gram_by_three_independent_physical_slopes=(np.stack((pos[1],2*pos[2]))@cols.T).tolist()))
