"""Independent true-initial Cartesian lip rows and full-period background diagnostics."""
import numpy as np
import ruled_closed_lip_system as geometry
import central_height_lip_shape as control
import rotating_gram_central_transport as charts
import feedback_sleeve_lip_flow as flow
import wide_density_lip_contacts as contacts
from fractions import Fraction as F


def row_comparison(j, b):
    u,p=j[...,1,:],j[...,2,:]
    u0,p0=b[...,1,:],b[...,2,:]
    s=np.linalg.norm(u,axis=-1);s0=np.linalg.norm(u0,axis=-1)
    if np.minimum(s,s0).min()<=1.e-13:
        raise ArithmeticError("zero represented radial speed")
    tn=u/s[...,None];tn0=u0/s0[...,None]
    a=geometry.dot(tn,p);f=geometry.dot(tn0,p0)
    v=np.linalg.norm(p-a[...,None]*tn,axis=-1)
    w=np.linalg.norm(p0-f[...,None]*tn0,axis=-1)
    if w.min()<=1.e-13:
        raise ArithmeticError("singular represented initial metric")
    r=s/s0;off=(a-r*f)/w
    e=r*r-1;m=r*off;n=off*off+(v/w)**2-1
    op=.5*(abs(e+n)+np.hypot(e-n,2*m))
    return np.stack((op,abs(geometry.dot(u,p)-geometry.dot(u0,p0)),
                    abs(geometry.dot(p,p)-geometry.dot(p0,p0))),axis=-1)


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
    k=1/.1422
    return [float(np.max(abs(y))) for y in (a,b,c)]+[float(np.max(np.maximum((b/k)**2-(1+sg*a/k)*(1+sg*c/k),0))) for sg in (-1.,1.)]


def measure(world, phases, nx, nq):
    world.max_root=0.;world.min_root_singular=np.inf;world.max_arc_defect=0.
    world.min_physical_cov=np.inf;world.min_margin=np.inf;world.min_factor=1.;world.max_transverse_k=0.;world.max_inverse_error=0.
    x = (np.arange(nx)+.31)/nx
    # Explicitly include the material grip longitudes on *all* pieces. The
    # lips at these angles are free in the complete basis and are measured.
    local=control.extra_local()
    x=np.unique(np.r_[x,local,1-local])
    x=x[np.r_[True,np.diff(x)>1.e-10]]
    q = np.unique(np.r_[2*np.pi*(np.arange(nq)+.17)/nq,.003,.009,.013,
                       world.donor.center,world.donor.center+world.donor.shift])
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
    domains=np.full((2,3,3),-1.)
    addresses=[[None]*3 for i in range(2)]
    peak = np.full((2,3),-1.)
    worst = [None,None]
    motion = np.zeros((2,2))
    xxerr = 0.
    near=[None]*4
    flows=[None]*4
    chart_reports=[[],[]]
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
                ch=charts.Transport(phys,base_phys,l,1.,False)
                entry=dict(phase=float(t),**ch.facts)
                entry["actual_central_max_gram_at_material_psi"]=float(q[entry["actual_central_max_gram_at_angular_index"]])
                chart_reports[a].append(entry)
                rr = row_comparison(j,initial[i])
                physical=control.clock(x if i==1 else 1-x)[0]
                sections=(physical<=control.SLEEVE+1.e-12,
                          (physical>control.SLEEVE+1.e-12)&(physical<control.L-control.SLEEVE-1.e-12),
                          physical>=control.L-control.SLEEVE-1.e-12)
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
        ch = geometry.Chords(js,1/.1422,1.)
        probe=contacts.Nearby([js[1],js[3],js[0],js[2]],1/.1422,1.,world.donor.values(q,t)[0],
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
        minimum_remaining_tetrahedral_margin=world.min_margin,minimum_curvature_reserve_factor=world.min_factor,
        observed_variable_yaw_interval=[world.yaw_min,world.yaw_max],allowed_variable_yaw_interval=list(world.yaw_range),
        analytic_allocated_length_interval=[world.reserve*(np.pi+2*y) for y in (world.yaw_min,world.yaw_max)],
        analytic_allocated_second_component_interval=[2*world.reserve*(np.cos(y)+np.sin(y)) for y in (world.yaw_min,world.yaw_max)],
        sleeve_length=control.SLEEVE,central_length=control.CENTRAL,
        residual_mass_interval=[control.CENTRAL-world.reserve*(np.pi+2*y) for y in (world.yaw_max,world.yaw_min)],
        maximum_inverse_arclength_residual=world.max_inverse_error,
        nominal_transverse_curvature_reserve=world.reserve,maximum_nodal_ideal_trace_speed_over_allocated_density=world.max_transverse_k,
        maximum_finite_integrated_position_derivative_vs_unit_tangent=world.max_arc_defect,
        maximum_observed_real_exit_residual=world.max_root)
    return dict(density_moments=density,unpaid_normal_pairs=near,
         rotating_gram_transport=dict(outer_by_phase=chart_reports[0],inner_by_phase=chart_reports[1],
                 scope="Actual two-source rotated primitives from either true central rim, sample-integrated consistency, represented meridian speed/curvature and complete nonunit metric relative to this field at phase zero."),
         physical_sections=dict(columns=["true_initial_operator","absolute_mixed_difference","absolute_angular_difference"],names=["upper_sleeve","actual_central_connector","lower_sleeve"],maxima=domains.tolist(),worst_operator=addresses),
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
    D=F("4.73");held=F(".9587")
    ideal=dict(unconditional_positive_density_endpoint=True,actual_spherical_tangent_unit=True,
        diameter_upper=box(D),grip_lower=box(1),held_lower=box(held),
        grip_ratio_lower=box(1/D),held_ratio_lower=box(held/D),
        transverse_ambient_curvature_upper=box(1/F(".17")),
        reflection_allowed_strict_if_embedded=True,
        scope="Original continuously integrated exact unit spherical tangent and positive root in the R866 density family. The finite Cartesian position uses a different, explicitly differentiated moment representation.")
    return dict(scope="R872 moment-preserving C1 densities and actual differentiated physical position on the .881 central segment; common R866 sleeves and both rigid cores unchanged.",
        canonical_continuum_density_model=ideal,unconditional_real_three_component_endpoint=True,
        uniform_simple_endpoint_domain=True,permitted_word_bound=None,
        model_transverse_length=box(".90"),true_vertical_separation=box(".47"),
        real_sleeve_ode_outputs=[dict(radius=l.radius,material_shift=l.shift) for l in world.sleeves],
        actual_feedback_sleeve_length=box(".0095"),actual_central_length=box(".881"),
        real_sleeve_mixed_exact=True,real_complete_sleeve_relative_gram_upper=box(0),
        real_sleeve_all_principal_curvatures_upper=box("6.05"),
        real_sleeve_ambient_transverse_curvature_upper=box("5.727"),
        real_central_relative_gram_upper=None,
        full_final_source_longitude_bound=None,full_final_source_latitude_upper_proved=False,
        initial_centered_ball_upper=None,D_upper=None,grip_lower=box(1),held_lower=None,
        grip_ratio_lower=None,held_ratio_lower=None,held_target_on_entire_closed_image=False,
        grip_target_on_entire_closed_image=False,reflection_allowed_strict_shape_if_embedded=None,
        shape_marker_scope="The represented piecewise C2 central curve has internal knots; uniqueness of the non-C3 seam rings of the exact canonical model has not been proved for this finite surface.",
        individual_true_core_reach_lower=box(".159"),union_two_true_cores_reach_lower=box(".1432"),
        cross_core_distance_lower=box(".2865"),all_outer_inner_lip_distance_lower=None,
        outer_lip_to_core_s_at_most_1_43_distance_lower=None,
        inner_lip_to_core_s_at_least_1_60_distance_lower=None,
        all_phases_embedding_verified=False,actual_continuous_reach_verified=False,
        complete_same_meridian_reach_for_fitted_word=None,
        nominal_transverse_radius=world.reserve,global_transverse_threshold_for_this_fitted_word_verified=False,
        true_transverse_ambient_curvature_upper=None,exact_allocated_radius=box(".17"),
        signed_flow_tube_radius=box(".1422"),signed_flow_core_positive_if_lambda_1200=True,
        signed_flow_core_positive_if_lambda_16=True,signed_flow_lips_continuum_verified=False,
        actual_mixed_and_longitudinal_second_form_verified=False)
