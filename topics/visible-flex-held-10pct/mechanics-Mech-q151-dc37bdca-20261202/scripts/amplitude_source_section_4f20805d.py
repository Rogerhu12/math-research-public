"""Polish one signed fixed-C state against original material spans in its unchanged Ritz frame."""
import argparse
from copy import copy
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

from amplitude_grid_correct_4f20805d import DEFAULT_SOURCE,archive_source,save,sha
from amplitude_native_quadrature import NativeQuadrature
from amplitude_paths_4f20805d import PathSolver,provenance
from free_paths_readback_4f20805d import choose_root,verified_rows
from free_shell_4f20805d import FreeShell
from q151_geometry import Q151Geometry
from q151_ritz import forms


class OriginalSpans:
    def __init__(self,shell,order,nangle):
        self.shell=shell
        self.geom=Q151Geometry.from_cache(shell._source)
        self.rule=NativeQuadrature(self.geom,order,nangle)

    def blocks(self):
        for side in (1,-1):
            for chart in ('shoulder','cap'):
                q,w,u,wu=self.rule.integration(chart,side)
                outsign=-side if chart=='shoulder' else side
                count=max(1,2048//len(u))
                for start in range(0,len(q),count):
                    part=slice(start,start+count)
                    view=self.shell.sample(chart,q[part],u,side)
                    ref=copy(self.shell.s)
                    ref.a,ref.b,_,jac=forms(view.grid.y0)
                    inv=1/jac**2
                    ref.detai,ref.ai=inv,(ref.a[2]*inv,-ref.a[1]*inv,ref.a[0]*inv)
                    ref.weights=jac*w[part,None]*wu[None,:]
                    block=copy(self.shell)
                    block.basis,block.grid,block.s=view.basis,view.grid,ref
                    yield block,jac,outsign

    def evaluate(self,x,probes=()):
        grad=np.zeros_like(x)
        hv=[np.zeros_like(x) for _ in probes]
        membrane=bending=0.
        peaks=np.zeros(3)
        minarea=np.inf
        for block,j0,sign in self.blocks():
            y=block.jets(x)
            # Use the exact production first/second variation at these jets.
            # This block is private to the current quadrature pass.
            block.jets=lambda _,jets=y:jets
            _,g=block.energy_gradient(x)
            grad+=g
            _,j,e,k=block.forms_at(y)
            ref=block.s
            membrane+=float(ref.invariant(e,block.Cm)[0].sum())
            bending+=float(ref.invariant(k,block.Cb)[0].sum())
            minarea=min(minarea,float(np.min(j/j0)))
            for i,f in enumerate((e,e-sign*block.h*k/2,e+sign*block.h*k/2)):
                a,b,c=f
                mid=.5*(ref.ai[0]*a+2*ref.ai[1]*b+ref.ai[2]*c)
                rad=np.sqrt(np.maximum(mid**2-ref.detai*(a*c-b*b),0))
                peaks[i]=max(peaks[i],float(np.max(abs(mid)+rad)))
            if len(probes):
                action=block.hessian_action(x)
                for vec,total in zip(probes,hv):
                    total+=action(vec)
        obs=dict(membrane_J=membrane/1000,bending_J=bending/1000,total_J=(membrane+bending)/1000,
                 quadrature_mid_abs=float(peaks[0]),quadrature_exterior_abs=float(peaks[1]),
                 quadrature_interior_abs=float(peaks[2]),min_area_ratio=float(minarea))
        return obs,grad,hv

    def line(self,x,dx,steps):
        energies=np.zeros(len(steps))
        minarea=np.full(len(steps),np.inf)
        for block,j0,_ in self.blocks():
            y=block.jets(x)
            dy=block.basis.apply(dx)
            for i,t in enumerate(steps):
                _,j,e,k=block.forms_at(y+t*dy)
                v=(block.s.invariant(e,block.Cm)[0].sum()+block.s.invariant(k,block.Cb)[0].sum())
                energies[i]+=v
                minarea[i]=min(minarea[i],float(np.min(j/j0)))
        return energies,minarea


def native_tangent(shell,x,D):
    action=shell.hessian_action(x)
    matrix=np.column_stack([D.T@action(d) for d in D.T])
    return eigh((matrix+matrix.T)/2)


def write_array(path,x,contract,iteration):
    tmp=path.with_suffix('.tmp')
    with tmp.open('wb') as stream:
        np.savez_compressed(stream,x=x,contract=contract,iteration=iteration)
    tmp.replace(path)


def run(a,tmp):
    request=SimpleNamespace(base=a.base,archive=a.archive,source=DEFAULT_SOURCE,kind='amplitude')
    path,receipt_file,receipt=archive_source(request,tmp)
    doc=json.loads(path.read_bytes())
    original=doc['provenance']
    signed=[original['input_sha256'],original['script_sha256'],original['parameter_sha256'],
            original['settings'],original['numpy']]
    if hashlib.sha256(json.dumps(signed,sort_keys=True).encode()).hexdigest()!=doc['checkpoint_signature']:
        raise ValueError('Original coordinate signature differs')
    root=choose_root(path.parent/'states',path,doc)
    entries=verified_rows(path,root,doc,receipt)
    if not 0<=a.ordinal<len(entries):
        raise ValueError('Unknown source ordinal')
    entry=entries[a.ordinal]
    row=entry['row']
    if row['target_mm'] is None:
        raise ValueError('A fixed-C section is required')
    with np.load(entry['path'],allow_pickle=False) as z:
        parent=z['x']
    names=(Path(__file__).name,'amplitude_grid_correct_4f20805d.py','amplitude_paths_4f20805d.py',
           'amplitude_native_quadrature.py','amplitude_free_spline.py','phase_mechanics.py','free_paths_readback_4f20805d.py')
    src=provenance(a.cache,names)
    if original['input_sha256']!=src['input_sha256'] or any(
        original['script_sha256'][k]!=src['script_sha256'][k] for k in
        ('free_shell_4f20805d.py','ritz_tangent.py','q151_ritz.py','q151_geometry.py')):
        raise ValueError('Original physical model differs')
    grid=[doc[k] for k in ('nr','nt','K','M')]
    shell=FreeShell(a.cache,*grid,doc['h_mm'],angles=doc['raw_angles_deg'],scale=doc['scale'],grid_dir=a.grid_dir)
    if shell.size!=len(parent) or abs(shell.natural_C-doc['C0_mm'])>1e-9:
        raise ValueError('Original coefficient and ring dimensions differ')
    offset,rows=shell.projected_equator(np.deg2rad(row['degree']))
    target=np.array([row['target_mm'],0.])
    def admissibility(x):
        return (float(np.max(abs(shell.gauge@x))),float(np.max(abs(offset+rows@x-target))))
    if max(admissibility(parent))>1e-8 or abs(shell.energy_gradient(parent)[0]/1000-row['total_J'])>max(1e-12,1e-9*abs(row['total_J'])):
        raise ValueError('Original physical state did not replay')
    solver=PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=doc['stationarity_gate']))
    D=solver.control(row['degree'],True)[6]
    native_projected=float(np.max(abs(D.T@shell.energy_gradient(parent)[1])))
    if native_projected>doc['stationarity_gate'] or row['projected_gradient']>doc['stationarity_gate']:
        raise ValueError('Original tangent stationarity did not replay')
    JW=rows@solver.W
    rule=OriginalSpans(shell,a.order,a.nt)
    qmeta=rule.rule.metadata()
    contract=dict(source_document_sha256=sha(path),source_receipt_sha256=sha(receipt_file),
                  source_x_sha256=entry['x_sha256'],source_npz_sha256=entry['npz_sha256'],
                  original_archive=list(DEFAULT_SOURCE),source_revision=original['source_revision'],
                  original_signature=doc['checkpoint_signature'],ordinal=a.ordinal,degree=row['degree'],
                  C_over_C0=row['C_over_C0'],target_C_mm=row['target_mm'],
                  native_grid=grid,source_phase_angles_deg=doc['raw_angles_deg'],
                  original_ring_q=shell.grid.q[shell.rings].tolist(),
                  positive_weight_axes=qmeta,implementation_sha256=src['script_sha256'])
    signature=hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    a.out.mkdir(parents=True,exist_ok=True)
    dest=a.out/'states'/'original_span_fixed_section.npz'
    dest.parent.mkdir(parents=True,exist_ok=True)
    x=parent.copy()
    count=0
    if a.resume:
        with np.load(a.resume,allow_pickle=False) as z:
            if str(z['contract'])!=signature:
                raise ValueError('Resume state differs from immutable coordinate and quadrature contract')
            x=z['x']
            count=int(z['iteration'])
        if x.shape!=parent.shape or not np.isfinite(x).all() or max(admissibility(x))>1e-8:
            raise ValueError('Invalid resumed fixed section')
    result=dict(schema='q151-original-span-fixed-section-4f20805d-v1',contract=contract,contract_sha256=signature,
                readback_provenance=src,native_parent=row,stationarity_threshold=doc['stationarity_gate'],
                native_replayed_projected_inf=native_projected,status='working',iterations=[],resume_from_iteration=count)
    obs,g,_=rule.evaluate(x)
    values,vectors=None,None
    for iteration in range(count,count+a.max_steps+1):
        p=D.T@g
        pose,control=admissibility(x)
        registration=float(shell.strains(x)['registration_min_eigen_mm2'])
        C,S=offset+rows@x
        lag=-np.linalg.solve(JW@JW.T,JW@(solver.W.T@g))
        current=dict(iteration=iteration,**obs,registration_min_eigen_mm2=registration,
                     radial_energy_slope_N=float(-lag[0]),torque_Nm=float((2*S*lag[0]-2*C*lag[1])/1000),
                     projected_inf=float(np.max(abs(p))),
                     projected_l2=float(np.linalg.norm(p)),frame_residual=pose,control_residual_mm=control,
                     x_sha256=hashlib.sha256(x.tobytes()).hexdigest())
        result['iterations'].append(current)
        write_array(dest,x,signature,iteration)
        save(a.out/'original_span_section.json',result)
        if pose>1e-8 or control>1e-8 or obs['min_area_ratio']<=0 or registration<=0:
            result['status']='inadmissible';break
        if current['projected_inf']<=doc['stationarity_gate']:
            result['status']='stationary_on_declared_source_quadrature';break
        if iteration==count+a.max_steps:
            result['status']='step_budget_exhausted';break
        if values is None:
            values,vectors=native_tangent(shell,x,D)
            result['compact_tangent_range']=[float(values[0]),float(values[-1])]
        dz=-(vectors@((vectors.T@p)/values)) if values[0]>0 else -p
        slope=float(p@dz)
        if not np.isfinite(slope) or slope>=0:
            result['status']='no_descent_direction';break
        dx=D@dz
        steps=np.array(sorted(set([.875,.75,.625,.375]+[2.**(-i) for i in range(12)]),reverse=True))
        if iteration==count:
            # Central differences use the same actual span energies as Armijo.
            # Normalize the probe in whitened tangent coordinates so its error
            # comparison has the same scale as projected stationarity.
            length=float(np.linalg.norm(dz))
            eps=1e-4
            probe_step=eps/length
            probe_steps=np.array([probe_step,-probe_step,probe_step/2,-probe_step/2])
            all_energy,all_area=rule.line(x,dx,np.r_[steps,probe_steps])
            energies,area=all_energy[:-4],all_area[:-4]
            fd1=(all_energy[-4]-all_energy[-3])/(2*eps)
            fd2=(all_energy[-2]-all_energy[-1])/eps
            predicted=slope/length
            error=abs((4*fd2-fd1)/3-predicted)
            current['source_first_variation']=dict(half_steps=[eps,eps/2],central=[float(fd1),float(fd2)],
                analytic=float(predicted),richardson_abs_error=float(error))
            if error>2e-8+2e-5*abs(predicted):
                result['status']='source_first_variation_check_failed';break
        else:
            energies,area=rule.line(x,dx,steps)
        old=1000*obs['total_J']
        feasible=(np.isfinite(energies)&(area>0)&(energies<old)&
                  (energies<=old+1e-4*steps*slope+128*np.finfo(float).eps*max(abs(old),1e-14)))
        if not np.any(feasible):
            result['status']='source_energy_line_search_unresolved';break
        available=np.flatnonzero(feasible)
        j=available[np.argmin(energies[available])]
        trial=x+steps[j]*dx
        if max(admissibility(trial))>1e-8 or shell.strains(trial)['registration_min_eigen_mm2']<=0:
            result['status']='trial_frame_or_control_invalid';break
        current['accepted_step']=float(steps[j])
        current['source_trial_total_J']=float(energies[j]/1000)
        x=trial
        obs,g,_=rule.evaluate(x)
        if abs(obs['total_J']-current['source_trial_total_J'])>max(1e-14,1e-9*abs(obs['total_J'])):
            raise ValueError('Source line and independent trial energy replay differ')
    if a.hvp_count and result['status']!='inadmissible':
        val,Z=native_tangent(shell,x,D)
        n=min(a.hvp_count,len(val))
        probes=[D@v for v in Z[:,:n].T]
        _,_,action=rule.evaluate(x,probes)
        HZ=D.T@np.column_stack(action)
        reduced=(Z[:,:n].T@HZ)
        lam,Rv=eigh((reduced+reduced.T)/2)
        rr=np.linalg.norm(HZ@Rv-(Z[:,:n]@Rv)*lam,axis=0)
        result['source_hvp_subspace']=dict(number=n,full_dimension=D.shape[1],full_basis=n==D.shape[1],
            compact_trial_eigenvalues=val[:n].tolist(),actual_source_Ritz_eigenvalues=lam.tolist(),
            actual_source_residuals=rr.tolist(),skew_norm=float(np.linalg.norm(reduced-reduced.T)),
            includes_negative_rayleigh=bool(lam[0]<0))
    result['final_x_sha256']=hashlib.sha256(x.tobytes()).hexdigest()
    result['final_state_npz_sha256']=sha(dest)
    result['scope']='One fixed-C section and original affine tangent; positive curvature on a partial subspace cannot establish complete stability. Quadrature-node strains are not independently refined hotspot extrema.'
    save(a.out/'original_span_section.json',result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path)
    p.add_argument('--ordinal',type=int,default=200)
    p.add_argument('--order',type=int,default=4)
    p.add_argument('--nt',type=int,default=256)
    p.add_argument('--max-steps',type=int,default=12)
    p.add_argument('--hvp-count',type=int,default=2)
    p.add_argument('--resume',type=Path)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    if min(a.order,a.nt)<1 or min(a.max_steps,a.hvp_count)<0:
        p.error('Invalid quadrature or iteration counts')
    with tempfile.TemporaryDirectory(prefix='q151-original-span-correction-') as name:
        run(a,Path(name))


if __name__=='__main__':
    main()
