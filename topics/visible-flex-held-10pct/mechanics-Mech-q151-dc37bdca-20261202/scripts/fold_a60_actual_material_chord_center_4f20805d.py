"""Continue the measured 60-degree fixed section in h and C with its one material chord."""
import argparse
from copy import copy
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import fold_a60_actual_M9_one_phase_section_4f20805d as section
import fold_source_native_angle_4f20805d as solver
from fold_source_blocks_4f20805d import shard

prior = section.prior
cp, fold, radial, require = prior.cp, section.fold, section.radial, section.require
signed = section.load_json
signature = prior.source.nested.signature


def actual_section(a, receipt, tmp):
    case = receipt['producer']
    record = receipt['state']
    names = dict(receipt['source_hashes'])
    names[record['member']] = record['npz_sha256']
    for row in receipt['signed_gradient_members'].values():
        names[row['member']] = row['sha256']
    root, proof = prior.fetch.fetch_members(a, case['producer'], list(names), tmp)
    require(proof['receipt_sha256'] == case['manifest_sha256'] and proof['members'] == names,
            'Different physical section producer, state or gradient')
    source = json.loads((root/'source.json').read_bytes())
    progress = json.loads((root/'progress.json').read_bytes())
    result = json.loads((root/'section_result.json').read_bytes())
    require(result['status'] == 'stationary_assessed' and result['inner_gate_pass_both']
            and result['state'] == progress and result['contract'] == source['contract'] == progress['contract']
            and progress['physical_coordinates'] == source['physical_coordinates']
            and progress['member'] == record['member'] and progress['npz_sha256'] == record['npz_sha256']
            and source['G3_inner_target'] == a.inner_target and not result['new_fold_thickness_solved'],
            'The starting field is not the signed relaxed section')
    with np.load(root/record['member'], allow_pickle=False) as f:
        x = f['x'].copy()
        jets = f['material_jets'].copy()
        archived_g = f['g'].copy()
    require(x.shape == (3721,) and radial.digest(x) == progress['x_sha256'] == record['x_sha256']
            and float(x[-1]) == record['chord_coordinate'] and x[-1] != 0., 'Changed relaxed chord coordinates')
    gradients = {}
    for label, item in receipt['signed_gradient_members'].items():
        with np.load(root/item['member'], allow_pickle=False) as f:
            require(int(f['done']) == {'G3':328, 'G5':556}[label], 'Incomplete original material sweep')
            g = f['gradient'].copy()
        require(g.shape == x.shape and radial.digest(g) == item['gradient_sha256'] == result[label]['physical_gradient_sha256']
                and result[label] == receipt[label] and result[label]['source_stationary'],
                'Changed original whole-space gradient or observation')
        gradients[label] = g
    require(np.array_equal(gradients['G3'], archived_g), 'Different state and G3 stored gradient')
    return x, jets, source, result, gradients


def original_frame(a, p, receipt, tmp):
    parent = signed(a.base, *p['fixed_section_request'])
    require(all(radial.sha(a.base/k) == v for k,v in parent['sources'].items()), 'Changed material dictionary operator')
    plan = signed(a.base, parent['virtual_work_plan'], parent['virtual_work_plan_sha256'])
    vwork = signed(a.base, parent['signed_virtual_work'], parent['signed_virtual_work_sha256'])
    a.fold_plan = signed(a.base, plan['fold_plan'], plan['fold_plan_sha256'])
    require(a.fold_plan['original_grid'] == [48,128,21,5] and a.fold_plan['seed_h_mm'] == .028
            and a.fold_plan['angle_deg'] == 60, 'Different control rings or normalization')
    xold, om, oe, go, H, manifest = prior.recover(a, plan, tmp)
    require(manifest == vwork['source_receipt_sha256'] and radial.digest(xold) == receipt['physical_parent']['x_sha256'],
            'Different signed original M9 dictionary parent')
    b = fold.FreeShell(a.cache, *a.fold_plan['original_grid'], .028, grid_dir=a.grid_dir/'native')
    k65 = fold.nested_shell(b,65)
    k65._geom = fold.Q151Geometry.from_cache(a.cache)
    m7,_ = prior.angular.build(k65,7)
    old,_ = prior.angular.build(m7,9)
    old._reference = H
    opts = SimpleNamespace(maxiter=0,stationarity=radial.GATE)
    native = fold.PathSolver(old,opts)
    offset, controls, _, _, _, oldlift, D, _ = native.control(60,True)
    raw = cp.grid_identity(old)
    old_witness = prior.source.evidence(old,xold,offset,controls,oe,om,raw,a.fold_plan)
    new, chart = prior.probe.extend(old,xold)
    saved_norm = vwork['material_jets']['raw_native_jet_norm']
    ratio = new.chord_norm/saved_norm
    require(abs(ratio-1.) <= 1e-12, 'Different chord normalization')
    if ratio != 1.:
        new.basis.extra[-1] *= ratio
        new.chord_norm = saved_norm
        new.gauge = new.pose_rows(new.registration_weights,new.grid.yr[0])
        new.observables = prior.angular.material_rows(new)
    direction, orth = prior.probe.orthogonal_direction(old,new,D,xold,go)
    require(direction is not None and orth['new_coordinate_identified'], 'Unresolved additional material direction')
    # Natural reference at 0.028 mm. Only the added column is formed.
    H0 = np.empty((new.size,new.size))
    H0[:-1,:-1] = H
    z = np.zeros(new.size)
    unit = z.copy()
    unit[-1] = 1.
    action = new.hessian_action(z)
    column = action(unit)
    H0[:,-1] = column
    H0[-1,:] = column
    probes = cp.reference_probes(new.size)
    check = [cp.max_relative(H0@v,action(v)) for v in probes.T]
    require(max(check) <= 2e-8, 'Restored natural block and physical chord border disagree with HVP')
    new._reference = H0
    A = np.zeros((new.size,D.shape[1]+1))
    A[:-1,:-1] = D
    A[:,-1] = direction
    L = np.vstack((oldlift,np.zeros((1,2))))
    Hv = action(direction)
    L -= np.outer(direction,Hv@L)/float(direction@Hv)
    off,rows = new.projected_equator(np.pi/3)
    require(A.shape == (3721,3713) and max(np.max(abs(rows@L-np.eye(2))),np.max(abs(new.gauge@L)),
            np.max(abs(rows@A)),np.max(abs(new.gauge@A))) < 1e-8, 'Fixed section or control lift changed')
    coordinates = signature(dict(native_grid=raw,extras=[radial.digest(u) for u in new.basis.extra],
                                 control=radial.digest(rows),gauge=radial.digest(new.gauge),raw_chord_norm=saved_norm))
    gx, jets, source, obs, gradients = actual_section(a,receipt,tmp)
    require(source['plan_sha256'] == p['fixed_section_request'][1] and source['raw_chord_norm'] == saved_norm,
            'Relaxed coordinates come from another dictionary')
    C,h = obs['fixed_C_mm'],obs['fixed_h_mm']
    diffs = [cp.max_relative(i,j) for i,j in zip(jets, cp.sampled_jets(new,gx),strict=True)]
    require(max(diffs)<=1e-9 and [h,C] == [om['h_mm'],om['C_mm']]
            and max(abs(off+rows@gx-[C,0.]))<1e-8 and max(abs(new.gauge@gx))<1e-8,
            'Signed relaxed physical field, gauge or material control did not replay')
    pair5 = signed(a.base,*parent['accepted_F15_G5_progress'])
    rules = {}
    axes = {}
    for order,meta in ((3,om),(5,pair5)):
        rule = radial.RadialRule(old._geom,order,128,16 if order==3 else 32)
        rules[order],axes[order] = prior.source.original.polynomial(rule,old._geom,meta['axes'])
        require(rules[order].meta == meta['axes'], 'Actual parent source rule was not reproduced')
    check_g = {}
    for label,g in gradients.items():
        r = float(L[:,0]@g)
        inf = float(np.max(abs(A.T@g)))
        require(inf<=a.inner_target and abs(r-obs[label]['C_reaction_N'])<=1e-9,
                'Archived section gradient, control lift or source residual changed')
        check_g[label] = dict(projected_inf=inf,force_N=r)
    info = dict(parent=receipt['producer'],state=receipt['state'],retained_coordinate_witness=old_witness,
                physical_coordinates_sha256=coordinates,saved_physical_coordinates_sha256=source['physical_coordinates'],
                same_physical_coordinate_bytes=coordinates==source['physical_coordinates'],six_jet_relative=diffs,
                old_section_reference_h_mm=.028,native_added_border_HVP_relative=check,
                raw_chord_norm=saved_norm,added_direction=orth,retained_3720_native_reference_reused=True,
                original_source_rules=axes,signed_actual_gradient_replay=check_g,original_deformed_block_reused=False)
    radial.save(a.out/'registered_chord_field.json',info)
    old._reference = None
    return dict(model=new,off=off,rows=rows,L=L,D=A,x=gx,h=h,C=C,raw=raw,rules=rules,
                coordinates=coordinates,obs=obs,gradients=gradients)


def checked_section(q,x,D,lift,guard):
    rec,dx,sens = fold.full_section(q,x,D,lift,guard)
    if radial.digest(x) == q.initial_field and q.shell.h == q.initial_h:
        label = 'G'+str(q.rule.meta['order'])
        mf = json.loads((q.fold_output/'states'/'blocks'/'full_section'/'index.json').read_bytes())
        require(mf['completed']==mf['total']=={'G3':328,'G5':556}[label], 'Incomplete initial source tangent')
        parts = mf['members']['force']
        g = np.empty_like(x)
        cursor = 0
        for part in parts:
            member = shard(q.fold_output/'states'/'blocks'/'full_section',part)
            require(radial.sha(member)==part['sha256'] and part['start']==cursor<part['stop']<=len(g),
                    'Changed full-source gradient shard')
            with np.load(member,allow_pickle=False) as data:
                g[cursor:part['stop']] = data['values']
            cursor = part['stop']
        original = q.initial_obs
        mapping = dict(energy_J='total_J',membrane_J='membrane_J',bending_J='bending_J',
            mid_abs='quadrature_mid_abs',exterior_abs='quadrature_exterior_abs',interior_abs='quadrature_interior_abs',
            min_area_ratio='min_area_ratio')
        differences = {k:abs(rec[k]-original[v]) for k,v in mapping.items()}
        gradient_error = float(np.max(abs(g-q.initial_gradient)))
        require(cursor==len(x) and all(differences[k]<=1e-18+1e-7*abs(original[v]) for k,v in mapping.items())
                and gradient_error<=1e-9+1e-7*np.max(abs(q.initial_gradient))
                and abs(rec['force_N']-original['C_reaction_N'])<=1e-9 and rec['projected_inf']<=1e-8,
                'New same-field linearization disagrees with the signed section')
        radial.save(q.fold_output/'initial_linearization.json',dict(observation=rec,actual_same_x=radial.digest(x),
            original_full_gradient_sha256=radial.digest(q.initial_gradient),new_gradient_max_abs_error=gradient_error,
            original_observables_abs_error=differences,original_section_resolved=True,
            new_fold_center_equations_solved=False))
    return rec,dx,sens


def stage(a,s,contract,operators,order,x,h,C):
    tag = 'G'+str(order)
    out = a.out/tag
    out.mkdir(exist_ok=True)
    pointer = out/'progress.json'
    model,off,rows,L,D = (s[k] for k in ('model','off','rows','L','D'))
    run_id = signature([contract,tag])
    def load():
        doc = json.loads(pointer.read_bytes())
        y,metadata,witness = cp.load_state(out/doc['checkpoint_file'],doc['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
        require(metadata['run_identity']==run_id and metadata['chord_center_contract']==contract
                and metadata['x_sha256']==doc['x_sha256'] and metadata['status']==doc['status']
                and metadata['axes']==s['rules'][order].meta and metadata['order']==order,
                'Wrong continuation state, integral or constraints')
        return y,metadata,doc,witness
    if pointer.is_file():
        x,m,doc,e = load()
        prior.source.evidence(model,x,off,rows,e,m,s['raw'],a.fold_plan)
        h,C = m['h_mm'],m['C_mm']
        if m['status']=='solved':
            fold.trusted_parent(m)
            return x,m,doc
        if (out/'physical_stop.json').is_file() or m['status'] not in (
                'assembling_source_section','assessed_source_section','pre_relaxing_source_section',
                'pre_relaxed_source_section','outer_iteration_budget'):
            return x,m,doc
    q = radial.SplitQuadrature(model,s['rules'][order],False)
    q.fold_output = out
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log = {},{},[],[]
    q.initial_field,q.initial_h = radial.digest(s['x']),s['h']
    q.initial_gradient,q.initial_obs = s['gradients'][tag],s['obs'][tag]
    q.fold_source_contract = dict(contract=contract,material_coordinates=s['coordinates'],native=s['raw'],
                                  D=radial.digest(D),lift=radial.digest(L[:,0]))
    meta = dict(schema=fold.SCHEMA,plan_sha256=a.plan_sha,source_sha256=operators,chord_center_contract=contract,
        run_identity=run_id,parent_section_x_sha256=q.initial_field,meaning='near-full branch in M9/F15 plus one material chord',
        native_grid=s['raw'],original_ring_q=model.grid.q[model.rings].tolist(),natural_C_mm=model.natural_C,
        solver_tolerances=dict(inner=a.inner_target,force=a.force_target_N,curvature=a.curvature_target),
        reference_seed_h_mm=.028,K=65,M=9,angle_deg=60,mode='fold',order=order,axes=q.rule.meta,
        fixed_section_D_sha256=radial.digest(D),one_mm_radial_lift_sha256=radial.digest(L[:,0]),
        initial_x_sha256=radial.digest(x),input_pre_projection_x_sha256=radial.digest(x),
        unchanged_control_preserved_exact_bytes=True)
    def prepare(args,plan):
        return model,q,off,rows,L,D,x,h,C,meta
    def relax(qc,z,B,guard,admissible,**kw):
        if radial.digest(z)==q.initial_field and qc.shell.h==q.initial_h:
            return z,None
        return solver.relax_section(qc,z,B,guard,admissible,**kw)
    child = copy(a)
    child.out = out
    try:
        prior.source.border.bound(solver.run,prepare=prepare,full_section=checked_section,relax_section=relax)(child,a.fold_plan)
    except ValueError as exc:
        if 'Requested section Newton budget exhausted' in str(exc):
            raise TimeoutError(str(exc)) from exc
        if 'Section descent failed' not in str(exc) and 'left the original parameter bounds' not in str(exc):
            raise
        radial.save(out/'physical_stop.json',dict(status='continuation_stopped',reason=str(exc)))
    finally:
        fold.save_block_manifest(out)
    y,m,doc,_ = load()
    if m['status']=='solved':
        fold.trusted_parent(m)
    return y,m,doc


def run(a,p,tmp):
    receipt = signed(a.base,*p['actual_section_receipt'])
    s = original_frame(a,p,receipt,tmp)
    operators = solver.source_id(a,a.fold_plan)
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Source operator changed')
    operators.update(p['operators'])
    contract = signature([a.plan_sha,operators,radial.sha(Path(__file__)),receipt['producer'],receipt['state']])
    prior.source.border.bound(prior.source.previous.restore,__file__=__file__)(a,contract,tmp)
    # The common restorer recovers both stage states and per-phase numeric blocks.
    if a.resume:
        run,att,case,*_ = a.resume.split('/')
        path = a.base/'results'/'runs'/run/('extension-'+att+'-'+case)/'run.json'
        old = json.loads(path.read_bytes())
        records = [tag+'/initial_linearization.json' for tag in ('G3','G5') if tag+'/initial_linearization.json' in old['outputs']]
        if records:
            import shutil
            root,_ = prior.fetch.fetch_members(a,a.resume,records,tmp)
            for record in records:
                dest = a.out/record
                dest.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(root/record,dest)
    radial.save(a.out/'continuation_identity.json',dict(contract=contract,registered_field=receipt['state'],
        producer=receipt['producer'],plan_sha256=a.plan_sha,source_sha256=operators))
    x,h,C = s['x'],s['h'],s['C']
    report = dict(contract=contract,actual_parent=receipt['state'],original_C_mm=C,original_h_mm=h,
        C_and_h_controls='C and h vary to find the reaction and Schur zeros; S stays zero',
        M=9,K=65,original_material_ring=[48,128],physical_coordinates=3721,fixed_section_directions=3713,
        true_added_phase_angles_deg=[55,60,65],fixed_all_phase_dictionary=False,
        both_center_equations_solved=False,new_side_brackets=False,source_angular_256_checked=False,centers={})
    for order in (3,5):
        x,m,doc = stage(a,s,contract,operators,order,x,h,C)
        tag = 'G'+str(order)
        h,C = m['h_mm'],m['C_mm']
        report['centers'][tag] = dict(status=m['status'],h_mm=h,C_mm=C,x_sha256=m['x_sha256'],
            observation=m.get('latest_observation'),checkpoint_file=tag+'/'+doc['checkpoint_file'],
            checkpoint_sha256=doc['checkpoint_sha256'],absolute_h_is_resolved=m['status']=='solved',
            physical_stop=(json.loads((a.out/tag/'physical_stop.json').read_bytes()) if (a.out/tag/'physical_stop.json').is_file() else None))
        radial.save(a.out/'rule_pair.json',report)
        if m['status']!='solved':
            return
    report['both_center_equations_solved'] = True
    report['radial_source_h_and_C'] = prior.source.compare(report['centers']['G3'],report['centers']['G5'],('h_mm','C_mm'))
    radial.save(a.out/'rule_pair.json',report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--minutes',type=float,default=267.)
    parser.add_argument('--resume')
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a = parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    p = signed(a.base,a.plan,a.plan_sha)
    a.deadline = time.monotonic()+a.minutes*60
    a.mode,a.angle = 'fold',60
    a.inner_target,a.force_target_N,a.curvature_target = 1e-8,1e-7,3e-6
    a.outer_steps,a.inner_steps,a.fast_inner_steps = 16,8,12
    require(np.isfinite(a.minutes) and a.minutes>0.,'Invalid time budget')
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,p,Path(tmp))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='recoverable_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',reason=str(exc),type=type(exc).__name__))
        raise


if __name__=='__main__':
    main()
