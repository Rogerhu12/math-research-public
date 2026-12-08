"""Read one actual 657-coordinate continuation with measured quadratic radius feedback."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import contact_H080_soft_sync90_657_continue_with_measured_direction_model_quality_4f20805d as producer

HERE = Path(__file__).resolve()
SCHEMA = 'q151-read-h080-657-measured-radius-continuation-v1'
OLD_READER = '0469c139fd57b912077f0080e10b38b6adc11523b685c316b6fe83779c8d4047'
OUT = 'actual_H080_soft_sync90_657_middle_membrane_field_and_measured_radius.json'
check = producer.check


def quality_records(z, previous, base, inner, policy_helper, p, ref, result, stage):
    names=set(z.namelist())
    root=inner.WORK+'/surface_search/'
    quality_root=inner.WORK+'/direction_model_quality/'
    directions={}
    rows=[]
    accounted=set()
    accepted=result.get('accepted_updates',[])
    thresholds=json.loads(producer.signed(p['radius_policy']))
    for path in sorted(n for n in names if n.startswith(root) and n.endswith('/direction.npz')):
        i=int(path.split('/')[-2])
        body,src=base.member(z,path)
        meta, (_,_,g,delta)=inner.array_file(body,('x','d','g','delta'))
        directions[i]=meta
        model=meta.get('measured_radius_model')
        if model is None:
            check(path in previous, 'New direction lacks its measured unshifted model')
            rows.append(dict(i=i,direction=src,mode='inherited original radius',trials=[]))
            continue
        producer.check_model(model,p,ref,meta,inner.raw(delta))
        check(inner.raw(g)==model['g'],'Different source gradient in the saved direction')
        item=dict(i=i,direction=src,mode=model['mode'],proposal=model,trials=[])
        prefix=path.rsplit('/',1)[0]+'/decision_'
        for name in sorted(n for n in names if n.startswith(prefix) and n.endswith('.json')):
            dec,dref=base.document(z,name)
            alpha=dec['alpha']
            target=quality_root+str(i)+'/trial_'+float(alpha).hex()+'.json'
            if target not in names:
                # Decision is saved before recording its model; the current
                # uncommitted direction can be interrupted between those writes.
                check(i==len(accepted),'Committed direction lost its measured-radius decision')
                item['trials'].append(dict(decision=dref,feedback=None))
                continue
            measured,measured_ref=base.document(z,target)
            expected=producer.feedback_value(policy_helper,thresholds,model,meta,dec)
            expected.update(i=i,alpha=alpha,dir_sha256=src[2],decision_sha256=dref[2])
            check(measured==expected,'Different actual reduction, quadratic prediction or radius bookkeeping')
            accounted.add(target)
            item['trials'].append(dict(decision=dref,feedback=measured_ref,record=measured))
        rows.append(item)
    check(accounted=={n for n in names if n.startswith(quality_root) and not n.endswith('/')},
          'Unowned measured-radius decision')
    for row in rows:
        i=row['i']
        if i>=len(accepted) or row['mode']=='inherited original radius':
            continue
        selected=[t['record'] for t in row['trials'] if t.get('record',{}).get('accepted')]
        next_radius=(directions[i+1]['radius'] if i+1 in directions else result['accepted_state']['radius'])
        check(len(selected)==1 and selected[0]['next_radius']==next_radius,
              'Different radius committed after the measured decision')
    return dict(measured_directions=sum(r['mode']!= 'inherited original radius' for r in rows),
                inherited_directions=sum(r['mode']=='inherited original radius' for r in rows),
                measured_decisions=len(accounted), records=base.pages(stage,'H080_657_direction_quality_',rows),
                curvature_source='Unshifted quadratic form recorded by the physical producer at proposal creation',
                independent_full_matrix_reconstruction=False)


def write_result(a,p,outer,inner,base,physical,parent,original,arc,stage,folder):
    actual=p['physical_plan'];previous=p['previous_restore']
    result=dict(schema=SCHEMA,physical_plan=actual,physical_job=p['physical_job'],archive=arc,
                request=p['expected_execution'],inner_plan=outer['inner_plan'],inner_worker=outer['inner_worker'],
                previous_restore=previous,read_complete=False,restore_to_use=previous,continuation=None,
                new_source_integrations=0,new_equilibria=0)
    with inner.archive(folder,'actual657.zip',arc) as z:
        if producer.STOP in z.namelist():
            result['outer_stop'],result['outer_stop_source']=base.document(z,producer.STOP)
        if producer.ORIGIN not in z.namelist():
            result['stage']='No measured-radius producer origin registered'
            return result
        mark,src=base.document(z,producer.ORIGIN)
        job=json.loads(producer.signed(p['physical_job']))
        check(mark==producer.marker(outer,actual,previous,arc['run_id'],1,arc['source_commit'],job['name']),
              'Different actual measured-radius producer')
        proof=dict(entry=outer['entry'],plan=actual,job=p['physical_job'],origin=src,execution=p['expected_execution'])
        result['measured_radius_producer']=proof
        # All arrays, material owners and the actual inner marker belong to this
        # unchanged inner plan; the physical job and ZIP above are the outer's.
        numeric=dict(p,physical_plan=outer['inner_plan'])
        inherited=set()
        old_coverage=base.old_work_coverage
        def covered(old,new,prev,section,params):
            checked=old_coverage(old,new,prev,section,params)
            producer.prior_origin(old,prev,outer,actual)
            inherited.update(inner.work_names(old))
            return checked
        with patch.object(base,'old_work_coverage',covered):
            data=base.receive(z,stage,numeric,physical,parent,original,arc,folder)
        check(data['physical_plan']==outer['inner_plan'] and data['physical_job']==p['physical_job'] and
              data['archive']==arc and data['new_source_integrations']==data['new_equilibria']==0,
              'Different numerical readback or provenance')
        data['inner_plan']=data.pop('physical_plan')
        data['inner_origin']=data.pop('physical_origin')
        result['physical_origin']=src
        result.update(data)
        result['schema']=SCHEMA
        if not result['read_complete']:
            return result
        result['radius_feedback']=quality_records(z,inherited,base,inner,producer.script(outer['radius_helper']),
                                                  outer,actual,result,stage)
        if result.get('continuation'):
            restore=stage/base.RESTORE
            receipt=json.loads(restore.read_bytes())
            check(receipt['entry']==outer['inner_worker'] and receipt['plan']==outer['inner_plan'] and
                  receipt['archive']==arc, 'Different verified workspace restoration')
            receipt['measured_radius_producer']=proof
            inner.save(restore,receipt)
            result['continuation']=[base.RESTORE,restore.stat().st_size,inner.digest(restore)]
        result.pop('restore_to_use',None)
    return result


def run(a):
    own=producer.actual(a.plan,a.plan_sha256)
    p=json.loads(producer.signed(own))
    check(p['schema']==SCHEMA and p['entry']==[HERE.relative_to(producer.BASE).as_posix(),
          producer.digest(HERE.read_bytes())] and p['producer']==[
          producer.HERE.relative_to(producer.BASE).as_posix(),producer.digest(producer.HERE.read_bytes())] and
          p['original_reader'][1]==OLD_READER and p['previous_restore'] and p['archive'] and
          p['physical_job'] and p['expected_execution'],'Different or unbound measured-radius archive request')
    outer=producer.plan(p['physical_plan'])
    check(outer['entry']==p['producer'],'Different outer physics')
    inner=producer.script(outer['inner_worker'])
    base=producer.script(p['original_reader'])
    physical,parent,original=inner.inputs(outer['inner_plan'])
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with patch.object(base,'w',inner), TemporaryDirectory(dir=a.grid_dir) as tmp:
        arc=base.check_job(p,outer)
        folder=Path(tmp);stage=folder/'verified';stage.mkdir()
        try:
            result=write_result(a,p,outer,inner,base,physical,parent,original,arc,stage,folder)
            inner.save(stage/OUT,result)
        except Exception as exc:
            inner.save(a.out/OUT,dict(schema=SCHEMA,physical_plan=p['physical_plan'],physical_job=p['physical_job'],
                archive=arc,request=p['expected_execution'],read_complete=False,continuation=None,
                restore_to_use=p['previous_restore'],new_source_integrations=0,new_equilibria=0,
                error=dict(type=type(exc).__name__,message=str(exc))))
            raise
        for src in sorted(stage.glob('*.json'),key=lambda path:(path.name==base.RESTORE,path.name==OUT,path.name)):
            dest=a.out/src.name
            temporary=dest.with_suffix('.tmp')
            temporary.write_bytes(src.read_bytes())
            temporary.replace(dest)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
