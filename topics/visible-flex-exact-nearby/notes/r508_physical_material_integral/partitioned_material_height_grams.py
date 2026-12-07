"""Physical angular Gram matrices of the arrived material height columns."""
import argparse
import json
from pathlib import Path
import numpy as np
from complete_material_turning_traces import rows,gram,gram_norm
from r508_material_scalar import Ball,ballstack


def enclose(old,fresh,arrival):
    root=Ball([4.671418214845624,6.230920331077978][arrival],3.e-15)
    h=ballstack([a.at(0) for a in rows(old,fresh,root)])
    g=gram(h)
    centers=np.rint(g.c*1e10).astype(np.int64)
    if np.max(np.abs(centers))>2**52:raise ValueError('integer centers exceed exact dyadics')
    err=np.max((g-Ball(centers.astype(float))/Ball(1.e10)).mag())
    fee=int(np.ceil(float(np.nextafter(err*1e12,np.inf))))+1
    output={}
    for l in range(8,25):
        for r in range(l,25):
            sel=[j-8 for j in range(l,r+1) if j not in [10,13]]
            if not sel:continue
            ix=np.ix_(sel,sel)
            output[f'{l}-{r}']=gram_norm(Ball(g.c[ix],g.r[ix]))
    for tag,ix in [('10',[2]),('13',[5]),('10+13',[2,5])]:
        ix=np.ix_(ix,ix);output[tag]=gram_norm(Ball(g.c[ix],g.r[ix]))
    return dict(arrival=arrival,orders=list(range(8,25)),scale=10000000000,
                radiusPico=fee,upperTriangle=centers[np.triu_indices(17)].tolist(),windows=output)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('old',type=Path);p.add_argument('fresh',type=Path)
    p.add_argument('arrival',type=int,choices=[0,1]);p.add_argument('output',type=Path);a=p.parse_args()
    out=enclose(a.old,a.fresh,a.arrival);
    with np.load(a.fresh) as data:
        print("Endpoint file keys",list(data.files),flush=True)
        for key in data.files:
            value=data[key]
            if key in ("times","tau","t") and value.size<80:print(key,value.tolist(),flush=True)
    a.output.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(json.dumps(out,separators=(',',':')),flush=True)
