"""Populate actual hull faces and the rim obstacle shell before locating the new critical cells."""
import ast
import itertools
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull,Delaunay,cKDTree

import joins
import skin


def shared_rows():
    src=Path('shared.py').read_text()
    for a,b in (("np.argsort(-vmax[ids])[:12]","np.argsort(-vmax[ids])[:150]"),
                ("v:-v[\u0022variance\u0022])[:16]","v:-v[\u0022variance\u0022])[:240]")):
        if a not in src:raise ValueError(('pin changed',a))
        src=src.replace(a,b)
    funcs=[d for d in ast.parse(src).body if isinstance(d,ast.FunctionDef) and d.name in ('subsimplices','circles','dual_envelope')]
    env=dict(np=np,itertools=itertools,coo_matrix=coo_matrix,connected_components=connected_components,
             ConvexHull=ConvexHull,Delaunay=Delaunay,cKDTree=cKDTree)
    exec(compile(ast.Module(body=funcs,type_ignores=[]),'same-wells-expanded-report','exec'),env)
    return env['dual_envelope']


def unique_far(X,old,spacing):
    if not len(X):return np.empty((0,3))
    X=X[cKDTree(old).query(X)[0]>.46*spacing]
    if not len(X):return X
    _,ids=np.unique(np.floor(X/(.55*spacing)).astype(int),axis=0,return_index=True)
    return X[np.sort(ids)]


def candidates(A,hard,axis,center,spacing,tree,cover):
    hull=ConvexHull(hard)
    tris=hard[hull.simplices];xf=[]
    for tri in tris:
        n=max(1,int(np.ceil(np.linalg.norm(tri-np.roll(tri,1,axis=0),axis=1).max()/spacing)))
        loc=np.array([(i,j) for i in range(n+1) for j in range(n+1-i)],float)/n
        xf.append(tri[0]+loc[:,:1]*(tri[1]-tri[0])+loc[:,1:]*(tri[2]-tri[0]))
    xf=unique_far(np.concatenate(xf),A,spacing)
    # Every such face sample is an explicit convex combination of three real hard inputs.
    er=np.arange(320)*2*np.pi/320;q=1.15
    point=joins.hard(np.array([q]),er,0)[0]
    outside=joins.hard(np.array([q]),er,.5)[0]
    N=2*(outside-point)
    Bu=(joins.hard(np.array([q]),er+1.e-6,.5)[0]-joins.hard(np.array([q]),er-1.e-6,.5)[0])/(2.e-6)
    Bu=Bu/np.linalg.norm(Bu,axis=1)[:,None]
    W=np.cross(N,Bu);Q=center+.5*axis
    xr=[]
    for ang in np.linspace(-2.8,2.8,113):
        direction=-np.cos(ang)*N+np.sin(ang)*W
        for dist in (1.003,1.014,1.030,1.065):
            xr.append(outside+dist*direction)
    # Include the plane and spherical-obstacle boundary layers, which a cubic interior grid can miss.
    lo=hard.min(0);hi=hard.max(0)
    grids=np.array(np.meshgrid(*[np.arange(l+.273*spacing,h,spacing) for l,h in zip(lo,hi)],indexing='ij')).reshape(3,-1).T
    xin=unique_far(np.r_[np.concatenate(xr),grids],np.r_[A,xf],spacing)
    dh=Delaunay(hard[hull.vertices],qhull_options="Qbb Qc Qz Q12")
    simplex=dh.find_simplex(xin);keep=simplex>=0
    X=xin[keep];V=hard[hull.vertices[dh.simplices[simplex[keep]]]]
    E=V[:,:3]-V[:,3,None];sv=np.linalg.svd(E,compute_uv=False)[:,-1]
    keep=sv>1.e-5;E=E[keep];V=V[keep];X=X[keep]
    weights=np.linalg.solve(E.swapaxes(1,2),(X-V[:,3])[:,:,None])[:,:,0]
    weights=np.c_[weights,1-weights.sum(1)]
    keep=(weights.min(1)>2.e-5)&(np.linalg.norm(np.einsum('ij,ijk->ik',weights,V)-X,axis=1)<2.e-12)
    X=np.r_[xf,X[keep]]
    dv=X-(center-.5*axis);z=dv@axis;h=np.linalg.norm(dv-z[:,None]*axis,axis=1)
    good=np.minimum(tree.query(X)[0]-cover,np.hypot(z,np.maximum(h-.12,0.)))-1
    return unique_far(X[good>2.e-6],A,spacing)


def main():
    out=Path('out');out.mkdir(exist_ok=True);pose=int(sys.argv[1]);dual=shared_rows()
    ar=np.load(next(Path('fresh').rglob('stage-4-actual-new-skin.npz')))
    A=ar['A'];nh=int(ar['hard_count']);hard=A[:nh]
    axis=np.array([0.,0.,1.]) if pose==0 else np.array([-20.,0.,99.])/101
    center=np.array([.12*pose,0.,-2.70]);pp=np.linspace(0,1.15,671);ang=np.arange(2560)*2*np.pi/2560
    tree=cKDTree(joins.hard(pp,ang,.5).reshape(-1,3))
    cover=joins.metric_speed(1.15)*((pp[1]-pp[0])/2+1.15*np.pi/len(ang))+1.e-10
    C=candidates(A,hard,axis,center,.056,tree,cover)
    print('TRUE_HULL_FACE_AND_RIM_FILLS',pose,len(A),len(C),cover,flush=True)
    A=np.r_[A,C];result=[]
    for stage in range(4):
        rec,data=dual(A,.5,110925+pose,retain=True);result.append(rec)
        (out/'all-hull-filled-skin-cells.json').write_text(json.dumps(result,indent=1))
        worst=rec['top_cells'][0]
        print('COMPLETE_REFINED_ENVELOPE',pose,stage,len(A),rec['global_gradient_radius'],
              rec['maximum_active_variance'],rec['finite_topology'],A[worst['ids']].tolist(),flush=True)
        np.savez_compressed(out/f'new-hull-skin-{stage}.npz',A=A,hard_count=nh,**{i:data[i] for i in ('T','tri','edges')})
        if rec['global_gradient_radius']>.490 or stage==3:break
        proposed=[]
        seen=set()
        for cell in rec['top_cells']:
            group=tuple(np.round(A[cell['ids']].mean(0)/.035).astype(int))
            if group in seen:continue
            seen.add(group)
            X=skin.candidate_pool(A[cell['ids']],.5,hard,.45,axis,center,tree,cover)
            if len(X):proposed.append(X)
        if not proposed:break
        C=unique_far(np.concatenate(proposed),A,.035)
        if not len(C):break
        print('ALL_ACTIVE_REGIONS_REFILLED',pose,stage,len(seen),len(C),flush=True)
        A=np.r_[A,C]

if __name__=='__main__':main()
