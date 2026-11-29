"""Whole-width same-Cartesian R872/R876 transport, including nonunit represented speed and curvature-type changes."""
import numpy as np
import positive_macro_lip_transport as regional
import travelling_cell_static_system as stencil

def dot(x,y):return np.sum(x*y,axis=-1)
def col(x):return x[...,None]

class Frame:
    def __init__(self,j):
        self.j=j;U,P,H,Y,Z=(j[...,i,:] for i in range(1,6))
        s=self.s=np.sqrt(dot(U,U));T=self.T=U/col(s)
        a=self.a=dot(T,P);V=P-col(a)*T
        w=self.w=np.sqrt(dot(V,V))
        if np.any(s<1.e-10) or np.any(w<1.e-10):raise ArithmeticError("whole-width represented material frame collapsed")
        E=self.E=V/col(w);n=self.n=np.cross(T,E)
        self.k=k=dot(E,H)/s;self.v=v=dot(E,Y)/s
        self.A=dot(n,H);self.M=dot(n,Y);self.C=dot(n,Z)
        self.D=(self.A*self.C-self.M*self.M)/s
        self.values=np.stack((s,a,w,k,v,self.D,dot(T,Y)),axis=-1)
    def forward(self,dj):
        U,P,H,Y,Z=(self.j[...,i,:] for i in range(1,6))
        dU,dP,dH,dY,dZ=(dj[...,i,:] for i in range(1,6))
        T,E,n=self.T,self.E,self.n;s,w=self.s,self.w
        ds=dot(T,dU);dT=(dU-col(ds)*T)/col(s)
        da=dot(dT,P)+dot(T,dP);du=dP-col(da)*T-col(self.a)*dT
        dw=dot(E,du);dE=(du-col(dw)*E)/col(w)
        dn=np.cross(dT,E)+np.cross(T,dE)
        dk=(dot(dE,H)+dot(E,dH)-self.k*ds)/s
        dv=(dot(dE,Y)+dot(E,dY)-self.v*ds)/s
        dA=dot(dn,H)+dot(n,dH);dM=dot(dn,Y)+dot(n,dY);dC=dot(dn,Z)+dot(n,dZ)
        dD=(self.C*dA+self.A*dC-2*self.M*dM-self.D*ds)/s
        return np.stack((ds,da,dw,dk,dv,dD,dot(dT,Y)+dot(T,dY)),axis=-1)
    def pull(self,y):
        S,a,W,k,v,D,sq=np.moveaxis(y,-1,0)
        U,P,H,Y,Z=(self.j[...,i,:] for i in range(1,6))
        T,E,n=self.T,self.E,self.n;s,w=self.s,self.w
        S=S-(k*self.k+v*self.v+D*self.D)/s
        ba=k/s;bv=v/s;A=D*self.C/s;M=-2*D*self.M/s;C=D*self.A/s
        ng=col(A)*H+col(M)*Y+col(C)*Z
        eg=col(ba)*H+col(bv)*Y+np.cross(ng,T)
        tg=col(sq)*Y+np.cross(E,ng)
        ug=(eg-col(dot(eg,E))*E)/col(w)+col(W)*E
        ag=a-dot(ug,T);tg+=col(ag)*P-col(self.a)*ug
        out=np.zeros_like(self.j)
        out[...,1,:]=(tg-col(dot(tg,T))*T)/col(s)+col(S)*T
        out[...,2,:]=ug+col(ag)*T;out[...,3,:]=col(ba)*E+col(A)*n
        out[...,4,:]=col(bv)*E+col(M)*n+col(sq)*T;out[...,5,:]=col(C)*n
        return out

def sources(F,B):
    s,a,w,k,v,Q,sq=np.moveaxis(F,-1,0)
    s0,a0,w0,k0,v0,Q0,sq0=np.moveaxis(B,-1,0)
    j=k-k0;dt=s-s0;dq=sq-sq0;x=a-a0;y=w-w0;z=v-v0
    determinant=(Q-Q0)/w
    A=w0*j+dq;B=s*v-s0*v0-a0*j
    return np.stack((j,determinant,A/w0,B/w0,dt/s0,
                     k0*y+j*w+dq,s0*z-k0*x+dt*v-j*a,Q0*y/(w0*w)-determinant),axis=-1)

class Transport:
    factors=np.array([.35,.20,.60,.60,.4,.15,.42,.42,.3,.42,.42,.3])
    def __init__(self,j,b,l,q,D,weight,derivatives):
        self.f=Frame(j);self.b=Frame(b);self.l=l=np.asarray(l);self.d=D
        if abs(l[0])>3e-10 or abs(l[-1]-.96)>3e-10 or np.any(np.diff(l)<=0):
            raise ArithmeticError("full true ascending .96 lip and its two physical endpoints required")
        self.h=np.diff(l)[:,None,None]/2;self.weight=weight
        self.x=sources(self.f.values,self.b.values);self.jac=None
        allvals=self.render(self.x);self.r=weight*allvals*self.factors
        f=self.f;b=self.b;dx=np.stack((f.a-b.a,f.w-b.w,f.v-b.v),axis=-1)
        left=allvals[...,6:9];right=allvals[...,9:12];left_error=dx-dx[:1]-left;right_error=dx[-1:]-dx-right
        dq=allvals[...,5];integral_gauss=np.trapezoid(f.D/f.w,x=l,axis=0)
        qa=np.diff(np.r_[q,q[0]+2*np.pi]);qw=(qa+np.roll(qa,1))/2
        total=float(np.sum(qw*integral_gauss));boundary=float(np.sum(qw*(f.v[0]-f.v[-1])))
        meridian=np.trapezoid(f.k*f.w+f.values[...,6],x=l,axis=0)
        bound=self.bound(allvals,dx)
        crossing=(np.min(f.C,axis=0)<=0)&(np.max(f.C,axis=0)>=0)
        self.facts=dict(points=int(f.a.size),actual_l_endpoints=[float(l[0]),float(l[-1])],
             maximum_actual_k_difference=float(np.max(abs(self.x[...,0]))),
             maximum_angular_derivative_of_k_difference=float(np.max(abs(dq))),
             maximum_actual_division_free_det_difference=float(np.max(abs(f.D*f.s-b.D*b.s))),
             maximum_speed_corrected_det_difference=float(np.max(abs(f.D-b.D))),
             maximum_common_sixjet_R872_A_B=[float(np.max(abs(self.x[...,i]*b.w))) for i in (2,3)],
             maximum_relative_speed_error=float(np.max(abs(self.x[...,4]))),
             maximum_signed_integral_absolute_from_upper=np.max(abs(left),axis=(0,1)).tolist(),
             maximum_signed_integral_absolute_from_lower=np.max(abs(right),axis=(0,1)).tolist(),
             signed_integral_vs_real_state_difference_upper=np.max(abs(left_error),axis=(0,1)).tolist(),
             signed_integral_vs_real_state_difference_lower=np.max(abs(right_error),axis=(0,1)).tolist(),
             endpoints_real_state_difference=np.max(abs(dx[[0,-1]]),axis=1).tolist(),
             sampled_two_sided_comparison=bound,angular_rays_with_sampled_C_sign_span=int(np.sum(crossing)),
             angular_ray_count=len(crossing),angular_second_form_range=[float(np.min(f.C)),float(np.max(f.C))],
             whole_signed_gaussian_curvature_integral=total,whole_boundary_connection_integral=boundary,
             full_gauss_boundary_quadrature_difference=total-boundary,
             physical_meridian_mixed_endpoint_balance=float(np.max(abs(meridian-(f.a[-1]-f.a[0])))),
             gaussian_curvature_range=[float(np.min(f.D/(f.s*f.w**2))),float(np.max(f.D/(f.s*f.w**2)))],
             longitude_samples_of_transverse_gauss_integral_range=[float(np.min(integral_gauss)),float(np.max(integral_gauss))])
    def prefix(self,x):
        return np.concatenate((np.zeros_like(x[:1]),np.cumsum(self.h*(x[:-1]+x[1:]),axis=0)))
    def prefix_pull(self,z):
        a=np.zeros_like(z);h=self.h*np.cumsum(z[:0:-1],axis=0)[::-1];a[:-1]+=h;a[1:]+=h
        return a
    def render(self,x):
        q=x[...,0]@self.d.T;f=x[...,5:8].copy();f[...,2]+=q
        left=self.prefix(f);right=left[-1:]-left
        return np.concatenate((x[...,:5],q[...,None],left,right),axis=-1)
    def render_pull(self,z):
        a=np.zeros_like(self.x);a[...,:5]=z[...,:5]
        left=z[...,6:9]-z[...,9:12];left=left.copy();left[-1]+=np.sum(z[...,9:12],axis=0)
        f=self.prefix_pull(left);a[...,5:8]=f;a[...,0]+=(z[...,5]+f[...,2])@self.d
        return a
    def gradients(self):
        if self.jac is not None:return
        f,b=self.f.values,self.b.values
        self.jac=[]
        for which in (0,1):
            h=(f if which==0 else b).astype(complex);rows=[]
            for k in range(7):
                h[...,k]+=1.e-24j
                rows.append((sources(h,b) if which==0 else sources(f,h)).imag/1.e-24)
                h[...,k]-=1.e-24j
            self.jac.append(np.stack(rows,axis=-1))
    def jvp(self,j,b):
        self.gradients()
        x=np.einsum("...ok,...k->...o",self.jac[0],self.f.forward(j))+np.einsum("...ok,...k->...o",self.jac[1],self.b.forward(b))
        return self.weight*self.factors*self.render(x)
    def vjp(self,y):
        self.gradients();x=self.render_pull(y*self.weight*self.factors)
        return (self.f.pull(np.einsum("...ok,...o->...k",self.jac[0],x)),
                self.b.pull(np.einsum("...ok,...o->...k",self.jac[1],x)))
    def bound(self,obs,state):
        # Per material ray, independent forward and reverse sampled coefficient budgets.
        f,b=self.f,self.b;k=abs(b.k);B=abs(b.D)/(b.w*f.w)
        rate=np.maximum.reduce((k,b.s+k,B))
        ds=f.s-b.s;dsq=f.values[...,6]-b.values[...,6];j=self.x[...,0]
        forcing=np.maximum.reduce((abs(j*f.w+dsq),abs(ds*f.v-j*f.a),abs(obs[...,5]-self.x[...,1])))
        def propagation(rate,forcing,delta,dist):
            initial=np.max(abs(delta),axis=-1);out=[initial.copy()]
            with np.errstate(divide="ignore"):logv=np.log(initial)
            for step,r0,r1,p0,p1 in zip(dist,rate,rate[1:],forcing,forcing[1:]):
                r=np.maximum(r0,r1);p=np.maximum(p0,p1);a=step*r
                # log[(exp(a)-1)/a], with its actual value exactly zero at a=0.
                rel=np.zeros_like(a);small=(a>0)&(a<=40);large=a>40
                rel[small]=np.log(np.expm1(a[small])/a[small])
                rel[large]=a[large]+np.log1p(-np.exp(-a[large]))-np.log(a[large])
                with np.errstate(divide="ignore",over="ignore"):
                    logv=np.logaddexp(logv+a,np.log(step*p)+rel)
                    out.append(np.exp(logv))
            return np.asarray(out)
        spacing=np.diff(self.l)
        L=propagation(rate,forcing,state[0],spacing)
        R=propagation(rate[::-1],forcing[::-1],state[-1],spacing[::-1])[::-1]
        budget=np.minimum(L,R)/b.w
        ratio=f.s/b.s
        with np.errstate(over="ignore",invalid="ignore"):
            off=budget+abs(1-ratio)*abs(b.a)/b.w
            aa=abs(ratio*ratio-1);cc=off*off+2*budget+budget*budget
            bound=.5*(aa+cc+np.hypot(aa-cc,2*ratio*off))
        def finite(v):
            val=float(np.max(v))
            return val if np.isfinite(val) else None
        return dict(maximum_sampled_global_ode_rate=finite(rate),maximum_sampled_forcing=finite(forcing),
             maximum_left_state_budget=finite(L),maximum_right_state_budget=finite(R),
             maximum_best_two_end_relative_state_budget=finite(budget),
             maximum_full_nonunit_relative_gram_budget=finite(bound),
             scope="Sampled endpoint coefficient envelopes and sampled quadrature on the actual two meshes; not a bound between material nodes. The complete nonunit two-by-two operator includes the actual speed ratio and both off-diagonal entries.")

class Local(regional.Local):
    def __init__(self,j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight,physical_l,regional_weight,edge,q,D,full_weight):
        super().__init__(j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight,physical_l,regional_weight,edge)
        self.region_cols=self.r.shape[-1]
        self.whole=Transport(j,b,physical_l,q,D,scale*full_weight,True)
        self.r=np.concatenate((self.r,self.whole.r),axis=-1)
    def jvp(self,j,b):return np.concatenate((super().jvp(j,b),self.whole.jvp(j,b)),axis=-1)
    def vjp(self,y):
        j,b=super().vjp(y[...,:self.region_cols]);u,v=self.whole.vjp(y[...,self.region_cols:])
        return j+u,b+v
