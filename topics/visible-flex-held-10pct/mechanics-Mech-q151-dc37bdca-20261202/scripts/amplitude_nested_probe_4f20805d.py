"""Measure the newly available meridional descent of an identical fixed section."""
import argparse
import gc
import hashlib
import json
from pathlib import Path

import numpy as np
from amplitude_paths_4f20805d import PathSolver, provenance
from amplitude_fold_readback_4f20805d import readback
from free_shell_4f20805d import FreeShell
from q151_ritz import HALF


def membrane_distribution(s,x):
    """Meridional energy quantiles about the material equator, normalized by half-length."""
    _,_,e,_=s.forms_at(s.jets(x))
    mass=np.asarray(s.s.invariant(e,s.Cm)[0].sum(axis=1))
    distance=abs(s.grid.d-HALF)/HALF
    order=np.argsort(distance)
    cdf=np.cumsum(mass[order])
    if cdf[-1]<=1e-14:
        return None
    frac=mass/cdf[-1]
    out={'weighted_mean_equator_distance':float(frac@distance)}
    for quantile in (.1,.5,.9):
        index=min(np.searchsorted(cdf,cdf[-1]*quantile),len(order)-1)
        out[f'distance_at_{int(100*quantile)}pct_energy']=float(distance[order[index]])
    edges=np.array([0.,.03,.06,.12,.24,.45,.7,1.00000001])
    out['band_edges_fraction']=edges.tolist()
    out['energy_fractions']=np.histogram(distance,bins=edges,weights=frac)[0].tolist()
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--grid',default='64,128,5',help='identical integration nr,nt and angular cutoff M')
    p.add_argument('--levels',default='17,21,25,33',help='increasing meridional orders K')
    p.add_argument('--h',type=float,default=.02)
    p.add_argument('--angle',type=float,default=90.)
    p.add_argument('--fraction',type=float,default=.84)
    p.add_argument('--maxiter',type=int,default=1000)
    p.add_argument('--stationarity',type=float,default=2e-5)
    p.add_argument('--audit-orders',default='',help='CSV independent shoulder Gauss orders; 0 uses uniform subdivisions')
    p.add_argument('--audit-nr',type=int,default=96)
    p.add_argument('--audit-nt',type=int,default=192)
    p.add_argument('--fixed-tangent',action='store_true',help='assemble final fixed-C Hessian on each level')
    args=p.parse_args()
    nr,nt,M=map(int,args.grid.split(','))
    levels=list(map(int,args.levels.split(',')))
    if sorted(set(levels))!=levels or len(levels)<2 or min(levels)<1 or not 0<args.fraction<1:
        raise ValueError('nested positive K and an interior fixed amplitude are required')
    source=provenance(args.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','amplitude_fold_readback_4f20805d.py'))
    out=dict(schema='q151-nested-fixed-section-descent-v1',source=source,angle_degrees=args.angle,
             h_mm=args.h,fraction=args.fraction,nr=nr,nt=nt,M=M,levels=[],status='in_progress')
    args.out.parent.mkdir(parents=True,exist_ok=True)
    checkpoint=args.out.parent/'states'/args.out.stem
    checkpoint.mkdir(parents=True,exist_ok=True)
    prev=None
    def write():
        tmp=args.out.with_suffix('.tmp')
        tmp.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
        tmp.replace(args.out)
    for K in levels:
        s=FreeShell(args.cache,nr,nt,K,M,args.h,grid_dir=args.grid_dir)
        path=PathSolver(s,args)
        level=dict(K=K,ncoeff=s.size)
        C=args.fraction*s.natural_C
        if prev is None:
            seed=s.phase_seed(args.angle)
        else:
            oldK,base,extra,labels,old=prev
            if labels!=s.enrichment:
                raise ValueError('exact shape enrichment changed on identical integration grids')
            base_new=np.zeros(s.basis.shape)
            base_new[:,:oldK,:]=base
            seed=np.r_[base_new.ravel(),extra]
            E,g=s.energy_gradient(seed)
            Eold=old['total_J']*1000
            if abs(E-Eold)>1.e-8*max(1.,abs(E)):
                raise ValueError('embedded equilibrium changed on an identical quadrature')
            offset,rows,_,_,_,_,D,_=path.control(args.angle,True)
            Ccalc,Scalc=offset+rows@seed
            projected=D.T@g
            if max(abs(Ccalc-C),abs(Scalc),np.max(abs(s.gauge@seed)))>1.e-8:
                raise ValueError('embedded equilibrium violated physical controls')
            direction=-D@projected
            curvature=float(direction@s.hessian_action(seed)(direction))
            slope=float(g@direction)
            if slope<0:
                step=(-slope/curvature if curvature>0 else 1.)
                while step>1.e-12:
                    trial=seed+step*direction
                    et=s.energy_gradient(trial)[0]
                    if et<E and et<=E+1.e-4*step*slope:
                        break
                    step*=.5
                else:
                    step=0.;et=E
            else:
                step=0.;et=E
            level['embedded']=dict(from_K=oldK,total_J=E/1000,
                  previous_projected_gradient_inf=old['projected_gradient'],
                  new_projected_gradient_inf=float(np.max(abs(projected))),
                  new_projected_gradient_l2=float(np.linalg.norm(projected)),
                  strictly_admissible_trial_descent_J=(E-et)/1000,trial_step=step,
                  curvature_along_projected_descent=curvature,feasible_C_mm=float(Ccalc),
                  feasible_S_mm=float(Scalc))
            if step>0:
                seed=seed+step*direction
        x,r=path.solve(seed,args.angle,C,args.fixed_tangent)
        r['membrane_per_h_J_mm']=r['membrane_J']/args.h
        r['bending_per_h3_J_mm3']=r['bending_J']/args.h**3
        level['solution']=r
        level['frozen_readbacks']=[]
        for order in (map(int,args.audit_orders.split(',')) if args.audit_orders else ()):
            grad,obs=readback(s,x,args.audit_nr,args.audit_nt,order)
            _,_,_,_,A,_,D,_=path.control(args.angle,True)
            rx=np.linalg.solve(A@A.T,A@(path.W.T@grad))
            obs.update(projected_gradient_inf=float(np.max(abs(D.T@grad))),
                       projected_gradient_l2=float(np.linalg.norm(D.T@grad)),
                       radial_reaction_N=float(rx[0]))
            level['frozen_readbacks'].append(obs)
        level['membrane_distribution']=membrane_distribution(s,x)
        savefile=checkpoint/f'K{K}.npz'
        np.savez_compressed(savefile,x=x,grid=[nr,nt,K,M],natural_C=s.natural_C,record=json.dumps(r,allow_nan=False))
        level['state_sha256']=hashlib.sha256(savefile.read_bytes()).hexdigest()
        out['levels'].append(level)
        write()
        if not r['stationary'] or r.get('negative_modes'):
            raise RuntimeError(f'K={K} did not reach feasible stable-or-unchecked stationarity')
        prev=(K,x[:s.basis.size].reshape(s.basis.shape).copy(),x[s.basis.size:].copy(),list(s.enrichment),r)
        del s,path
        gc.collect()
    out['status']='complete_solver_grid'
    write()


if __name__=='__main__':
    main()
