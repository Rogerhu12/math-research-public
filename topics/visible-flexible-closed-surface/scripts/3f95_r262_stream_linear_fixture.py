#!/usr/bin/env python3
"""Compare old and one-band directions, and every recomputed derivative block."""
import argparse
import json
from pathlib import Path
import sys

p = argparse.ArgumentParser()
p.add_argument('--scripts', type=Path, required=True)
p.add_argument('--adapter', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
original_path = a.scripts/'2ecf-m12-h2-inplace-c2-fixture.py'
s = original_path.read_text()
target = "    if factor.ctypes.data!=raw_pointer:"
insert = """
    before=load('old_out_of_place',Path(__file__).with_name('2ecf-m12-h2-direct-lm.py'))
    old_d,old_f,old_s,_=before.factor_solve(op.blocks.normal_band,S2,lam,grad.reshape(nb,nc))
    for name,a,b in [('direction',old_d,direct),('factor',old_f,factor),('scale',old_s,scale)]:
        if a.tobytes(order='C')!=b.tobytes(order='C'):
            raise ArithmeticError('Old and new '+name+' bytes differ')
    extension=load('stream_linear_fixture',Path(STREAM_ADAPTER_PATH))
    tally={'largest_removed_derivative_buffer_bytes':0,'verified_recomputed_training_blocks':0}
    stream_type=extension.stream_class(stream,tally)
    alt=stream_type(basis,nodes,weights,background,coeff,N,block=4)
    for name in ('Xs','Xt','bb','weight'):
        expect=getattr(linear,name)
        mimic=getattr(alt,name)
        for sl in (slice(0,1),slice(1,9),slice(4,8),slice(0,len(nodes)),slice(3,14)):
            for extra in ((),(slice(None),None)):
                ix=(sl,*extra)
                if expect[ix].tobytes()!=mimic[ix].tobytes():
                    raise ArithmeticError('Recomputed '+name+' slice differs')
    if alt.residual.tobytes()!=linear.residual.tobytes() or alt.statistics!=linear.statistics:
        raise ArithmeticError('Local residual or statistics changed')
    J0,JT0=lm.raw_ops(new,linear)
    J1,JT1=lm.raw_ops(new,alt)
    if J0(coeff).tobytes()!=J1(coeff).tobytes() or JT0(linear.residual.ravel()).tobytes()!=JT1(alt.residual.ravel()).tobytes():
        raise ArithmeticError('Raw production J or transpose differs')
    v0=J0(coeff);r0=linear.residual.ravel();expected_normal=JT0(v0+r0)
    extra={'largest_deferred_sum_bytes':0};extension.chunked_normal(new,extra)
    va=J1(coeff);ra=alt.residual.ravel();got=JT1(va+ra)
    if got.tobytes()!=expected_normal.tobytes() or np.dot(va,ra).tobytes()!=np.dot(v0,r0).tobytes() or np.dot(va,va).tobytes()!=np.dot(v0,v0).tobytes():
        raise ArithmeticError('Deferred normal product or original dot reduction changed')
    if not extra['largest_deferred_sum_bytes']:
        raise ArithmeticError('Deferred sum was not exercised')
    transformed=assembly.CompleteGramNormalAssemblyOnly(alt,1e-5,generic_path,4)
    if transformed.normal_band.tobytes()!=op.blocks.normal_band.tobytes():
        raise ArithmeticError('Recomputed complete band differs')
    print(json.dumps({'direction_factor_scale_identical':True,'gradient_band_and_derivative_slices_identical':True,'tally':tally}),flush=True)
"""
if s.count(target) != 1:
    raise ValueError('Expected the frozen original in-place finite fixture')
s = s.replace(target, insert+target)
sys.argv = [str(original_path), '--scripts', str(a.scripts), '--out', str(a.out)]
exec(compile(s, str(original_path), 'exec'), {'__name__': '__main__',
     '__file__': str(original_path), 'STREAM_ADAPTER_PATH': str(a.adapter)})
