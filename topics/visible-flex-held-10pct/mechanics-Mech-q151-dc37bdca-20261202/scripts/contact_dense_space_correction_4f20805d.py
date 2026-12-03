"""Relax a saved F5 contact field on one dense quadrature in the old and nested spaces."""
import argparse
import gc
import gzip
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import types
from pathlib import Path
from zipfile import ZipFile
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'

import numpy as np
from scipy.linalg import eigh
from contact_phase_source_subspace_stream_4f20805d import Completion,Spectrum,fit_factor,groups,material_check,native_check,relative_operator,save,sha
from contact_phase_cap_spectrum_4f20805d import audit_cap_phase
from contact_cycle_4f20805d import Experiment
from contact_waist_4f20805d import Contact
from contact_readback_4f20805d import audit_level,compare,regions
from free_shell_4f20805d import FreeShell
from phase_enrichment_4f20805d import phase_angles,sampler_audit
from q151_geometry import Q151Geometry
from q151_ritz import L,R,ORD,components

HERE=Path(__file__).resolve().parent
BASE=HERE.parent

def check(test,message):
    if not test:
        raise ValueError(message)


def rawsha(v):
    return hashlib.sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def unpack_parent(a,plan,temp):
    item=next(w['parent'] for w in plan['future_physical_probes'] if w['case']=='contact-h060-fixed-free-family5-probe')
    receipt=BASE/item['run_receipt']
    check(sha(receipt)==item['receipt_sha256'],'Source receipt hash differs')
    for name,h in item['inputs_sha256'].items():
        check(sha(a.cache/name)==h,'Geometry source differs: '+name)
    if a.archive is None:
        subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out',str(temp),str(item['artifact_id'])],check=True)
        archive=temp/(str(item['artifact_id'])+'.zip')
    else:
        archive=a.archive
    check(sha(archive)==item['advertised_zip_sha256'],'F5 artifact digest differs')
    with ZipFile(archive) as z:
        for name,h in (('cycle.json',item['cycle_sha256']),('states.npz',item['states_npz_sha256'])):
            f=temp/name
            f.write_bytes(z.read(name))
            check(sha(f)==h,'F5 archive member differs: '+name)
    cycle=json.loads((temp/'cycle.json').read_bytes())
    p=argparse.Namespace(**cycle['parameters'])
    check((p.h,p.gap,p.end,p.nr,p.nt,p.K,p.M,p.family_step_deg,p.contact_radial,p.contact_angular,p.penalty,p.gtol)==
          (.6,'fixed','free',8,64,6,4,5.,24,768,8.,2.e-5),'Unexpected archived controls')
    row=cycle['states'][3]
    check(row['index']==3 and row['direction']=='increasing' and np.isclose(row['theta_deg'],30.)
          and row['stationary'] and row['proper_pose'],'Wrong saved F5 branch')
    for name,h in cycle['model_source_sha256'].items():
        check(sha(HERE/name)==h,'Frozen F5 solver identity differs: '+name)
    oldx,oldd=None,None
    with np.load(temp/'states.npz',allow_pickle=False) as z:
        meta=json.loads(z['metadata'].item())
        check(meta==cycle and z['x'].shape==(len(cycle['states']),201) and np.array_equal(z['theta_deg'],[r['theta_deg'] for r in cycle['states']]),'Source checkpoint mismatch')
        oldx,oldd=z['x'][3].copy(),z['d'][3].copy()
    return p,row,oldx,oldd,item


def native_geometry(shell):
    g=shell.grid
    shell.gauge=shell.pose_rows(shell.registration_weights,g.yr[0])
    u=g.u
    er=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)
    rows=[]
    for trig in (np.cos,np.sin):
        field=np.zeros_like(g.y0[0])
        field[shell.rings]=er*(2*trig(2*u)/(len(u)*len(shell.rings)))[:,None]
        rows.append(shell.position_adjoint(field))
    shell.observables=np.array(rows)
    shell._reference=None
    shell.s.size=shell.size+2
    shell.s.xrest=np.zeros(shell.s.size)
    shell.s._last=None


def dense_shell(a,old,sp,en,rich):
    # Dense native natural geometry and material integration; original
    # normalization/control equations are evaluated on the same grid for both solves.
    sh=FreeShell(a.cache,old.grid.nr,a.nt,old.K,old.M,old.h,angles=[],grid_dir=a.grid_dir)
    g=sh.grid
    factor=g.nt//old.grid.nt
    check(g.nt==factor*old.grid.nt and np.array_equal(g.q,old.grid.q) and np.array_equal(g.side,old.grid.side),'Different shell meridians')
    def sampler(chart,q,u,side):
        q,u=np.asarray(q),np.asarray(u)
        view=old.sample(chart,q,u,side)
        if rich:
            extra=np.empty((en.r,6,len(q),len(u),3))
            for i,z in enumerate(q):
                spec=sp.spectra(chart,[z],side)
                for j in range(0,len(u),128):
                    use=u[j:j+128]
                    f=sp.columns(spec,use)
                    modes=(f@en.modes[:,:en.r]).reshape(6,1,len(use),3,en.r)
                    extra[:,:,i:i+1,j:j+len(use),:]=np.moveaxis(modes,-1,0)
            view.basis.extra.extend(extra)
            view.size+=en.r
        return view
    count=len(old.basis.extra)+(en.r if rich else 0)
    native=[np.empty_like(g.y0) for _ in range(count)]
    for chart,side,rows in groups(sh):
        for idx in np.array_split(rows,max(1,(len(rows)+3)//4)):
            view=sampler(chart,g.q[idx],g.u,side)
            for j,field in enumerate(view.basis.extra):
                native[j][:,idx]=field
                if j<len(old.basis.extra):
                    native[j][:,idx,::factor]=old.basis.extra[j][:,idx]
    sh.basis.extra=native
    sh.size=sh.basis.size+count
    sh.enrichment=list(old.enrichment)+([f'source_fourier_{j}' for j in range(en.r)] if rich else [])
    sh.enrichment_coeff=dict(old.enrichment_coeff)
    sh.angles=old.angles
    sh.sample=sampler
    sh._geom=sp.geometry
    native_geometry(sh)
    return sh


def fixed_view(old,sp,en,x,chart,q,u,side):
    view=old.sample(chart,q,u,side)
    displacement=view.basis.apply(x[:old.size])
    if len(x)>old.size:
        coeff=en.modes[:,:en.r]@x[old.size:]
        for first in range(0,len(q),4):
            sl=slice(first,first+4)
            spec=sp.spectra(chart,np.asarray(q)[sl],side)
            for j in range(0,len(u),256):
                use=np.asarray(u)[j:j+256]
                f=sp.columns(spec,use)
                displacement[:,sl,j:j+len(use)]+= (f@coeff).reshape(6,len(q[sl]),len(use),3)
    return view.grid,displacement


def fixed_reader(sh,old,sp,en,x):
    class Fixed:
        def __getattr__(self,k):
            return getattr(sh,k)
        def sample(self,chart,q,u,side):
            g,delta=fixed_view(old,sp,en,x,chart,q,u,side)
            def jets(coefs):
                check(np.array_equal(coefs,x),'Incorrect fixed-state reader coordinates')
                return g.y0+delta
            return types.SimpleNamespace(grid=g,jets=jets)
    return Fixed()


def collapsed_field(g,delta):
    # Represent exactly one fixed displacement with dummy zero harmonic fields.
    # Only scalar contact work, forces and torque are used in the fixed check.
    b=types.SimpleNamespace(shape=(1,1,3),size=3,
        B=[np.zeros((len(g.q),1,1)) for _ in range(2)],H=[np.ones((len(g.u),1)) for _ in range(2)],extra=[delta])
    return types.SimpleNamespace(grid=g,basis=b,size=4)


def contact_readback(sh,old,sp,en,x,d,p,theta):
    a=collapsed_field(sh.grid,sh.basis.apply(x))
    a.h=sh.h;a.weights=sh.weights
    def sample(chart,q,u,side):
        g,delta=fixed_view(old,sp,en,x,chart,np.asarray(q),np.asarray(u),side)
        return collapsed_field(g,delta)
    a.sample=sample
    values=[]
    for factor in (1,2):
        contact=Contact(a,factor*p.contact_radial,factor*p.contact_angular,p.radius)
        u,_,_,m,stats=contact.value(np.array([0.,0.,0.,1.]),theta,d,p.penalty)
        values.append(dict(radial=factor*p.contact_radial,angular=factor*p.contact_angular,contact_J=float(u)/1000,
              drive_torque_Nm=float(m)/1000,force_N=[h['outward_center_force_N'] for h in stats['fingers']],
              area_mm2=[h['active_area_mm2'] for h in stats['fingers']],
              peak_overlap_mm=[h['peak_overlap_mm'] for h in stats['fingers']]))
        del contact
    return values


def spectrum(ex,x,d,p,theta):
    W=ex.W;n=W.shape[1];t=p.hessian_step
    def gradient(z):
        step=x+W@z
        _,g=ex.shell.energy_gradient(step)
        _,cg,_,_,_=ex.contact.value(step,theta,d,p.penalty)
        return W.T@(g+cg)
    eye=np.eye(n)
    cols=[]
    for i,e in enumerate(eye):
        cols.append((gradient(t*e)-gradient(-t*e))/(2*t))
    h=np.column_stack(cols)
    lam,v=eigh((h+h.T)/2)
    least=v[:,0]
    half=(gradient(t/2*least)-gradient(-t/2*least))/t
    ray=float(least@half);res=float(np.linalg.norm(half-lam[0]*least))
    tol=max(2e-4,5*res,5*abs(ray-lam[0]))
    return dict(dimension=n,sorted_eigenvalues=lam.tolist(),half_step_rayleigh=ray,half_step_residual=res,tolerance=tol,
        relative_skew=float(np.linalg.norm(h-h.T)/max(1.,np.linalg.norm(h))),
        classification='resolved_negative' if lam[0]<-tol else 'resolved_positive' if lam[0]>tol else 'unresolved',
        constraint_rank=int(np.linalg.matrix_rank(ex.constraint_rows)),max_abs_projected_gradient=float(max(abs(gradient(np.zeros(n))))))


def run_one(a,old,sp,en,p,seed,d,rich,out):
    sh=dense_shell(a,old,sp,en,rich)
    cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius)
    ex=Experiment(sh,cp,p)
    th=np.deg2rad(30.)
    A=ex.constraint_rows/np.linalg.norm(ex.constraint_rows,axis=1)[:,None]
    residual=A@seed
    start=seed.copy()
    if not rich:
        start-=np.linalg.lstsq(A,residual,rcond=None)[0]
    check(max(abs(A@start))<1e-7,'Transferred state violates the dense mean-pose constraint')
    if rich:
        check(np.array_equal(seed[:old.size],start[:old.size]) and np.all(start[old.size:]==0.),'Rich seed must be the padded corrected old equilibrium')
    pos={}
    en0,_=sh.energy_gradient(start)
    ct0,cgrad,_,mo,_=cp.value(start,th,d,p.penalty)
    pos.update(seed_x_sha256=rawsha(seed),projected_start_x_sha256=rawsha(start),
        initial_constraint_residual=float(max(abs(residual))),projected_start_constraint_residual=float(max(abs(A@start))),
        start_correction_l2=float(np.linalg.norm(start-seed)),projected_start_energy_J=float((en0+ct0)/1000),
        projected_start_drive_torque_Nm=float(mo/1000),coordinate_count=sh.size)
    row,x,dn=ex.solve(start,d,th)
    row.update(x_sha256=rawsha(x),d_sha256=rawsha(dn),normalized_constraint_residual=float(max(abs(A@x))))
    np.savez_compressed(out/'equilibrium.npz',x=x,d=dn)
    pos.update(stage='optimized',state=row)
    save(out/'result.json',pos)
    pos['full_constrained_spectrum']=spectrum(ex,x,dn,p,th)
    save(out/'result.json',pos)
    del cp,ex,cgrad
    gc.collect()
    # Verify the fast fixed field against the assembled full-basis entries.
    checks=[]
    for chart,side,_ in groups(sh):
        extent=L if chart=='shoulder' else R
        q=extent*np.array([.029,.411,.972]);u=np.array([.191,1.437,3.913])
        v=sh.sample(chart,q,u,side)
        gg,delta=fixed_view(old,sp,en,x,chart,q,u,side)
        actual=v.basis.apply(x)
        checks.append(float(np.linalg.norm(delta-actual)/max(np.linalg.norm(actual),1e-30)))
    check(max(checks)<1e-7,'Fixed-field compression differs from full production sampler')
    fixed=fixed_reader(sh,old,sp,en,x)
    state=[('loaded',0,row,x,dn)]
    sections=[audit_level(fixed,state,m*24,m*128,4,False,2,m) for m in (1,2)]
    low,high=[q[1][0] for q in sections]
    mode=compare(low,high); region=regions(low,high)
    pos.update(fixed_field_transfer=checks,independent_shell=dict(levels=[q[0] for q in sections],
         outputs=[low,high],metric_comparisons=mode,region_comparisons=region,
         passes=all(y['passes'] for y in mode.values()) and all(y['passes'] for z in region.values() for y in z.values())))
    save(out/'result.json',pos)
    pc=contact_readback(sh,old,sp,en,x,dn,p,th)
    check(np.isclose(pc[0]['contact_J'],row['contact_J'],rtol=2e-7,atol=2e-10)
          and np.isclose(pc[0]['drive_torque_Nm'],row['drive_torque_Nm'],rtol=2e-7,atol=2e-10)
          and np.allclose(pc[0]['force_N'],[v['outward_center_force_N'] for v in row['fingers']],rtol=2e-7,atol=2e-8),
          'Collapsed scalar contact replay failed')
    pos.update(stage='complete',independent_contact=pc,peak_rss_kib_linux=__import__('resource').getrusage(__import__('resource').RUSAGE_SELF).ru_maxrss)
    save(out/'result.json',pos)
    return x,dn,pos


def differences(a,b):
    keys=('total_potential_J','drive_torque_Nm','membrane_J','bending_J','surface_abs','projected_amplitude_ratio','projected_C_mm')
    pairs={k:(a['state'][k],b['state'][k]) for k in keys}
    for i in (0,1):pairs['finger_'+str(i)+'_N']=(a['state']['fingers'][i]['outward_center_force_N'],b['state']['fingers'][i]['outward_center_force_N'])
    return {k:dict(old=l,rich=r,absolute=abs(r-l),relative_to_rich=abs(r-l)/abs(r) if r else None) for k,(l,r) in pairs.items()}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True);p.add_argument('--grid-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);p.add_argument('--archive',type=Path)
    p.add_argument('--nt',type=int,choices=(128,256,512),default=256)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    config=BASE/'parameters'/'contact_phase_halfstep_plan_4f20805d.json'
    plan=json.loads(config.read_text())
    for folder,required in ((HERE,plan['script_sha256']),(HERE.parents[1]/'scripts',plan['upstream_geometry_imports_sha256']),(a.cache,plan['input_sha256'])):
        for f,h in required.items():check(sha(folder/f)==h,'Source hash mismatch '+f)
    with tempfile.TemporaryDirectory(prefix='q151-saved-F5-contact-') as scratch:
        p,row,x,d,parent=unpack_parent(a,plan,Path(scratch))
        p.stability='all'
        old=FreeShell(a.cache,8,64,6,4,.6,angles=phase_angles(5.),grid_dir=a.grid_dir)
        geom=Q151Geometry.from_cache(a.cache); sp=Spectrum(geom,components)
        check(old.size==201 and sampler_audit(old)['passed'],'Original F5 basis failed reconstruction')
        cp=Contact(old,p.contact_radial,p.contact_angular,p.radius)
        e,_=old.energy_gradient(x);ce,_,_,m,_=cp.value(x,np.deg2rad(30.),d,p.penalty)
        check(np.isclose((e+ce)/1000,row['total_potential_J'],rtol=2e-7,atol=2e-10)
              and np.isclose(m/1000,row['drive_torque_Nm'],rtol=2e-7,atol=2e-10),'Original 30-degree state replay failed')
        del cp
        gc.collect()
        out=dict(stage='source_replayed',script_sha256=sha(__file__),source_space_driver_sha256=sha(HERE/'contact_phase_source_subspace_stream_4f20805d.py'),
                 source_artifact=parent,source_index=3,source_row=row,source_x_sha256=rawsha(x),source_d_sha256=rawsha(d),
                 native_parent_replay_J=(e+ce)/1000,native_parent_replay_torque_Nm=m/1000,
                 planned_common_native_angular=a.nt,selected_physics=dict(h=.6,end='free',gap='fixed',radius_mm=10.,
                 penalty_N_mm3=8.,radial_contact=24,angular_contact=768,gtol=2e-5),
                 run_id=os.getenv('GITHUB_RUN_ID'),actions_source=os.getenv('GITHUB_SHA'))
        save(a.out/'physical_comparison.json',out)
        # The old correction is genuine even if the additional space is
        # subsequently found underintegrated. No original state is re-solved.
        old_folder=a.out/'dense_old';old_folder.mkdir(exist_ok=True)
        xold,dold,ar=run_one(a,old,sp,None,p,x,d,False,old_folder)
        out.update(stage='dense_old_completed',dense_old_sha256=sha(old_folder/'result.json'))
        save(a.out/'physical_comparison.json',out)
        compact,area=fit_factor(old,sp);nold=len(old.basis.extra)
        en=Completion(compact[:,:nold],compact[:,nold:],sp,24,plan['relative_tolerance'])
        validation=[material_check(old,en,plan,L,R,b) for b in (False,True)]
        cap_audit=audit_cap_phase(geom,sp,en,plan,R,relative_operator)
        level=native_check(old,en,ORD,a.nt//64)
        out.update(stage='space_checked',analytic_cap_crosscheck=cap_audit,
                   all_single_chart_unit_operators_pass=all(w['relative_operator_norm'] is not None and w['relative_operator_norm']<plan['relative_tolerance'] for v in validation for w in v['single_charts']),
                   inference='Comparison of two finite models. Single-chart weak source variations, physical space, angle and contact convergence must be reported separately.',training_area_ratio=area,source_material_checks=validation,native_space_check=level,
                   retained_source_count=en.r,source_training=en.train_error)
        save(a.out/'physical_comparison.json',out)
        tol=plan['relative_tolerance']
        ok=(level['rank_full'] and level['new_normalized_native_to_independent_max']<tol and
            level['source_unit_span']['relative_operator_norm']<tol and all(v['old_zero_padding_exact'] and
            max(v[k] for k in ('source_71_max_relative','ten_heldout_max_relative','adjoint_max_relative'))<tol and
            v['joint']['relative_operator_norm']<tol for v in validation))
        if not ok:
            out.update(stage='old_solved_richer_space_unresolved',physically_corrected_states=1)
            save(a.out/'physical_comparison.json',out)
            return
        b_folder=a.out/'dense_richer';b_folder.mkdir(exist_ok=True)
        xr,dr,br=run_one(a,old,sp,en,p,np.r_[xold,np.zeros(en.r)],dold,True,b_folder)
        check(np.isclose(br['projected_start_energy_J'],ar['state']['total_potential_J'],rtol=2e-8,atol=2e-10)
              and np.isclose(br['projected_start_drive_torque_Nm'],ar['state']['drive_torque_Nm'],rtol=2e-8,atol=2e-10),
              'The dense old and padded rich fields have unequal initial potential or torque')
        out.update(stage='completed',both_stationary=bool(ar['state']['stationary'] and br['state']['stationary']),physically_corrected_states=2,dense_richer_sha256=sha(b_folder/'result.json'),
                   old_to_rich=differences(ar,br),old_spec=ar['full_constrained_spectrum']['classification'],
                   rich_spec=br['full_constrained_spectrum']['classification'])
        save(a.out/'physical_comparison.json',out)


if __name__=='__main__':
    main()
