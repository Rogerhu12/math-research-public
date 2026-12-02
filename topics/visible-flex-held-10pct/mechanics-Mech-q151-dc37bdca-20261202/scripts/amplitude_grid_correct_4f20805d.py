"""Embed archived free-shell states into a nested Ritz grid and optionally re-equilibrate each section."""
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_fold_readback_4f20805d import readback
from amplitude_paths_4f20805d import PathSolver,provenance
from free_paths_readback_4f20805d import choose_root,verified_rows
from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import phase_angles,sampler_audit
from q151_ritz import L,R


DEFAULT_SOURCE = ('46931697963','free-all-H150-h060-K17',15645460880,
                  'a1704038d86d6c12ca43a6015be14c9a4c9067b213649c2ee747db97ab418aac')


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def save(path,data):
    def scalar(value):
        if isinstance(value,np.generic):
            return value.item()
        raise TypeError(f'Unsupported receipt value: {type(value).__name__}')
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False,default=scalar)+'\n')
    tmp.replace(path)


def archive_source(a,scratch):
    run,case,number,checksum=a.source
    receipt=a.base/'results'/'runs'/run/('extension-1-'+case)/'run.json'
    record=json.loads(receipt.read_bytes())
    if str(record['run_id'])!=run or record['case']!=case or record['solver_step']!='success':
        raise ValueError('Invalid source Actions receipt')
    archive=a.archive or scratch/(str(number)+'.zip')
    if not archive.is_file():
        fetch=a.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable,str(fetch),'--out',str(archive.parent),str(number)],check=True)
    if sha(archive)!=checksum:
        raise ValueError('Archived source ZIP hash differs')
    docs=[n for n in record['outputs'] if n.startswith('4f20805d-'+a.kind+'-') and n.endswith('.json')]
    if len(docs)!=1:
        raise ValueError('Expected a unique signed path of the requested kind')
    tag=Path(docs[0]).stem
    with zipfile.ZipFile(archive) as z:
        for name,entry in record['outputs'].items():
            if name!=docs[0] and not (name.startswith('states/'+tag+'-checkpoints/') and name.endswith('.npz')):
                continue
            dest=(scratch/'original'/name).resolve()
            if not dest.is_relative_to((scratch/'original').resolve()):
                raise ValueError('Invalid source member')
            raw=z.read(name)
            if len(raw)!=entry['bytes'] or hashlib.sha256(raw).hexdigest()!=entry['sha256']:
                raise ValueError('Source member differs from run receipt: '+name)
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(raw)
    return scratch/'original'/docs[0],receipt,record


def coordinate_map(old,new):
    if old.grid.nt!=new.grid.nt or old.grid.ss!=new.grid.ss or old.scale!=new.scale:
        raise ValueError('Raw phase carriers require common angular sampling and geometry scale')
    if new.K<old.K or new.M<old.M or not set(old.angles)<=set(new.angles):
        raise ValueError('The requested spherical modes and raw phase fields must contain the original space')
    mat=np.zeros((new.size,len(old.enrichment)))
    for i,label in enumerate(old.enrichment):
        old_raw=old.enrichment_coeff[label]
        new_raw=new.enrichment_seed(label)
        if label.startswith('rigid_rotation_'):
            axis=int(label.rsplit('_',1)[1])
            # Raw rotations use (Y-centroid). The exact difference between
            # the two rotation generators is a constant translation.
            delta=np.cross(np.eye(3)[axis],new.centroid-old.centroid)
            new_raw[:3]+=np.sqrt(4*np.pi)*delta
        mat[:,i]=(new_raw-mat[:,:i]@old_raw[:-1])/old_raw[-1]
    return mat


def embed(old,new,mat,x):
    v=mat@x[old.basis.size:]
    src=x[:old.basis.size].reshape(old.basis.shape)
    dst=v[:new.basis.size].reshape(new.basis.shape)
    dst[:old.basis.shape[0],:old.K,:]+=src
    return v


def ring_cs(shell,x,where,angle):
    u=shell.grid.u
    radial=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))
    values=np.zeros(2)
    for side,q in where:
        field=shell.sample('shoulder',np.array([q]),u,int(side))
        radius=np.einsum('uc,uc->u',field.jets(x)[0,0],radial)
        values+=np.array([np.mean(radius*np.cos(2*u)),np.mean(radius*np.sin(2*u))])
    t=np.deg2rad(2*angle)
    return np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])@values


def verify_fields(old,new,items):
    """Compare all six displacement jets across every new integration node and off-grid charts."""
    stats=np.zeros((len(items),6,3))
    off=np.zeros_like(stats)
    def accumulate(dst,index,left,right):
        q=(right-left).reshape(6,-1)
        ref=left.reshape(6,-1)
        dst[index,:,0]+=np.einsum('ij,ij->i',q,q)
        dst[index,:,1]+=np.einsum('ij,ij->i',ref,ref)
        dst[index,:,2]=np.maximum(dst[index,:,2],np.max(abs(q),axis=1))
    right=[new.basis.apply(z) for _,_,z in items]
    for side in (1,-1):
        for chart,extent,mask in [('shoulder',L,new.grid.dq<0),('cap',R,new.grid.dq>0)]:
            ids=np.flatnonzero((new.grid.side==side)&mask)
            for start in range(0,len(ids),8):
                use=ids[start:start+8]
                field=old.sample(chart,new.grid.q[use],new.grid.u,side)
                for i,(_,x,_) in enumerate(items):
                    accumulate(stats,i,field.basis.apply(x),right[i][:,use])
            u=np.array([.071,.517,1.901,3.271,5.922])
            q=extent*np.array([.013,.227,.613,.911])
            a,b=old.sample(chart,q,u,side),new.sample(chart,q,u,side)
            for i,(_,x,z) in enumerate(items):
                accumulate(off,i,a.basis.apply(x),b.basis.apply(z))
    def pack(v):
        return dict(relative_l2=(np.sqrt(v[:,0])/np.maximum(1,np.sqrt(v[:,1]))).tolist(),
                    maximum_absolute=v[:,2].tolist())
    return [(pack(s),pack(t)) for s,t in zip(stats,off)]


def residual(s,sol,x,g,row):
    isfixed=row['target_mm'] is not None
    offset,cols,_,_,_,_,D,norm=sol.control(row['degree'],isfixed)
    C,S=offset+cols@x
    v=D.T@g
    active=not isfixed and C<=1e-7
    boundary=None
    if active:
        boundary=float(v[0]/norm)
        v[0]=min(0.,v[0])
    return dict(inf=float(np.max(abs(v))),l2=float(np.linalg.norm(v)),
                active=bool(active),boundary_reaction_N=boundary,C_mm=float(C),S_mm=float(S))


def run(a,scratch):
    source_path,receiptpath,official=archive_source(a,scratch)
    doc=json.loads(source_path.read_bytes())
    source=provenance(a.cache,(Path(__file__).name,'amplitude_paths_4f20805d.py','amplitude_fold_readback_4f20805d.py',
                              'free_paths_readback_4f20805d.py','phase_enrichment_4f20805d.py'))
    original=doc['provenance']
    if original['input_sha256']!=source['input_sha256']:
        raise ValueError('Original physical geometry differs')
    for f in ('free_shell_4f20805d.py','q151_ritz.py','q151_geometry.py','ritz_tangent.py'):
        if original['script_sha256'][f]!=source['script_sha256'][f]:
            raise ValueError('Original affine model differs: '+f)
    signature=[original['input_sha256'],original['script_sha256'],original['parameter_sha256'],
               original['settings'],original['numpy']]
    if hashlib.sha256(json.dumps(signature,sort_keys=True).encode()).hexdigest()!=doc['checkpoint_signature']:
        raise ValueError('Original numerical signature differs')
    root=choose_root(source_path.parent/'states',source_path,doc)
    entries=verified_rows(source_path,root,doc,official)
    ids=list(dict.fromkeys(map(int,a.indices.split(','))))
    if not ids or min(ids)<0 or max(ids)>=len(entries):
        raise ValueError('Invalid source ordinals')
    grid=[doc[k] for k in ('nr','nt','K','M')]
    target_grid=list(map(int,a.to_grid.split(',')))
    old=FreeShell(a.cache,*grid,doc['h_mm'],angles=doc['raw_angles_deg'],scale=doc['scale'],grid_dir=a.grid_dir)
    new=FreeShell(a.cache,*target_grid,doc['h_mm'],angles=phase_angles(a.family_step_deg),
                  scale=doc['scale'],grid_dir=a.grid_dir)
    if old.size!=doc['n_coeff'] or abs(old.natural_C-doc['C0_mm'])>1e-9:
        raise ValueError('Original basis dimension or native amplitude map differs')
    audits=[sampler_audit(model) for model in (old,new)]
    transform=coordinate_map(old,new)
    items=[]
    for i in ids:
        with np.load(entries[i]['path'],allow_pickle=False) as archive:
            x=archive['x']
        if not np.isfinite(x).all():
            raise ValueError('Nonfinite original coefficients')
        items.append((i,x,embed(old,new,transform,x)))
    checks=verify_fields(old,new,items)
    solver=PathSolver(new,SimpleNamespace(maxiter=a.maxiter,stationarity=doc['stationarity_gate']))
    # Preserve the registered seed exactly. An incorrect body frame is
    # rejected below, never repaired by an arbitrary coefficient change.
    solver.frame_projection=np.eye(new.size)
    frame_null=float(np.linalg.norm(new.gauge@solver.W)/max(1.,np.linalg.norm(new.gauge)*np.linalg.norm(solver.W)))
    rings=[[(s.grid.side[j],s.grid.q[j]) for j in s.rings] for s in (old,new)]
    result=dict(schema='q151-cross-grid-frozen-section-correction-4f20805d-v1',
                original_source=original,original_archive=list(a.source),receipt_sha256=sha(receiptpath),
                source_path_sha256=sha(source_path),source_signature=doc['checkpoint_signature'],
                native_source_grid=grid,native_target_grid=target_grid,source_C0_mm=old.natural_C,
                target_C0_mm=new.natural_C,target_phase_angles_deg=list(new.angles),
                source_phase_angles_deg=list(old.angles),source_sampler=audits[0],target_sampler=audits[1],
                kind=a.kind,indices=ids,correct=a.correct,independent_grid=list(a.audit_grid),
                independent_source_span_order=a.native_order,source=source,tolerance=doc['stationarity_gate'],
                note='A corrected phase-only snapshot is an independently relaxed equilibrium; separate snapshots do not define a continued loading history.',
                relative_frame_whitener_null_residual=frame_null,complete=False,states=[])
    a.out.mkdir(parents=True,exist_ok=True)
    state_dir=a.out/'states'/'corrected'
    state_dir.mkdir(parents=True,exist_ok=True)
    for (ordinal,x,z),(native,offgrid) in zip(items,checks):
        row=entries[ordinal]['row']
        degree=row['degree']
        c_pairs=[(ring_cs(old,x,wh,degree),ring_cs(new,z,wh,degree)) for wh in rings]
        ctrl_new=new.projected_equator(np.deg2rad(degree))
        C,S=ctrl_new[0]+ctrl_new[1]@z
        same_point_cs=max(float(np.max(abs(l-r))) for l,r in c_pairs)
        source_control_check=float(np.max(abs(c_pairs[0][0]-[row['C_mm'],row['S_mm']])))
        target_control_check=float(np.max(abs(c_pairs[1][1]-[C,S])))
        frame=float(np.max(abs(new.gauge@z)))
        source_energy=old.energy_gradient(x)[0]/1000
        if abs(source_energy-row['total_J'])>max(1e-12,1e-8*abs(row['total_J'])):
            raise ValueError('Saved source state and energy do not match')
        mapped,grad=new.energy_gradient(z)
        valid=max(native['relative_l2']+offgrid['relative_l2'])<1e-8 and max(same_point_cs,source_control_check,target_control_check)<1e-8
        target=None if row['target_mm'] is None else max(0.,new.natural_C*row['C_over_C0'])
        r=dict(ordinal=ordinal,branch=row['branch'],degree=degree,source_x_sha256=entries[ordinal]['x_sha256'],
               source_npz_sha256=entries[ordinal]['npz_sha256'],mapped_x_sha256=hashlib.sha256(z.tobytes()).hexdigest(),
               source_state=row,same_physical_field=bool(valid),native_nodes_six_jets=native,
               off_grid_six_jets=offgrid,same_point_CS_max_mm=same_point_cs,
               original_ring_old_new_mm=[v.tolist() for v in c_pairs[0]],
               target_ring_old_new_mm=[v.tolist() for v in c_pairs[1]],actual_target_map_mm=[float(C),float(S)],
               original_quadrature_J=source_energy,target_quadrature_J=mapped/1000,target_frame_residual=frame,
               target_control_C_mm=target,source_ring_check_mm=source_control_check,target_ring_check_mm=target_control_check,
               target_control_retarget_mm=[None if target is None else float(target-C),float(-S)],
               mapped_native_observables=new.strains(z),mapped_native_target_residual=residual(new,solver,z,grad,row))
        registered=frame<1e-8 and r['mapped_native_observables']['registration_min_eigen_mm2']>0
        if valid and registered and a.correct:
            xc,corrected=solver.solve(z,degree,target,True)
            r['corrected_state']=corrected
            r['frame_change_during_correction']=float(np.max(abs(new.gauge@(xc-z))))
            admissible=bool(corrected['frame_residual']<1e-8 and corrected['constraint_residual_mm']<1e-8
                            and corrected['registration_min_eigen_mm2']>0 and corrected['min_area_ratio']>0)
            r['corrected_frame_and_controls_verified']=admissible
            r['corrected_x_sha256']=hashlib.sha256(xc.tobytes()).hexdigest()
            gradfine,physical=readback(new,xc,*a.audit_grid,a.native_order)
            g=residual(new,solver,xc,gradfine,row)
            r['independent_physical']=physical
            r['independent_projected_gradient']=g
            r['corrected_native_and_independent_stationary']=bool(corrected['stationary'] and g['inf']<=doc['stationarity_gate'])
            r['corrected_complete_native_spectrum_nonnegative']=bool(corrected['negative_modes']==0)
            r['corrected_feasible_stationary_and_native_stable']=bool(admissible and
                r['corrected_native_and_independent_stationary'] and r['corrected_complete_native_spectrum_nonnegative'])
            np.savez_compressed(state_dir/f'{a.kind}-{ordinal}.npz',x=xc,mapped_x=z,
                                source_x_sha256=entries[ordinal]['x_sha256'],target_grid=target_grid,
                                target_angles_deg=new.angles)
        else:
            r['correction_status']='disabled or original physical frame/transfer failed'
            if valid and registered:
                np.savez_compressed(state_dir/f'{a.kind}-{ordinal}.npz',mapped_x=z,
                                    source_x_sha256=entries[ordinal]['x_sha256'],target_grid=target_grid,
                                    target_angles_deg=new.angles)
        result['states'].append(r)
        save(a.out/'grid_correction.json',result)
        print(f"ordinal={ordinal} map={valid} frame={frame:g} corrected={r.get('corrected_native_and_independent_stationary')}",flush=True)
    result['complete']=True
    save(a.out/'grid_correction.json',result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--archive',type=Path)
    p.add_argument('--source',nargs=4,default=DEFAULT_SOURCE,metavar=('RUN','CASE','ARTIFACT','ZIP_SHA256'))
    p.add_argument('--kind',choices=('amplitude','cycle'),required=True)
    p.add_argument('--indices',required=True)
    p.add_argument('--to-grid',default='96,128,17,5')
    p.add_argument('--family-step-deg',type=float,default=15.)
    p.add_argument('--correct',action='store_true')
    p.add_argument('--audit-grid',default='192,256')
    p.add_argument('--native-order',type=int,default=0)
    p.add_argument('--maxiter',type=int,default=1000)
    a=p.parse_args()
    a.audit_grid=list(map(int,a.audit_grid.split(',')))
    if len(a.audit_grid)!=2 or min(a.audit_grid)<2 or a.native_order<0:
        p.error('expected positive audit grid')
    with tempfile.TemporaryDirectory(prefix='q151-richer-state-') as scratch:
        run(a,Path(scratch))


if __name__=='__main__':
    main()
