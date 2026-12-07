"""Measure the G5/8192 angular material integral on the accepted 3023-direction 270-degree field."""
import argparse
from copy import copy
from hashlib import file_digest, sha256
from io import BytesIO
import json
import os
from pathlib import Path
import sys
import traceback

# Use the same native dispatch as the signed 3023 terminal reconstruction.
PROFILE={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
         'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in PROFILE.items()):
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],dict(os.environ,**PROFILE))

from unittest.mock import patch
from zipfile import ZipFile
import numpy as np
import contact_H080_soft_free270_3023_complete_independent_sources_and_face_grids_after_2455_tiles_4f20805d as previous
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE=previous.BASE
check=previous.check
REPORT='actual_H080_soft_free270_G5_8192_at_the_accepted_3023_field.json'
FOLDER='peak_field/source_comparisons/'


def checksum(path):
    with Path(path).open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def archive(spec,path):
    transport.archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and checksum(path)==spec['archive_sha256'],
          'Different registered material archive')
    return ZipFile(path)


def restore_340(a,p,proof):
    old=previous.signed(p['measured_terminal']);cur=proof['last_current'];end=proof['terminal']
    check(old['archive']==proof['archive'] and cur['shape']==old['coordinates']==[3027,3021,2] and
          (old['x'],old['d'],old['endpoint'],old['operator'])==
          (cur['x'],cur['d'],cur['state_sha256'],end['final']['operator_identity']) and
          old['primary']==end['final'] and old['primary_force_arrays']==end['gradient_arrays'] and proof['stationarity'] and
          old['new_equilibria']==0 and set(old['independent_sources'])=={'g3t4096','g5t2048'} and
          old['face_grids']['48x512']==proof['same_field_faces']['current_face'],'Different 3023 material state')
    with archive(p['terminal_archive'],a.grid_dir/'measured_340.zip') as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate terminal source member')
        body=z.read(previous.REPORT)
        check(sha256(body).hexdigest()==p['measured_terminal'][1] and json.loads(body)==old,'Different measured source result')
        for tag,n,accepted in [('g3t4096',2614,True),('g5t2048',4436,False)]:
            rec=old['independent_sources'][tag]
            obs=rec['actual'];folder=FOLDER+tag+'/'
            check(rec['completed']==rec['tiles']==n and rec['stationary'] is accepted and
                  (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                  (old['x'],old['d'],old['operator'],tag),'Different completed material source')
            for key,size in [('shell_gradient',3027),('projected_total',3023)]:
                meta=rec['gradient_arrays'][key];name=folder+meta['path'];data=z.read(name)
                check(sha256(data).hexdigest()==meta['npz_sha256'],'Different archived force')
                with np.load(BytesIO(data),allow_pickle=False) as bank:val=bank['values'].copy()
                check(val.shape==(size,) and np.isfinite(val).all() and
                      sha256(np.ascontiguousarray(val).tobytes()).hexdigest()==meta['raw_sha256'],
                      'Different original gradient components')
                if key=='projected_total':
                    check(np.isclose(np.max(abs(val)),obs['projected_inf'],rtol=2e-7,atol=2e-10) and
                          (obs['proper_pose'] and obs['constraint_residual']<1e-7 and obs['projected_inf']<=2e-5)==accepted,
                          'Different recorded projected residual')
                if tag=='g3t4096':
                    target=a.out/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
        for key,nr,nt in [('96x512',96,512),('48x1024',48,1024)]:
            name='terminal_face_grids/'+key+'.json';body=z.read(name);record=json.loads(body)
            ident=dict(endpoint=old['endpoint'],operator=old['operator'],x=old['x'],d=old['d'],grid=[nr,nt])
            check(record['identity']==ident and all(old['face_grids'][key][k]==v for k,v in record.items()),
                  'Different stored face grid')
            target=a.out/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(body)
    return old


def restore_partial(a,p,old):
    if a.resume is None:return
    reg=previous.continuation.signed(a.resume,a.resume_sha256)
    check(reg['script']==checksum(__file__) and reg['plan']==a.plan_sha256 and
          (reg['x'],reg['d'],reg['endpoint'],reg['operator'])==(old['x'],old['d'],old['endpoint'],old['operator']),
          'Different partial 8192 material field')
    prefix=FOLDER+'g5t8192/'
    allowed={'current_source_partial.npz','terminal_force_arrays.json','response.json',
             'reference_arrays/shell_gradient.npz','reference_arrays/projected_total.npz'}
    with archive(reg['archive'],a.grid_dir/'partial_8192.zip') as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate angular source checkpoint')
        for name,meta in reg['members'].items():
            check(name.startswith(prefix) and name[len(prefix):] in allowed and z.getinfo(name).file_size==meta['bytes'],
                  'Different 8192 checkpoint member')
            body=z.read(name);check(sha256(body).hexdigest()==meta['sha256'],'Different 8192 checkpoint bytes')
            f=a.out/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(body)


def run(a):
    p=previous.continuation.signed(a.plan,a.plan_sha256)
    check(checksum(previous.__file__)==p['original_worker'][1] and
          BASE/p['original_worker'][0]==Path(previous.__file__).resolve(),'Different measured source implementation')
    source=previous.signed(p['original_request']);proof=previous.signed(source['receipt'])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    old=restore_340(a,p,proof);restore_partial(a,p,old)
    child=copy(a);child.plan=BASE/p['original_request'][0];child.plan_sha256=p['original_request'][1]
    child.out=a.grid_dir/'original_3023'
    child.resume=child.resume_sha256=None
    original_examine=previous.examine
    def reuse_faces(args,ctrl,x,d,terminal,guard,base,result,output):
        check(base==old['face_grids']['48x512'] and terminal['endpoint_sha256']==old['endpoint'] and
              ctrl.operator_identity==old['operator'] and (result['x'],result['d'])==(old['x'],old['d']),
              'Different material field or spring travel')
        result['face_grids']=old['face_grids']
        result['independent_sources']['g3t4096']=old['independent_sources']['g3t4096']
        result['previous_g5t2048']=old['independent_sources']['g5t2048']
        result['previous_material_document']=p['measured_terminal']
        result['new_rule']='g5t8192'
        result['angular_pair']=['g5t4096','g5t8192']
        result['primary_stationary']=proof['stationarity']
        result['new_controls']=0
        previous.save(output,result)
    def measure(args,physical,original_proof,data,ctrl,high,origin,contract,guard,make):
        check(original_proof==proof,'Different original terminal proof')
        return original_examine(a,physical,proof,data,ctrl,high,origin,contract,guard,make)
    with patch.object(previous,'REPORT',REPORT),patch.object(previous,'RULES',((5,8192,32),)),\
         patch.object(previous,'face_checks',reuse_faces),patch.object(previous,'examine',measure):
        return previous.run(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=2)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        previous.save(a.out/'actual_3023_8192_source_stop.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
