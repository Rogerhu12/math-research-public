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


def section_integrals(geometry, control, full, charts, flow, contacts, F):
    """Use the same section quadrature with either metric row comparison."""
    def curvature(j):
        u,p = j[...,1,:],j[...,2,:]
        normal = np.cross(u,p)
        area = np.linalg.norm(normal,axis=-1)
        normal /= np.maximum(area,1e-13)[...,None]
        l,m,n = [geometry.dot(j[...,k,:],normal) for k in (3,4,5)]
        return (l*n-m*m)/np.maximum(area**2,1e-25)


    def observed_shape(j):
        x,v=j[...,1,:],j[...,2,:]
        speed=np.linalg.norm(x,axis=-1);normal=np.cross(x,v)
        area=np.linalg.norm(normal,axis=-1);n=normal/np.maximum(area,1e-15)[...,None]
        w=area/speed;f=geometry.dot(x,v)/speed
        a=geometry.dot(n,j[...,3,:])/speed**2
        cross=geometry.dot(n,j[...,4,:])/speed
        b=(cross-f*a)/w
        c=(geometry.dot(n,j[...,5,:])-2*f*cross+f*f*a)/w**2
        k=1/.146
        return [float(np.max(abs(y))) for y in (a,b,c)]+[float(np.max(np.maximum((b/k)**2-(1+sg*a/k)*(1+sg*c/k),0))) for sg in (-1.,1.)]


    def measure_sections(world, phases, nx, nq, row_comparison):
        world.max_root=0.;world.min_root_singular=np.inf;world.max_arc_defect=0.
        world.min_physical_cov=np.inf;world.min_margin=np.inf;world.min_factor=1.;world.max_transverse_k=0.;world.max_inverse_error=0.
        world.min_reserve_length=np.inf;world.max_reserve_length=0.;world.max_reserve_side=0.;world.max_waypoint_deflection=0.
        x = (np.arange(nx)+.31)/nx
        # Explicitly include the material grip longitudes on *all* pieces. The
        # lips at these angles are free in the complete basis and are measured.
        local=control.extra_local(world.edge)
        x=np.unique(np.r_[x,local,1-local])
        x=x[np.r_[True,np.diff(x)>1.e-10]]
        q = np.unique(np.r_[2*np.pi*(np.arange(nq)+.17)/nq,.003,.009,.013,
                           world.donor.center,world.donor.center+world.donor.shift])
        x=np.unique(np.r_[0.,x[(x>2.e-10)&(x<1-2.e-10)],1.])
        angular_differentiation=full.stencil.differential(q,1,2*np.pi)
        xx,qq = np.meshgrid(x,q,indexing="ij")
        initial = [world.chart(i,xx,qq,0.) for i in range(4)]
        ini = [geometry.quantities(j) for j in initial]
        grip = (q<.015)
        start = []
        for i in (1,3):
            G = ini[i][0]
            k = curvature(initial[i])
            start.append(dict(piece=i,maximum_initial_angular_gram_spread=float(np.max(np.ptp(G[...,2],axis=1))),
                 maximum_initial_mixed_gram_spread=float(np.max(np.ptp(G[...,1],axis=1))),
                 largest_angular_minimum_gaussian_curvature=float(np.max(np.min(k,axis=1))),
                 smallest_angular_maximum_gaussian_curvature=float(np.min(np.max(k,axis=1)))))
        rows = []
        pieces = []
        domains=np.full((2,5,3),-1.)
        addresses=[[None]*5 for i in range(2)]
        peak = np.full((2,3),-1.)
        worst = [None,None]
        motion = np.zeros((2,2))
        xxerr = 0.
        near=[None]*4
        flows=[None]*4
        chart_reports=[[],[]];transport_reports=[[],[]];target_checks=[]
        world.yaw_min=np.inf;world.yaw_max=-np.inf
        pair_counts=np.zeros(4,dtype=np.int64)
        curvature_facts=np.zeros((2,5))
        coordinates=(control.clock(x)[0],control.clock(1-x)[0],1+x,2-x)
        for t in phases:
            js = [world.chart(i,xx,qq,t) for i in range(4)] if t else initial
            facts = []
            values = []
            for i,j in enumerate(js):
                g,area,normal,k,_,_ = geometry.quantities(j)
                flows[i]=flow.combine(flows[i],flow.scan(j,t,world.height,x,q,i))
                xxerr = max(xxerr,float(np.max(abs(g[...,0]/ini[i][0][...,0]-1))))
                facts.append([float(np.max(geometry.rel(g,ini[i][0]))),float(np.max(abs(k))),
                              float(np.min(area/ini[i][1]))])
                if i in (1,3):
                    a = (i-1)//2
                    phys,l=charts.actual_physical_chart(j,i,x)
                    base_phys,_=charts.actual_physical_chart(initial[i],i,x)
                    ch=charts.Transport(phys,base_phys,l,1.,False,world.edge)
                    chart_reports[a].append(dict(phase=float(t),**ch.facts))
                    trans=full.Transport(phys,base_phys,l,q,angular_differentiation,1.,False)
                    transport_reports[a].append(dict(phase=float(t),**trans.facts))
                    rr = row_comparison(j,initial[i])
                    physical=control.clock(x if i==1 else 1-x)[0]
                    tol=1.e-12
                    sections=(physical<=world.width+tol,(physical>world.width+tol)&(physical<=world.edge+tol),
                              (physical>world.edge+tol)&(physical<control.L-world.edge-tol),
                              (physical>=control.L-world.edge-tol)&(physical<control.L-world.width-tol),
                              physical>=control.L-world.width-tol)
                    for top,mask in ((True,sections[0]),(False,sections[-1])):
                        r=(2.,1.)[a];e=(1.,-1.)[a];inward=physical[mask] if top else control.L-physical[mask]
                        D=np.hypot(world.donor.lam*(r+e*inward),world.donor.d)+world.gamma*inward**3
                        core=world.donor.values(q,t);hh=world.donor.h_longitude(core[0])[0]
                        dl=control.clock(x if i==1 else 1-x)[1][mask]*(1 if i==1 else -1)*(1 if top else -1)
                        real=j[mask];U=real[...,1,:]/dl[:,None,None];V=real[...,2,:]
                        target_checks.append(dict(phase=float(t),side=a,upper=top,
                            physical_unit=float(np.max(abs(geometry.dot(U,U)-1))),
                            mixed_against_prescribed=float(np.max(abs(geometry.dot(U,V)-e*hh))),
                            angular_against_prescribed=float(np.max(abs(geometry.dot(V,V)-hh**2-D[:,None]**2)))))
                    for k,mask in enumerate(sections):
                        vals=rr[mask];jv,pv=np.unravel_index(np.argmax(vals[...,0]),vals[...,0].shape)
                        if vals[jv,pv,0]>domains[a,k,0]:
                            jj=np.flatnonzero(mask)[jv]
                            addresses[a][k]=dict(phase=float(t),material_x=float(i+x[jj]),psi=float(q[pv]),
                                                  upper_to_lower_arclength=float(physical[jj]))
                        domains[a,k]=np.maximum(domains[a,k],np.max(vals,axis=(0,1)))
                    mm = np.max(rr,axis=(0,1))
                    if mm[0]>peak[a,0]:
                        v,h = np.unravel_index(np.argmax(rr[...,0]),rr[...,0].shape)
                        worst[a] = dict(alpha=float(t),material_x=float(i+x[v]),material_psi=float(q[h]))
                    peak[a] = np.maximum(peak[a],mm)
                    delta = j[:,grip]-initial[i][:,grip]
                    motion[a] = np.maximum(motion[a],[np.max(np.linalg.norm(delta[...,0,:],axis=-1)),
                                                     np.max(np.linalg.norm(delta[...,1:3,:],axis=-1))])
                    values.append(float(mm[0]))
            ch = geometry.Chords(js,1/.146,1.)
            probe=contacts.Nearby([js[1],js[3],js[0],js[2]],1/.146,1.,world.donor.values(q,t)[0],
                                  q,coordinates[0],t,coordinates)
            for k,entry in enumerate(probe.facts):
                pair_counts[k]+=entry["evaluated_ordered_pairs"]
                if near[k] is None or entry["maximum_inverse_normal_chord"]>near[k]["maximum_inverse_normal_chord"]:
                    near[k]=entry
            curvature_facts=np.maximum(curvature_facts,np.asarray([observed_shape(js[i]) for i in (1,3)]))
            v = np.array(facts)
            rows.append([float(t),float(v[:,0].max()),float(v[:,1].max()),float(v[:,2].min()),ch.maximum,*values])
            pieces.append(facts)
        a = np.array(rows)
        p = np.array(pieces)
        for k,entry in enumerate(near):
            entry["phase_union_evaluated_ordered_pairs"]=int(pair_counts[k])
        density=dict(minimum_scaled_covariance_eigenvalue=world.min_root_singular,
            minimum_physical_covariance_eigenvalue=world.min_physical_cov,
            minimum_remaining_six_waypoint_hull_scaled_margin=world.min_margin,minimum_curvature_reserve_factor=world.min_factor,
            observed_variable_yaw_interval=[world.yaw_min,world.yaw_max],allowed_variable_yaw_interval=list(world.yaw_range),
            observed_exact_five_arc_allocated_length_interval=[world.min_reserve_length,world.max_reserve_length],
            maximum_exact_reserved_lateral_vector_component=world.max_reserve_side,
            maximum_variable_waypoint_yaw_deflection=world.max_waypoint_deflection,
            sleeve_length=world.edge,central_length=world.central,
            residual_mass_interval=[world.central-world.max_reserve_length,world.central-world.min_reserve_length],
            maximum_inverse_arclength_residual=world.max_inverse_error,
            nominal_transverse_curvature_reserve=world.reserve,maximum_true_transverse_curvature=world.max_transverse_k,
            maximum_finite_integrated_position_derivative_vs_unit_tangent=world.max_arc_defect,
            maximum_observed_real_exit_residual=world.max_root)
        collars=[dict(side=k[0],phase=k[1],**v) for k,v in sorted(world.gc_reports.items()) if k[1] in set(phases)]
        material=dict(**world.donor.material,
                 maximum_real_full_skew_primitive_period_norm=max(float(np.linalg.norm(world.donor.full_period_error(t))) for t in phases),
                 gc_metric_gamma=world.gamma,real_gc_width=world.width,real_matching_width=world.pad,
                 real_central_length=world.central)
        return dict(density_moments=density,unpaid_normal_pairs=near,
             positive_packet_period=material,true_cauchy_collars=collars,cartesian_collar_against_prescribed_metric=target_checks,
             full_width_curvature_transport=dict(outer_by_phase=transport_reports[0],inner_by_phase=transport_reports[1],
                  scope="Division-free physical R876 curvature determinant, both real R872 sources, angular derivative of the gauge, both actual rim integrations, nonunit speed and curvature-type witnesses in the same six jets."),
             central_height_transport=dict(outer_by_phase=chart_reports[0],inner_by_phase=chart_reports[1],
                     scope="Complete longitudinal Cartesian two-jet transport, admissible target height charts, changes and common true initial metric on this finite domain."),
             physical_sections=dict(columns=["true_initial_operator","absolute_mixed_difference","absolute_angular_difference"],names=["upper_true_gc","upper_match","actual_central_connector","lower_match","lower_true_gc"],maxima=domains.tolist(),worst_operator=addresses),
             signed_normal_flow=dict(scope="Nine physical offsets on every sampled Cartesian chart and phase; strict inequalities require continuum bounds.",
                    offsets=flow.OFFSETS.tolist(),pieces=flows,continuous_verified=False),
             full_second_form=dict(columns=["transverse","mixed","angular","upper_determinant_deficit","lower_determinant_deficit"],
                                   outer=curvature_facts[0].tolist(),inner=curvature_facts[1].tolist()),
             rows=rows,columns=["alpha","actual_initial_gram","curvature","minimum_relative_area",
                    "real_inverse_normal_chord","outer_true_two_rows","inner_true_two_rows"],
             maximum_gram=float(a[:,1].max()),maximum_curvature=float(a[:,2].max()),
             minimum_area=float(a[:,3].min()),maximum_normal_chord=float(a[:,4].max()),
             hard_transverse_metric_relative=xxerr,maximum_endpoint_quadrature_residual=world.max_root,
             minimum_observed_endpoint_matrix_singular=world.min_root_singular,
             independent_closed_lip_rows=[dict(piece=1+2*i,maximum_true_initial_operator=peak[i,0],
                 maximum_mixed_difference=peak[i,1],maximum_angular_difference=peak[i,2],worst_operator=worst[i],
                 maximum_lip_motion_at_core_grip_longitudes=motion[i,0],
                 maximum_lip_first_jet_change_at_core_grip_longitudes=motion[i,1]) for i in range(2)],
             initial_angular_dependence_and_K=start,
             pieces={name:dict(maximum_gram=float(p[:,i,0].max()),maximum_curvature=float(p[:,i,1].max()),
                         minimum_relative_area=float(p[:,i,2].min()))
                         for i,name in enumerate(("exact_upper","outer_lip","exact_lower","inner_lip"))})

    def box(s):
        r=F(s)
        return dict(value=float(r),numerator=str(r.numerator),denominator=str(r.denominator))


    def certificate(world):
        return dict(scope="R873 positive-curvature single donor and the present physical periodic GC/return/central full shell.",
            analytic_full_skew_primitive_period_zero=True,real_core_uniform_positive_angular_second_form=True,
            positive_hyperbolic_uniform_width_exists=True,certified_specific_physical_gc_width=None,
            individual_true_core_reach_lower=box(".198"),union_two_true_cores_reach_lower=box(".1815"),
            cross_core_distance_lower=box(".363"),grip_lower=box(1),true_vertical_separation=box(".50"),
            model_transverse_length=box(".96"),actual_gc_width=world.width,actual_matching_width=world.pad,
            actual_central_length=world.central,actual_gc_metric_gamma=world.gamma,
            conditional_exact_transverse_radius_on_real_central_moment_domain=box(".17"),
            D_upper=None,held_lower=None,held_ratio_lower=None,grip_ratio_lower=None,
            conditional_shape_scope="Complete field includes two physical Cauchy layers and two matched transitions per lip. The explicit straight-rim candidate in R873 section 4 is separate; its unmarked and macro certificates do not automatically transfer.",
            conditional_macro_if_uniform_entire_collar_tangent_change_below_012=None,
            new_waypoint_scope="Five freely oriented great-circle arcs have their actual extra length and vector reservation. R876 macro transfer assumed the original three-arc directional cone; new fitted words need their own full directional bound.",
            continuous_tangent_change_below_012_certified=None,
            held_target_on_entire_closed_image=None,grip_target_on_entire_closed_image=None,
            reflection_allowed_strict_shape_if_embedded=None,actual_continuous_reach_verified=False,
            all_phases_embedding_verified=False,real_central_relative_gram_upper=None,
            signed_flow_tube_radius=box(".146"),signed_flow_core_positive_if_lambda_16=None,
            signed_flow_lips_continuum_verified=False,actual_mixed_and_longitudinal_second_form_verified=False)
    return curvature, observed_shape, box, certificate, measure_sections
