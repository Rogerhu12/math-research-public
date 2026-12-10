"""Read five stored coupled models. No shell, contact, pose solve or trial evaluation."""
import argparse
import ast
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import traceback
from zipfile import ZipFile

import numpy as np
import scipy
from scipy import linalg

import read_H080_sync657_saved_positive32_with_verified_reduction_replay_4f20805d as reader

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-sync657-622-model-and-original-W-scale-v1'
OUT = 'H080_sync657_actual_622_saved_models_and_same_ray_comparison.json'
CASE = 'inspect-H080-sync657-saved-652-models-and-W-step-scale'
producer = reader.producer
check, raw, signed = producer.check, reader.raw, producer.signed


def norm(a):
    return float(np.linalg.norm(a))


def peak(a):
    return float(np.max(np.abs(a)))


def group(j):
    return next(label for n, label in ((620,'original620'), (632,'phase12'),
                (650,'added18'), (652,'two_travels')) if j < n)


def matrix_size(a):
    diag = np.diag(a)
    k = int(np.argmax(abs(diag)))
    return dict(shape=list(a.shape), raw=raw(a), maximum_absolute_entry=peak(a),
                maximum_row_sum=float(np.max(np.sum(abs(a), axis=1))),
                minimum_diagonal=float(np.min(diag)), maximum_diagonal=float(np.max(diag)),
                peak_diagonal_index_zero_based=k, peak_diagonal_group=group(k),
                antisymmetry_max=peak(a-a.T))


def column_groups(W):
    result = {}
    for start, stop in ((0,620), (620,632), (632,650)):
        w = W[:,start:stop]
        lengths = np.linalg.norm(w, axis=0)
        result[group(start)] = dict(columns_half_open=[start,stop], frobenius=norm(w),
            peak_column=start+int(np.argmax(lengths)), minimum_column_norm=float(min(lengths)),
            maximum_column_norm=float(max(lengths)), max_absolute_entry=peak(w))
    return result


def read_direction(source):
    # Exactly the signed function, isolated from the physical module imports.
    tree = ast.parse(signed(source), filename=source[0])
    nodes = [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='direction']
    check(len(nodes)==1 and not nodes[0].decorator_list,'Different original direction entry')
    return compile(ast.Module(body=nodes,type_ignores=[]),source[0]+'::direction','exec')


def original_replay(code,H,g,radius,stored,shift):
    # Record calls only. A different LAPACK branch/output is an observation,
    # never an overwrite of the original shift or saved direction.
    scale = max(1.,peak(np.diag(H)))
    penalty = 1.e-9*scale
    sizes, minima = [], []

    def solve(*args,**kwargs):
        v = linalg.cho_solve(*args,**kwargs)
        sizes.append(norm(v))
        return v

    def lower(*args,**kwargs):
        v = linalg.eigh(*args,**kwargs)
        minima.append(float(v[0]))
        return v

    scope = dict(np=np, check=check, cho_factor=linalg.cho_factor, cho_solve=solve, eigh=lower)
    exec(code,scope)
    response = dict(diagonal_scale=scale, shift_floor_if_indefinite=penalty,
                    full_spectrum_evaluated=False, saved_shift=float(shift))
    try:
        step,used = scope['direction'](H.copy(),g.copy(),radius)
    except (ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
        return dict(response, available=False, error_type=type(error).__name__,
                    error=str(error), lowest_requested=minima, solve_norms=sizes)
    zero = 0. if not minima else max(penalty,-minima[0]+penalty)
    return dict(response, available=True, initial_cholesky_succeeded=not minima,
                minimum_eigenvalue_only_if_initial_cholesky_failed=(minima[0] if minima else None),
                initial_shift=zero, norm_before_radius_branch=sizes[0],
                radius_branch_used=len(sizes)>1, solve_count=len(sizes),
                final_shift=float(used), radius_extra_shift=float(used)-zero,
                shift_difference_vs_saved=float(used)-shift, norm=norm(step),
                raw=raw(step), raw_matches_saved=raw(step)==raw(stored),
                delta_difference_norm=norm(step-stored))


def displacement(step,W,rows,x,d):
    # Exactly the linear part of LoadedControl.trial at alpha=1.
    # W maps to coefficients of physical Ritz fields, not sampled displacements.
    dx = W @ step[:650]
    dd = step[650:]
    nx,nd = x+dx,d+dd
    parts = {}
    for left,right in ((0,620),(620,632),(632,650)):
        parts[group(left)] = dict(allowed_norm=norm(step[left:right]),
                                  W_contribution_norm=norm(W[:,left:right] @ step[left:right]))
    return dict(allowed_shell_norm=norm(step[:650]), allowed_norm_652=norm(step),
                W_step_norm_657=norm(dx), W_step_inf=peak(dx), W_step_raw=raw(dx),
                shell_coefficient_amplification=(norm(dx)/norm(step[:650]) if norm(step[:650]) else None),
                W_step_rows_627_12_18=[norm(dx[:627]),norm(dx[627:639]),norm(dx[639:])],
                finger_travel_change_mm=dd.tolist(), travel_norm_mm=norm(dd),
                effective_W_step_after_x_addition=norm(nx-x), effective_travel_mm=(nd-d).tolist(),
                changed_x_count=int(np.count_nonzero(x!=nx)), changed_d_count=int(np.count_nonzero(d!=nd)),
                normalized_A_step_inf=peak(rows @ dx), normalized_A_after_linear_step_inf=peak(rows @ nx),
                grouped_allowed_columns=parts)


def algebra(v,H,g,radius):
    n = norm(v); sl = float(v@g); cv = float(v@(H@v))
    return dict(norm_over_radius=n/radius, slope_Nmm=sl, curvature_Nmm=cv,
                slope_abs_terms_Nmm=float(abs(v)@abs(g)),
                curvature_abs_terms_Nmm=float(abs(v)@(abs(H)@abs(v))),
                directional_rayleigh=cv/(n*n), predicted_decrease_Nmm=-sl-.5*cv)


def inputs(bank,core,doc,restore):
    root = core.FOLDER
    mark = json.loads(bank.get(restore['origin'][0],restore['origin']))
    check(mark['entry']==doc['producer'] and mark['request']==doc['physical_plan'] and
          mark['primary_order']==32 and mark['natural_reference'] is None,
          'Different saved physical producer')
    frame = bank.document(root+'/actual_physical_frame.json')
    fm,fa = reader.named_arrays(bank.relative(root,frame['source']))
    W,A = fa['W'],fa['A']
    controls = doc['actual_physical_inputs']
    check(W.shape==(657,650) and A.shape==(7,657) and A.dtype==W.dtype==np.float64 and
          raw(W)==controls['original_W_raw']==fm['owner']['original_W'] and
          raw(A)==controls['actual_A_raw'] and frame['original_W_raw_verified'] and
          frame['natural_reference'] is None and frame['operator']==fm['owner']['operator'] and
          frame['reference_inputs']==controls['physical_definition'] and
          frame['physical_model']['frame']==dict(W=raw(W),A=raw(A),H0=None),
          'Different saved W or measured constraint rows')
    seed = doc['seed']
    sm,s = reader.named_arrays(bank.relative(root,seed['matrix']))
    base = seed['original_base']['arrays']['H']
    with np.load(BytesIO(bank.get(base[0],base)),allow_pickle=False) as archive:
        candidates = [archive[name].copy() for name in archive.files if name != 'metadata']
    matches = [a for a in candidates if a.shape==(650,650) and a.dtype==np.float64 and raw(a)==base[3]]
    check(len(matches)==1 and np.isfinite(matches[0]).all(), 'Different registered original base H')
    unupdated = matches[0]
    check(s['H'].shape==(650,650) and s['H'].dtype==np.float64 and
          sm['owner']['secants_used_once']==48 and sm['owner']['old_total_pairs_used']==0 and
          sm['owner']['proposal']==seed['original_base'] and not sm['owner']['natural_reference'],
          'Different original 48-update approximate shell model')
    rows = A/np.linalg.norm(A,axis=1)[:,None]
    summary = dict(source=frame['source'], W=raw(W), A=raw(A), natural_reference=None,
                   W_columns=column_groups(W), normalized_AW_inf=peak(rows @ W),
                   original_base_reference=base, original_base=matrix_size(unupdated),
                   after_48_shell_source=seed['matrix'], after_48_shell=matrix_size(s['H']))
    return frame, W, rows, (s['H']+s['H'].T)*.5, summary


def inspect_row(item,bank,core,doc,frame,W,rows,donated,code,ray):
    i = item['i']
    check(item['source'][0]==core.FOLDER+'/surface_search/'+str(i)+'/direction.npz',
          'Different saved direction path')
    meta,arr = reader.named_arrays(bank.get(item['source'][0],item['source']))
    model = meta['positive32_coupled_model']
    check(meta==item['original'] and model==item['model'] and meta['i']==i and
          meta['plan']==doc['physical_plan'][1] and meta['operator']==frame['operator'] and
          model['epoch']['physical_frame']==dict(A=doc['actual_physical_inputs']['actual_A_raw'],
                W=raw(W),H0=None) and model['epoch']['plan']==doc['physical_plan'] and
          model['original_seed']==doc['seed'] and model['exact_current_hessian'] is False and
          model['shift']==meta['shift'] and model['radius']==meta['radius'] and
          (i!=52 or [meta['x'],meta['d']]==doc['current_point']),
          'Different 622 verified direction/owner')
    x,d,g,v = (arr[k] for k in ('x','d','g','delta'))
    mm,ma = reader.named_arrays(bank.relative(core.FOLDER,model['matrix']))
    owner = {k:meta[k] for k in ('i','plan','endpoint','operator','x','d','g','radius','potential_Nmm')}
    H = ma['matrix']
    check(mm['owner']['owner']==owner and mm['owner']['epoch']==model['epoch'] and
          mm['owner']['original_seed']==doc['seed'] and mm['owner']['source_order']==32 and
          mm['owner']['shift_method']==core.DIRECTION and
          H.shape==(652,652) and g.shape==v.shape==(652,) and x.shape==(657,) and d.shape==(2,) and
          all(y.dtype==np.float64 for y in (H,g,v,x,d)) and raw(H)==model['matrix_sha256'] and
          raw(g)==raw(ma['g'])==model['g']==meta['g'] and raw(v)==raw(ma['delta'])==model['delta'] and
          raw(x)==meta['x'] and raw(d)==meta['d'], 'Different original H, g or direction arrays')
    shift,radius = model['shift'],model['radius']
    sym = (H+H.T)*.5
    limit = max(1.,peak(np.diag(sym)))
    j = int(np.argmax(abs(np.diag(sym))))
    moved, choice = ray.proposal(H,g,v,shift,radius)
    back = choice['inverse_multiplier']*moved
    h_norm_g = float(g@(sym@g))
    residual = sym@v+shift*v+g
    peak_column_amplification = norm(W[:,j]) if j<650 else None
    report = dict(i=i,source=item['source'],matrix=model['matrix'],matrix_size=matrix_size(H),
            point=[meta['x'],meta['d']],radius=radius,gradient_raw=raw(g),gradient_norm=norm(g),
            gradient_inf=peak(g),gradient_group_norms_620_12_18_2=[norm(g[:620]),norm(g[620:632]),
                norm(g[632:650]),norm(g[650:])],
            gradient_rayleigh=h_norm_g/float(g@g), peak_diagonal_W_column_norm=peak_column_amplification,
            shift_over_diagonal_floor=shift/(1.e-9*limit),
            saved_shift_fraction_in_negative_slope=shift*model['norm']**2/(-model['slope_Nmm']),
            shifted_residual_norm=norm(residual), shifted_residual_over_gradient=norm(residual)/norm(g),
            saved=dict(norm=model['norm'],slope_Nmm=model['slope_Nmm'],curvature_Nmm=model['curvature_Nmm'],
                       shift=shift,delta=model['delta']),
            saved_step=algebra(v,H,g,radius), saved_motion=displacement(v,W,rows,x,d),
            replay_2bc=original_replay(code,H,g,radius,v,shift),
            counterfactual=choice, proposed_step=algebra(moved,H,g,radius),
            proposed_motion=displacement(moved,W,rows,x,d),
            inverse_multiplier_roundtrip=dict(same_raw=raw(back)==raw(v),difference_norm=norm(back-v),
                coefficient_difference=norm(W@back[:650]-W@v[:650])))
    if i==48:
        # 6cc2 added the symmetrized donor only to this upper-left block.
        # Subtraction is a rounded difference, not recovery of contact inputs.
        remainder = H.copy()
        remainder[:650,:650] -= donated
        report['coupled_minus_symmetrized_48_pair_shell'] = matrix_size(remainder)
        report['remainder_is_computed_difference_not_original_contact_raw'] = True
    return report


def run(a):
    request = [a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p = json.loads(signed(request))
    check(p['schema']==SCHEMA and p['case']==os.environ['CASE']==CASE and
          p['entry']==[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()] and
          p['reader']==reader.actual() and p['physical']==producer.actual() and
          p['core']==producer.CORE, 'Different algebra reader or signed source')
    core = producer.module(p['core'])
    ray = producer.module(p['proposal'])
    check(core.DIRECTION==ray.DIRECTION==p['direction'], 'Different underlying shift algorithm')
    code = read_direction(p['direction'])
    doc = json.loads(signed(p['readback']))
    restore = json.loads(signed(p['restore']))
    q = json.loads(signed(p['reader_plan']))
    binding = restore['execution_binding']
    arc = p['archive']
    check(doc['entry']==q['entry']==p['reader'] and doc['request']==p['reader_plan'] and
          doc['producer']==restore['entry']==q['producer']==p['physical'] and
          doc['physical_plan']==q['physical_plan']==restore['plan']==p['physical_plan'] and
          doc['read_complete'] and doc['accepted_count']==restore['accepted_count']==52 and
          doc['current_point']==restore['current_point'] and doc['original_member_count']==740 and
          doc['primary_source']=='g5t512_rect32' and doc['adjacent_source']=='g5t512_rect16' and
          doc['natural_reference'] is None and doc['original_W_retained'] is True and
          doc['execution']==q['expected_execution']==[arc[k] for k in ('run_id','job_id','source_commit')] and
          doc['archive']==q['archive']==restore['archive']==binding['archive']==arc and
          q['original_step_conclusions']==binding['original_step_conclusions'] and
          q['transport']==reader.TRANSPORT and
          restore['readback']==[Path(p['readback'][0]).name,len(signed(p['readback'])),p['readback'][1]],
          'Different 598-to-622 source identity')
    page = signed(p['directions'])
    check(doc['direction_pages']==[[Path(p['directions'][0]).name,len(page),p['directions'][1]]],
          'Different actual direction page')
    items = json.loads(page)['members']
    check([r['i'] for r in items]==[48,49,50,51,52], 'Different saved search points')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(not a.grid_dir.resolve().is_relative_to(a.out.resolve()),'Input archive inside output')
    path = a.grid_dir/'actual_598_saved_models.zip'
    executed = producer.module(reader.TRANSPORT).original_download(binding,path)
    check(path.stat().st_size==arc['archive_bytes'] and sha256(path.read_bytes()).hexdigest()==arc['archive_sha256'],
          'Different complete 598 archive')
    with ZipFile(path) as z:
        bank = reader.Archive(z)
        frame,W,rows,donated,observed = inputs(bank,core,doc,restore)
        results = [inspect_row(item,bank,core,doc,frame,W,rows,donated,code,ray) for item in items]
    report = dict(schema=SCHEMA, request=request, signed_sources=p, source_job=executed,
        execution=producer.execution(), runtime=dict(numpy=np.__version__,scipy=scipy.__version__),
        current_point=doc['current_point'], original_count=48, inherited_accepted_count=52,
        original_data=observed, directions=results,
        interpretation=['2bc replay reports this machine; saved shift and step remain authoritative.',
            'W maps 650 shell entries to 657 basis coefficients, not pointwise displacements.',
            'The two appended coordinates are compliant finger travels in mm.',
            'Model-only comparison; no suggested length is a measured trial or a new acceptance.',
            'Normalized A is the separately measured control; the original natural H0 remains unavailable.'],
        new_material_tiles=0, new_contact_evaluations=0, new_iterations=0,
        committed_direction_changed=False, numerical_work_cursor_changed=False,
        physical_job_bound_to_candidate=False, new_gate=False)
    core.save(a.out/OUT,report)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    try:
        run(args)
    except Exception as error:
        body = dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-4800:])
        (args.out/'H080_sync657_622_model_algebra_stop.json').write_text(
            json.dumps(body,sort_keys=True,allow_nan=False)+'\n',encoding='utf-8')
        raise
