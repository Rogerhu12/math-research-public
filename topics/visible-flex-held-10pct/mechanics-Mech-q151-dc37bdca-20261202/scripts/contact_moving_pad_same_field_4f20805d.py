"""Read pad quadrature changes at an actual compliant equilibrium with both signed spring travels."""
import numpy as np
from contact_F15_30deg_fine_4f20805d import check,raw
from contact_held_grid_from_terminal_4f20805d import read_rule,difference


def compare_moving_rules(shell,iso,x,d,theta,p,W,terminal,archived,coarse_shape=(48,1536),fine_shape=(96,3072)):
    check(p.gap=='compliant' and p.end in ('free','sync') and p.finger_stiffness>0
          and x.shape==(W.shape[0],) and d.shape==(2,) and np.array_equal(d,archived['finger_travel_mm'])
          and archived['proper_pose'] and archived['constraint_residual']<1.e-7 and archived['projected_inf']<=p.gtol,
          'Expected the signed stationary shell field and two actual independent spring displacements')
    gs=terminal['shell_gradient'];g0=terminal['contact_gradient']
    gd0=terminal['contact_travel_gradient'];spring=terminal['spring_gradient']
    saved=terminal['projected_total'];stiffness=p.finger_stiffness
    check(gs.shape==g0.shape==x.shape and gd0.shape==spring.shape==(2,) and saved.shape==(W.shape[1]+2,)
          and np.array_equal(spring,stiffness*d),'Wrong terminal shell or spring derivative')
    def total(gc,gd):
        return np.r_[W.T@(gs+gc),gd+spring]
    previous=total(g0,gd0)
    check(np.allclose(previous,saved,atol=2.e-9,rtol=2.e-7) and
          np.isclose(np.max(abs(previous)),archived['projected_inf'],atol=2.e-9,rtol=2.e-7),
          'Signed full residual does not match the two moving fingers and constrained shell')
    n0,t0=coarse_shape;n1,t1=fine_shape
    check(n1>n0 and t1>t0,'Expected independent finer radial and angular pad rules')
    tables={};vectors={};origin=None;reference_width=None;fine_contact=None
    for label,(nr,nt) in [('coarse',(n0,t0)),('radial_only',(n1,t0)),('angular_only',(n0,t1)),('fine',(n1,t1))]:
        contact,gc,gd,row=read_rule(shell,iso,x,d,theta,p,nr,nt)
        if origin is None:
            origin=np.asarray(row['rest_centers']);reference_width=row['short_axis_initial_skin_width_mm']
            check(np.allclose(gc,g0,rtol=2.e-7,atol=2.e-8) and np.allclose(gd,gd0,rtol=2.e-7,atol=2.e-8)
                  and np.allclose(-gd,archived['finger_N'],rtol=2.e-7,atol=2.e-8)
                  and np.isclose(row['quantities']['contact_J'],archived['contact_J'],rtol=2.e-7,atol=2.e-11)
                  and np.isclose(row['quantities']['drive_torque_Nm'],archived['drive_torque_Nm'],rtol=2.e-7,atol=1.e-10),
                  'Original shell and travel contact gradients, force, energy or moment differ')
        else:
            check(np.allclose(origin,row['rest_centers'],rtol=0,atol=1.e-12)
                  and np.isclose(reference_width,row['short_axis_initial_skin_width_mm'],rtol=1.e-13,atol=1.e-12),
                  'Refinement changed reference sphere centers or the original contact gap')
        g=total(gc,gd);delta=np.r_[W.T@(gc-g0),gd-gd0]
        check(np.max(abs(g-previous-delta))<=1.e-9+1.e-8*np.max(abs(g)),'Direct and incremental complete gradients differ')
        row.update(raw_contact_travel_gradient_sha256=raw(gd),shell_part_inf=float(np.max(abs(g[:-2]))),
                   plus_minus_force_balance_N=g[-2:].tolist(),full_projected_inf=float(np.max(abs(g))),
                   stationary_at_this_field=bool(np.max(abs(g))<=p.gtol),projected_total_sha256=raw(g))
        row['quantities']['spring_J']=float(.5*stiffness*(d@d)/1000)
        row['quantities']['total_J']=float(archived['shell_J']+row['quantities']['contact_J']+row['quantities']['spring_J'])
        tables[label]=row;vectors[label]=g
        if label=='fine':fine_contact=contact;fine_gc=gc;fine_gd=gd
        del contact
    comparisons={}
    for key,lo,hi in [('radial_at_fine_angular','angular_only','fine'),('angular_at_fine_radial','radial_only','fine'),
                      ('combined','coarse','fine')]:
        dg=vectors[hi]-vectors[lo]
        comparisons[key]=dict(coarse=lo,fine=hi,physical=difference(tables[lo]['quantities'],tables[hi]['quantities']),
                              full_projected_difference_inf=float(np.max(abs(dg))),spring_force_balance_difference_N=dg[-2:].tolist())
    doubled=total(2*fine_gc,2*fine_gd)
    report=dict(schema='q151-same-field-two-spring-pad-quadrature-axes-v1',x_sha256=raw(x),d_sha256=raw(d),
                W_sha256=raw(W),original_shell_gradient_sha256=raw(gs),signed_projected_total_sha256=raw(saved),
                actual_travels_mm=d.tolist(),stiffness_N_per_mm=stiffness,complete_dimension=len(saved),
                theta_deg=float(np.rad2deg(theta)),rules=tables,adjacent=comparisons,
                twice_penalty_same_field=dict(penalty_N_per_mm3=2*p.penalty,full_projected_inf=float(max(abs(doubled))),
                    spring_force_balance_N=doubled[-2:].tolist(),stationary=bool(max(abs(doubled))<=p.gtol)),
                new_shell_material_traversals=0,new_equilibrium_solves=0,
                scope='Fixed deformed shell and two actual traveled centers. Coordinates, reference spheres, stiffness and material gradient are the signed original ones. Pointwise force balance or a physical scalar can fail independently.')
    return fine_contact,dict(contact_gradient=fine_gc,contact_travel_gradient=fine_gd,projected_total=vectors['fine']),report
