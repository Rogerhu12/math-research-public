"""Measure both obstacle-cleared Enneper reference bodies with the shared finite Wells evaluator."""
import ast
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import Delaunay,ConvexHull,cKDTree

import joins


def read_shared():
    code=Path('shared.py').read_text()
    tree=ast.parse(code)
    funcs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('subsimplices','circles','dual_envelope')]
    if len(funcs)!=3:raise RuntimeError('missing shared geometry entry')
    import itertools
    env=dict(np=np,Delaunay=Delaunay,cKDTree=cKDTree,coo_matrix=coo_matrix,
             connected_components=connected_components,itertools=itertools)
    exec(compile(ast.Module(body=funcs,type_ignores=[]),'shared.py','exec'),env)
    return env['dual_envelope']


def candidate_pool(cell,R,hard,pmax,axis,center,ext,coverage):
    # Each added center is accepted only after checking *all* hard outward centers.
    # Its construction as a convex combination preserves the original hard-hull D.
    z=cell.mean(0)
    _,inside=cKDTree(hard).query(z,k=45)
    reference=hard[inside]
    out=[]
    for i,x in enumerate(cell):
        for y in cell[i+1:]:
            for t in (.12,.25,.38,.5,.62,.75,.88):
                out.append((1-t)*x+t*y)
    for w in reference:
        for t in (.12,.25,.45):out.append((1-t)*z+t*w)
    # If the cell barycenter enters a forbidden ball, move towards the
    # already proven wide upper-to-lower join and the true lower center.
    Q=center+R*axis
    for dest in [Q,np.array([0.,0.,-.5]),np.array([0.,0.,-1.35])]:
        for t in (.12,.22,.36,.5,.65):out.append((1-t)*z+t*dest)
    X=np.asarray(out)
    rel=X-(center-R*axis);h=rel@axis;flat=np.linalg.norm(rel-h[:,None]*axis,axis=1)
    lower=np.hypot(h,np.maximum(0.,flat-.12))
    clearance=np.minimum(ext.query(X)[0]-coverage,lower)-2*R
    return X[clearance>1.e-5]


def main():
    pose=int(sys.argv[1]);out=Path('out');out.mkdir(exist_ok=True)
    dual=read_shared();R=.5
    z=np.load(next(Path('fresh').rglob('cloud-spacing-0p115.npz')))
    coarse=np.load(next(Path('fresh').rglob('cloud-spacing-0p17.npz')))
    hard=np.r_[z['hard_upper'],z['hard_lower']]
    axis=z['axis'];center=z['center']
    pp=np.linspace(0,1.15,355);ang=np.arange(1536)*2*np.pi/1536
    ext=cKDTree(joins.hard(pp,ang,R).reshape(-1,3))
    coverage=joins.metric_speed(1.15)*((pp[1]-pp[0])/2+1.15*np.pi/len(ang))+1e-10
    actual=0.;hull=ConvexHull(hard);vertices=hard[hull.vertices]
    for batch in np.array_split(vertices,max(1,len(vertices)//60)):
        actual=max(actual,np.linalg.norm(batch[:,None]-vertices[None],axis=-1).max())
    rows=[];fine=z['A'].copy()
    for stage in range(5):
        A=coarse['A'] if stage==0 else fine
        rec,tensor=dual(A,R,68133+pose,retain=True)
        rec['input_hard_sample_diameter_plus_one']=float(actual+1.)
        rec['stage']=stage;rec['centers']=len(A)
        worst=rec['top_cells'][0]
        print('ALL_NEW_SKIN_CELLS',pose,stage,len(A),rec['all_dim_max'],rec['global_gradient_radius'],
              rec['finite_topology'],worst['ids'],A[worst['ids']].tolist(),flush=True)
        rows.append(rec)
        (out/'entire-new-skin-results.json').write_text(json.dumps(rows,indent=1))
        np.savez_compressed(out/f'stage-{stage}-actual-new-skin.npz',A=A,hard_count=len(hard),
                    worst_points=A[worst['ids']],worst_ids=worst['ids'],**{key:tensor[key] for key in ('T','tri','edges')})
        if stage==0:continue
        if rec['global_gradient_radius']>.489:break
        tree=cKDTree(A)
        new=[]
        for cell in rec['top_cells']:
            X=candidate_pool(A[cell['ids']],R,hard,.45,axis,center,ext,coverage)
            if not len(X):continue
            for jj in range(4):
                d=tree.query(X)[0]
                if new:d=np.minimum(d,cKDTree(new).query(X)[0])
                idx=np.argmax(d)
                if d[idx]<.025:break
                new.append(X[idx])
        if not new:break
        fine=np.r_[fine,new]
        print('NEW_SAFE_CRITICAL_CELL_FILLS',pose,stage,len(new),flush=True)


if __name__=='__main__':main()
