"""Read necessary whole-reference budgets and actual compression from saved complete fields.
No old world evaluation, old shape direction, or old reference fit is repeated.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks import FoldedStadium
from r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world import Reference
from r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric import plain,info,dot,norm

def read(row):
    p=Path('restored')/row['name'];raw=p.read_bytes()
    if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:raise ArithmeticError('Retained member changed')
    with np.load(p,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}

def main():
    cfg,out=map(Path,sys.argv[1:3]);c=json.loads(cfg.read_bytes());out.mkdir(exist_ok=True);t0=time.perf_counter_ns()
    old=read(c['retained_clock_definition']);oc=json.loads(str(old['configuration']))
    seed=FoldedStadium(oc);ref=Reference(oc,seed);G=old['metric_coefficients'];hard=oc['hard_radius']
    summaries=[];saved={}
    for split in c['quadrature_subdivisions']:
        cuts=np.unique(np.r_[np.linspace(0,1,split+1),ref.sp.t,oc['hard_coordinate_width'],1-oc['hard_coordinate_width'],
            oc['chart_radius_station'],1-oc['chart_radius_station'],.5])
        cuts=cuts[(cuts>=0)&(cuts<=1)];x,w=leggauss(c['gauss_order'])
        q=np.concatenate([(a+b)/2+(b-a)*x/2 for a,b in zip(cuts[:-1],cuts[1:]) if b>a])
        weights=np.concatenate([(b-a)*w/2 for a,b in zip(cuts[:-1],cuts[1:]) if b>a])
        R=ref.evaluate(q,G);lam,p,K,a=R['lam'],R['p'],R['K'],R['a']
        area=2*np.pi*hard**2+2*np.pi*np.sum(weights*lam*p)
        D=c['construction_diameter_limit'];eps=c['relative_error_goal']
        allowed=(107*np.pi/75)*D**2/(1-eps)
        z=dict(subdivisions=split,nodes=len(q),reference_total_area=float(area),
            proposed_diameter_budget=D,necessary_area_upper_for_that_budget=float(allowed),
            area_margin=float(allowed-area),area_forced_initial_diameter=float(np.sqrt(75*(1-eps)*area/(107*np.pi))),
            annular_radial_length=float(np.sum(weights*lam)),whole_pole_to_pole_radial_length=float(2*hard+np.sum(weights*lam)),
            connection_integral=float(np.sum(weights*a)),lapse_range=[float(lam.min()),float(lam.max())],
            orbit_radius_range=[float(p.min()),float(p.max())],gauss_range=[float(K.min()),float(K.max())],
            signed_gauss_total=float(2*np.pi*np.sum(weights*K*lam*p)),
            negative_gauss_total=float(2*np.pi*np.sum(weights*np.maximum(-K,0)*lam*p)),
            positive_gauss_total=float(2*np.pi*np.sum(weights*np.maximum(K,0)*lam*p)),
            floating_quadrature_not_a_directed_certificate=True)
        summaries.append(z);saved.update(q=q,weights=weights,lapse=lam,orbit_radius=p,connection=a,gauss=K)
    reference_file=out/'selected-complete-reference-budgets.npz';np.savez_compressed(reference_file,**saved,metric_coefficients=G)
    actual=[]
    for row in c['retained_world_fields']:
        z=read(row);q,u=z['q'],z['u'];W=z['six_world_jets'].reshape(6,-1,3);Z=z['six_true_material_jets'].reshape(6,-1,3)
        M=z['six_forward_labels'].reshape(6,-1,2);lam=z['reference_lapse'].ravel();p=z['reference_radius'].ravel();a=z['reference_connection'].ravel()
        U=(Z[1]-a[:,None]*Z[2])/lam[:,None];V=Z[2]/p[:,None]
        Gram=np.stack((dot(U,U),dot(U,V),dot(U,V),dot(V,V)),axis=1).reshape(-1,2,2)
        ev=np.linalg.eigvalsh(Gram);order=np.argsort(ev[:,0]);chosen=[]
        for j in order:
            if all(np.linalg.norm(W[0,j]-W[0,k])>.15 for k in chosen):chosen.append(int(j))
            if len(chosen)>=c['compression_locations']:break
        records=[]
        for j in chosen:
            J=M[1:3,j].T;sv=np.linalg.svd(J,compute_uv=False);E=dot(W[1,j],W[1,j]);H=dot(W[2,j],W[2,j]);F=dot(W[1,j],W[2,j])
            records.append(dict(working=[float(q[j//len(u)]),float(u[j%len(u)])],material=M[0,j].tolist(),
                position=W[0,j].tolist(),relative_gram=Gram[j].tolist(),relative_eigenvalues=ev[j].tolist(),
                selected_lapse=float(lam[j]),selected_radius=float(p[j]),selected_connection=float(a[j]),
                actual_working_derivative_lengths=[float(np.sqrt(E)),float(np.sqrt(H))],
                actual_working_tangent_cosine=float(F/np.sqrt(E*H)),
                material_jacobian_singular_values=sv.tolist(),material_jacobian_determinant=float(np.linalg.det(J))))
        area_density=norm(np.cross(W[1],W[2])).reshape(len(q),len(u)).mean(axis=1)*2*np.pi
        aq=float(2*np.pi*hard**2+np.trapezoid(area_density,q))
        actual.append(dict(definition=row,retained_points=len(q)*len(u),complete_world_area_quadrature=aq,
            world_to_reference_area_ratio=aq/summaries[-1]['reference_total_area'],most_compressed_points=records,
            no_old_world_or_reference_evaluation=True))
    C=old['shape_coefficients']
    result=dict(status='new_reference_and_saved_field_diagnostics_complete',scope=c['scope'],
        elapsed_ns=time.perf_counter_ns()-t0,old_scientific_solves_repeated=0,
        old_shape_coefficient_maximum=float(abs(C).max()),old_shape_coefficient_limit=float(oc['maximum_coordinate_coefficient']),
        old_shape_bound_margin=float(oc['maximum_coordinate_coefficient']-abs(C).max()),
        old_reference_coefficient_minimum=G.min(axis=0).tolist(),old_reference_coefficient_maximum=G.max(axis=0).tolist(),
        selected_reference_reads=summaries,saved_actual_compression_reads=actual,reference_definition=info(reference_file),
        applies_to_the_retained_g_not_to_a_future_changed_g=True,
        prior_area_theorem='results/R938-a-terminal-diameter-forced-by-the-whole-area-and-the-two-ordered-normal-balls.md')
    (out/'summary.json').write_text(json.dumps(plain(result),allow_nan=False)+'\n')
    print('REFERENCE_BUDGET_RESULT',json.dumps(plain(result),allow_nan=False),flush=True)
if __name__=='__main__':main()
