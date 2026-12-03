"""Offline checks for the native-cycle parent archive guard. No shell solve."""
import argparse
import copy
import io
import json
from pathlib import Path
import struct
import tempfile
import zipfile

from amplitude_cycle_parent_artifact_c813950b import digest, fingerprint, verify_extract


def raw(x):
    return (json.dumps(x,indent=2)+"\n").encode()


def array(value):
    head=b"{'descr': '<f8', 'fortran_order': False, 'shape': (1,), }"
    head+=b" "*((64-((len(head)+11)%64))%64)+b"\n"
    return b"\x93NUMPY\x01\x00"+struct.pack('<H',len(head))+head+struct.pack('<d',value)


def fixture(mutator=None):
    first=array(1.)
    second=array(2.)
    look=lambda name,val:dict(file=name,sha256=digest(val))
    recipe=dict(numerical_source_commit="a"*40,material_grid="original")
    state1=look("a.npy",first)
    state2=look("b.npy",second)
    rows=[]
    for field,parent in ((state1,None),(state2,state1["sha256"])):
        event=dict(branch="forward",record=dict(accepted_step=True,state=field,solver_state_before_native_polish=field,
                   parent_native_state_sha256=parent),parent_entry_sha256=rows[-1]["entry_sha256"] if rows else None)
        rows.append(dict(event,entry_sha256=fingerprint(event)))
    if mutator:
        mutator(rows)
    journal=dict(steps=rows,recipe=recipe,fingerprint=fingerprint(recipe),status="paused_at_complete_native_step_count")
    files={"states/a.npy":first,"states/b.npy":second,"out/path_checkpoint.json":raw(journal)}
    segment=dict(run_id="123",workflow_commit="c"*40,settings=dict(case="H150-h080",level="L12",step=7.5),numerical_source="a"*40,status=journal["status"],fingerprint=journal["fingerprint"],
                 accepted_entries=2,last_entry_sha256=rows[-1]["entry_sha256"],files_sha256={k:digest(v) for k,v in files.items()})
    files["segment.json"]=raw(segment)
    return files,segment,state2


def pack(files):
    out=io.BytesIO()
    with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as z:
        for n,b in files.items():
            z.writestr(n,b)
    return out.getvalue()


def proof(archive,segment,state,segment_bytes):
    h=digest(archive)
    meta=dict(id=456,workflow_run=dict(id=123,head_sha="c"*40),name="q151-c813950b-native-cycle-123",expired=False,
              digest="sha256:"+h,size_in_bytes=len(archive))
    req=dict(resume_run_id="123",source_ref="a"*40,parent_artifact_id=456,parent_artifact_sha256=h,
             parent_fingerprint=segment["fingerprint"],parent_artifact_verification=dict(action_service_zip_sha256=h,
                parent_segment_sha256=digest(segment_bytes),prior_last_entry_sha256=segment["last_entry_sha256"],
                local_last_accepted_state_sha256=state["sha256"]))
    return meta,req


def check():
    files,seg,state=fixture()
    valid=pack(files)
    meta,req=proof(valid,seg,state,files["segment.json"])
    tests={}
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        archive=root/"parent.zip"
        def trial(name,data,m,r,passes=False):
            path=root/name
            archive.write_bytes(data)
            try:
                doc=verify_extract(archive,m,r,root,path)
            except (ValueError,KeyError,zipfile.BadZipFile):
                assert not passes and not path.exists(),name
            else:
                assert passes and doc["accepted_entries"]==2 and doc["verified_members"]==3,name
                assert (path/"states/b.npy").read_bytes()==files["states/b.npy"],name
            tests[name]=True
        trial("valid",valid,meta,req,True)
        trial("changed_raw_zip",valid+b'junk',meta,req)
        trial("wrong_official_digest",valid,dict(meta,digest='sha256:'+'0'*64),req)
        trial("wrong_official_artifact_id",valid,dict(meta,id=457),req)
        trial("wrong_official_run",valid,dict(meta,workflow_run=dict(id=124)),req)
        trial("expired",valid,dict(meta,expired=True),req)
        trial("wrong_external_fingerprint",valid,meta,dict(req,parent_fingerprint='b'*64))
        external=copy.deepcopy(req)
        external['parent_artifact_verification']['parent_segment_sha256']='c'*64
        trial('wrong_external_seal',valid,meta,external)
        launch=dict(case_id="H150-h080",level="L12",step_deg=7.5,source_ref="a"*40,options={})
        for name,info,ok in [('original_uploaded_launch',launch,True),('different_uploaded_launch',dict(launch,level='L24'),False)]:
            data=pack({**files,'launch_request.json':raw(info)})
            m,r=proof(data,seg,state,files['segment.json'])
            trial(name,data,m,r,ok)
        for name,changed in [('member_replaced',{**files,'states/a.npy':array(3.)}),
                ('undeclared_member',{**files,'states/extra.npy':array(4.)})]:
            data=pack(changed);m,r=proof(data,seg,state,files['segment.json']);trial(name,data,m,r)
        def corrupt_chain(steps):
            t=steps[-1]
            t['record']['parent_native_state_sha256']='0'*64
            t['entry_sha256']=fingerprint({k:v for k,v in t.items() if k!='entry_sha256'})
        changed,new_seg,new_state=fixture(corrupt_chain)
        data=pack(changed);m,r=proof(data,new_seg,new_state,changed['segment.json'])
        trial('independently_pinned_but_broken_state_chain',data,m,r)
        # A migrated parent takes the independent reference from its explicitly reviewed manifest.
        project=root/'parameters';project.mkdir()
        manifest=project/'transition.json'
        manifest.write_bytes(raw(dict(parent_run_id="123",new_source='b'*40,old_source='a'*40,
            parent_segment_sha256=digest(files['segment.json']),old_fingerprint=seg['fingerprint'],
            prior_last_entry_sha256=seg['last_entry_sha256'],prior_last_state_sha256=state['sha256'],prior_accepted=2)))
        migrated=dict(req,source_ref='b'*40,phase_migration_path='parameters/transition.json',
                      phase_migration_sha256=digest(manifest.read_bytes()))
        trial('reviewed_migration_parent',valid,meta,migrated,True)
    return dict(status='passed',scope='Original ZIP and native predecessor intake, with zero equilibrium solves',checks=tests,
                verifier_sha256=digest(Path(__file__).with_name('amplitude_cycle_parent_artifact_c813950b.py').read_bytes()),
                test_sha256=digest(Path(__file__).read_bytes()))


def actual_archive(project,archive,context,request):
    import numpy as np

    context=json.loads(context.read_text())
    req=json.loads(request.read_text())
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        bundle=root/'verified'
        good=verify_extract(archive,context['artifact'],req,project,bundle)
        journal=json.loads(next((bundle/'out').glob('*_checkpoint.json')).read_text())
        dimensions=set()
        for step in journal['steps']:
            row=step['record']
            state=row['state']
            values=np.load(bundle/'states'/state['file'],allow_pickle=False)
            assert values.shape==(state['coefficients'],) and np.isfinite(values).all()
            assert row['frame_proper'] and row['rigid_orbit_rank']==6
            assert row['native_readback']['orientation_kkt_pass'] and row['native_polish']['native_stationarity_pass']
            dimensions.add(values.size)
        assert len(dimensions)==1
        changed=copy.deepcopy(req)
        changed['parent_artifact_verification']['parent_segment_sha256']='0'*64
        try:
            verify_extract(archive,context['artifact'],changed,project,root/'changed')
        except ValueError:
            pass
        else:
            raise AssertionError('A changed pinned original cover was accepted')
        assert not (root/'changed').exists()
        return dict(good,local_accepted_coefficient_arrays_reopened=len(journal['steps']),
                    coefficient_count_each=dimensions.pop(),changed_parent_cover_rejected=True,
                    parent_publisher_receipt=context['publication_path'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path)
    p.add_argument('--project',type=Path)
    p.add_argument('--actual',nargs=3,type=Path,metavar=('ZIP','CONTEXT','REQUEST'),action='append',default=[])
    a=p.parse_args()
    result=check()
    if a.actual:
        if not a.project:
            p.error('--actual requires --project')
        result['real_parent_archives']=[actual_archive(a.project,*g) for g in a.actual]
    text=json.dumps(result,indent=2)+'\n'
    if a.out:
        a.out.write_text(text)
    print(text,end='')
