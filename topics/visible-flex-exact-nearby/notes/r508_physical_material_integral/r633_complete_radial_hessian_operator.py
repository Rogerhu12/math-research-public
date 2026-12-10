"""Price only the unresolved radial Hessian on the same full original annular source."""
import argparse,gzip,hashlib,json
from pathlib import Path
import numpy as np
from r633_full_critical_source import GEOMETRY,verified
from r633_original_material_moment_data import LD,UP,one,radial_weights
from r633_wiener_radial_products import polynomial_data
from r633_material_hessian_sources import source_rows
from r633_physical_hessian_multipliers import price
from r607_south_physical_dtn import CollarBank

ORIGINAL='e30b78e71202a4c53c94295ffed417a3223e6679c3def2446c13253fca30bbcf'
METHODS={'seven heights and Wiener reciprocal','seven heights and energy reciprocal'}


def run(root,graphs,table,out,first,end,selection):
    raw=table.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=ORIGINAL:raise ValueError('different complete source observations')
    prior=json.loads(raw)
    if [r['cell'] for r in prior]!=list(range(4119)) or not 0<=first<end<=4119:raise ValueError('material cover')
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    with np.load(one(root,'closed-material-low-flux-profile.npz')) as f:
        nodes=f['nodes'];profiles=[f[k].astype(LD)*UP for k in ('heldOriginal','lowChange','closedHigh')]
    if not np.array_equal(nodes,geo['nodes']):raise ValueError('physical grid')
    ws,rw=[np.asarray(s,dtype=LD) for s in radial_weights()]
    weights=ws,rw,polynomial_data()
    candidates=[i for i in range(first,end) if prior[i]['physical'][3]>=.001 and prior[i]['method'] in METHODS]
    if selection:
        if not set(selection).issubset(candidates):raise ValueError('invalid requested observations')
        candidates=sorted(set(selection))
    rows=[]
    for i in candidates:
        row=geo['rows'][i];ends=nodes[i:i+2]
        amin,inputs=source_rows(root,graphs,i,row,nodes,profiles,weights)
        bank=CollarBank(root/'16212781065',*ends)
        expression=price(bank,ends,row['G'],amin,inputs)
        bound=min(prior[i]['physical'][3],float(np.min(expression)))
        rows.append(dict(cell=i,Hss=bound,full=float(expression[0]),change=float(expression[1]),
                         radialInput=inputs,passed=max(bound,*prior[i]['physical'][:3],*prior[i]['physical'][4:])<.001))
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(rows,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
    print('COMPLETE_RADIAL_HESSIAN',first,end,len(rows),sum(r['passed'] for r in rows),
          max((r['Hss'] for r in rows),default=0),hashlib.sha256(out.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('root','graphs','table','out'):p.add_argument(k,type=Path)
    for k in ('first','end'):p.add_argument(k,type=int)
    p.add_argument('--cells',type=int,nargs='*')
    a=p.parse_args();run(a.root,a.graphs,a.table,a.out,a.first,a.end,a.cells)
