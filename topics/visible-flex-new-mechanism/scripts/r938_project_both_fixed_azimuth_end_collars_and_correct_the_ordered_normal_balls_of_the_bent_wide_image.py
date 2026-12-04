"""Two actual world collars and interior contact pairs of the same registered wide annulus."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_register_the_low_curvature_wide_meridian_image_by_two_free_labels_over_its_full_material_annulus as label
import r938_fit_the_two_true_wide_meridian_collars_in_a_radius_field_with_separate_inward_and_outward_room as physical_fit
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
        s=physical_fit.Image(surface,reg['coordinates'],cfg['image']);settings=cfg['image'];z=np.zeros(s.n)
        doc['source'].update(fixed_image=cfg['labels']['fixed'],new_labels=cfg['labels']['controls'],
            inherited_full_register=returned['selected_domain'],physical_coefficients=s.n,coefficient_shape=list(s.shape))
        save()
        for i in range(2):
            tag='held'+str(i);stored=read('labels',tag)
            if returned['held'][i]['file']!=cfg['labels'][tag]:raise ValueError('Different parent two-jet layout')
            dif={}
            for name,world in [('world',True),('material',False)]:
                W,_=s.fields(stored['x'],stored['u'],z,world)
                dif[name]=np.max(np.linalg.norm(W-stored[name],axis=-1),axis=(1,2))
            if max(np.max(v) for v in dif.values())>5e-9:raise ValueError('The zero physical correction changes the previous surface')
            doc['replay'].append(dict(file=cfg['labels'][tag],six_differences=dif));save()
        cfgw=dict(op,physical_stations=sorted(set(op['physical_stations']+settings['extra_probe_stations'])),
                  physical_angles=sorted(set(op['physical_angles']+settings['extra_probe_angles'])))
        workers=[fit.Layout(s,axes,hard,cfgw,*settings[key],shift) for key,shift in [('work',.191),('guard',.463)]]
        read_both=lambda c:[measure(w,c) for w in workers]
        both=read_both(z);doc['initial']=both
        joint=lambda rr:max(score(r,B) for r in rr)
        best_score=joint(both);best=z.copy();best_read=both;choice='incoming'
        alternatives={}
        def retain(name,c,rs):
            values=dict(peak=max(r['world']['kappa'] for r in rs),
                balls=max(sum(q['penetration'] for q in r['world']['spatial_balls']) for r in rs))
            for k,v in values.items():
                if k not in alternatives or v<alternatives[k]['value']:
                    alternatives[k]=dict(value=v,candidate=name,file=write('best-physical-'+k+'-branch.npz',c=c))
            doc['physical_branches']=alternatives
        def snap():
            doc.update(selected=write('selected-physical-radius-after-both-end-collars.npz',c=best,fixed=physical_z,labels=reg['coordinates']),
                chosen=choice,current_work_guard=best_read,selected_domain=s.certificate(best));save()
        retain(choice,best,best_read);snap()
        x=np.unique(np.r_[0.,1.,settings['radial_breaks'],(np.arange(settings['fit_radial'])+.4)/(settings['fit_radial']-.2),
            cfgw['physical_stations'],[v for recipe in settings['collars'] for part in recipe for v in part['interval']]])
        u=np.unique(np.r_[0.,np.pi/2,(np.arange(settings['fit_angles'])+.25)/(settings['fit_angles']-.5)*np.pi/2,cfgw['physical_angles']])
        for i,recipe in enumerate(settings['collars']):
            c,report=physical_fit.physical_seed(s,x,u,recipe,settings);name='two-collars-'+str(i)
            domain=s.certificate(c)
            row=dict(index=i,fit=report,domain=domain,file=write('separate-azimuth-collar-seed-%d.npz'%i,c=c));doc['seeds'].append(row);save()
            if not domain['passed']:continue
            try:
                reads=read_both(c);v=joint(reads);row.update(physical=reads,score=v)
                retain(name,c,reads)
                if v<best_score:best_score,best,best_read,choice=v,c,reads,name;snap()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:row['failed']=repr(error)
            save()
        for st in range(len(settings['physical_fit_weights'])):
            center=best.copy();delta,model=physical_fit.correction(workers[0],center,settings,st)
            row=dict(stage=st,model=model,direction=write('new-bounded-world-contact-direction-%d.npz'%st,parent=center,delta=delta),trials=[],accepted=0.)
            doc['steps'].append(row);save()
            if st==0:
                y=np.array([.00433,.12,.44,.74,.99196458]);v=np.array([.0,.33,.91,1.44])
                XX,J=s.with_derivatives(y,v,center,True);step=1e-5/max(1.,np.max(abs(delta)))
                plus=s.fields(y,v,center+step*delta,True)[0];minus=s.fields(y,v,center-step*delta,True)[0]
                actual=(plus-minus)/(2*step);linear=np.einsum('n,nksuc->ksuc',delta,J)
                row['centered_differential']=dict(relative=float(np.linalg.norm(actual-linear)/max(1.,np.linalg.norm(actual))),
                                                  absolute=float(np.max(abs(actual-linear))));save()
            for amp in settings['fractions']:
                c=np.clip(center+amp*delta,0,s.bound);name='contact-%d@%s'%(st,amp);dom=s.certificate(c)
                test=dict(amplitude=amp,domain=dom);row['trials'].append(test);save()
                if not dom['passed']:continue
                try:
                    reads=read_both(c);v=joint(reads);test.update(physical=reads,score=v);retain(name,c,reads)
                    if v<best_score-1e-8:
                        best_score,best,best_read,choice=v,c,reads,name;row['accepted']=amp;snap()
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:test['failed']=repr(error)
                save()
        for i in range(2):
            rep,x,u,W=base.snap(s,axes,best,hard,B,cfgw,i);Y,_=s.fields(x,u,best,True)
            grid=fit.Layout(s,axes,hard,cfgw,*op['held'][i],.337+.1*i)
            rep.update(independent_pair=measure(grid,best),fixed_world_peak=previous.principal_site(Y,axes.at(x)[1][0],x,u,B),
                file=write('both-physical-collars-world-and-material-%d.npz'%i,x=x,u=u,world=Y,material=W,p=axes.at(x)[1][0]))
            doc['held'].append(rep);save()
        doc['scope']='All outward and inward fractions are nonnegative tensor-product cubic splines bounded by the same rational coefficient cap below one; each end has zero two-jet. The registered positive height and azimuth and the complete centered ball are therefore inherited by the resulting single world radius. Sampled chord curves generate angle-dependent position, velocity and curvature proposals with finite quadrature and inverse errors. The actual surface is the fitted bounded spline map, independently evaluated in both registers including the two hard rims. The curve targets and their projections need not coincide. The finite signed normal-ball, curvature and common-metric residuals do not certify the full closed sphere.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
