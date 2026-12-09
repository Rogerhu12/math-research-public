"""Apply the full signed orbit and fixed reference loads on the actual 147th double lid."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
import r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs as full
from r940_optimize_the_complete_gram_in_the_solved_harmonic_chart_and_both_full_material_motion_signs import pair,branch,disk,core,central_gradients
from r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric import HighExcessDensity
from r940_load_the_entire_pairwise_rolling_metric_with_the_physical_and_harmonic_foot_derivatives import pressure

def main():
    cp,rp,src,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    cfg=json.loads(cp.read_text());digest=hashlib.sha256(src.read_bytes()).hexdigest()
    if digest!=cfg['world_sha']:raise ValueError('physical predecessor')
    raw=np.load(src);p=raw['pose'].copy();co=raw['coefficients'].copy();base=raw['base_coefficients']
    ref=disk.FastProfile(rp,cfg['reference_parameters'])
    spec=cfg['release_curved_birth']
    extra=(1+spec['radial_degree'])*(2+3*cfg['angular_modes'])
    co=np.r_[co,np.zeros(extra)]
    if (not bool(raw['independent']) or str(raw['predecessor'])!=cfg['input_world_previous_sha256']
          or len(json.loads(str(raw['history'])))!=1):raise ValueError('actual returned 148th parent')
    print('ACTUAL_NEW_NONFLAT_ENTRANCE',digest,extra,spec,flush=True)
    fixed=HighExcessDensity(ref.true)
    def evaluate(*args,**kwargs):
        return full.evaluate(*args,fixed_density=fixed,orbit_price=pressure,**kwargs)
    from r940_resolve_every_radial_knot_and_the_true_angular_curvature_of_the_single_active_lid import FocalSurvey
    survey=FocalSurvey(ref,cfg,base,*cfg['focal_survey'])
    initial,feet=survey.inspect(p,co,True)
    print('OPEN_BIRTH_KNOT_PARENT_SURVEY',json.dumps(initial),flush=True)
    def include_survey(g,pp,cc,tool,verify=False):
        h,_=tool.inspect(pp,cc,verify)
        v=g['radius']*h['curvature']
        if v>g['focal']:
            g['defect']+=max(0.,v-cfg['safe_focal'])-max(0.,g['focal']-cfg['safe_focal'])
            g['focal']=v
        g['curved_entrance_survey']=h
    side=pair.fixedside(240);dirs=pair.directions(cfg['cube'])
    def geometry(grids):
        parts=[ref.bank(*spec) for spec in grids]
        parts.append((feet[:,0],feet[:,1]))
        parts.append((np.array([182/256,23/64,39/64,39/64]),np.pi*np.array([1.,1.,6/32,54/32])))
        r,t=(np.concatenate(z) for z in zip(*parts))
        return branch.state(ref,cfg,base,r,t)
    def tensor(grid):
        n,m=grid
        mesh,N=disk.polar_mesh(ref,n,m)
        return mesh,N,m,disk.inner_disk(m),branch.state(ref,cfg,base,*mesh[:2]),central_gradients(m)
    bank=geometry(cfg['geometry_banks']);hf=tensor(cfg['training_mesh'])
    keep=[set(range(len(bank.r)-4,len(bank.r))) for _ in range(4)]
    truth=bank.evaluate(p,co)
    met,g=branch.geom(bank,truth,p,dirs,side,cfg)
    include_survey(g,p,co,survey)
    trust=cfg['physical_trust'];hist=[];tic=time.monotonic()
    def ratios(h,g):
        return np.array(h['true_signed_mark_witness'])/g['diameter']
    def value(h,g):
        return cfg['geometry_weight']*g['defect']+np.sqrt(h['merit'])+cfg['harmonic_macro_weight']*max(0.,cfg['harmonic_macro_target']-ratios(h,g).min())
    def save(h,c,active,independent=False,capture=None):
        np.savez_compressed(out/'actual-double-cap-free-at-the-curved-birth-and-with-the-required-full-polar-trace.npz',
            actual_birth_definition=json.dumps(spec),
            pose=p,coefficients=co,base_coefficients=base,reference_parameters_sha=cfg['reference_parameters_sha'],
            selected_plus=active[0][0],weights_plus=active[0][1],selected_minus=active[1][0],weights_minus=active[1][1],
            predecessor=digest,history=json.dumps(hist),geometry=json.dumps(g),harmonic=json.dumps(h),
            independent=independent,harmonic_correction=np.empty(0) if capture is None else capture['v'],
            grid_n=cfg['independent_mesh'][0],grid_m=cfg['independent_mesh'][1],
            physical_coefficients_sha256=hashlib.sha256(p.tobytes()+co.tobytes()+base.tobytes()).hexdigest())
    for step in range(cfg['max_steps']):
        if time.monotonic()-tic>cfg['direction_seconds']:break
        try:
            h,chosen,c,dh,marks_grad=evaluate(*hf,p,co,cfg,True)
        except ArithmeticError as err:
            if step or cfg['training_mesh']==cfg['independent_mesh']:raise
            print('REFINE_HARMONIC_PARENT_GRID',str(err),cfg['independent_mesh'],flush=True)
            del hf
            hf=tensor(cfg['independent_mesh'])
            h,chosen,c,dh,marks_grad=evaluate(*hf,p,co,cfg,True)
        price=value(h,g)
        if step==0:
            print('ACTUAL_PARENT_COMPLETE_HARMONIC_GRAM',digest,json.dumps(g),json.dumps(h),'ratios',ratios(h,g),flush=True)
            # A single signed finite difference tests all three physical responses on exactly these weights.
            d=dh/max(np.max(abs(dh)),1.e-12)
            pred=np.r_[dh@d,[grad@d for _,grad in marks_grad]]
            for size in (9.e-8,1.5e-8):
                sample=[]
                for a in (-size,size):
                    v=evaluate(*hf,p+a*d[:5],co+a*d[5:],cfg,False,chosen)[0]
                    sample.append(np.r_[v['merit'],v['true_signed_mark_witness']])
                print('THREE_PHYSICAL_RESPONSES_AT_NEW_CURVED_BIRTH',size,pred,
                      'fixed_weight_difference',(sample[1]-sample[0])/(2*size),flush=True)
            save(h,c,chosen)
        dx,msg=branch.proposal(bank,truth,p,co,met,g,h,dh,side,dirs,cfg,keep,trust,None,mark_supports=marks_grad)
        if dx is None:
            print('FULL_TENSOR_DIRECTION_STATUS',msg,flush=True);break
        accepted=False
        for it in range(13):
            a=.63**it;pp=p+a*dx[:5];cc=co+a*dx[5:]
            if min(pp[:2])<.1:continue
            j=bank.evaluate(pp,cc);gm,gg=branch.geom(bank,j,pp,dirs,side,cfg)
            include_survey(gg,pp,cc,survey)
            vv=core.calc_values(gm,gg['radius'])
            for k in (2,3):keep[k].update(map(int,np.argpartition(vv[:,k],-32)[-32:]))
            if gg['rank']<.04 or gg['height_floor']<=-.40 or cfg['geometry_weight']*gg['defect']>=price:continue
            try:hh,ch,metric=evaluate(*hf,pp,cc,cfg,False,chosen)
            except ArithmeticError:continue
            if ratios(hh,gg).min()+2.e-7<min(.3001,ratios(h,g).min()):continue
            if hh['actual_world_over_target_sup']>1.02*h['actual_world_over_target_sup']+.002:continue
            if hh['registered_orbit']['free_metric_pair_lower']>h['registered_orbit']['free_metric_pair_lower']+.025:continue
            if value(hh,gg)>=price-4.e-8:continue
            p,co,g,met,truth=pp,cc,gg,gm,j
            hist.append(dict(factor=a,geometry=g,chart=hh,ratios=ratios(hh,g).tolist(),trust=trust))
            print('REAL_COMPLETE_TENSOR_AND_MARK_STEP',len(hist),json.dumps(hist[-1]),flush=True)
            save(hh,metric,ch);trust=min(cfg['physical_trust'],trust*(1.16 if a>.3 else .8))
            accepted=True;break
        if not accepted:
            trust*=.43
            if trust<.00012:break
    del bank,met,truth,hf
    fine=geometry(cfg['independent_banks']);j=fine.evaluate(p,co)
    _,g=branch.geom(fine,j,p,dirs,pair.fixedside(320),cfg)
    audit=FocalSurvey(ref,cfg,base,*cfg['independent_focal_survey'])
    include_survey(g,p,co,audit,True)
    del fine,j
    hi=tensor(cfg['independent_mesh'])
    capture={}
    h,chosen,c=evaluate(*hi,p,co,cfg,False,solution_capture=capture)
    print('INDEPENDENT_COMPLETE_TENSOR_AND_MARKS',len(hist),json.dumps(g),json.dumps(h),'ratios',ratios(h,g),flush=True)
    save(h,c,chosen,True,capture)

if __name__=='__main__':
    main()
