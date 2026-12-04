"""Move the accepted wide world with finite conic constraints on both moving ends of its contacts."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction
from pathlib import Path
import numpy as np
import r938_register_the_low_curvature_wide_meridian_image_by_two_free_labels_over_its_full_material_annulus as label
import r938_fit_the_two_true_wide_meridian_collars_in_a_radius_field_with_separate_inward_and_outward_room as physical_fit
import r938_control_the_covariant_acceleration_of_the_wide_annulus_while_moving_both_ends_of_its_normal_ball_pairs as trust
import r938_find_complete_wide_meridians_between_the_two_true_rims_while_avoiding_the_fixed_normal_balls as corridor
import r938_vary_the_two_material_labels_on_the_complete_fixed_obstacle_avoiding_wide_annulus as pullback
import r938_keep_the_complete_world_radius_displacement_inside_every_fixed_rim_ball_support_interval as safe
import r938_lower_bending_with_finite_two_moving_point_normal_ball_constraints_on_the_registered_wide_annulus as minimize_bending
import r938_bound_the_two_finite_moving_normal_ball_centers_of_an_actual_cylindrical_radius_field as rolling
previous,base,space,fit,local=label.previous.previous,label.previous.base,label.previous.space,label.previous.fit,label.local


def measure(grid,c):
    r=label.previous.inspect(grid,c)
    for key in ('world','material'):
        for ball in r[key]['spatial_balls']:
            for side in ('source','target'):
                idx=ball[side]
                if idx<8*grid.n:
                    sign,ix=divmod(idx,grid.n);i,j=divmod(ix,len(grid.u))
                    ball[side+'_label']=dict(x=float(grid.x[i]),u=float(grid.u[j]),reflection=grid.flips[sign].tolist())
                else:ball[side+'_label']=dict(hard_cloud_index=int(idx-8*grid.n))
    return r


def score(row,B):
    m=row['material'];w=row['world'];bad=w['spatial_balls']
    return (2.2*np.log1p(w['kappa']/B)+3.8*B*bad[0]['penetration']+4.0*B*bad[1]['penetration']
            +.65*np.log1p(m['gram'])+.55*np.log1p(m['phase']))


def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['fit'];out=a.out;out.mkdir(exist_ok=True)
    t0=time.perf_counter_ns();doc=dict(status='entered',previous_linear_programs=0,previous_fractions=0,previous_boundary_enclosures=0,
        branches=[],replay=[],new_geometry_solves=0,new_registration_solves=0,new_linear_programs=0,old_material_fits=0,old_material_amplitudes=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0
        f=out/'summary.tmp';f.write_text(json.dumps(base.plain(doc),allow_nan=False)+'\n');f.replace(out/'summary.json')
    def read(group,k):
        record=cfg[group][k];f=a.input/group/record['name']
        if base.ident(f)!=record:raise ValueError('Parent member does not match: '+group+'/'+f.name)
        if f.suffix=='.json':return json.loads(f.read_bytes())
        with np.load(f,allow_pickle=False) as p:return {key:p[key].copy() for key in p.files}
    def write(name,**kw):
        f=out/name;np.savez_compressed(f,**kw);return base.ident(f)
    save()
    try:
        paid=read('selected','summary');sel=read('selected','controls');old=read('chart','summary')
        definition=read('chart','definition');original=read('reference','field');H=read('hard','field')
        if (paid['status']!='complete' or paid['selected_controls']!=cfg['selected']['controls'] or
             [step['selected'] for step in paid['steps']]!=[0.,.5,.24,.24,.24] or not paid['selected_certificate']['passed']
             or paid['source']['definition']!=cfg['chart']['definition'] or old['source']['state']!=cfg['reference']['field']
             or old['source']['radius_input']!=cfg['hard']['field']):raise ValueError('Different curvature or register anchor')
        hard=np.stack((H['hard_left'],H['hard_right_rotated']))
        g=previous.restore(definition,sel,original,hard);g.dyadic_source_deviation=max(old['source']['source_projection_gap'])
        axes=base.ref.RadiusAndAxes(definition['meridians'],g.L,original['physical'][0],definition['source_knots'],
            definition['W'],definition['Q'],definition['gate'],cfg['negative_curvature_blend'],cfg['sign_scale'],*op['reference_quadrature'])
        g.ref=base.Integral(axes);op['pole_height']=old['source']['pole_height']
        prior_file=Path(__file__).resolve().parents[1]/cfg['prior_config']['path'];prior_data=prior_file.read_bytes()
        if hashlib.sha256(prior_data).hexdigest()!=cfg['prior_config']['sha256']:raise ValueError('Different parent control basis')
        former=json.loads(prior_data)['fit'];moved=read('bending','summary');state0=read('bending','controls')
        if (moved['status']!='complete' or len(moved['stages'])!=3 or sum(len(v['trials']) for v in moved['stages'])!=15
            or any(v['accepted']==0 for v in moved['stages']) or moved['source']['accepted']!=cfg['selected']['controls']
            or moved['selected']!=cfg['bending']['controls'] or not moved['selected_domain']['passed']
            or not np.array_equal(state0['t'],g.t) or not np.array_equal(state0['parent'],sel['C'])):
            raise ValueError('Could not identify all three accepted physical bends')
        anchor=space.Surface(g,sel['C'],paid['selected_certificate'],former)
        surface=local.Recentered(anchor,state0['z'],moved['selected_domain'],op);B=5/surface.radius
        doc['source']=dict(accepted_bending=cfg['bending']['controls'],older_anchor=cfg['selected']['controls'],registered_definition=cfg['chart']['definition'],
            reference=cfg['reference']['field'],hard=cfg['hard']['field'],pole_height=op['pole_height'],
            left_shoulder_focal_witness=paid['source']['retained_shoulder_focal'],target_curvature=B,length=surface.L,
            columns=[q.n for q in surface.F],exact_radius=paid['selected_certificate']['physical_ball_radius_exact'])
        protocol=cfg['registration'];baseline=read('local','summary');selected=read('local','controls');step=read('local','direction2')
        z=selected['z'];D=step['direction'];prior=step['parent']
        stage=baseline['stages'][-1];old_amplitudes=[r['amplitude'] for r in stage['trials']]
        if (baseline['status']!='complete' or len(baseline['stages'])!=3 or sum(len(r['trials']) for r in baseline['stages'])!=15
            or not baseline['selected_domain']['passed'] or baseline['selected']!=cfg['local']['controls'] or
            stage['direction']!=cfg['local']['direction2'] or stage['accepted']<=0 or
            not np.array_equal(z,prior+stage['accepted']*D) or z.shape!=(surface.n,) or
            not np.array_equal(selected['anchor'],state0['z']) or not np.array_equal(selected['parent'],sel['C']) or
            not np.array_equal(selected['t'],g.t) or baseline['source']['accepted_bending']!=cfg['bending']['controls']):
            raise ValueError('The archived last direction and selected field do not have a common parent')
        doc['source'].update(selected_localized=cfg['local']['controls'],direction=cfg['local']['direction2'],
            previous_amplitudes=old_amplitudes,old_certificate=baseline['selected_domain'])
        stronger=read('large','summary');last=read('large','controls')
        current_id=[r for r in stronger['trials'] if r['family']=='image_with_slower_labels' and r['amplitude']==.009]
        seed=[r for r in stronger['trials'] if r['family']=='fixed_labels' and r['amplitude']==.7]
        if (stronger['status']!='complete' or len(stronger['trials'])!=28 or stronger['new_linear_programs']!=0 or
            stronger['source']['selected_localized']!=cfg['local']['controls'] or stronger['source']['direction']!=cfg['local']['direction2'] or
            stronger['selected']!=cfg['large']['controls'] or stronger['chosen']!='image_with_slower_labels@0.009' or
            len(seed)!=1 or len(current_id)!=1 or not seed[0]['domain']['passed'] or seed[0]['origin']!='accepted' or
            seed[0]['multipliers']!=[1,0,0] or not last['anchor'].shape==state0['z'].shape):
            raise ValueError('The selected branch or the lower-curvature measured field changed')
        seed=seed[0];candidate_delta=D.copy();other_delta=D.copy()
        for i,sl in enumerate(surface.parts):
            candidate_delta[sl]*=seed['multipliers'][i];other_delta[sl]*=current_id[0]['multipliers'][i]
        if (not np.array_equal(last['z'],z+.009*other_delta) or not np.array_equal(last['anchor'],state0['z']) or
            not np.array_equal(last['parent'],sel['C']) or not np.array_equal(last['t'],g.t)):
            raise ValueError('Could not recover the separately retained three-field branch')
        physical_z=z+.7*candidate_delta;physical=surface
        surface=label.Registration(physical,physical_z,seed['domain'],protocol);z=np.zeros(surface.n)
        # One archived frozen physical image and one archived pair of labels.
        returned=read('labels','summary');wf=read('labels','fixed');reg=read('labels','controls')
        if (returned['status']!='complete' or len(returned['steps'])!=3 or sum(len(st['trials']) for st in returned['steps'])!=21
                or not returned['selected_domain']['passed'] or returned['selected']!=cfg['labels']['controls']
                or returned['source']['fixed_physical_bend']!=cfg['labels']['fixed'] or
                not np.array_equal(wf['z'],physical_z) or not np.array_equal(wf['parent'],sel['C']) or
                not np.array_equal(wf['anchor'],state0['z']) or not np.array_equal(wf['t'],g.t) or
                not np.array_equal(reg['fixed'],physical_z) or not np.array_equal(reg['t'],g.t)):
            raise ValueError('The complete lower-curvature physical image or its new register changed')
        inherited=physical_fit.Image(surface,reg['coordinates'],cfg['image'])
        cut=read('collars','summary');cc=read('collars','controls')
        if (cut['status']!='complete' or cut['chosen']!='two-collars-2' or len(cut['seeds'])!=4 or
            len(cut['steps'])!=3 or sum(len(q['trials']) for q in cut['steps'])!=15 or
            cut['selected']!=cfg['collars']['controls'] or cut['source']['new_labels']!=cfg['labels']['controls'] or
            not np.array_equal(cc['fixed'],physical_z) or not np.array_equal(cc['labels'],reg['coordinates'])
            or not cut['selected_domain']['passed'] or not inherited.certificate(cc['c'])['passed']):
            raise ValueError('Different world collar or material registration')
        trustparent=physical_fit.Image(inherited,cc['c'],cfg['trust'])
        gate=read('trusted','summary');state=read('trusted','controls')
        if (gate['status']!='complete' or gate['selected']!=cfg['trusted']['controls'] or
            gate['source']['collars']!=cfg['collars']['controls'] or gate['new_linear_programs']!=21 or
            [q['accepted'] for q in gate['steps']]!=[1.,1.,1.] or sum(len(q['trials']) for q in gate['steps'])!=12 or
            not np.array_equal(state['parent'],cc['c']) or not np.array_equal(state['fixed'],physical_z)
            or not np.array_equal(state['labels'],reg['coordinates']) or not trustparent.certificate(state['c'])['passed']):
            raise ValueError('The three successful full spatial trust steps or the selected position changed')
        guide=read('paths','summary');picked=read('paths','combined');gentle=read('paths','lowballs');guide0=read('paths','guide0')
        if (guide['status']!='complete' or len(guide['seeds'])!=2 or guide['new_linear_programs']!=14 or
                guide['source']['accepted_trust']!=cfg['trusted']['controls'] or guide['selected']!=cfg['paths']['combined'] or
                guide['branches']['balls']['file']!=cfg['paths']['lowballs'] or guide['seeds'][0]['archive']!=cfg['paths']['guide0'] or
                sum(len(q['trials']) for q in guide['steps'])!=8 or guide['branches']['balls']['name']!='complete-meridians-0@1' or
                not np.array_equal(gentle['c'],guide0['c']) or not np.array_equal(picked['parent'],state['c']) or
                not np.array_equal(picked['original_collars'],cc['c']) or not np.array_equal(picked['labels'],reg['coordinates'])):
            raise ValueError('The two full meridian positions have different parentage')
        settings=cfg['corridor'];new=cfg['reregister'];old_register=surface
        opts=dict(protocol,**new)
        for key in ('latitude_windows','azimuth_windows'):
            opts[key]=protocol[key]+new['additional_'+key]
        register=label.Registration(physical,physical_z,seed['domain'],opts)
        init=np.zeros(register.n)
        for j in (1,2):
            old_slice=old_register.parts[j];beg=register.parts[j].start
            init[beg:beg+old_slice.stop-old_slice.start]=reg['coordinates'][old_slice]
        certificate=register.domain(init,opts)
        if not certificate['passed']:raise ValueError('Beginning material labels lack a positive all-domain certificate')
        ext=dict(op,physical_stations=sorted(set(op['physical_stations']+cfg['image']['extra_probe_stations']+settings['extra_x'])),
            physical_angles=sorted(set(op['physical_angles']+cfg['image']['extra_probe_angles']+settings['extra_phi'])))
        doc['source'].update(fixed_layers=[cfg['collars']['controls'],cfg['trusted']['controls']],parent_summary=cfg['paths']['summary'],
            material_parent=cfg['labels']['controls'],previous_label_columns=old_register.n,new_label_columns=register.n,
            per_coordinate=[register.F[1].n,register.F[2].n],repeated_path_programs=0,repeated_trust_masters=0,
            repeated_geometry_amplitudes=0,reference_field=cfg['reference']['field']);save()
        report=read('registration_return','summary');rr=read('registration_return','labels')
        bname=cfg['shape_step']['branch'];branch=next(q for q in report['branches'] if q['name']==bname)
        if (report['status']!='complete' or branch['selected']!=cfg['registration_return']['labels'] or
                not branch['selected_domain']['passed'] or not np.array_equal(rr['t'],g.t)
                or not np.array_equal(rr['old_labels'],reg['coordinates']) or report['source']['parent_summary']!=cfg['paths']['summary']):
            raise ValueError('Different world or cumulative material register')
        control=gentle['c'] if bname=='low-balls' else picked['c']
        if not np.array_equal(rr['physical'],control):raise ValueError('The selected registration belongs to a different world')
        raw=pullback.Pullback(register,init,[(cfg['image'],cc['c']),(cfg['trust'],state['c']),(settings,control)])
        o=cfg['shape_step'];s=physical_fit.Image(raw,rr['coordinates'],o);z=np.zeros(s.n)
        doc.update(source=dict(doc['source'],registration=cfg['registration_return']['labels'],branch=bname,
             stored_world=branch['physical_parent'],old_world_calculations=0,old_label_solves=0,old_label_amplitudes=0),
             steps=[],held=[],old_discrete_path_programs=0,old_spatial_trust_programs=0);save()
        window_report=read('window_return','summary');last_window=read('window_return','selected')
        if (window_report['status']!='complete' or window_report['new_linear_programs']!=12 or
                [v['accepted'] for v in window_report['steps']]!=[1.,1.] or
                window_report['selected']!=cfg['window_return']['selected'] or
                not window_report['selected_domain']['passed'] or
                window_report['source']['registration']!=cfg['registration_return']['labels'] or
                not np.array_equal(last_window['fixed_world'],control) or
                not np.array_equal(last_window['labels'],rr['coordinates']) or
                not np.array_equal(last_window['parent_trust'],state['c'])):
            raise ValueError('Different full-step physical parent or material register')
        z=last_window['c'].copy()
        if z.shape!=(s.n,) or not s.certificate(z)['passed']:raise ArithmeticError('Different inherited world basis')
        doc['source']['window_control']=cfg['window_return']['selected']
        for i in range(2):
            obj=read('window_return','held'+str(i));ref=window_report['held'][i]['file']
            if ref!=cfg['window_return']['held'+str(i)]:raise ValueError('Different complete incoming world and material grid')
            diff=[np.max(np.linalg.norm(s.fields(obj['x'],obj['u'],z,w)[0]-obj[n],axis=-1),axis=(1,2)) for n,w in [('material',False),('world',True)]]
            doc['replay'].append(dict(parent=ref,material_and_world_six=diff));save()
            if np.max(diff)>1e-8:raise ValueError('The zero new radius field changes the archived six jets')
        starts=[q['independent_pair']['world']['peak'] for q in window_report['held']]
        starts.extend(o['extra_peak_starts'])
        # A nearby maximum found on more than one held chart enters once.
        separate=[]
        for at in starts:
            if all(np.linalg.norm(np.array(at)-xy)>o['merge_peaks'] for xy in separate):separate.append(np.array(at))
        local_peaks=safe.peak_points(s,z,separate,o)
        doc['initial_new_peak_reads']=local_peaks;save()
        more_x=o['window_x']+[q['location'][0] for q in local_peaks]
        more_u=o['window_u']+[q['location'][1] for q in local_peaks]
        ext=dict(ext,physical_stations=sorted(set(ext['physical_stations']+more_x)),physical_angles=sorted(set(ext['physical_angles']+more_u)))
        grids=[fit.Layout(s,axes,hard,ext,*o[k],shift) for k,shift in [('work',.227),('guard',.367)]]
        trainopts=dict(op,physical_stations=sorted(set(o['train_x']+more_x)),physical_angles=sorted(set(o['train_u']+more_u)))
        work=fit.Layout(s,axes,hard,trainopts,*o['train_size'],.439)
        def both(v):
            ans=[]
            for w in grids:
                q=measure(w,v);q['hard_sources']=corridor.hard_contacts(w,v)
                ans.append(q)
            return ans
        def val(rows,peaks):
            physical=[q['world'] for q in rows]
            return np.asarray([max(*[x['value'] for x in peaks],*[x['kappa'] for x in physical])/B,
                *[B*max(q['spatial_balls'][j]['penetration'] for q in physical) for j in range(2)],
                max(q['material']['gram'] for q in rows),max(q['material']['phase'] for q in rows)])
        score=lambda peaks:float(np.dot(o['selection_weights'],np.log1p(peaks)))
        chosen=both(z);peaks=val(chosen,local_peaks);merit=score(peaks)
        def snapshot():
            doc.update(selected=write('selected-wide-world-with-finite-moving-contact-cones.npz',c=z,
                fixed_world=control,labels=rr['coordinates'],parent_trust=state['c']),selected_domain=s.certificate(z),
                work_guard=chosen,retained_continuous_searches=local_peaks,retained_peak_vector=peaks)
            save()
        snapshot()
        for j in range(len(o['group_weights'])):
            row=dict(stage=j,exchanges=[],accepted=0.,trials=[]);doc['steps'].append(row);save()
            # Frozen throughout each master and all its amplitudes, including every
            # sign at every hard source, even when the moving closest target changes.
            windows=safe.window_rows(grids,z,o);row['fixed_source_windows']=windows[-1];save()
            selected_pairs=[rolling.Pairs(w,z,o['moving_pairs']) for w in grids]
            def checkpoint(i,dsc,d):
                q=dict(dsc)
                if d is not None:q['file']=write('finite-two-contact-master-%d-%d.npz'%(j,i),parent=z,delta=d)
                row['exchanges'].append(q);doc['new_linear_programs']+=1;save()
            d,model=minimize_bending.step(work,z,o,j,windows,selected_pairs,checkpoint);row['model']=model;save()
            if d is None:continue
            row['direction']=write('finite-two-contact-direction-%d.npz'%j,parent=z,delta=d);save()
            best=(merit,z,chosen,peaks,local_peaks,0.)
            R,lo,hi,_=windows
            for amp in o['fractions']:
                c=np.clip(z+amp*d,0.,s.bound);dr=R@(c-z);excess=float(np.max(np.maximum(lo-dr,dr-hi)))
                test=dict(amplitude=amp,measured_window_excess=excess,domain=s.certificate(c));row['trials'].append(test);save()
                trial=c-z
                finite=[dict(pairs=len(g.indices),maximum_excess=float(np.max(g.values(trial))),
                    maximum_radial_fraction=float(np.max(abs(g.vectors[:,:2]@trial)/g.rlimits))) for g in selected_pairs]
                test['moving_contact_cones']=finite;save()
                if (not test['domain']['passed'] or excess>o['radial_window_tolerance']
                    or any(v['maximum_excess']>1e-9 or v['maximum_radial_fraction']>1+1e-10 for v in finite)):continue
                exact=trust.directed_controls(s,c,z);limits=o['spline_derivative_trust'][j]
                factor=max(Fraction(a)/Fraction.from_float(float(b)) for arr in exact for a,b in zip(arr,limits,strict=True))
                test['global_spline_derivative_trust_ratio']=float(factor)
                if factor>1:save();continue
                vals=both(c);test['actual']=vals
                clearance=max(q['hard_sources'][i]['penetration']-limit['sides'][i]['permitted_penetration']
                    for q,limit in zip(vals,windows[-1],strict=True) for i in range(2))
                test['actual_hard_penetration_excess']=float(clearance)
                if clearance>2e-8:save();continue
                tr=[trust.realized_trust(w,z,c,o['metric_tangent_and_hessian_trust'][j]) for w in grids]
                trmax=max(q['ratio'] for a in tr for q in a);test['actual_six_trust_ratio']=trmax
                if trmax>o['realized_trust_multiplier']:save();continue
                fine=safe.peak_points(s,c,[v['location'] for v in local_peaks],o);pnew=val(vals,fine)
                criterion=score(pnew);test.update(searched_principal_peaks=fine,peaks=pnew,merit=criterion)
                accept=bool(np.all(pnew<=peaks+np.array(o['allowed_peak_growth'])))
                test['all_budget_guard']=accept;save()
                if criterion<best[0]-1e-9 and accept:best=(criterion,c,vals,pnew,fine,amp)
            merit,z,chosen,peaks,local_peaks,row['accepted']=best;snapshot()
        for i in range(2):
            rep,x,u,W=base.snap(s,axes,z,hard,B,ext,i);Y,_=s.fields(x,u,z,True)
            w=fit.Layout(s,axes,hard,ext,*op['held'][i],.337+.1*i);q=measure(w,z);q['hard_sources']=corridor.hard_contacts(w,z)
            rep.update(independent_pair=q,file=write('moving-contact-world-and-material-%d.npz'%i,x=x,u=u,world=Y,material=W,p=axes.at(x)[1][0]))
            doc['held'].append(rep);save()
        doc.update(status='complete',scope='The new physical radius has fixed labeled boundary positions and first and second derivatives on the entire annulus and stays within its inherited centered ball. Each finite radial window uses a second-order bound throughout its admitted displacement against both signed clouds of fixed sources. The numerical implementation checks all relevant sources at its selected sites and directly checks the nonlinear endpoint after every admitted move. Selected moving-source pairs receive an explicit two-end convex Taylor bound at every finite amplitude. The measured finer grids include moving pairs absent from that selection. Intermediate material sites and the full set of spatial pairs need a separate continuous test. Local continuous curvature searches yield new attained samples and no all-domain upper bound.')
        save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
