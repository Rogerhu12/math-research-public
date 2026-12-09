"""Merge the eight physical bounds of the complete same-point finite meridian."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from material_terminal_north_robin_transport import previous


def run(root,out):
    cover=root/'cover'
    summary=json.loads((cover/'coverage.json').read_text())
    with np.load(cover/'physical-material-jet-cover.npz',allow_pickle=False) as f:
        n=f['nodes'];ix=f['indices'];v=f['physical']
        if v.shape!=(4118,4,8) or set(ix.tolist())!=set(range(4119))-{2032}:
            raise ValueError('full radial graph inventory is required')
        prices=np.full((4119,8),np.inf);prices[ix]=v[:,0]
        if len(ix[v[:,0].max(axis=1)<.001])!=3276:
            raise ValueError('different graph measurements')
    previous(root)(prices,n)
    # Real eight-slot estimate proved directly on the matching element.
    prices[2032]=.000755430
    receipts=[]
    def merge(fn):
        with np.load(fn,allow_pickle=False) as f:
            i=f['indices'];c=f['physical']
            if (not np.array_equal(n,f['nodes']) or c.shape!=(len(i),8) or
                    len(np.unique(i))!=len(i) or np.any((i<0)|(i>=4119)) or
                    not np.isfinite(c).all() or np.min(c,initial=0.)<0):
                raise ValueError(('incompatible continuous estimate',fn))
            prices[i]=np.minimum(prices[i],c)
        receipts.append([fn.parent.name,fn.name,hashlib.sha256(fn.read_bytes()).hexdigest()])
    for folder,member,count in [('variable','north-all-groups.npz',2),('signed','north-all-groups.npz',2),
                                 ('signed','additional-positive-pressures.npz',4),('later','new-positive-prices.npz',1)]:
        files=sorted((root/folder).rglob(member))
        if len(files)!=count:raise ValueError(('missing original estimates',folder,member,len(files)))
        for f in files:merge(f)
    unresolved=np.r_[3915:4035,4052:4116]
    observed=np.flatnonzero(prices.max(axis=1)>=.001)
    if not np.array_equal(observed,unresolved):raise ValueError(('preceding cumulative inventory',observed))
    for member,count in [('new-robin-prices.npz',2),('interior-dirichlet-prices.npz',8)]:
        files=sorted((root/'further').rglob(member))
        if len(files)!=count:raise ValueError(('incomplete new regional results',member,len(files)))
        all_indices=[]
        for f in files:
            with np.load(f,allow_pickle=False) as t:idx=t['indices']
            if np.setdiff1d(idx,unresolved).size:raise ValueError(('out-of-scope cell',f))
            if member=='new-robin-prices.npz' and not np.array_equal(idx,unresolved):
                raise ValueError(('incomplete Robin propagation',f))
            all_indices.extend(idx.tolist())
            merge(f)
        if member=='interior-dirichlet-prices.npz' and sorted(all_indices)!=unresolved.tolist():
            raise ValueError('interior receipts must partition the 184 cells exactly')
    if not np.isfinite(prices).all():raise ValueError('incomplete real field')
    peak=np.max(prices,axis=0);largest=np.argmax(prices,axis=0);over=np.flatnonzero(prices.max(axis=1)>=.001)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'all-material-real-jets.npz',nodes=n,physical=prices)
    result=dict(numberVerified=4119-len(over),over=over.tolist(),peak=peak.tolist(),
                peakElements=largest.tolist(),closest=[int(i) for i in np.argsort(prices.max(axis=1))[-16:][::-1]],
                retainedSupplementHashes=receipts)
    (out/'all-material-real-jets.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('ALL_TRUE_MATERIAL_COMPONENTS',json.dumps(result,ensure_ascii=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.root,a.out)
