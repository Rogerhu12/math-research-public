"""Apply the original source and the measured pointwise covariances on each physical element."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

from r633_full_critical_source import GEOMETRY, verified
from r633_original_material_moment_data import LD, UP, SM, TO_UNIFORM, REAL_JET, BETA, known, measurement, one, radial_weights
from r633_material_radial_source_observations import TARGETS
from r633_wiener_radial_products import bank_prices, polynomial_data, price, supplemental_data
from r633_radial_primitive_bernstein import verify


def prices(root,cell,row,ws,rw):
    m=measurement(root,cell,row,ws,rw)
    pair=one(root,f'six-full-material-observations-{cell}.npz')
    path=one(root,f'thirteen-real-point-prices-{cell}.npz')
    with np.load(pair) as old, np.load(path) as new:
        nodes=new['nodes'].astype(LD)
        gamma=np.max(old['source'].astype(LD))*UP
        if (not np.array_equal(nodes,old['nodes']) or int(new['cell'])!=cell or
                new['pairedInput'].item()!=hashlib.sha256(pair.read_bytes()).hexdigest()):
            raise ValueError('changed physical sources or cells')
        points=new['radii'].astype(LD)*UP+SM
        mean=old['radii'].astype(LD)
        if points.shape!=(13,3) or np.any(points<=0) or not np.all(np.isfinite(points)):
            raise ValueError('incomplete observation prices')
    point=np.minimum(points,np.min(mean*TO_UNIFORM[None,:,None],axis=1))*UP+SM
    _,_,height,mom=known(root,cell,nodes,ws)
    h=nodes[1]-nodes[0]
    m['p6Sup']=(height+np.max(ws@point[:7],axis=0))*UP+SM
    m['angularUniform']=(height+np.max(ws@point[:7]+np.sqrt(h*rw[:,None]*BETA)*gamma*REAL_JET,axis=0))*UP+SM
    m['momentUniform']=(point[7:]+mom)*UP+SM
    return m


def run(root,out):
    verify(); shape=polynomial_data();ws,rw=[np.asarray(v,dtype=LD) for v in radial_weights()]
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    with np.load(one(root,'closed-material-low-flux-profile.npz')) as f:
        nodes=f['nodes']; old=f['heldOriginal'].astype(LD)*UP; change=f['lowChange'].astype(LD)*UP; high=f['closedHigh'].astype(LD)*UP
    if not np.array_equal(nodes,geo['nodes']):raise ValueError('changed material nodes')
    out.mkdir(parents=True,exist_ok=True)
    report=[]
    for i in TARGETS:
        row=geo['rows'][i]; m=prices(root,i,row,ws,rw)
        bank=bank_prices(root,nodes[i:i+2],row['G'])
        m['pulse'],m['multipliers']=supplemental_data(root,i,nodes[i:i+2],row['G'])
        full,fd=price(m,row,old[i],change[i],high[i],bank,shape,True)
        added,ad=price(m,row,old[i],change[i],high[i],bank,shape,False)
        v=np.minimum(full,added).astype(float)*(1+1e-12)
        entry=dict(cell=i,full=full.astype(float).tolist(),originalPlusChange=added.astype(float).tolist(),
                   wholeDetails=fd,changeDetails=ad,physical=v.tolist(),passed=bool(np.max(v)<.001))
        report.append(entry)
        print("ACTUAL_REAL_POINT_AND_PRIMITIVE",i,entry["passed"],v.tolist(),flush=True)
    dest=out/'physical-wiener-and-calibrated-primitive-on-seven-elements.json'
    dest.write_text(json.dumps(report,sort_keys=True,allow_nan=False)+'\n')
    print("ACTUAL_REAL_POINT_SHA",hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    opt=p.parse_args();run(opt.root,opt.out)
