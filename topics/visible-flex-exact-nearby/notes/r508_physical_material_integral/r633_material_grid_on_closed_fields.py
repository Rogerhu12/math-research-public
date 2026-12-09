"""Replace only the measured native coefficient radii in the current closed-field comparison."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from r607_south_physical_dtn import CollarBank
from r623_adaptive_cap_wave import BANK_SHA

PILOT='d2769738337d3685366c29e499b3b0a692e0e064b852e1f2aefb758ec4bcd63b'
REL=np.longdouble('1.000003')


def grid_coefficients(root,nodes,prior,report):
    raw=report.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=PILOT:raise ValueError('different measured grid bounds')
    bounds=json.loads(raw)
    if (bounds['grid'],bounds['cutoff'],bounds['subdivisions'])!=(8192,1800,16):raise ValueError('different physical norm')
    rows=bounds['rows']
    bank=CollarBank(root/'bank',6.234,6.255)
    if sorted(bank.files.values())!=sorted(BANK_SHA):raise ValueError('missing or different native bank')
    header=np.asarray([t[0] for t in bank.rows],dtype=np.longdouble)
    measured={(t['l'],t['r']):t for t in rows}
    fees=11*header[:,2:5]
    # A fallback slab uses the same native compression upper as the published
    # input. For the three principal channels also cover the larger untruncated
    # negative-strip coefficient envelope in the R623 body transfer.
    tail=2*np.longdouble('2e9')*np.exp(-np.longdouble('.07158')*709)/(1-np.exp(-np.longdouble('.07158')))
    fees=np.asarray((fees+2*tail)*REL+np.longdouble('1e-85'))
    hit=np.zeros(len(fees),dtype=bool)
    for k,h in enumerate(header):
        item=measured.get((float(h[0]),float(h[1])))
        if item is not None:
            if not np.array_equal(np.array(item['header']),h[2:6]):raise ValueError('different stored time polynomial')
            hit[k]=True
            fees[k]=np.minimum(fees[k],np.asarray(item['physical'][:3])*REL+np.longdouble('1e-85'))
    if np.count_nonzero(hit)!=len(rows):raise ValueError('missing repriced slab')
    corrected=prior.copy();changed=[]
    for i,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
        mask=(header[:,0]<r)&(header[:,1]>l)
        if not np.any(mask&hit):continue
        if not np.any(mask) or np.min(header[mask,0])>l or np.max(header[mask,1])<r:
            raise ValueError('incomplete domain of the new coefficient price')
        corrected[i,:3]=np.minimum(prior[i,:3],np.max(fees[mask],axis=0)*REL+np.longdouble('1e-85'))
        changed.append(i)
    print('PHYSICAL_CUBIC_INPUT',PILOT,changed,flush=True)
    return corrected


if __name__=='__main__':
    from r633_local_bare_force_on_closed_fields import measure
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('profile',type=Path)
    p.add_argument('out',type=Path);p.add_argument('report',type=Path)
    o=p.parse_args();measure(o.root,o.profile,o.out,o.report)
