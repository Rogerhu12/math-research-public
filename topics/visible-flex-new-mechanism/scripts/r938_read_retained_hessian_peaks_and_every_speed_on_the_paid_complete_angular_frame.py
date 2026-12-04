"""New historical-peak reads of the retained physical H2 world and all-speed angular Gram tests."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from r938_intersect_all_material_angle_gram_intervals_for_one_free_meridian_speed import whole_angle_read,norm
from r938_project_full_registered_tangent_frames_into_complete_clamped_cartesian_positions import RitzProfile,RitzField
from r938_construct_new_normal_moment_sources_and_a_positive_gauss_chart_on_the_whole_small_core_world import RetainedPosition
from r938_build_complete_cartesian_poisson_fields_between_both_rims_of_a_fixed_reciprocal_metric import FixedReciprocalClock,FrozenLapseField,PoseField
from r938_continue_the_saved_smaller_exact_core_with_all_interior_spatial_modes_and_a_new_outer_clock import restore_seed
from r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric import arrays,verify,plain
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import positive_spectra
from r938_carry_the_first_short_turn_and_vary_the_complete_longitude_by_period_preserving_angular_functions import Shear

TAU=2*np.pi
def archive(out,name,**data):
    path=out/(name+'.npz');np.savez_compressed(path,**data)
    with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=sha)

def frame_read(data,cfg):
    A,C,rows,quality=whole_angle_read(data,cfg['ratio_bisections'])
    y,u=data['y'],data['u'];speed=norm(data['N_u'])
    i,j=np.unravel_index(np.argmax(speed),speed.shape)
    angular=dict(norm=float(speed[i,j]),y=float(y[i]),u=float(u[j]),
        radial_index=int(i),angle_index=int(j),
        Ny_dot_e=float(np.sum(data['N_y'][i,j]*data['e'][i,j])))
    for k,row in enumerate(rows):
        row.update(y=float(y[k]),u=float(u[row['worst_angle_index']]))
    if 'Uu' in data:
        quality['angular_period_max']=TAU*float(np.max(norm(np.mean(data['Uu'],axis=1))))
    worst=sorted(rows,key=lambda d:d['infimum_lower'],reverse=True)
    return A,C,rows,dict(rows=len(y),angles=len(u),maximum_angular_normal=angular,
        passing_one_ppm_rows=sum(r['one_ppm_feasible'] for r in rows),
        worst_rows=worst[:10],quality=quality)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',historical_reads=[],historical_ball_reads=[],refined_frame_reads=[],
        old_PDE=0,old_LP=0,old_frame_projection_FFT=0,old_radial_Ritz_solve=0,old_amplitude_trials=0,
        new_metric_choices=0,new_actual_shape_choices=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        for folder,key in [('selected','selected_state'),('hessian','hessian_position'),('hessian','hessian_world'),
                           ('framebase','frame_definition'),('periodic','hessian_frame'),('periodic','paid_material_frame')]:
            verify(tmp/folder/cfg[key]['name'],cfg[key])
        original,metadata=restore_seed(cfg,tmp/'shoulder',tmp/'previous',tmp/'newreleased',tmp/'fullcore',doc)
        state=arrays(tmp/'selected'/cfg['selected_state']['name'])
        world=arrays(tmp/'hessian'/cfg['hessian_world']['name'])
        if str(world['fixed_target_sha256'])!=cfg['selected_state']['sha256']:raise ValueError('Different target')
        if str(world['profile_sha256'])!=cfg['hessian_position']['sha256']:raise ValueError('Different whole H2 position')
        if not np.array_equal(world['source_position_control'],state['position_control']):raise ValueError('Different physical source')
        g=FixedReciprocalClock(metadata['new_metric_windows'][cfg['take_profile']],state,cfg)
        parent=FrozenLapseField(original,g)
        posed=PoseField(parent,world['source_position_control'],world['O'],float(world['material_phase']),world['pole'],cfg)
        field=RitzField(RetainedPosition(posed,[]),RitzProfile.load(tmp/'hessian'/cfg['hessian_position']['name']),cfg)
        ones=np.ones(field.n);probe_r=[];probe_u=[];probe_X=[];probe_I=[];probe_k=[]
        for index,site in enumerate(cfg['historical_sites']):
            r0,u0=site['r'],site['u'];dr=np.asarray(cfg['new_radial_offsets']);du=np.asarray(cfg['new_angular_offsets'])
            rr=np.unique(np.clip(r0+dr,max(field.r0,1e-4),1.));uu=np.mod(u0+du,TAU)
            X=field.jets(rr,uu,ones);P=g.geometry(rr)[0];G=positive_spectra(X,P)
            metric=np.max(abs(G['eig']-1),axis=-1);K=np.max(abs(G['k']),axis=-1)
            i,j=np.unravel_index(np.argmax(K),K.shape);a,b=np.unravel_index(np.argmax(metric),metric.shape)
            ir=int(np.argmin(abs(rr-r0)));iu=int(np.argmin(abs(np.remainder(uu-u0+np.pi,TAU)-np.pi)))
            row=dict(index=index,source=site,points=len(rr)*len(uu),
                at_historical_label=dict(metric=float(metric[ir,iu]),principal=G['k'][ir,iu],
                    relative_area=float(G['area'][ir,iu]/P[ir]),radius=float(norm(X[0,ir,iu]))),
                neighborhood_curvature=dict(norm=float(K[i,j]),r=float(rr[i]),u=float(uu[j])),
                neighborhood_metric=dict(error=float(metric[a,b]),r=float(rr[a]),u=float(uu[b])))
            doc['historical_reads'].append(row)
            probe_r.append(np.repeat(rr,len(uu)));probe_u.append(np.tile(uu,len(rr)))
            probe_X.append(X.reshape(6,-1,3));probe_I.append(G['I'].reshape(-1,2,2));probe_k.append(G['k'].reshape(-1,2))
            save()
        doc['historical_full_jets']=archive(out,'retained-hessian-world-at-previously-known-peaks',
            r=np.concatenate(probe_r),u=np.concatenate(probe_u),six_physical_jets=np.concatenate(probe_X,axis=1),
            gram=np.concatenate(probe_I),principal=np.concatenate(probe_k),
            position_sha256=np.array(cfg['hessian_position']['sha256']),metric_sha256=np.array(cfg['selected_state']['sha256']))
        arc1=float(g.arclength(np.array([1.]))[0]);shoulder=float(field.sh.s[-1])
        for pair in cfg['historical_ball_pairs']:
            sa,ua,sb,ub=pair['labels']
            r=np.array([brentq(lambda r:shoulder+arc1-float(g.arclength(np.array([r]))[0])-s,
                field.r0,1.,xtol=5e-15) for s in (sa,sb)])
            X=field.jets(r,np.array([ua,ub]),ones);G=positive_spectra(X,g.geometry(r)[0])
            a,b=X[0,0,0],X[0,1,1];na,nb=G['N'][0,0],G['N'][1,1];d=b-a;l2=float(d@d)
            if l2<=0:raise ValueError('Historical distinct points coincided')
            ratios=[float(2*cfg['tube_radius']*abs(d@n)/l2) for n in (na,nb)]
            doc['historical_ball_reads'].append(dict(source=pair,r=r,ratios=ratios,
                reach_upper_from_pair=cfg['tube_radius']/max(ratios)))
            save()
        data=arrays(tmp/'periodic'/cfg['paid_material_frame']['name'])
        if data['y'].ndim!=1 or data['u'].ndim!=1:raise ValueError('The paid complete frame has other labels')
        if np.max(abs(np.diff(data['u'])-TAU/len(data['u'])))>1e-12:raise ValueError('The paid angles are not uniform')
        A,C,rows,summary=frame_read(data,cfg)
        doc['paid_full_frame_new_gram_read']=summary
        doc['paid_full_frame_gram_functions']=archive(out,'complete-free-speed-gram-functions',**data,A_primitive=A,C_primitive=C,
            finite_lower=np.array([r['infimum_lower'] for r in rows]),finite_upper=np.array([r['infimum_upper'] for r in rows]),
            chosen_ratio=np.array([r['chosen_ratio'] for r in rows]))
        (out/'all-finite-radial-ratio-intervals.json').write_text(json.dumps(plain(rows),allow_nan=False)+'\n')
        chosen=list(dict.fromkeys([r['radial_index'] for r in summary['worst_rows'][:cfg['new_refined_worst_stations']]]
               +[summary['maximum_angular_normal']['radial_index']]))
        yy=data['y'][chosen];doc['new_refined_y']=yy
        frame=Shear.load(tmp/'framebase'/cfg['frame_definition']['name'],tmp/'periodic'/cfg['hessian_frame']['name'])
        for count,offset in cfg['new_angle_levels']:
            u=TAU*(np.arange(count)+offset)/count
            full=frame.evaluate(yy[:,None],u[None,:]);fresh=dict(y=yy,u=u,**full)
            A,C,rows,read=frame_read(fresh,cfg)
            read['offset']=offset;read['all_rows']=rows
            read['complete_functions']=archive(out,'free-speed-gram-at-new-angles-'+str(count),**fresh,A_primitive=A,C_primitive=C)
            doc['refined_frame_reads'].append(read);save()
        doc['fixed_physical_world']=cfg['hessian_position'];doc['fixed_frame_template']=cfg['hessian_frame']
        doc['status']='complete_new_historical_physical_reads_and_all_speed_angle_tests'
        doc['scope']='The retained whole H2 field is evaluated at old known peak labels that were not in its own finite guards, and at new neighborhoods. '
        doc['scope']+='The paid full N/e/T samples are transformed into new A/C functions, then every meridian ratio is tested at all those angle nodes. '
        doc['scope']+='No old fitting, spectrum, optimization or amplitude is replayed. New angle nodes read the same stored full field definition. '
        doc['scope']+='Neither finite minima, principal maxima nor ordered normal pairs certify global reach or a completed family.'
    finally:
        save();public={k:v for k,v in doc.items() if k not in ('historical_reads','historical_ball_reads')}
        print('FREE_SPEED_AND_HISTORICAL_RESULT',json.dumps(plain(public),allow_nan=False),flush=True)
        for row in doc['historical_reads']:print('NEW_RETAINED_HISTORICAL_PEAK',json.dumps(plain(row),allow_nan=False),flush=True)
        for row in doc['historical_ball_reads']:print('NEW_RETAINED_HISTORICAL_BALL',json.dumps(plain(row),allow_nan=False),flush=True)
if __name__=='__main__':main()
