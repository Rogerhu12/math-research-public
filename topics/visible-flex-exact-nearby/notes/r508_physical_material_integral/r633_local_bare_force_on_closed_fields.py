"""Apply complete per-leaf R497 numerator bounds to the same closed trial pair."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import WEIGHTS, only
from r633_closed_scalar_response_posterior import loc
from r633_signed_closed_combinations import run as price


STATE = '27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'
CLOCK = '86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8'
PROFILE = '8b2038e5ddb1c13e0555be97cb52c16e16544af8ec045f9d269ea80472beecb3'
STRESSES = 'a4ba14c980c0419cff927213776c184c35ae84a532a077038809742d5a44dccb'
RULES = ('b9484a599d60e395cafa7258690df32bca330fc2',
         '7e2b93d66ee7dc61b0962cd6f2545dceb01daf12')


def original_force(folder,nodes):
    records=[]
    receipts=[]
    for path in sorted(folder.rglob('bare-r497-material-*.json')):
        data=path.read_bytes()
        part=json.loads(data)
        if (part['state'],part['clock'])!=(STATE,CLOCK):
            raise ValueError('different original R497 state or time mesh')
        if [r[0] for r in part['rows']]!=list(range(part['first'],part['end'])):
            raise ValueError('incomplete radial landmark packet')
        head=part['head']
        signed=path.with_name(head['file']).read_bytes()
        if (head['angularHead'],head['timeHead'])!=(32,3) or len(signed)!=(part['end']-part['first'])*4*65*8:
            raise ValueError('incomplete signed R497 time and angular data')
        if hashlib.sha256(signed).hexdigest()!=head['sha256']:
            raise ValueError('different signed R497 angular head')
        records.extend(part['rows'])
        receipts.append(dict(first=part['first'],end=part['end'],file=path.name,
                             sha256=hashlib.sha256(data).hexdigest(),signedHead=head['sha256']))
    records.sort(key=lambda r:r[0])
    if len(records)!=11906 or [r[0] for r in records]!=list(range(11906)):
        raise ValueError('original R497 numerator does not cover all 11906 leaves')
    a=np.array(records,dtype=np.longdouble)
    if not np.isfinite(a).all() or not np.all(a[:,2]>a[:,1]) or not np.array_equal(a[1:,1],a[:-1,2]):
        raise ValueError('different physical ordering or incomplete time cover')
    if np.min(a[:,[3,5,6,7]])<0 or nodes[0]<a[0,1] or nodes[-1]>a[-1,2]:
        raise ValueError('negative error or uncovered material domain')
    # An open element may overlap several true Hermite times. All intervals
    # are closed and their endpoints come from the same binary physical clock.
    # Re-evaluation in decimal from the printed endpoint could move a seam.
    lb=np.searchsorted(a[:,2],nodes[:-1],side='right')
    rb=np.searchsorted(a[:,1],nodes[1:],side='left')
    if np.any(rb<=lb):raise ValueError('empty material element')
    maxima=np.array([np.max(a[i:j,3]) for i,j in zip(lb,rb)],dtype=np.longdouble)
    # Historical global bound on the same whole bare F is independent of
    # traversal order; the smaller new per-element bound is admissible.
    maxima=np.minimum(np.longdouble('1.886e-9'),maxima*(1+np.longdouble('2e-14'))+np.longdouble('1e-90'))
    pulls=[json.loads(line) for p in folder.rglob('*.jsonl') for line in p.read_text().splitlines()]
    sides={p['side'] for p in pulls}
    if sides!={'south-prefix',*('leaf-'+str(k) for k in range(len(receipts)))} or any((p['rootReadme'],p['topicReadme'])!=RULES for p in pulls):
        raise ValueError('incomplete rule receipts for the new bare coefficients')
    return maxima,receipts,pulls


def measure(root,profile,out,grid_report=None):
    checkpoint=Path(__file__).with_name('r633-compact-stress-receipt.json')
    record=checkpoint.read_bytes()
    if hashlib.sha256(record).hexdigest()!=STRESSES or hashlib.sha256(profile.read_bytes()).hexdigest()!=PROFILE:
        raise ValueError('different original compact pressure or trial')
    previous=json.loads(record)
    with loc(root/'weights','installed-weights.npz',WEIGHTS) as f:
        nodes=f['nodes']
    force,receipts,pulls=original_force(root/'bare',nodes)
    with np.load(profile) as f:
        price(root,out,dict(rows=previous['rows'],edges=f['edges'],bareForce=force,
              bareReceipt=dict(state=STATE,clock=CLOCK,shards=receipts,globalPeak=float(np.max(force)),
                               representativeCells={str(i):float(force[i]) for i in (1216,3035,3080,3142,3158,3159)}),
              rules=previous['rules']+pulls),grid_report=grid_report)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('root','profile','out'):parser.add_argument(name,type=Path)
    args=parser.parse_args()
    measure(args.root,args.profile,args.out)
