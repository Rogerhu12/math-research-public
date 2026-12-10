"""Verify every measured native tile in a lane and expose reusable, ordered, disjoint spans."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
PHYSICAL=['scripts/measure_H060_F51_consecutive_paired_material_spans_in_one_original_stream_4f20805d.py','cfd7d5d4c6f1621c4da945aed7a0d97a0f6d309c6d81f5b43a77a4e02358bb39']
worker=io.module(PHYSICAL)
helper=io.module(worker.BANK)
direct=worker.direct
tiles=helper.tiles
basic=io.module(direct.SCHEDULE_READER)
ACTUAL='actual_H060_original_material_lane_and_verified_tile_banks.json'
RESTORE='restore_H060_original_material_lane_and_verified_tile_banks.json'
FAILURE='H060_original_material_lane_read_stop.json'
LOOSE=re.compile(helper.PRIVATE+r'/span_([0-9]{4})/paired_contributions/tile_([0-9]{4})\.npz\Z')


def verify_inputs(z,ref,q,plan,numerical):
    original=direct.original_stream(plan['original_stream_reference'],q)
    prior=io.doc(numerical['continued']['readback'])
    proof,member=basic.actual(z,worker.PROOF)
    regs=[prior['current']['source'],q['physical_inputs']['direction'],q['parent']['work'],q['physical_inputs']['current']]
    bodies=[basic.verified(z,r) for r in regs]
    _,points,key,anchor,identity=direct.inputs(q,prior,*bodies)
    with np.load(BytesIO(bodies[2]),allow_pickle=False) as f:
        mask=f['valid'].tolist()
    io.require(anchor['source']==numerical['paired_tensor'] and tiles.sha(tiles.encoded(identity))==original['group_identity_sha256'],
               'Different physical group or kernel')
    preg=proof['points']
    with np.load(BytesIO(basic.verified(z,preg)),allow_pickle=False) as f:
        values=dict(x1=points[0][0],d1=points[0][1],x2=points[1][0],d2=points[1][1])
        io.require(preg[0]==worker.POINTS and set(f.files)==set(values) and
                   all(f[k].dtype==v.dtype and f[k].shape==v.shape and tiles.raw(f[k])==tiles.raw(v)
                       for k,v in values.items()),'Different actual measured pair')
    expected=dict(schema=direct.ROUTE,plan=ref,full_frame_reference=plan['original_stream_reference'],
            numerical_registration=direct.delegate.original.base.NUMERICAL_PLAN,geometry_constructor=direct.CAPTURE,
            stream_factory=direct.DRIVER,paired_source=numerical['paired_response'],scalar_source=numerical['paired_kernel'],
            tensor=numerical['paired_tensor'],state=regs[0],direction=regs[1],work=regs[2],current=regs[3],
            points=preg,point_raw=key['points'],owner=key,group_identity_sha256=original['group_identity_sha256'],
            schedule=original['schedule'])
    io.require(proof==expected,'Different signed stream input evidence')
    return original,member,mask


def intervals(ordinals):
    groups=[]
    for i in sorted(ordinals):
        if groups and groups[-1][1]==i:
            groups[-1][1]=i+1
        else:
            groups.append([i,i+1])
    return groups


class LooseView:
    def __init__(self,z,name):
        self.z,self.name=z,name
    def read(self,unused):
        return self.z.read(self.name)


def validated_spans(z,p,plan,sections,numerical,who):
    io.require(len(z.namelist())==len(set(z.namelist())),'Duplicate output archive member')
    q=numerical['tile_range']
    original,physical_ref,mask=verify_inputs(z,p['physical_plan'],q,plan,numerical)
    idx,iref=basic.actual(z,helper.INDEX)
    ranges=[x[0]['range'] for x in sections]
    common=dict(schema=worker.SCHEMA,entry=plan['entry'],plan=p['physical_plan'],execution=who,policy=worker.POLICY,
            parent=q['parent'],physical_inputs=q['physical_inputs'],inherited=numerical['continued'],lane=plan['lane'],
            sections=ranges,original_stream_reference=plan['original_stream_reference'],bank_helper=worker.BANK,
            original_schedule=original['schedule'],group_identity_sha256=original['group_identity_sha256'],input_valid=mask)
    io.require(all(idx[k]==v for k,v in common.items()) and isinstance(idx['runtime'],dict) and
               len(idx['banks'])==len({r[0][0] for r in idx['banks']}),'Different registered lane index')
    sref=idx['schedule_member']
    io.require(sref[0]==worker.SCHEDULE and 0<sref[1]<helper.MAX_FILE,'Different schedule member')
    with np.load(BytesIO(basic.verified(z,sref)),allow_pickle=False) as f:
        io.require(set(f.files)=={'rows_utf8'} and f['rows_utf8'].ndim==1 and f['rows_utf8'].dtype==np.uint8,
                   'Different schedule row array')
        source=f['rows_utf8'].tobytes()
    rows=json.loads(source)
    io.require(len(rows)==4436 and tiles.encoded(rows)==source and tiles.sha(source)==original['schedule']['rows_sha256'],
               'Different complete original material schedule')
    sections_by_start={v[0]:v for v in ranges}
    registered={r[0][0]:r for r in idx['banks']}
    seen={}
    verified=[]
    section_times={}
    segments=[]
    shared={}
    def descriptor(first):
        section=sections_by_start[first]
        return dict(execution=who,parent=q['parent'],section=section,schedule=original['schedule'],
                    group_identity_sha256=original['group_identity_sha256'],input_valid=mask,
                    runtime=idx['runtime'],original_helper=helper.ENGINE)
    def verify_piece(i,v):
        owner,_=helper.verify_tile(v,original['group_identity_sha256'],original['schedule'],mask,q['parent'],i)
        io.require([owner['chart'],owner['side'],owner['q'],owner['weights']]==rows[i],
                   'Different original radial ordinate or weight')
    def span(owner,refs,bank_ref,zview,first,last):
        m=dict(first=first,covered_stop=last,files=refs,bank=bank_ref,schedule=owner['schedule'],
               input_valid=mask,group_identity_sha256=owner['group_identity_sha256'])
        segments.append((m,zview))
    for name in sorted(n for n in z.namelist() if n.startswith('material_banks/')):
        if z.getinfo(name).is_dir() or not helper.BANK_NAME.fullmatch(name):
            # Only the atomic temporary is permitted alongside complete scientific banks.
            io.require(z.getinfo(name).is_dir() or Path(name).name.startswith('.') and name.endswith('.writing'),
                       'Unexpected member in lane bank directory')
            continue
        match=helper.BANK_NAME.fullmatch(name);section=sections_by_start[int(match.group(1))]
        io.require(0<z.getinfo(name).file_size<helper.MAX_FILE,'Oversized original contribution bank')
        data=z.read(name);reg=[name,len(data),tiles.sha(data)]
        owner=descriptor(section[0])
        info,values,measurement=helper.read_bank(data,reg,owner)
        if measurement is not None:
            summary=section_times.setdefault(section[0],dict(section=section,first=measurement['first'],last=measurement['last'],timed_tiles=0))
            summary['last']=measurement['last'];summary['timed_tiles']+=measurement['count']
        first,last=info['covered']
        row=[reg,[first,last],section]
        if name in registered:
            io.require(registered.pop(name)==row,'Different registered bank hash or interval')
        for i,r in enumerate(info['members'],first):
            io.require(i not in seen,'Overlapping measured banks')
            verify_piece(i,values[r[0]])
            seen[i]=r
        verified.append(row)
        span(owner,info['members'],reg,helper.MemberView(z,reg,owner,shared),first,last)
    io.require(not registered,'Published lane index references a missing committed bank')
    # A process can stop after committing a complete tile or a verified bank and before removing the loose copy.
    for name in sorted(z.namelist()):
        match=LOOSE.fullmatch(name)
        if match is None:
            continue
        s,i=map(int,match.groups()); owner=descriptor(s)
        io.require(s<=i<owner['section'][1] and 0<z.getinfo(name).file_size<helper.MAX_FILE,'Different loose tile')
        data=z.read(name);reg=[tiles.tile_name(i),len(data),tiles.sha(data)]
        verify_piece(i,data)
        if i in seen:
            io.require(seen[i]==reg,'Conflicting loose original tile after banking')
            continue
        seen[i]=reg
        actual=[name,reg[1],reg[2]]
        verified.append([actual,[i,i+1],owner['section']])
        span(owner,[reg],actual,LooseView(z,name),i,i+1)
    all_new=intervals(seen)
    for l,r in ranges:
        local=sorted(i for i in seen if l<=i<r)
        io.require(not local or local==list(range(l,local[-1]+1)),'Gap within an original section')
    ordered=[i for l,r in ranges for i in range(l,r)]
    io.require(sorted(seen)==ordered[:len(seen)],'Measured sections are not the requested ordered prefix')
    actual_inventory=sorted(verified,key=lambda v:v[1])
    return segments,dict(coverage=all_new,verified_ordinal_count=len(seen),source_index=iref,
        physical_proof=physical_ref,complete_schedule=sref,section_times=list(section_times.values()),source_sha256=tiles.sha(tiles.encoded(actual_inventory)),
        container_count=len(actual_inventory),runtime=idx['runtime'],verified_coverage=idx['verified_coverage'])


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref);arc=p['archive'];e=p['original_execution']
    io.require(p['entry']==[str(HERE.relative_to(io.BASE)),io.digest(HERE)] and p['physical_entry']==PHYSICAL and
               p['transport']==basic.TRANSPORT and set(p['original_step_conclusions'])=={'7','10','11','12'} and
               p['original_step_conclusions']['10']==p['original_step_conclusions']['11']=='success'
               and all(e[k]==arc[k] for k in ('run_id','job_id','source_commit')),'Different lane execution or archive')
    plan,covered,sections=worker.load_sections(p['physical_plan'])
    first,numerical=sections[0]
    io.require(plan['coverage_reader']==p['entry'],'Different lane verification source')
    old=io.doc
    with worker.patch.object(io,'doc',lambda r:numerical if r==p['physical_plan'] else old(r)):
        origin=worker.mark(p['physical_plan'],e['run_id'],e['source_commit'],e['attempt'])
    io.require(origin['case']==e['case'] and origin['entry']==PHYSICAL and origin['job']==p['physical_job'],
               'Different actual signed lane producer')
    target=a.grid_dir/'true_original_H060_material_lane.zip'
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    io.require(not a.grid_dir.resolve().is_relative_to(a.out.resolve()),'Archive input inside output')
    job=io.module(p['transport']).original_download(dict(original_execution=e,archive=arc,
            original_step_conclusions=p['original_step_conclusions']),target)
    io.require(job['name']==e['case'] and target.stat().st_size==arc['archive_bytes'] and io.digest(target)==arc['archive_sha256'],
               'Different complete actual lane ZIP')
    who=dict(run_id=e['run_id'],source_commit=e['source_commit'],attempt=e['attempt'],case=e['case'],request=p['physical_plan'])
    with ZipFile(target) as z:
        head,markref=basic.actual(z,worker.ORIGIN)
        io.require(head==origin,'Different archived execution marker')
        _,proof=validated_spans(z,p,plan,sections,numerical,who)
        io.require(proof['verified_coverage']==covered,'Different declared prior measured intervals')
        end,endref=basic.actual(z,worker.TERMINAL) if worker.TERMINAL in z.namelist() else (None,None)
        if end is not None:
            io.require(end['origin']==origin and end['index']==proof['source_index'] and
                       end['accepted_steps_added']==0 and end['mathematical_trial_decision'] is None,
                       'Different complete resource exit')
    common=dict(reader=ref,original_execution=e,original_step_conclusions=p['original_step_conclusions'],archive=arc,
            physical_plan=p['physical_plan'],physical_job=p['physical_job'],parent=numerical['tile_range']['parent'],
            physical_inputs=numerical['tile_range']['physical_inputs'],inherited=numerical['continued'],
            original_stream_reference=plan['original_stream_reference'],coverage=proof['coverage'],accepted_steps_added=0)
    result=dict(common,schema=worker.SCHEMA+'/readback',archive_read_complete=True,official_job=job,origin=markref,
            verified=proof,terminal_member=endref,actual_resource_exit=end,requested_lane=plan['lane'],
            mathematical_trial_decision=None,stationarity=None,reader_material_integrations=0)
    io.save(a.out/ACTUAL,result)
    io.save(a.out/RESTORE,dict(common,schema=worker.SCHEMA+'/continued',reader_material_integrations=0,
            readback=[ACTUAL,(a.out/ACTUAL).stat().st_size,io.digest(a.out/ACTUAL)]))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        import traceback
        io.save(args.out/FAILURE,dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-4000:],
                reader_material_integrations=0))
        raise
