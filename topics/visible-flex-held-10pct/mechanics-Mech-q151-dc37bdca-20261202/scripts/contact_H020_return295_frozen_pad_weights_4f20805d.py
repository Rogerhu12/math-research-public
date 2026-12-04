"""Recover only original signed fine-pad mass weights at their immutable material quadrature nodes."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time


def child(cache,grid,request,out):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,raw,digest,save
    from contact_resume_4f20805d import freeze
    req=json.loads(request.read_bytes());registry=json.loads(DEFAULT.read_bytes());src=BASE/registry['frozen_model_manifest']
    check(digest(src)==registry['frozen_model_manifest_sha256'],'Changed frozen geometry manifest')
    mf=json.loads(src.read_bytes());check(req['geometry']==mf['source_fields_sha256'],'Different geometric data')
    for k,h in req['geometry'].items():check(digest(cache/k)==h,'Different geometry input')
    phase=req['runtime'];result={'runtime':phase,'attempted':[]}
    with tempfile.TemporaryDirectory(prefix='q151-contact-mass-source-') as tmp:
        frozen,_=freeze(Path(tmp),mf);sys.path.insert(0,str(frozen))
        from q151_geometry import Q151Geometry
        from q151_ritz import Grid,L,forms
        from free_shell_4f20805d import grid_cache
        geom=Q151Geometry.from_cache(cache);qmax=min(L,np.ceil(.30*16/L)*L/16)
        nodes,weights=np.polynomial.legendre.leggauss(3)
        edges=np.linspace(0.,qmax,97)
        q=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*nodes/2).ravel()
        w=(np.diff(edges)[:,None]*weights/2).ravel()
        u=np.arange(3072)*2*np.pi/3072
        for spec in req['bands']:
            j=spec['index'];file=out/(f'band-{j:02d}.npz')
            if file.exists():
                with np.load(file,allow_pickle=False) as f:val=f['weights'].copy()
                if raw(val)==spec['expected']:continue
            if j==0:
                gd=grid_cache(cache,grid);g=Grid(gd,16,128,ss=2)
                # Exactly the natural q151 reference weights in Ritz.__init__, then Contact's outer mask.
                y=g.y0*1.;jac=forms(y)[3];val=(jac*g.w[:,None]*(2*np.pi/g.nt))*(~((g.dq<0)&(g.q<qmax)))[:,None]
                side=g.side;qq=g.q;uu=g.u
            else:
                check(1<=j<=24,'Nonexistent fine-pad band')
                side_value=1 if j<=12 else -1;first=256*((j-1)%12);uu=u[first:first+256];qq=q;side=np.full_like(q,side_value)
                # This is the original FreeShell.sample evaluation layout, prior to any tiling of added source columns.
                y=np.asarray(geom.jets('shoulder',q,uu,side=side_value))*(150./geom.height)
                jac=np.linalg.norm(np.cross(y[1],y[2]),axis=-1);val=jac*w[:,None]*(2*np.pi/3072)
            check(raw(qq)==spec['q'] and raw(uu)==spec['u'] and raw(side)==spec['side'] and list(val.shape)==spec['shape'],
                  'Different retained material coordinates or tensor layout')
            h=raw(val);ok=(h==spec['expected']);result['attempted'].append(dict(index=j,actual=h,matches=ok))
            if ok:
                with tempfile.NamedTemporaryFile(dir=out,delete=False) as handle:
                    tmp=Path(handle.name);np.savez_compressed(handle,weights=val);handle.flush();os.fsync(handle.fileno())
                tmp.replace(file)
            save(out/(phase+'.json'),result)
    save(out/(phase+'.json'),result)


def registered_contact(Contact,old,fine,geom,plan,x,d,state,stored,folder,cache,work,guard):
    import numpy as np
    from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
    from contact_H020_return295_phase_frame_4f20805d import current_contact_guard
    q=plan['return_pad']['replay'];src=BASE/q['path'];check(digest(src)==q['sha256'],'Different original weight registration')
    original=json.loads(src.read_bytes());wreg=original['raw_checks']['reference_weight_hashes']
    expected=wreg['signed']
    check(expected==wreg['current'] and len(expected)==25 and original['same_weight_bytes'] and
          not original['effective_failed'] and all(v['matches'] for v in original['raw_checks'].values()),'Different 96 by 3072 signed return pad')
    # Keep the frozen old-field evaluator for the reference and retained F15 columns. Only
    # the new twelve direct fields use the tiled evaluator in the appended chart closure.
    before=old._geom
    try:
        old._geom=geom
        cp=Contact(fine,96,3072,10.)
    finally:old._geom=before
    initial=[raw(b.weights) for b in cp.bands];check(len(initial)==25,'Different number of material pad bands')
    issues=[i for i in range(25) if initial[i]!=expected[i]]
    info=dict(registered_replay=q,actual_index=85,theta_deg=295.,signed=expected,original_layout=initial,mismatching_original_layout=issues,
              corrected={},numeric_subprocesses=[],scope='Each accepted weight payload must have the original SHA-256 at the same material nodes.')
    file=folder/'retained_pad_source_identity.json';save(file,info)
    # The separately documented band zero has a statewise noncontact proof, so a single
    # mismatch there keeps the existing guard. All inner bands must reproduce the original.
    limits_path=BASE/plan['return_pad']['plan']['path']
    check(digest(limits_path)==plan['return_pad']['plan']['sha256'],'Different outer band registration')
    limits=json.loads(limits_path.read_bytes())['inactive_native_band']
    documented_outer=(initial[0]==limits['current_native_weight_sha256'] and expected[0]==limits['signed_native_weight_sha256'])
    if any(j>0 for j in issues) or (0 in issues and not documented_outer):
        work.mkdir(exist_ok=True,parents=True)
        req=work/'request.json';bank=work/'weights';bank.mkdir(exist_ok=True)
        targets=[dict(index=j,expected=expected[j],q=raw(cp.bands[j].q),u=raw(cp.bands[j].u),
                      side=raw(cp.bands[j].side),shape=list(cp.bands[j].weights.shape)) for j in issues]
        modes=[('source_avx2',{'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}),
               ('original_default',{})]
        for mode,overrides in modes:
            unresolved=[]
            for row in targets:
                j=row['index'];payload=bank/(f'band-{j:02d}.npz')
                if payload.exists():
                    with np.load(payload,allow_pickle=False) as data:v=data['weights'].copy()
                    if raw(v)==expected[j]:continue
                unresolved.append(row)
            if not any(row['index']>0 or not documented_outer for row in unresolved):break
            guard();save(req,dict(runtime=mode,geometry=original['material_source'],bands=unresolved))
            env=os.environ.copy()
            for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):env.pop(k,None)
            env.update(overrides);env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
            subprocess.run([sys.executable,str(Path(__file__).resolve()),'--cache',str(cache),'--grid',str(work/mode),
                             '--request',str(req),'--out',str(bank)],env=env,check=True)
            info['numeric_subprocesses'].append(json.loads((bank/(mode+'.json')).read_bytes()));save(file,info)
        for row in targets:
            j=row['index'];band=cp.bands[j];payload=bank/(f'band-{j:02d}.npz')
            if not payload.exists():continue
            with np.load(payload,allow_pickle=False) as data:v=data['weights'].copy()
            check(raw(v)==expected[j] and v.shape==band.weights.shape and np.isfinite(v).all() and np.all(v>=0.),
                  'Recovered mass does not have its exact signed original identity')
            change=float(np.linalg.norm(v-band.weights)/max(np.linalg.norm(v),np.finfo(float).tiny))
            check(change<2.e-12 and np.array_equal(v>0,band.weights>0),'Material mass or positive support changed at a finite scale')
            info['corrected'][str(j)]=dict(raw_sha256=raw(v),original_layout_relative_l2=change)
            band.weights=v
    measured=[raw(b.weights) for b in cp.bands];info['used']=measured;info['still_unmatched']=[i for i,v in enumerate(measured) if v!=expected[i]]
    save(file,info)
    outer=current_contact_guard(cp,plan,folder)
    z=np.r_[x,np.zeros(12)];theta=np.deg2rad(295.);energy,g,gd,m,st=cp.value(z,theta,d,128.)
    counts=[s['active_nodes'] for s in st['fingers']]
    terminal_path=(BASE/plan['anchor']['receipt_path']).parent/'output'/'fine_pad_summary.json'
    check(digest(terminal_path)==plan['anchor']['summary_sha256'],'Different original terminal contact read')
    terminal=json.loads(terminal_path.read_bytes())
    check(terminal['final']['x_sha256']==raw(x) and terminal['final']['d_sha256']==raw(d) and
          counts==[v['active_nodes'] for v in terminal['hand']['fingers']],
          'Different terminal displacement, finger position or active node counts')
    # Replay the original *terminal* field, not the initial coarse-pad field in pad_replay_components.
    check(np.allclose(g[:831],stored['contact_gradient'],rtol=2e-7,atol=2e-8) and
          np.allclose(gd,stored['contact_travel_gradient'],rtol=2e-7,atol=2e-8) and
          np.isclose(energy/1000,state['contact_J'],rtol=2e-7,atol=2e-11) and abs(m/1000-state['drive_torque_Nm'])<2e-8 and
          np.allclose(-gd,state['finger_N'],rtol=2e-7,atol=2e-8) and
          np.allclose([s['active_area_mm2'] for s in st['fingers']],state['finger_area_mm2'],rtol=2e-7,atol=2e-8) and
          np.allclose(cp.rest_centers,original['raw_checks']['centers']['signed'],rtol=0,atol=1e-12),
          'The original returning field does not retain its contact, opening forces, active areas or torque')
    info.update(complete=True,actual_x=raw(x),d=raw(d),fingers_N=(-gd).tolist(),contact_J=energy/1000.,
        drive_torque_Nm=m/1000.,active_nodes=counts,retained_shell_gradient_max_error=float(np.max(abs(g[:831]-stored['contact_gradient']))),
        travel_gradient_max_error=float(np.max(abs(gd-stored['contact_travel_gradient']))),new_reference_area_mm2=float(sum(np.sum(b.weights) for b in cp.bands)))
    save(file,info);return cp,outer


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid','request','out'):parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();child(a.cache,a.grid,a.request,a.out)
