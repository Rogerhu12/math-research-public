"""Track genuine cut response changes by output mode, input direction and original physical-jet block."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

import numpy as np
from q151_core_hull import fup,read,sha


def rational(a):
    assert np.isfinite(a).all()
    return np.asarray([F(float(x)) for x in a.ravel()],dtype=object).reshape(a.shape)


def describe(z):
    assert z.size
    q=np.abs(z);i=np.unravel_index(int(np.argmax(q)),q.shape);v=q[i]
    return dict(max_exact=str(v),max_upper=fup(v),index=[int(x) for x in i],signed_value=str(z[i]))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--boundaries',nargs='+',required=True,type=Path)
    p.add_argument('--jets',nargs='+',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();assert 2<=len(a.boundaries)==len(a.jets)<=4
    levels=(16,32,64,128)[:len(a.jets)]
    states=[];original=[];field=metric=None;steps_used=set()
    for cut,jfile in zip(a.boundaries,a.jets,strict=True):
        rec=read(cut.with_name('return.json'))
        assert rec['verified'] and rec['verified_nonlinear_deep'] and rec['J_shape']==[98,32]
        assert sha(cut)==rec['boundary_sha256'] and sha(jfile)==rec['bound_native_J']
        assert max(rec['root_blocks'].values())<1e-9 and min(rec['min_A'],rec['min_D'])>0
        if field is None:field,metric=rec['field'],rec['metric']
        assert (field,metric)==(rec['field'],rec['metric'])
        j=read(jfile);meta=j['J']
        assert meta['rows']==['slope[m]','second[m]','meanSlopeCorrection','meanSecondCorrection','height[m]']
        assert meta['columns']=='physical cut height Fourier coefficients'
        steps_used.add(F(float(meta['differenceStep'])));assert steps_used=={F(1e-4)}
        raw=rational(np.asarray(meta['matrix'],float).reshape(98,32))
        with np.load(cut) as z:
            assert z['source_field'].item()==field and z['geometry'].item()==metric
            x={k:rational(z[k]) for k in ('P','J','physical_second','U')};x['raw']=raw
            assert x['P'].shape==x['physical_second'].shape==(33,) and x['J'].shape==(33,32) and x['U'].shape==(32,)
        states.append(x);original.append(dict(root=rec['saved_root'],boundary=sha(cut),native_raw_J=sha(jfile)))
    changes=[]
    for i,(lo,hi) in enumerate(zip(states,states[1:])):
        assert np.array_equal(lo['U'],hi['U'])
        diff={k:hi[k]-lo[k] for k in ('P','J','physical_second','raw')}
        dc=diff['physical_second'];j=diff['J'];U=hi['U']
        r=describe(j);r['output_mode']=2*r['index'][0];r['input_mode']=2*(r['index'][1]+1)
        second=describe(dc);q=second['index'][0];second.update(output_mode=2*q,previous_exact=str(lo['physical_second'][q]),
                 next_exact=str(hi['physical_second'][q]),previous_vector_norm=str(max(abs(lo['physical_second']))),
                 next_vector_norm=str(max(abs(hi['physical_second']))))
        blocks={};raw=diff['raw']
        for name,rows in (('raw_slope_modes',slice(0,32)),('raw_second_modes',slice(32,64)),('raw_mean_slope',slice(64,65)),
                          ('raw_mean_second',slice(65,66)),('raw_height_modes',slice(66,98))):
            blocks[name]=describe(raw[rows])
        prefixes={}
        for m in (1,2,4,8,16,24,32):
            rj=describe(j[:m+1,:m]);rj['output_mode']=2*rj['index'][0];rj['input_mode']=2*(rj['index'][1]+1)
            prefixes[str(2*m)]=rj
        # The directional derivative is evaluated on the same physical dimensionless U.
        # The l1 envelope is also useful for any componentwise perturbation |dU|<=|U|.
        prod=j@U;env=np.abs(j)@np.abs(U)
        changes.append(dict(levels=list(levels[i:i+2]),P=describe(diff['P']),physical_second=second,J=r,
                            J_low_mode_prefix=prefixes,changed_J_applied_to_actual_U=describe(prod),
                            changed_J_envelope_for_absU=describe(env),native_J_blocks_in_original_units=blocks,
                            all_physical_second_signed_changes=[str(v) for v in dc]))
    result=dict(field=field,metric=metric,steps=levels,source=original,changes=changes,
                original_endpoint_fd_step=str(next(iter(steps_used))),
                scope='The original endpoint Jacobian central-differences physical cut jets along the genuinely solved full-node graph; the nonlinear-state physical second vector is a direct cut evaluation. Exact rational differences of the stored binary64 native responses. Mean slope output has frequency zero. Each raw original-jet block reports the local row and the column index. Directional envelopes do not bound the response to unrestricted input directions.')
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    for row in changes:
        print('TRUE CUT REFINEMENT',row['levels'],json.dumps({k:row[k] for k in ('physical_second','J','changed_J_applied_to_actual_U','changed_J_envelope_for_absU')}),flush=True)


if __name__=='__main__':main()
