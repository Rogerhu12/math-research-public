"""Fit two material coordinates independently on each of two saved wide-annulus images."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction
from pathlib import Path
import numpy as np
import r938_register_the_low_curvature_wide_meridian_image_by_two_free_labels_over_its_full_material_annulus as label
import r938_fit_the_two_true_wide_meridian_collars_in_a_radius_field_with_separate_inward_and_outward_room as physical_fit
import r938_control_the_covariant_acceleration_of_the_wide_annulus_while_moving_both_ends_of_its_normal_ball_pairs as trust
import r938_find_complete_wide_meridians_between_the_two_true_rims_while_avoiding_the_fixed_normal_balls as corridor
import r938_vary_the_two_material_labels_on_the_complete_fixed_obstacle_avoiding_wide_annulus as pullback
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
        for branch,controls,parent_id,old_reads in [('low-balls',gentle['c'],cfg['paths']['lowballs'],guide['seeds'][0]['trials'][0]['physical']),
                ('combined',picked['c'],cfg['paths']['combined'],guide['current_work_guard'])]:
            s=pullback.Pullback(register,init,[(cfg['image'],cc['c']),(cfg['trust'],state['c']),(settings,controls)])
            z=init.copy();current_certificate=certificate
            rec=dict(name=branch,physical_parent=parent_id,physical_certificates=s.field_certificates,steps=[],initial_held=[],held=[])
            doc['branches'].append(rec);save()
            actual=[fit.Layout(s,axes,hard,ext,*settings[k],shift) for k,shift in [('work',.227),('guard',.367)]]
            # Independent training locations carry additional nearby maxima on the true material grid.
            train_cfg=dict(op,physical_stations=new['training_x'],physical_angles=new['training_u'])
            train=fit.Layout(s,axes,hard,train_cfg,*new['training_size'],.193)
            def check_parent(grid,record):
                rr=measure(grid,z);diff=[]
                for first,key in (('material','gram'),('material','phase'),('world','kappa'),('world','support')):
                    diff.append(abs(rr[first][key]-record[first][key]))
                for key in ('world','material'):
                    diff.extend(abs(x['penetration']-y['penetration']) for x,y in zip(rr[key]['spatial_balls'],record[key]['spatial_balls'],strict=True))
                if max(diff)>2e-7*max(1.,record['world']['kappa']):raise ValueError('Material or world peak changed on the parent layouts')
                return dict(differences=diff,world=rr['world'])
            rec['parent_layout_replay']=[check_parent(w,q) for w,q in zip(actual,old_reads,strict=True)];save()
            def held(i,labelname):
                rep,x,u,W=base.snap(s,axes,z,hard,B,ext,i)
                Y=s.fields(x,u,z,True)[0];anchorY=s.fields(x,u,init,True)[0]
                diff=np.max(np.linalg.norm(Y-anchorY,axis=-1),axis=(1,2))
                if max(diff)>1e-9:raise ArithmeticError('The world image changed under registration')
                if branch=='combined' and labelname=='initial':
                    prior_map=read('paths','held'+str(i))
                    if (guide['held'][i]['file']!=cfg['paths']['held'+str(i)] or not np.array_equal(x,prior_map['x'])
                            or not np.array_equal(u,prior_map['u'])):raise ValueError('Parent dense grid changed')
                    rep['previous_file_six_maxima']=[np.max(np.linalg.norm(cur-prior_map[k],axis=-1),axis=(1,2)) for cur,k in ((Y,'world'),(W,'material'))]
                    if np.max(rep['previous_file_six_maxima'])>5e-8:raise ValueError('Failed to replay the complete selected meridian field')
                extra=fit.Layout(s,axes,hard,ext,*op['held'][i],.337+.1*i)
                reading=measure(extra,z)
                reading['fixed_source_contacts']=corridor.hard_contacts(extra,z)
                return dict(**rep,independent_pair=reading,fixed_world_six_maxima=diff,
                    file=write('registered-'+branch+'-'+labelname+'-'+str(i)+'.npz',x=x,u=u,material=W,world=Y,p=axes.at(x)[1][0]))
            def snapshot():
                rec.update(selected=write('selected-'+branch+'-material-labels.npz',coordinates=z,physical=controls,
                    old_labels=reg['coordinates'],t=g.t),selected_domain=current_certificate,current_work_guard=reads);save()
            reads=[label.inspect(w,z) for w in actual];score=lambda ls:max(label.objective(q) for q in ls)
            best=score(reads);rec['initial_score']=best;snapshot()
            for i in range(2):rec['initial_held'].append(held(i,'initial'));save()
            for k in range(len(new['damping'])):
                row=dict(stage=k,trials=[],accepted=0.);rec['steps'].append(row);save()
                direction,model=pullback.propose(train,z,opts,k)
                doc['new_registration_solves']+=1
                row.update(model=model,file=write('label-direction-'+branch+'-'+str(k)+'.npz',parent=z,delta=direction));save()
                if k==0:
                    x=np.asarray([.14,.36,.565,.733,.85,.985]);u=np.asarray([0.,.1596,.37,.72,1.19])
                    X,V=s.fields(x,u,z);dX,de,db=pullback.tangent_columns(s,x,u,z,X,V)
                    eps=1e-5/max(1.,np.max(abs(direction))/5)
                    plus,P=s.fields(x,u,z+eps*direction);minus,M=s.fields(x,u,z-eps*direction)
                    expected=[dX@direction,de@direction,db@direction]
                    measured=[(plus[:3]-minus[:3])/(2*eps),(P['eta'][:3]-M['eta'][:3])/(2*eps),(P['phi'][:3]-M['phi'][:3])/(2*eps)]
                    rel=[float(np.linalg.norm(aa-bb)/max(1.,np.linalg.norm(bb))) for aa,bb in zip(expected,measured,strict=True)]
                    row['centered_actual_position_height_azimuth']=rel;save()
                    if max(rel)>2e-4:raise ValueError('Frozen-world material differential failed on true samples')
                winner=(best,z,reads,current_certificate,0.)
                for amp in new['amplitudes']:
                    c=z+amp*direction;gate=register.domain(c,opts);test=dict(amplitude=amp,certificate=gate);row['trials'].append(test);save()
                    if not gate['passed']:continue
                    cur=[label.inspect(w,c) for w in actual];value=score(cur)
                    test.update(objective=value,material=cur);save()
                    if value<winner[0]-1e-9:winner=(value,c,cur,gate,amp)
                best,z,reads,current_certificate,row['accepted']=winner;snapshot()
            for i in range(2):rec['held'].append(held(i,'final'));save()
        doc['status']='complete'
        doc['scope']='Each branch fixes its original entire world image and its two hard-rim jets. Two material coordinate functions vary within a certified orientation-preserving register. Each branch retains its own cumulative labels. Complete world six-jets are checked again on two dense grids. Geometry and common-metric measurements are finite; the reported positive penetrations, curvature excess and metric errors remain physical open requirements.'
        save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
