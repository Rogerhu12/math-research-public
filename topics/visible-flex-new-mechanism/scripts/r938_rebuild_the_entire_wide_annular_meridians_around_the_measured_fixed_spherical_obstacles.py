"""Build entire replacement meridians between the actual hard rims of the returned wide annulus."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction
from pathlib import Path
import numpy as np
import r938_register_the_low_curvature_wide_meridian_image_by_two_free_labels_over_its_full_material_annulus as label
import r938_fit_the_two_true_wide_meridian_collars_in_a_radius_field_with_separate_inward_and_outward_room as physical_fit
import r938_control_the_covariant_acceleration_of_the_wide_annulus_while_moving_both_ends_of_its_normal_ball_pairs as trust
import r938_find_complete_wide_meridians_between_the_two_true_rims_while_avoiding_the_fixed_normal_balls as corridor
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
        steps=[],seeds=[],replay=[],held=[],new_linear_programs=0,old_material_fits=0,old_material_amplitudes=0)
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
        settings=cfg['corridor'];s=physical_fit.Image(trustparent,state['c'],settings);z=np.zeros(s.n)
        doc['source'].update(collars=cfg['collars']['controls'],accepted_trust=cfg['trusted']['controls'],
            physical_image=cfg['labels']['fixed'],new_labels=cfg['labels']['controls'],fixed_register=returned['selected_domain'],
            shape=list(s.shape),columns=s.n,repeated_21_masters=0,repeated_12_spatial_amplitudes=0);save()
        cfgw=dict(op,physical_stations=sorted(set(op['physical_stations']+cfg['image']['extra_probe_stations']+settings['extra_x'])),
            physical_angles=sorted(set(op['physical_angles']+cfg['image']['extra_probe_angles']+settings['extra_phi'])))
        for i in range(2):
            parent_map=read('trusted','held'+str(i))
            if gate['held'][i]['file']!=cfg['trusted']['held'+str(i)]:raise ValueError('Archived collar holding layout mismatch')
            checks={}
            for name,world in [('world',True),('material',False)]:
                W,_=s.fields(parent_map['x'],parent_map['u'],z,world);checks[name]=np.max(np.linalg.norm(W-parent_map[name],axis=-1),axis=(1,2))
            if max(np.max(v) for v in checks.values())>5e-9:raise ValueError('The new space changed the zero correction')
            doc['replay'].append(dict(parent=cfg['trusted']['held'+str(i)],errors=checks));save()
        workers=[fit.Layout(s,axes,hard,cfgw,*settings[k],shift) for k,shift in [('work',.227),('guard',.367)]]
        def read_now(w,v):
            r=measure(w,v);r['fixed_source_contacts']=corridor.hard_contacts(w,v);return r
        read_both=lambda v:[read_now(w,v) for w in workers]
        both=read_both(z);doc['initial']=both;best=z.copy();best_read=both;choice='incoming'
        def aggregate(rs):
            return np.array([max(row['world']['kappa'] for row in rs)/B,
                *[B*max(row['world']['spatial_balls'][i]['penetration'] for row in rs) for i in range(2)],
                max(row['material']['gram'] for row in rs),max(row['material']['phase'] for row in rs),
                B*max(0.,max(row['fixed_source_contacts'][1]['penetration'] for row in rs))])
        def joint(rs):return float(np.dot(settings['selection_weights'],np.log1p(aggregate(rs))))
        best_score=joint(both);branches={}
        def retain(name,c,rs):
            peaks=aggregate(rs);vals=dict(curvature=peaks[0],balls=float(peaks[1]+peaks[2]),metric=peaks[3]+peaks[4],hard_positive=peaks[5])
            for k,v in vals.items():
                if k not in branches or v<branches[k]['value']:
                    branches[k]=dict(name=name,value=v,measured=peaks,file=write('best-whole-meridian-'+k+'.npz',c=c))
            doc['branches']=branches
        def snapshot():
            doc.update(selected=write('accepted-whole-meridians-and-hard-ball-contact-control-net.npz',c=best,parent=state['c'],original_collars=cc['c'],
                fixed=physical_z,labels=reg['coordinates']),chosen=choice,current_work_guard=best_read,selected_domain=s.certificate(best));save()
        retain(choice,best,best_read);snapshot()
        for k,recipe in enumerate(settings['paths']):
            co,report=corridor.make_seed(s,workers[0],z,settings,recipe);name='complete-meridians-'+str(k)
            row=dict(index=k,score_model={v:d for v,d in report.items() if v not in ('requested','actual','radial_nodes','azimuths_sampled')},
                archive=write('entire-meridian-guide-and-tensor-projection-%d.npz'%k,c=co,x=report['radial_nodes'],
                phi=report['azimuths_sampled'],requested=report['requested'],actual=report['actual']),trials=[])
            doc['seeds'].append(row);save()
            for amp in settings['path_fractions']:
                c=amp*co;dom=s.certificate(c);test=dict(amplitude=amp,domain=dom);row['trials'].append(test);save()
                if not dom['passed']:continue
                rs=read_both(c);v=joint(rs);test.update(physical=rs,score=v);tag=name+'@'+str(amp);retain(tag,c,rs)
                if v<best_score-1e-9:choice,best,best_read,best_score=tag,c,rs,v;snapshot()
                save()
        for k in range(len(settings['group_weights'])):
            work=workers[0];center=best.copy();row=dict(stage=k,exchanges=[],trials=[],accepted=0.);doc['steps'].append(row);save()
            def checkpoint(index,record,d):
                rec=dict(record)
                if d is not None:rec['file']=write('complete-meridian-exchange-%d-%d.npz'%(k,index),parent=center,delta=d)
                row['exchanges'].append(rec);doc['new_linear_programs']+=1;save()
            delta,report=trust.step(work,center,settings,k,checkpoint);row['model']=report
            if delta is not None:row['direction']=write('complete-meridian-and-hard-contact-direction-%d.npz'%k,parent=center,delta=delta)
            save()
            if delta is None:continue
            if k==0:
                x=np.array([.00433,.260,.621,.735,.94,.9954]);v=np.array([0.,.1596,.63,.701])
                Y,J=s.with_derivatives(x,v,center,True);h=2e-6/max(1.,np.max(abs(delta)))
                fwd=s.fields(x,v,center+h*delta,True)[0];back=s.fields(x,v,center-h*delta,True)[0]
                raw=(fwd-back)/(2*h);lin=np.einsum('i,iksuc->ksuc',delta,J,optimize=True)
                row['centered_differential']=dict(relative=float(np.linalg.norm(raw-lin)/max(1.,np.linalg.norm(raw))),
                    maximum=float(np.max(abs(raw-lin))));save()
            for a0 in settings['fractions']:
                c=np.clip(center+a0*delta,0,s.bound);name='complete-meridian-trust-%d@%s'%(k,a0)
                dom=s.certificate(c);test=dict(amplitude=a0,domain=dom);row['trials'].append(test);save()
                if not dom['passed']:continue
                # Certify the actual floating difference after addition and clipping.
                exact=trust.directed_controls(s,c,center)
                lim=settings['spline_derivative_trust'][k]
                ratios=[Fraction(v)/Fraction.from_float(float(t)) for group in exact for v,t in zip(group,lim,strict=True)]
                test['global_spline_trust_ratio']=float(max(ratios));test['global_spline_trust_passed']=max(ratios)<=1;save()
                if not test['global_spline_trust_passed']:continue
                try:
                    rs=read_both(c);merit=joint(rs);test.update(physical=rs,score=merit)
                    tr=[trust.realized_trust(w,center,c,settings['metric_tangent_and_hessian_trust'][k]) for w in workers]
                    factor=max(v['ratio'] for grid in tr for v in grid);test.update(realized_spatial_trust=tr,realized_max_ratio=factor)
                    if factor>settings['realized_trust_multiplier']:
                        test['filtered_by_realized_spatial_trust']=True;save();continue
                    retain(name,c,rs)
                    if merit<best_score-1e-9:choice,best,best_read,best_score=name,c,rs,merit;row['accepted']=a0;snapshot()
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:test['failed']=repr(e)
                save()
        for i in range(2):
            rep,x,u,W=base.snap(s,axes,best,hard,B,cfgw,i);Y,_=s.fields(x,u,best,True)
            grid=fit.Layout(s,axes,hard,cfgw,*op['held'][i],.337+.1*i)
            rep.update(independent_pair=read_now(grid,best),fixed_world_peak=previous.principal_site(Y,axes.at(x)[1][0],x,u,B),
                file=write('complete-meridian-world-and-material-%d.npz'%i,x=x,u=u,world=Y,material=W,p=axes.at(x)[1][0]))
            doc['held'].append(rep);save()
        doc['scope']='The three accepted spatial trust fields and material labels are fixed inputs. Each global planar guide is a discrete two-point-state path; its sampled obstacle clearance does not prove clearance between cells. All reported world and material geometry comes from the projected bounded continuous position. New physical spline fields preserve the full radius and its two boundary jets. Each tested coefficient increment has a rational all-cell bound on the full scalar spline with its first and second derivatives. Covariant spatial trusts, principal curvature, ordered metric and signed normal-ball measurements are finite-grid diagnostics. Both moving endpoints contribute to every active normal-ball derivative, with independent held world and material frames. The complete normal tube and common metric remain open.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
