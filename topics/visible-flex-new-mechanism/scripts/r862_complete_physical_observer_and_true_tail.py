"""One full, untruncated normalized Gram and curvature enclosure in both signed metric states."""
from fractions import Fraction as Q
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
from r860_full_cartesian_trial_and_material_forms import BASE, labels as parent_labels
from r860_whole_positive_outer_collar import CUT, SIM, OLD_R, RB, pack


def end_bounds(world,q):
    from r862_full_true_material_cartesian_and_synchronization import labels
    u=Q.from_float(world.tail_u);h=1-Q.from_float(T0)
    d=CUT*u/h
    if not 0<d<=world.collar.d0:raise ValueError('infinite material bound starts outside the original positive leaf')
    m=SIM*CUT/h;r=RB-SIM*d;w=8*d**3;L=256/d**2
    wp=(40*d*d+15*OLD_R*d*(L.numerator.bit_length()-L.denominator.bit_length()+1))/SIM
    inherited=world.donor
    old={};extra={};bridge=Q.from_float(float(q[0]))
    for lab,qi in zip(parent_labels(inherited.degree,inherited.design),inherited.q,strict=True):
        if lab[0]=='world' and bridge and qi:old[tuple(lab[1:])]=bridge*Q.from_float(float(qi))
    for lab,qi in zip(labels(world.stage),q,strict=True):
        if qi==0:continue
        if lab[0]=='old':old[tuple(lab[1:])]=old.get(tuple(lab[1:]),Q(0))+Q.from_float(float(qi))
        elif lab[0]=='material':extra[tuple(lab[1:])]=Q.from_float(float(qi))
    g_t=g_s=h_tt=h_ts=h_ss=Q(0)
    def account(v,z,z1,z2,j):
        nonlocal g_t,g_s,h_tt,h_ts,h_ss
        v=abs(v)
        g_t+=v*z1/m;g_s+=v*j*z/r;h_tt+=v*z2/m**2;h_ts+=v*j*z1/(m*r);h_ss+=v*j*j*z/r**2
    for (kind,k,j,trig,c),value in old.items():
        z=u**5
        if kind=='cheb':
            z1=3*z+5*u**4+2*k*k*z
            z2=6*z+30*u**4+20*u**3+4*k*k*(3*z+5*u**4)+4*k**4*z
        else:
            f=5+16*k
            z1=3*z+f*u**4;z2=6*z+6*f*u**4+f*f*u**3
        account(value*64*Q.from_float(BASE),z,z1,z2,j)
    for (k,j,trig,c),value in extra.items():
        a,b=world.weights.coeff[k-2]
        C=8*(CUT/h)**3*(1+max(map(abs,a))+max(map(abs,b)))/world.collar.v
        # |B''| <= C*(1-t)^3, B(1)=B'(1)=0.
        account(value,C*u**5/20,C*u**4/4,C*u**3,j)
    e=g_t+g_s;eta=2*e+e**2
    nd=min(Q(2),2*eta)
    curv=None if e>=1 else (max(wp,w/r)+nd*(wp+3/r)+h_tt+2*h_ts+h_ss)/(1-e)**2
    return dict(tail_material_distance=pack(u),raw_distance=pack(d),metric=float(eta),regular=e<1,
                normalized_metric_operator_upper=pack(eta),curvature=float(curv) if curv is not None else None,
                both_principal_absolute_upper=pack(curv) if curv is not None else None,
                radial_and_angle_first=[pack(x) for x in (g_t,g_s)],
                second_absolute=[pack(x) for x in (h_tt,h_ts,h_ss)],synchronized_correction_identically_zero=True,
                retained_parent_world_coefficient=pack(bridge),true_moment_directions=len(extra))


def physical_rows(lattice,F,m,D,selected,delta=None):
    import numpy as np
    from r851_native_paid_book import aid
    from r860_all_physical_gram_curvature_and_geometry_columns import real_forms,Features,positive,dp
    if selected['t_pin']!=aid(lattice.t) or selected['phi_pin']!=aid(lattice.phi):
        raise ValueError('physical selectors refer to other material nodes')
    if delta is None:
        delta=(np.empty(F.shape+(0,)),np.empty((len(m),0)),np.empty((len(m),0)))
    f,J,dmin,dn=real_forms(F,m,D,delta);nd=delta[0].shape[-1]
    obs,do=Features(F,f['n'],delta[0],dn).raw(selected)
    widths=np.diff(lattice.t)
    wr=np.r_[widths[0],widths[1:]+widths[:-1],widths[-1]]/2
    weight=np.sqrt(wr/len(lattice.phi))[:,None,None]
    minors=f['signed_form_minors']
    b=np.r_[(weight*f['gram']).ravel(),(weight*positive(-minors)).ravel(),positive(obs)]
    J=np.concatenate(((weight[...,None]*J).reshape(f['gram'].size,nd),
                      (-weight[...,None]*dp(-minors)[...,None]*dmin).reshape(minors.size,nd),dp(obs)[:,None]*do))
    return b,J,dict(eta=float(f['eta'].max()),raw_features=obs,minimum_signed_minor=float(minors.min()))


class Reader:
    def __init__(self,world,spec,config):
        import numpy as np
        from r851_native_paid_book import aid
        self.world=world;self.book=world.book
        nc,ne,n,offset=spec
        r=np.unique(np.r_[np.linspace(0,T0,nc),np.linspace(T0,1,ne),world.cut,
                          [float(z) for z in world.seed.true_material_breaks]])
        phi=(np.arange(n)+offset)*(2*np.pi/n)
        if n%4:raise ValueError('both material quarter turns require n divisible by four')
        self.grid=world.grid(r,phi)
        self.options=dict(order=config['geometry_order'],core_count=max(12,n//4),static_count=max(12,n//5))
        self.key=[world.key,world.offset_id,aid(r),aid(phi),self.options]

    def field(self,q):return self.world.field(q,self.grid)

    def observe(self,q):
        import numpy as np
        from r851_native_paid_book import aid
        from r860_marked_shell_and_world_constraints import physical_read, TAU
        from r860_shared_exact_hard_seam import OUT
        from r860_all_physical_gram_curvature_and_geometry_columns import selector
        from r860_enclosed_material_metric_and_hard_traces import design_error,midpoint
        from r860_whole_positive_outer_collar import unpack
        F0=self.field(q);F,m,D=(F0[k] for k in ('physical','m','D'))
        key=self.key+[aid(q)]
        g=self.grid;world=self.world;d=world.stage['design']
        # Clock changes with the designed radial speed, so the actual finite
        # world, including the mixed material rows, is keyed by the full q.
        M=self.book.unit('r862_two_actual_phase_closed_meshes_and_all_geometric_queries',key,
                         lambda:physical_read(F,g.t,g.phi,**self.options))
        materr=self.book.unit('r862_labeled_material_enclosure_and_binary_read',
                              [world.key[0],g.key[1],d,aid(q[-2*(d+1):])],
                              lambda:design_error(g.t,d,q[-2*(d+1):],g.mtable,m,D))
        def make():
            sel=selector(M);b,unused,v=physical_rows(g,F,m,D,sel)
            cap=end_bounds(world,q)
            rel=float(np.max(materr))
            if rel>=1:raise ArithmeticError('target error cannot bound the normalized first form')
            e=F0['absolute_source_W_error'].copy()
            for i,x in enumerate(g.t):
                if x<=T0:continue
                item=g.cap[float(x).hex()]['source_enclosure']
                e[0,i]+=midpoint(unpack(item['z']))[1]
                e[1,i]+=float(OUT)*midpoint(unpack(item['z_R']))[1]
                e[3,i]+=float(OUT)**2*midpoint(unpack(item['z_RR']))[1]
            # Each scalar spatial enclosure sums the norms of its Cartesian components.
            delta=float(np.max(e[1]/m+e[2]/D))
            eta=max(cap['metric'],((v['eta']+1)+2*np.sqrt(1+v['eta'])*delta+delta**2)/(1-rel)**2-1,
                    v['eta']+(1+v['eta'])*(1-(1+rel)**-2))
            # Account for the supplied interval observations of the material in
            # both first derivatives and all three second derivatives. Trigonometric
            # binary evaluation and the unobserved central cells are still numerical.
            A=F[1]/m[:,None,None];B=F[2]/D[:,None,None]
            a=np.linalg.norm(A,axis=-1);b0=np.linalg.norm(B,axis=-1)
            sigma_big=np.sqrt(a*a+b0*b0)
            area=np.linalg.norm(np.cross(A,B),axis=-1)
            sigma_floor=area/sigma_big
            da=e[1,:,None]/m[:,None];db=e[2,:,None]/D[:,None]
            sig=sigma_floor-(da+db)
            if np.any(sig<=0):kinf=1.e99
            else:
                delta_n=np.minimum(2.,2*(b0*da+a*db+da*db)/area)
                H=(np.linalg.norm(F[3],axis=-1)/m[:,None]**2+2*np.linalg.norm(F[4],axis=-1)/(m*D)[:,None]
                   +np.linalg.norm(F[5],axis=-1)/D[:,None]**2)
                eH=(e[3]/m**2+2*e[4]/(m*D)+e[5]/D**2)[:,None]
                # Keep the exact observed curvature when no source enclosure is present.
                K=M['maximum_abs_surface_curvature']
                kinf=float(np.max(K*(sigma_floor/sig)**2+(delta_n*H+eH)/sig**2))
            kappa=max(kinf,cap['curvature'] if cap['regular'] else 1.e99)
            dia=M['finite_all_azimuth_diameter_upper'];gap=M['diameter_normalized_finite_PL_lower']
            grip=2*min(.7,.85*M['mesh']['profile']['radial'][-1]);sn=min(z['squared_gap'] for z in M['revolved'].values())
            order=max(z[0] for z in M['ordered_nodes']['peak'])
            marks=[v['nodes'] for v in M['stationary_mark_samples']]
            score=[eta,max(0.,TAU*kappa-1),max(0.,order-1),max(0.,-sn/TAU**2),max(0.,.03*dia/TAU-1),
                   max(0.,.3-gap),max(0.,.2-grip/dia)]
            return dict(summary=dict(eta=eta,ordinary_node_eta=v['eta'],curvature=kappa,world_D=dia,
                    score=score,merit=float(b@b),whole_infinite_end=cap,signed_ordered_ratio=order,
                    finite_two_direction_distance_ratio=gap,revolved_min_squared_gap=sn,all_marks_sampled=all(z>0 for z in marks),
                    finite_true_material_relative_error=rel,absolute_first_jet_source_error=delta,
                    second_jet_source_intervals=e[3:].tolist(),curvature_read_is_finite=True,
                    continuous_central_curvature_qualification=False,continuous_global_certified=False),
                    rows=b,selected=sel,branch=F0['chart'])
        return self.book.unit('r862_complete_true_material_gram_and_all_physical_readouts',key,make)
