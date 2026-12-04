"""Test new amplitudes of one returned direction with a signed all-cell coordinate certificate."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_correct_the_right_curvature_peak_and_the_middle_register_after_three_accepted_world_steps as paid_step
import r938_enclose_the_signed_cumulative_wide_latitude_azimuth_and_shape_on_every_angular_and_radial_cell as enclosure
previous,base,space,fit,local=paid_step.previous,paid_step.base,paid_step.space,paid_step.fit,paid_step.local


def label_score(row):
    m=row['material']
    return np.log1p(m['gram'])+.75*np.log1p(m['phase'])+1.4*max(0.,row['radius']['center_ball_incompatible']['maximum'])


def coupled_guard(new,old):
    if not paid_step.guard(new,old):return False
    return all(c['world']['kappa']<=b['world']['kappa'] and label_score(c)<=label_score(b)+1e-10
               for c,b in zip(new,old,strict=True))

def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());op=cfg['fit'];out=a.out;out.mkdir(exist_ok=True)
    t0=time.perf_counter_ns();doc=dict(status='entered',previous_linear_programs=0,previous_fractions=0,previous_boundary_enclosures=0,
        initial_replay=[],trials=[],held=[],new_linear_programs=0,old_local_amplitudes=0)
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
        protocol=cfg['new_trials'];baseline=read('local','summary');selected=read('local','controls');step=read('local','direction2')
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
        for j in range(2):
            tag='held'+str(j);snap=read('local',tag)
            if baseline['held'][j]['file']!=cfg['local'][tag]:raise ValueError('Different selected field map')
            x,u=snap['x'],snap['u'];p=axes.at(x)[1][0];dif={}
            for name,world in [('material',False),('world',True)]:
                W,_=surface.fields(x,u,z,world)
                dif[name]=np.max(np.linalg.norm(W-snap[name],axis=-1),axis=(1,2))
            if max(np.max(v) for v in dif.values())>2e-7 or np.max(abs(p-snap['p']))>2e-11:raise ValueError('The selected six-jets changed')
            doc['initial_replay'].append(dict(file=cfg['local'][tag],six_differences=dif,reference=float(np.max(abs(p-snap['p'])))))
            save()
        workers=[fit.Layout(surface,axes,hard,op,*op[key],shift) for key,shift in [('work',.147),('guard',.361)]]
        current=baseline['work_and_guard'];best_score=paid_step.assessment(current,B)
        best=z.copy();chosen='retained';selected_report=current
        doc['initial']=current
        cert=enclosure.certificate(surface,z,protocol)
        if not cert['passed']:raise ArithmeticError('The signed enclosure failed to recover the registered parent')
        doc['initial_domain']=cert
        def snapshot():
            doc['selected']=write('accepted-signed-cell-world-and-material-controls.npz',z=best,anchor=state0['z'],parent=sel['C'],t=g.t)
            doc.update(selected_domain=cert,chosen=chosen,work_and_guard=selected_report)
            save()
        snapshot()
        old_points={np.ascontiguousarray(prior+v*D).tobytes() for v in old_amplitudes}
        seen={np.ascontiguousarray(z).tobytes()}
        for group in protocol['directions']:
            original=group['origin']=='stage_parent'
            if not original and group['origin']!='accepted':raise ValueError('Unknown direction base')
            anchor_z=prior if original else z
            V=D.copy()
            for part,scale in zip(surface.parts,group['multipliers'],strict=True):V[part]*=scale
            for amp in group['amplitudes']:
                c=anchor_z+amp*V;key=np.ascontiguousarray(c).tobytes()
                if key in old_points or key in seen:raise ValueError('A proposed amplitude reproduces a previous field')
                seen.add(key);gate=enclosure.certificate(surface,c,protocol)
                row=dict(family=group['name'],origin=group['origin'],multipliers=group['multipliers'],amplitude=amp,
                         domain=gate);doc['trials'].append(row);save()
                if not gate['passed']:continue
                try:
                    measured=[paid_step.inspect(w,c) for w in workers]
                    score=paid_step.assessment(measured,B);ok=coupled_guard(measured,current)
                    row.update(actual=measured,score=score,combined_guards=ok,label_scores=[label_score(x) for x in measured])
                    if ok and score<best_score-1e-8:
                        best_score,best,selected_report,cert=score,c,measured,gate
                        chosen=group['name']+'@'+str(amp);snapshot()
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as err:row['evaluation_error']=repr(err)
                save()
        z=best
        for j in range(2):
            rep,x,u,W=base.snap(surface,axes,z,hard,B,op,j);physical,_=surface.fields(x,u,z,True)
            w=fit.Layout(surface,axes,hard,op,*op['held'][j],.337+j*.1);extra=paid_step.inspect(w,z)
            E,II,normal,area,lo,hi,ks,support=base.cart.geometry(physical,axes.at(x)[1][0,:,None],B)
            rep.update(independent_pair=extra,fixed_world_peak=previous.principal_site(physical,axes.at(x)[1][0],x,u,B),
                file=write('held-certified-signed-world-and-material-%d.npz'%j,x=x,u=u,material=W,world=physical,p=axes.at(x)[1][0],
                world_kappa=ks,world_area=area,world_support=support))
            doc['held'].append(rep);save()
        doc['scope']='The signed tensor Bernstein certificate covers the full canonical finite fields including the incoming material-register functions and all overlapping increment windows. A nonpositive control lower bound is inconclusive. The solver count is zero. Each listed amplitude defines a new field, using the unchanged archived final direction or its separate physical and material components from the selected parent. Geometry, phase, both normal balls and the pointwise radius window are independently measured on material and fixed-azimuth layouts. The two held layouts report complete finite rim seams. The proof of a closed common-metric thick sphere remains open.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
