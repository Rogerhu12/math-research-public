"""Separate ring-wide low harmonics from the outer-skin phase-family offset at the two actual pad pressure peaks."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays


def harmonics(u,order):
    cols=[np.ones_like(u)]
    for m in range(1,order+1):cols.extend((np.cos(m*u),np.sin(m*u)))
    return np.column_stack(cols)


def fit_background(u,w,keep,order,target,offset):
    design=harmonics(u,order)
    coeff,_,rank,sv=np.linalg.lstsq(design[keep],w[keep],rcond=None)
    check(rank==design.shape[1] and np.isfinite(coeff).all(),'Rank-deficient background on this ring')
    at=harmonics(np.asarray([target]),order)[0]*coeff
    terms=[float(at[0])]+[float(at[2*m-1:2*m+1].sum()) for m in range(1,order+1)]
    background=sum(terms)
    return dict(retained_nodes=int(np.count_nonzero(keep)),background_harmonic_order=order,
                coefficients_mm=coeff.tolist(),harmonic_contributions_at_pressure_peak_mm=terms,
                largest_to_smallest_singular_value=float(sv[0]/sv[-1]),background_inward_mm=background,
                residual_inward_mm=float(offset-background),rms_of_fit_on_retained_arc_mm=float(np.linalg.norm(design[keep]@coeff-w[keep])/np.sqrt(sum(keep))))


def run(a):
    from contact_resume_4f20805d import freeze
    started=time.monotonic()
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(a.plan)==a.plan_sha256,'Different signed material-ring registration')
    plan=json.loads(a.plan.read_bytes());original=plan['source']
    run,pack=archive(original,a.grid_dir/'registered-source')
    with pack as z:
        summ=json.loads(member(z,run,original['summary_member']))
        st=raw_arrays(z,run,original['endpoint'])
    x,d=st['x'],st['d'];meta=json.loads(st['metadata'].item());contract=meta['model_contract'];q=plan['native_control']
    check(run['script_sha256']==summ['producer_sha256']==original['worker_sha256'] and summ['stage']=='complete'
          and run['outputs'][original['summary_member']]['sha256']==original['summary_sha256']
          and run['outputs'][original['endpoint']]['sha256']==original['endpoint_sha256']==summ['terminal']['state_sha256']
          and summ['terminal']['file']==original['endpoint'] and summ['final']==meta['observed'] and
          raw(x)==summ['final']['x_sha256']==original['x_sha256'] and raw(d)==summ['final']['d_sha256']==original['d_sha256']
          and meta['origin']['index']==q['index'] and meta['origin']['theta_deg']==q['theta_deg'] and
          (x.shape,d.shape)==((627,),(2,)) and summ['final']['projected_inf']<=2.e-5,'Different finite compliant equilibrium')
    check((contract['h_mm'],contract['K'],contract['M'],contract['gap'],contract['end'],contract['contact'])==
          (.8,12,8,'compliant','free',[48,1536,128.,1.]) and q['index']==54 and q['theta_deg']==270,'Wrong actuator')
    cfg=json.loads(DEFAULT.read_bytes());mfile=BASE/cfg['frozen_model_manifest']
    check(digest(mfile)==cfg['frozen_model_manifest_sha256'],'Different frozen geometry declaration')
    frozen_plan=json.loads(mfile.read_bytes());check(contract['geometry']==frozen_plan['source_fields_sha256'],'Different geometric fields')
    for n,h in contract['geometry'].items():check(digest(a.cache/n)==h,'Different stored geometric coefficients '+n)
    result=dict(schema='q151-held-outer-skin-background-residual-at-actual-pressure-peaks-v1',
                producer_sha256=digest(__file__),source=original,plan_sha256=a.plan_sha256,new_equilibria=0,new_source_integrals=0,
                independent_finger_travel_mm=d.tolist(),two_component_amplitude_ratio=summ['final']['amplitude_ratio'],readings={})
    alpha=summ['indentation_and_shape']['fit']['fitted_alpha_mod180_deg'];theta=np.deg2rad(q['theta_deg'])
    with tempfile.TemporaryDirectory(prefix='held-ring-model-') as td:
        prior=[Path(k).stem for k in contract['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),frozen_plan);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from contact_waist_4f20805d import skin,rotate_z,SIGNS
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        used=loaded_sources(frozen,contract['model'],(FreeShell,Contact,Experiment,Q151Geometry),prior)
        check(used['actual_files_match_signed'],'Different physical shell implementation')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,q['nr'],q['nt'],q['K'],q['M'],q['h_mm'],grid_dir=a.grid_dir);sh._geom=geom
        cp=Contact(sh,*q['contact'],10.)
        centers=cp.rest_centers.copy();centers[:,1]+=SIGNS*d
        centers=centers@rotate_z(np.eye(3),theta).T
        def profiles(chart,side,ring,angles):
            sign=side*(-1 if chart=='shoulder' else 1)
            jets=np.asarray(geom.jets(chart,np.asarray([ring]),angles,alpha=np.deg2rad(alpha),side=side))*sh.scale*150/geom.height
            ref,normal,_,_=skin(jets,sign,sh.h)
            real,_,_,_=skin(sh.sample(chart,np.array([ring]),angles,side).jets(x),sign,sh.h)
            w=np.sum((ref-real)*(sign*normal),axis=-1)[0]
            distances=np.linalg.norm(real[0,:,None,:]-centers[None,:,:],axis=-1)
            return w,real[0],ref[0],distances<cp.radius
        cached={}
        fingers=summ['indentation_and_shape']['fingers']
        for i,(name,f) in enumerate(zip(('plus','minus'),fingers)):
            m=f['peak_material'];key=(m['chart'],m['side'],m['q']);up=m['u']
            local,pos,_,active=profiles(*key,np.array([up]))
            check(active[0,i] and np.linalg.norm(pos[0]-f['current_skin_body_mm'])<1.e-7 and
                  abs(local[0]-f['inward_from_fitted_family_mm'])<1.e-7,'Archived pressure-peak material point or phase-family offset differs')
            offset=float(local[0]);levels={}
            for n in plan['sample_angular_nodes']:
                if (key,n) not in cached:
                    u=2*np.pi*np.arange(n)/n
                    w,current,reference,touch=profiles(*key,u)
                    cached[key,n]=(u,w,touch,current,reference)
                u,w,touch,_,_=cached[key,n];free=~np.any(touch,axis=1)
                measures={}
                for label,keep in [('all_ring',np.ones(n,dtype=bool)),('outside_both_active_pads',free)]:
                    for order in (plan['primary_max_harmonic'],plan['sensitivity_max_harmonic']):
                        measures[label+'_m'+str(order)]=fit_background(u,w,keep,order,up,offset)
                levels[str(n)]=dict(angular_nodes=n,actual_touch_nodes_each=touch.sum(axis=0).tolist(),fits=measures)
            checks={}
            for small,large in zip(plan['sample_angular_nodes'][:-1],plan['sample_angular_nodes'][1:]):
                dd={}
                for label,hi in levels[str(large)]['fits'].items():
                    lo=levels[str(small)]['fits'][label]
                    diff=abs(hi['residual_inward_mm']-lo['residual_inward_mm'])
                    dd[label]=dict(absolute_difference_mm=diff,relative_to_fine=diff/abs(hi['residual_inward_mm']) if hi['residual_inward_mm'] else None)
                checks[str(small)+'_to_'+str(large)]=dd
            result['readings'][name]=dict(pressure_peak_material=m,peak_overlap_mm=f['peak_overlap_mm'],phase_family_inward_mm=offset,
                current_outer_body_mm=pos[0].tolist(),ring_levels=levels,adjacent_ring_quadrature=checks)
    result.update(fitted_phase_deg=alpha,fitted_family_global_rms_mm=summ['indentation_and_shape']['fit']['fitted_family_rms_mm'],
          center_positions_body_mm=centers.tolist(),elapsed_seconds=time.monotonic()-started,
          interpretation='Positive residual is inward of the fitted low-harmonic background. It contains all remaining angular deformation at this material ring, including any distributed higher harmonics. The all-ring and contact-excluded backgrounds and m=4 sensitivity are reported alongside m=2.')
    save(a.out/'material_ring_local_residual.json',result)
    try:
        from contact_H080_outer_skin_ring_plot_4f20805d import draw
        check(digest(draw.__code__.co_filename)==plan['plotter_sha256'],'Different material-ring plotting source')
        peak=fingers[0]['peak_material'];outer=(peak['chart'],peak['side'],peak['q'])
        check(all((f['peak_material']['chart'],f['peak_material']['side'],f['peak_material']['q'])==outer for f in fingers),
              'A single projected material ring is required for this plot')
        n=plan['sample_angular_nodes'][-1]
        u,w,touch,current,reference=cached[outer,n]
        fit=result['readings']['plus']['ring_levels'][str(n)]['fits']['outside_both_active_pads_m2']
        fig=a.out/'outer_skin_and_local_residual.png'
        draw(fig,u,current,reference,centers,cp.radius,w,touch,fit,fingers)
        result['plot']=dict(file=fig.name,sha256=digest(fig),bytes=fig.stat().st_size,displayed_angular_nodes=n,
                            source=plan['plotter_sha256'],background_fit='outside_both_active_pads_m2')
    except Exception as exc:
        result['plot']=dict(complete=False,error=type(exc).__name__,message=str(exc)[:300])
    save(a.out/'material_ring_local_residual.json',result)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('out','cache','grid-dir','plan'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);a=p.parse_args()
    try:run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:400],
             frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise
if __name__=='__main__':main()
