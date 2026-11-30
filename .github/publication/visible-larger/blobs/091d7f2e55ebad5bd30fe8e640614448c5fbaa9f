"""Run one independent physical family through all three spatial and temporal refinements."""
import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse import vstack
from scipy.sparse.linalg import lsmr

from r1034_cartesian_torus import Body, CHARTS
from r1034_closed_field_space import Grid, Space, LEVELS, angular_nodes, add_field
from r1034_physical_step import Objective, fit
from r1034_whole_diagnostics import Boundaries, Diagnostics
from closed_body_mesh_terminal import write_mesh


def sha(arr):
    return hashlib.sha256(np.asarray(arr,dtype='<f8').tobytes()).hexdigest()


def save(path,doc):
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(doc,sort_keys=True,separators=(',',':'),
                              allow_nan=False)+'\n',encoding='utf-8')
    os.replace(temp,path)


def project(old,space,grid,body,basis,t):
    S,T=old
    ob=S.features(body,grid)
    mats=vstack([basis[0],.035*basis[1],.035*basis[2]],format='csr')
    init=np.vstack([ob[0]@T(t),.035*(ob[1]@T(t)),.035*(ob[2]@T(t))])
    return np.column_stack([lsmr(mats,init[:,j],damp=1.e-5,atol=1.e-8,
                          btol=1.e-8,maxiter=100)[0] for j in range(3)])


def run(family,out):
    body=Body()
    out.mkdir(parents=True,exist_ok=True)
    meshdir=out/'closed-body-mesh'
    meshdir.mkdir(exist_ok=True)
    enriched=int(family.startswith('enriched'))
    reverse=family.endswith('reverse')
    previous=None
    for lev,(na,nr,nt,_,_,_,_) in enumerate(LEVELS):
        space=Space(body,lev,enriched)
        bags={kind:{} for kind in ('ports','transfer','stage','images','meshes')}
        stamps=np.linspace(0,1,7)
        saved=[]
        for mode in ('native','doubled'):
            double=mode=='doubled'
            count=2*nt-1 if double else nt
            # The doubled spatial grid also contains the midpoints of every
            # native angular interval, including the true concave transitions.
            u=angular_nodes(na+8*enriched)
            if double:
                u=np.sort(np.r_[u,(u+np.r_[u[1:],u[0]+2*np.pi])/2])
            rad=nr+enriched+(2 if double else 0)
            grid=Grid(body,u,rad)
            basis=space.features(body,grid)
            obj=Objective(grid,basis)
            diag=Diagnostics(grid)
            boundaries=Boundaries(body,space,u)
            phases=np.linspace(0,1,count)
            order=np.arange(count)[::-1] if reverse else np.arange(count)
            rows={k:[None]*count for k in bags}
            accepted=np.zeros((count,space.size,3))
            initial=np.zeros((space.size,3))
            past_t=None
            for k in order:
                t=float(phases[k])
                if past_t is None:
                    if previous is not None:
                        initial=(previous[1](t) if previous[0] is space else
                                 project(previous,space,grid,body,basis,t))
                elif previous is not None and previous[0] is space:
                    initial=initial+previous[1](t)-previous[1](past_t)
                base=grid.field0 if t==0 else grid.base(body,t)
                c,history=fit(obj,base,initial,lev,t,enriched)
                initial=c.copy()
                accepted[k]=c
                past_t=t
                # The measured jet is reconstructed from the committed physical
                # coefficient field at the actual material/phase address.
                j=add_field(base,basis,c)
                ports=boundaries.read(body,t,c)
                stage,transfer,images=diag.read(j,t,ports,history)
                frame=dict(phase=t,coefficient_sha256=sha(c))
                for typ,val in (('ports',ports),('stage',stage),('transfer',transfer),('images',images)):
                    rows[typ][k]={**frame,**val}
                rows['meshes'][k]={**frame,'whole_vertices':len(j),
                       'whole_faces':len(grid.faces),'whole_position_sha256':sha(j[:,0])}
                print(json.dumps({'family':family,'level':lev,'mode':mode,'phase':t,
                    'relative_gram':stage['relative_gram'],'finite_radius':stage['finite_radius']},
                    separators=(',',':')),flush=True)
            spline=CubicSpline(phases,accepted,axis=0,bc_type='natural')
            previous=(space,spline)
            meta=dict(rows=rows['stage'],angular_nodes=len(u),radial_base=rad,
                      whole_vertices=len(grid.v),material_charts=list(CHARTS),phase_count=count,
                      coefficient_count=3*space.size,time_spline='natural cubic in physical words',
                      first_time_derivative_sha256=sha(spline(phases,1)),
                      second_time_derivative_sha256=sha(spline(phases,2)))
            for key in bags:
                bags[key][mode]={**meta,'rows':rows[key]}
            if double:
                for a,t in enumerate(stamps):
                    c=spline(t)
                    base=grid.field0 if t==0 else grid.base(body,float(t))
                    p=add_field(base,basis,c)[:,0]
                    path=meshdir/f'r1034-{family}-level-{lev}-phase-{a}.ply.gz'
                    info=write_mesh(path,p,grid.faces,sha(c),float(t))
                    saved.append(dict(phase=float(t),**info))
        for key,bag in bags.items():
            result=dict(kind=key,level=lev,family=family,**bag)
            if key=='meshes':
                result['rows']=saved
            save(out/f'{key}-{lev}.json',result)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--family',required=True,choices=['standard-forward','standard-reverse',
                                      'enriched-forward','enriched-reverse'])
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    run(args.family,args.out)
