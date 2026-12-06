"""Finish the 90-degree third-control source read from its measured 82nd fixed-amplitude field."""
from copy import copy
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as peaks

require,radial,archive=peaks.require,peaks.radial,peaks.archive


def restore(a, tmp, old_index, diagnosis, chosen, request_sha, index, third):
    if a.resume:
        child=copy(a)
        child.plan_sha=request_sha
        identity=peaks.bind(peaks.curve.restore,__file__=__file__)(child,tmp)
        require(identity['contract']==old_index['contract'],'Different 90-degree material continuation')
        return identity
    require(tuple(chosen)==(3,) and index['contract']==old_index['contract']==diagnosis['original_contract'] and
            diagnosis['degree']==90 and diagnosis['controls']['3']['contract']==third['contract'] and
            old_index['selected_controls']==index['original_bank']==[0,2,3,4,5,24],'Different original six-control material bank')
    src=index['physical_archive']
    path=tmp/'original_90_degree_checkpoint.zip'
    peaks.shared.received.source.archive_download(src,path)
    try:
        with ZipFile(path) as z:
            names=z.namelist()
            require(len(names)==len(set(names)),'Duplicate original member')
            def document(ref):
                data,actual=archive.raw(z,ref['member'],ref['sha256'])
                require(actual==ref,'Different original source document')
                return json.loads(data)
            ident=document(index['original_identity'])
            summary=document(index['summary'])
            require(archive.signature(ident['inputs'])==ident['contract']==index['contract'] and
                    ident['inputs']['plan']==a.plan_sha and
                    (ident['inputs']['body'],ident['inputs']['degree'],ident['inputs']['h_mm'])==('H010',90,.1) and
                    ident['inputs']['original_fields']['3']==third['original_x'] and summary['new_controls']==[3,4,0] and
                    summary['original_full_curve_contract']==index['contract'] and summary['action_limit']==24,
                    'Different earlier accepted fields or original physical identity')
            f=third['current']
            progress=document(f['progress'])
            cur=progress['field']
            require(progress['contract']==third['contract']==archive.signature([ident['contract'],3,third['original_x']])
                    and progress['source']==f['source']=='G3' and cur['iteration']==f['iteration']==len(progress['history'])==82
                    and cur['x_sha256']==f['x'] and cur['g_sha256']==f['g'] and cur['sha256']==f['member']['sha256'] and
                    not third['qualified'] and 'fields/i03/material_midpoint_responses.json' not in names,
                    'Different current field or existing response')
            phys,ref=archive.arrays(z,'fields/i03/'+cur['member'],cur['sha256'])
            with phys:
                require(ref==f['member'] and str(phys['contract'])==progress['contract'] and
                        phys['x'].shape==phys['g'].shape==(3045,) and radial.digest(phys['x'])==f['x']
                        and radial.digest(phys['g'])==f['g'],'Different saved physical field or force')
            for tag,done,count in [('G3',328,328),('G5',445,556)]:
                baseline=index['source_banks'][tag]
                bank,br=archive.arrays(z,baseline['member'],baseline['sha256'])
                with bank:
                    require(br['bytes']==baseline['bytes'] and str(bank['contract'])==baseline['contract'] and
                            int(bank['done'])==baseline['completed']==count and bank['added_work'].shape==(6,60)
                            and bank['missing_old_g'].shape==(6,2985),'Different original full source bank')
                current=third['source_cursors'][tag]
                expected='fields/i03/sources/'+tag+'-128-'+f['x']+'.npz'
                bank,br=archive.arrays(z,expected,current['sha256'])
                with bank:
                    require(current['member']==expected and current['x_sha256']==f['x'] and current['available']
                            and br['bytes']==current['bytes'] and str(bank['contract'])==current['contract']
                            and int(bank['done'])==current['completed']==done and current['total']==count
                            and bank['gradient'].shape==(3045,) and radial.digest(bank['gradient'])==current['gradient_sha256']
                            and (tag!='G3' or current['gradient_sha256']==f['g']),'Different actual current source sum')
            for name in names:
                if (name=='curve_identity.json' or name.startswith(('curve_sources/','fields/'))) and name.endswith(('.json','.jsonl','.npz')):
                    member=Path(name)
                    require(not member.is_absolute() and '..' not in member.parts,'Invalid original material member path')
                    archive.store(a.out/member,z.read(name))
            radial.save(a.out/'third_control_original_source_resume.json',dict(source=src,control=3,degree=90,
                previous_iteration=82,previous_x=f['x'],previous_gradient=f['g'],completed_G3=328,completed_G5=445,remaining_G5=111))
            return ident
    finally:
        path.unlink(missing_ok=True)


def saved_candidates(case, a, p, index, D, off, A, model, rules, tmp):
    report=dict(degree=90,h_mm=.1,controls={},new_equilibria=0,new_integrations=0)
    dst=a.out/'two_saved_90_degree_G3_states_at_controls_2_and_5.json'
    path=tmp/'original_241_selected_90.zip'
    try:
        baseline=peaks.curve.inputs.document(a,index['starting_fields'])
        original=peaks.curve.inputs.document(a,index['original_control_index'])
        curveplan=peaks.curve.inputs.document(a,original['curve_plan'])
        source=baseline['original_physical_archive']
        require(source==original['archive'] and original['contract']==index['contract'] and
                baseline['h_mm']==.1 and baseline['angle_deg']==90 and D.shape==(3045,3037) and
                (curveplan['degree'],curveplan['h_mm'],curveplan['body'])==(90,.1,'H010'),
                'Different candidate archive or displacement coordinates')
        references={}
        for i in (0,4):
            f=peaks.curve.inputs.document(a,p['measured_comparison_fields'][str(i)])
            require(f['source_stationarity'] and f['degree']==90 and f['h_mm']==.1 and
                    f['actual_field']['x_sha256']==index['controls'][str(i)]['current']['x'] and
                    all(obs['qualified'] for obs in f['measured_sources'].values()),
                    'Different qualified reference at 90 degrees')
            references[str(i)]={tag:{k:obs[k] for k in ('membrane_J','quadrature_mid_abs',
                'quadrature_exterior_abs','quadrature_interior_abs')} for tag,obs in f['measured_sources'].items()}
        report.update(physical_archive=source,accepted_references=references)
        peaks.shared.received.source.archive_download(source,path)
        rule=rules[0]
        require(rule.meta['order']==3 and rule.meta['nt']==128,'Different original material quadrature')
        span=2048//len(rule.u)
        terms=[(chart,side,j,min(j+span,len(rule.axes[chart][0]))) for side in (1,-1)
               for chart in ('shoulder','cap') for j in range(0,len(rule.axes[chart][0]),span)]
        require(len(terms)==328,'Different number of original source blocks')
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Duplicate candidate archive member')
            for i in (2,5):
                row=next(r for r in baseline['controls'] if r['index']==i)
                s=row['saved_corrector']
                control=archive.signature([index['contract'],i,row['original_coefficient_sha256']])
                field,ref=archive.arrays(z,s['member']['member'],s['member']['sha256'])
                with field:
                    x,g=field['x'],field['g']
                    require(ref==s['member'] and int(field['iteration'])==s['iteration']==80 and
                            s['source']=='G3' and str(field['contract'])==row['contract']==control and
                            x.shape==g.shape==(3045,) and radial.digest(x)==s['x'] and radial.digest(g)==s['g'],
                            'Different already saved candidate state')
                    projected=D.T@g
                    target=float(curveplan['C0_mm']*(1.-i/24.))
                    actual=off+A@x
                    item=dict(field=s,current_source='G3',target_C_mm=target,target_S_mm=0.,
                              constraint_error_mm=float(np.max(abs(actual-[target,0.]))),projected_inf=float(np.max(abs(projected))),
                              projected_l2=float(np.linalg.norm(projected)),pose_inf=float(np.max(abs(model.gauge@x))),
                              actual_C_S_mm=actual.tolist(),stationary_on_both_sources=False)
                    report['controls'][str(i)]=item
                name='fields/i%02d/sources/G3-128-%s.npz'%(i,s['x'])
                item['source_available']=name in names
                if name not in names:
                    continue
                bank,bref=archive.arrays(z,name)
                with bank:
                    expected=peaks.shared.joint.coords.column.chord.data.history.nested.signature(
                        dict(state=dict(source=control,x=s['x']),rule=rule.meta,blocks=terms))
                    done=int(bank['done'])
                    require(str(bank['contract'])==expected and 0<done<=328 and bank['gradient'].shape==(3045,) and
                            bank['energy'].shape==(2,) and bank['peak'].shape==(3,) and
                            np.isfinite(bank['energy']).all() and np.isfinite(bank['peak']).all(),
                            'Different original G3 source or strain arrays')
                    item.update(source_member=bref,source_contract=expected,completed_blocks=done,total_blocks=328)
                    if done!=328:
                        continue
                    require(radial.digest(bank['gradient'])==s['g'] and
                            abs(float(sum(bank['energy']))-s['energy_J'])<1e-14,'Different measured force or candidate energy')
                    m,b=map(float,bank['energy'])
                    v=dict(membrane_J=m,bending_J=b,total_J=m+b,
                        **dict(zip(('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'),
                                   map(float,bank['peak']),strict=True)))
                    item['G3']=v
                    item['difference_from_accepted_G3']={k:{name:v[name]-val for name,val in s0['G3'].items()}
                                                         for k,s0 in references.items()}
    except Exception as exc:
        import traceback
        report['read_error']=dict(error=str(exc),trace=traceback.format_exc()[-2000:])
    finally:
        path.unlink(missing_ok=True)
        radial.save(dst,report)


def run(a,p,tmp):
    require(radial.sha(Path(peaks.__file__))==p['material_solver'][1],'Different material solver')
    index=peaks.curve.inputs.document(a,p['source_index'])
    third=peaks.curve.inputs.document(a,p['third_state'])
    require(index['resumed_plan']==p['original_plan'] and index['original_control_index']==p['original_index'] and
            index['original_bank']==[0,2,3,4,5,24] and index['selected_priority']==[3,4,0]
            and index['unresolved_requested_controls']==[3] and set(index['stationary_controls'])=={0,4}
            and index['controls']['3']['sha256']==p['third_state']['sha256'] and index['controls']['3']['current']==third['current']
            and index['controls']['3']['qualified']==third['qualified']==False and index['physical_archive']==p['archive'],
            'Different measured third control or prior stationary endpoints')
    physical=peaks.curve.inputs.document(a,p['original_plan'])
    require(physical['degree']==90 and physical['priority']==[3,4,0] and physical['maximum_actions']==24 and
            physical['control_index']==index['original_control_index'],'Different original physical plan')
    def recover(child,folder,idx,diag,chosen,sha):
        return restore(child,folder,idx,diag,chosen,sha,index,third)
    def screen(case,D,off,A,model,rules):
        saved_candidates(case,a,p,index,D,off,A,model,rules,tmp)
    solve=peaks.translate(peaks.run,[
        ('        correction=SimpleNamespace(**vars(corr))',
         '        screen(case,D,off,A,model,rules)\n        correction=SimpleNamespace(**vars(corr))')],
        recover=recover,screen=screen)
    return solve(a,dict(physical,priority=[3]),tmp)


if __name__=='__main__':
    peaks.bind(peaks.shared.held.joint.main,run=run)()
