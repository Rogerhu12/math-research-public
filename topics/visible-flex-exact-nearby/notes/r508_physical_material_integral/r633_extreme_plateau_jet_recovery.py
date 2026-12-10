"""New local Helmholtz observations and a seven-height-only screening measurement."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

from r633_const_dirichlet import coefficients
from r633_height_kernel_observations import seven_height_data
from r633_full_critical_source import GEOMETRY,verified
from r633_original_material_moment_data import LD,UP,SM,TO_UNIFORM,one,known,radial_weights
from r633_pointwise_complete_jet_prices import prices
from r633_wiener_radial_products import bank_prices,polynomial_data,price,supplemental_data
from r633_outer_source_response_prices import outer_price
from r633_material_radial_source_observations import TARGETS
from r633_radial_primitive_bernstein import verify

def supplement(root,i,nodes,g,m,ws):
    pair=one(root,f'six-full-material-observations-{i}.npz')
    pointfile=one(root,f'thirteen-real-point-prices-{i}.npz')
    with np.load(pair) as f,np.load(pointfile) as p:
        if not np.array_equal(f['nodes'],nodes) or p['pairedInput'].item()!=hashlib.sha256(pair.read_bytes()).hexdigest():
            raise ValueError('changed physical observations')
        tab=f['radii'].astype(LD)*UP+SM
        point=np.minimum(p['radii'].astype(LD)*UP,np.min(tab*TO_UNIFORM[None,:,None],axis=1))*UP+SM
    ht,km,hti,kmi=known(root,i,nodes,ws)
    m['nodeOnly']=(tab[:7,0],point[:7],km,kmi)
    if i not in (0,141,4118):return False
    m['elliptic']=coefficients(root,nodes,g);m['boundary']=(ht,hti,point,tab)
    with np.load(one(root/'16226792050','actual-seven-shape-trial.npz')) as cal:
        if not np.array_equal(cal['nodes'][i:i+2],nodes):raise ValueError('changed pulse nodes')
        ce=cal['l2'][i,[0,6]].astype(LD)
        su=cal['sup'][i,[0,6],0].astype(LD)
    m['dipPulse']=[np.sum(ce[:,0],axis=0)*UP/LD('1.349704e-8')+SM,
                   np.sum(np.minimum(su,np.min(ce*TO_UNIFORM[None,:,None],axis=1)),axis=0)*UP/LD('1.349704e-8')+SM]
    return True

def run(root,out,selection=TARGETS,material=None):
    verify();shape=polynomial_data();ws,rw=[np.asarray(v,dtype=LD) for v in radial_weights()]
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    with np.load(one(root,'closed-material-low-flux-profile.npz')) as f:
        nodes=f['nodes'];old=f['heldOriginal'].astype(LD)*UP
        change=f['lowChange'].astype(LD)*UP;high=f['closedHigh'].astype(LD)*UP
    if not np.array_equal(nodes,geo['nodes']):raise ValueError('changed common nodes')
    original=verified(root,"physical-wiener-and-calibrated-primitive-on-seven-elements.json","cc71dc78b7731e42cd939f1d2bab3e1a35c06f83546a696559faa7e9d7b3566c")
    seeds={int(j["cell"]):[np.asarray(j[k],dtype=LD) for k in ("full","originalPlusChange")] for j in json.loads(original)}
    rows=[]
    for i in selection:
        if material is not None:
            geo['rows'][i]=material(geo['rows'][i],i,nodes)
        g=geo['rows'][i]['G'];ends=nodes[i:i+2];m=prices(root,i,geo['rows'][i],ws,rw)
        bank=bank_prices(root,ends,g);m['pulse'],m['multipliers']=supplemental_data(root,i,ends,g)
        m['spatial']=material is not None
        comp=supplement(root,i,ends,g,m,ws)
        fields,shapes=seven_height_data(m,shape)
        known_only=[]
        for f in (True,False):
            known_only.append(price(fields,geo['rows'][i],old[i],change[i],high[i],bank,shapes,f)[0])
        variants=[('originalSevenHeights',known_only)]
        if comp:
            nd,nu,km,kmi=m['nodeOnly']
            bm=dict(m,momentL2=[nd[0]+nd[6]+km[0]],momentUniform=[nu[0]+nu[6]+kmi[0]])
            retained13=seeds[i]
            for tag,measure,summaries in (('originalEndDirichlet',m,retained13),
                                          ('sevenHeightsAndEndDirichlet',bm,known_only)):
                vals=[outer_price(measure,geo['rows'][i],old[i],change[i],high[i],bank,f,ss)
                      for f,ss in zip((True,False),summaries)]
                variants.append((tag,vals))
        for tag,vals in variants:
            lo=np.minimum(*vals).astype(float)*(1+1e-12)
            if not np.all(np.isfinite(lo)) or np.any(lo<=0):raise ValueError('invalid cell majorant')
            rows.append(dict(cell=i,variant=tag,full=vals[0].astype(float).tolist(),
                             oldPlusChange=vals[1].astype(float).tolist(),physical=lo.tolist(),passed=bool(max(lo)<.001)))
            print('ORIGINAL_HEIGHT_SCREEN',i,tag,lo.tolist(),flush=True)
    out.mkdir(parents=True,exist_ok=True)
    target=out/'physical-outer-and-separated-seven-height-branches.json'
    target.write_text(json.dumps(rows,sort_keys=True,allow_nan=False)+'\n')
    print('ACTUAL_ORIGINAL_HEIGHT_SCREEN_SHA',hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path);parser.add_argument('out',type=Path)
    args=parser.parse_args();run(args.root,args.out)
