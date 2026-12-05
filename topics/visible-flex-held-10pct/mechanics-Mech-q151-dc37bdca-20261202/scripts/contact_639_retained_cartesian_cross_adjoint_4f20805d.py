"""Omit discarded enrichment dot products in the faithful 639-coordinate shell tangent assembly."""
from contextvars import ContextVar
from copy import copy
from hashlib import sha256
import inspect
import json
from pathlib import Path
from textwrap import dedent
from time import perf_counter
from unittest.mock import patch

import numpy as np


def changed(function, replacements, **extra_globals):
    code = dedent(inspect.getsource(function))
    for old, new, count in replacements:
        if code.count(old) != count:
            raise ValueError('Different physical tangent assembly at '+old)
        code = code.replace(old, new)
    env = dict(function.__globals__, **extra_globals)
    exec(compile(code, str(Path(__file__).resolve())+'::'+function.__name__, 'exec'), env)
    return env[function.__name__]


def retained_basis(basis):
    # Basis.adj computes the same bulk coefficients before concatenating the extra dot products.
    bulk = copy(basis)
    bulk.extra = ()
    return bulk


def compare(actual, original):
    a = np.ascontiguousarray(actual)
    b = np.ascontiguousarray(original)
    ah = sha256(a.tobytes()).hexdigest()
    bh = sha256(b.tobytes()).hexdigest()
    return dict(shape=list(a.shape), dtype=a.dtype.str, candidate_sha256=ah, original_sha256=bh,
                identical=(a.shape==b.shape and a.dtype==b.dtype and ah==bh))


def install(stack, out):
    """Call after the simulation freezes its modules. No accepted fields are revisited."""
    import q151_ritz
    import koiter_block_tangent_kernel_4f20805d as kernel
    import contact_phase_shoulder_moments_4f20805d as shoulder

    sources = ((q151_ritz, '9d46ca7605d3bedaad7f45886dca3c4fa9500a250f7b30827ad0a7c8099ccf5e'),
               (kernel, '87f356c6adda9b91bfed0dc83296b46f41cb19ec9b61dd8c01baad9e5c477c1b'),
               (shoulder, '50930d9da3b1f35b86a305aad4bd0ff66a04c77b51df7b0a3d2eb0aaa6b8e6c5'))
    if any(sha256(Path(m.__file__).read_bytes()).hexdigest()!=expected for m, expected in sources):
        raise ValueError('Different original Cartesian material assembly')

    original = shoulder.ShoulderMomentTangent._tangent
    source = ContextVar('contact_tangent_source')
    audit = {}
    failure = []

    def publish():
        if not audit:
            return
        dest = Path(out)/'actual_retained_cartesian_adjoint.json'
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            temp = dest.with_suffix('.tmp')
            temp.write_text(json.dumps(dict(actual=audit,original_sources={m.__name__:s for m,s in sources},
                       scope='The first actual tile in each chart and source checks both mixed matrix orientations bitwise. Cap matrices are also checked whole. Times cover these specific matrix assembly calls.'),
                       indent=2,allow_nan=False)+'\n')
            temp.replace(dest)
        except OSError as exc:
            if not failure:
                failure.append(str(exc))
                print('MATERIAL_ADJOINT_RECORD_UNAVAILABLE',str(exc),flush=True)

    # Both original cross terms are retained independently. The original extra-extra matrix is unchanged.
    mixed = changed(shoulder.enrichment, [
        ('b=block.basis;', 'b=block.basis;bulk=retained_basis(b);', 1),
        ('=b.adj(', '=bulk.adj(', 2)], retained_basis=retained_basis)
    # The two assemblers share exactly one evaluated local Cartesian material tensor on the first cap.
    cap = changed(kernel.cartesian_tangent, [
        ('def cartesian_tangent(shell,x):','def cartesian_tangent(shell,tangent,adjoint):',1),
        ('    tangent=local_material_tangent(shell,x)\n','',1),
        ('=basis.adj(', '=adjoint.adj(',2)])

    def measure(block, chart):
        label, xsha = source.get()
        key = label+'/'+chart
        if key not in audit:
            audit[key] = dict(calibrated=False, disabled=False, calls=0,
                              assembly_seconds=0., first_reference_assembly_seconds=None)
        return audit[key], xsha

    def record(row, block, xsha, comparisons, seconds):
        row.update(calibrated=True, disabled=not all(item['identical'] for item in comparisons.values()),
                   first_x_sha256=xsha, first_q_sha256=sha256(np.ascontiguousarray(block.grid.q).tobytes()).hexdigest(),
                   first_u_sha256=sha256(np.ascontiguousarray(block.grid.u).tobytes()).hexdigest(),
                   first_reference_assembly_seconds=seconds, first_comparison=comparisons)
        publish()

    def eligible(block):
        return type(block.basis) is q151_ritz.Basis and block.basis.size==612 and len(block.basis.extra)==27

    def read_mixed(block, local):
        row, xsha = measure(block,'shoulder')
        if row['disabled'] or not eligible(block):
            return shoulder.enrichment(block,local)
        start = perf_counter()
        result = mixed(block,local)
        row['assembly_seconds'] += perf_counter()-start
        row['calls'] += 1
        if not row['calibrated']:
            start = perf_counter()
            reference = shoulder.enrichment(block,local)
            seconds = perf_counter()-start
            comparisons = {k:compare(v,r) for k,v,r in zip(('bulk_by_extra','extra_by_bulk','extra_by_extra'),result,reference)}
            record(row,block,xsha,comparisons,seconds)
            if row['disabled']:
                return reference
        return result

    def read_cap(block,x):
        row, xsha = measure(block,'cap')
        if row['disabled'] or not eligible(block):
            return kernel.cartesian_tangent(block,x)
        local = kernel.local_material_tangent(block,x)
        start = perf_counter()
        result = cap(block,local,retained_basis(block.basis))
        row['assembly_seconds'] += perf_counter()-start
        row['calls'] += 1
        if not row['calibrated']:
            start = perf_counter()
            reference = cap(block,local,block.basis)
            seconds = perf_counter()-start
            n = block.basis.size
            comparisons = dict(bulk_by_extra=compare(result[:n,n:],reference[:n,n:]),
                               extra_by_bulk=compare(result[n:,:n],reference[n:,:n]),
                               complete_cap_matrix=compare(result,reference))
            record(row,block,xsha,comparisons,seconds)
            if row['disabled']:
                return reference
        return result

    # Keep the original complete shoulder calibration matrices and both original physical HVP checks.
    accelerated = changed(original, [('H=cartesian_tangent(block,x)','H=read_cap(block,x)',1),
                                     ('cc,rr,ee=enrichment(block,L)','cc,rr,ee=read_mixed(block,L)',1)],
                          read_cap=read_cap,read_mixed=read_mixed)

    def tangent(stream, x, W):
        if x.shape!=(639,) or W.shape not in ((639,632),(639,633)):
            return original(stream,x,W)
        underlying = stream.stream
        label = 'h'+str(underlying.old.h)+'/g'+str(underlying.rule['order'])+'t'+str(len(underlying.u))
        token = source.set((label,sha256(np.ascontiguousarray(x).tobytes()).hexdigest()))
        try:
            return accelerated(stream,x,W)
        finally:
            source.reset(token)

    stack.callback(publish)
    stack.enter_context(patch.object(shoulder.ShoulderMomentTangent,'_tangent',tangent))
