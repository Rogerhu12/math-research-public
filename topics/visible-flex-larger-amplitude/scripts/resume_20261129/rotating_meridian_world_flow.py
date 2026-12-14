"""A single smooth R881 angular-velocity word at actual offset world points."""
import numpy as np
from numpy.polynomial.chebyshev import chebvander
import positive_macro_lip_flow as original

dot=original.dot


def word_shape(sp):
    return (5,1+2*sp["flow_longitude_modes"],1+sp["flow_phase_modes"])


def lift(coeff,sp):
    result=np.zeros(word_shape(sp))
    if coeff is not None:
        for j in range(min(coeff.shape[1],result.shape[1])):
            nt=min(coeff.shape[2],result.shape[2])
            result[:,j,:nt]=coeff[:,j,:nt]
    return result


def azimuth(tau,n):
    k=np.arange(1,n+1)
    phase=tau[...,None]*k
    c,s=np.cos(phase),np.sin(phase)
    out=np.empty(tau.shape+(1+2*n,))
    deriv=np.zeros_like(out);out[...,0]=1.
    out[...,1::2]=c;out[...,2::2]=s
    deriv[...,1::2]=-s*k;deriv[...,2::2]=c*k
    return out,deriv


def spatial(x,y):
    u,v=np.tanh(x/.50),np.tanh(y/.32)
    a=(1-u*u)/.50;b=(1-v*v)/.32
    one=np.ones_like(u);zero=0*u
    return (np.stack((one,u,v,u*u-v*v,2*u*v),axis=-1),
            np.stack((zero,a,zero,2*u*a,2*v*a),axis=-1),
            np.stack((zero,zero,b,-2*v*b,2*u*b),axis=-1))


class Word:
    def __init__(self,coeff,alpha,cap):
        self.coeff=coeff;self.cap=cap
        self.time=chebvander(np.asarray([2*alpha-1]),coeff.shape[2]-1)[0]
        self.active=coeff@self.time

    def basis(self,x,y,tau):
        shape,sx,sy=spatial(x,y)
        ang,at=azimuth(tau,(self.coeff.shape[1]-1)//2)
        modes=ang@self.active.T
        arg=dot(shape,modes)/self.cap
        add=np.tanh(arg);slope=1-add*add
        denom=x*x+16*y*y
        if np.any(denom<=1.e-18):
            raise ArithmeticError("a measured offset approaches the flow center")
        turn=15*x*y/denom
        dx=(15*y-2*x*turn)/denom
        dy=(15*x-32*y*turn)/denom
        return (turn+self.cap*add,dx+slope*dot(sx,modes),dy+slope*dot(sy,modes),
                slope*dot(shape,at@self.active.T),shape,ang,slope)


def packet(F,n,delta,alpha,height,word,derivatives=False):
    expanded=np.asarray(delta)[...,None]
    er,et,b,bp,h,hp,x,y,R,A,B=original.sector(F,n,expanded,alpha,height)
    tau=np.arctan2(er[...,1],er[...,0])
    omega,ox,oy,ot,shape,angles,limiter=word.basis(x,y,tau)
    p=x-omega*y;q=y+omega*x
    V=p[...,None]*er
    V[...,2]+=h*p+q
    magnitude=np.linalg.norm(V,axis=-1)
    if np.any(magnitude<=1.e-13):
        raise ArithmeticError("rotating physical field has zero measured speed")
    unit=V/magnitude[...,None]
    value=dot(n,unit);raw=dot(n,V)
    nominal=(A+16*B)
    if not derivatives:
        return value,raw,omega,np.hypot(x,y),R,nominal
    cot=(n-value[...,None]*unit)/magnitude[...,None]
    gp=dot(cot,er)+h*cot[...,2];gq=cot[...,2]
    gow=x*gq-y*gp
    gx=gp+omega*gq+gow*ox
    gy=gq-omega*gp+gow*oy
    gt=p*(dot(cot,et)+hp*gq)+gow*ot+gx*1.5*np.sin(b)*bp-R*hp*gy
    gyworld=(gx-gy*h)[...,None]*er+(gt/R)[...,None]*et
    gyworld[...,2]+=gy
    return value,gyworld,unit+expanded*gyworld,shape,angles,gow*limiter


class Residual:
    """All nine actual offsets choose the worst normalized sign at each material site."""
    def __init__(self,j,orientation,alpha,height,coeff,sp,scale):
        n,area=original.direction(j,orientation)
        word=Word(coeff,alpha,sp["flow_word_cap"])
        where=np.zeros_like(area);best=np.full_like(area,np.inf)
        self.count=0
        for d in original.OFFSETS:
            value=packet(j[...,0,:],n,d,alpha,height,word)[0]
            where=np.where(value<best,d,where);best=np.minimum(best,value);self.count+=value.size
        value,gpos,gdir,self.shape,self.angles,coeff_factor=packet(j[...,0,:],n,where,alpha,height,word,True)
        normal=orientation*(gdir-dot(gdir,n)[...,None]*n)/area[...,None]
        self.grads=np.stack((gpos,np.cross(j[...,2,:],normal),np.cross(normal,j[...,1,:])),axis=-2)
        factor=-scale*(value<sp["flow_training_margin"])
        self.grads*=factor[...,None,None]
        self.factor=coeff_factor*factor
        self.time=word.time
        self.r=scale*np.maximum(sp["flow_training_margin"]-value,0.)
        self.least=float(value.min())
        self.negative=int(np.count_nonzero(value<=0))

    def forward(self,j,coef):
        z=(self.angles@(coef@self.time).T)*self.shape
        result=self.factor*np.sum(z,axis=-1)
        if j is not None:
            result+=np.sum(self.grads*j[...,:3,:],axis=(-2,-1))
        return result.ravel()

    def pull(self,y,move):
        a=y.reshape(self.r.shape)
        d=self.shape.shape[-1];m=self.angles.shape[-1]
        b=(self.shape*(a*self.factor)[...,None]).reshape(-1,d).T@self.angles.reshape(-1,m)
        gradient=b[...,None]*self.time
        if not move:return None,gradient
        j=np.zeros(a.shape+(6,3));j[...,:3,:]=self.grads*a[...,None,None]
        return j,gradient


def joint_equations(rotation, LinearOperator, lsmr):
    """Bind the joint rotation solve to the entry point's original linear solver."""
    class PositionTangents:
        """The spline supplies the first Cartesian derivatives by exact basis differentiation."""
        @staticmethod
        def jets(j):
            return j[...,:3,:]

        @staticmethod
        def pull(j):
            return j


    class JointRotation:
        """The next class in the method resolution order supplies the lip equations."""
        def __init__(self,world,sp):
            super().__init__(world,sp)
            self.lip_tangents=PositionTangents()
            self.core_tangents=PositionTangents()

        def pack(self,z,c):
            return np.concatenate((z.ravel(),c.ravel()))

        def split(self,x):
            n=self.w.z.size
            return x[:n].reshape(self.w.z.shape),x[n:].reshape(rotation.word_shape(self.sp))

        def prepare_joint(self,z,c,ref,cref):
            base=super().prepare(z,ref)
            self.base_size=base.size
            self.rotating=[]
            blocks=[base]
            for k,alpha in enumerate(self.ts):
                current=[]
                # The two moving tiles use physical l; chart_read reverses it on
                # the inner lip. Both rigid charts use their own oriented x.
                jets=(*self.js[k],*self.cores[k])
                for i,(j,orientation) in enumerate(zip(jets,(1.,-1.,1.,1.))):
                    tangent=self.lip_tangents if i<2 else self.core_tangents
                    part=rotation.Residual(tangent.jets(j),orientation,alpha,self.w.height,c,self.sp,
                                           self.sp["rotating_flow_weight"]*self.scale)
                    current.append(part);blocks.append(part.r.ravel())
                self.rotating.append(current)
            blocks.extend((self.sp["flow_regularizer"]*c.ravel(),
                           self.sp["flow_predictor"]*(c-cref).ravel()))
            return np.concatenate(blocks)

        def joint_mat(self,x):
            dz,dc=self.split(x)
            parts=[super().mat(dz.ravel())]
            for k,group in enumerate(self.rotating):
                for i,term in enumerate(group):
                    j=self.lip_tangents.jets(self.tiles[k][i].mat(dz[i])) if i<2 else None
                    parts.append(term.forward(j,dc))
            parts.extend((self.sp["flow_regularizer"]*dc.ravel(),self.sp["flow_predictor"]*dc.ravel()))
            return np.concatenate(parts)

        def joint_adj(self,y):
            off=self.base_size
            dz=super().adj(y[:off]).reshape(self.w.z.shape).copy()
            dc=np.zeros(rotation.word_shape(self.sp))
            for k,group in enumerate(self.rotating):
                for i,term in enumerate(group):
                    n=term.r.size
                    j,contrib=term.pull(y[off:off+n],i<2)
                    off+=n;dc+=contrib
                    if i<2:dz[i]+=self.tiles[k][i].adj(self.lip_tangents.pull(j))
            n=dc.size
            dc+=(self.sp["flow_regularizer"]*y[off:off+n]+
                 self.sp["flow_predictor"]*y[off+n:off+2*n]).reshape(dc.shape)
            return self.pack(dz,dc)

        def optimize(self,z,c):
            sp=self.sp;ref=z.copy();cref=c.copy()
            damp=sp["damping"];history=[]
            for it in range(sp["iterations"]):
                r=self.prepare_joint(z,c,ref,cref);cost=float(r@r)
                op=LinearOperator((len(r),z.size+c.size),matvec=self.joint_mat,rmatvec=self.joint_adj,dtype=float)
                delta=lsmr(op,-r,damp=damp,atol=3.e-5,btol=3.e-5,maxiter=sp["linear_iterations"])[0]
                dz,dc=self.split(delta)
                amp=min(1.,sp["step_radius"]/max(np.linalg.norm(delta),1.e-16))
                accepted=0.
                for _ in range(sp["line_search"]):
                    trial_z=z+amp*dz;trial_c=c+amp*dc
                    try:
                        test=self.prepare_joint(trial_z,trial_c,ref,cref)
                        if np.all(np.isfinite(test)) and test@test<cost:
                            z,c=trial_z,trial_c;accepted=amp;break
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError):
                        pass
                    amp*=.5
                history.append(dict(iteration=it,objective=cost,accepted=accepted))
                damp=max(.00002,.75*damp) if accepted else min(3.,3*damp)
            residual=self.prepare_joint(z,c,ref,cref)
            lips=[]
            for i in range(2):
                metrics=np.array([r[i].summary for r in self.metrics])
                k=int(np.argmax(metrics[:,0]))
                lv,qv=np.unravel_index(np.argmax(self.metrics[k][i].relative),self.metrics[k][i].relative.shape)
                beams=[row[i].b for row in self.tiles]
                local=[row[i] for row in self.locals]
                shapes=[item.shape.facts for item in local]
                lips.append(dict(piece=1+2*i,maximum_true_initial_operator=float(metrics[:,0].max()),
                    maximum_mixed_difference=float(metrics[:,1].max()),maximum_angular_difference=float(metrics[:,2].max()),
                    physical_l=float(self.v[lv]),material_psi=float(self.q[qv]),alpha=float(self.ts[k]),
                    maximum_vector_exit=max(b.error for b in beams),
                    minimum_exit_singular=min(b.minimum_singular for b in beams),
                    minimum_physical_covariance_eigenvalue=min(b.d.physical_minimum_singular for b in beams),
                    minimum_six_waypoint_hull_scaled_margin=min(float(np.min(b.d.remaining_margin)) for b in beams),
                    minimum_curvature_reserve_factor=min(float(np.min(b.d.lam)) for b in beams),
                    maximum_true_transverse_curvature=max(float(np.max(np.linalg.norm(b.A.ts,axis=-1)/b.d.p)) for b in beams),
                    maximum_scaled_dual_norm=max(float(np.max(np.linalg.norm(b.d.c,axis=1))) for b in beams),
                    actual_five_arc_reservation_length_range=[min(float(np.min(b.curve.full_mass)) for b in beams),
                                                              max(float(np.max(b.curve.full_mass)) for b in beams)],
                    finite_entropy_recovery_angles=sum(b.d.recovered_angles for b in beams),
                    fixed_preallocation_factor=1.,
                    full_second_form={key:np.max([s[key] for s in shapes],axis=0).tolist() for key in shapes[0]},
                    minimum_normalized_sampled_signed_flow=min(s.flow_min for s in local),
                    minimum_normalized_sampled_signed_flow_unit_weight=min(s.flow_min_unit for s in local),
                    optimized_primary_ambient_flow_weight=16.,
                    three_chart_transport_training_by_phase=[dict(phase=float(a),**s.transport.facts) for a,s in zip(self.ts,local)],
                    full_width_transport_by_phase=[dict(phase=float(a),**s.whole.facts) for a,s in zip(self.ts,local)]))
            report=dict(objective=float(residual@residual),iterations=history,
                all_static_and_phase_coefficients=int(z.size),training_phases=self.ts.tolist(),
                angular_nodes=len(self.q),transverse_nodes=len(self.v),lips=lips,
                maximum_sampled_inverse_normal_chord=max(c.maximum for c in self.chords),
                unpaid_normal_pairs=[max((ch.extra.facts[k] for ch in self.chords),
                          key=lambda fact:fact["maximum_inverse_normal_chord"]) for k in range(4)],
                shared_rotating_field=dict(coefficients=int(c.size),coefficient_norm=float(np.linalg.norm(c)),
                    maximum_absolute_coefficient=float(np.max(abs(c))),pieces=["outer","inner","upper","lower"],
                    minimum_normalized_by_piece=[min(group[i].least for group in self.rotating) for i in range(4)],
                    evaluated_offset_sites=sum(term.count for group in self.rotating for term in group),
                    nonpositive_worst_offset_sites_by_piece=[sum(group[i].negative for group in self.rotating) for i in range(4)]))
            return z,c,report
    return PositionTangents, JointRotation


# Common driver formulas retain their caller-supplied dependencies.
def shared_position_frame(np, positions, world, piece, x, q, alpha):
    # Independent radial and angular fourth-order differences of F itself.
    # The end stencils stay on their one-sided physical chart.
    h=world.step
    start=np.clip(x-2*h,0.,1.-4*h);nodes=start[:,None]+h*np.arange(5)
    grid,ids=np.unique(nodes.ravel(),return_inverse=True)
    values=positions(world,piece,grid,q,alpha)[ids.reshape(nodes.shape)]
    address=(x-start)/h
    weights=[]
    for k in range(5):
        other=[i for i in range(5) if i!=k]
        poly=np.polynomial.Polynomial.fromroots(other)
        weights.append(poly.deriv()(address)/(h*poly(k)))
    radial=np.einsum("ki,ikqc->iqc",np.asarray(weights),values,optimize=True)
    qs=np.concatenate([q+k*h for k in (-2,-1,0,1,2)])
    fq=positions(world,piece,x,qs,alpha).reshape(len(x),5,len(q),3)
    angular=(fq[:,0]-8*fq[:,1]+8*fq[:,3]-fq[:,4])/(12*h)
    return np.stack((fq[:,2],radial,angular),axis=-2)


def shared_scan_piece(np, previous, record_min, rotation, dest, j, alpha, height, x, q, piece, sp, word, offsets):
    n,_=rotation.original.direction(j,1.)
    F=j[...,0,:]
    raw_min=np.full(n.shape[:-1],np.inf);rho_min=raw_min.copy()
    rho_max=np.zeros_like(raw_min)
    record=dest.setdefault(str(piece),{})
    masks={"whole_piece":np.ones_like(raw_min,dtype=bool)}
    if piece in (1,3):
        l=previous.control.clock(x if piece==1 else 1-x)[0]
        edge=dest["physical_matching_edge"];gc=dest["physical_cauchy_width"];L=previous.control.L
        for name,mask in (("upper_Cauchy",l<=gc+1.e-10),("upper_matching",(l>gc+1.e-10)&(l<edge-1.e-10)),
                          ("central",(l>=edge-1.e-10)&(l<=L-edge+1.e-10)),
                          ("lower_matching",(l>L-edge+1.e-10)&(l<L-gc-1.e-10)),("lower_Cauchy",l>=L-gc-1.e-10)):
            masks[name]=np.broadcast_to(mask[:,None],raw_min.shape)
    for d in offsets:
        val,raw,omega,rho,R,base=rotation.packet(F,n,d,alpha,height,word)
        raw_min=np.minimum(raw_min,raw);rho_min=np.minimum(rho_min,rho);rho_max=np.maximum(rho_max,rho)
        for label,m in masks.items():
            group=record.setdefault(label,{"signed_sites":0,"nonpositive_sites":0,"baseline_nonpositive":0,
                       "baseline_failure_rotating_positive":0,"baseline_positive_rotating_failure":0})
            group["signed_sites"]+=int(np.count_nonzero(m))
            group["nonpositive_sites"]+=int(np.count_nonzero(m&(raw<=0)))
            group["baseline_nonpositive"]+=int(np.count_nonzero(m&(base<=0)))
            group["baseline_failure_rotating_positive"]+=int(np.count_nonzero(m&(base<=0)&(raw>0)))
            group["baseline_positive_rotating_failure"]+=int(np.count_nonzero(m&(base>0)&(raw<=0)))
            for label2,a in (("minimum_raw",raw),("minimum_normalized",val),("minimum_offset_axis_radius",R),
                             ("minimum_offset_center_distance",rho),("minimum_word",omega),("negative_maximum_word",-omega)):
                record_min(group,label2,a,m,x,q,piece,alpha,d)
    # In exact arithmetic |f(tau)|,|f'(tau)|<1 by R873. The following
    # pointwise-in-material bound only covers the offset direction, holding
    # F,n fixed. Floating evaluations have no outward-roundoff enclosure.
    gap=(offsets[-1]-offsets[0])/(2*(len(offsets)-1))
    a=rotation.original.RADIUS;R0=np.hypot(F[...,0],F[...,1])
    lower=R0-a;valid=lower>1.e-10
    den=np.where(valid,lower,1.)
    dx=1+1.5/den;dy=2+(R0+a)/den;slope=np.hypot(dx,dy)
    low=rho_min-slope*gap;high=rho_max+slope*gap
    valid &= low>1.e-12
    csum=float(np.sum(abs(word.active)));m=(word.coeff.shape[1]-1)//2
    omega_limit=1.875+min(word.cap,2*csum)
    domega=15*slope/np.where(valid,low,1.)+csum*(4*dx+6.25*dy+2*m/den)
    size=np.hypot(1,omega_limit)
    lipschitz=2*(size*slope+high*domega)+np.sqrt(2.)*size*high/den
    infimum=raw_min-gap*lipschitz
    for label,mk in masks.items():
        group=record[label];good=mk&valid
        group["sites_with_offset_bound"]=group.get("sites_with_offset_bound",0)+int(good.sum())
        group["sites_without_offset_bound"]=group.get("sites_without_offset_bound",0)+int((mk&~valid).sum())
        group["strictly_positive_offset_bound_sites"]=group.get("strictly_positive_offset_bound_sites",0)+int((good&(infimum>0)).sum())
        record_min(group,"minimum_offset_interpolation_lower_estimate",infimum,good,x,q,piece,alpha,None)
