"""Read the signed work and the original F51 projections at the single embedded parent."""
import argparse
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
import os
from pathlib import Path
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H060-F51-embedded-4197-point-read-v1'
PHYSICAL=["scripts/measure_H060_F51_embedded_4197_forces_with_the_signed_material_cursor_4f20805d.py","e0be361829ce30d2fc7809c41f1511444933bba6c19c987e9a7c09986cf5f52e"]
ACTUAL='actual_H060_F51_original_allowed_forces_at_the_embedded_point.json'
RESTORE='restore_H060_F51_same_point_material_work.json'


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def run(a):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import raw
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    check(sha256(a.plan.read_bytes()).hexdigest()==a.plan_sha256,'Different reader request')
    p=json.loads(a.plan.read_bytes())
    check(p['entry']==[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()] and
          p['schema']==SCHEMA and p['physical_entry']==PHYSICAL and p['reader_case']==os.environ['CASE'],
          'Different actual reader')
    path=BASE/PHYSICAL[0]
    check(sha256(path.read_bytes()).hexdigest()==PHYSICAL[1],'Different physical source')
    w=import_module(path.stem)
    check(Path(w.__file__).resolve()==path.resolve(),'Different imported physical module')
    dr=w.module(w.DRIVER)
    q=w.request(p['physical_request'])
    h=w.signed(q['saved_519'])
    old=w.signed(w.signed(q['stage_request'])['completed_4197_receipt'])
    diag=w.signed(q['replay'])['sequences']['z_x0_x1']
    arc=p['archive']
    check(p['expected_execution']==[arc['run_id'],arc['job_id'],arc['source_commit']] and
          p['solver_step'] in ('success','failure'),'Unbound real producer execution')
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as files
    job=files.recover.metadata('/actions/jobs/'+str(arc['job_id']))
    steps=[v for v in job['steps'] if v['name']=='Run the requested shell calculation']
    check(job['id']==arc['job_id'] and job['run_id']==arc['run_id'] and job['head_sha']==arc['source_commit'] and
          len(steps)==1 and steps[0]['status']=='completed' and steps[0]['conclusion']==p['solver_step'],
          'Different completed physical job or solver-step status')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with ZipFile(w.registered_zip(dr,arc,a.grid_dir)) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate scientific archive member')
        mark=json.loads(z.read(w.MARK))
        check(mark==w.producer(p['physical_request'],arc['run_id'],arc['source_commit'],mark['attempt']) and
              mark['job']==p['physical_job'] and arc['archive_name']=='q151-extension-%s-%s-%s'%(mark['run_id'],mark['attempt'],mark['case']),
              'Different official producer or archive')
        check(mark['case']==job['name'] and job.get('run_attempt',mark['attempt'])==mark['attempt'],
              'Different official physical case or attempt')
        rb=z.read(w.RESULT)
        report=json.loads(rb)
        check(report['producer']==mark and report['accepted_displacement_updates']==report['new_equilibria']==0,
              'Different field or unexpected displacement update')
        ib=z.read(w.INVENTORY)
        items=json.loads(ib)
        table={r['member']:r for r in items}
        owned={n for n in z.namelist() if n.startswith(('point_inputs/','F51/','point_measurements/')) and n.endswith(('.json','.npz'))}
        check(len(table)==len(items) and set(table)==owned,'Incomplete numerical inventory')
        for n,v in table.items():
            w.member(z,n,v['sha256'],v['bytes'])
        def arrays(name):
            v=table[name]
            with np.load(BytesIO(w.member(z,name,v['sha256'],v['bytes'])),allow_pickle=False) as f:
                return {k:f[k].copy() for k in f.files}
        stage_request=w.signed(q['stage_request'])
        chart=w.chart_specs(w.signed(stage_request['native_capture']))
        restored_chart=[]
        for key,spec in chart.items():
            names=['point_inputs/capture/'+n for n in w.chart_names(key)]
            if all(n in table for n in names):
                w.chart_array(key,spec,[w.member(z,n,table[n]['sha256'],table[n]['bytes']) for n in names])
                restored_chart.append(key)
        missing_chart=sorted(set(chart)-set(restored_chart))
        initial=w.signed(q['saved_519_catalog'])
        primary=h['incremental_work']['g5t8192']['member']
        retained=[v for v in initial if v['member']!=primary['member']]
        original='point_inputs/original_4192_checkpoint.npz'
        complete_inputs=all(table.get(v['member'])==v for v in retained) and original in table and table[original]['sha256']==primary['sha256']
        cursors={}
        stage=w.module(w.STAGE)
        for tag in w.RULES:
            name='F51/material/'+tag+'_F51_added_work.npz'
            if name not in table:
                continue
            a0=arrays(name)
            m=json.loads(a0['metadata'].item())
            check(m['owner']['field']==old['accepted']['x'] and m['owner']['frame']==h['geometry']['new_A_W_H0']['W'] and
                  m['owner']['embedded']==h['geometry']['embedded_x'] and
                  m['payload']['totals']==raw(a0['totals']) and a0['totals'].shape==(26,) and
                  0<=m['done']<=m['owner']['schedule'] and (tag!='g5t8192' or m['done']>=4192),
                  'Different signed original tile accumulator')
            cursors[tag]=dict(member=table[name],done=m['done'],total=m['owner']['schedule'],raw=m['payload'])
        if complete_inputs:
            check('g5t8192' in cursors and len(retained)==51,'Missing original material progress')
            if q['continued'] is not None:
                previous=w.signed(q['continued']['readback'])
                for tag,row in previous['cursors'].items():
                    current=cursors.get(tag)
                    check(current and current['done']>=row['done'] and current['total']==row['total'] and
                          (current['done']>row['done'] or current['member']==row['member']),
                          'A retained same-point cursor regressed')
        geom=h['geometry']
        modes=None
        for tag,row in report['sources'].items():
            check(not missing_chart and complete_inputs and tag in cursors and cursors[tag]['done']==cursors[tag]['total'] and
                  row['material']['sha256']==cursors[tag]['member']['sha256'] and row['point']==geom['embedded_x'] and
                  row['travel']==geom['travel'] and row['raw_V24']==geom['mode_member']['payload']['modes'],
                  'Different completed point or tile provenance')
            if modes is None:
                modes=arrays('F51/geometry/'+geom['mode_member']['file'])['modes']
                check(raw(modes)==geom['mode_member']['payload']['modes'] and modes.shape==(4227,24),'Different original added columns')
            obs=old['accepted']['field'] if tag=='g5t8192' else old['current_sources'][tag]['observed']
            forces=row['forces']
            check(table[forces['member']]==forces and row['signed_field_observables']==obs and
                  row['original_parent_projected_inf']==obs['projected_inf'] and obs['proper_pose'] and obs['constraint_residual']<1e-7,
                  'Different signed old field or added-force member')
            v=arrays(forces['member'])
            gs,gc,added=v['full_shell'],v['full_contact'],v['added_projected']
            total=gs+gc
            old_g=old['accepted']['g'] if tag=='g5t8192' else old['cursors'][tag]['payload']['G']
            check(gs.shape==gc.shape==(4227,) and added.shape==(24,) and np.isfinite(total).all() and
                  raw(gs[stage.I])==old_g==row['material']['retained_material_gradient'] and
                  raw(gs[stage.J])==row['material']['added_work'] and
                  [raw(gs),raw(gc),raw(total),raw(total[stage.I]),raw(added)]==
                  [row[k] for k in ('raw_full_shell','raw_full_contact','raw_total','raw_retained_total','raw_added')],
                  'Different source/total force or measured added projection')
            gc_match=raw(gc[stage.I])==diag['traces']['x1']['contact_gradient']
            matched=gc_match and (tag!='g5t8192' or raw(total[stage.I])==diag['total_physical_force'])
            eps=np.finfo(np.float64).eps
            roundoff=4*len(total)*eps*np.sum(np.abs(modes)*np.abs(total[:,None]),axis=0)
            check(np.all(np.abs(modes.T@total-added)<=roundoff) and matched==row['retained_total_action_verified'] and
                  float(np.max(abs(added)))==row['added_projected_inf'],'Different original 24-force calculation')
            up=float(np.max(np.abs(added)+roundoff))
            low=float(np.max(np.maximum(0.,np.abs(added)-roundoff)))
            # The column sums are positive, so allow only an epsilon-scale roundoff in their separate replay.
            check(np.allclose([low,up],[row['added_lower_inf'],row['added_upper_inf']],rtol=4*eps,atol=0),
                  'Different projected residual enclosure')
            upper=max(row['added_upper_inf'],obs['projected_inf'])
            lower=max(row['added_lower_inf'],obs['projected_inf'])
            valid_response=row['observable_agreement']['contact_energy']<2e-10 and row['observable_agreement']['upper_torque']<2e-8
            state=(True if upper<=2e-5 else False if lower>2e-5 else None) if matched and valid_response else None
            check(row['stationary'] is state and row['physical_response_verified']==valid_response and
                  row['projected_inf']==(max(row['added_projected_inf'],obs['projected_inf']) if matched else None),
                  'Different same-point stationarity classification')
        adjacent=report.get('adjacent_common_middle')
        if adjacent is not None:
            seats=adjacent['observed_extrema'];source=report['sources']['g5t4096']
            cell=json.loads(z.read('F51/material/'+seats['checkpoint']))
            check(cell['totals']==cursors['g5t4096']['raw']['totals'] and cell['done']==seats['done']==4436 and
                  cell['minimum']==seats['minimum'] and cell['maximum']==seats['maximum'],
                  'Different common-G5 4221 extrema')
            coarse=max(abs(old['current_sources']['g5t4096']['observed']['quadrature_strain_extrema']['middle_'+k]) for k in ('min','max'))
            fine=max(abs(cell['minimum']),abs(cell['maximum']))
            rel=abs(fine-coarse)/fine if fine else None
            check((adjacent['coarse_4197'],adjacent['fine_4221'],adjacent['relative_to_4221'],adjacent['threshold_satisfied'])==
                  (coarse,fine,rel,rel is not None and rel<=.02) and adjacent['new_source_stationary']==source['stationary'],
                  'Different 4197 to 4221 common-G5 comparison')
        if report['face'] is not None:
            check(report['face']['grid']==[96,512] and set(report['face'])=={'grid','extrema','envelope'} and
                  report['stationary_all_rules'] and report['same_field_sources_and_grid_present'] and
                  set(report['sources'])==set(w.RULES) and all(v['stationary'] is True for v in report['sources'].values()),
                  'Incomplete same-field source or face claim')
        failure=json.loads(z.read('H060_same_point_stop.json')) if 'H060_same_point_stop.json' in z.namelist() else None
        result=dict(schema=SCHEMA,verified_archive_read=True,archive=arc,producer=mark,physical_solver_step=p['solver_step'],
                    original_registration=q['stage_request'],original_point_readback=q['saved_519'],original_4197_readback=w.signed(q['stage_request'])['completed_4197_receipt'],
                    original_F27_chart=dict(required=len(chart),reconstructed=len(restored_chart),missing=missing_chart,
                                            complete=not missing_chart,source=stage_request['native_capture']),
                    historical_52_members_accounted_for=complete_inputs,cursors=cursors,report=report,stop=failure,
                    saved_inventory=dict(member=w.INVENTORY,bytes=len(ib),sha256=sha256(ib).hexdigest()),
                    measured_member=dict(member=w.RESULT,bytes=len(rb),sha256=sha256(rb).hexdigest()),
                    reader_request=ref,new_material_integrations_by_reader=0,accepted_displacement_updates=0)
        w.save(a.out/ACTUAL,result)
        if complete_inputs:
            prefix='results/runs/%s/extension-%s-%s/output/'%(os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT'],os.environ['CASE'])
            w.save(a.out/RESTORE,dict(request=p['physical_request'],archive=arc,
                   readback=[prefix+ACTUAL,w.digest(a.out/ACTUAL)],inventory=result['saved_inventory']))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
