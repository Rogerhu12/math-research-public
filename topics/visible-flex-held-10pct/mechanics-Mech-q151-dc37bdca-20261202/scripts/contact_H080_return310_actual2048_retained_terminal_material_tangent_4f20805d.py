"""Preserve a complete terminal material tangent across a budget stop in the 3584-mode spectrum."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import tempfile
import traceback

import contact_H080_sync3584_pressure_angular2048_4f20805d as original
import contact_H080_sync3584_pressure_angular2048_correct_4f20805d as correction
import numpy as np

HERE = Path(__file__).resolve()
SOURCE = '05e9bdcbafead6a8b082694476a90686d74b10dc95311e2c64e0a35af5dc0c1d'
CORRECTOR = '610a4e8dcdd613f8bff4d30745c3f3289424dca5e9d604317ed607b69da795f0'
SPECTRUM = '63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63'
PHASE_TANGENT = 'f2de63bcf5509350f95e25f211dcaee7c44e7f6c441da32da348a106f6268622'
BULK_TANGENT = '50930d9da3b1f35b86a305aad4bd0ff66a04c77b51df7b0a3d2eb0aaa6b8e6c5'
PLAN = '8f8835afe7964df5012a6491a67feac1c480a3667368ba4497457175836b3d94'
ENDPOINT = '90314dc3194272ad07ce953d8f59e4ed2f2d616dae207f79b5a53e3402924fdb'
X = '848a22c95777f35a136de062c5d57f51f2a407843af7d31d1e7c1055f5919f53'
D = '374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb'
OPERATOR = 'c00f0217e6c731241ecc15908755f89892f1afda2d547b1c899dc171d4be41f6'
checked, digest = original.checked, original.digest


def raw(value):
    return sha256(memoryview(np.ascontiguousarray(value)).cast('B')).hexdigest()


def file_digest(path):
    state=sha256()
    with path.open('rb') as f:
        while data := f.read(4*1024*1024):
            state.update(data)
    return state.hexdigest()


def previous_checkpoint():
    # The physical owner is the original producer in both generations.
    # The workflow execution entry can be either that producer or this wrapper.
    code=inspect.getsource(original.restore)
    old="run['script_sha256']==digest(Path(__file__))"
    checked(code.count(old)==1,'Different original execution check')
    code=code.replace(old,"run['script_sha256'] in (digest(Path(__file__)), cached_entry)")
    scope=dict(original.restore.__globals__,cached_entry=digest(HERE))
    exec(compile(code,str(HERE)+'::original_restore','exec'),scope)
    return scope['restore']


def terminal_spectrum(ctrl, previous, folder, high, x, d, guard):
    import contact_source_predict_correct_4f20805d as controls
    import contact_material_phase_on_pressure_footprints_4f20805d as pressure
    import contact_phase_shoulder_moments_4f20805d as shoulder
    stream=high.stream
    W=ctrl.W
    n=W.shape[1]
    checked((ctrl.shell.h,ctrl.shell.K,ctrl.shell.M,ctrl.p.gap,ctrl.p.end,n)==(.8,24,24,'fixed','sync',3584)
            and ctrl.A.shape==(7,3591) and W.shape==(3591,3584) and ctrl.operator_identity==OPERATOR
            and not np.any(d) and raw(d)==D and raw(x)==X and high.name=='g5t2048'
            and stream.rule['nt']==2048 and stream.rule['order']==5 and stream.rule['source_aligned']
            and type(stream) is pressure.PhasePressureStream and type(ctrl).spectrum is controls.LoadedControl.spectrum,
            'Different held field, allowed frame, angular source or spectrum implementation')
    checked(digest(Path(controls.__file__))==SPECTRUM and digest(Path(pressure.__file__))==PHASE_TANGENT and
            digest(Path(shoulder.__file__))==BULK_TANGENT,'Changed physical tangent or spectrum implementation')
    owner=dict(endpoint=ENDPOINT,x=X,d=D,operator=OPERATOR,plan=PLAN,original_entry=SOURCE,correction=CORRECTOR,
               material_tangent=PHASE_TANGENT,bulk_tangent=BULK_TANGENT,original_spectrum=SPECTRUM,
               h_mm=ctrl.shell.h,rows_sha256=raw(ctrl.A),allowed_frame_sha256=raw(W),
               source_rule=high.name,source=stream.rule,shape=[n,n])
    target=folder/'complete_terminal_material_tangent.npz'
    receipt=folder/'complete_terminal_material_tangent.json'
    original_tangent=stream.tangent
    previous_attribute=vars(stream).get('tangent')
    had_attribute='tangent' in vars(stream)

    def tangent(field, frame):
        checked(frame is W and raw(field)==X and raw(frame)==owner['allowed_frame_sha256'],
                'Different material derivative requested by the original spectrum')
        if target.exists() and receipt.exists():
            rec=json.loads(receipt.read_bytes())
            checked(rec['owner']==owner and target.stat().st_size==rec['bytes'] and file_digest(target)==rec['sha256'],
                    'Different registered complete terminal tangent')
            with np.load(target,allow_pickle=False) as obj:
                meta=json.loads(obj['metadata'].item()); H=obj['material']
            checked(meta['owner']==owner and H.shape==(n,n) and H.dtype==np.float64 and
                    np.isfinite(H).all() and raw(H)==meta['raw_sha256']==rec['raw_sha256'] and
                    meta['calibration']==rec['calibration'] and np.isfinite(meta['calibration']),
                    'Different material matrix, calibration or numerical content')
            print('RESTORED_COMPLETE_G5_MATERIAL_TANGENT',rec['raw_sha256'],flush=True)
            return H,float(meta['calibration'])
        H,cal=original_tangent(field,frame)
        checked(H.shape==(n,n) and H.dtype==np.float64 and np.isfinite(H).all() and np.isfinite(cal),
                'Invalid terminal material tangent')
        meta=dict(owner=owner,calibration=float(cal),raw_sha256=raw(H))
        # Both files are replaced atomically. A lone matrix is never treated as a checkpoint.
        try:
            with tempfile.NamedTemporaryFile(dir=folder,suffix='.part',delete=False) as out:
                tmp=Path(out.name)
                try:
                    np.savez(out,material=H,metadata=np.asarray(json.dumps(meta,sort_keys=True)))
                    out.flush();os.fsync(out.fileno())
                except BaseException:
                    tmp.unlink(missing_ok=True)
                    raise
            os.replace(tmp,target)
            signed=dict(**meta,bytes=target.stat().st_size,sha256=file_digest(target))
            with tempfile.NamedTemporaryFile(dir=folder,suffix='.part',mode='w',encoding='utf8',delete=False) as out:
                tmp=Path(out.name);json.dump(signed,out,sort_keys=True);out.write('\n');out.flush();os.fsync(out.fileno())
            os.replace(tmp,receipt)
            print('STORED_COMPLETE_G5_MATERIAL_TANGENT',signed['raw_sha256'],flush=True)
        except OSError as exc:
            print('COMPLETE_MATERIAL_CHECKPOINT_UNAVAILABLE',str(exc),flush=True)
        return H,cal

    stream.tangent=tangent
    try:
        return previous(high,x,d,guard)
    finally:
        if had_attribute:stream.tangent=previous_attribute
        else:del stream.tangent


def run(a):
    checked(digest(Path(original.__file__))==SOURCE and digest(Path(correction.__file__))==CORRECTOR and
            digest(a.plan)==a.plan_sha256==PLAN and digest(a.resume)==a.resume_sha256,'Changed physics or actual source')
    physical=correction.stationary_field
    retained=previous_checkpoint()
    def stationary(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis=None):
        doc=json.loads((folder/'terminal.json').read_bytes())
        checked(doc['endpoint_sha256']==ENDPOINT and doc['operator']==OPERATOR and doc['final']['x_sha256']==X and
                doc['final']['d_sha256']==D and doc['stage'] in ('accepted source, independent rules and peaks','complete')
                and set(doc['source_axes'])=={'g3t2048','g5t4096'} and doc['face']['grid']==[96,512]
                and source_axes==[(3,2048,16),(5,4096,32)],'Different completed source, face grid or terminal')
        previous=ctrl.spectrum
        had_attribute='spectrum' in vars(ctrl);prior=vars(ctrl).get('spectrum')
        ctrl.spectrum=lambda rule,x,d,deadline:terminal_spectrum(ctrl,previous,folder,rule,x,d,deadline)
        try:
            answer=physical(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis)
        finally:
            if had_attribute:ctrl.spectrum=prior
            else:del ctrl.spectrum
        if answer['stage']=='complete':
            checked(digest(folder/'spectrum.json')==answer['spectrum_sha256'],'Unregistered completed spectrum')
            (folder/'complete_terminal_material_tangent.npz').unlink(missing_ok=True)
        return answer
    with ExitStack() as stack:
        stack.callback(setattr,original,'restore',original.restore)
        stack.callback(setattr,correction,'stationary_field',physical)
        original.restore=retained
        correction.stationary_field=stationary
        return original.run(a)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out','resume'):
        p.add_argument('--'+k,type=Path,required=True)
    for k in ('plan','resume'):
        p.add_argument('--'+k+'-sha256',required=True)
    p.add_argument('--minutes',type=float,default=270.)
    p.add_argument('--kernel-cache-mib',type=float,default=14000.)
    p.add_argument('--tile-rings',type=int,default=4)
    args=p.parse_args()
    try:raise SystemExit(run(args))
    except Exception as err:
        args.out.mkdir(parents=True,exist_ok=True)
        (args.out/'failure_terminal_spectrum.json').write_text(json.dumps(dict(type=type(err).__name__,
            message=str(err),traceback=traceback.format_exc()[-4500:]),indent=2)+'\n')
        raise
