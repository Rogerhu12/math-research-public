"""Restore the first entire Hopf disk, change its short radius law, and register the true meridians."""
import itertools
import json
import sys
import time
from pathlib import Path

import numpy as np

from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import (
    World, archive, plain, pose_audit, sha,
)
from r938_enclose_the_original_short_polar_clock_and_restore_full_mirrored_cut_rows_of_the_same_shoulder import (
    CutShoulder, SourceBank, rational_length,
)
from r938_select_one_regular_pole_and_two_true_mirror_meridians_from_an_entire_registered_waist_rim import (
    Axes, Boundary, Receiver, pole_window,
)
from r938_carry_the_resolved_rim_spectrum_and_differentiate_the_spatial_register_of_the_full_polar_disk import (
    ExpandedDisk, PhysicalLeastSquares,
)


def recover(cfg,path):
    wanted=cfg['old_members']
    for name,rec in wanted.items():
        f=path/name
        if f.stat().st_size!=rec[0] or sha(f)!=rec[1]:raise ValueError('Changed original frozen input '+name)
    with np.load(path/'hard-signed-moment-data.npz',allow_pickle=False) as f:data=dict(f)
    with np.load(path/'frozen-whole-disk-H.npz',allow_pickle=False) as f:z=f['control'].copy()
    with open(path/'summary.json') as f:original=json.load(f)
    if z.shape!=(57,) or original['status']!='complete' or len(original['fit'])!=13:
        raise ValueError('Wrong whole-field baseline')
    return data,z


def select(cfg,bank,out,doc,save):
    B=cfg['shape_cap'];lim=cfg['height_window'];modes=cfg['input_highest_original_mode']
    cuts=[CutShoulder(bank,c,modes) for c in cfg['cuts']]
    doc['cut_inputs']=[sh.input for sh in cuts]
    stats=[];candidates=[]
    for idx,sh in enumerate(cuts):
        u=2*np.pi*np.arange(cfg['window_angles'])/cfg['window_angles'];bd=Boundary(sh,u)
        dist=np.linalg.norm(bd.X[:,:2],axis=1)
        if np.min(dist)<=0:raise ValueError('Selected rim hits the vertical pole axis')
        # From the true cut toward the pole, the initial inward horizontal projection is (-T_out) dot (-e_radius).
        ct=np.sum(bd.end[:,:,1][:,:2]*bd.X[:,:2],axis=1)/dist
        theta=np.arccos(np.clip(ct,-1.,1.));had=0;accepted=0
        rowsets=[*cfg['old_long_profiles'],*itertools.product(*cfg['candidate_coordinates'])]
        for coefficients in dict.fromkeys(tuple(q) for q in rowsets):
            g=Receiver(sh,coefficients);r=np.linspace(0,1,257);q=g.jet(r*r)[0]
            if min(q)<.27:continue
            gate=pole_window(g,bd,B,lim,n=cfg['window_radial'])
            had+=1
            if not gate['admitted']:continue
            lo,hi=gate['window']
            if lo+.003>hi:continue
            L=gate['L']
            active=np.minimum(L,theta/B)
            maximum_horizontal=(np.sin(theta)-np.sin(theta-B*active))/B+L-active
            if np.max(dist-maximum_horizontal)>2e-7:continue
            accepted+=1
            # Favor a wide shared height window; diversify cuts and lengths below.
            score=(hi-lo)-.012*max(abs(gate['K_min']),gate['K_max'])-.05*abs(L-1.6)
            candidates.append((float(score),idx,coefficients,gate))
        stats.append(dict(actual_cut=sh.s[-1],tested=had,admitted=accepted,native_frame_projection=bd.frame_projection))
    doc['geometric_pool']=stats;doc['admitted_case_count']=len(candidates);save()
    bins={}
    for c in sorted(candidates,key=lambda v:-v[0]):
        key=(c[1],int(c[3]['L']/.14),int(c[3]['K_min']<-1))
        bins.setdefault(key,[]).append(c)
    queue=[]
    for j in range(max([len(v) for v in bins.values()] or [0])):
        queue.extend(sorted((v[j] for v in bins.values() if j<len(v)),key=lambda a:-a[0]))
    shortlist=[];best=None
    for idx,(_,ic,metric,gate) in enumerate(queue[:cfg['max_axis_candidates']]):
        sh=cuts[ic];g=Receiver(sh,metric);axis=Axes(g,sh,cfg,cfg['axis_fit_nodes'])
        y,evals=axis.fit(gate['window'],B-.045,cfg['max_new_axis_evals'])
        fine=Axes(g,sh,cfg,cfg['axis_audit_nodes']);m=fine.audit(y,gate['window'],B)
        # Degree-one meridian heading, both world endpoints and the common height are included in the five errors.
        score=max(abs(m['five_endpoint_errors']))+max(0,m['curvature']-B)+max(0,m['max_axis_radius']-1.249)+max(0,-m['minimum_sector_or_vertical_coordinate'])+max(0,-min(m['minimum_sample_ball_clearance']))
        rec=dict(order=idx,actual_cut=sh.s[-1],profile=metric,window=gate,evaluations=evals,score=score,physical_meridians=m)
        doc['two_axes'].append(rec)
        if best is None or score<best[0]:best=(score,ic,metric,gate,y,fine,m,idx)
        if score<cfg['axis_selection_tolerance'] and m['in_window']:shortlist.append((score,ic,metric,gate,y,fine,m,idx))
        save()
        if len(shortlist)>=cfg['target_axis_candidates']:break
    doc['selected_candidates']=[];save()
    if best is None:
        doc['status']='no_common_full_rim_height_in_sampled_pool';return None
    if not shortlist:
        _,ic,abc,gate,y,fine,m,idx=best
        doc['best_unclosed']=dict(profile=abc,cut=cuts[ic].s[-1],audit=m,original_index=idx,
            state=archive(out,'best-unclosed-axis-definition',coeff=y,abc=abc,r=fine.r,**{k:v for k,v in fine.read(y).items() if k in ['theta','b','radial','drop']}))
        doc['status']='no_two_meridians_meet_the_geometric_selection_threshold';return None
    for _,ic,abc,gate,y,axis,m,idx in sorted(shortlist,key=lambda v:v[0]):
        sh=cuts[ic];g=Receiver(sh,abc);H=float(m['height'])
        uu=2*np.pi*(np.arange(cfg['held_window_angles'])+.271)/cfg['held_window_angles']
        bd=Boundary(sh,uu)
        check=pole_window(g,bd,B,lim,n=3*cfg['window_radial'],fixed_height=H)
        ok=(check['admitted'] and check.get('joint_excess',1)<cfg['window_tolerance'] and
            check.get('chord_excess',1)<cfg['window_tolerance'] and check['spin_excess']<cfg['window_tolerance'])
        doc['selected_candidates'].append(dict(original_index=idx,held=check,qualified=ok));save()
        if ok:
            values=axis.read(y)
            file=archive(out,'new-frozen-pole-to-shoulder-reference-and-meridians',parameters=y,metric=abc,
                 height=H,cut=sh.s[-1],cut_row=sh.i,outer=np.array([sh.p,sh.v,sh.acc]),r=axis.r,
                 shape_n=values['n'],shape_ell=values['ell'],theta=values['theta'],world_radius=values['radial'],
                 world_height=H-values['drop'],full_native_H_Q_spectrum=sh.spect)
            doc['chosen']=dict(parameters=abc,H=H,cut=sh.s[-1],metric_definition='a+b*x+old seam powers 5..7+200*bump*y^5*(1-y)^3',
                physical_meridians=m,all_angle_outer=check,state=file,index=idx);save()
            return g,sh,H,axis,y
    doc['status']='held_full_rim_height_or_spin_rejected_every_selected_pair'
    return None


def high_shape(disk,z,out,cfg):
    r=np.unique(np.r_[(1-np.cos(np.linspace(0,np.pi,cfg['held_shape_rings'])))/2,np.sqrt(disk.g.cut)])
    na=2*cfg['input_highest_original_mode']+5
    u=np.pi*(np.arange(na)+.359)/na
    worst=[-1.,0.,0.];peakcore=0.;kmax=0.;sum2=0.;count=0;sample=[]
    for group in np.array_split(r,6):
        H,A,B=disk.fields(group,u,z,10);E=H**2-A**2-B**2-disk.g.geometry(group)[2][:,None]
        i,j=np.unravel_index(np.argmax(abs(E)),E.shape)
        if abs(E[i,j])>worst[0]:worst=[abs(E[i,j]),group[i],u[j]]
        sub=group**2<=disk.g.cut
        if sub.any():peakcore=max(peakcore,np.max(abs(E[sub])))
        kmax=max(kmax,np.max(abs(H)+np.hypot(A,B)));sum2+=np.sum(E*E);count+=E.size
        sample.append(np.stack([H[:,::32],A[:,::32],B[:,::32],E[:,::32]]))
    a=archive(out,'independent-shape-slices-from-the-complete-spectrum',r=r,u=u[::32],fields=np.concatenate(sample,axis=1))
    rhold=np.array([.9,.97,.99,.999,1.]);check=np.pi*(np.arange(91)+.713)/91
    d0=disk.fields(rhold,check,z,0);d1=disk.fields(rhold,check,z,16)
    return dict(radial=len(r),half_angles=na,peak_angle_radius=worst,Gauss_rms=np.sqrt(sum2/count),
          sphere_core_Gauss_max=peakcore,shape_kappa=kmax,laguerre_and_low_quadrature_discrepancy=np.max(abs(d0-d1),axis=(1,2)),archive=a)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());parent,old,out=map(Path,sys.argv[2:5]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_PDE=0,old_twelve_GN=0,two_axes=[],physical_steps=[],physical=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        q=out/'summary.tmp';q.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');q.replace(out/'summary.json')
    save()
    try:
        frozen,oldz=recover(cfg,old);doc['old_length_gate']=rational_length(frozen,cfg['length_panels']);save()
        if not doc['old_length_gate']['excludes_this_true_profile_and_finite_clock_on_exact_shoulder']:
            raise ValueError('Directed upper length did not clear the independently derived true shoulder lower bound')
        bank=SourceBank(cfg,parent);selection=select(cfg,bank,out,doc,save);save()
        if selection is not None:
            g,sh,H,axis,param=selection
            disk=ExpandedDisk(g,sh.spect,cfg)
            z=np.zeros(disk.ncol);z[0]=1.
            transferred=z.copy();old=oldz[1:].reshape(8,7)
            for j in range(min(8,cfg['free_half_modes']+1)):
                cols=disk.columns[j][1:]
                transferred[cols[:7]]=old[j]
            problem=PhysicalLeastSquares(disk,sh,axis,param,H,cfg)
            z=problem.fit(z,out,doc,save,[('transferred-low-coordinates-on-new-metric',transferred)])
            doc['frozen_H']=archive(out,'whole-registered-spectrum-and-physical-fit',control=z,
                 full_spectrum=sh.spect,abc=[g.a,g.b,g.cut,g.bump],pole_height=H,rim_clock=g.outer,co=g.co)
            save()
            doc['full_shape']=high_shape(disk,z,out,cfg);save()
            # Preserve the complete constant-K core. Both meshes use the same frozen Fourier and radial data.
            settings={**cfg,'clamp_radial_width':1-max(np.sqrt(g.cut),.36)}
            for i,layout in enumerate(cfg['physical_development_grids']):
                world=World(disk,sh,z,settings,layout,H);item=pose_audit(world,settings,out,i)
                doc['physical'].append(item);save()
            doc['status']='one_complete_changed_pole_and_both_registered_world_developments_measured'
    finally:save()
    # The archive carries every test. Print the genuine chosen pair and complete developments with compact failed-search accounting.
    compact={k:v for k,v in doc.items() if k not in ('two_axes','pose_starts','physical_steps','selected_candidates')}
    compact['number_of_axis_trials']=len(doc['two_axes'])
    compact['axis_scores']=[r['score'] for r in doc['two_axes']]
    compact['new_whole_steps']=[(x['step'],x['accepted'],x['weighted_cost'],x['peak_Gauss_shape_axis_X_T_e']) for x in doc['physical_steps']]
    print('ACTUAL_REGISTERED_WHOLE_POLAR',json.dumps(plain(compact),allow_nan=False),flush=True)


if __name__=='__main__':main()
