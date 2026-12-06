"""Read the actual 80-degree field's strain extrema before resuming its independent source integral."""
import argparse
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

DISPATCH = {'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1',
            'MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1',
            'NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
HERE = Path(__file__).resolve()
if __name__ == '__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    environment = dict(os.environ, **DISPATCH)
    os.execve(sys.executable, [sys.executable,str(HERE),*sys.argv[1:]], environment)

import numpy as np
import contact_H060_fixed_free_out80_4197_final_4096_field_remaining_8192_source_4f20805d as prior
TRIALS='contact_H060_4197_true_trials_on_shared_material_tiles_4f20805d.py'
import contact_F15_held_face_peaks_4f20805d as face

PARENT = '4e11121207213ae35c01ba72b727619deef7b662b22673d4f99f9ceadbc4697c'
FACE = '5aa0ed89f1d89fc341b12ded058c06cfc4ac077dcced4364560c5091dd9d2091'
checked, digest, raw, save = prior.checked, prior.digest, prior.raw, prior.owner.save


def field_readback(original):
    def measured(folder, ctrl, high, start, seed, origin, contract, guard, build, old_face, source_axes, read_seed_axis=None):
        pointer = json.loads((folder/'progress.json').read_bytes())
        terminal = json.loads((folder/'terminal.json').read_bytes())
        state = folder/pointer['file']
        checked(digest(state)==pointer['state_sha256']==terminal['endpoint_sha256']==prior.ENDPOINT
                and terminal['operator']==ctrl.operator_identity and terminal['origin']==origin
                and origin['index']==16 and terminal['full_allowed']==4197 and high.name=='g5t4096'
                and terminal['final']==pointer['observed'] and ctrl.allowed(terminal['final']),
                'Different stationary physical state for the face readback')
        with np.load(state, allow_pickle=False) as saved:
            x, d = saved['x'].copy(), saved['d'].copy()
        checked(raw(x)==pointer['x_sha256'] and raw(d)==pointer['d_sha256'] and not np.any(d)
                and x.shape==(4203,) and ctrl.W.shape==(4203,4197),
                'Different current shell field or fixed finger travel')

        # The scalar accumulator verifies the same metadata against its actual quadrature
        # schedule and each saved payload when it starts. Report the archived count up front.
        part = folder.parent/prior.PART
        if part.exists():
            with np.load(part, allow_pickle=False) as saved:
                m = json.loads(saved['metadata'].item())
                identity = json.loads(m['identity'])
                checked(identity['execution']==PARENT and identity['endpoint']==prior.ENDPOINT
                        and identity['x']==raw(x) and identity['travel']==raw(d)
                        and identity['operator']==ctrl.operator_identity and identity['W']==raw(ctrl.W)
                        and identity['A']==raw(ctrl.A) and type(m['next_tile']) is int
                        and 0<m['next_tile']<=identity['tiles']
                        and m['payload']==[raw(saved[k]) for k in ('sums','gradient','peaks')],
                        'The independent scalar partial belongs to another field or source schedule')
            save(folder/'received_8192_tiles.json',dict(next_tile=m['next_tile'],tiles=identity['tiles'],
                 partial_sha256=digest(part),schedule=identity['schedule'],endpoint=prior.ENDPOINT,
                 source=identity['source'],x=raw(x),operator=ctrl.operator_identity))
        else:
            checked('g5t8192' in terminal['source_axes'], 'The registered independent scalar cursor is missing')

        # Use the same pressure landmarks, signed field, face code and finest grid as the
        # original stationary-field reader. Its two coarser grids are still measured there.
        nr, nt = old_face['grid']
        fields = [('loaded',origin['index'],{'fingers':terminal['hand']['fingers']},x,d)]
        read = face.read_level
        key = dict(endpoint=prior.ENDPOINT,x=raw(x),d=raw(d),operator=ctrl.operator_identity,
                   fingers=terminal['hand']['fingers'],index=origin['index'],grid=[nr,nt],reader=FACE)
        name = folder/'actual_strain_peaks_at_the_4197_field.json'
        if name.exists():
            cached = json.loads(name.read_bytes())
            checked(cached['identity']==key,'Different original field or strain sample grid')
            record = cached['measurement']
        else:
            guard()
            record = read(ctrl.shell,fields,nr,nt)[0]
            save(name,dict(identity=key,measurement=record,envelope=face.envelope(record),
                           extrema=record['extrema']))
        def retained(shell, states, radial, angular):
            if shell is ctrl.shell and (radial,angular)==(nr,nt) and len(states)==1:
                label,i,landmarks,xx,dd = states[0]
                if (label,i,landmarks)==('loaded',origin['index'],fields[0][2]) and raw(xx)==key['x'] and raw(dd)==key['d']:
                    return [record]
            return read(shell,states,radial,angular)
        with patch.object(face,'read_level',retained):
            return original(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis)
    return measured


def retain_model_receipt(source):
    original="""        check(loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),prior_modules)['actual_files_match_signed'],'Wrong shell model')"""
    audited="""        model_audit=loaded_sources(frozen,model,(FreeShell,Contact,Experiment,Q151Geometry),prior_modules)
        save(a.out/'verified_frozen_model_sources.json',model_audit)
        check(model_audit['actual_files_match_signed'],'Wrong shell model')"""
    return prior.adapt(source,original,audited)


def run(args):
    checked(digest(Path(prior.__file__))==PARENT and digest(Path(face.__file__))==FACE
            and args.resume is not None and digest(args.resume)==args.resume_sha256,
            'Different source continuation or restart registration')
    reg = json.loads(args.resume.read_bytes())
    stop = reg.get('early_material_import')
    if stop is not None:
        checked(stop['solver_failure']==dict(error='ValueError',message='Wrong shell model') and
                stop['original_frozen_operator']==reg['operator'] and
                all(reg['members'][name]==sha for name,sha in stop['same_physical_members'].items()),
                'The model-loading stop retained different physical fields or source tiles')
    checked(reg['producer_sha256'] in (PARENT,digest(HERE))
            and reg['implementations'][TRIALS]==digest(HERE.with_name(TRIALS)),
            'Different physical producer or trial implementation')
    if reg['producer_sha256']==PARENT:
        checked(reg['members'].get(prior.PART)=='8fa365d1e57f95c8146f7ebb52f63e3ec45fa8375180429b88ce79db0aba919c'
                and reg['members']['failure_small.json']=='a64b07a0ebee334ea8e5526f9a04fb3cf9933c51660775a171e7e0ff23d50910',
                'Different actual first 8192 source stop')
    body = inspect.getsource(prior.run)
    body = prior.adapt(body,'in (FIRST, digest(HERE))','in (FIRST, digest(HERE), digest(new_entry))')
    body = prior.adapt(body,'first_producer,digest(current_entry)) and',
                       'first_producer,digest(current_entry),digest(continued_entry)) and')
    body = prior.adapt(body,'current_entry=HERE,first_producer=FIRST',
                       'current_entry=HERE,first_producer=FIRST,continued_entry=new_entry')
    # Import the material stream at the original dispatch after freeze() and model verification.
    body = prior.adapt(body, 'return trials.stationary_field(folder,', 'return measured(trials.stationary_field)(folder,')
    body = prior.adapt(body, 'target = dict(owner.run.__globals__, restore=restore, terminal_source=dispatch)',
                       'original_run=retain_model_receipt(original_run)\n    target = dict(owner.run.__globals__, restore=restore, terminal_source=dispatch)')
    scope = dict(prior.run.__globals__,new_entry=HERE,measured=field_readback,retain_model_receipt=retain_model_receipt)
    exec(compile(body,str(HERE)+'::source_continuation','exec'),scope)
    return scope['run'](args)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','cache','grid-dir','resume'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True)
    p.add_argument('--resume-sha256',required=True)
    p.add_argument('--tile-rings',type=int,default=2)
    p.add_argument('--kernel-cache-mib',type=float,default=6500.)
    p.add_argument('--minutes',type=float,default=270.)
    a=p.parse_args()
    try:
        sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],
             trace=traceback.format_exc()[-2200:]))
        raise
