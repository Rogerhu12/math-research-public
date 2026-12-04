"""Recover the current same-wall source field and its two signed accumulators."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_center_a45_original48_verified_producer_sources_4f20805d as lineage
import fold_source_derivatives_4f20805d as derivative
from fold_source_blocks_4f20805d import tiles
from fold_theta256_saved_arrays_4f20805d import unpack

physical = lineage.previous
branch, radial, fold, require = physical.branch, physical.radial, physical.fold, physical.require
bound = physical.border.bound
cp = physical.inputs.cp


def proxy(module, **changes):
    return SimpleNamespace(**{**vars(module), **changes})


def restore_source(a,p,tmp):
    e=p['actual']
    src=p['physical_request']
    require(radial.sha(a.base/src[0])==src[1] and radial.sha(Path(lineage.__file__))==e['entry_sha256'],
            'Changed original 45-degree continuation')
    config=json.loads((a.base/src[0]).read_bytes())
    require(all(radial.sha(a.base/k)==v for k,v in config['operators'].items()) and config['angle_deg']==45,
            'Different original physical source')
    a.angle,a.plan_sha,a.K=45,config['fold_plan_sha256'],65
    require(radial.sha(a.base/config['fold_plan'])==a.plan_sha,'Different original shell/control plan')
    a.fold_plan=json.loads((a.base/config['fold_plan']).read_bytes())
    originals=physical.inputs
    parent_fold=proxy(originals.fold,source_id=originals.branch.enhanced.source_id)
    prepare=bound(originals.prepare,parent=bound(originals.parent,fold=parent_fold))
    setup,_=prepare(a,config,tmp)
    model,off,A,L,D,_,raw,rules=setup
    manifest,digest=originals.source.header(a,e)
    outputs=manifest['outputs']
    names=['continuation_identity.json','G3/progress.json','G3/source_block_receipts.json',
           'G3/source_phase_times.json','G3/'+e['checkpoint']]
    prefix='G3/states/blocks/'
    names+=list(k for k in outputs if k.startswith((prefix+'full_section/',prefix+'directional_derivatives/')))
    folder,proof=originals.archive.spectrum.fetch_members(a,e['producer'],names,tmp)
    require(proof['receipt_sha256']==digest and all(proof['members'][n]==outputs[n]['sha256'] for n in names),
            'Incomplete signed field or numerical shards')
    def doc(n):
        return json.loads((folder/n).read_bytes())
    origin=doc('continuation_identity.json')
    g=doc('G3/progress.json')
    x,m,evidence=cp.load_state(folder/('G3/'+e['checkpoint']),e['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    obs=m['latest_observation']
    require(origin['request_sha256']==src[1] and m['angular_extension_contract']==origin['contract']==e['physical_contract']
            and g['checkpoint_file']==e['checkpoint']
            and g['checkpoint_sha256']==outputs[names[4]]['sha256']==e['checkpoint_sha256']
            and m['x_sha256']==g['x_sha256']==obs['x_sha256']==radial.digest(x)==e['x_sha256']
            and (m['h_mm'],m['C_mm'],m['K'],m['M'],m['angle_deg'],m['order'],m['mode'],m['status'])==
                (e['h_mm'],e['C_mm'],65,9,45,3,'fold','assessed_source_section')
            and (obs['physical_coefficients'],obs['all_fixed_coefficients'])==(3744,3736) and
            x.shape==(3744,) and D.shape==(3744,3736) and rules[3].meta==m['axes'] and
            g['latest_observation']==obs and obs['fixed_section_minimum_resolved'] and
            obs['projected_inf']<=a.inner_target and obs['force_N']>a.force_target_N and
            obs['k_N_per_mm']>a.curvature_target,'Wrong starting section or a previously converged center')
    witness=physical.recorded.evidence(model,x,off,A,evidence,m,raw,a.fold_plan)
    blocks=doc('G3/source_block_receipts.json')['indexes']
    times=doc('G3/source_phase_times.json')['completed']
    external={}
    for phase in ('full_section','directional_derivatives'):
        entry=blocks[phase]; path=folder/'G3'/entry['path']
        index=json.loads(path.read_bytes())
        time=next(v for v in reversed(times) if v['phase']==phase and v['field_sha256']==m['x_sha256'])
        require(radial.sha(path)==entry['sha256']==e['index_sha256'][phase] and
                index['contract_sha256']==entry['contract_sha256']==time['contract_sha256'] and
                index['completed']==entry['completed']==time['new_completed_blocks']+time['restored_blocks'] and
                index['total']==entry['total']==328 and index['phase']==phase and
                index['completed']==({'full_section':328,'directional_derivatives':125}[phase]),
                'Different source phase, current field, coverage or direction contract')
        external[phase]=(path,entry['sha256'])
    source_contract=dict(contract=m['angular_extension_contract'],native=raw,K=65,M=9,
        D=radial.digest(D),lift=radial.digest(L[:,0]),old_deformed_index=m['parent']['source']['full_H_index'])
    exact=(raw==m['native_grid'] and source_contract['D']==m['fixed_section_D_sha256'] and
           source_contract['lift']==m['one_mm_radial_lift_sha256'])
    radial.save(a.out/'actual_parent.json',dict(producer=e,manifest_sha256=digest,field_witness=witness,
        unchanged_radial_rule=rules[3].meta==m['axes'],old_observation=obs,old_block_bank=blocks,
        unchanged_numerical_tangent_frame=exact,source_contract=source_contract))
    return setup,dict(x=x,m=m,external=external,source_contract=source_contract,numerical_frame_exact=exact)


def existing_section(q,x,D,lift,guard,actual):
    """Keep the physical H/g. If the basis rotated, validate both new Cartesian test vectors."""
    if q.rule.meta!=actual['m']['axes'] or q.shell.h!=actual['m']['h_mm'] or radial.digest(x)!=actual['m']['x_sha256']:
        return derivative.full_section(q,x,D,lift,guard)
    record=json.loads(actual['external']['full_section'][0].read_bytes())
    identity=dict(source=q.fold_source_contract,material=q.rule.meta,h_mm=q.shell.h,x_sha256=radial.digest(x),
                  directions=[radial.digest(D),radial.digest(lift)],phase='full_section',blocks=328)
    requested=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()
    exact=actual['numerical_frame_exact'] and requested==record['contract_sha256'] and 'full_section' in q.fold_external
    radial.save(q.fold_output/'incoming_tangent_replay.json',dict(original_source_index=actual['external']['full_section'][1],
                old_block_contract=record['contract_sha256'],current_block_contract=requested,
                direct_signed_block_reuse=exact,replay_new_probes_on_original_matrix=not exact))
    if exact:
        return derivative.full_section(q,x,D,lift,guard)
    saved=unpack(actual['external']['full_section'][0],len(x))
    def read(qc,phase,field,vectors,acc,stop,update):
        if phase!='full_section':
            return tiles(qc,phase,field,vectors,acc,stop,update)
        j=np.arange(1,D.shape[1]+1)
        z=np.column_stack((np.sin(.713*j),np.cos(.439*j)))
        tests=D@(z/np.linalg.norm(z,axis=0))
        def compare(data,b,jac,sign,number):
            action=b.hessian_action(x)
            for k,v in enumerate(tests.T):
                data['act'][:,k]+=action(v)
                step=1e-4
                data['fd'][:,k]+=(b.energy_gradient(x+step*v)[1]-b.energy_gradient(x-step*v)[1])/(2*step)
        result,done=tiles(qc,'same_x_new_frame_probes',field,(tests,),dict(act=np.zeros_like(tests),fd=np.zeros_like(tests)),stop,compare)
        delta=np.linalg.norm(saved['H']@tests-result['act'],axis=0)/np.maximum(np.linalg.norm(result['act'],axis=0),1.)
        require(max(delta)<=2e-8 and done==328,'The saved physical H does not act on the new Cartesian probes')
        saved['probe_fd']=result['fd']
        return saved,done
    return bound(derivative.full_section,tiles=read)(q,x,D,lift,guard)
