"""Enclose the actual unconstrained raw endpoint coefficients of s in
both orthogonal Procrustes minima and the two true diameter-chord feet.
The terminal normalization s=sqrt(A0/A1) is retained symbolically."""
from pathlib import Path
import json
from fractions import Fraction
import numpy as np
from flint import arb,ctx
from certify_broad_rescaled_harmonic_motion import World,Broad,Wide
from registered_period_return import patches,chart,lift_inverse
from directed_terminal_point import J,a,spline
from certify_full_marked_world_positions import inverse,exact_rotation
from canonical_joint_normal import report

def changed(x,controls,spec):
    y=list(x)
    for c,kind,center,n,axis,h,j in zip(controls,*spec):
        if not c:continue
        if kind==0:v=x[int(j)].tanh()
        else:
            d=[v-a(b) for v,b in zip(x,center)]
            u=1-sum(v*v for v in d)/a(h)**2
            if u<=0:continue
            if not u>0:u=arb(0).union(u.abs_upper())
            v=u**4
            if kind==2:v*=sum(d0*a(k) for d0,k in zip(d,axis))**2/2
            elif kind!=1:raise ArithmeticError('physical coefficient kind')
        y=[old+a(c)*v*a(e) for old,e in zip(y,n)]
    return y

def quadratic(X,Y,rec):
    ix=rec['labels'];w=np.array([a(v) for v in rec['weights']],object)
    w=w/sum(w);x=np.array(X,object)[ix];y=np.array(Y,object)[ix]
    x=x-w@x;y=y-w@y
    A=sum(w[i]*sum(q*q for q in u) for i,u in enumerate(x)).lower()
    B=sum(w[i]*sum(q*q for q in u) for i,u in enumerate(y)).lower()
    D=x.T@(w[:,None]*y)
    R,_,Vt=np.linalg.svd(np.array([[float(t.mid()) for t in row] for row in D]));V=Vt.T.copy()
    if np.linalg.det(R)<0:R[:,2]*=-1
    if np.linalg.det(V)<0:V[:,2]*=-1
    cov=exact_rotation(R).T@D@exact_rotation(V)
    if not(cov[0,0]>cov[1,1] and cov[1,1]>abs(cov[2,2])):raise ArithmeticError('diagonal sign ordering')
    C=(cov[0,0]+cov[1,1]+int(rec['sign'])*cov[2,2]+sum(abs(cov[i,j]) for i in range(3) for j in range(3) if i!=j)).upper()
    return A,B,C

def main():
    ctx.prec=208;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    returned=np.load(p/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
    local=np.load(p/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz')
    z=np.load(p/'broad_moving_world_fields_and_the_registered_common_positive_density_after_contact_recovery.npz')
    sim=np.load(p/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz')
    mat=np.load(p/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')
    four=np.load(p/'bounded_ambient_world_and_the_complete_common_tensor_after_registered_material_elimination.npz')
    new=np.load(p/'real_area_normalized_bounded_torus_with_fixed_curvature_compatible_intrinsic_tensor.npz')
    if np.any(four['world'][0]) or np.any(new['control'][0]) or sim['scale'][0]!=1:
        raise ArithmeticError('initial world identity')
    info=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    spec=lambda f:tuple(f[k] for k in ('kind','center','direction','quadratic_axis','width','axis'))
    wide=Wide(p);end=[];chord=[];cap=arb(2632816509409)/10**12
    for t,j in ((0,0),(1,-1)):
        ws=Broad(World(p,t,wide,returned,local),z,t);sc=a(sim['scale'][j])
        C=mat['integer_periodic_quintic_controls'][j]
        den=int(mat['control_denominator'])
        if den!=2**32 or np.max(abs(C))>=2**52:raise ArithmeticError('exact chart denominator')
        C=C.astype(float)/den;P=patches(C)/14400
        labels=mat['anchors'];off=mat['translations'][j]
        q=lift_inverse(labels+off,P)[0]
        q+=np.rint(labels+off-chart(q,P)[0])
        def lift(pt):return [v+w for v,w in zip(pt,spline(pt,C))]
        def raw(pt):
            X=[v.x*sc for v in ws.actual(pt)]
            return changed(changed(X,four['world'][j],spec(four)),new['control'][j],spec(new))
        data=[]
        for i,(label,guess) in enumerate(zip(labels,q)):
            v=inverse(lift,[a(x)+a(y) for x,y in zip(label,off)],guess,'true normalized material foot '+str(i))
            data.append(raw([J(w.x-int(np.floor(float(w.x.mid())))) for w in v]))
        end.append(data)
        if t:chord=[raw([J(x) for x in u]) for u in sim['terminal_raw_chord_pair']]
    diameter=sum((x-y)**2 for x,y in zip(*chord)).sqrt().lower()
    branches=[];h=(cap/diameter).upper();threshold=(arb(3)*cap/10)**2
    for measure in info['measures']:
        A,B,C=quadratic(*end,measure);disc=C*C-B*(A-threshold)
        if not B>0:raise ArithmeticError('terminal inertia')
        if disc<0:r=arb(0)
        else:r=max(arb(0),(C+disc.abs_upper().sqrt())/B).upper()
        h=max(h,r)
        branches.append(dict(sign=int(measure['sign']),initial_variance_lower=str(A),terminal_variance_lower=str(B),
          directional_covariance_upper=str(C),global_scale_minimum_squared=str((A-max(arb(0),C)**2/B).lower()),
          sufficient_good_positive_scale_ray_starts_above=str(r),
          exact_unit_scale_material_ratio_lower=str(((A+B-2*C).sqrt()/cap).lower())))
    # Strict interior values for practical witnesses; all preceding statements
    # use the true quadratic coefficients or outward bounds thereon.
    h=(h+arb(1)/10**12).upper()
    rr=dict(sufficient_terminal_area_scale=str(h),sufficient_raw_terminal_area_over_initial_upper=str((1/h**2).lower()),
        strict_true_raw_terminal_chord_lower=str(diameter),terminal_chord_unmarked_lower_at_unit_scale=str(((diameter-cap)/2).lower()),
        exact_reference_diameter=str(cap),signed_quadratics=branches,physical_two_steps_and_global_area_law=True,
        condition='true s=sqrt(A0/Araw1), all larger s pass. Raw endpoints use two independent chart roots, exact rigid branches and both new physical corrections.')
    report(o,'two_exact_orthogonal_motion_quadratics_in_the_unknown_true_terminal_area_scale.json',rr)
    print('actual normalized torus terminal scale ray, signed quadratics and raw chord',rr,flush=True)
if __name__=='__main__':main()
