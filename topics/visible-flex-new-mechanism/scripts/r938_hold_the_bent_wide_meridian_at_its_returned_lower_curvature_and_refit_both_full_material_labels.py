"""Hold the strong measured world bend fixed while refitting its two registered material coordinates."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_register_the_low_curvature_wide_meridian_image_by_two_free_labels_over_its_full_material_annulus as label
previous,base,space,fit,local=label.previous.previous,label.previous.base,label.previous.space,label.previous.fit,label.local

def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['fit'];out=a.out;out.mkdir(exist_ok=True)
    t0=time.perf_counter_ns();doc=dict(status='entered',previous_linear_programs=0,previous_fractions=0,previous_boundary_enclosures=0,
        steps=[],initial_held=[],held=[],new_linear_programs=0,old_local_amplitudes=0)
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
        fixed=write('the-previously-measured-pure-physical-bend.npz',z=physical_z,anchor=state0['z'],parent=sel['C'],t=g.t)
        doc['source'].update(retained_branch=cfg['large']['controls'],large_trials_summary=cfg['large']['summary'],
            fixed_physical_bend=fixed,seed_origin=seed['origin'],seed_amplitude=seed['amplitude'],seed_components=seed['multipliers'],
            fixed_certificate=seed['domain'],fixed_world_work_guard=[r['world'] for r in seed['actual']],
            label_columns=[surface.F[1].n,surface.F[2].n])
        save()
        workers=[fit.Layout(surface,axes,hard,op,*op[key],shift) for key,shift in [('work',.147),('guard',.361)]]
        def held(z,i,name):
            rep,x,u,W=base.snap(surface,axes,z,hard,B,op,i)
            cur,_=surface.fields(x,u,z,True);orig,_=physical.fields(x,u,physical_z,True)
            dif=np.max(np.linalg.norm(cur-orig,axis=-1),axis=(1,2))
            if np.max(dif)>5e-9:raise ValueError('Fixed-world image changed in a label-only update')
            extended=fit.Layout(surface,axes,hard,op,*op['held'][i],.337+i*.1)
            extra=label.previous.inspect(extended,z)
            A,_=physical.fields(extended.x,extended.u,physical_z,True)
            C,_=surface.fields(extended.x,extended.u,z,True)
            extra_dif=np.max(np.linalg.norm(A-C,axis=-1),axis=(1,2))
            if np.max(extra_dif)>5e-9:raise ValueError('Augmented fixed-azimuth six-jet mismatch')
            if name=='seed':
                direct,_=physical.fields(x,u,physical_z)
                mat=np.max(np.linalg.norm(W-direct,axis=-1),axis=(1,2))
                if np.max(mat)>5e-9:raise ValueError('The original label system was lost at zero increment')
                rep['seed_material_recenter_differences']=mat
            return dict(**rep,independent_pair=extra,world_six_recenter_error=dif,augmented_world_six_error=extra_dif,
                fixed_world_peak=previous.principal_site(cur,axes.at(x)[1][0],x,u,B),
                file=write('lower-curvature-world-and-two-labels-%s-%d.npz'%(name,i),x=x,u=u,material=W,world=cur,p=axes.at(x)[1][0]))
        current=seed['actual'];doc['initial_work_and_guard']=current
        score=lambda rows:max(label.objective(r) for r in rows)
        merit=score(current)
        for i in range(2):doc['initial_held'].append(held(z,i,'seed'));save()
        def snapshot(cert):
            doc['selected']=write('selected-two-label-coordinates-on-the-lower-curvature-bend.npz',coordinates=z,fixed=physical_z,t=g.t)
            doc.update(selected_domain=cert,material_work_and_guard=current);save()
        cert=surface.domain(z,protocol)
        if not cert['passed']:raise ValueError('The zero-label atlas is not certified')
        snapshot(cert)
        for stage in range(len(protocol['damping'])):
            row=dict(index=stage,trials=[]);doc['steps'].append(row);save()
            D,model=label.propose(workers[0],z,protocol,stage);row['model']=model
            row['direction']=write('new-whole-label-direction-%d.npz'%stage,parent=z,direction=D);save()
            if stage==0:
                t=2e-5/max(1.,np.max(abs(D))/8);x=np.array([.03,.22,.44,.72,.94,.993]);u=np.array([.0,.17,.39,.83,1.43])
                W,V=surface.fields(x,u,z);J=fit.variations(surface,x,u,z,W,V,False)[0][:3]@D
                plus=surface.fields(x,u,z+t*D)[0][:3];minus=surface.fields(x,u,z-t*D)[0][:3]
                fd=(plus-minus)/(2*t);row['first_tangent_columns_central_check']=dict(amplitude=t,
                    relative=float(np.linalg.norm(J-fd)/max(1.,np.linalg.norm(fd))),absolute=float(np.max(abs(J-fd))))
                save()
            winner=(merit,z,current,cert,0.)
            for amp in protocol['amplitudes']:
                c=z+amp*D;gate=surface.domain(c,protocol)
                test=dict(amplitude=amp,domain=gate);row['trials'].append(test);save()
                if not gate['passed']:continue
                try:
                    readings=[label.inspect(w,c) for w in workers];val=score(readings)
                    test.update(material=readings,objective=val,layout_objectives=[label.objective(q) for q in readings])
                    if val<winner[0]-1e-8:winner=(val,c,readings,gate,amp)
                except (np.linalg.LinAlgError,ValueError,FloatingPointError) as err:test['evaluation_error']=repr(err)
                save()
            merit,z,current,cert,row['accepted']=winner;snapshot(cert)
        for i in range(2):doc['held'].append(held(z,i,'selected'));save()
        doc['scope']='The separate preceding accepted branch and the stronger measured pure-physical bend are both retained. This run freezes the latter world position including its two actual rim functions and varies its full meridian and azimuth labels. The new continuous coordinate bounds sum every previous and new label term on common radial and angular subdivisions. The two newly measured dense layouts compare the same actual physical geometry and both material registrations. Different material-site curvature or ball readings reflect different physical points; all fixed-world six-jets are independently compared. The observed full-period metric and phase defects, normal-ball violations and separate smooth-donor requirements remain open.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
