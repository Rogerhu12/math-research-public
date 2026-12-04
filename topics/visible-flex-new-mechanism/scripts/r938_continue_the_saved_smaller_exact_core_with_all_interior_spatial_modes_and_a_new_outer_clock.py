"""Use an already measured small-core seed, release every interior Fourier mode, and search new outer clocks and actual shapes."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import World,Shoulder,plain,sha,archive
from r938_enclose_the_original_short_polar_clock_and_restore_full_mirrored_cut_rows_of_the_same_shoulder import SourceBank
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import Field,TAU,norm
from r938_use_an_exact_noncircular_core_and_read_all_remaining_registered_meridian_frames import Core
from r938_insert_the_actual_spherical_core_and_change_a_resolved_band_of_the_true_rim_transport import RimTransport,HardCoreAnnulus
from r938_connect_the_complete_smooth_shoulder_to_an_entire_noncircular_core_on_a_new_fixed_polar_metric import transplant
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import Layout,reports,positive_spectra
from r938_vary_the_outer_rotational_clock_without_changing_a_fixed_world_image_and_bound_six_spatial_trial_jets import OuterClock,ClockedField,choose_radial_clock,direction


class CompleteAngularAnnulus(HardCoreAnnulus):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        cfg=args[-1];self.m=cfg['all_angular_modes'];self.nm=1+2*self.m
        self.n=3*self.nr*self.nm
    def factors(self,r,u):
        q,qx,_=self.g.jet(r*r);rd=[np.zeros((len(r),self.nr)) for _ in range(3)]
        mask=r>self.r0
        for j in range(3):rd[j][mask]=self.sp(r[mask],nu=j)[:,3:-3]
        R=[rd[0],-q[:,None]*rd[1],q[:,None]**2*rd[2]+(2*r*q*qx)[:,None]*rd[1]]
        k=np.r_[0,np.repeat(np.arange(1,self.m+1),2)]
        phase=np.r_[1.,np.tile([1.,-1j],self.m)]
        wave=phase[:,None]*np.exp(1j*k[:,None]*u)
        A=[((1j*k[:,None])**j*wave).real for j in range(3)]
        return R,[A,A,A]


def verify(folder,records):
    for item in records:
        f=folder/item['name']
        if f.stat().st_size!=item['bytes'] or sha(f)!=item['sha256']:
            raise ValueError('A paid input changed: '+str(f))


def restore_seed(cfg,shoulder,old,released,previous,doc):
    verify(previous,cfg['previous_complete_files'])
    verify(old,[cfg['old_raw_seed']]);verify(released,[cfg['old_free_seed']])
    report=json.loads((previous/'summary.json').read_bytes())
    seeds=[x for x in report['new_world_seeds'] if x['pose']['profile']==cfg['take_profile'] and x['actual']['valid']]
    if not seeds:raise ValueError('No already measured small-core seed was saved')
    rec=min(seeds,key=lambda x:x['actual']['score']);doc['paid_seed_selected_without_rescanning']=rec
    bank=SourceBank(cfg,shoulder);sh=Shoulder.__new__(Shoulder)
    for key,value in dict(s=bank.s,clock=bank.clock,cf=bank.cf,six=bank.six,labels=bank.labels,
        n=bank.n,wa=bank.wa,angle_cache={}).items():setattr(sh,key,value)
    sh.p,sh.v,sh.acc,sh.qneg=sh.clock[-1];sh.i=len(sh.s)-1
    if abs(sh.s[-1]-.24)>1e-14:raise ValueError('Wrong full shoulder cut')
    class Quartic:
        def data(_,s):
            R=sh.wa.R
            return R*(1+(s/R)**4/64),(s/R)**3/16,3*s*s/(16*R**3),0.
    sh.germ=Quartic();sh.input=report['complete_actual_shoulder']
    wold=World.__new__(World)
    with np.load(old/cfg['old_raw_seed']['name'],allow_pickle=False) as data:
        wold.r=data['r_knots'];wold.u=data['u_knots'];wold.nworld=len(wold.u)
        wold.raw=BPoly(data['raw_bernstein'],wold.r)
        wold.width=float(data['clamp_width']);wold.height=float(data['pole_height'])
    wold.hw=BPoly.from_derivatives([1-wold.width,1.],[[np.zeros(3)]*3,list(np.eye(3))])
    profile=cfg['new_profiles'][cfg['take_profile']];pose=rec['pose']
    w=transplant(wold,sh,profile,pose['H']);parent=Field(w,cfg,None)
    with np.load(released/cfg['old_free_seed']['name'],allow_pickle=False) as data:zold=data['control']
    kernel=RimTransport.__new__(RimTransport);kernel.w=w
    with np.load(previous/cfg['saved_transport'],allow_pickle=False) as data:
        kernel.coeff=data['coeff'];kernel.n=int(data['sample_angles']);kernel.maximum=int(data['max_mode'])
    kernel.cache={};kernel.old_cache={}
    kernel.taper=BPoly.from_derivatives([0.,w.width],[[1.,0.,0.],[0.,0.,0.]])
    core=Core(w.g,pose['H'],pose['h'],pose['psi'],pose['twist'])
    field=CompleteAngularAnnulus(parent,zold,kernel,core,pose['r'],rec['width'],rec['lower'],rec['scale'],cfg)
    doc['restoration_scope']='The old raw Bernstein world coefficients, old accepted position controls and saved small-core trace transport are decoded directly. No old spectral fit, native shoulder PDE, core window scan, axis solve, annulus LP or trace FFT is performed.'
    return field,report


def saved_hot(folder,name):
    with np.load(folder/name,allow_pickle=False) as f:
        r,u=f['r'],f['u'];K=np.max(abs(f['principal']),axis=-1)
        E=np.max(abs(np.linalg.eigvalsh(f['gram'])-1),axis=-1)
        ans=[]
        for v in (K,E):
            i,j=np.unravel_index(np.argmax(v),v.shape);ans.append((float(r[i]),float(u[j])))
        return ans


def layouts(field,cfg,hot):
    result=[]
    for j,(nr,nu) in enumerate(cfg['new_shape_layouts']):
        r=np.unique(np.clip(np.r_[np.linspace(.002,field.r0,7),np.linspace(field.r0,1,nr),
            field.r0+.03*field.width,field.r0+.5*field.width,field.r0+field.width,
            field.g.radial_breaks,np.ravel([[x[0]+a for a in (-.003,0.,.003)] for x in hot]),
            .997,.9994,.9999],.0001,1.))
        u=TAU*(np.arange(nu)+(.173,.571)[j])/nu
        for angle in [0.,np.pi/2,np.pi,3*np.pi/2,*[x[1] for x in hot]]:
            u=np.r_[u,np.mod(angle+np.array([-.0081,-.0027,0.,.0027,.0081]),TAU)]
        result.append(Layout(field,r,np.unique(u),cfg))
    return result


def trust_layout(field,cfg):
    nr,nu=cfg['new_trust_layout']
    r=np.unique(np.clip(np.r_[np.linspace(field.r0,1,nr),field.sp.x if hasattr(field,'sp') else [],
        field.r0+field.width,.997,.9995],field.r0,1.))
    u=TAU*(np.arange(nu)+.337)/nu
    return Layout(field,r,u,cfg)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,previous,out=map(Path,sys.argv[2:7]);out.mkdir(exist_ok=True)
    started=time.perf_counter_ns()
    doc=dict(status='entered',old_shoulder_PDE=0,old_axis_fit=0,old_complete_core_pose_tests=0,
        old_annulus_programs=0,old_trace_FFT=0,new_shape_steps=[],new_clock_stages=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-started
        f=out/'summary.tmp';f.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    def freeze(label,z,clock):
        return archive(out,label,position_control=z,clock_control=clock.control,
            clock_knots=clock.sp.t,base_abc=np.array([clock.a,clock.b,clock.cut]),base_co=clock.co)
    save()
    try:
        position,paid=restore_seed(cfg,shoulder,old,released,previous,doc)
        clock=OuterClock(position.g,cfg['clock_interior_knots'],cfg['clock_coefficient_bound'],cfg['clock_quadrature'])
        field=ClockedField(position,clock);z=np.zeros(field.n)
        doc['controls']=dict(position=field.n,clock=clock.n,all_interior_angular_modes=True)
        doc['before']=reports(field,z,cfg,out,'small-core-before-any-new-shape-or-clock')
        hot=saved_hot(previous,cfg['old_peak_layout'])
        for item in doc['before']['independent']:hot+=saved_hot(out,item['world']['name'])
        doc['actual_new_seed_and_parent_peak_sites']=hot
        u=TAU*np.arange(cfg['boundary_chord_angles'])/cfg['boundary_chord_angles']
        inside=position.core.physical(np.array([position.r0]),u)[0,0]
        outside=field.sh.left(u)[0,0]
        chord=float(np.max(norm(outside-inside)));doc['fixed_boundary_chord_lower']=chord
        work=layouts(field,cfg,hot)
        first=choose_radial_clock(field,z,work,cfg,chord)
        first['index']=0;doc['new_clock_stages'].append(first)
        first['state']=freeze('target-clock-before-the-first-new-shape-step',z,clock);save()
        # An actual check of the chain rule at unchanged physical points.
        r=np.unique(np.r_[np.linspace(.01,1,43),field.r0])
        a=TAU*(np.arange(71)+.317)/71
        X=position.jets(r,a,z);Y=field.jets(r,a,z)
        G0=positive_spectra(X,position.g.geometry(r)[0]);G1=positive_spectra(Y,clock.geometry(r)[0])
        doc['clock_only_same_world_check']=dict(position=float(np.max(norm(X[0]-Y[0]))),
            principal_curvatures=float(np.max(abs(G0['k']-G1['k']))),
            unit_normals=float(np.max(norm(G0['N']-G1['N']))))
        if max(doc['clock_only_same_world_check'].values())>2e-8:
            raise ValueError('Changing the target clock changed the measured physical surface')
        work=layouts(field,cfg,hot);trust=trust_layout(field,cfg);save()
        for j in range(cfg['new_shape_steps']):
            local=dict(cfg)
            local['six_physical_trust']=(np.asarray(cfg['six_physical_trust'])*(.7**doc.get('consecutive_rejections',0))).tolist()
            dz,rec=direction(work,trust,z,local);rec.update(index=j,trials=[])
            doc['new_shape_steps'].append(rec)
            if dz is None:
                doc['consecutive_rejections']=doc.get('consecutive_rejections',0)+1;save();continue
            rec['paid_direction']=archive(out,'new-all-angle-direction-'+str(j),direction=dz,
                position_control=z,clock_control=clock.control)
            save()
            best=(rec['before'],z,0.,None)
            for amount in cfg['new_shape_fractions']:
                try:
                    vals=[a.assess(z+amount*dz) for a in work]
                    merit=max(x[0] for x in vals)
                    row=dict(amount=amount,score=merit,regular=True,measurements=[x[1] for x in vals])
                    if merit<best[0]-1e-9:best=(merit,z+amount*dz,amount,[x[1] for x in vals])
                except (ValueError,np.linalg.LinAlgError) as exc:
                    row=dict(amount=amount,regular=False,error=str(exc))
                rec['trials'].append(row);save()
            merit,z,amount,peaks=best
            rec.update(after=merit,selected=amount,working_peaks=peaks)
            doc['consecutive_rejections']=0 if amount else doc.get('consecutive_rejections',0)+1
            rec['state']=freeze('new-all-angle-shape-and-target-'+str(j),z,clock);save()
            if amount:
                row=choose_radial_clock(field,z,work,cfg,chord)
                row['index']=len(doc['new_clock_stages']);doc['new_clock_stages'].append(row)
                row['state']=freeze('new-outer-clock-after-shape-'+str(j),z,clock);save()
                work=layouts(field,cfg,hot);trust=trust_layout(field,cfg)
        doc['final_state']=freeze('selected-small-core-whole-map-and-its-new-target-clock',z,clock)
        doc['after']=reports(field,z,cfg,out,'small-core-final-new-target-and-whole-map')
        r=np.unique(np.r_[np.linspace(.0003,field.r0,43),field.r0])
        doc['actual_core_six_difference']=[]
        for offset in (0.,.413):
            u=TAU*(np.arange(159)+offset)/159
            doc['actual_core_six_difference'].append(np.max(norm(field.jets(r,u,z)-position.core.physical(r,u)),axis=(1,2)))
        doc['final_target_domain']=clock.domain()
        doc['final_target_intrinsic_read']=clock.finite_intrinsic_read(1/cfg['tube_radius'],field.r0,chord)
        doc['target_search_scope']='Different saved radial clocks are different target metrics. No decrease across target changes is called fixed-metric refinement. All final reports refer to the one selected clock and the same actual complete X. A later qualifying metric must be frozen before actual refinement.'
        doc['status']='new_small_core_whole_position_and_selected_outer_clock_measured'
    finally:
        save()
        clean={k:v for k,v in doc.items() if k not in ('new_shape_steps','new_clock_stages')}
        print('SMALL_CORE_CLOCK_RESULT',json.dumps(plain(clean),allow_nan=False),flush=True)
        for row in doc['new_clock_stages']:
            print('SMALL_CORE_CLOCK_STAGE',json.dumps(plain(row),allow_nan=False),flush=True)
        for row in doc['new_shape_steps']:
            print('SMALL_CORE_SHAPE_STEP',json.dumps(plain(row),allow_nan=False),flush=True)


if __name__=='__main__':main()
