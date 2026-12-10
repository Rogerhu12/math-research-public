"""Six directed radial functionals on the two remaining northern elliptic elements."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
from types import FunctionType

import numpy as np
import r633_material_radial_source_observations as moments
import r633_real_point_radial_observations as angles
from r633_const_dirichlet import coefficients
from r633_exterior_comparison import reprice_elliptic_cell
from r633_full_critical_source import GEOMETRY, verified
from r633_original_material_moment_data import LD, UP, SM, TO_UNIFORM, known, one, radial_weights
from r633_outer_source_response_prices import outer_price
from r633_pointwise_complete_jet_prices import prices
from r633_wiener_radial_products import bank_prices, polynomial_data, price, supplemental_data

CELLS=(4116,4117)
ORIGINAL='e30b78e71202a4c53c94295ffed417a3223e6679c3def2446c13253fca30bbcf'


def on_two_elements(fn):
    """Reuse the unchanged proven moment computation with its checked target list replaced."""
    if fn.__globals__['TARGETS']!=(0,141,1216,3035,3080,3159,4118):
        raise ValueError('different original radial observations')
    return FunctionType(fn.__code__,dict(fn.__globals__,TARGETS=CELLS),fn.__name__,fn.__defaults__,fn.__closure__)


def measure(root,original,out):
    raw=original.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=ORIGINAL:raise ValueError('different eight-slot source')
    prior=json.loads(raw);ws,rw=map(lambda x:np.asarray(x,dtype=LD),radial_weights());shape=polynomial_data()
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    with np.load(one(root,'closed-material-low-flux-profile.npz')) as f:
        nodes=f['nodes'];old,change,high=(f[k].astype(LD)*UP for k in ('heldOriginal','lowChange','closedHigh'))
    if not np.array_equal(nodes,geo['nodes']):raise ValueError('different physical nodes')
    result=[]
    for i in CELLS:
        edges=nodes[i:i+2]; row=reprice_elliptic_cell(geo['rows'][i],edges[1]>nodes[-1]-2**-16)
        g=row['G'];m=prices(root,i,row,ws,rw);m['spatial']=True
        bank=bank_prices(root,edges,g);m['pulse'],m['multipliers']=supplemental_data(root,i,edges,g)
        m['elliptic']=coefficients(root,edges,g)
        with np.load(one(root,f'six-full-material-observations-{i}.npz')) as f:
            tab=f['radii'].astype(LD)*UP+SM
        with np.load(one(root,f'thirteen-real-point-prices-{i}.npz')) as f:
            point=np.minimum(f['radii'].astype(LD)*UP,np.min(tab*TO_UNIFORM[None,:,None],axis=1))*UP+SM
        kt,_,kti,_=known(root,i,edges,ws);m['boundary']=(kt,kti,point,tab)
        with np.load(one(root/'16226792050','actual-seven-shape-trial.npz')) as f:
            if not np.array_equal(f['nodes'][i:i+2],edges):raise ValueError('different pulse material cell')
            l2=f['l2'][i,[0,6]].astype(LD); sup=f['sup'][i,[0,6],0].astype(LD)
        m['dipPulse']=[np.sum(l2[:,0],axis=0)*UP/LD('1.349704e-8')+SM,
                       np.sum(np.minimum(sup,np.min(l2*TO_UNIFORM[None,:,None],axis=1)),axis=0)*UP/LD('1.349704e-8')+SM]
        rows=[]
        for full in (True,False):
            seed,_=price(m,row,old[i],change[i],high[i],bank,shape,full)
            improved=outer_price(m,row,old[i],change[i],high[i],bank,full,seed)
            rows.append(np.minimum(seed,improved).astype(float)*(1+1e-12))
        physical=np.minimum(prior[i]['physical'],np.minimum(*rows))
        if not np.isfinite(physical).all() or min(physical)<=0:raise ValueError('invalid physical majorant')
        result.append(dict(cell=i,full=rows[0].tolist(),oldPlusChange=rows[1].tolist(),physical=physical.tolist(),passed=bool(max(physical)<.001)))
    dest=out/'physical-two-northern-dipoles.json';dest.write_text(json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
    print('TWO_TRUE_NORTHERN_DIPOLES',dest.read_text(),hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('op',choices=['face','join']);p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',type=int,choices=[-1,1]);p.add_argument('--original',type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    if a.op=='face':on_two_elements(moments.produce)(a.root,a.side,CELLS,a.out)
    else:
        on_two_elements(moments.pair)(a.root,a.root)
        on_two_elements(angles.run)(a.root,a.root)
        measure(a.root,a.original,a.out)
