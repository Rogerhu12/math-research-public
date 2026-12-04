"""Retain the complete paid smooth shoulder and an exact noncircular core; change the intervening Cartesian map."""
import copy
from fractions import Fraction
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import Field,TAU,norm
from r938_enclose_the_original_short_polar_clock_and_restore_full_mirrored_cut_rows_of_the_same_shoulder import SourceBank,CutShoulder
from r938_select_one_regular_pole_and_two_true_mirror_meridians_from_an_entire_registered_waist_rim import Receiver
from r938_use_an_exact_noncircular_core_and_read_all_remaining_registered_meridian_frames import Core,AnnularGate
from r938_insert_the_actual_spherical_core_and_change_a_resolved_band_of_the_true_rim_transport import RimTransport,HardCoreAnnulus
from r938_register_an_exact_spherical_core_to_the_released_cartesian_disk_and_solve_only_its_outer_annulus import restore,solve
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra,plain,sha,archive


def transplant(old,shoulder,profile,H):
    # The previous world map is only a spatial starting function. No old metric,
    # axis constraint or old curvature certificate is inherited by this object.
    w=copy.copy(old);w.sh=shoulder
    w.g=Receiver(shoulder,[float(Fraction(x)) for x in profile['abc']]+[0.])
    w.height=float(H)
    c=old.raw.c.copy();c[...,0,2]+=w.height-old.height
    w.raw=BPoly(c,old.raw.x.copy())
    w.r=np.unique(np.r_[old.r,np.sqrt(w.g.cut)])
    w.q1,w.qx1,_=w.g.jet(1.)
    return w


def measure_seed(field,cfg,cur,gr):
    nr,nu=cfg['choice_layout'];r0=field.r0
    r=np.unique(np.clip(np.r_[np.linspace(.0005,1,nr),r0,r0+.06*field.width,r0+.5*field.width,
        r0+field.width,np.ravel([[x[0]+s for s in (-.003,0,.003)] for x in cur+gr]),
        np.sqrt(field.g.cut),.9997],.0001,1))
    u=TAU*(np.arange(nu)+.29)/nu
    for _,a in cur+gr:u=np.r_[u,np.mod(a+np.arange(-2,3)*.0027,TAU),np.mod(-a+np.arange(-2,3)*.0027,TAU)]
    u=np.unique(u);Z=field.jets(r,u,np.zeros(field.n));p=field.g.geometry(r)[0]
    try:G=positive_spectra(Z,p)
    except (ValueError,np.linalg.LinAlgError):return dict(valid=False,score=1e12)
    def peak(a):
        i,j=np.unravel_index(np.argmax(a),a.shape)
        return [float(a[i,j]),float(r[i]),float(u[j])]
    gram=peak(np.max(abs(G['eig']-1),axis=-1))
    curvature=peak(np.max(abs(G['k']),axis=-1));radius=peak(norm(Z[0]))
    v=np.maximum([gram[0],cfg['tube_radius']*curvature[0]-1,radius[0]/cfg['origin_bound']-1],0.)
    return dict(valid=True,score=float(max(v)+.1*np.linalg.norm(v)),Gram=gram,kappa=curvature,
        max_radius=radius,minimum_relative_area=float(np.min(G['area']/p[:,None])))


def make_kernel(w,cfg,template=None):
    if template is None:return RimTransport(w,cfg)
    # A new kernel has its own metric conversion and caches. The complete
    # original coefficients are retained, and both true rim jets are fixed.
    obj=RimTransport.__new__(RimTransport)
    obj.w=w;obj.n=template.n;obj.maximum=template.maximum;obj.coeff=template.coeff
    obj.taper=template.taper;obj.cache={};obj.old_cache={}
    return obj


def full_core_windows(old,sh,cfg,out,doc,save):
    kept=[];scanned=[];B=1/cfg['tube_radius']
    for number,profile in enumerate(cfg['new_profiles']):
        w=transplant(old,sh,profile,profile['heights'][0]);r=float(np.sqrt(w.g.cut))
        u=TAU*np.arange(cfg['coarse_angles'])/cfg['coarse_angles']
        try:gate=AnnularGate(w,r,u,B,cfg['coarse_radial'])
        except ValueError as exc:
            doc['new_metric_windows'].append(dict(profile=number,error=str(exc)));save();continue
        group=[]
        for H in profile['heights']:
            for h in cfg['spindle_parameters']:
                for psi in cfg['principal_axis_angles']:
                    for twist in cfg['relative_yaws']:
                        read=gate.read(Core(w.g,H,h,psi,twist))
                        row=dict(profile=number,r=r,H=H,h=h,psi=psi,twist=twist,
                            coarse=read['winning']['maximum'],peaks=read['winning']['peaks'],
                            signs=read['winning']['signs'])
                        group.append(row)
        group.sort(key=lambda x:x['coarse']);scanned.extend(group)
        doc['new_metric_windows'].append(dict(profile=number,abc_exact=profile['abc'],
            finite_outer_p_v_acc=[sh.p,sh.v,sh.acc],finite_q_correction=list(w.g.co),
            complete_core_radius=r,remaining_length=gate.L,trials=len(group),
            coarse_passed=sum(x['coarse']<=cfg['gate_tol'] for x in group),best=group[0],
            curvature_root_brackets=gate.boxes,curvature_signs=gate.signs))
        save()
        # Every frozen height receives both marked mirror alignments in addition
        # to the best full-angle poses. No pole-to-rim axis fit is repeated.
        seeds=group[:cfg['held_boundary_count']]
        for H in profile['heights']:
            for psi in (0.,np.pi/2):
                aligned=min([x for x in group if x['H']==H and x['twist']==0. and abs(x['psi']-psi)<1e-12],
                    key=lambda x:abs(x['h']-.95))
                seeds.append(aligned)
        u=TAU*(np.arange(cfg['held_angles'])+.31)/cfg['held_angles']
        held=AnnularGate(w,r,u,B,cfg['held_radial']);seen=set()
        for row in seeds:
            pose=tuple(row[k] for k in ('H','h','psi','twist'))
            if pose in seen:continue
            seen.add(pose);H,h,psi,twist=pose
            read=held.read(Core(w.g,H,h,psi,twist))
            rec=dict(pose=row,full_remaining_ray_test=read);doc['new_held_windows'].append(rec)
            if max(row['coarse'],read['winning']['maximum'])<=cfg['gate_tol']:
                kept.append(dict(row,held=read['winning']['maximum']))
        save()
    if scanned:
        doc['all_new_pose_records']=archive(out,'new-complete-shoulder-and-entire-core-poses',
            data=np.array([[x[k] for k in ('profile','r','H','h','psi','twist','coarse')] for x in scanned]),
            criterion=np.array([[p[0] for p in x['peaks'].values()] for x in scanned]),
            angles=np.array([[p[1] for p in x['peaks'].values()] for x in scanned]),
            criterion_order=np.array(list(scanned[0]['peaks'])))
    save();return kept


def choose_world(old,sh,zold,kept,cfg,out,doc,save,cur,gr):
    template=None;best=None;objects={}
    # Keep the largest exact core where actual complete maps are competitive;
    # this is a new whole-position comparison, not the old two-axis score.
    for number in sorted({x['profile'] for x in kept}):
        group=[x for x in kept if x['profile']==number]
        group.sort(key=lambda x:x['held'])
        seeds=group[:cfg['world_pose_count']]
        near=min(group,key=lambda x:abs(x['h']-.95)+abs(x['psi'])+abs(x['twist']))
        if near not in seeds:seeds.append(near)
        for row in seeds:
            profile=cfg['new_profiles'][number]
            w=transplant(old,sh,profile,row['H']);parent=Field(w,cfg,None)
            # Recompute the trace transform for each metric: finite roundoff in
            # its endpoint Hermite coefficients is not silently identified.
            token=(number,row['H'])
            if number not in objects:
                template=RimTransport(w,cfg)
                objects[number]=template
                doc.setdefault('new_transport_records',[]).append(dict(profile=number,
                    record=archive(out,'full-shoulder-new-core-transport-'+str(number),
                        coeff=template.coeff,sample_angles=template.n,max_mode=template.maximum)))
                save()
            kernel=make_kernel(w,cfg,objects[number])
            core=Core(w.g,row['H'],row['h'],row['psi'],row['twist'])
            for ratio in cfg['width_fractions']:
                width=ratio*(1-row['r'])
                for lower,scale in cfg['rim_tunings']:
                    f=HardCoreAnnulus(parent,zold,kernel,core,row['r'],width,int(lower),scale,cfg)
                    a=measure_seed(f,cfg,cur,gr)
                    rec=dict(pose=row,width=width,lower=int(lower),scale=scale,actual=a)
                    doc['new_world_seeds'].append(rec)
                    if a['valid'] and (best is None or a['score']<best[0]):
                        best=(a['score'],rec,f)
            save()
    return best


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,scalar,out=map(Path,sys.argv[2:7]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status='entered',old_shoulder_PDE=0,old_radius_screen=0,old_axis_fits=0,
        old_cartesian_LP=0,old_core_pose_tests=0,new_metric_windows=[],new_held_windows=[],
        new_world_seeds=[],physical_steps=[],exact_core_six_comparison=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        pin=cfg['true_scalar_summary'];f=scalar/pin['name']
        if f.stat().st_size!=pin['bytes'] or sha(f)!=pin['sha256']:raise ValueError('True scalar proof changed')
        scalar_record=json.loads(f.read_bytes())
        if not scalar_record['exact_smooth_early_cut_clock_excluded']:raise ValueError('The old early cut was not retired')
        doc['true_scalar_port']=scalar_record['ports']['complete']
        doc['target_metric_definition']=cfg['target_metric_definition']
        wold,oldfield,zold,cur,gr=restore(cfg,shoulder,old,released,doc)
        sh=CutShoulder(SourceBank(cfg,shoulder),.24,cfg['input_highest_original_mode'])
        if abs(sh.s[-1]-.24)>1e-14:raise ValueError('The complete actual shoulder was not retained')
        doc['complete_actual_shoulder']=sh.input
        doc['old_seed_use']='Only the prior actual Cartesian map and free coefficients seed a new metric, new physical outer cut and new pole height. No old metric or axis certificate is inherited.'
        save()
        kept=full_core_windows(wold,sh,cfg,out,doc,save)
        print('LONG_SHOULDER_CORE_WINDOWS',json.dumps(plain(doc['new_metric_windows']),allow_nan=False),flush=True)
        if not kept:
            doc['status']='no_full_exact_core_pose_passed_the_new_remaining_ray_tests';save();return
        choice=choose_world(wold,sh,zold,kept,cfg,out,doc,save,cur,gr)
        if choice is None:
            doc['status']='new_full_core_seeds_had_no_regular_sampled_cartesian_map';save();return
        _,rec,field=choice;doc['selected_complete_position']=rec
        ac=rec['actual'];cur=cur+[(ac['kappa'][1],ac['kappa'][2])]
        gr=gr+[(ac['Gram'][1],ac['Gram'][2])]
        # Pin the exact numerical input before the first new annulus direction.
        g=field.g
        doc['selected_input']=archive(out,'new-complete-shoulder-core-and-fixed-metric',
            target_p_v_acc=np.array([sh.p,sh.v,sh.acc]),abc=np.array([g.a,g.b,g.cut]),
            q_correction=g.co,H=field.height,old_free_control=zold,
            core=np.array([field.r0,field.core.h,field.core.psi,field.core.turn]),
            original_cut=np.array([sh.s[-1],sh.i]))
        save()
        solve(field,cfg,out,doc,save,cur,gr)
        doc['status']='new_full_shoulder_exact_core_and_complete_outer_map_measured'
    finally:
        save()
        print('LONG_SHOULDER_COMPLETE',json.dumps(plain({k:v for k,v in doc.items()
            if k not in ('new_world_seeds','new_held_windows')}),allow_nan=False),flush=True)


if __name__=='__main__':main()
