"""Refine an archived near-full q151 fold in a larger nested space using Schur sensitivities."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np
from scipy.optimize import brentq,minimize_scalar

from amplitude_fold_archive_readback_4f20805d import recover
from amplitude_fold_sensitivity_4f20805d import SOURCE,check_bracket,diagnose,material
from amplitude_grid_correct_4f20805d import coordinate_map,embed,ring_cs,save,verify_fields
from amplitude_paths_4f20805d import PathSolver,provenance
from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import sampler_audit


def key_for(h,c,tangent):
    return (round(float(h),12),round(float(c),12),bool(tangent))


def member(key):
    return hashlib.sha256(json.dumps(key).encode()).hexdigest()[:24]+'.npz'


class Sections:
    def __init__(self,shell,solver,degree,seed,directory,signature):
        self.s,self.solver,self.degree=shell,solver,degree
        self.seed=seed
        self.store=directory/signature[:20]
        self.store.mkdir(parents=True,exist_ok=True)
        self.history={}
        seen=set()
        for f in self.store.glob('*.npz'):
            with np.load(f,allow_pickle=False) as z:
                if str(z['signature'])!=signature:
                    raise ValueError('Different source or settings in this continuation cache')
                key=tuple(json.loads(str(z['key'])))
                x=z['x']
                rec=json.loads(str(z['record']))
                order=int(z['order'])
                if (f.name!=member(key) or order in seen or x.shape!=(self.s.size,)
                        or not np.isfinite(x).all() or not rec['stationary'] or rec['degree']!=self.degree
                        or abs(rec['C_over_C0']-key[1])>1e-8 or rec['frame_residual']>1e-8):
                    raise ValueError('Invalid continuation checkpoint')
                seen.add(order)
                self.history[key]=(x,rec,order)
        self.signature=signature
        self.restored=len(self.history)

    def keep(self,key,x,rec):
        if key in self.history:
            return self.history[key][:2]
        order=len(self.history)+1
        dest=self.store/member(key)
        tmp=dest.with_suffix('.tmp')
        with tmp.open('wb') as f:
            np.savez_compressed(f,x=x,key=json.dumps(key),record=json.dumps(rec,allow_nan=False),order=order,
                                signature=self.signature)
        tmp.replace(dest)
        self.history[key]=(x,rec,order)
        return x,rec

    def stationary(self,h,c,seed=None):
        key=key_for(h,c,False)
        if key in self.history:
            return self.history[key][:2]
        if seed is None:
            if self.history:
                nearest=min(self.history,key=lambda k:(abs(np.log(k[0]/h))+.8*abs(k[1]-c),self.history[k][2]))
                seed=self.history[nearest][0]
            else:
                seed=self.seed
        with material(self.s,h):
            x,rec=self.solver.solve(seed,self.degree,c*self.s.natural_C,False)
        if (not rec['stationary'] or rec['constraint_residual_mm']>1e-8 or rec['frame_residual']>1e-8
                or rec['registration_min_eigen_mm2']<=0 or rec['min_area_ratio']<=0):
            raise ValueError('Unresolved physical section or material constraint')
        return self.keep(key,x,rec)

    def tangent(self,h,c,f,seed=None):
        key=key_for(h,c,True)
        if key in self.history:
            x,r,_=self.history[key]
            return x,r
        x,native=self.stationary(h,c,seed)
        data=diagnose(self.s,self.solver,x,self.degree,c*self.s.natural_C,h,[f,f/2])
        if (not data['affine_sensitivities_valid'] or data['projected_gradient_inf']>2e-5
                or abs(data['r_N']-native['amplitude_reaction_N'])>1e-8):
            raise ValueError('Invalid stationary tangent or reaction')
        row=dict(native,hessian_min=data['transverse_min'],hessian_max=data['transverse_max'],
                 negative_modes=data['negative'],radial_stiffness_N_per_mm=data['k_N_per_mm'],schur=data)
        return self.keep(key,x,row)

    def reaction(self,h,c):
        return self.stationary(h,float(c))[1]['amplitude_reaction_N']


def actual_sides(bank,h,c,bounds,fraction):
    answer=[]
    for factor in (.99,1.01):
        hh=h*factor
        window=(max(bounds[0],c-.13),min(bounds[1],c+.13))
        search=minimize_scalar(lambda q:bank.reaction(hh,q),bounds=window,method='bounded',
                               options=dict(xatol=1e-5,maxiter=32))
        if not search.success:
            raise ValueError('Actual side minimum search did not converge')
        cm=float(search.x)
        fm=bank.reaction(hh,cm)
        roots=[]
        for edge in bounds:
            for p in np.linspace(cm,edge,9)[1:]:
                fp=bank.reaction(hh,float(p))
                if fm*fp<0:
                    lo,hi=sorted([cm,float(p)])
                    cf=float(brentq(lambda q:bank.reaction(hh,q),lo,hi,xtol=3e-7))
                    roots.append(dict(C_over_C0=cf,state=bank.tangent(hh,cf,fraction)[1]))
                    break
        answer.append(dict(h_mm=hh,min_reaction_C_over_C0=cm,min_reaction_N=fm,
                         scanned_bounds=list(window),sign_probes=list(bounds),stationary_roots=roots))
    return answer


def run(a,tmp):
    fold,old_x,origin=recover(a,tmp)
    check_bracket(fold)
    src=provenance(a.cache,(Path(__file__).name,'amplitude_fold_sensitivity_4f20805d.py',
                        'amplitude_fold_archive_readback_4f20805d.py','amplitude_grid_correct_4f20805d.py',
                        'amplitude_paths_4f20805d.py','phase_enrichment_4f20805d.py'))
    if src['input_sha256']!=fold['input_sha256'] or any(src['script_sha256'][k]!=fold['script_sha256'][k]
           for k in ('free_shell_4f20805d.py','q151_geometry.py','q151_ritz.py','ritz_tangent.py')):
        raise ValueError('Original material, trial field or geometry changed')
    src_grid=fold['grid']
    grid=tuple(map(int,a.grid.split(',')))
    if (len(grid)!=4 or grid[1]!=src_grid[1] or grid[2]<=src_grid[2] or grid[3]<src_grid[3]):
        raise ValueError('This entry requires a strictly higher meridional order with the original angular carrier')
    h=fold['fold']['h_mm']
    c=fold['fold']['C_over_C0']
    degree=fold['angle_deg']
    seed_h=fold['parameters']['seed_h']
    old=FreeShell(a.cache,*src_grid,seed_h,angles=fold.get('raw_angles_deg'),grid_dir=a.grid_dir)
    s=FreeShell(a.cache,*grid,seed_h,angles=old.angles,grid_dir=a.grid_dir)
    samplers=[sampler_audit(model) for model in (old,s)]
    z=embed(old,s,coordinate_map(old,s),old_x)
    checks=verify_fields(old,s,[(0,old_x,z)])[0]
    same=max(max(v['relative_l2']) for v in checks)
    rings=[[(model.grid.side[j],model.grid.q[j]) for j in model.rings] for model in (old,s)]
    cs=[(ring_cs(old,old_x,wh,degree),ring_cs(s,z,wh,degree)) for wh in rings]
    frame=float(np.max(abs(s.gauge@z)))
    if (same>1e-7 or max(float(abs(left-right).max()) for left,right in cs)>1e-8 or frame>1e-8
            or s.strains(z)['registration_min_eigen_mm2']<=0):
        raise ValueError('Nested original field, controls or pose failed independent transfer')
    solver=PathSolver(s,SimpleNamespace(maxiter=a.maxiter,stationarity=2e-5))
    # Only the six exact null-space constraints and original harmonic section
    # projection may alter the admitted physical seed.
    solver.frame_projection=np.eye(s.size)
    def interval(key):
        source=fold['parameters'][key]
        return tuple(map(float,source.split(',') if isinstance(source,str) else source))
    bounds,heights=interval('c_bounds'),interval('h_bounds')
    settings=dict(grid=list(grid),angle=degree,seed_h=seed_h,seed_c=c,c_bounds=list(bounds),
             h_bounds=list(heights),fd_fraction=a.fd_fraction,maxiter=a.maxiter,
             source_x=origin['x_sha256'],phase_snapshot_angles_deg=list(s.angles),bracket_fraction=.01)
    identity=[settings,src['script_sha256'],src['input_sha256'],np.__version__]
    signature=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()
    a.out.mkdir(parents=True,exist_ok=True)
    bank=Sections(s,solver,degree,z,a.out/'states',signature)
    result=dict(schema='q151-schur-local-radial-fold-v1',grid=list(grid),angle_deg=degree,C0_mm=s.natural_C,
            parameters=settings,raw_angles_deg=list(s.angles),source_parent=origin,input_grid=src_grid,
            sampler_checks=samplers,transfer_checks=checks,transfer_frame_residual=frame,
            transfer_material_controls=[(a.tolist(),b.tolist()) for a,b in cs],cache_identity=signature,
            restored_sections=bank.restored,analytic_corrections=[],rejected_trials=[],side_checks=[],bracket_verified=False,**src)
    # Keep this filename distinct from the signed final fold receipt so that
    # an interrupted search cannot accidentally masquerade as a complete fold.
    partial=a.out/'fold_search.json'
    save(partial,result)
    def merit(state,hh):
        # Original root search scales (r,dr/d(C/C0)) by height.
        return float(np.hypot(state['amplitude_reaction_N'],state['radial_stiffness_N_per_mm']*s.natural_C)/hh)
    x,row=bank.tangent(h,c,a.fd_fraction,z)
    for iteration in range(a.max_centers):
        g=row['schur']
        result['analytic_corrections'].append(dict(h_mm=h,C_over_C0=c,state=row))
        result['local_section_samples']=len(bank.history)
        save(partial,result)
        force_tol=min(3e-6,max(1e-12,.01*.01*h*abs(g['r_h_N_per_mm'])))
        if abs(g['r_N'])<force_tol and abs(g['k_N_per_mm'])<3e-6:
            break
        if not g['derivative_2pct']:
            result['status']='derivative refinement unresolved'
            save(partial,result)
            return
        dh,dc=g['predicted_delta_h_mm'],g['predicted_delta_C_over_C0']
        trust=min(1.,.18*h/max(abs(dh),1e-30),.035/max(abs(dc),1e-30))
        last=merit(row,h)
        accepted=None
        for scale in (trust,trust/2,trust/4,trust/8):
            hn,cn=h+scale*dh,c+scale*dc
            if not (heights[0]<hn<heights[1] and bounds[0]<cn<bounds[1]):
                continue
            try:
                xn,rn=bank.tangent(hn,cn,a.fd_fraction,x)
            except (ValueError,RuntimeError,np.linalg.LinAlgError) as exc:
                result['rejected_trials'].append(dict(h_mm=hn,C_over_C0=cn,error=str(exc)))
                continue
            if merit(rn,hn)<last:
                accepted=hn,cn,xn,rn
                break
        if accepted is None:
            result['status']='actual equilibrated Newton update did not decrease the scaled root residual'
            save(partial,result)
            return
        h,c,x,row=accepted
    else:
        result.update(status='center budget exhausted; no actual two-sided bracket',local_section_samples=len(bank.history))
        save(partial,result)
        return
    result['fold']=dict(h_mm=h,C_over_C0=c,state=row)
    try:
        result['side_checks']=actual_sides(bank,h,c,bounds,a.fd_fraction)
    except (ValueError,RuntimeError,np.linalg.LinAlgError) as exc:
        result.update(status='actual side verification unresolved',side_error=str(exc),local_section_samples=len(bank.history))
        save(partial,result)
        return
    margin=min(abs(q['min_reaction_N']) for q in result['side_checks'])
    result.update(local_section_samples=len(bank.history),
                  root_force_to_nearest_side_margin=abs(row['amplitude_reaction_N'])/max(margin,1e-30))
    # The same physical rechecks as for the original archive are required:
    # two actual roots below, opposite radial curvatures, positive transverse
    # Hessians and no located root above. No extrapolated root supplies a side.
    try:
        result['actual_bracket_audit']=check_bracket(dict(result,bracket_verified=True))
    except ValueError as exc:
        result['bracket_check_error']=str(exc)
    else:
        result['bracket_verified']=True
    result['center_derivatives_2pct']=bool(row['schur']['derivative_2pct'])
    result['native_fold_candidate']=result['bracket_verified'] and result['center_derivatives_2pct']
    result['status']='native finite-space diagnostic complete'
    result['scope']='Spatial convergence and independent-quadrature fold stationarity still require separate readbacks.'
    save(partial,result)
    save(a.out/'fold.json',result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--source',nargs=4,default=SOURCE,help='run, original case, artifact ID, ZIP SHA256')
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--archive',type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--grid',required=True,help='nr,nt,K,M, with larger K and original nt')
    p.add_argument('--fd-fraction',type=float,default=.001)
    p.add_argument('--max-centers',type=int,default=8)
    p.add_argument('--maxiter',type=int,default=650)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if not 0<a.fd_fraction<=.02 or min(a.max_centers,a.maxiter)<1:
        p.error('Invalid derivative or iteration budget')
    with tempfile.TemporaryDirectory(prefix='q151-speed-fold-') as tmp:
        run(a,Path(tmp))


if __name__=='__main__':
    main()
