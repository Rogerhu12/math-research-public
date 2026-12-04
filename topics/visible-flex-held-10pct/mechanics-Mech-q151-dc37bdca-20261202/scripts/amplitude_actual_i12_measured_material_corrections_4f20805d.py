"""Relax measured fixed-amplitude fields using their archived source gradients and material border."""
import json
from pathlib import Path
from types import SimpleNamespace
import time

import numpy as np
import amplitude_fixed_half_material_screen_4f20805d as screen
import amplitude_H060_five_joint_half_material_corrections_4f20805d as joint
import amplitude_measured_natural_frame_extension_4f20805d as natural
from amplitude_stride_preserving_samples_4f20805d import StridePreservingSampleCache

radial,require,native=screen.radial,screen.require,screen.archived


def source(a,p,tmp):
    run,attempt,case,_,_=p['producer'].split('/')
    folder=Path('results/runs')/run/('extension-'+attempt+'-'+case)
    mf=screen.read_file(a.base,folder/'run.json',p['manifest_sha256'])
    require((str(mf['run_id']),str(mf['attempt']),mf['case'],mf['solver_step'])==(run,attempt,case,'success') and
            mf['source_sha']==p['source_commit'] and mf['script_sha256']==radial.sha(Path(screen.__file__)) and
            p['screen_plan'][1] in mf['job']['args'],'Wrong same-field virtual-work producer')
    require(all(mf['outputs'][n]['sha256']==v for n,v in p['members'].items()),'Changed measured payload')
    files,proof=native.archive.fetch_members(a,p['producer'],list(p['members']),tmp)
    require(proof['receipt_sha256']==p['manifest_sha256'],'Different gradient archive')
    identity=screen.read_file(files,'screen_source.json',p['members']['screen_source.json'])
    result=screen.read_file(files,'screen_results.json',p['members']['screen_results.json'])
    require(identity['contract']==result['contract'] and result['corrected_equilibria']==0 and
            result['size']=='D150' and all(v['rejects_legacy_equilibrium_in_joint_section'] for v in result['points'].values()),
            'The selected points were not the five failing D150 half sections')
    return files,identity,result


def stored_forces(files,identity,doc,pool,rules):
    keys=sorted(pool)
    parents={'G3':[], 'G5':[]}
    require(keys==sorted(identity['fields'])==sorted(doc['points']) and len(keys)==5,'Incomplete signed five-field set')
    for lab,rule,count in zip(parents,rules,(328,556),strict=True):
        rec=doc[lab+'_blocks']
        reuse=rec['legacy_vectors_reused']
        token=screen.signature([identity['contract'],rule.meta,keys,[k in reuse for k in keys]])
        filename=files/'prefix'/(lab+'.npz')
        require(rec['rule']==rule.meta and rec['same_field_source_blocks']==count and
                radial.sha(filename)==rec['archive_sha256'],'Different physical source axes or coverage')
        with np.load(filename,allow_pickle=False) as z:
            require(str(z['contract'])==token and int(z['done'])==count and z['replay'].max()<1e-7,
                    'Incomplete source force or physical-jet registration')
            for i,k in enumerate(keys):
                item=pool[k]
                signed=doc['points'][k]
                fixed=signed[lab]
                go=item['previous'][lab]['g'] if k in reuse else z['legacy'][i].copy()
                extra=z['extra'][i].copy()
                gc=np.r_[go[:2970],extra]
                require(signed['point_sha256']==item['point_sha256'] and
                        signed['field_sha256']==radial.digest(item['x'])==identity['fields'][k]['x'] and
                        fixed['legacy_gradient_sha256']==radial.digest(go) and
                        np.array_equal(extra,np.asarray(fixed['all_39_source_virtual_work'])) and
                        np.allclose(z['energies'][i]/1000,[fixed['membrane_J'],fixed['bending_J']],rtol=1e-10,atol=1e-14),
                        'Wrong original half-field, physical force or energy')
                parents[lab].append((go,gc,dict(old_gradient_sha256=radial.digest(go),
                    canonical_gradient_at_original_field_sha256=radial.digest(gc))))
            if lab=='G3':
                cross={n:z[n].copy() for n in ('forward','reverse','actions')}
    return parents,cross


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==s for n,s in p['operators'].items()),'Changed correction implementation')
    base=screen.read_file(a.base,*p['screen_plan'])
    require(all(radial.sha(a.base/n)==s for n,s in base['operators'].items()),'Changed input or material sampler')
    files,src,result=source(a,p,tmp)
    shell,rules,(direct,second),(cm,cb),structure,geometry=screen.geometry(a,base,tmp)
    require(second is None and shell.scale<1 and shell.h==.6 and shell.canonical.h==.6 and
            shell.size==3009 and shell.legacy.size==2985 and
            shell.canonical_indices.tolist()==list(range(15,39)) and
            geometry['legacy_reference']['square_matrix_sha256']==src['geometry']['legacy_reference']['square_matrix_sha256'] and
            geometry['legacy_reference']['current_numerical_axes']==src['geometry']['legacy_reference']['current_numerical_axes'] and
            all(geometry['canonical_D_mapping'][k]==src['geometry']['canonical_D_mapping'][k] for k in
                ('native_extra_sha256','gauge_sha256','observables_sha256','natural_jets_sha256')) and
            geometry['chart']==src['geometry']['chart'] and
            geometry['canonical_unit_tensor_sha256']==src['geometry']['canonical_unit_tensor_sha256'],
            'Different D150 natural reference or material displacement dictionary')
    pool={}
    for group in base['groups']:
        records=screen.load_group(a,group,shell.legacy,rules,structure,tmp)
        require(not set(pool)&set(records),'Duplicate D150 field')
        pool.update(records)
    keys=sorted(pool)
    require([pool[k]['row']['degree'] for k in keys]==[0,30,45,60,90] and
            all(pool[k]['h']==.6 for k in keys),'Wrong D150 fixed-amplitude roster')
    parents,border=stored_forces(files,src,result,pool,rules)
    Hc=.6*cm+.6**3*cb
    H,audit=screen.assembled(direct,Hc,border,0,shell.canonical_indices)
    del cm,cb,border
    model,old_solver,_=screen.path.shared.make_solvers(shell.legacy,.6,direct,None)
    shell.legacy=model
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    norm=natural.extend(shell,H,old_solver)
    H_shell=shell.canonical.homothety_source
    can_norm=natural.install(shell.canonical,Hc,H_shell.whitener(H_shell.gauge))
    solver=radial.PathSolver(shell,opts)
    csolver=radial.PathSolver(shell.canonical,opts)
    contract=screen.signature(dict(request=a.plan_sha,screen=src['contract'],fields=src['fields'],
             rules=[r.meta for r in rules],columns=p['members'],selected=shell.canonical_indices.tolist()))
    joint.restore(a,contract,tmp)
    radial.save(a.out/'joint_identity.json',dict(contract=contract,field_source=p['producer'],
          screen_contract=src['contract'],roster=keys,rules=[r.meta for r in rules],old_matrix=radial.digest(direct),
          assembled_matrix=radial.digest(H),canonical_matrix=radial.digest(Hc),actions=audit,
          joint_gauge_frame=norm,canonical_gauge_frame=can_norm,total=3009,fixed_amplitude_directions=3001,
          old_measured_source_blocks_reintegrated=0))
    final=a.deadline
    pending=[];out={};cache=None
    try:
        try:
            cache=StridePreservingSampleCache(shell,{'D150_joint':contract},a.out/'geometry_cache.json',parent=tmp)
            cache.original=shell.uncached_sample
            shell.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        for i,k in enumerate(keys):
            item=pool[k];degree=int(item['row']['degree']);folder=a.out/'fields'/f'a{degree}'
            remain=sum(not (a.out/'fields'/f'a{int(pool[j]["row"]["degree"])}'/'result.json').exists() for j in keys[i:])
            a.deadline=time.monotonic()+max(0.,final-time.monotonic())/max(1,remain)
            origin=dict(field=item['d']['field'],point_sha256=item['point_sha256'],producer=item['producer'])
            try:
                one=joint.point(a,folder,i,degree,contract,shell,solver,old_solver,csolver,rules,
                      dict(row=item['row'],original=item['d'],source=origin),item['x'],parents)
                out[k]=dict(x=one['field']['x_sha256'],source_stationarity=one['source_stationarity_pass'],
                      status=one['source_G3_status'],document_sha256=radial.sha(folder/'result.json'),
                      changed_from_parent=not one['same_original_x'],G3_G5=one['source_rules_observables'],
                      legacy_to_joint_G5=one['old_to_new_at_G5'])
            except TimeoutError as exc:
                pending.append(dict(point=k,reason=str(exc)))
            finally:
                a.deadline=final
            radial.save(a.out/'joint_results.json',dict(contract=contract,assessed=out,numeric_pending=pending,
                        all_five_stationary=len(out)==5 and all(v['source_stationarity'] for v in out.values()),
                        deformation_stability_assessed=False))
        if pending:raise TimeoutError('Stored independent D150 half-field corrections')
    finally:
        shell.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    native.bind(joint.main,run=run)()
