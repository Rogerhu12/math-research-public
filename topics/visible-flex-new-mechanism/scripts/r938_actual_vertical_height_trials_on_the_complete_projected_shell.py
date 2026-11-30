"""Advance vertical shape on the actual projected shell and remeasure its physical partners."""
import argparse
import json
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from time import perf_counter
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import aid,ClockStop
from r938_complete_registered_shell_steps_with_a_common_Cartesian_direction import (
    ROOT,setup,read,selected,prepare,actual_material,operator,save_json,ID,full_ring_operators,
    identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,driver,
    make_models,good,summary,observe_full,renew,SIZE,collect)
from r938_actual_polar_first_bridge_and_second_spatial_steps_on_the_complete_shell import measured_failures,merit
from r938_all_horizontal_section_curvatures_and_true_vertical_height_columns import exact_directions,shape,extremum
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import VERSION as PARENT,NCTRL
from r938_finite_vertical_height_steps_for_all_section_curvatures_and_ordered_balls import Candidate,proposals,VERSION,DIM


def parent(args,job):
    def opened(source,spec):
        data=source.read_bytes()
        if len(data)!=spec['bytes'] or sha256(data).hexdigest()!=spec['sha256']:
            raise ValueError('different retained spatial checkpoint: '+str(source))
        return ZipFile(BytesIO(data))
    def member(arc,name):
        matches=[p for p in arc.namelist() if p.rsplit('/',1)[-1]==name]
        if len(matches)!=1:raise ValueError('unavailable unique '+name)
        return arc.read(matches[0])
    def mesh(arc,name,z,stats,c=None,x=None):
        with np.load(BytesIO(member(arc,name)),allow_pickle=False) as m:
            if not np.array_equal(m['base_q'],z):raise ValueError('different material coefficients on the mesh')
            if c is not None and not np.array_equal(m['correction'],c):raise ValueError('different physical shape on the mesh')
            if x is not None and not np.array_equal(m['polar'],x):raise ValueError('different projected shape on the mesh')
            return dict(vertices=m['vertices'],faces=m['faces'],piece=m['labels'],t=m['t'],phi=m['phi'],stats=stats)
    with opened(args.parent,job['polar_parent']) as doc:
        state=json.loads(member(doc,'polar-projection-shell-state.json'))
        if state['fixed_material']!=ID or state['world']!=PARENT:raise ValueError('different original polar material')
        z=np.asarray(state['base_coefficients'],float);c=np.asarray(state['correction'],float).reshape(SIZE)
        x=np.asarray(state['polar_controls'],float).reshape(NCTRL);patches=state['retained_patches']
        if aid(z)!=state['base_q'] or not all(np.isfinite(v).all() for v in (z,c,x)):raise ValueError('invalid physical field')
        if state.get('complete'):
            grids=[mesh(doc,'polar-shell-mesh-'+str(i)+'.npz',z,state['retained_orbit'][i],c,x) for i in range(2)]
        else:
            # Only topology and original material labels survive here. The whole
            # world and both actual vertex positions are evaluated on the polar q below.
            with opened(args.topology,job['fallback_topology']) as old:
                previous=json.loads(member(old,'common-direction-shell-state.json'))
                grids=[mesh(old,'common-direction-orbit-'+str(i)+'.npz',z,previous['retained_orbit'][i]) for i in range(2)]
        history=[]
        for m in state['working_updates']:
            st=state['rounds'][m['stage']]
            tr=[t for t in st['trials'] if t['choice']==m['choice']][m['trial']]
            if tr.get('polar')!=m['polar'] or tr.get('outer')!=m['correction']:raise ValueError('different archived trial coordinates')
            one=dict(stage=m['stage'],choice=m['choice'],original_step_eligible=tr['original_step_eligible'],
               working_only=m['separate_working_merit_only'],retained_polar=aid(np.asarray(m['polar'])),outer=m['correction'],
               eta=m['whole']['eta'],orbit_lower=tr['orbit_lower'],original_failures=tr['original_failures'])
            history.append(one)
        print('R938_THREE_ACTUAL_PROJECTED_PREDECESSOR_MOVES',json.dumps(history),flush=True)
        return z,c,x,patches,grids,dict(retained_working_history=history,prior=job['polar_parent'],complete=state.get('complete',False),
                prior_new_units=state.get('new_units'),prior_exclusive_seconds=state.get('new_exclusive_seconds'),
                prior_whole_accepted=len(state['whole_accepted']),prior_working_updates=len(state['working_updates']),
                prior_stage=state.get('stage'),prior_error=state.get('error'))


def run(args,job,out):
    cfg=read(args.config);req=read(args.request)
    z,c,x,patches,meshes,receipt=parent(args,job)
    h=np.zeros(DIM);req['scope']['active_spatial_input']=VERSION;req['scope']['active_metric_variant']=ID
    book={};start=perf_counter()
    res=dict(world=VERSION,fixed_material=ID,parent=receipt,base_q=aid(z),base_coefficients=z.tolist(),
             polar=x.tolist(),correction=c.tolist(),retained_patches=patches,height=h.tolist(),
             working_updates=[],whole_accepted=[],stages=[],continuous_qualification=False)
    def save(stage):
        res['stage']=stage;res['elapsed_science_wall_seconds']=perf_counter()-start
        if 'fresh' in book:res.update(new_units=book['fresh'].new,new_exclusive_seconds=book['fresh'].cost)
        save_json(out/'vertical-section-shell-state.json',res)
    def store_grids(grids):
        for i,g in enumerate(grids):
            np.savez_compressed(out/('vertical-shell-mesh-'+str(i)+'.npz'),base_q=z,polar=x,correction=c,height=h,
                    t=g['t'],phi=g['phi'],vertices=g['vertices'],faces=g['faces'],labels=g['piece'])
        res['retained_orbit']=[g['stats'] for g in grids]
    save('restore projected physical field')
    try:
        host=setup(req,cfg,ROOT,book);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0];w,o=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],w,cfg['radius'],o)
        port.set_shape(c,patches,x)
        level=cfg['levels'][0];models=make_models(host,cfg,level);settings=[level[k] for k in ('work','independent')]
        def observe(tag,bases):
            path=out/tag;path.mkdir(exist_ok=True)
            full,_=observe_full(path,host,models,settings,port,z,cfg,save)
            return full,[renew(port,z,g) for g in bases]
        old,meshes=observe('base',meshes)
        res['retained_whole']=summary(old);store_grids(meshes);save('both complete initial material meshes')
        reference=merit(old,meshes,cfg);weights=np.asarray(job['working_merit_weights'])
        def cost(v):return float(weights@np.log(v/reference))
        old_cost=cost(reference)
        for stage in range(job['spatial_rounds']):
            port.set_height(h);previous=merit(old,meshes,cfg);record=dict(stage=stage,trials=[])
            res['stages'].append(record);save(['recover original ordered contacts',stage])
            _,marks=collect(port,z,models,cfg,summary(old),'base')
            packed=host.book.unit('R938_fixed_horizontal_map_all_section_height_and_both_shell_sphere_rows',
                [port.port_id,aid(z),stage,job['solver_identity']],lambda:proposals(port,z,marks,job,cfg['radius']))
            save_json(out/('vertical-direction-'+str(stage)+'.json'),packed)
            record['row_counts']=packed['rows'];record['profiles']=packed['profiles']
            print('R938_TRUE_SECTION_DIRECTION',stage,json.dumps(packed['selected']),packed['rows'],flush=True)
            moved=False
            for k,choice in enumerate(packed['axes']):
                for j,alpha in enumerate(job['full_step_lengths']):
                    trial=h+alpha*np.asarray(choice['d']);port.set_height(trial)
                    row=dict(choice=k,alpha=alpha,coefficients=aid(trial));record['trials'].append(row)
                    save(['observe complete changed bridges, tilted ring and stationary partners',stage,k,j])
                    try:full,new=observe('height-'+str(stage)+'-'+str(k)+'-'+str(j),meshes)
                    except (ValueError,ArithmeticError,FloatingPointError) as err:
                        row['domain_failure']=repr(err);continue
                    def sections():
                        original,a,_=unpack(z);values=port.split(original)[-1];tests=[]
                        for point in packed['exact_registered_sections']:
                            label=point['label'];t,p=label[-2:]
                            y=port.meridians([t],[p],a,values)['six'][:,0,0]
                            gradient,H,_=shape(y);k0,direction=extremum(gradient,H)
                            tests.append(dict(label=label,original_tau_section=point['tau_section'],
                                trial_tau_section=float(cfg['radius']*abs(k0)),direction=direction.tolist(),
                                exact=exact_directions(y,1/Fraction.from_float(float(cfg['radius'])),job['exact_depth'])))
                        return tests
                    checks=host.book.unit('R938_binary_section_direction_certificates_at_original_attained_marks',
                        [port.port_id,aid(z),[v['label'] for v in packed['exact_registered_sections']],cfg['radius'],job['exact_depth']],sections)
                    save_json(out/('fixed-section-trial-'+str(stage)+'-'+str(k)+'-'+str(j)+'.json'),checks)
                    row['section_observations']=[dict(label=v['label'],before=v['original_tau_section'],after=v['trial_tau_section'],
                         passed_at_actual_binary_jet=v['exact']['all_direction_pass']) for v in checks]
                    m=merit(full,new,cfg);score=cost(m)
                    before=[Fraction(t['stats']['PL_ratio_lower']) for t in meshes]
                    after=[Fraction(t['stats']['PL_ratio_lower']) for t in new]
                    orb=all(v>=min(Fraction(3,10),b) for v,b in zip(after,before,strict=True))
                    better=np.max(full['eta'])<np.max(old['eta'])-1.e-8 or np.max(full['geometry'])<np.max(old['geometry'])-1.e-8
                    official=bool(good(full,old,cfg) and orb and better)
                    row.update(original_step_eligible=official,whole=summary(full),both_orbits=list(map(str,after)),score=score,
                               original_failures=measured_failures(full,old,cfg))
                    if not (official or (score<old_cost-1.e-5 and np.all(m[:5]<=previous[:5]*job['working_increase_caps']))):continue
                    h,old,meshes,old_cost=trial,full,new,score;moved=True
                    move=dict(stage=stage,choice=k,alpha=alpha,height=aid(h),whole=summary(old),original_step_eligible=official)
                    res['working_updates'].append(move)
                    if official:res['whole_accepted'].append(move)
                    res.update(height=h.tolist(),retained_whole=summary(old))
                    store_grids(meshes);save(['retained finite step',stage,k,j]);break
                if moved:break
            if not moved:break
        res['complete']=True;save(None)
    except ClockStop:res['clock_limit']=True;save(book['fresh'].next)
    except Exception as err:res['error']=repr(err);save(res.get('stage'));raise
    finally:print('R938_VERTICAL_SECTION_WHOLE_FINAL',json.dumps({k:res.get(k) for k in
        ('complete','error','new_units','new_exclusive_seconds','elapsed_science_wall_seconds','retained_whole')}),
        'working_updates',len(res['working_updates']),'original_whole_steps',len(res['whole_accepted']),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('parent','topology','request','config','schedule'):p.add_argument('--'+k,required=True,type=Path)
    args=p.parse_args();job=read(args.schedule);out=Path('r938-vertical-section-shell');out.mkdir(exist_ok=True)
    for path,digest in job['source_sha256'].items():
        if sha256(Path(path).read_bytes()).hexdigest()!=digest:raise ValueError('different source '+path)
    save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        run(args,job,out)


if __name__=='__main__':main()
