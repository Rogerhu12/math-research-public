"""Read retained H080 neighbour states and ordered material work from the actual physical archive."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from math import fsum
import os
from pathlib import Path
import re
import traceback
from zipfile import ZipFile

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

BASE=io.BASE
HERE=Path(__file__).resolve()
ACTUAL='actual_H080_neighbour_new_coordinates_field_and_material_searches.json'
RESTORE='restore_H080_neighbour_new_coordinates_field_and_material_searches.json'


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


class Archive:
    def __init__(self,z):
        self.z=z
        self.names=set(z.namelist())
        io.require(len(self.names)==len(z.namelist()),'Duplicate physical ZIP member')
        self.read={}
        for n in self.names:
            io.safe(n.rstrip('/'))

    def data(self,n):
        item=self.z.getinfo(n)
        cap=100000 if n.endswith('.json') else 5000000
        io.require(item.file_size<cap,'Oversized generated work '+n)
        data=self.z.read(item)
        self.read[n]=[n,len(data),sha256(data).hexdigest()]
        return data

    def doc(self,n):
        return json.loads(self.data(n))

    def npz(self,n):
        with np.load(BytesIO(self.data(n)),allow_pickle=False) as arr:
            return {k:arr[k].copy() for k in arr.files}

    def checked(self,root,row):
        name,n,h,rx,shape=row
        values=self.npz(root+name)['values']
        io.require(self.read[root+name][1:]==[n,h] and raw(values)==rx and list(values.shape)==shape,
                   'Different coordinate payload '+name)
        return values


def retained_archives(b,p):
    out={}
    for label,reg in p['archives'].items():
        root='physical_inputs/'+str(reg['archive_id'])+'/'
        index=root+'index.json'
        if index not in b.names:
            out[label]=dict(complete=False,source=reg)
            continue
        item=b.doc(index)
        io.require(item['source']==reg,'Different original ZIP source')
        h=sha256()
        total=0
        for i,row in enumerate(item['parts']):
            name,n,file_sha,offset,payload_sha=row
            io.require(name=='%04d.npz'%i and offset==total,'Nonconsecutive archive bytes')
            v=b.npz(root+name)['archive_bytes']
            io.require(b.read[root+name][1:]==[n,file_sha] and v.dtype==np.uint8 and
                       v.shape==(min(io.CHUNK,reg['archive_bytes']-total),) and raw(v)==payload_sha,
                       'Different ZIP-byte container')
            h.update(v.tobytes())
            total+=len(v)
        io.require(total==reg['archive_bytes'] and h.hexdigest()==reg['archive_sha256'],
                   'Different complete preserved archive')
        acquisition=item['actual_acquisition']
        io.require(acquisition['original_zip_bytes_verified'] is True,'Missing full ZIP verification')
        if acquisition['delivery']=='reconstructed_from_signed_backup_chunks':
            bind=p['preserved'][label]
            io.require(acquisition['actual_container_verified'] is True and acquisition['backup']==bind['backup'] and
                       acquisition['backup_receipt']==bind['receipt'],'Different backup/receipt delivery')
        out[label]=dict(complete=True,source=reg,index=b.read[index],parts=len(item['parts']),
                        delivery=acquisition['delivery'])
    return out


def coordinates(b):
    record=b.doc('coordinates/frame.json')
    Zrec=b.doc('coordinates/base.json')
    Z=np.concatenate([b.checked('coordinates/',r) for r in Zrec['parts']])
    original=record['coordinate_parts']
    B=b.checked('coordinates/',original['pressure_B'])
    C=b.checked('coordinates/',original['pressure_C'])
    known=b.checked('coordinates/',original['original_known24'])
    Q=np.zeros((3027,3021))
    Q[:2967,:2961]=Z
    Q[2979:3015,2961:2997]=B
    Q[:,-24:]=known
    io.require(raw(Z)==Zrec['sha256']==record['base'] and raw(B)==record['pressure_local']
               and raw(C)==record['original_pressure_coupling'] and raw(known)==record['known24']
               and raw(Q)==record['Q'] and record['installed_original_W'] is False and
               record['physical_rows']==[2967,12,36,6,6] and record['allowed_columns']==[2961,36,12,6,6],
               'Different new coordinate matrix or physical row order')
    return record,Q


def stationarity(ob):
    proof=ob['original_scale']
    if proof['supported']:
        values=list(proof['groups'].values())
        io.require(values and proof['original_scale_bound']==max(values) and
                   np.isfinite(values).all(),'Different old-scale residual value')
    else:
        io.require(proof['original_scale_bound'] is None,'Unsupported original-scale claim')
    passed=bool(proof['supported'] and proof['original_scale_bound']<=2e-5 and ob['proper_pose']
                and ob['constraint_residual']<1e-7)
    io.require(ob['original_scale_stationary'] is passed,'Different physical stationary status')
    return passed


def close_states(b,case,frame,Q,first):
    ptr=b.doc('search/current.json')
    history=[]
    seen=set()
    state=ptr['sha256']
    idx=ptr['index']
    current=None
    while True:
        io.require(idx>=0 and state not in seen,'Invalid accepted-state ancestry')
        name='search/states/'+state+'.npz'
        data=b.npz(name)
        m=json.loads(data['metadata'].item())
        x,d,gs,gc,gd,physical,travel=(data[k] for k in ('x','d','gs','gc','gd','physical','travel'))
        ob=m['observed']
        io.require(b.read[name][2]==state and m['index']==idx and x.shape==(3027,) and d.shape==(2,)
                   and gs.shape==gc.shape==physical.shape==(3027,) and gd.shape==travel.shape==(2,)
                   and np.isfinite(physical).all() and np.isfinite(travel).all() and
                   [raw(x),raw(d),raw(gs)]==[m['x'],m['d'],m['gs']]==
                   [ob['x_sha256'],ob['d_sha256'],ob['shell_gradient']] and
                   ob['operator_identity']==frame['operator'] and raw(gc)==ob['contact_gradient'] and
                   raw(gs+gc)==raw(physical)==ob['physical_total'] and raw(gd+d)==raw(travel)==ob['travel_total'],
                   'Different accepted physical field or same-point total force')
        passed=stationarity(ob)
        if current is None:
            io.require(ptr['member']=='states/'+state+'.npz' and ptr['parent']==m['parent']
                       and ptr['bytes']==b.read[name][1],'Different current pointer')
            current=dict(source=b.read[name],x=m['x'],d=m['d'],shell_gradient=m['gs'],actual=ob,
                         original_scale_stationary=passed,accepted_new_steps=idx)
        if idx==0:
            origin=case['current']
            io.require(m['parent'] is None and [m['x'],m['d']]==origin['point'] and
                       m['gs']==origin['saved_shell_gradient']['raw'] and
                       m['u']==origin['saved_shell_gradient']['energy_Nmm'] and m['decision']['source']==first and
                       m['decision']['old_candidate_group']==case['current_joint_trial_group'] and
                       m['decision']['old_work_reused_for_new_coordinates'] is False,'Different inherited physical seed')
            break
        choice=m['decision']
        parent=m['parent']
        pfile='search/states/'+parent+'.npz'
        prev=b.npz(pfile)
        pm=json.loads(prev['metadata'].item())
        io.require(b.read[pfile][2]==parent and choice['parent']==parent and pm['index']==idx-1,'Different accepted parent')
        dv=b.npz('search/'+io.safe(choice['direction_member']).as_posix())
        dm=json.loads(dv['metadata'].item())
        delta=dv['delta']
        disp=dv['displacement']
        # The original physical work is measured using the saved displacement. A readback does not
        # require a new BLAS invocation to reproduce its last-bit summation across machines.
        io.require(delta.shape==(3023,) and disp.shape==(3027,) and raw(disp)==dm['physical_displacement'] and
                   raw(delta)==dm['delta']==choice['direction_sha256'] and dm['owner']['state']==parent and
                   dm['owner']['operator']==frame['operator'] and dm['owner']['physical']==raw(prev['physical'])
                   and dm['owner']['fingers']==raw(prev['travel']),'Different signed descent origin')
        dn='search/'+io.safe(choice['decision_member']).as_posix()
        r=b.doc(dn)
        t=choice['alpha']
        selected=choice['selected']
        measure=r['responses'][selected]
        io.require(b.read[dn][2]==choice['decision_sha256'] and r['selected']==selected and
                   r['owner']['parent']==parent and r['owner']['operator']==frame['operator'] and
                   r['owner']['direction']==dm['delta'] and measure['endpoint']==[m['x'],m['d']]
                   and measure['alpha']==t and measure['eligible'] is True and
                   measure['physical_total']==ob['physical_total'] and measure['travel_total']==ob['travel_total']
                   and dm['slope_Nmm']==choice['slope_Nmm']<0 and measure['armijo_Nmm']==1e-4*t*dm['slope_Nmm']
                   and measure['energy_Nmm']/1000==ob['total_potential_J'] and measure['work_Nmm']<0 and
                   len(measure['work_components_Nmm'])==4 and fsum(measure['work_components_Nmm'])==measure['work_Nmm'] and
                   measure['work_Nmm']<=measure['armijo_Nmm']<0,
                   'Different recorded physical decision or selected point')
        # Independently bind the two scalar material differences to the actual paired-tile archive.
        work=b.npz(dn.rsplit('/',1)[0]+'/work.npz')
        md=json.loads(work['metadata'].item())
        io.require(md['identity']['paired']['parent']==parent and md['identity']['group']==r['owner']
                   and md['done']==md['identity']['schedule_length'] and raw(work['work'])==md['payload']['work']
                   and list(map(fsum,work['work'][selected].T))==measure['work_components_Nmm'][:2]
                   and raw(work['G'][selected])==m['gs'],'Different accepted paired material work/derivative')
        # Cross-run summation order can differ. Bound these audit roundoffs component by component.
        eps=np.finfo(float).eps
        dcheck=Q@delta[:-2]
        allowance=4*eps*Q.shape[1]*(np.abs(Q)@np.abs(delta[:-2]))+np.finfo(float).tiny
        sc=float(prev['physical']@disp+prev['travel']@delta[-2:])
        se=4*eps*len(disp)*(np.abs(prev['physical'])@np.abs(disp)+np.abs(prev['travel'])@np.abs(delta[-2:]))
        io.require(np.all(np.abs(dcheck-disp)<=allowance) and abs(sc-dm['slope_Nmm'])<=se+np.finfo(float).tiny,
                   'Different saved physical displacement or its work')
        history.append(dict(index=idx,source=b.read[name],parent=parent,decision=b.read[dn],
                            alpha=t,physical_work_Nmm=measure['work_Nmm'],slope_Nmm=dm['slope_Nmm'],
                            old_scale_bound=ob['original_scale']['original_scale_bound']))
        seen.add(state)
        idx-=1
        state=parent
    return current,list(reversed(history))


def tile_records(b,frame):
    result=[]
    for name in sorted(b.names):
        if not ((name.startswith('search/step_') or name.startswith('verification/g')) and name.endswith(('/tiles.npz','/work.npz'))):
            continue
        data=b.npz(name)
        m=json.loads(data['metadata'].item())
        owner=m['identity']
        group=owner['group']
        states=owner['state_sha256']
        done=m['done']
        total=owner['schedule_length']
        n=len(states)
        io.require(group['operator']==frame['operator'] and 0<=done<=total and type(done) is int and
                   data['G'].shape==(n,3027) and data['U'].shape==(n,2) and
                   data['area'].shape==data['valid'].shape==(n,) and data['lo'].shape==data['hi'].shape==(n,3) and
                   set(m['payload'])==({'G','U','area','valid','lo','hi','work'} if name.endswith('/work.npz') else
                                        {'G','U','area','valid','lo','hi'}) and
                   all(raw(data[k])==h for k,h in m['payload'].items()),'Different scalar material cursor')
        if name.endswith('/work.npz'):
            io.require(owner['paired']['group']==group and data['work'].shape==(n,2,2),
                       'Different signed compensated material work')
        if name.startswith('search/'):
            io.require(states==[v[0] for v in group['points']] and len(group['alphas'])==n,
                       'Different working material trial coordinates')
        else:
            io.require(n==1 and states==[group['x']],'Different independent-field source')
        result.append(dict(member=b.read[name],owner=group,done=done,total=total,payload=m['payload']))
    return result


def pages(path,prefix,rows):
    path.mkdir(parents=True,exist_ok=True)
    groups=[]
    part=[]
    for r in rows:
        if part and len(json.dumps(part+[r],separators=(',',':')).encode())>65000:
            groups.append(part)
            part=[]
        part.append(r)
    if part:
        groups.append(part)
    refs=[]
    for i,group in enumerate(groups):
        name=prefix+'_%04d.json'%i
        io.save(path/name,dict(records=group))
        refs.append([name,(path/name).stat().st_size,io.digest(path/name)])
    return refs


def run(a):
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=io.doc(request)
    io.require(q['entry']==[HERE.relative_to(BASE).as_posix(),io.digest(HERE)] and
               q['physical_job'] and q['expected_execution'] and q['archive'],'Missing actual physical archive binding')
    p=io.doc(q['physical_plan'])
    io.FIXED={row['path']:row for row in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_source'
    arc=q['archive']
    job=io.doc(q['physical_job'])
    io.require(q['expected_execution']==[arc['run_id'],arc['job_id'],arc['source_commit']]
               and job['script']==Path(p['entry'][0]).name and
               q['solver_step'] in ('success','failure'),'Different real physical execution')
    transport=io.module(p['transport'])
    path,_,_=transport.backup_file(io.spec(arc),a.grid_dir/'physical')
    case=io.doc(p['current'])
    case=case.get('actual',case)
    report=dict(schema='q151-H080-neighbour-coordinate-readback-v1',reader=request,physical=q['physical_plan'],
                physical_job=q['physical_job'],execution=q['expected_execution'],solver_step=q['solver_step'],
                original_archive=arc,old_field=p['current'],archive_read_complete=False,current=None,
                previous_group=case['current_joint_trial_group'],terminal=None,case_wide_scientific_acceptance=None)
    try:
        with ZipFile(path) as z:
            b=Archive(z)
            mark=b.doc(io.ORIGIN)
            expect=io.producer(q['physical_plan'],arc['run_id'],arc['source_commit'],mark['run_attempt'])
            io.require(mark==expect and mark['job']==q['physical_job'] and arc['archive_name']==
                       'q151-extension-%d-%d-%s'%(mark['run_id'],mark['run_attempt'],mark['case']),
                       'Different complete physical producer identity')
            report['physical_inputs']=retained_archives(b,p)
            report['stop']=b.doc('H080_neighbour_coordinates_stop.json') if 'H080_neighbour_coordinates_stop.json' in b.names else None
            if 'coordinates/frame.json' in b.names:
                frame,Q=coordinates(b)
                report['coordinates']=frame
                if 'coordinates/original_scale_support.json' in b.names:
                    initial=b.doc('coordinates/original_scale_support.json')
                    io.require(initial['operator']==frame['operator'] and initial['source']==p['original_residual'],
                               'Different old-scale support provenance')
                    report['original_scale_support']=initial
                if 'search/current.json' in b.names:
                    io.require(all(v['complete'] for v in report['physical_inputs'].values()),
                               'Physical search has an incomplete input delivery')
                    current,history=close_states(b,case,frame,Q,p['current'])
                    report['current']=current
                    report['accepted']=pages(a.out,'H080_new_coordinate_accepted',history)
                    report['material']=pages(a.out,'H080_new_coordinate_material',tile_records(b,frame))
                if 'verification/measurements.json' in b.names:
                    end=b.doc('verification/measurements.json')
                    cur=report['current']
                    io.require(cur and cur['original_scale_stationary'] and end['terminal']['endpoint_sha256']==cur['source'][2]
                               and [end['x'],end['d']]==[cur['x'],cur['d']] and
                               end['operator']==frame['operator'],'Different verification field')
                    for tag,r in end['independent_sources'].items():
                        io.require(r['actual']['source_rule']==tag and r['owner']['endpoint']==cur['source'][2],
                                   'Different independent source owner')
                        stationarity(r['actual'])
                        fields=b.npz('verification/'+tag+'/forces.npz')
                        io.require(b.read['verification/'+tag+'/forces.npz'][2]==r['forces_sha256'] and
                                   raw(fields['physical_total'])==r['actual']['physical_total'] and
                                   raw(fields['travel_total'])==r['actual']['travel_total'] and
                                   raw(fields['shell_gradient'])==r['actual']['shell_gradient'],
                                   'Different independent source forces')
                    refs={}
                    for field,prefix in (('independent_sources','source'),('face_grids','face')):
                        refs[field]={}
                        for tag,row in end[field].items():
                            io.require(re.fullmatch(r'[a-z0-9]+',tag),'Unexpected source or face name')
                            name='H080_neighbour_'+prefix+'_'+tag+'.json'
                            io.save(a.out/name,row)
                            refs[field][tag]=[name,(a.out/name).stat().st_size,io.digest(a.out/name)]
                    report['terminal']=dict({k:v for k,v in end.items() if k not in
                                             ('primary','independent_sources','face_grids')},**refs)
            report['archive_read_complete']=True
        io.save(a.out/ACTUAL,report)
        location='results/runs/'+os.environ['GITHUB_RUN_ID']+'/extension-'+os.environ['GITHUB_RUN_ATTEMPT']+'-'+q['reader_case']+'/output/'+ACTUAL
        io.save(a.out/RESTORE,dict(physical_plan=q['physical_plan'],physical_job=q['physical_job'],
                    archive=arc,readback=[location,io.digest(a.out/ACTUAL)],
                    continued=dict(plan=q['physical_plan'],job=q['physical_job'],archive=arc,
                                   readback=[location,io.digest(a.out/ACTUAL)]),current=report['current']['source'] if report['current'] else None))
    except Exception as error:
        report.update(archive_read_complete=False,error=type(error).__name__+': '+str(error))
        io.save(a.out/ACTUAL,report)
        raise


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    run(args)
