"""Correct the five true H150 half-amplitude fields at one registered thickness."""
from pathlib import Path
from types import SimpleNamespace, MethodType
import time
import numpy as np

import amplitude_actual_i12_measured_material_corrections_4f20805d as measured

screen,joint,natural=measured.screen,measured.joint,measured.natural
require,radial=measured.require,measured.radial


def source(a,p,tmp):
    run,attempt,case,_,_=p['producer'].split('/')
    folder=Path('results/runs')/run/('extension-'+attempt+'-'+case)
    mf=screen.read_file(a.base,folder/'run.json',p['manifest_sha256'])
    require((str(mf['run_id']),str(mf['attempt']),mf['case'],mf['solver_step'])==(run,attempt,case,'success') and
            mf['source_sha']==p['source_commit'] and mf['script_sha256']==radial.sha(Path(screen.__file__)) and
            p['screen_plan'][1] in mf['job']['args'] and all(mf['outputs'][k]['sha256']==v for k,v in p['members'].items()),
            'Different measured H150 actual field or material source')
    files,proof=measured.native.archive.fetch_members(a,p['producer'],list(p['members']),tmp)
    require(proof['receipt_sha256']==p['manifest_sha256'],'Different H150 force producer')
    prev=screen.read_file(files,'screen_source.json',p['members']['screen_source.json'])
    result=screen.read_file(files,'screen_results.json',p['members']['screen_results.json'])
    require(prev['contract']==result['contract'] and result['size']=='H150' and result['corrected_equilibria']==0 and
            sorted(result['points'])==sorted(prev['fields']) and len(prev['fields'])==20,'Wrong H150 source inventory')
    return files,prev,result


def recover_rows(files,prev,result,pool,rules,h):
    full=sorted(prev['fields'])
    keys=[k for k in full if prev['fields'][k]['h_mm']==h]
    require(keys==sorted(pool) and [pool[k]['row']['degree'] for k in keys]==[0,30,45,60,90],
            'Wrong ordered group of original fields')
    forces={'G3':[], 'G5':[]}
    for lab,rule,count in zip(forces,rules,(328,556),strict=True):
        prefix=result[lab+'_blocks']; reused=prefix['legacy_vectors_reused']
        sig=screen.signature([prev['contract'],rule.meta,full,[k in reused for k in full]])
        path=files/'prefix'/(lab+'.npz')
        require(prefix['archive_sha256']==radial.sha(path) and prefix['same_field_source_blocks']==count and
                rule.meta==prefix['rule'],'Wrong physical integration rule')
        with np.load(path,allow_pickle=False) as z:
            require(str(z['contract'])==sig and int(z['done'])==count and z['replay'].max()<1e-7,
                    'Incomplete force bank or inaccurate material reconstruction')
            for k in keys:
                i=full.index(k);item=pool[k];one=result['points'][k];record=one[lab]
                require(one['rejects_legacy_equilibrium_in_joint_section'] and one['field_sha256']==radial.digest(item['x'])==
                        prev['fields'][k]['x'] and one['point_sha256']==item['point_sha256'] and prev['fields'][k]['row']==item['row'],
                        'Different retained equilibrium or virtual-work screen')
                g=item['previous'][lab]['g'] if k in reused else z['legacy'][i].copy()
                extra=z['extra'][i].copy()
                require(radial.digest(g)==record['legacy_gradient_sha256'] and
                        np.array_equal(extra,record['all_39_source_virtual_work']) and
                        np.allclose(z['energies'][i]/1000,[record['membrane_J'],record['bending_J']],rtol=1e-10,atol=1e-14),
                        'The source field and its gradient, extra virtual work or energy differ')
                gc=np.r_[g[:2970],extra]
                forces[lab].append((g,gc,dict(old_gradient_sha256=radial.digest(g),
                    canonical_gradient_at_original_field_sha256=radial.digest(gc))))
            if lab=='G3':
                border={n:z[n].copy() for n in ('forward','reverse','actions')}
    return keys,forces,border


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed half-amplitude corrector')
    base=screen.read_file(a.base,*p['screen_plan'])
    require(all(radial.sha(a.base/n)==v for n,v in base['operators'].items()),'Changed screen or source geometry')
    files,prev,result=source(a,p,tmp)
    h=p['h_mm']
    require(h in (.1,.2,.4,.8),'Different registered material wall')
    prototype,rules,(old_m,old_b),(can_m,can_b),structure,geometry=screen.geometry(a,base,tmp)
    require(old_b is not None and prototype.scale==1. and prototype.canonical.h==.6 and
            prototype.canonical_indices.tolist()==list(range(15,39)) and
            geometry['chart']==prev['geometry']['chart'] and
            geometry['canonical_unit_tensor_sha256']==prev['geometry']['canonical_unit_tensor_sha256'] and
            all(geometry['legacy_reference'][k]==prev['geometry']['legacy_reference'][k] for k in
                ('square_matrix_sha256','current_numerical_axes')), 'Different thickness-independent material coordinates')
    pool={}
    for group in base['groups']:
        if group['h']==h:
            items=screen.load_group(a,group,prototype.legacy,rules,structure,tmp)
            require(not set(pool)&set(items),'Repeated source field')
            pool.update(items)
    keys,parents,border=recover_rows(files,prev,result,pool,rules,h)
    # Both cross tensors and both ambient blocks were measured independently of h.
    # Replay their original three complete actions separately before weighting them.
    gm,check_m=screen.assembled(old_m,can_m,border,0,prototype.canonical_indices)
    gb,check_b=screen.assembled(old_b,can_b,border,1,prototype.canonical_indices)
    H=h*gm+h**3*gb
    Hc=h*can_m+h**3*can_b
    del gm,gb,can_m,can_b,border
    model,old_solver,lower=screen.path.shared.make_solvers(prototype.legacy,h,old_m,old_b)
    del lower,old_m,old_b
    material=screen.path.geom.material
    shell=material(prototype,h)
    can=material(prototype.canonical,h)
    # canonical F15 sampling traverses the separately named legacy_parent.
    can.parent.legacy_parent=material(can.parent.legacy_parent,h)
    shell.legacy=model;shell.canonical=can
    can.whitener=MethodType(joint.union.JoinedShell.whitener,can)
    can_norm=natural.install(can,Hc,prototype.canonical.whitener(prototype.canonical.gauge))
    norm=natural.extend(shell,H,old_solver)
    check=radial.SplitQuadrature(shell,joint.metric.pieces.ChartBlock(rules[0],'shoulder',1,slice(0,1)),False)
    b,_,_=next(check.blocks())
    require(b.h==h and b.Cm==model.Cm and b.Cb==model.Cb and b.s.Cm==model.Cm and b.s.Cb==model.Cb,
            'Physical source block uses another wall thickness')
    opts=SimpleNamespace(stationarity=radial.GATE,maxiter=0)
    solver=radial.PathSolver(shell,opts);csolver=radial.PathSolver(can,opts)
    contract=screen.signature(dict(request=a.plan_sha,screen=prev['contract'],roster={k:prev['fields'][k] for k in keys},
                 rules=[r.meta for r in rules],h_mm=h,members=p['members'],selected=shell.canonical_indices.tolist()))
    joint.restore(a,contract,tmp)
    radial.save(a.out/'joint_identity.json',dict(contract=contract,field_source=p['producer'],source_contract=prev['contract'],
             roster=keys,h_mm=h,physical_dimension=3009,fixed_amplitude_directions=3001,
             membrane_actions=check_m,bending_actions=check_b,old_matrix_sha256=radial.digest(model._reference),
             joint_matrix_sha256=radial.digest(H),canonical_matrix_sha256=radial.digest(Hc),
             joint_frame=norm,canonical_frame=can_norm,old_source_traversals_repeated=0))
    cache=None;final=a.deadline;out={};pending=[]
    try:
        try:
            cache=measured.StridePreservingSampleCache(shell,{'H150_half_actual':contract},a.out/'geometry_cache.json',parent=tmp)
            cache.original=shell.uncached_sample;shell.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        for i,k in enumerate(keys):
            item=pool[k];degree=int(item['row']['degree']);folder=a.out/'fields'/f'a{degree}'
            remaining=sum(not (a.out/'fields'/f'a{int(pool[j]["row"]["degree"])}'/'result.json').exists() for j in keys[i:])
            a.deadline=time.monotonic()+max(0.,final-time.monotonic())/max(1,remaining)
            origin=dict(field=item['d']['field'],point_sha256=item['point_sha256'],producer=item['producer'])
            try:
                row=joint.point(a,folder,i,degree,contract,shell,solver,old_solver,csolver,rules,
                        dict(row=item['row'],original=item['d'],source=origin),item['x'],parents)
                out[k]=dict(x=row['field']['x_sha256'],document_sha256=radial.sha(folder/'result.json'),
                         G3_status=row['source_G3_status'],stationary_at_both_rules=row['source_stationarity_pass'],
                         old_to_new_G5=row['old_to_new_at_G5'],G3_to_G5=row['source_rules_observables'])
            except TimeoutError as exc:
                pending.append(dict(point=k,reason=str(exc)))
            finally:a.deadline=final
            radial.save(a.out/'joint_results.json',dict(contract=contract,assessed=out,pending=pending,
                     all_five_stationary=len(out)==5 and all(v['stationary_at_both_rules'] for v in out.values()),
                     deformed_stability_assessed=False))
        if pending:raise TimeoutError('Stored unfinished fixed-amplitude H150 field corrections')
    finally:
        shell.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    measured.native.bind(joint.main,run=run)()
