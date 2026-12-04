"""Read the complementary material azimuths of signed L3 fields at their original thickness and constraints."""
import argparse
from copy import copy
import csv
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace

import numpy as np

import amplitude_fixed_path_angular_source_4f20805d as angles
import amplitude_outer_actual_L2_to_L3_three_anchors_4f20805d as anchors
from fold_source_checkpoint_4f20805d import reference_probes
from amplitude_actual_deformed_section_4f20805d import atomic_npz
from q151_ritz import E, NU


original, paths, radial, nested = anchors.original, anchors.paths, anchors.radial, anchors.nested
require, signed = anchors.require, original.geom.load_signed


def geometry(a, p, source, measured):
    physics = signed(a.base, *p['physical_plan'])
    require(all(radial.sha(a.base/k) == v for k, v in physics['sources'].items()), 'Original source code differs')
    matrix_plan = signed(a.base, *physics['matrix_request'])
    seed_plan = signed(a.base, matrix_plan['original_anchor_plan'], matrix_plan['original_anchor_plan_sha256'])
    broad = signed(a.base, *physics['broad_support_request'])
    _, _, lower, basis = original.geom.hierarchy(a, seed_plan)
    model, structure = original.local.broad.build(lower, np.asarray(broad['target_source_q']))
    old = source['explicit_L3_structure']['structure']
    keys = ('old_and_new_material_ring_q', 'source_knot_indices', 'positive_actual_knots',
            'retained_meridional_columns', 'added_meridional_columns', 'retained_physical_coordinates',
            'added_physical_coordinates', 'new_dimension', 'physical_parent_index_sha256')
    require(all(structure[k] == old[k] for k in keys) and len(model.parent_indices) == 2985
            and model.size == 3447 and model.scale == source['source_scale']
            and source['material_size'] == p['size'] and model.grid.q[model.rings].tolist() == source['material_ring_q'],
            'Different shell or physical column embedding')
    rules = []
    for spec, expected in zip(radial.RULES, source['rule'], strict=True):
        trial = radial.RadialRule(model._geom, *spec)
        rule, _ = angles.polynomial(trial, model._geom, expected)
        require(rule.meta == expected, 'Original material coordinates changed')
        rules.append(rule)
    numeric, _ = paths.axes(lower, basis, rules)
    require(measured['extended']['source_rule'] == rules[0].meta, 'Natural matrix uses another source rule')
    return model, rules, numeric[0] == measured['prior']['current_numerical_axes'][0]


def gather(a, p, tmp):
    producer = p['producer']
    run, attempt, case, _, _ = producer.split('/')
    folder = a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'
    manifest = signed(folder, 'run.json', p['manifest_sha256'])
    require(int(manifest['run_id']) == int(run) and manifest['case'] == case and manifest['source_sha'] == p['revision']
            and manifest['script_sha256'] == radial.sha(Path(anchors.__file__)) and manifest['solver_step'] == 'success',
            'Wrong physical producer')
    members = manifest['outputs']

    def read(name):
        return signed(folder/'output', name, members[name]['sha256'])

    source, summary, metric = (read(name) for name in ('source.json', 'anchor_results.json', 'physical_metric.json'))
    require(source['contract'] == summary['contract'] and summary['reference'] == metric['reference']
            and set(summary['source_assessments']) == set(summary['G3_states']) == set(source['actual_parents'])
            and summary['requested'] == len(summary['G3_states']) == p['count'], 'Incomplete parent roster')
    model, rules, exact = geometry(a, p, source, metric)
    prefix = 'reference_matrices/' + metric['reference'] + '/'
    files = {name for name in members if name.startswith(prefix)}
    cases, groups = {}, {}
    for label, item in summary['source_assessments'].items():
        point = read(item['path'])
        state = read('points/' + label + '/progress.json')
        actual = source['actual_parents'][label]
        field = point['field']
        require(members[item['path']]['sha256'] == item['sha256'] and item['source_both'] and point['source_stationary_both']
                and state['field'] == summary['G3_states'][label]['field'] == field and field['npz_sha256'] == members[field['member']]['sha256']
                and members[field['member']]['npy_raw_payload_sha256']['x.npy'] == field['x_sha256']
                and point['label'] == label and point['contract'] == state['contract'] and actual['source'] == point['actual_L2_parent']
                and point['h_mm'] == actual['h'] and point['row'] == actual['row'] and point['scale'] == model.scale,
                'Different original field, controls, history or archive')
        witness = state['sample_witness']
        require(witness['x_sha256'] == field['x_sha256'] and witness['sha256'] == members[witness['file']]['sha256'],
                'Different physical-field witness')
        loc = point['signed_G5_raw_prefix']['directory']
        if loc not in groups:
            group_folder = Path(loc).parent
            i = int(group_folder.name.removeprefix('group-'))
            roster = read(str(group_folder.parent/'rosters.json'))[i]
            contract = nested.signature(dict(contract=source['contract'], h=point['h_mm'], rule=rules[1].meta, fields=roster))
            pointer, sweep = (read(loc+'/'+name) for name in ('cursor.json', 'sweep.json'))
            require(contract == Path(loc).name == pointer['contract'] == sweep['contract']
                    and sweep['rule'] == rules[1].meta and sweep['blocks'] == pointer['blocks'] == 556
                    and pointer['file'] == 'source_block_556.npz' and pointer['sha256'] == members[loc+'/'+pointer['file']]['sha256'],
                    'Different original G5 orbit or accumulator')
            groups[loc] = (roster, pointer, point['h_mm'])
            files.add(loc+'/'+pointer['file'])
        roster, pointer, h = groups[loc]
        require(h == point['h_mm'] and roster[label] == field['x_sha256']
                and members[loc+'/cursor.json']['sha256'] == point['signed_G5_raw_prefix']['cursor_sha256'],
                'Wrong per-field gradient registration')
        files.update((field['member'], witness['file']))
        cases[label] = dict(d=point, row=point['row'], h=h, state=state, prefix=loc, result_sha256=item['sha256'])
    data, proof = original.spectra.fetch_members(a, producer, sorted(files), tmp)
    require(proof['receipt_sha256'] == p['manifest_sha256'], 'Wrong binary member archive')
    for loc,(roster,pointer,h) in groups.items():
        indexes = sorted(set((key,h) for key in roster.values()))
        with np.load(data/loc/pointer['file'], allow_pickle=False) as z:
            n = len(indexes)
            shapes = dict(gradient=(n,model.size), energy=(n,2), peak=(n,3), area=(n,), moments=(n,27))
            arrays = {k:z[k] for k in shapes}
            require(all(arrays[k].shape == shape and np.isfinite(arrays[k]).all() for k,shape in shapes.items())
                    and np.all(arrays['area'] > 0), 'Incomplete full G5 measurement')
            for label, key in roster.items():
                v = cases[label]
                require(v['prefix'] == loc and v['d']['field']['x_sha256'] == key, 'Wrong source membership')
                j = indexes.index((key,h))
                ev = {k:arrays[k][j:j+1] if k in ('area','moments') else arrays[k][j]
                      for k in shapes}
                v['even'] = ev
                v['even_sha256'] = pointer['sha256']
                for k, y in angles.observed(ev).items():
                    require(abs(y-v['d']['L3_G5'][k]) <= 2e-12+2e-9*abs(y), 'Earlier G5 reading differs in '+k)
                field = v['d']['field']
                v['x'] = nested.checked_x(data/field['member'], key, v['state']['contract'])
                paths.corrector.verify_witness(SimpleNamespace(out=data), v['state'], model, v['row'], v['x'])
    matrices, audit = paths.sweeps.take_metric(data, metric['reference'], model.size)
    require(audit == metric['extended'] and all(radial.digest(H) == audit['component_sha256'][k] for k,H in matrices.items()),
            'Wrong original 3447-coordinate natural matrix')
    return model, rules, exact, matrices, cases, source, metric


def portable_metric(a, model, rule, matrices, hs, identity):
    probes = reference_probes(model.size)
    z = np.zeros(model.size)
    tests = [('direct', hs[0])] if 'direct' in matrices else [('membrane', 1.), ('bending', 1.)]
    actions = {name:np.zeros_like(probes) for name,_ in tests}
    lane = nested.signature(dict(contract=identity, source=rule.meta, geometry=paths.sweeps.bank.layout(model),
                                 probes=radial.digest(probes), components={k:radial.digest(H) for k,H in matrices.items()}))
    folder = a.out/'native_actions'/lane
    folder.mkdir(parents=True,exist_ok=True)
    pointer = folder/'cursor.json'
    count = 0
    prior = None
    if pointer.exists():
        prior = json.loads(pointer.read_bytes())
        count = prior['blocks']
        require(prior['contract'] == lane and 0 < count <= 328 and prior['file'] == f'actions_{count}.npz'
                and radial.sha(folder/prior['file']) == prior['sha256'], 'Different stored native-action prefix')
        with np.load(folder/prior['file'],allow_pickle=False) as buf:
            require(set(buf.files) == set(actions), 'Different physical component probe list')
            for name, value in actions.items():
                partial = buf[name]
                require(partial.shape == probes.shape and np.isfinite(partial).all(), 'Invalid partial source actions')
                value[:] = partial
    remain = paths.sweeps.bank.RemainingRule(rule,count)
    for b,_,_ in radial.SplitQuadrature(model,remain,False).blocks():
        count += 1
        for name, h in tests:
            view = copy(b)
            view.h = h
            view.Cm = 0. if name == 'bending' else E*h/(2*(1-NU**2))
            view.Cb = 0. if name == 'membrane' else E*h**3/(24*(1-NU**2))
            action = view.hessian_action(z)
            for j,v in enumerate(probes.T):
                actions[name][:,j] += action(v)
        expired = time.monotonic() >= a.deadline
        if count%16 == 0 or count == 328 or expired:
            current = folder/f'actions_{count}.npz'
            atomic_npz(current,**actions)
            stored = dict(contract=lane, blocks=count,file=current.name,sha256=radial.sha(current))
            anchors.write(pointer,stored)
            if prior is not None and prior['file'] != current.name:
                (folder/prior['file']).unlink(missing_ok=True)
            prior = stored
            if expired and count < 328:
                raise TimeoutError('Saved physical natural-action prefix')
    require(count == 328, 'Incomplete physical source actions')
    err = {k:(np.linalg.norm(matrices[k]@probes-v, axis=0)/np.maximum(1.,np.linalg.norm(v,axis=0))).tolist()
           for k,v in actions.items()}
    require(all(max(v) <= 2e-8 for v in err.values()), 'Signed natural matrix cannot transfer to these coordinates')
    return err


def restore(a, tmp, sig):
    if not a.resume:
        return
    run, attempt, case, _, _ = a.resume.split('/')
    m = json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
    require(m['script_sha256'] == radial.sha(Path(__file__)), 'Different angular reader')
    names = ['source_axes.json'] + [n for n in m['outputs'] if n.startswith(('native_actions/','odd128/'))
                                  and n.endswith('/cursor.json')]
    data, _ = original.spectra.fetch_members(a,a.resume,names,tmp)
    fixed = json.loads((data/'source_axes.json').read_bytes())
    require(fixed['contract'] == sig, 'Different numerical source or state')
    chunks = [str(Path(n).parent/json.loads((data/n).read_bytes())['file']) for n in names if n.endswith('/cursor.json')]
    if chunks:
        original.spectra.fetch_members(a,a.resume,chunks,tmp)
    for n in names+chunks:
        dst = a.out/n
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(data/n,dst)


def run(a,p,tmp):
    require(all(radial.sha(a.base/n) == v for n,v in p['operators'].items()), 'Different angular or physical operator')
    model,rules,exact,matrices,cases,source,metric = gather(a,p,tmp)
    odd = angles.half.half_rule(rules[1])
    sig = nested.signature(dict(request=a.plan_sha256,entry=radial.sha(Path(__file__)),source=source['contract'],
            orbit=odd.meta,fields={n:v['d']['field']['x_sha256'] for n,v in cases.items()}))
    restore(a,tmp,sig)
    hs = sorted({v['h'] for v in cases.values()})
    axes = dict(contract=sig,producer=p['producer'],even=rules[1].meta,odd=odd.meta,
                exact_original_native_axes=exact,reference=metric['reference'],
                original_G5_blocks_reintegrated=0,physical_hessians_assembled=0,new_equilibria=0)
    anchors.write(a.out/'source_axes.json',axes)
    axes['portable_natural_action_relative'] = {} if exact else portable_metric(a,model,rules[0],matrices,hs,sig)
    anchors.write(a.out/'source_axes.json',axes)
    result = angles.fields.physical(a,a.out/'odd128',model,odd,sig,cases)
    rows = []
    report = {}
    for h in hs:
        matrix = matrices.get('direct',matrices.get('membrane'))
        shell,solver,lower = paths.shared.make_solvers(model,h,matrix,matrices.get('bending'))
        for name,v in cases.items():
            if v['h'] != h:
                continue
            ptr = result[name]['accumulator']
            hi,receipt = angles.read_raw(a.out,Path('odd128')/ptr,ptr,model.size)
            ev = v['even']
            before,old_ok = anchors.assess(shell,solver,lower,v,v['x'],
                    dict(gradient=ev['gradient'],observables=angles.observed(ev)))
            after,ok = anchors.assess(shell,solver,lower,v,v['x'],angles.joined(ev,hi))
            require(old_ok, 'Original stationary field changed under the archived G5 coordinates')
            for k in ('C_reaction_N','S_constraint_reaction_N','torque_Nm','C_mm','S_mm'):
                signed_measure = v['d']['L3_G5'][k]
                if signed_measure is None:
                    require(before[k] is None, 'Changed control type')
                else:
                    require(abs(before[k]-signed_measure) <= 1e-9+abs(signed_measure)*2e-7,
                            'Original physical control or reaction differs in '+k)
            delta = anchors.compare(before,after)
            for k,m in delta.items():
                rows.append(dict(label=name,h_mm=h,angle=v['row']['degree'],quantity=k,**m))
            report[name]=dict(x_sha256=v['d']['field']['x_sha256'],state_receipt_sha256=v['result_sha256'],
                original_G5_accumulator_sha256=v['even_sha256'],odd_G5_accumulator_sha256=receipt['sha256'],
                odd_accumulator=ptr,gradient_256_sha256=radial.digest(.5*(ev['gradient']+hi['gradient'])),
                old_128_stationary=old_ok, combined_256_stationary=ok, C_mm=after['C_mm'], S_mm=after['S_mm'],
                full_inf_128=before['projected_inf'],full_inf_256=after['projected_inf'],
                retained_L2_inf_128=before['retained_L2_reference_projected_inf'],
                retained_L2_inf_256=after['retained_L2_reference_projected_inf'],
                source_comparison=delta,old_field_unchanged=True,new_deformed_stability=False)
    require(len(report)==p['count'],'Missing a signed angular state')
    table=a.out/'angular_observables.csv'
    with table.open('w',newline='',encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    anchors.write(a.out/'angular_anchors.json',dict(contract=sig,states=report,field_count=len(report),
        stationary_256_count=sum(bool(v['combined_256_stationary']) for v in report.values()),
        signed_csv_sha256=radial.sha(table),source_size=p['size'],radial_displacement_dictionary='L3/F15/M5',
        new_equilibria=0,new_deformed_hessians=0))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','cache','out'):
        p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--plan-sha256',required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--minutes',type=float,default=245.)
    p.add_argument('--resume')
    a=p.parse_args()
    plan=signed(a.base,str(a.plan),a.plan_sha256)
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            run(a,plan,Path(temp))
    except TimeoutError as e:
        anchors.write(a.out/'incomplete.json',dict(status='budget',reason=str(e)))
    except Exception as e:
        anchors.write(a.out/'incomplete.json',dict(status='failed',reason=str(e),exception=type(e).__name__))
        raise


if __name__=='__main__':
    main()
