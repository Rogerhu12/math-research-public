"""Attribute the refined physical force uncertainty to its actual trace loads."""
import argparse
import json
from pathlib import Path

import numpy as np
from material_terminal_joint_source import common_weights, read_measurements, ORDERS, MASS
from material_terminal_refined_source import one, sha
from material_terminal_weighted_force import diagonal

UP=1.000000004


def contributions(q2,h,W):
    # Positive harmonic shapes give one nonnegative nodal source at each
    # incident end. A positive supersolution prices each source separately.
    nu=W[:,2,None]+9*ORDERS**2*W[:,1,None];t=W[:,0,None]
    x2=h[:,None]**2*nu/t
    k=MASS*t/h[:,None]*np.maximum(0,1-x2*(1+2e-12)/6-2e-12)*(1-2e-12)
    ground=MASS*h[:,None]*nu/(2+np.sqrt(x2)*(1+2e-12)+1e-140)*(1-2e-12)
    g=np.zeros((4120,355));g[:-1]=ground;g[1:]+=ground;g*=1-2e-12
    loc=np.sqrt(q2*h[:,None]/3)*(1+2e-12)+1e-158
    f=np.zeros_like(g);f[:-1]=loc;f[1:]+=loc;f*=1+2e-12
    mass=g.copy();b=f.copy()
    for i in range(len(h)):
        p=k[i]/(mass[i]+k[i]);mass[i+1]+=p*mass[i];b[i+1]+=p*b[i]
    x=np.zeros_like(g);x[-1]=b[-1]/mass[-1]
    for i in reversed(range(len(h))):
        x[i]=(b[i]+k[i]*x[i+1])/(mass[i]+k[i])
    X=x.astype(np.longdouble);G=g.astype(np.longdouble)
    flux=k.astype(np.longdouble)*(X[:-1]-X[1:])
    check=G*X;scale=np.abs(check)
    check[:-1]+=flux;check[1:]-=flux;scale[:-1]+=abs(flux);scale[1:]+=abs(flux)
    shift=np.maximum(0,(f.astype(np.longdouble)-check+2e-14*(scale+f)+1e-145)/G).max(axis=0)
    X+=shift*(1+1e-10)+1e-140
    harmonic=np.asarray(loc*(X[:-1]+X[1:]),dtype=float)*UP
    harmonic+=q2/(MASS*(nu+9*t/h[:,None]**2))*UP
    direct=q2/(MASS*nu)*UP
    return np.where(harmonic.sum(axis=0)<=direct.sum(axis=0),harmonic,direct)*UP+1e-145


def main(root,out):
    path=one(root,'signed-q-integrals-low.npz')
    if sha(path)!='b1c7861d2b64cb99dd494f644f249a59fdf0b586add2b5468befeebb0fc18d90':
        raise ValueError('expected the refined sixteen-shard low force')
    nodes,Q=read_measurements(root);h=np.diff(nodes);W=common_weights(root,nodes)
    sq=diagonal(Q,h,ORDERS,W)[0]
    parts=contributions(Q,h,W)
    hot=np.argsort(parts.sum(axis=1))[-50:][::-1]
    groups=[(0,1),(1,8),(8,25),(25,47),(47,129),(129,257),(257,355)]
    group_norm=[float(np.sqrt(sq[a:b].sum())*UP) for a,b in groups]
    experiments=[]
    for k in (12,30,50):
        remaining=Q.copy();remaining[hot[:k]]=0
        experiments.append(float(np.sqrt(diagonal(remaining,h,ORDERS,W)[0].sum())*UP))
    out.mkdir(exist_ok=True,parents=True);p=out/'refined-force-dual-by-row.npz'
    np.savez_compressed(p,nodes=nodes,orders=ORDERS,weightedSquaredByRow=parts,certifiedSquares=sq)
    print('REFINED_FORCE_SENSITIVITY',json.dumps(dict(measured=float(np.sqrt(sq.sum())*UP),
          groupRanges=groups,groupNorms=group_norm,cellIndices=hot.tolist(),
          cellLeft=nodes[hot].tolist(),cellRight=nodes[hot+1].tolist(),
          dominantOrder=np.argmax(parts[hot],axis=1).tolist(),
          squaredFractions=(parts[hot].sum(axis=1)/parts.sum()).tolist(),
          residualWithout12_30_50=experiments,rows=sha(p))),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('root','out'):parser.add_argument(name,type=Path)
    a=parser.parse_args();main(a.root,a.out)
