"""Nested harmonic extension and equilibrated global fluxes on two retained physical disks."""
import argparse
import gc
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu


def unique_file(root, name):
    files=list(root.rglob(name))
    if len(files)!=1:
        raise ValueError((name,files))
    return files[0]


def energy_data(x,f):
    e1=x[f[:,1]]-x[f[:,0]]
    e2=x[f[:,2]]-x[f[:,0]]
    c=np.cross(e1,e2)
    q=np.linalg.norm(c,axis=1)
    nc=c/(q*q)[:,None]
    grad=np.stack((np.cross(nc,e2-e1),np.cross(nc,-e2),np.cross(nc,e1)),axis=1)
    return q/2,(q/2)[:,None,None]*(grad@grad.swapaxes(1,2))


def nested(f,n):
    edges=f[:,[0,1,1,2,2,0]].reshape(-1,2)
    codes=np.min(edges,axis=1).astype(np.int64)*n+np.max(edges,axis=1)
    code,idx,inv,cnt=np.unique(codes,return_index=True,return_inverse=True,return_counts=True)
    if not np.all((cnt==1)|(cnt==2)):
        raise ValueError('Nonmanifold mesh')
    mid=np.arange(len(code),dtype=np.int32)+n
    ab,bc,ca=mid[inv].reshape(-1,3).T
    a,b,c=f.T
    blocks=[np.column_stack(q) for q in [(a,ab,ca),(ab,b,bc),(ca,bc,c),(bc,ca,ab)]]
    boundary=edges[idx[cnt==1]]
    mids=mid[cnt==1]
    directed=np.vstack([np.column_stack([boundary[:,0],mids]),np.column_stack([mids,boundary[:,1]])])
    return blocks,np.column_stack([code//n,code%n]).astype(np.int32),directed


def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
def sub(a,b):return down(a[0]-b[1]),up(a[1]-b[0])
def add(a,b):return down(a[0]+b[0]),up(a[1]+b[1])
def mul(a,b):
    terms=np.stack([a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]])
    return down(terms.min(axis=0)),up(terms.max(axis=0))
def sq(a):
    lo,hi=a
    return np.maximum(0,down(np.where((lo<=0)&(hi>=0),0,np.minimum(lo*lo,hi*hi)))),up(np.maximum(lo*lo,hi*hi))
def component(a,k):return a[0][...,k],a[1][...,k]
def point(a):return a,a
def edges(x,f):
    return sub(point(x[f[:,1]]),point(x[f[:,0]])),sub(point(x[f[:,2]]),point(x[f[:,0]]))
def pos_sum(a):
    lo,hi=a
    if lo.min()<0 or not np.isfinite(hi).all():raise ArithmeticError('invalid energy enclosure')
    e=2.*len(lo)*np.finfo(np.float64).eps
    return float(down(lo.sum()*(1-e))),float(up(hi.sum()*(1+e)))
def area_interval(e1,e2):
    sums=point(np.zeros_like(component(e1,0)[0]))
    for k in range(3):
        j=(k+1)%3;l=(k+2)%3
        cross=sub(mul(component(e1,j),component(e2,l)),mul(component(e1,l),component(e2,j)))
        sums=add(sums,sq(cross))
    return down(np.sqrt(np.maximum(sums[0],0))),up(np.sqrt(sums[1]))
def energy_intervals(x,f,blocks,fields):
    # Fine corner maps have both material edges e1/2,e2/2, and the central
    # triangle has both negated. Energy in two dimensions is scale invariant.
    totals=[point(0.) for _ in fields]
    for offset in range(0,len(f),4800):
        end=min(offset+4800,len(f));sl=slice(offset,end)
        e1,e2=edges(x,f[sl]);den=area_interval(e1,e2)
        if np.min(den[0])<=0:raise ArithmeticError('uncertified physical area')
        for j,(z,refined) in enumerate(fields):
            chosen=blocks if refined else [f]
            for b in chosen:
                v1,v2=edges(z,b[sl])
                ss=point(np.zeros(end-offset))
                for k in range(2):
                    for l in range(3):
                        vec=sub(mul(component(v1,k),component(e2,l)),mul(component(v2,k),component(e1,l)))
                        ss=add(ss,sq(vec))
                val=(np.maximum(0,down((ss[0]/den[1])*.25)),up((ss[1]/den[0])*.25))
                totals[j]=add(totals[j],pos_sum(val))
    return totals


def boundary_integral(uedge,pedge,b):
    total=point(0.)
    area=point(0.)
    for i,j in b:
        for k in range(2):
            dp=mul(add(point(pedge[i,k]),point(pedge[j,k])),point(.5))
            total=add(total,mul(dp,sub(point(uedge[j,k]),point(uedge[i,k]))))
        area=add(area,mul(point(.5),sub(mul(point(uedge[i,0]),point(uedge[j,1])),
                                         mul(point(uedge[i,1]),point(uedge[j,0])))))
    return total,area


def disk(cfg,folder,out,k,world,faces):
    with np.load(unique_file(folder,f'current-whole-disk-{k}-load.npz')) as bank:
        ids=bank['material_ids'];old=np.asarray(bank['u']);prior_adjoint=bank['adjoint']
    lookup=np.full(len(world),-1,np.int32);lookup[ids]=np.arange(len(ids),dtype=np.int32)
    f=lookup[faces];f=f[(f>=0).all(axis=1)]
    x=world[ids];n=len(x)
    a,lk=energy_data(x,f)
    blocks,ends,bd=nested(f,n)
    nv=n+len(ends);fixed=np.unique(bd.ravel());inside=np.ones(nv,bool);inside[fixed]=False
    lift=np.vstack([old,.5*(old[ends[:,0]]+old[ends[:,1]])])
    stiffness=None
    for tri in blocks:
        km=coo_matrix((lk.ravel(),(np.repeat(tri,3,axis=1).ravel(),np.tile(tri,(1,3)).ravel())),shape=(nv,nv)).tocsr()
        stiffness=km if stiffness is None else stiffness+km
    del km,lk;gc.collect()
    interior=np.flatnonzero(inside)
    factor=splu(stiffness[interior][:,interior].tocsc(),permc_spec='MMD_AT_PLUS_A')
    delta=np.zeros_like(lift)
    delta[interior]=factor.solve(-(stiffness@lift)[interior])
    u=lift+delta
    del factor;gc.collect()
    np.savez_compressed(out/f'nested-primal-{k}.npz',u=u,coarse_to_fine_edges=ends,material_ids=ids,
                       physical_faces=f,oriented_boundary_edges=bd)
    print('NESTED_PRIMAL_READY',k,nv,flush=True)
    rhs=np.zeros_like(lift)
    inc=.5*(lift[bd[:,1]]-lift[bd[:,0]])
    np.add.at(rhs,bd[:,0],inc);np.add.at(rhs,bd[:,1],inc)
    pin=int(fixed[0]);free=np.arange(nv)!=pin
    factor=splu(stiffness[free][:,free].tocsc(),permc_spec='MMD_AT_PLUS_A')
    stream=np.zeros_like(lift)
    stream[free]=factor.solve(rhs[free])
    del factor;gc.collect()
    np.savez_compressed(out/f'equilibrated-stream-{k}.npz',stream=stream)
    e0,ef,es,edelta=energy_intervals(x,f,blocks,[(old,False),(u,True),(stream,True),(delta,True)])
    # For the exact polygonal trace use dyadic refined boundary data as saved.
    # Midpoint rounding can mismatch the exactly inherited trace. Extend those
    # boundary differences by zero at all remaining fine vertices and price the
    # energy/seminorm perturbation by triangle inequality.
    err=np.zeros((nv,2))
    for idx,(i,j) in enumerate(ends,start=n):
        if inside[idx]:continue
        # Knuth TwoSum: hi+lo is the exact dyadic sum.
        for c in range(2):
            left,right=old[i,c],old[j,c];hi=left+right
            z=hi-left;lo=(left-(hi-z))+(right-z)
            err[idx,c]=lo*.5
    serr=energy_intervals(x,f,blocks,[(err,True)])[0]
    fixlo=float(down(max(0.,down(np.sqrt(ef[0]))-up(np.sqrt(serr[1])))**2))
    fixhi=float(up(up(up(np.sqrt(ef[1]))+up(np.sqrt(serr[1])))**2))
    bflux,barea=boundary_integral(u,stream,bd)
    bfix,afix=boundary_integral(err,stream,bd)
    trueflux=add(bflux,bfix)
    true_lower=sub(trueflux,es)[0]
    if true_lower>fixhi or fixhi>e0[1]+1e-8:
        raise ArithmeticError(('inconsistent energy interval',true_lower,fixhi,e0))
    coarse_boundary=bd[::1]
    poly_axis=abs(.5*np.sum(lift[coarse_boundary[:,0],0]*lift[coarse_boundary[:,1],1]-lift[coarse_boundary[:,0],1]*lift[coarse_boundary[:,1],0]))
    # Face-aligned density jump lower bound at the saved coarse map.
    z=old[:,0]+1j*old[:,1]
    v1=z[f[:,1]]-z[f[:,0]];v2=z[f[:,2]]-z[f[:,0]]
    ar=abs(np.imag(v1.conj()*v2))/2; logr=np.log(a/ar)
    edgekeys=np.sort(f[:,[0,1,1,2,2,0]].reshape(-1,2),axis=1)
    codes=edgekeys[:,0].astype(np.int64)*n+edgekeys[:,1]
    order=np.argsort(codes);pairs=np.flatnonzero(np.diff(codes[order])==0)
    aa=order[pairs]//3;bb=order[pairs+1]//3
    jump=float(np.sum(np.minimum(ar[aa],ar[bb])*(logr[aa]-logr[bb])**2)/12)
    report=dict(half=k,coarse_vertices=n,fine_vertices=nv,fine_triangles=4*len(f),
                 finite_trace_polygon_area=poly_axis,coarse_energy=e0,fine_primal_energy=[fixlo,fixhi],
                 dual_boundary_flux=trueflux,stream_energy=es,continuum_PL_energy_lower=float(true_lower),
                 normalized_unresolved_gap=[true_lower/poly_axis-1,fixhi/poly_axis-1],
                 original_nodal_energy_correction=edelta,midpoint_trace_defect_energy=serr,
                 same_mesh_density_jump_lower_floating=jump,
                 all_hard_world_unchanged=True,continuum_smooth_surface_certified=False)
    (out/f'nested-full-physical-flux-{k}.json').write_text(json.dumps(report))
    print('NESTED_WHOLE_PHYSICAL_DISK_FLUX',json.dumps(report),flush=True)
    return report


def main():
    pp=argparse.ArgumentParser()
    pp.add_argument('config');pp.add_argument('folder');pp.add_argument('out')
    args=pp.parse_args();cfg=json.loads(Path(args.config).read_text())
    folder=Path(args.folder);out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    with np.load(unique_file(folder,cfg['parent_member'])) as d:
        world=d['V'];faces=d['F']
    reports=[disk(cfg,folder,out,k,world,faces) for k in range(2)]
    (out/'both-disk-rigorous-flux-bounds.json').write_text(json.dumps(reports))


if __name__=='__main__':
    main()
