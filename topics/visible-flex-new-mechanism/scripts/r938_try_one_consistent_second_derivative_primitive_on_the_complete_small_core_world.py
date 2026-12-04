"""Try new complete positions from the single exact primitive of the paid normal-stage second derivatives."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from r938_integrate_paid_nodal_second_derivatives_into_one_exact_clamped_cartesian_primitive import (
    primitive_from_paid,PrimitiveField,collapse,raw_profile)
from r938_construct_new_normal_moment_sources_and_a_positive_gauss_chart_on_the_whole_small_core_world import restore_paid_force
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import FixedReciprocalClock,FrozenLapseField
from r938_move_the_complete_small_core_image_with_two_hard_rim_cartesian_forcing import working,final_report
from r938_continue_the_saved_smaller_exact_core_with_all_interior_spatial_modes_and_a_new_outer_clock import restore_seed
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import arrays,verify,plain
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU,norm,archive

def guards(readings):
    rows=[x[1] for x in readings]
    def peak(*keys):return max(row[key]['excess'] for row in rows for key in keys)
    return np.array([peak('metric_upper','metric_lower'),peak('positive_curvature','negative_curvature'),
        peak('normal_balls'),peak('enclosing_radius')])

class AllSpanProbe:
    def __init__(self,field,cfg):
        p=field.breaks;fractions=np.asarray(cfg['primitive_span_fractions'])
        self.r=np.unique(np.r_[np.linspace(.00012,field.r0,13),
            (p[:-1,None]+np.diff(p)[:,None]*fractions).ravel(),p,.9999])
        n=cfg['primitive_dense_angles'];self.u=TAU*(np.arange(n)+.307)/n
        self.base=field.base(self.r,self.u);self.delta=raw_profile(field.profile,field.g,self.r,self.u)
        self.P,_,self.targetK=field.g.geometry(self.r)
    def assess(self,amount):
        X=self.base+amount*self.delta;G=positive_spectra(X,self.P)
        if not all(np.all(np.isfinite(G[k])) for k in ('eig','k','area')):raise ValueError('Nonfinite full-span geometry')
        e=np.max(abs(G['eig']-1),axis=-1);k=np.max(abs(G['k']),axis=-1)
        gauss=abs(np.prod(G['k'],axis=-1)-self.targetK[:,None]);radius=norm(X[0])
        def record(a):
            i,j=np.unravel_index(np.argmax(a),a.shape)
            return dict(value=float(a[i,j]),r=float(self.r[i]),u=float(self.u[j]))
        rec=dict(relative_Gram=record(e),curvature=record(k),Gauss_discrepancy=record(gauss),
            enclosing_radius=record(radius),minimum_relative_area=float(np.min(G['area']/self.P[:,None])),
            radial_points=len(self.r),angular_points=len(self.u),
            scope='Every retained radial polynomial span receives all seven specified fractions. These are finite checks of the whole incoming surface; only the new displacement has the separate exact Bernstein derivative bounds.')
        return rec,np.array([float(np.max(e)),float(np.max(k)),float(np.max(radius))])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    shoulder,old,released,core,selected,paid,normal,out=map(Path,sys.argv[2:10]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',new_trials=[],old_PDE=0,old_FFT=0,old_pose_search=0,
        old_source_fit=0,old_LP=0,old_amplitudes=0,new_scalar_target_choices=0,new_primitive_definitions=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        verify(selected/cfg['selected_state']['name'],cfg['selected_state'])
        for f in cfg['paid_force_objects']:verify(paid/f['name'],f)
        verify(normal/cfg['paid_normal_stage']['name'],cfg['paid_normal_stage'])
        original,metadata=restore_seed(cfg,shoulder,old,released,core,doc)
        state=arrays(selected/cfg['selected_state']['name'])
        g=FixedReciprocalClock(metadata['new_metric_windows'][cfg['take_profile']],state,cfg)
        parent=FrozenLapseField(original,g)
        force=arrays(paid/cfg['paid_force_profile']['name']);control=arrays(paid/cfg['paid_force_control']['name'])
        current=restore_paid_force(parent,state['position_control'],force,control,cfg)
        checks=[]
        for f in cfg['paid_force_held']:
            d=arrays(paid/f['name']);ir=np.arange(0,len(d['r']),17);iu=np.arange(0,len(d['u']),19)
            X=current.base(d['r'][ir],d['u'][iu]);G=positive_spectra(X,g.geometry(d['r'][ir])[0])
            check=dict(position=float(np.max(norm(X[0]-d['xyz'][ir[:,None],iu[None,:]]))),
                Gram=float(np.max(abs(G['I']-d['gram'][ir[:,None],iu[None,:]]))),
                principal=float(np.max(abs(G['k']-d['principal'][ir[:,None],iu[None,:]]))))
            checks.append(check)
            if max(check.values())>2e-7:raise ValueError('Direct paid force restoration changed its actual geometry')
        doc.update(restoration_checks=checks,fixed_target=cfg['selected_state'],
            restore_scope='Original complete world plus the paid 472943 force0 and control. The failed 472986 stage0 supplies only nodal second-derivative input to a genuinely different exact primitive. No source dual, old LP or old amplitude is run.')
        saved=arrays(normal/cfg['paid_normal_stage']['name'])
        profiles=[BPoly(x,saved['r']) for x in saved['profiles']]
        groups=[(k,) for k in range(profiles[0].c.shape[-2])]
        bad=collapse(profiles,groups,saved['control'])
        doc['paid_normal_control']=saved['control'];save()
        primitive,record=primitive_from_paid(bad,g,out,'one-exact-clamped-second-derivative-primitive')
        doc.update(primitive=record,new_primitive_definitions=1);save()
        field=PrimitiveField(current,primitive,cfg);work=working(field,cfg);probe=AllSpanProbe(field,cfg)
        zero=np.zeros(1);initial=[L.assess(zero) for L in work]
        before=guards(initial);merit=max(x[0] for x in initial);dense0,denseguard=probe.assess(0.)
        doc.update(initial_working=[x[1] for x in initial],initial_dense=dense0,
            initial_separate_guards=before,initial_merit=merit,
            exact_direction_physical_six=record['exact_physical_six_upper'])
        chosen=(merit,0.,dense0,[x[1] for x in initial]);save()
        for amount in cfg['primitive_amounts']:
            row=dict(amount=amount);doc['new_trials'].append(row);save()
            try:
                readings=[L.assess(np.array([amount])) for L in work]
                dense,dguard=probe.assess(amount);values=guards(readings);value=max(x[0] for x in readings)
                passes=bool(np.all(values<=before+np.asarray(cfg['separate_guard_tolerances']))
                    and np.all(dguard<=denseguard+np.asarray(cfg['primitive_dense_guard_tolerances'])))
                row.update(regular=True,working=[x[1] for x in readings],separate_guards=values,
                    all_span_geometry=dense,full_guards_pass=passes,merit=value,
                    actual_direction_six_upper=abs(amount)*np.asarray(record['exact_physical_six_upper']))
                if passes and value<chosen[0]-cfg['actual_improvement']:
                    chosen=(value,float(amount),dense,[x[1] for x in readings])
            except (ValueError,np.linalg.LinAlgError) as e:row.update(regular=False,error=str(e))
            save()
        value,amount,dense,readings=chosen
        doc.update(selected_amount=amount,selected_merit=value,selected_dense=dense,selected_working=readings,
            selected=archive(out,'selected-exact-primitive-amplitude',amount=np.array(amount),
                parent_force_control=control['control'],fixed_target_sha256=np.array(cfg['selected_state']['sha256']),
                primitive_sha256=np.array(record['object']['sha256'])))
        save()
        if amount:
            doc['final']=final_report(field,np.array([amount]),cfg,out)
        else:
            doc['final_not_recomputed']='Every genuinely new primitive amplitude was rejected. The already-paid unchanged parent final whole grids and ordered pairs are not replayed; the new all-span baseline remains recorded above.'
        if not np.array_equal(g.jcontrol,state['inverse_lapse_control']) or not np.array_equal(g.qcontrol,state['clock_control']):
            raise ValueError('Changed fixed target')
        doc['status']='complete_new_exact_primitive_and_actual_whole_image_trials'
        doc['scope']='The new displacement is one mathematically exact C2 piecewise polynomial with zero two-jets at both ends. It adds to the full paid Cartesian world and retains every original high mode. Exact displacement bounds, floating evaluation views, finite actual complete-surface tests, and any rejected direction are distinguished. No continuous metric, analytic-shoulder transfer, full reach, or completed family is asserted.'
    finally:
        save()
        print('CONSISTENT_PRIMITIVE_RESULT',json.dumps(plain({k:v for k,v in doc.items() if k!='new_trials'}),allow_nan=False),flush=True)
        for row in doc['new_trials']:print('CONSISTENT_PRIMITIVE_TRIAL',json.dumps(plain(row),allow_nan=False),flush=True)

if __name__=='__main__':main()
