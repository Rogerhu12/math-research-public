"""Read complete G3/G5 tangents of two signed H060 K17 states and the two-harmonic zero-amplitude reaction."""
import argparse
import json
import shutil
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh,solve

import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as v1
from fold_source_blocks_4f20805d import external_blocks,save_block_manifest,shard
from fold_source_checkpoint_4f20805d import grid_identity
from fold_source_derivatives_4f20805d import full_section


CASES={
 'zero90':('15686457641','54c0317641857770acf1e2d74811d39bcb018627c44486abf906444dd0605f0c',
           '6d6d0b21fb53a7cbf04dfcdfe0727716e848ef25250a970401619a717fe65ce1',
           '5897f2714106025ea6de82ad641eca4da4d2c7146c4434e85df497be239dedd6',
           '1a290928d6451331132c3121158081f59a9df527784c87361b38f31baa9fa62f'),
 'well30':('15689563861','9907709c40531673f1ea9e513ae875f30cf7bf143d849fdf5eb546a972d59d47',
           '8b61f8cc99fdcda60d36917ef05fcb5e37a7db0ef301aaa49a4e1073ca393a78',
           '6f0dbb825daea0e1e91bab25eff8365d11087aad5a083269831248e499df28ea',
           'b9c74745aa040145057986c9d8623e6b77e3c225383881e40061b6ca2616bb8b')}
ANGLES=(0,30,45,60,90)
TOL=1e-7


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def source(a,case,tmp):
    aid,zipsha,receiptsha,docsha,fieldsha=CASES[case]
    prod='/'.join(('47016983500','1','radial-K17-H060-'+case,aid,zipsha))
    name='states/radial_equilibrium.npz'
    location,proof=spectrum.fetch_members(a,prod,['radial_equilibrium.json',name],tmp)
    rec=json.loads((location/'radial_equilibrium.json').read_bytes())
    check(proof['receipt_sha256']==receiptsha and proof['members']['radial_equilibrium.json']==docsha and
          proof['members'][name]==rec['checkpoint_sha256'] and rec['case']==case and rec['accepted_radial_correction'],
          'Wrong source-corrected equilibrium')
    with np.load(location/name,allow_pickle=False) as z:
        x=z['x'].copy()
        check(str(z['contract'])==rec['contract_sha256'] and x.shape==(576,) and np.isfinite(x).all() and
              v1.digest(x)==fieldsha==rec['corrected_x_sha256'],'Corrected coefficient payload or contract differs')
    a.case=case
    doc,row,_,origin,physical=v1.signed_source(a,tmp)
    check(rec['source']==origin and rec['provenance']['input_sha256']==physical['input_sha256'],
          'Original material controls, phase history or shell source differ')
    return doc,row,x,rec,proof


def accumulator(folder,index,name,shape):
    values=np.empty(shape,dtype=np.float64)
    flat=values.ravel()
    offset=0
    for part in index['members'][name]:
        p=shard(folder,part)
        check(v1.sha(p)==part['sha256'] and part['start']==offset and 0<part['stop']-offset<=len(flat)-offset,
              'Invalid completed source Hessian shard')
        with np.load(p,allow_pickle=False) as z:
            v=z['values']
            check(v.shape==(part['stop']-offset,) and v.dtype==flat.dtype and np.isfinite(v).all(),'Invalid numeric block')
            flat[offset:part['stop']]=v
        offset=part['stop']
    check(offset==len(flat),'Incomplete source Hessian accumulator')
    return values


def zero_reaction(shell,solver,x,D,H,g,positive):
    # Canonical q=(cos 2u,sin 2u) amplitudes, both in mm. D is the producer's
    # alpha=90 double-fixed tangent. All alpha share this same zero section.
    off,J,_,_,_,L,_,_=solver.control(0.,True)
    raw=L.T@g
    JW=J@solver.W
    lag=-np.linalg.solve(JW@JW.T,JW@(solver.W.T@g))
    check(np.max(abs(off+J@x))<1e-8 and np.max(abs(J@L-np.eye(2)))<1e-9 and
          np.max(abs(J@D))<1e-8 and np.max(abs(shell.gauge@L))<1e-8 and
          np.linalg.matrix_rank(JW)==2,'The two-dimensional material control plane differs')
    p=D.T@g
    zero=dict(canonical_C_S_mm=(off+J@x).tolist(),canonical_reaction_N=raw.tolist(),
              canonical_KKT_lagrange_multipliers_N=lag.tolist(),force_plus_multiplier_abs_N=np.abs(raw+lag).tolist(),
              free_registered_projected_inf=float(np.max(abs(solver.W.T@g))),
              free_registered_projected_l2=float(np.linalg.norm(solver.W.T@g)),
              section_is_positive=bool(positive),rays={})
    if np.linalg.norm(raw):
        direction=-L@(raw/np.linalg.norm(raw))
        zero['unrestricted_control_descent_N']=float(direction@g)
    HL=H@L
    A=D.T@H@D
    A=(A+A.T)/2
    corr=None
    eigen=eigh(A,eigvals_only=True)
    smallest_abs=float(np.min(np.abs(eigen)))
    zero['fixed_section_smallest_abs_eigenvalue']=smallest_abs
    zero['fixed_section_negative_modes']=int(np.count_nonzero(eigen < -TOL))
    zero['schur_interpretation']='unresolved_near_singular_section'
    if smallest_abs>max(TOL,np.finfo(float).eps*len(eigen)*max(abs(eigen))):
        B=D.T@HL
        corr=solve(A,B,assume_a='pos' if positive else 'sym')
        zero['schur_interpretation']='relaxed_minimum_section' if positive else 'stationary_section_not_verified_as_minimum'
        W=L-D@corr
        direct=L.T@HL-B.T@corr
        K=W.T@H@W
        zero.update(relaxed_force_N=(W.T@g).tolist(),relaxed_stiffness_N_per_mm=K.tolist(),
                    direct_schur_N_per_mm=direct.tolist(),relaxed_harmonic_jacobian=(J@W).tolist(),
                    projected_H_relaxation_residual=float(np.max(abs(D.T@(H@W)))),
                    fixed_section_condition=float(np.linalg.cond(A)))
    zero['schur_available']=corr is not None
    for deg in ANGLES:
        # Exact zeros for cardinal trigonometric values avoid artificial sign at 45 degrees.
        u=np.array([(1.,0.),(.5,np.sqrt(3.)/2),(0.,1.),(-.5,np.sqrt(3.)/2),(-1.,0.)])[ANGLES.index(deg)]
        direction=L@u
        force=float(u@raw)
        roundoff=(len(g)+3)*np.finfo(float).eps
        gamma=roundoff/(1-roundoff)
        rd=dict(direction_C_S=u.tolist(),raw_one_sided_derivative_N=force,
                fixed_lift_second_derivative_N_per_mm=float(direction@H@direction),
                force_dot_roundoff_estimate_N=float(gamma*((abs(L)@abs(u))@abs(g))))
        if corr is not None:
            # Bound the observed effect of the finite section residual without cancellation.
            sensitivity=corr@u
            rd.update(relaxed_one_sided_derivative_N=float(u@(W.T@g)),
                      finite_section_force_error_bound_N=float(np.linalg.norm(sensitivity)*np.linalg.norm(p)),
                      relaxed_ray_stiffness_N_per_mm=float(u@K@u),direct_ray_schur_N_per_mm=float(u@direct@u))
        zero['rays'][str(deg)]=rd
    return zero


def classify_rays(a,b):
    output={}
    for deg in map(str,ANGLES):
        l,r=a['rays'][deg],b['rays'][deg]
        if not (a['section_is_positive'] and b['section_is_positive'] and a['schur_available'] and b['schur_available']):
            output[deg]=dict(classification=('negative_feasible_fixed_section_mode' if
                min(a['fixed_section_negative_modes'],b['fixed_section_negative_modes'])>0 else
                'fixed_zero_section_nonpositive_or_unresolved'),
                G3_raw_one_sided_derivative_N=l['raw_one_sided_derivative_N'],
                G5_raw_one_sided_derivative_N=r['raw_one_sided_derivative_N'],
                G3_algebraic_schur_N_per_mm=l.get('relaxed_ray_stiffness_N_per_mm'),
                G5_algebraic_schur_N_per_mm=r.get('relaxed_ray_stiffness_N_per_mm'))
            continue
        f=[v[k] for v in (l,r) for k in ('raw_one_sided_derivative_N','relaxed_one_sided_derivative_N')]
        eps=max(abs(l['raw_one_sided_derivative_N']-r['raw_one_sided_derivative_N']),
                abs(l['relaxed_one_sided_derivative_N']-r['relaxed_one_sided_derivative_N']))
        observed=eps+max(v['finite_section_force_error_bound_N']+v['force_dot_roundoff_estimate_N'] for v in (l,r))
        ks=[v[k] for v in (l,r) for k in ('direct_ray_schur_N_per_mm','relaxed_ray_stiffness_N_per_mm')]
        if min(f)>observed:
            sign='positive_one_sided_first_variation_with_positive_fixed_section'
        elif max(f)<-observed:
            sign='feasible_decrease_along_positive_amplitude'
        else:
            sign='first_variation_unresolved_conditional_positive_curvature' if min(ks)>max(ks)-min(ks) else (
                'first_variation_unresolved_conditional_negative_curvature' if max(ks)<-(max(ks)-min(ks))
                else 'first_and_second_variation_unresolved')
        output[deg]=dict(classification=sign,G3_force_N=f[0],G5_force_N=f[2],force_observed_allowance_N=observed,
                         G3_stiffness_N_per_mm=l['relaxed_ray_stiffness_N_per_mm'],
                         G5_stiffness_N_per_mm=r['relaxed_ray_stiffness_N_per_mm'],
                         force_adjacent=diff(f[0],f[2]),stiffness_adjacent=diff(l['relaxed_ray_stiffness_N_per_mm'],
                                                                                r['relaxed_ray_stiffness_N_per_mm']))
    return output


def diff(lo,hi):
    gap=abs(lo-hi)
    return dict(absolute=gap,relative_to_abs_fine=gap/abs(hi) if hi else None,
                passes_2pct=bool(gap<=.02*abs(hi)) if hi else None)


def run_stage(a,shell,solver,row,x,parent,proof,case,order,rule,prior):
    name=f'{case}-G{order}'
    out=a.out/name
    out.mkdir(exist_ok=True)
    target=out/'spectrum.json'
    fixed=case=='zero90'
    off,J,_,_,_,lift,D,radial_norm=solver.control(row['degree'],fixed)
    axis=lift[:,0]
    C,S=(off+J@x).tolist()
    check(D.shape==(576,568 if fixed else 569) and abs(S)<1e-8 and
          (abs(C)<1e-8 if fixed else C>0) and max(abs(shell.gauge@x))<1e-8,
          'Wrong signed physical tangent or control')
    file_names=(Path(__file__).name,'fold_source_blocks_4f20805d.py','fold_source_derivatives_4f20805d.py',
                'amplitude_radial_finish_4f20805d.py','amplitude_radial_equilibrium_4f20805d.py',
                'koiter_block_tangent_kernel_4f20805d.py','free_shell_4f20805d.py','q151_ritz.py',
                'amplitude_source_section_4f20805d.py','fold_source_checkpoint_4f20805d.py')
    identity=dict(case=case,x_sha256=v1.digest(x),producer_document_sha256=proof['members']['radial_equilibrium.json'],
                  axes=rule.meta,physical=parent['provenance']['input_sha256'],native_grid=a.native_grid,
                  D_sha256=v1.digest(D),lift_sha256=v1.digest(axis),
                  source={n:v1.sha(Path(__file__).with_name(n)) for n in file_names})
    import hashlib
    sig=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()
    def old_member(rel):
        path=prior[0]/name/rel
        check(v1.sha(path)==prior[1][name+'/'+rel]['sha256'],'Previous stage member changed')
        return path
    if prior and name+'/spectrum.json' in prior[1]:
        rec=json.loads(old_member('spectrum.json').read_bytes())
        if rec.get('complete'):
            check(rec['physical_contract']==sig and rec['x_sha256']==v1.digest(x) and rec['rule_order']==order,
                  'Different completed stage')
            if rec.get('lowest_mode_file'):
                mode=old_member(rec['lowest_mode_file'])
                check(v1.sha(mode)==rec['lowest_mode_npz_sha256'],'Stored lowest physical mode differs')
                (out/'states').mkdir(exist_ok=True)
                shutil.copy2(mode,out/rec['lowest_mode_file'])
            shutil.copy2(old_member('spectrum.json'),target)
            return rec
    if target.is_file():
        existing=json.loads(target.read_bytes())
        check(existing['physical_contract']==sig,'Output path belongs to another physical state')
        if existing.get('complete'):
            if existing.get('lowest_mode_file'):
                check(v1.sha(out/existing['lowest_mode_file'])==existing['lowest_mode_npz_sha256'],'Low mode file differs')
            return existing
    bank=None
    if prior and name+'/source_block_receipts.json' in prior[1]:
        bank=old_member('source_block_receipts.json')
    q=v1.SplitQuadrature(shell,rule,False)
    q.fold_output=out
    q.fold_external=external_blocks(bank,v1.sha(bank) if bank else None)
    q.fold_coverage={}
    q.fold_skipped_indices=[]
    q.fold_cost_log=[]
    q.fold_source_contract=identity
    rec=dict(schema='q151-two-returned-K17-complete-tangent-v1',case=case,rule_order=order,
             physical_contract=sig,producer=proof,operator_source_sha256=identity['source'],
             x_sha256=v1.digest(x),corrected_npz_sha256=parent['checkpoint_sha256'],
             C_mm=C,S_mm=S,inequality_active=False if not fixed else None,complete=False,
             tangent_dimension=D.shape[1],dof_before_gauge=576,rule=rule.meta)
    v1.save(target,rec)
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Partial block bank saved')
    try:
        assembled,_,_=full_section(q,x,D,axis,guard)
    except TimeoutError:
        save_block_manifest(out)
        rec.update(status='partial_time_budget',source_blocks=q.fold_coverage)
        v1.save(target,rec)
        return rec
    folder=out/'states/blocks/full_section'
    idx=json.loads((folder/'index.json').read_bytes())
    check(idx['completed']==idx['total']==assembled['source_blocks'] and
          v1.sha(folder/'index.json')==q.fold_coverage['full_section']['index_sha256'],'Assembly coverage differs')
    H=accumulator(folder,idx,'H',(576,576))
    g=accumulator(folder,idx,'force',(576,))
    H=(H+H.T)/2
    A=D.T@H@D
    A=(A+A.T)/2
    R=D.T@shell.reference_stiffness()@D
    R=(R+R.T)/2
    ref=eigh(R,eigvals_only=True)
    check(ref[0]>0,'Reference tangent is not a positive metric')
    vals,V=eigh(A,R)
    rz=V[:,0]
    residual=float(np.linalg.norm(A@rz-vals[0]*(R@rz))/max(1.,np.linalg.norm(A@rz)))
    act=v1.assess(shell,solver,row,x,g)
    original=parent['coarse' if order==3 else 'fine']
    check(act['constraint_pose_pass'] and act['stationarity_pass'] and
          abs(assembled['energy_J']-original['total_J'])<1e-8*abs(original['total_J'])+1e-12,
          'Independent tangent pass lost its verified material energy, constraints or stationarity')
    rec.update(status='assembled',complete=True,source_blocks=q.fold_coverage,observed_phase_times=q.fold_cost_log,
      assembly_validation={k:assembled[k] for k in ('all_fixed_coefficients','source_blocks','skew_relative',
         'analytic_scalar_probe_relative_max','centered_energy_gradient_relative','fixed_section_lambda_min',
         'fixed_section_lambda_max','fixed_section_minimum_resolved','negative','near_zero','min_area_ratio')},
      lowest_specific_test=assembled.get('lowest_specific_test'),stationarity=act,
      difference_from_original_blind_energy_J=float(assembled['energy_J']-original['total_J']),
      difference_from_original_projected_inf=float(act['projected_inf']-original['projected_inf']),
      generalized=dict(n=len(vals),lambda_min=float(vals[0]),lambda_max=float(vals[-1]),
         negative=int(np.sum(vals< -TOL)),near_zero=int(np.sum(abs(vals)<=TOL)),
         eigenvalues_sha256=v1.digest(vals),lowest_ten=vals[:10].tolist(),lowest_eigenpair_residual=residual,
         reference_min=float(ref[0]),reference_max=float(ref[-1]),all_modes_assembled=True),
      fixed_section_classification=('positive_on_full_tangent' if assembled['fixed_section_minimum_resolved'] and
          vals[0]>TOL and residual<=TOL else 'negative_direction' if assembled['negative'] and vals[0]<-TOL and
          residual<=TOL else 'near_zero_or_numerically_unresolved'),
      physical_force_sha256=v1.digest(g),physical_symmetric_H_sha256=v1.digest(H))
    if fixed:
        z=zero_reaction(shell,solver,x,D,H,g,rec['fixed_section_classification']=='positive_on_full_tangent')
        z['original_C90_force_N']=act['C_reaction_N']
        z['canonical_90_minus_original_force_N']=z['rays']['90']['raw_one_sided_derivative_N']-act['C_reaction_N']
        z['free_registered_stationarity_gate']=v1.GATE
        z['free_registered_stationarity_pass']=z['free_registered_projected_inf']<=v1.GATE
        rec['zero_harmonics']=z
    else:
        # control(False) explicitly aligns D[:,0] with the free amplitude direction.
        dC=D[:,0]/radial_norm
        rec['well_phase_only']=dict(estimated_dU_dC_at_fixed_other_tangent_coordinates_N=float(dC@g),
            lift_measured_C_derivative=float(J[0]@dC),lift_measured_S_derivative=float(J[1]@dC),
            fixed_S_force_N=float(axis@g),KKT_fixed_S_multiplier_N=float(-axis@g),
            implied_torque_Nm=float(2*C*(axis@g)/1000),original_reported_torque_Nm=original['torque_Nm'],
            entire_interior_phase_tangent_dimension=569,lower_bound_inactive=True,
            no_prescribed_amplitude=True)
    if rec['fixed_section_classification']!='positive_on_full_tangent':
        mode=out/'states'/'lowest_mode.npz'
        np.savez_compressed(mode,physical_dx=D@rz,eigenvalues=vals,x_sha256=v1.digest(x),
                            constrained_coordinates_sha256=v1.digest(D),classification=rec['fixed_section_classification'])
        rec.update(lowest_mode_file='states/lowest_mode.npz',lowest_mode_npz_sha256=v1.sha(mode))
    rec['completed_integral_restart_shards_retained']=False
    v1.save(target,rec)
    # Completed only. Large integral shards are restart scratch; all source fields and spectra
    # are identified in the committed small result. Preserve every incomplete bank.
    shutil.rmtree(out/'states'/'blocks')
    (out/'source_block_receipts.json').unlink(missing_ok=True)
    return rec


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for field in ('cache','grid-dir','out'):
        p.add_argument('--'+field,type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path,help='Original signed h=.6 producer archive')
    p.add_argument('--resume',help='Previous spectrum run/attempt/case/artifact/SHA')
    p.add_argument('--minutes',type=float,default=250.)
    a=p.parse_args()
    check(np.isfinite(a.minutes) and a.minutes>0,'Invalid time limit')
    a.deadline=time.monotonic()+a.minutes*60
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    stages={}
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
        tmp=Path(scratch)
        prior=None
        if a.resume:
            folder,proof=spectrum.fetch_members(a,a.resume,[],tmp)
            run,attempt,case,num,_=a.resume.split('/')
            receipt=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
            check(receipt['script_sha256']==v1.sha(Path(__file__)),'Previous partial used different numerical source')
            prior=(folder/num,receipt['outputs'])
        sources={case:source(a,case,tmp) for case in CASES}
        doc=sources['zero90'][0]
        physical=(doc['C0_mm'],doc['h_mm'],doc['scale'],doc['raw_angles_deg'])
        wdoc=sources['well30'][0]
        check(physical==(wdoc['C0_mm'],wdoc['h_mm'],wdoc['scale'],wdoc['raw_angles_deg']),
              'Different body-frame normalizations')
        shell=v1.FreeShell(a.cache,48,128,17,5,.6,angles=doc['raw_angles_deg'],scale=1.,grid_dir=a.grid_dir)
        shell._geom=v1.Q151Geometry.from_cache(a.cache)
        a.native_grid=grid_identity(shell)
        solver=v1.PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=v1.GATE))
        rules=[v1.RadialRule(shell._geom,*spec) for spec in v1.RULES]
        for case,(_,row,x,old,proof) in sources.items():
            check(old['rules']==[q.meta for q in rules] and shell.grid.q[shell.rings].tolist()==old['transfer']['original_ring_q'],
                  'Independent source rules or original material rings differ')
            for rule in rules:
                order=rule.meta['order']
                label=f'{case}-G{order}'
                try:
                    item=run_stage(a,shell,solver,row,x,old,proof,case,order,rule,prior)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    item=dict(complete=False,status='assembly_or_physical_input_failed',exception=type(exc).__name__,message=str(exc))
                    v1.save(a.out/label/'stage_error.json',item)
                stages[label]=item
                v1.save(a.out/'twostate_progress.json',dict(completed=[k for k,v in stages.items() if v.get('complete')],
                    latest_stage=label,latest_status=item['status'],equilibrium_solves=0))
                if item['status']=='partial_time_budget':
                    return
        check(all(v['complete'] for v in stages.values()),'Inspect the independent stage errors; unsolved stages remain open')
        comparisons={}
        for case in CASES:
            l,r=stages[case+'-G3'],stages[case+'-G5']
            comparisons[case]={k:diff(l['generalized'][k],r['generalized'][k]) for k in ('lambda_min','lambda_max')}
            comparisons[case]['complete_classification_G3_G5']=[l['fixed_section_classification'],r['fixed_section_classification']]
        zero=[stages['zero90-G'+str(i)]['zero_harmonics'] for i in (3,5)]
        result=dict(schema='q151-two-returned-K17-G3-G5-summary-v1',complete=True,equilibrium_solves=0,
          quadrature_spectrum_comparisons=comparisons,zero_ray_classifications=classify_rays(*zero),
          zero_unrestricted_registration_stationarity_G3_G5=[v['free_registered_stationarity_pass'] for v in zero],
          stage_files={k:dict(path=k+'/spectrum.json',sha256=v1.sha(a.out/k/'spectrum.json')) for k in stages},
          scope='All spectral statements refer to K17/M5. A zero-amplitude ray uses its feasible positive half-axis; '
                'a small first derivative leaves any curvature-based conclusion conditional. An unrestricted nonstationary '
                'state is reported by its residual and available descent direction. Trial-space qualification remains separate.')
        v1.save(a.out/'two_state_spectrum_summary.json',result)


if __name__=='__main__':
    main()
