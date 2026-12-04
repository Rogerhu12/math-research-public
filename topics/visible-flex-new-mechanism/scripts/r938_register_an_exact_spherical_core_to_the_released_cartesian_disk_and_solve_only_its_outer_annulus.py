"""Measure genuine concentric core receivers on the registered sphere and fit the resulting full annulus."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,linprog
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import (
    Field,TAU,archive,norm,recover_world,measures)
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import (
    Layout,reports,plain,sha,positive_spectra)
from r938_use_an_exact_noncircular_core_and_read_all_remaining_registered_meridian_frames import Core,AnnularGate
from r938_test_the_uneaten_true_circular_sector_before_any_new_long_polar_annulus_fit import certificate as sector_certificate
from r938_insert_the_actual_spherical_core_and_change_a_resolved_band_of_the_true_rim_transport import RimTransport,HardCoreAnnulus


def verify(path,records):
    for name,(n,s) in records.items():
        f=path/name
        if f.stat().st_size!=n or sha(f)!=s:raise ValueError('Changed artifact member '+name)


def restore(cfg,shoulder,old,new,doc):
    verify(old,cfg['fixed_files']);verify(new,cfg['released_files'])
    with np.load(old/cfg['axis_file'],allow_pickle=False) as f:w=recover_world(cfg,shoulder,old,dict(f),doc)
    parent=Field(w,cfg,None)
    with np.load(new/'released-mirrors-final-controls.npz',allow_pickle=False) as f:z=f['control']
    cur=[];gr=[]
    for layer in (0,1):
      with np.load(new/('released-mirrors-final-layout-%d.npz'%layer),allow_pickle=False) as a:
        ri=np.arange(0,len(a['r']),17);ui=np.arange(0,len(a['u']),23);r=a['r'][ri];u=a['u'][ui]
        X=parent.jets(r,u,z);_,G,_,k=measures(X,w.g.geometry(r)[0],a['s'][ri],u)
        err=[np.max(abs(X[0]-a['xyz'][ri][:,ui])),np.max(abs(G-a['gram'][ri][:,ui])),np.max(abs(k-a['principal'][ri][:,ui]))]
        doc.setdefault('restored_released_xyz_gram_kappa_errors',[]).append(err)
        if max(err)>2e-8:raise ValueError('The accepted physical parent was not restored')
        i,j=np.unravel_index(np.argmax(np.max(abs(a['principal']),axis=-1)),a['principal'].shape[:2])
        cur.append((float(a['r'][i]),float(a['u'][j])))
        v=np.max(abs(np.linalg.eigvalsh(a['gram'])-1.),axis=-1)
        i,j=np.unravel_index(np.argmax(v),v.shape);gr.append((float(a['r'][i]),float(a['u'][j])))
    return w,parent,z,cur,gr


def candidate_rows(w,cfg,out,doc,save):
    # The admitted finite windows retain all competing positive-island normal branches.
    upper=np.sqrt(w.g.cut);B=5/w.height;scan=[]
    for c in cfg['core_fraction']:
        rc=upper*c
        u=TAU*np.arange(cfg['coarse_angles'])/cfg['coarse_angles']
        gate=AnnularGate(w,rc,u,B,cfg['coarse_radial'])
        local=[]
        for h in cfg['spindle_parameters']:
            for psi in cfg['principal_axis_angles']:
                for twist in cfg['relative_yaws']:
                    ex=Core(w.g,w.height,h,psi,twist);read=gate.read(ex)
                    local.append(dict(r=rc,h=h,psi=psi,twist=twist,coarse=read['winning']['maximum'],
                                      peaks=read['winning']['peaks'],signs=read['winning']['signs']))
        local.sort(key=lambda a:a['coarse']);scan.extend(local)
        doc['radial_window_status'].append(dict(r=rc,trials=len(local),passed=sum(x['coarse']<=cfg['gate_tol'] for x in local),
                     best=local[0],remaining=gate.L));save()
    doc['every_coarse_window']=archive(out,'every-core-pose-and-rim-window',
        data=np.array([[x[k] for k in ('r','h','psi','twist','coarse')] for x in scan]),
        criteria=np.array([[p[0] for p in x['peaks'].values()] for x in scan]),
        directions=np.array([[p[1] for p in x['peaks'].values()] for x in scan]),
        criteria_order=np.array(list(scan[0]['peaks'])))
    kept=[];save()
    for rc in sorted({x['r'] for x in scan},reverse=True):
        pool=sorted([x for x in scan if x['r']==rc],key=lambda x:x['coarse'])
        # Include the old corrected-pole alignment and both vertical-mirror alignments, even if not the best coarse yaw.
        seeds=pool[:cfg['held_boundary_count']]
        for psi in (0.,np.pi/2):
            aligned=min([x for x in pool if x['twist']==0. and abs(x['psi']-psi)<1e-12],
                        key=lambda x:abs(x['h']-.95));seeds.append(aligned)
        u=TAU*(np.arange(cfg['held_angles'])+.31)/cfg['held_angles']
        checks=[AnnularGate(w,rc,u,b,cfg['held_radial']) for b in (B,cfg['shape_cap'])]
        seen=set()
        for pose in seeds:
            z=(pose['h'],pose['psi'],pose['twist'])
            if z in seen:continue
            seen.add(z)
            c=Core(w.g,w.height,*z);rr=[g.read(c) for g in checks]
            full=dict(pose=pose,required=rr[0],target=rr[1]);doc['held_boundaries'].append(full)
            if max(pose['coarse'],rr[0]['winning']['maximum'])<=cfg['gate_tol']:
                kept.append((rc,*z,rr[1]['winning']['maximum']))
        save()
    return kept,scan


def design(field,params,work,cur,gr):
    # Baseline and trial both include the last independent parent's actual curvature and metric peak neighborhoods.
    nr,nu=work;r0=field.r0
    r=np.unique(np.clip(np.r_[np.linspace(.001,1,nr),r0,r0+.06*field.width,r0+.5*field.width,
                            r0+field.width,np.ravel([[v[0]+s for s in (-.003,0.,.003)] for v in cur+gr]),np.sqrt(field.g.cut),.9997],.0001,1))
    u=TAU*(np.arange(nu)+.29)/nu
    for _,a in cur+gr:
        u=np.r_[u,np.mod(a+np.arange(-2,3)*.0027,TAU),np.mod(-a+np.arange(-2,3)*.0027,TAU)]
    u=np.unique(u);Z=field.jets(r,u,params);p=field.g.geometry(r)[0]
    try:g=positive_spectra(Z,p)
    except (ValueError,np.linalg.LinAlgError):
        return dict(score=10000.,valid=False)
    ve=np.max(abs(g['eig']-1),axis=-1);vk=np.max(abs(g['k']),axis=-1)
    def top(v):
        i,j=np.unravel_index(np.argmax(v),v.shape);return [float(v[i,j]),float(r[i]),float(u[j])]
    m=top(ve);k=top(vk);rad=top(norm(Z[0]))
    v=np.maximum([m[0],k[0]/4-1,rad[0]/1.25-1],0)
    return dict(score=float(np.max(v)+.10*np.linalg.norm(v)),valid=True,Gram=m,kappa=k,max_radius=rad,
                minimum_relative_area=np.min(g['area']/p[:,None]))


def pick(w,parent,zold,kernel,kept,cfg,doc,save,cur,gr):
    candidates=[]
    # One best pose and the near-old pole alignment at every retained radius.
    for rc in sorted({x[0] for x in kept},reverse=True):
        group=[x for x in kept if x[0]==rc];group.sort(key=lambda x:x[-1])
        near=min(group,key=lambda x:abs(x[1]-.95)+.5*abs(x[2])+abs(x[3]))
        for par in list(dict.fromkeys([group[0],near])):
            _,h,psi,twist,_=par;core=Core(w.g,w.height,h,psi,twist)
            for width_ratio in cfg['width_fractions']:
                width=width_ratio*(1-rc)
                for lower,scale in cfg['rim_tunings']:
                    f=HardCoreAnnulus(parent,zold,kernel,core,rc,width,int(lower),scale,cfg)
                    a=design(f,np.zeros(f.n),cfg['choice_layout'],cur,gr)
                    rec=dict(r=rc,h=h,psi=psi,twist=twist,width=width,lower=int(lower),scale=scale,
                             held_gate=par[-1],design=a)
                    candidates.append(rec)
    doc['initial_world_comparisons']=candidates;save()
    good=[x for x in candidates if x['design']['valid']]
    if not good:return None
    # Within a small physical-feasibility allowance, freeze the largest exact disk, then the best actual field.
    score=min(x['design']['score'] for x in good);near=[x for x in good if x['design']['score']<=score+cfg['core_score_allowance']]
    return min(near,key=lambda x:(-x['r'],x['design']['score']))


def solve(f,cfg,out,doc,save,cur,gr):
    r0=f.r0;layouts=[]
    for j,(nr,nu) in enumerate(cfg['annulus_solve_layouts']):
        r=np.unique(np.r_[np.linspace(.003,r0,9),np.linspace(r0,1,nr),r0+.5*f.width,r0+f.width,
                          np.sqrt(f.g.cut),[v[0] for v in cur+gr],.997,.9994,.9999])
        u=TAU*(np.arange(nu)+(.17,.57)[j])/nu
        for _,a in cur+gr:
            off=np.array([-.0081,-.0027,0.,.0027,.0081])
            u=np.r_[u,np.mod(a+off,TAU),np.mod(-a+off,TAU),np.mod(a+np.pi+off,TAU)]
        layouts.append(Layout(f,r,np.unique(u),cfg))
    z=np.zeros(f.n);doc['before']=reports(f,z,cfg,out,'analytic-inner-initial');save()
    for j,t in enumerate(cfg['annular_trust']):
        q=[a.assess(z,True) for a in layouts]
        v=np.concatenate([m[2][0] for m in q]);J=np.vstack([m[2][1] for m in q])
        prior=max(m[0] for m in q);scale=np.maximum(np.max(abs(J),axis=0),1)
        A=np.c_[J/scale,-np.ones(len(v))];b=np.minimum(t*scale,cfg['annulus_linear_effect'])
        lp=linprog(np.r_[np.zeros(len(z)),1],A_ub=A,b_ub=-v,bounds=list(zip(-b,b))+[(0.,None)],method='highs')
        rec=dict(index=j,success=bool(lp.success),before=prior,trials=[]);doc['physical_steps'].append(rec);save()
        if not lp.success:continue
        dz=lp.x[:-1]/scale;best=(prior,z,0.,[m[1] for m in q])
        for a in cfg['annulus_stepsizes']:
            try:trial=[g.assess(z+a*dz) for g in layouts]
            except (ValueError,np.linalg.LinAlgError):rec['trials'].append([a,10000.]);continue
            merit=max(m[0] for m in trial);rec['trials'].append([a,merit])
            if merit<best[0]-1e-9:best=merit,z+a*dz,a,[m[1] for m in trial]
        loss,z,am,peaks=best
        rec.update(after=loss,accepted=am,working_peaks=peaks,linear=lp.fun)
        if am:rec['state']=archive(out,'new-physical-annulus-%02d'%j,control=z,direction=dz)
        save()
    doc['final_control']=archive(out,'complete-analytic-core-and-annulus-control',z=z,r0=f.r0,width=f.width,
                          h=f.core.h,psi=f.core.psi,turn=f.core.turn,lower=f.lower,transport_scale=f.scale)
    doc['after']=reports(f,z,cfg,out,'analytic-inner-final')
    for phase in (0.,.41):
        r=np.unique(np.r_[np.linspace(.0002,r0,41),r0]);u=TAU*(np.arange(159)+phase)/159
        T=f.jets(r,u,z);A=f.core.physical(r,u)
        doc['exact_core_six_comparison'].append(np.max(norm(T-A),axis=(1,2)))
    save()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,new,out=map(Path,sys.argv[2:6]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_PDE=0,old_Hopf_GN=0,old_cartesian_LP=0,
        old_axis_fits=0,radial_window_status=[],held_boundaries=[],physical_steps=[],exact_core_six_comparison=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        w,oldfield,zold,cur,gr=restore(cfg,shoulder,old,new,doc)
        doc['parent_held_curvature_and_metric_peaks_r_u']=[cur,gr];save()
        doc['surviving_circular_sector']=sector_certificate(w,out);save()
        print('ACTUAL_MARKED_SECTOR_PREFLIGHT',json.dumps(plain(doc['surviving_circular_sector']),allow_nan=False),flush=True)
        if doc['surviving_circular_sector']['excluded']:
            doc['status']='the_fixed_long_polar_clock_is_excluded_before_new_core_or_annulus_fits'
            save()
            return
        kept,scan=candidate_rows(w,cfg,out,doc,save)
        kernel=RimTransport(w,cfg)
        doc['resolved_transport']=archive(out,'original-wide-clamp-traces-selected-for-redistribution',
                         coeff=kernel.coeff,sample_angles=kernel.n,max_mode=kernel.maximum)
        save()
        if kept:
            choice=pick(w,oldfield,zold,kernel,kept,cfg,doc,save,cur,gr)
            if choice is None:doc['status']='no_regular_sampled_actual_position_among_remaining_inputs'
            else:
                doc['chosen']=choice;save()
                core=Core(w.g,w.height,choice['h'],choice['psi'],choice['twist'])
                f=HardCoreAnnulus(oldfield,zold,kernel,core,choice['r'],choice['width'],choice['lower'],choice['scale'],cfg)
                solve(f,cfg,out,doc,save,cur,gr)
                doc['status']='one_exact_regular_core_and_fixed_outer_shoulder_joined_in_the_measured_complete_world_position'
        else:doc['status']='all_evaluated_concentric_hard_rims_disfavored_by_remaining_material_ray_gates'
    finally:save()
    printed={k:v for k,v in doc.items() if k not in ('initial_world_comparisons','held_boundaries')}
    printed['held_poses']=len(doc['held_boundaries'])
    printed['feasible_held_poses']=sum(x['required']['winning']['maximum']<=cfg['gate_tol'] for x in doc['held_boundaries'])
    printed['physical_seed_count']=len(doc.get('initial_world_comparisons',[]))
    print('ACTUAL_EXACT_CORE_AND_ANNULUS',json.dumps(plain(printed),allow_nan=False),flush=True)


if __name__=='__main__':main()
