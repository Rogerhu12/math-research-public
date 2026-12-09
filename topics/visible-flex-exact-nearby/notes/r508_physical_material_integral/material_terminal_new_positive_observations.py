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


def due_elements(root):
    # The previous published complete real inventory consists of exactly
    # 0..3772 and 4116..4118. Verify the next source against the full set
    # of original graph rows, including independent cell 2032.
    cover=root/'cover'
    ledger=json.loads((cover/'coverage.json').read_text())
    with np.load(cover/'physical-material-jet-cover.npz',allow_pickle=False) as f:
        idx=f['indices'];c=f['physical'];nodes=f['nodes']
        if len(nodes)!=4120 or c.shape!=(len(idx),4,8):
            raise ValueError('different physical-cover layout')
        passing=idx[c[:,0].max(axis=1)<.001]
    if passing.tolist()!=ledger['realPassed'] or idx.tolist()!=ledger['indices'] or ledger['separatelyVerified']!=[2032]:
        raise ValueError('different angular graph receipt')
    mask=np.zeros(4119,bool);mask[idx]=True;mask[2032]=True
    if not mask[:3775].all() or not mask[4116:].all():
        raise ValueError('incomplete sixth-layer ancestor')
    due=set(idx.tolist())-set(passing.tolist())-set(range(3773))-{4116,4117,4118}
    # For later arrivals evaluate only genuine changes since an equally
    # priced set. A later enlarged right trace creates a new input for the
    # previous interval whose boundary window was clipped.
    seen=root/'previous-observations'
    if seen.exists():
        for fn in seen.rglob('additional-positive-pressures.npz'):
            with np.load(fn,allow_pickle=False) as f:
                if not np.array_equal(f['nodes'],nodes):raise ValueError('different previous meridian cells')
                keep=f['indices'][f['physical'].max(axis=1)<.001]
                due.difference_update(keep.tolist())
    return np.array(sorted(due),dtype=int),mask


def observe(nodes,rows,base,adjusted,known,extra,prior,sup,edge,original,target,observed=None):
    g=rows[target]['G'];v=base[target];z=known[target];x=adjusted[target]
    wi=g['iw'];w=g['w'];u=g['u']
    current=original.copy();components=[]
    U0=min(prior[target,0],current[1]*w)
    U1=min(prior[target,1],current[4]*w*w+u*v['H1'])
    for state,kernel in enumerate((base,adjusted)):
        best=np.full(2,np.inf)
        widths=np.zeros(2,int)
        options=set()
        for width in (4,8,12,20,32,48,64):
            lo=max(0,target-width);hi=min(4119,target+1+width)
            options.add((lo,hi))
            if observed is not None:
                left=target
                while left>lo and observed[left-1]:left-=1
                right=target+1
                while right<hi and observed[right]:right+=1
                options.add((left,right))
                options.add((max(left,target-max(2,width//3)),right))
                options.add((left,min(right,target+1+max(2,width//3))))
        for lo,hi in sorted(options):
            width=(hi-lo-1)//2 if observed is None else hi-lo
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


def run(root,out,part,parts,later=False):
    if later:
        new,observed=due_elements(root)
    else:
        new=prior_elements(root);observed=None
        if not np.array_equal(new,np.arange(3677,3775)):
            raise ValueError('different sixth-layer observations')
    nodes,rows,ids,old,en,prior,mean,edges,sup,hull,_,lower=inputs(root,previous(root),outer_radius=2.8)
    working=np.intersect1d(ids,new)
    if not np.array_equal(working,new):
        raise ValueError(('missing true positive source',np.setdiff1d(new,working)))
    ix=np.array_split(working,parts)[part]
    base=local_rows(nodes,rows,ix,en,mean,hull,lower,outer_radius=2.8)
    adjusted,q,additional=shifted(nodes,rows,base,tails(root))
    physical=[];details=[]
    for i in ix:
        if i not in base:
            physical.append(old[i]);details.append(np.full((2,4),np.inf));continue
        v,charges=observe(nodes,rows,base,adjusted,q,additional,prior,sup,edges,old[i],i,observed)
        physical.append(v);details.append(charges)
    values=np.asarray(physical).reshape(-1,8)
    if values.shape!=(len(ix),8) or not np.isfinite(values).all():raise ValueError('invalid whole-element observation')
    out.mkdir(parents=True,exist_ok=True)
    passed=ix[values.max(axis=1)<.001]
    np.savez_compressed(out/'additional-positive-pressures.npz',nodes=nodes,indices=ix,physical=values,
                        windowCharges=np.asarray(details))
    print('NEW_POSITIVE_ELEMENT_OBSERVATIONS',part,json.dumps(dict(indices=ix.tolist(),passed=passed.tolist(),
          max=values.max(axis=0).tolist() if len(values) else [],exceeded=ix[values.max(axis=1)>=.001].tolist())),flush=True)


def collect(root,out):
    due,observed=due_elements(root)
    with np.load(root/'cover'/'physical-material-jet-cover.npz',allow_pickle=False) as f:
        nodes=f['nodes'];idx=f['indices'];c=f['physical'][:,0]
    known=set(range(3773))|{4116,4117,4118}|set(idx[c.max(axis=1)<.001].tolist())
    for prior in (root/'previous-observations').rglob('additional-positive-pressures.npz'):
        with np.load(prior,allow_pickle=False) as data:
            if not np.array_equal(nodes,data['nodes']):raise ValueError('different previous observation')
            known.update(data['indices'][data['physical'].max(axis=1)<.001].tolist())
    covered=[];rows=[];sources=[]
    from hashlib import sha256
    for target in sorted((root/'jobs').rglob('additional-positive-pressures.npz')):
        with np.load(target,allow_pickle=False) as data:
            ii=data['indices'];v=data['physical']
            if v.shape!=(len(ii),8) or not np.array_equal(nodes,data['nodes']) or not np.isfinite(v).all() or (v<0).any():
                raise ValueError('unpriced positive interval')
            covered.extend(ii.tolist());rows.extend(v.tolist());known.update(ii[v.max(axis=1)<.001].tolist())
            sources.append([target.parent.name,sha256(target.read_bytes()).hexdigest()])
    if len(covered)!=len(set(covered)) or set(covered)!=set(due.tolist()):
        raise ValueError('different observed residual set')
    measured=set(np.flatnonzero(observed).tolist())
    remaining=sorted(measured-known)
    details=dict(verified=sorted(known),over=remaining,pending=sorted(set(range(4119))-measured),files=sources)
    out.mkdir(exist_ok=True,parents=True)
    (out/'current-positive-inventory.json').write_text(json.dumps(details,separators=(',',':'))+'\n')
    indices=np.asarray(covered,int);values=np.asarray(rows).reshape(-1,8);order=np.argsort(indices)
    np.savez_compressed(out/'new-positive-prices.npz',nodes=nodes,indices=indices[order],physical=values[order])
    print('COMPLETE_RETAINED_POSITIVE_COVER',len(known),'MEASURED',len(measured),'OVER',remaining,
          'WAITING',len(details['pending']),'PRICED',len(covered),flush=True)


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('root',type=Path);cli.add_argument('out',type=Path);cli.add_argument('--part',type=int,required=True)
    cli.add_argument('--parts',type=int,default=4)
    cli.add_argument('--later',action='store_true');cli.add_argument('--collect',action='store_true')
    v=cli.parse_args()
    if v.collect:collect(v.root,v.out)
    else:run(v.root,v.out,v.part,v.parts,v.later)
