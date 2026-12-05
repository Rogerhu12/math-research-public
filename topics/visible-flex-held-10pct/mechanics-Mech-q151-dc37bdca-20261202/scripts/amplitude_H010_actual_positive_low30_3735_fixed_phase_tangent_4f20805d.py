"""Classify the measured 30-degree positive-amplitude H150 h=.1 field in its joint 3735-coordinate space."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import json
import shutil

import numpy as np

import amplitude_H010_low30_joint_material_relaxation_4f20805d as owner
import amplitude_four_actual_low30_fixed_phase_inertia_4f20805d as low

event, radial, require = low.event, owner.radial, owner.require


def read_source(a, p, tmp):
    mf, manifest = low.history.manifest_for(a,p['producer'])
    reg = p['producer_manifest']
    require(len(mf.read_bytes()) == reg['bytes'] and radial.sha(mf) == reg['sha256'] and
            manifest['source_sha'] == p['producer_head'] and manifest['script_sha256'] == p['producer_script_sha256']
            and manifest['solver_step'] == 'success', 'Different actual equilibrium source')
    names = p['archive_members']
    require(all(manifest['outputs'][n]['sha256'] == v for n,v in names.items()), 'Changed source member')
    root, proof = low.history.pilot.previous.spectrum.fetch_members(a,p['producer'],list(names),tmp)
    require(proof['members'] == names and proof['receipt_sha256'] == reg['sha256'],
            'Different equilibrium field or original natural border')
    def read(name):
        return json.loads((root/name).read_bytes())
    result, identity, progress = map(read,['low_well_joint_results.json','joint_identity.json','point/progress.json'])
    xref = result['field']
    require(result['h_mm'] == .1 and result['degree'] == 30 and result['control'] == {'degree':30,'target_mm':None}
            and result['all_sources_stationary'] and not result['deformed_stability_spectrum_computed']
            and xref == p['source_field'] == progress['field'] and identity['dimension'] == 3735 and
            identity['allowed_C_free_S_fixed'] == result['allowed_dimension'] == 3728 and
            result['contract'] == identity['contract'] == progress['contract'] and
            result['prior_field'] == progress['actual_previous_parent'] == identity['actual_previous_parent'],
            'Different fixed-orientation interior field')
    x = event.nested.checked_x(root/xref['member'],xref['x_sha256'],result['contract'])
    values = {}
    for tag,expected in [('G3',328),('G5_even',556)]:
        item = result['source_force_files'][tag]
        require(not item['old_force_reused'] and names[item['file']] == item['archive']['sha256'],
                'Different same-field force or archived rule')
        with np.load(root/item['file'],allow_pickle=False) as saved:
            require(int(saved['done']) == item['archive']['blocks'] == expected and
                    str(saved['contract']) == item['archive']['contract'] and saved['legacy'].shape == (3711,) and
                    saved['measured'].shape == (39,) and np.array_equal(saved['measured'],item['reported_work_39']),
                    'Different completed source, original covector or canonical virtual work')
            g = np.r_[saved['legacy'],saved['measured'][15:]]
        require(g.shape == x.shape == (3735,) and radial.digest(g) == item['gradient_sha256'],
                'Different original physical gradient')
        values[tag] = g
    return root,proof,identity,progress,result,x,values


def work(a, p, tmp):
    require(radial.sha(a.plan) == a.plan_sha and all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),
            'Changed static tangent or physical material source')
    path = a.base/p['physical_parent']['path']
    require(radial.sha(path) == p['physical_parent']['sha256'],'Different original physical material plan')
    physical = json.loads(path.read_bytes())
    require(all(radial.sha(a.base/k)==v for k,v in physical['operators'].items()), 'Changed original displacement space')
    formal = owner.screen.read_file(a.base,*p['formal_receipt'])
    root,proof,ident,progress,result,x,gradients = read_source(a,p,tmp)
    require(formal['field'] == result['field'] and formal['source_stationarity'] and formal['full_deformed_inertia'] is None,
            'Different measured positive-amplitude point')
    phys = SimpleNamespace(**dict(vars(a),resume=None,plan=path,plan_sha=p['physical_parent']['sha256']))
    shell,oldsolver,csolver,rules,wide,_,H,added,retained,_,_ = owner.geometry.prepare(phys,physical,tmp)
    require(shell.size == 3735 and shell.h == .1 and wide['actual_field'] == result['prior_field']
            and [q.meta for q in rules] == ident['rule'] and len(added)==726 and len(retained)==2985,
            'Different wide material fields or physical quadrature')
    # The accepted complete 726-by-24 cross and all three original natural actions are in this single payload.
    shutil.copyfile(root/'border.npz',a.out/'border.npz')
    border = owner.fill_border(phys,shell,rules[0],H,added,result['contract'])
    require(border['archive']['blocks'] == border['archive']['restored'] == 328 and
            border['archive']['sha256'] == p['archive_members']['border.npz'],'Different completed natural border')
    frame = owner.geometry.natural.extend(shell,H,oldsolver)
    solver = radial.PathSolver(shell,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    require(frame['tangent_directions'] == 3729 and frame['eliminated_material_directions']==0 and
            frame['added_dimension']==24 and solver.control(30,False)[6].shape==(3735,3728),
            'Different fixed-S allowed space')
    witness=dict(progress)
    owner.joint.corrector.verify_witness(SimpleNamespace(out=root),witness,shell,result['control'],x)
    response = {}
    for tag,g in gradients.items():
        old = result['measured'][tag]
        rep = owner.assess(shell,solver,oldsolver,csolver,retained,result['control'],x,g,dict(old),
                           np.asarray(result['source_force_files'][tag]['reported_work_39']))
        require(rep['all_three_stationary'] and rep['C_mm']>0 and not rep['active_C_nonnegative'] and
                all(abs(rep[k]-old[k])<=1.e-7 for k in ('C_mm','S_mm','projected_l2','S_constraint_reaction_N')),
                'The stored same-field force did not replay')
        response[tag] = {k:rep[k] for k in ('projected_inf','retained_3711_inf','canonical_3009_projected_inf',
                                            'C_mm','S_mm','S_constraint_reaction_N','torque_Nm')}
    node=dict(plan_sha256=a.plan_sha,entry_sha256=radial.sha(Path(__file__)),parent=result['field'],
              parent_contract=result['contract'],natural_H_sha256=radial.digest(H),
              physical_sources=[q.meta for q in rules],force_sha256={k:radial.digest(g) for k,g in gradients.items()})
    restored = low.original.bind(low.original.restore_prefix,__file__=__file__)(a,node,tmp)
    low.save(a.out/'tangent_identity.json',node)
    report=dict(physical_dimension=3735,fixed_S_dimension=3728,h_mm=.1,degree=30,control=result['control'],
                positive_amplitude_field=result['field'],actual_source=p['producer'],source_members=proof['members'],
                source_at_accepted_field=response,six_jet_relative=witness['resume_six_jet_relative'],
                recovered_natural_border=border,restored=restored,new_equilibria=0,new_natural_integrals=0,
                independent_source_rules=['G3','G5_even'],tangents={},two_source_classification=None)
    dest = a.out/'actual_low30_joint_fixed_phase_inertia.json'
    low.save(dest,report)
    weakest=low.original.bind(low.section.lowest_specific,physical_coefficients=low.recovery.coefficients)
    inspect=low.original.bind(low.section.inspect,lowest_specific=weakest,atomic_json=low.original.scalar_atomic_json)
    identity=event.nested.signature(node)
    with patch.object(event.fixed_cache,'FrozenSampleCache',low.mapped.MappedSampleCache),event.source_rules(a,shell,identity):
        for tag,rule in zip(p['source_tags'],rules,strict=True):
            folder=a.out/'source_tangents'/tag
            low.recovery.begin(folder)
            binding=event.nested.signature(dict(parent=node,rule=rule.meta,label=tag))
            rec=low.original.json_scalars(inspect(a,folder,shell,solver,result['control'],x,result['measured'][tag],
                    rule,binding,'positive_low30_joint3735',expected_gradient=gradients[tag]))
            item=dict(complete=bool(rec.get('complete')),status=rec.get('status'),document=str((folder/'tangent.json').relative_to(a.out)),
                      tangent_sha256=radial.sha(folder/'tangent.json'))
            if item['complete']:
                v=rec['generalized']
                require(v['n']==3728 and v['all_modes_assembled'] and rec['phase_only_interior']['amplitude_is_free'],
                        'Different complete interior tangent dimension')
                item.update(classification=rec['classification'],generalized=v,physical=rec['phase_only_interior'],
                            gradient_replay=rec['archived_gradient_relative_replay'])
            report['tangents'][tag]=item
            low.save(dest,report)
            if not item['complete']:
                return
    signs=[v['classification'] for v in report['tangents'].values()]
    report['two_source_classification']=signs[0] if signs[0]==signs[1] else 'source_signs_differ'
    low.save(dest,report)
    print(json.dumps(dict(field=result['field'],status=report['two_source_classification'])),flush=True)


if __name__=='__main__':
    low.native.bind(event.main,work=work,__file__=__file__)()
