"""Read three exact-rim endpoint lifts on both actual material charts and sweep their compact support widths."""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial

from arc_port_jet import evaluate,sha
from readback_closed_step import geometry


H=[Polynomial(x) for x in ([0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5])]


def profile(k,w,b,i):
    end=k[-1]
    left=k[np.argmin(abs(k-(end-w)))]
    if end==left:left=k[-2]
    width=end-left
    t=np.maximum(0.,(k-left)/width)
    return width**(b-i)*H[b].deriv(i)(t)


def metric(v,w,g):
    rr=g[...,0]
    cross=g[...,1]
    gg=g[...,2]
    h=np.sqrt(rr-cross*cross/gg)
    x=(v-(cross/gg)[...,None]*w)/h[...,None]
    y=w/np.sqrt(gg)[...,None]
    a=np.sum(x*x,axis=-1)-1
    b=np.sum(x*y,axis=-1)
    c=np.sum(y*y,axis=-1)-1
    return abs((a+c)/2)+np.hypot((a-c)/2,b)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('port','shoulder','cap','grid','out'):
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--side',choices=['cap','shoulder'],required=True)
    a=p.parse_args()
    with np.load(a.shoulder) as z:
        J=z['jets'][:,:,-1];rs=z['radius_jets'][1,0,-1];odd=z['odd'];even=z['even']
    with np.load(a.cap) as z:
        assert np.array_equal(z['terminal_shoulder'],J)
    with np.load(a.port) as z:
        co=z['jets'];assert z['radius_s']==rs
        odd2,even2=z['odd'],z['even']
    with np.load(a.grid) as z:
        n=len(z['theta']) if 'quadrant_only' in z.files else len(z['theta'])//4+1;theta=z['theta'][:n];k=z['knots'];g=z['target_Gram'][:n]
        names=['source_position','source_s','source_theta','source_ss','source_st','source_tt']
        X=[z[t][:n] for t in names]
    arec=json.loads(a.grid.with_suffix('.json').read_bytes())
    assert arec['arrays']==sha(a.grid) and arec['tensor' if a.side=='shoulder' else 'cap']==sha(a.shoulder if a.side=='shoulder' else a.cap)
    deriv=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    Q={(b,d):(evaluate(co[b],odd2,even2,theta,d)-evaluate(J[b]/rs**b,odd,even,theta,d))*(rs**b if a.side=='shoulder' else 1.) for b in range(3) for d in range(3)}
    widths=([.08,.16,.24,.32,.48,.72,1.,1.4] if a.side=='shoulder' else [.06,.1,.14,.18,.22,.24,.26,.29],
            [.005,.01,.025,.05,.09,.13,.18,.22],[.005,.015,.045,.09,.15])
    base=metric(X[1],X[2],g)
    rad=k>=k[-1]-(.35 if a.side=='shoulder' else .10)
    def correction(w,b,i,j):
        return Q[b,j][:,None,:]*profile(k,w,b,i)[None,:,None]
    pre={(b,w,ij):correction(w,b,*ij) for b,ws in enumerate(widths) for w in ws for ij in deriv}
    def calc(ws,inds):
        return [sum((pre[b,w,deriv[idx]] for b,w in enumerate(ws)),X[idx].copy()) for idx in inds]
    best=None
    block=np.s_[:,rad]
    for ws in itertools.product(*widths):
        v,w=calc(ws,(1,2))
        err=metric(v,w,g)
        obj=(float(err.max()),float(err[block].max()))
        if best is None or obj<best[0]:
            best=(obj,ws)
    obj,ws=best
    Y=calc(ws,range(6))
    G=geometry(*Y[1:],Y[0],tuple(g[...,j] for j in range(3)))
    ix=np.unravel_index(np.argmax(G[0]),G[0].shape)
    result=dict(source=sha(Path(__file__)),projection=sha(a.port),shoulder=sha(a.shoulder),cap=sha(a.cap),physical_grid=sha(a.grid),
          side=a.side,physical_widths=[float(k[-1]-k[np.argmin(abs(k-(k[-1]-w)))]) for w in ws],input_widths=ws,
          prior_metric_max=float(base.max()),prior_outer_max=float(base[block].max()),prior_rim=float(base[:,-1].max()),
          readback_max=float(G[0].max()),outer_max=obj[1],rim_max=float(G[0][:,-1].max()),worst_point=[float(theta[ix[0]]),float(k[ix[1]])],curvature_max=float(G[1].max()),
          support_min=float(G[2].min()),scope='Finite sampled Fourier projection and grid readback. Exact rim is defined by arclength inversion and the Frenet formulas.')
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(result)


if __name__=='__main__':main()
