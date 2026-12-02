"""Freeze a relaxed coefficient vector and read its energy on independent charts."""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.linalg import null_space
from amplitude_paths_4f20805d import PathSolver, provenance
from free_shell_4f20805d import NU, FreeShell
from q151_ritz import HALF, D, L, R, Ritz, dot, forms, partitions


def gauss_spans(edges,order):
    z,w=np.polynomial.legendre.leggauss(order)
    edges=np.unique(edges)
    m=(edges[1:]+edges[:-1])/2
    h=np.diff(edges)/2
    return (m[:,None]+h[:,None]*z).ravel(),(h[:,None]*w).ravel()


def readback(shell,x,nr,nt,native_order):
    u=np.arange(nt)*2*np.pi/nt
    energies=np.zeros(2)
    peaks=np.zeros(3)
    gradient=np.zeros(shell.size)
    for side in (1,-1):
        for chart,end in (('shoulder',L),('cap',R)):
            if native_order and chart=='shoulder':
                from q151_geometry import Q151Geometry
                if shell._geom is None:
                    shell._geom=Q151Geometry.from_cache(shell._source)
                d=shell._geom.data
                edges=np.r_[0.,end,d['knots'],d['lift_width'],.75*L]
                q,w=gauss_spans(np.clip(edges,0,end),native_order)
            else:
                n=nr if chart=='shoulder' else max(2,(nr+5)//6)
                extras=[HALF-.1*D,HALF-.15*D] if chart=='shoulder' else []
                q,w=partitions(0,end,n,extras)
            for i in range(0,len(q),16):
                sl=slice(i,i+16)
                sampler=shell.sample(chart,q[sl],u,side)
                a0,b0,_,j=forms(sampler.grid.y0)
                y=sampler.jets(x)
                a,b,normal,current_jac=forms(y)
                inv=1/j**2
                ai=(a0[2]*inv,-a0[1]*inv,a0[0]*inv)
                e=(np.asarray(a)-a0)/2
                k=np.asarray(b)-b0
                area=j*w[sl,None]*(2*np.pi/nt)
                def invariants(v):
                    a,b,c=v
                    return ai[0]*a+2*ai[1]*b+ai[2]*c,inv*(a*c-b*b)
                natural=SimpleNamespace(ai=ai,detai=inv,weights=area)
                wm,S=Ritz.invariant(natural,e,shell.Cm)
                wb,B=Ritz.invariant(natural,k,shell.Cb)
                energies+=np.array([wm.sum(),wb.sum()])/1000
                sv,bv=([v[...,None] for v in pack] for pack in (S,B))
                p0,pu,rr,ru,uu=y[1:]
                gn=bv[0]*rr+2*bv[1]*ru+bv[2]*uu
                gc=(gn-dot(gn,normal)[...,None]*normal)/np.maximum(current_jac,1e-18)[...,None]
                force=np.stack((sv[0]*p0+sv[1]*pu+np.cross(pu,gc),
                                sv[1]*p0+sv[2]*pu+np.cross(gc,p0),
                                bv[0]*normal,2*bv[1]*normal,bv[2]*normal))
                gradient+=sampler.basis.adj(force)
                outsign=side*(-1 if chart=='shoulder' else 1)
                for idx,tensor in enumerate((e,e-outsign*shell.h*k/2,e+outsign*shell.h*k/2)):
                    tr,det=invariants(tensor)
                    absmax=.5*abs(tr)+np.sqrt(np.maximum(.25*tr**2-det,0))
                    peaks[idx]=max(peaks[idx],float(absmax.max()))
    exact=shell.sample('shoulder',np.array([0.]),u,1)
    radial=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    eq=[]
    for field in (exact.grid.y0,exact.jets(x)):
        xy=np.einsum('uc,uc->u',field[0,0],radial)
        eq.append([float(2*np.mean(xy*trig(2*u))) for trig in (np.cos,np.sin)])
    return gradient,dict(nr=nr,nt=nt,native_shoulder_gauss=native_order,
                membrane_J=energies[0],bending_J=energies[1],total_J=sum(energies),
                mid_abs=peaks[0],exterior_abs=peaks[1],interior_abs=peaks[2],
                surface_abs=max(peaks[1:]),exact_equator_natural_mm=eq[0],exact_equator_deformed_mm=eq[1])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--grid',default='12,64,7,7')
    p.add_argument('--audit-grids',default='24,128;48,256')
    p.add_argument('--native-order',type=int,default=0)
    p.add_argument('--h',type=float,default=.1)
    p.add_argument('--angle',type=float,default=90.)
    p.add_argument('--fraction',type=float,default=.84)
    p.add_argument('--fold',type=Path)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    source=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py'))
    fold=json.loads(args.fold.read_text()) if args.fold else None
    if fold:
        grid=fold['grid']
        h,angle,fraction=fold['fold']['h_mm'],fold['angle_deg'],fold['fold']['C_over_C0']
    else:
        grid=tuple(map(int,args.grid.split(',')))
        h,angle,fraction=args.h,args.angle,args.fraction
    s=FreeShell(args.cache,*grid,h,angles=fold.get('raw_angles_deg') if fold else None,grid_dir=args.grid_dir)
    path=PathSolver(s,SimpleNamespace(maxiter=650,stationarity=2e-5))
    x,r=path.solve(s.phase_seed(angle),angle,s.natural_C*fraction,True)
    if not r['stationary'] or r['negative_modes'] or r['registration_min_eigen_mm2']<=0:
        raise RuntimeError('section, proper body frame or stationarity check failed')
    if fold and abs(r['total_J']/fold['fold']['state']['total_J']-1)>1e-7:
        raise ValueError('regenerated fixed section is a different branch from the fold')
    audit=[]
    _,controls=s.projected_equator(np.deg2rad(angle))
    A=controls@path.W
    tangent=path.W@null_space(A)
    for mesh in args.audit_grids.split(';'):
        nr,nt=map(int,mesh.split(','))
        gradient,obs=readback(s,x,nr,nt,args.native_order)
        projected=tangent.T@gradient
        reactions=np.linalg.solve(A@A.T,A@(path.W.T@gradient))
        obs['frozen_projected_gradient_inf']=float(abs(projected).max())
        obs['frozen_projected_gradient_2']=float(np.linalg.norm(projected))
        obs['frozen_radial_reaction_N']=float(reactions[0])
        pair=np.array(obs['exact_equator_deformed_mm'])
        ray=np.array([np.cos(np.deg2rad(2*angle)),np.sin(np.deg2rad(2*angle))])
        obs['exact_equator_C_mm']=float(pair@ray)
        obs['exact_equator_S_mm']=float(-ray[1]*pair[0]+ray[0]*pair[1])
        audit.append(obs)
    out=dict(schema='q151-free-frozen-field-v1',grid=list(grid),h_mm=h,angle_deg=angle,
             target_fraction=fraction,C0_mm=s.natural_C,solver=r,independent=audit,
             **source,fold_input_sha256=hashlib.sha256(args.fold.read_bytes()).hexdigest() if fold else None)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
