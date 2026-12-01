"""Transfer the actual two-parity support of the 33-change sphere to true material position boxes."""
import argparse
import hashlib
import json
import time
import zipfile
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,up,negative_exponential
from r938_whole_position_boxes_for_the_registered_47_change_strong_sphere import mild
from r938_enclose_the_complete_corrected_terminal_image_of_the_actual_47_change_state import root
from r938_two_rigid_parities_for_the_labelled_material_amplitude import matrix_lower
from r938_bernstein_quadrature_transfer_for_all_partial_strong_spines import F,beta_moments,spine_bounds
from r938_true_labels_and_interval_positions_on_the_33_change_signed_disk_sphere import SignedDiskPosition,support_points

def initial_bounds(errors):
    e=errors['mild'];two=root(Box(2.))
    L=Box(mild.L);R=Box(mild.R);W=Box(mild.W)
    analytic=root(L.sq()+4*W.sq())+2*(R+two*mild.SIGMA)
    def upward(v):
        f=float(v)
        return up(f) if F(f)<v else f
    native=two*(upward(e['unit_speed_integral'])+R*upward(e['director']))
    polynomial=two*(L+2*R)*upward(e['frozen_velocity_taylor_error'])
    return {k:float((analytic+2*delta).hi) for k,delta in
            [('native',native),('polynomial_integral',polynomial),('unit_speed_integral',Box(0.))]}

def main():
    p=argparse.ArgumentParser();p.add_argument('request',type=Path);p.add_argument('parent',type=Path)
    p.add_argument('out',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    req=json.loads(a.request.read_bytes());raw=a.parent.read_bytes();cp=req['parent']
    if len(raw)!=cp['bytes'] or hashlib.sha256(raw).hexdigest()!=cp['sha256']:raise ValueError('incorrect public archive')
    with zipfile.ZipFile(a.parent) as z:
        names=[k for k in z.namelist() if Path(k).name=='state.json']
        if len(names)!=1:raise ValueError('expected one complete state')
        donor=json.loads(z.read(names[0]))
    q=np.asarray(donor['node_coefficients'],dtype='<f8')
    receive={'identity':donor['identity']==cp['identity'],'work_count':donor['working_retained']==cp['working_retained'],
             'exclusive_fee':donor['total_exclusive_ns']==cp['exclusive_ns'],
             'coefficient_hash':hashlib.sha256(q.tobytes()).hexdigest()==cp['coefficient_sha256']==donor['coefficient_sha256'],
             'time_endpoints':donor['time_nodes'][0]==0. and donor['time_nodes'][-1]==1.,
             'zero_initial_static_displacements':not np.any(q[0,:-3]),
             'stored_generator_matrix':np.array_equal(q[0,-3:],float(donor['transferred_coefficient_fraction'][1])*np.eye(3))}
    # The final three features multiply (curved_base-finite_base), identically zero in all six traces at t=0.
    # Their finite matrix is the stored turn amplitude times I at the initial node.
    print('R938_NATIVE_INITIAL_COEFFICIENTS',json.dumps({'tests':{k:bool(v) for k,v in receive.items()},
          'generator_matrix':q[0,-3:].tolist(),'nonzero_static_rows':np.flatnonzero(np.any(q[0,:-3]!=0.,axis=1)).tolist(),
          'selected_seed':donor['transferred_coefficient_fraction']}),flush=True)
    if not all(receive.values()):raise ValueError('parent fields differ: '+repr([k for k,v in receive.items() if not v]))
    start=time.perf_counter_ns();admin=0;fees={};progress={};rows=[];cases={}
    def pay(tag,action):
        t=time.perf_counter_ns()
        try:return action()
        finally:fees[tag]=fees.get(tag,0)+time.perf_counter_ns()-t
    def io(action):
        nonlocal admin
        t=time.perf_counter_ns()
        try:return action()
        finally:admin+=time.perf_counter_ns()-t
    def snapshot(status,error=None):
        elapsed=time.perf_counter_ns()-start-admin
        full={**fees,'remaining_numerical_control':max(0,elapsed-sum(fees.values()))}
        data=dict(identity=req['identity'],parent=cp,status=status,error=error,fees=full,total_exclusive_ns=sum(full.values()),
                  transfers=progress,component_tests=rows,complete_material_comparisons=cases,
                  continuous_gram_or_reach_claim=False)
        def write():
            path=a.out/'summary.tmp';path.write_text(json.dumps(data,allow_nan=False)+'\n');path.replace(a.out/'summary.json')
        io(write)
    try:
        err,mass,beta=pay('exact_integer_Bernstein_moment_differences_with_all_128_frozen_nodes',beta_moments)
        io(lambda:(a.out/'all-246-signed-exact-Bernstein-moments.json').write_text(json.dumps(beta)+'\n'))
        E=pay('degree_245_partial_spine_integrals_knot_mismatch_and_exponential_remainders',
              lambda:{k:spine_bounds(k,err,mass) for k in ('mild','long','axial')})
        D=pay('whole_initial_image_diameters_for_each_declared_position_model',lambda:initial_bounds(E))
        progress.update(beta_total_upper=str(err),spines={k:{n:str(v) for n,v in e.items()} for k,e in E.items()},initial_D=D)
        snapshot('all partial-spine estimates')
        negative_exponential.fine=True
        for version in ('native','unit_speed_integral','polynomial_integral'):
            model=pay('reconstruct_actual_registered_and_signed_disk_columns_and_reference_anchors',
                lambda:SignedDiskPosition(q[-1],donor['registration_basis_labels'],donor['normal_disk_centers'],E,version))
            comp={1:Q(0),-1:Q(0)}
            for key in ('selected','independent'):
                r=next(r for r in donor[key] if r['time']==1.)
                for part in r['both_parities']['components']:
                    labels=part['material_labels'];weights=part['weights'];sign=part['parity']
                    if sign not in (-1,1) or min(weights)<0 or len(weights)!=len(labels):raise ValueError('wrong labelled probabilities')
                    x,y,e0,e1,bb=pay('rational_radial_roots_and_outward_initial_and_terminal_support_positions',
                        lambda:support_points(model,labels))
                    needed=F(D[version])*Q(3,10)+F(e0)+F(e1)
                    def register():
                        # The finite binary midpoints define an exact two-chirality Davenport comparison.
                        exact=matrix_lower(x,y,sign,weights,needed)
                        lo=0;hi=1000000
                        while hi-lo>1:
                            mid=(lo+hi)//2
                            if matrix_lower(x,y,sign,weights,Q(mid,10**6)):lo=mid
                            else:hi=mid
                        return exact,Q(lo,10**6)-F(e0)-F(e1)
                    strict,lower=pay('exact_centered_quaternion_comparison_with_actual_position_errors',register)
                    comp[sign]=max(comp[sign],lower)
                    rows.append(dict(position=version,support_from=key,parity=sign,labels=labels,weights=weights,
                               bounds=bb,full_initial_diameter_upper=D[version],
                               exact_comparison_threshold=str(needed),strict_above_three_tenths_D=bool(strict),
                               registered_component_lower=str(lower)))
                    snapshot('completed support on '+version)
            s=min(comp.values())
            direct=all(any(row['position']==version and row['parity']==sign and row['strict_above_three_tenths_D']
                           for row in rows) for sign in (-1,1))
            cases[version]=dict(initial_D_upper=D[version],component_lowers={str(k):str(v) for k,v in comp.items()},
                registered_lower=str(s),registered_ratio_lower=str(s/F(D[version])),
                either_support_proves_each_parity=direct,strict_lower_exceeds_2979_over_10000=s>Q(2979,10000))
            io(lambda:print('R938_TRUE_REGISTERED_INITIAL_DIAMETER',version,json.dumps(cases[version]),flush=True))
        snapshot('completed all two-chirality tests')
    except Exception as exc:
        snapshot('failed after actual saved computations',repr(exc));raise

if __name__=='__main__':main()
