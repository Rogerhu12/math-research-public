"""Price previously unverified positive elements of the newest two-graph layer."""
import argparse
import json
from pathlib import Path

import numpy as np

from material_terminal_north_robin_transport import physical_slots, previous
from material_terminal_positive_centered_pressure import shifted, tails
from material_terminal_positive_green_pressure import (
    N, PAY, SQ, inputs, local_rows, pressure)


def prior_elements(root):
    def load(path,name):
        with np.load(path/name,allow_pickle=False) as f:
            return f['nodes'],f['indices']
    n,old=load(root/'earlier','previous-physical-material-jet-cover.npz')
    m,new=load(root/'cover','physical-material-jet-cover.npz')
    if not np.array_equal(n,m) or not np.isin(old,new).all():
        raise ValueError('the new graph inventory must extend its specified predecessor')
    ledger=json.loads((root/'cover'/'coverage.json').read_text())
    return np.setdiff1d(np.setdiff1d(new,old),ledger['realPassed'])


def observe(nodes,rows,base,adjusted,known,extra,prior,sup,edge,original,target):
    g=rows[target]['G'];v=base[target];z=known[target];x=adjusted[target]
    wi=g['iw'];w=g['w'];u=g['u']
    current=original.copy();components=[]
    U0=min(prior[target,0],current[1]*w)
    U1=min(prior[target,1],current[4]*w*w+u*v['H1'])
    for state,kernel in enumerate((base,adjusted)):
        best=np.full(2,np.inf)
        widths=np.zeros(2,int)
        for width in (4,8,12,20,32,48,64):
            lo=max(0,target-width);hi=min(4119,target+1+width)
            if any(i not in kernel for i in range(lo,hi)):
                continue
            endpoint=extra if state else None
            charge=pressure(nodes,kernel,target,lo,hi,edge,prior,additional=endpoint)
            widths=np.where(charge<best,width,widths);best=np.minimum(best,charge)
        components.append([*widths,*best])
        if not np.isfinite(best).all():
            continue
        # True slopes of the centered field are restored with the reference
        # point trace. E0/E1 and the paired endpoint heights stay continuous.
        if state:
            a0=U0+z['r'][0];a1=U1+z['r'][1]
            e=x['extraP'];h1=x['H1'];h2=x['H2'];t=z['point']
        else:
            a0=U0;a1=U1;e=0.;h1=v['H1'];h2=v['H2'];t=(0.,0.)
        p0=((best[0]+SQ*(e+v['da']*a0+v['e']*h1))/v['a']+t[0])*PAY
        p1=((best[1]+SQ*(N*e+v['da']*a1+v['ap']*a0+v['e']*h2+v['ep']*h1))/v['a']+t[1])*PAY
        material=np.r_[sup[target,0,:3],p0,p1]
        current=np.minimum(current,physical_slots(g,v,current,material))
    return current,components


def run(root,out,part):
    new=prior_elements(root)
    nodes,rows,ids,old,en,prior,mean,edges,sup,hull,_,lower=inputs(root,previous(root),outer_radius=2.8)
    working=np.intersect1d(ids,new)
    # The sixth layer has exactly these 98 new original upper bounds. This
    # receipt is confined to it, without repeating the earlier 401 positives.
    if not np.array_equal(new,np.arange(3677,3775)) or not np.array_equal(working,new):
        raise ValueError(('unpriced or changed sixth-layer indices',np.setdiff1d(new,working)))
    ix=np.array_split(working,4)[part]
    base=local_rows(nodes,rows,ix,en,mean,hull,lower,outer_radius=2.8)
    adjusted,q,additional=shifted(nodes,rows,base,tails(root))
    physical=[];details=[]
    for i in ix:
        if i not in base:
            physical.append(old[i]);details.append(np.full((2,4),np.inf));continue
        v,charges=observe(nodes,rows,base,adjusted,q,additional,prior,sup,edges,old[i],i)
        physical.append(v);details.append(charges)
    values=np.asarray(physical)
    if values.shape!=(len(ix),8) or not np.isfinite(values).all():raise ValueError('invalid whole-element observation')
    out.mkdir(parents=True,exist_ok=True)
    passed=ix[values.max(axis=1)<.001]
    np.savez_compressed(out/'additional-positive-pressures.npz',nodes=nodes,indices=ix,physical=values,
                        windowCharges=np.asarray(details))
    print('NEW_POSITIVE_ELEMENT_OBSERVATIONS',part,json.dumps(dict(indices=ix.tolist(),passed=passed.tolist(),
          max=values.max(axis=0).tolist(),exceeded=ix[values.max(axis=1)>=.001].tolist())),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('root',type=Path);cli.add_argument('out',type=Path);cli.add_argument('--part',type=int,required=True)
    v=cli.parse_args();run(v.root,v.out,v.part)
