"""One physical Cartesian primitive of the five rational rotations and six possible dwells."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from continuous_dwell_material_jets import Jet,jet,sin,cos,sqrt,add,scale
from continuous_dwell_positive_fibre import geometry,allocate,ANCHORS,R
from continuous_dwell_arc_primitives import Arc
from mixed_type_lip_waypoints import hull_margin
from periodic_tail_lip_field import temporal


class Words:
    def __init__(self,w,q,alpha):
        q=Jet(np.asarray(q),1.)
        shift=w.donor.shift*alpha
        if w.family=="middle-gc":a=q-shift
        elif w.family=="long-gc":a=q+.16*sin(q-shift)+.075*sin(2*q+.7*alpha)
        else:a=q
        rows=[1+0*q]
        for k in range(1,w.sp["angular_modes"]+1):rows.extend((cos(k*a),sin(k*a)))
        self.basis=[np.stack([getattr(v,k) for v in rows],axis=-1) for k in ("v","d","dd")]
        self.time=temporal(alpha,w.sp["time_modes"])
    def values(self,z):
        r=np.einsum("rktc,t->rk",z,self.time,optimize=True)
        arr=[B@r.T for B in self.basis]
        return [Jet(*(a[:,j] for a in arr)) for j in range(len(r))]
    def adj(self,y):
        w=sum(B.T@a for B,a in zip(self.basis,y))
        return (w.T[:,:,None]*self.time)[...,None]


def components(j):
    return [Jet(*(a[...,i] for a in j)) for i in range(3)]
def vec(j):
    return np.stack([x.v.real for x in j],axis=-1)
def norm(x):return np.linalg.norm(x,axis=-1)


class Model:
    def __init__(self,w,side,collar,q,raw):
        self.w=w;self.side=side;self.q=q
        C,T=collar.edge_data(q);self.C=components(C);T=components(T);z=T[2]
        p=self.horizontal=sqrt(1-z*z)
        if np.any(p.v.real<.2):raise ArithmeticError("actual endpoint frame reached vertical")
        e=1-2*side;zero=0*z
        self.axes=[T,[(z*t-d)/p for t,d in zip(T,(0,0,1))],
                     [-e*T[1]/p,e*T[0]/p,zero]]
        G=[-.5*z,.5*p,zero];self.goal=G
        self.theta,self.V,data,rhs,self.base,self.after=geometry(raw,w,G)
        self.arcs=[Arc(i,f,raw[5:]) for i,f in enumerate(data)]
        self.reserved=w.central-rhs[0]
        total=sum((arc.free_length for arc in self.arcs),zero)
        if np.any(total.v.real<=0):raise ArithmeticError("nonpositive continuous free arclength")
        rate=rhs[0]/total
        if np.any(rate.v.real<=0):raise ArithmeticError("allocated spherical rotations exhaust actual central length")
        free=[rhs[0],*[rate*sum(arc.free_position[i] for arc in self.arcs) for i in range(3)]]
        self.dwell,self.alpha,self.chi=allocate(self.theta,self.V,rhs,self.after,free)
        self.sc=rate*self.alpha
        s=zero;x=[zero]*3;self.segments=[]
        for i,(mass,V) in enumerate(zip(self.dwell,self.V)):
            self.segments.append((s,x,mass,None,V))
            s=s+mass;x=add(x,scale(mass,V))
            if i==5:break
            arc=self.arcs[i];m,y=arc.full(self.sc)
            self.segments.append((s,x,m,arc,None))
            s=s+m;x=add(x,y)
        self.end_length=s;self.end_position=x
        self.closure=np.maximum(abs(s.v.real-w.central),norm(vec(x)-vec(G)))
        self.inverse_error=0.;self.curvature_seen=0.;self.tangent_error=0.
        self._statistics={}
        self.rhs=rhs

    def read(self,l,index):
        l=np.asarray(l).ravel();index=np.asarray(index).ravel()
        dtype=np.result_type(*[j.v.dtype for j in self.dwell],self.sc.v.dtype)
        out=np.empty((len(l),6,3),dtype=dtype)
        used=np.zeros(len(l),bool)
        for number,(s,x,m,arc,V) in enumerate(self.segments):
            live=(~used)&((l<(s.v+m.v).real[index]) if number<10 else True)
            if not np.any(live):continue
            ix=index[live];d=Jet(l[live])-s.at(ix);x=[a.at(ix) for a in x]
            if arc is None:
                T=[a.at(ix) for a in V];X=add(x,scale(d,T));acc=[0*d.v]*3
            else:
                offset,T,acc,err=arc.inverted(d,ix,self.sc);X=add(x,offset)
                self.inverse_error=max(self.inverse_error,err)
            for j in range(3):
                axes=[axis[j].at(ix) for axis in self.axes]
                pos=self.C[j].at(ix)+sum(a*v for a,v in zip(axes,X))
                vel=sum(a*v for a,v in zip(axes,T))
                acceleration=sum(a.v*v for a,v in zip(axes,acc))
                out[live,:,j]=np.stack((pos.v,vel.v,pos.d,acceleration,vel.d,pos.dd),axis=-1)
            used|=live
        self.curvature_seen=max(self.curvature_seen,float(np.max(norm(out[:,3].real),initial=0.)))
        self.tangent_error=max(self.tangent_error,float(np.max(abs(norm(out[:,1].real)-1),initial=0.)))
        return out

    def stats(self,count):
        if count in self._statistics:return self._statistics[count]
        q=self.q;Q=len(q);index=np.arange(Q);V=np.stack([vec(v) for v in self.V],axis=1)
        dw=np.stack([v.v.real for v in self.dwell],axis=-1)
        first=np.einsum("qi,qij->qj",dw,V);second=np.einsum("qi,qij,qik->qjk",dw,V,V)
        M=dw.sum(axis=1);mins=np.full(Q,np.inf);max_k=np.zeros(Q)
        nodes,weights=leggauss(count)
        for node,weight in zip((1+nodes)/2,weights/2):
            for arc in self.arcs:
                k=arc.k.v.real;z=k*node**2*(3-2*node);den=1+z*z
                T=((1-z*z)[:,None]*vec(arc.A)+2*z[:,None]*vec(arc.E))/den[:,None]
                rate=12*k*node*(1-node)/den
                speed=arc.speed_value(node,index,self.sc).real
                mins=np.minimum(mins,speed);max_k=np.maximum(max_k,rate/speed)
                M+=weight*speed;first+=weight*speed[:,None]*T
                second+=weight*speed[:,None,None]*T[:,:,None]*T[:,None,:]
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
        self._statistics[count]=result
        return result
