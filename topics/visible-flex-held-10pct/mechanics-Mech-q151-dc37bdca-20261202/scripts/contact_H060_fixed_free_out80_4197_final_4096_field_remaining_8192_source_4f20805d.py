"""Continue the 4197-direction H.6 fixed-gap/free terminal field on its independent 8192-angle rule."""
import argparse
import ast
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import sys
from textwrap import dedent
from types import MethodType
import traceback

# Select the measured 16x128 material coordinates before NumPy dispatch is initialized.
DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    e=os.environ.copy();e.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],e)

import contact_H060_fixed80_4197_shared_trials_4f20805d as owner
import numpy as np

HERE = Path(__file__).resolve()
ENDPOINT = '8a1037711f6a430ebde7165ecda4816a434939700a320c795fa59a493f2e82c8'
ORIGINAL = 'ac2e9c9d518aed0ebd6cbdd6533290ef7af7768aa97340e446a55e973636a344'
FIRST = 'b30415467d0f1223898be46ab8f78fcab888235ee996769d985c177971e89aeb'
CURSOR_SOURCE = '800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f'
STREAM = '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e'
PART = 'field/independent/g5t8192/current_source_partial.npz'
checked, digest, raw = owner.check, owner.digest, owner.raw


def adapt(source, before, after):
    checked(source.count(before) == 1, 'The numerical implementation changed')
    return source.replace(before, after)


def scalar_accumulator():
    # Read only the verified cursor function. The other thickness's runtime and controls are never imported.
    path = HERE.with_name('contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py')
    checked(digest(path) == CURSOR_SOURCE, 'Different scalar checkpoint implementation')
    content = path.read_text()
    matches = [node for node in ast.parse(content).body if isinstance(node, ast.FunctionDef) and node.name == 'accumulator']
    checked(len(matches) == 1, 'Missing scalar accumulation procedure')
    body = ast.get_source_segment(content, matches[0])
    body = adapt(body, 'stream.size == 2439 and ctrl.W.shape == (2439,2433)',
                 'stream.size == 4203 and ctrl.W.shape == (4203,4197)')
    namespace = dict(globals())
    exec(compile(body, str(HERE) + ':4197_scalar_tiles', 'exec'), namespace)
    return namespace['accumulator']


def run(args):
    checked(digest(Path(owner.__file__)) == ORIGINAL and digest(args.resume) == args.resume_sha256,
            'Different contact owner or restart registration')
    reg = json.loads(args.resume.read_bytes())
    checked(reg['endpoint_sha256'] == ENDPOINT and reg['original_plan_sha256'] == args.plan_sha256 and
            reg['producer_sha256'] in (FIRST, digest(HERE)), 'Different fixed-gap 80 degree terminal owner')

    # Lift only the executable identity for later restarts. Retain every original model and file comparison.
    previous = owner.restore
    body = adapt(inspect.getsource(previous), 'digest(__file__)) and',
                 'digest(__file__),first_producer,digest(current_entry)) and')
    namespace = dict(previous.__globals__, current_entry=HERE,first_producer=FIRST)
    exec(compile(body, str(HERE) + ':restart', 'exec'), namespace)
    restore_files = namespace['restore']

    def restore(a):
        restore_files(a)
        terminal = json.loads((a.out/'field/terminal.json').read_bytes())
        state = json.loads((a.out/'field/progress.json').read_bytes())
        checked(terminal['endpoint_sha256'] == state['state_sha256'] == ENDPOINT and
                terminal['operator'] == reg['operator'] and terminal['final'] == state['observed'] and
                terminal['full_allowed'] == 4197 and terminal['origin']['index'] == 16 and
                terminal['final']['source_rule'] == 'g5t4096' and 'g3t4096' in terminal['source_axes'],
                'Different actual 4096 field or independent G3 result')
        contract = state['model_contract']
        axis = terminal['source_axes']['g3t4096']
        checked(contract['coordinates']==[4191,4203] and contract['allowed']==[4185,4197] and
                contract['contact']==[96,3072,256.] and contract['h']==.6 and axis['stationary'] and
                axis['actual']['x_sha256']==state['x_sha256'] and axis['actual']['d_sha256']==state['d_sha256']
                and axis['actual']['operator_identity']==reg['operator'] and
                digest(a.out/'field/independent/g3t4096'/axis['shell_gradient']['path'])==axis['shell_gradient']['npz_sha256'],
                'Different retained frame or complete independent gradient at the accepted field')
        if reg['producer_sha256'] == FIRST:
            checked(terminal['stage'] == 'real source field' and set(terminal['source_axes']) == {'g3t4096'} and
                    PART not in reg['members'] and reg['members']['failure_small.json'] ==
                    '197c7a4080052167de2f04caa9bb5800e29a64cd6efcc37fd310cd2756e74831' and
                    reg['members']['field/terminal.json'] == '28046828e8bc1457e358ddd1c0378c25ae3ccc8090cf6375439d662d30d14d3c',
                    'The original 8192-angle independent traversal stopped at a different stage')

    accumulate = scalar_accumulator()

    def dispatch(folder, ctrl, high, start, seed, origin, contract, guard, build, old_face, source_axes, read_seed_axis=None):
        import contact_H060_4197_true_trials_on_shared_material_tiles_4f20805d as trials
        checked(digest(Path(trials.__file__)) == reg['implementations'][Path(trials.__file__).name]
                and high.name == 'g5t4096' and not ctrl.soft and not np.any(seed[1])
                and ctrl.operator_identity == reg['operator'] and
                (ctrl.shell.h, ctrl.shell.K, ctrl.shell.M, ctrl.p.end) == (.6,24,28,'free') and
                ctrl.W.shape == (4203,4197) and source_axes == [(3,4096,16),(5,8192,32)],
                'Different material directions, fixed gap or source meshes')

        def make(order, nt, cap, cache):
            other = build(order, nt, cap, cache)
            if (order,nt,cap) == (5,8192,32):
                terminal = json.loads((folder/'terminal.json').read_bytes())
                checked(other.name == 'g5t8192' and terminal['endpoint_sha256'] == ENDPOINT,
                        'Incorrect independent rule or endpoint')
                accumulate(folder,ctrl,terminal,other.stream)
            return other

        return trials.stationary_field(folder,ctrl,high,start,seed,origin,contract,guard,make,old_face,
                                       source_axes,read_seed_axis)

    original_run = inspect.getsource(owner.run)
    original_run = adapt(original_run, 'from contact_H060_4197_true_trials_on_shared_material_tiles_4f20805d import stationary_field',
                         'stationary_field = terminal_source')
    target = dict(owner.run.__globals__, restore=restore, terminal_source=dispatch)
    exec(compile(original_run, str(HERE) + ':physical_owner', 'exec'), target)
    return target['run'](args)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','cache','grid-dir'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--resume',type=Path);p.add_argument('--resume-sha256')
    p.add_argument('--tile-rings',type=int,default=2);p.add_argument('--kernel-cache-mib',type=float,default=6500.);p.add_argument('--minutes',type=float,default=270.)
    a=p.parse_args()
    if bool(a.resume)!=bool(a.resume_sha256):p.error('Incomplete actual partial archive registration')
    try:sys.exit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True);owner.save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-2200:]));raise
