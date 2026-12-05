"""Resume the 0.4 mm 270 degree equilibrium and checkpoint its independent G5/8192 quadrature."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import inspect
import json
from pathlib import Path
from textwrap import dedent
from types import MethodType
import traceback
from unittest.mock import patch

# The producing module sets its numeric profile before importing NumPy.
import contact_H040_pressure_2435_source4096_4f20805d as baseline
import numpy as np

from contact_F15_30deg_fine_4f20805d import raw

checked, digest = baseline.checked, baseline.digest
HERE = Path(__file__).resolve()
ORIGINAL = '80780f5bde25536eb2fc014da15c2c7f49a6bbda82b2db665f7d98f55a02b26e'
STATIONARY = 'feb08079b495f13860d15d1b11e22d99c5e866b076d60df168435aa9ce7d7179'
STREAM = '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e'
ENDPOINT = '7e44e42fad81cb8fcafe3a670ea27930600c07a3df3896dfc4137e0738896ae9'
PART = 'field/independent/g5t8192/current_source_partial.npz'


def restore(a, physical_owner):
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    checked(digest(a.resume) == a.resume_sha256, 'Changed source restart registration')
    reg = json.loads(a.resume.read_bytes())
    rr, archive = branch_archive(reg, a.grid_dir/'restart')
    with archive:
        checked(rr['script_sha256'] == reg['registered_script'] in (ORIGINAL, digest(HERE))
                and reg['endpoint_sha256'] == ENDPOINT, 'Different pressure source execution')
        for name, value in reg['members'].items():
            checked(rr['outputs'][name]['sha256'] == value, 'Changed source member '+name)
        report = json.loads(member(archive, rr, 'angular_summary.json'))
        terminal = json.loads(member(archive, rr, 'field/terminal.json'))
        ptr = json.loads(member(archive, rr, 'field/progress.json'))
        checked(report['owner'] == physical_owner and
                terminal['endpoint_sha256'] == ptr['state_sha256'] == ENDPOINT and
                terminal['final'] == ptr['observed'] and ptr['x_sha256'] == reg['physical_x'] and
                ptr['d_sha256'] == reg['travel'] and 'g3t4096' in terminal['source_axes'] and
                ptr['rule'] == 'g5t4096' and terminal['full_allowed'] == 2435 and
                terminal['origin']['index'] == 54 and terminal['origin']['theta_deg'] == 270,
                'Different soft/free 270 degree terminal field')
        if rr['script_sha256'] == ORIGINAL:
            fail = json.loads(member(archive, rr, 'failure_small.json'))
            checked(terminal['stage'] == 'real source field' and set(terminal['source_axes']) == {'g3t4096'}
                    and PART not in rr['outputs'] and fail['type'] == 'TimeoutError'
                    and 'obs=ctrl.read(other,x,d)[2]' in fail['traceback']
                    and 'in evaluate' in fail['traceback'], 'Different initial independent quadrature stop')
        for name in rr['outputs']:
            path = Path(name)
            checked(not path.is_absolute() and '..' not in path.parts, 'Invalid restart member')
            if name == 'angular_summary.json' or (path.parts[0] == 'field' and path.suffix in ('.npz', '.json')):
                dest = a.out/path
                dest.parent.mkdir(exist_ok=True, parents=True)
                dest.write_bytes(member(archive, rr, name))


def accumulator(folder, ctrl, terminal, stream):
    """Use a single atomic archive for the next tile and all associated partial sums."""
    import contact_parent_stream_rule_4f20805d as kernel
    checked(digest(Path(kernel.__file__)) == STREAM and
            getattr(stream.evaluate, '__func__', None) is kernel.StreamedShell.evaluate,
            'Different independent scalar source implementation')
    schedule = [[chart, side, raw(q), raw(w)] for chart, side, q, w in stream.schedule]
    field = terminal['final']
    identity = dict(kernel=STREAM, execution=digest(HERE), endpoint=ENDPOINT, source=stream.rule,
                    x=field['x_sha256'], travel=field['d_sha256'], operator=ctrl.operator_identity,
                    W=raw(ctrl.W), A=raw(ctrl.A), angle_rad=float(ctrl.theta), h_mm=ctrl.shell.h,
                    origin=terminal['origin'], size=stream.size, u=raw(stream.u), tiles=len(schedule),
                    schedule=sha256(json.dumps(schedule,separators=(',', ':')).encode()).hexdigest())
    checked(stream.size == 2439 and ctrl.W.shape == (2439,2433) and
            ctrl.operator_identity == terminal['operator'] and len(stream.u) == 8192,
            'Different independent rule or loaded frame')
    meta_id = json.dumps(identity, sort_keys=True, separators=(',', ':'), allow_nan=False)
    directory = folder/'independent/g5t8192'
    directory.mkdir(exist_ok=True, parents=True)
    path = directory/'current_source_partial.npz'

    def begin(x):
        checked(raw(x) == identity['x'], 'Different independent quadrature field')
        if not path.exists():
            return 0, 0., 0., np.zeros_like(x), np.inf, np.array([[np.inf, -np.inf]]*3)
        with np.load(path, allow_pickle=False) as saved:
            checked(set(saved.files) == {'metadata','sums','gradient','peaks'}, 'Incomplete source partial')
            meta = json.loads(saved['metadata'].item())
            sums, gradient, peaks = (saved[k].copy() for k in ('sums','gradient','peaks'))
        n = meta['next_tile']
        checked(meta['identity'] == meta_id and type(n) is int and 0 < n <= len(schedule) and
                [raw(a) for a in (sums,gradient,peaks)] == meta['payload'] and
                sums.shape == (3,) and gradient.shape == x.shape and peaks.shape == (3,2) and
                gradient.dtype == x.dtype and all(np.isfinite(a).all() for a in (sums,gradient,peaks)) and
                sums[2] > 0 and np.all(peaks[:,0] <= peaks[:,1]), 'Invalid independent source partial')
        return n, float(sums[0]), float(sums[1]), gradient, float(sums[2]), peaks

    def write(n, um, ub, gradient, area, peaks):
        sums = np.array([um,ub,area])
        meta = dict(identity=meta_id,next_tile=n,payload=[raw(a) for a in (sums,gradient,peaks)])
        tmp = path.with_suffix('.tmp')
        with tmp.open('wb') as output:
            np.savez(output, metadata=np.array(json.dumps(meta,allow_nan=False)),
                     sums=sums,gradient=gradient,peaks=peaks)
        tmp.replace(path)

    source = dedent(inspect.getsource(kernel.StreamedShell.evaluate))
    before = """    um=ub=0.
    grad=np.zeros_like(x)
    area=np.inf
    peaks=np.array([[np.inf,-np.inf]]*3)
    for i in range(len(self.schedule)):"""
    after = """    cursor,um,ub,grad,area,peaks=begin(x)
    for i in range(cursor,len(self.schedule)):"""
    anchor = '        area=min(area,float(np.min(j/ref_area)))'
    checked(source.count(before) == source.count(anchor) == 1, 'Scalar traversal source changed')
    source = source.replace(before,after).replace(anchor,anchor+'\n        write(i+1,um,ub,grad,area,peaks)')
    namespace = dict(kernel.StreamedShell.evaluate.__globals__,begin=begin,write=write)
    exec(compile(source, str(HERE) + ':independent_scalar', 'exec'), namespace)
    stream.evaluate = MethodType(namespace['evaluate'],stream)


def run(a):
    import contact_H040_pressure4096_correct_4f20805d as corrector
    checked(digest(Path(baseline.__file__)) == ORIGINAL and digest(Path(corrector.__file__)) == STATIONARY,
            'Different 4096 equilibrium owner')
    previous = corrector.stationary_field
    def verified(folder, ctrl, high, start, seed, origin, contract, guard, build, old_face, source_axes):
        def make(order, nt, cap, cache):
            other = build(order,nt,cap,cache)
            if (order,nt,cap) == (5,8192,32):
                terminal = json.loads((folder/'terminal.json').read_bytes())
                checked(other.name == 'g5t8192' and high.name == 'g5t4096' and
                        terminal['endpoint_sha256'] == ENDPOINT and ctrl.soft and ctrl.stiffness == 1 and
                        (ctrl.shell.h,ctrl.shell.K,ctrl.shell.M,ctrl.p.end) == (.4,24,16,'free'),
                        'Different final shell rule or fingertip fixture')
                accumulator(folder,ctrl,terminal,other.stream)
            return other
        return previous(folder,ctrl,high,start,seed,origin,contract,guard,make,old_face,source_axes)
    with ExitStack() as stack:
        stack.enter_context(patch.object(baseline,'restore',restore))
        stack.enter_context(patch.object(corrector,'stationary_field',verified))
        return baseline.run(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out','resume'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('plan-sha256','resume-sha256'):
        parser.add_argument('--'+name,required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    args = parser.parse_args()
    try:
        code = run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        (args.out/'failure_small.json').write_text(json.dumps(dict(type=type(exc).__name__,message=str(exc),
            traceback=traceback.format_exc()[-4200:]),indent=2)+'\n')
        raise
    raise SystemExit(code)
