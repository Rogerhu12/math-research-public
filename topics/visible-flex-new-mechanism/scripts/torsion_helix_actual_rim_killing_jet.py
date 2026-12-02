"""Read two true-rim addresses in the returned physical shoulder and estimate the intrinsic curvature jet."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import time

import numpy as np


EXPECTED = {
    'shoulder_return': '66bf6184d83ce8cfe1d0201f6ed497f76e518e759ae72a587dda923e1d43dd4b',
    'shoulder': '0f1745c67501d25016609307555d9942a12c00d83ecbc5fb23523a38770a903d',
    'graft': '8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8',
}


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in EXPECTED:
        parser.add_argument('--'+name.replace('_','-'), required=True)
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    start=time.perf_counter_ns()
    for key, expected in EXPECTED.items():
        if digest(getattr(args,key))!=expected:
            raise ValueError('Unexpected input '+key)
    sh=json.loads(Path(args.shoulder_return).read_text())
    gr=json.loads(Path(args.graft).read_text())
    if sh['source_graft_sha256']!=EXPECTED['graft']:
        raise ValueError('Shoulder belongs to another surface')
    records=[x for x in sh['rows'] if x['state_sha256']==EXPECTED['shoulder']]
    if len(records)!=1:
        raise ValueError('Expected a single actual physical stage')
    rec=records[0]
    i,w,b=rec['protected_width'],rec['width'],rec['profile_bias']
    def rational_float(x):
        return float(Fraction(x))
    match=[q for q in gr['exact_true_ribbon_replacement']
           if q['genuine_C2_closed_torus_exactly_contains_marked_ribbon'] and
           rational_float(q['protected_true_width'])==i and rational_float(q['shoulder_width'])==w]
    if len(match)!=1 or not 0<i<w:
        raise ValueError('Ambiguous genuine seam')
    cubic=(-60+6*b)/(w-i)**3
    output=dict(inputs=EXPECTED,protected=i,outer=w,profile_bias=b,cubic=cubic,rows=[])
    with np.load(args.shoulder,allow_pickle=False) as data:
        for sign in (-1,1):
            ids=np.flatnonzero(data['u']==sign*i)
            if len(ids)!=rec['ns'] or len(np.unique(data['s'][ids]))!=len(ids):
                raise ValueError('Missing addressed genuine-rim row')
            ids=ids[np.argsort(data['s'][ids])]
            if (np.max(np.abs(data['cutoff_value'][ids]-1))>1.e-14 or
                np.max(np.abs(data['z'][ids]))>1.e-11):
                raise ValueError('Source rows are not protected jet endpoints')
            g=data['entropy_vertical_at_root'][ids]
            if np.min(g)<=0:
                raise ValueError('Nonpositive physical root gradient')
            p=data['entropy_at_true_point'][ids]
            kap=data['IIss'][ids]/np.sqrt(1+i*i)
            jumps=cubic*kap*p/(g*(1+i*i))
            endpoints=[]
            for j in [int(np.argmin(jumps)),int(np.argmax(jumps))]:
                endpoints.append(dict(index=int(ids[j]),s=float(data['s'][ids[j]]),u=sign*i,
                    spline_curvature=float(kap[j]),entropy_value=float(p[j]),vertical_gradient=float(g[j]),
                    intrinsic_K_jump=float(jumps[j])))
            output['rows'].append(dict(sign=sign,n=len(ids),extreme_witnesses=endpoints,
                range=float(np.ptp(jumps)),min_g=float(g.min()),max_protected_root_offset=float(np.max(abs(data['z'][ids])))))
    output.update(scope='Floating physical stored jets in the source spline frame. This does not certify the absence of a Killing action or change the actual shape.',science_ns=time.perf_counter_ns()-start)
    dst=Path(args.output);dst.mkdir(parents=True,exist_ok=True)
    (dst/'return.json').write_text(json.dumps(output,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
    print('ACTUAL_RIM_KILLING_JET_RETURN '+json.dumps(output,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
