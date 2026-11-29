"""The actual four-moment solution, all eleven physical intervals and derivatives of that solution."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from continuous_dwell_material_jets import Jet,add,scale,cos,sin
from continuous_dwell_cartesian_position import vec,norm
from continuous_dwell_positive_fibre import ANCHORS,four
from compensated_common_roll_position import Model as Roll,extra as roll_extra
from curved_dwell_bernstein_primitives import Dwell,CURVE_WORDS,WORDS_PER_DWELL

def extra(sp):
    return roll_extra(sp)+CURVE_WORDS

def jet_vector(v,key):
    return np.stack([getattr(x,key) for x in v],axis=-1)

def paid_lengths(V,d,k):
    unit=1+0*d[0]
    zero=0*d[0]
    matrix=[[unit for i in ANCHORS],*[[k[i]*V[i][axis] for i in ANCHORS] for axis in range(3)]]
    rhs=[zero,*[sum(m*(1-f)*v[j] for m,f,v in zip(d,k,V)) for j in range(3)]]
    def array(key):
        return np.stack([jet_vector(row,key) for row in matrix],axis=-2)
    A,D,DD=(array(s) for s in ("v","d","dd"))
    def solve(v):
        return np.linalg.solve(A,v[...,None])[...,0]
    h=solve(jet_vector(rhs,"v"))
    hq=solve(jet_vector(rhs,"d")-(D@h[...,None])[...,0])
    hqq=solve(jet_vector(rhs,"dd")-(DD@h[...,None])[...,0]-2*(D@hq[...,None])[...,0])
    return [Jet(h[:,i],hq[:,i],hqq[:,i]) for i in range(4)]

class Model(Roll):
    def __init__(self,w,side,collar,q,raw,phase,*,column_base=None,physical_kick=None):
        straight=Roll(w,side,collar,q,raw[:-CURVE_WORDS],phase,column_base=column_base)
        self.__dict__.update(straight.__dict__)
        self.straight=straight
        self.raw=raw
        self.collar=collar
        self.phase=phase
        d=list(straight.dwell)
        zero=0*self.theta
        # These independent physical coordinates keep the original roll fixed
        # when varying the optional lengths and pay the four anchor equations.
        if physical_kick is not None:
            one,fourth,delta_roll=physical_kick
            d[1]=d[1]+one
            d[4]=d[4]+fourth
            gx,gy,gz=self.goal
            c,s=cos(zero+delta_roll),sin(zero+delta_roll)
            dc=-2*sin((zero+delta_roll)/2)**2
            dy=dc*gy+s*gz
            dz=-s*gy+dc*gz
            roll_h=four(self.theta,[zero,zero,dy,dz])
            for j,i in enumerate(ANCHORS):
                d[i]=d[i]+roll_h[j]-one*self.anchor_columns[0][j]-fourth*self.anchor_columns[1][j]
            A,B,C=self.axes
            self.axes=[A,add(scale(c,B),scale(s,C)),add(scale(-s,B),scale(c,C))]
            self.goal=[gx,gy+dy,gz+dz]
        self.pre_curve_dwell=d
        self._statistics={}
        dstar=sum(d[i]**(-4) for i in ANCHORS)**(-.25)
        delta=sin(self.theta)*cos(self.theta)*dstar/(8*w.central)
        words=raw[-CURVE_WORDS:]
        self.curved=[]
        for i in range(6):
            subset=words[i*WORDS_PER_DWELL:(i+1)*WORDS_PER_DWELL]
            self.curved.append(Dwell(self.V[i],d[i],subset,delta,w.central,phase,w.sp))
        ratios=[a.k for a in self.curved]
        self.payments=paid_lengths(self.V,d,ratios)
        self.dwell=list(d)
        for i,h in zip(ANCHORS,self.payments):
            self.dwell[i]=d[i]+h
        for i,a in enumerate(self.curved):
            a.bind(self.dwell[i])
            for v in (self.dwell[i],a.k,a.B):
                if not all(np.isfinite(z).all() for z in (v.v,v.d,v.dd)):
                    raise ArithmeticError("nonfinite curved interval or angular payment")
            if column_base is None and (np.any(self.dwell[i].v<0) or
                      (i in ANCHORS and np.any(self.dwell[i].v<=0))):
                raise ArithmeticError("nonpositive physical anchor or negative physical interval")
        self.curve_anchor_fractions=[self.dwell[i]/d[i] for i in ANCHORS]
        self.end_ratios=[self.end_ratios[j]*self.curve_anchor_fractions[j] for j in (0,1)]
        self.segments=[]
        start=zero;position=[zero]*3
        for i,curve in enumerate(self.curved):
            mass=self.dwell[i];direction=self.V[i]
            self.segments.append((start,position,mass,curve,None))
            start=start+mass
            position=add(position,scale(mass*curve.k,direction))
            if i<len(self.arcs):
                arc=self.arcs[i]
                length,displacement=arc.full(self.sc)
                self.segments.append((start,position,length,arc,None))
                start=start+length
                position=add(position,displacement)
        self.end_length=start
        self.end_position=position
        self.closure=np.maximum(abs(start.v.real-w.central),norm(vec(position)-vec(self.goal)))
        # Source residuals in the actual fixed incoming frame.
        original=self.original_axes
        self.physical_position_error=[]
        for j in range(3):
            a=sum(axis[j]*x for axis,x in zip(self.axes,position))
            b=sum(axis[j]*x for axis,x in zip(original,self.original_goal))
            self.physical_position_error.append(a-b)

    def stats(self,count):
        if count in self._statistics:
            return self._statistics[count]
        # Its unchanged five-turn kinematics and the old model's whole moment
        # statistics are distinct. Recompute all full-field aggregates below.
        result=dict(self.straight.stats(count))
        nodes,weights=leggauss(count)
        q=self.q;Q=len(q)
        t=np.repeat((1+nodes)/2,Q)
        ix=np.tile(np.arange(Q),count)
        n=Jet(t)
        first=np.zeros((Q,3));second=np.zeros((Q,3,3));mass=np.zeros(Q)
        maxk=0.;speedmin=np.inf
        for index,arc in enumerate([*self.arcs,*self.curved]):
            if index<len(self.arcs):
                _,T,acc,_,speed=arc.physical(n,ix,self.sc)
                K=norm(np.stack(acc,axis=-1).real)

            else:
                _,_,T,derivative,rate,_=arc.primitive(n,ix)
                speed=rate.v
                K=np.divide(norm(vec(derivative)),speed.real,out=np.zeros(len(ix)),
                            where=speed.real>0)
            positive=speed.real[speed.real>0]
            if positive.size:
                speedmin=min(speedmin,float(np.min(positive)))
            maxk=max(maxk,float(np.max(K)))
            v=vec(T).reshape(count,Q,3)
            wt=weights[:,None]*speed.real.reshape(count,Q)/2
            mass+=wt.sum(axis=0)
            first+=np.einsum("nq,nqc->qc",wt,v)
            second+=np.einsum("nq,nqi,nqj->qij",wt,v,v)
        mean=first/mass[:,None]
        cov=second/mass[:,None,None]-mean[:,:,None]*mean[:,None,:]
        cv=np.linalg.eigvalsh(cov)[:,0]
        A=np.stack([self.curved[i].k.v.real[:,None]*vec(self.V[i]) for i in ANCHORS],axis=1)
        centered=A-A.mean(axis=1,keepdims=True)
        scatter=np.linalg.eigvalsh(np.einsum("qji,qjk->qik",centered,centered))[:,0]
        lengths=np.stack([self.dwell[i].v.real for i in ANCHORS],axis=1)
        lower=lengths.min(axis=1)*scatter/self.w.central
        diag=np.stack([np.ones(Q),1/np.cos(self.theta.v.real),1/np.sin(self.theta.v.real)],axis=-1)
        matrix=np.concatenate([np.ones((Q,4,1)),A],axis=-1)
        error=self.physical_position_error
        result.update(minimum_unscaled_four_anchor_moment_singular=float(np.min(np.linalg.svd(matrix,compute_uv=False)[:,-1])),
            maximum_terminal_first_angular_moment_residual=float(max(np.max(abs(self.end_length.d)),np.max(norm(jet_vector(error,"d").real)))),
            maximum_terminal_second_angular_moment_residual=float(max(np.max(abs(self.end_length.dd)),np.max(norm(jet_vector(error,"dd").real)))),
            maximum_actual_common_frame_endpoint_position_residual=float(np.max(norm(jet_vector(error,"v").real))),
            maximum_actual_common_frame_endpoint_angular_residual=float(np.max(norm(jet_vector(error,"d").real))),
            maximum_actual_common_frame_endpoint_second_residual=float(np.max(norm(jet_vector(error,"dd").real))),
            minimum_unscaled_covariance_around_returned_mean=float(np.min(cv)),
            minimum_scaled_physical_length_covariance=float(np.min(np.linalg.eigvalsh(diag[:,:,None]*cov*diag[:,None,:])[:,0])),
            minimum_covariance_material_psi=float(q[np.argmin(cv)]),
            minimum_physical_anchor_dwell=float(np.min(lengths)),minimum_true_dwell_covariance_bound=float(np.min(lower)),
            minimum_covariance_minus_same_angle_bound=float(np.min(cv-lower)),
            maximum_true_transverse_curvature=maxk,actual_endpoint_error=float(np.max(self.closure)),
            maximum_physical_length_quadrature_error=float(np.max(abs(mass-self.w.central))),
            maximum_physical_vector_quadrature_error=float(np.max(norm(first-vec(self.goal)))),
            minimum_actual_positive_speed=speedmin,
            minimum_R974_anchor_retention=float(min(np.min(v.v.real) for v in self.curve_anchor_fractions)),
            maximum_R974_paid_anchor_length_change=float(max(np.max(abs(v.v)) for v in self.payments)),
            maximum_R974_measured_direction_loss=float(max(np.max(abs(1-a.k.v)) for a in self.curved)),
            maximum_R974_actual_squared_word_integral=float(max(np.max(a.B.v.real) for a in self.curved)),
            maximum_R974_dwell_curvature_analytic_upper=float(max(np.max(a.analytic_curvature_bound.v.real) for a in self.curved)),
            minimum_true_endpoint_dwell_retained_ratio=float(min(np.min(v.v.real) for v in self.end_ratios)))
        self._statistics[count]=result
        return result

    def fibre_at(self,index):
        out=self.straight.fibre_at(index)
        def item(a):
            return [float(v[index].real) for v in (a.v,a.d,a.dd)]
        out["R974_pre_curve_lengths"]=[item(a) for a in self.pre_curve_dwell]
        out["R974_final_physical_lengths"]=[item(a) for a in self.dwell]
        out["R974_direction_retention"]=[item(a.k) for a in self.curved]
        out["R974_four_anchor_payment"]=[item(a) for a in self.payments]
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
