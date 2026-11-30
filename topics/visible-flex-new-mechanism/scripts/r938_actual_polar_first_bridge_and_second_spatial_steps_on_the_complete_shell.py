"""Evolve a projected-regular first bridge and the second physical bridge on the same complete buffered shell."""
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
    current_source,ROOT,setup,read,selected,prepare,actual_material,operator,save_json,ID,full_ring_operators,
    identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,driver,
    make_models,good,summary,observe_full,renew,SIZE,compact_previous,collect)
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import Candidate,VERSION,NCTRL
from r938_polar_and_registered_outgoing_directions_on_all_actual_material_grids import proposals


def selected_spatial_history(path,job,z,c,patches,grids,prior):
    selection=read(path)
    pinned=job['common_direction_reference']
    if any(selection[k]!=pinned[k] for k in ('run','head','name')):raise ValueError('different requested physical source lineage')
    if selection['status']!='completed':
        return c,patches,grids,prior,dict(selected='complete compact curvature state',pending=selection)
    spec=selection['artifact']
    data=Path('r938-latest-common-direction.zip').read_bytes()
    if len(data)!=spec['bytes'] or sha256(data).hexdigest()!=spec['sha256']:
        raise ValueError('different last registered spatial artifact')
    with ZipFile(BytesIO(data)) as arc:
        def member(name):
            found=[k for k in arc.namelist() if k.rsplit('/',1)[-1]==name]
            if len(found)!=1:raise ValueError('unavailable unique '+name)
            return arc.read(found[0])
        state=json.loads(member('common-direction-shell-state.json'))
        if state['fixed_material']!=ID or state['base_q']!=aid(z):raise ValueError('different latest world coordinates')
        c=np.asarray(state['correction'],float).reshape(SIZE);patches=state['retained_patches']
        accepted=state['whole_accepted'];prior=state.get('retained_whole') or (accepted[-1]['whole'] if accepted else state['initial_whole'])
        if state.get('complete'):
            grids=[]
            for i,stats in enumerate(state['retained_orbit']):
                with np.load(BytesIO(member('common-direction-orbit-'+str(i)+'.npz')),allow_pickle=False) as a:
                    if not np.array_equal(a['base_q'],z) or not np.array_equal(a['correction'],c):raise ValueError('different coordinate state on saved triangulation')
                    grids.append(dict(vertices=a['vertices'],faces=a['faces'],piece=a['labels'],t=a['t'],phi=a['phi'],stats=stats))
        return c,patches,grids,prior,dict(selected=selection,completed=state.get('complete'),original_updates=len(accepted),
               prior_new_units=state.get('new_units'),prior_new_exclusive_seconds=state.get('new_exclusive_seconds'),
               source_coordinates=aid(c),old_stage=state.get('stage'))


def measured_failures(full,old,cfg):
    def desc(i,j):
        n=len(cfg['phases'])+1
        keys=('diameter to radius','principal curvature','ordered normal ball','mixed disk and rim',
              'marked separation','opposite triangle witness','held diameter')
        tail=('stationary partner, moving negative','stationary partner, stationary negative',
              'stationary partner, moving positive','stationary partner, stationary positive')
        if j<7*n:phase,ix=divmod(j,7);name=keys[ix]
        else:phase,ix=divmod(j-7*n,4);name=tail[ix]
        return dict(model=i//2,grid=i%2,phase=float((list(cfg['phases'])+[np.pi/8])[phase]),field=name)
    g=np.asarray(full['geometry']).reshape(4,-1);g0=np.asarray(old['geometry']).reshape(4,-1)
    head=np.where(g0<=1,1.,g0*(1+cfg['geometry_relative_slack']))+1.e-12
    errors=[dict(desc(int(i),int(j)),old=float(g0[i,j]),candidate=float(g[i,j]),allowed=float(head[i,j]))
            for i,j in np.argwhere(g>head)]
    for key,slack in (('eta','peak_slack'),('rms','independent_slack')):
        bound=np.asarray(old[key])*(1+cfg[slack])+1e-13
        for i in np.flatnonzero(np.asarray(full[key])>bound):
            errors.append(dict(model=int(i)//2,grid=int(i)%2,field=key,old=float(old[key][i]),
                               candidate=float(full[key][i]),allowed=float(bound[i])))
    return errors


def merit(full,meshes,cfg):
    n=len(cfg['phases'])+1;G=np.asarray(full['geometry']).reshape(4,-1);H=G[:,:7*n].reshape(4,n,7)
    p=[float(Fraction(g['stats']['PL_ratio_lower'])) for g in meshes]
    return np.array([max(float(np.max(full['eta'])),1.e-6),max(float(np.max(full['rms'])),1.e-6),
              max(1.,float(H[:,:,1].max())),max(1.,float(H[:,:,2].max())),
              max(1.,float(np.max(G[:,7*n:]))),max(0.,.3-min(p))+.01])


def solve(args,job,out):
    cfg=read(args.config);req=read(args.request)
    z,c,patches,covers,grids,prior,_,receipt=current_source(args.single,args.previous,args.curvature,job,cfg)
    c,patches,grids,prior,extra=selected_spatial_history(args.common,job,z,c,patches,grids,prior)
    req['scope']['active_spatial_input']=VERSION;req['scope']['active_metric_variant']=ID
    x=np.zeros(NCTRL);x[30]=job['initial_height_blend'];book={};start=perf_counter()
    res=dict(world=VERSION,fixed_material=ID,source=receipt,latest_source=extra,
      original_full_history_summary=prior,base_q=aid(z),base_coefficients=z.tolist(),polar_controls=x.tolist(),
      correction=c.tolist(),retained_patches=patches,rounds=[],working_updates=[],whole_accepted=[],
      continuous_qualification=False)
    def save(stage):
        res['stage']=stage;res['elapsed_science_wall_seconds']=perf_counter()-start
        if 'fresh' in book:res.update(new_units=book['fresh'].new,new_exclusive_seconds=book['fresh'].cost)
        save_json(out/'polar-projection-shell-state.json',res)
    save('initialize a distinct physical shell on the same material')
    try:
        host=setup(req,cfg,ROOT,book);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0];w,o=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],w,cfg['radius'],o)
        port.set_shape(c,patches,x)
        level=cfg['levels'][0];models=make_models(host,cfg,level);settings=[level[k] for k in ('work','independent')]
        def observation(tag,templates):
            target=out/tag;target.mkdir(exist_ok=True)
            full,_=observe_full(target,host,models,settings,port,z,cfg,save)
            fresh=[renew(port,z,g) for g in templates]
            return full,fresh
        old,grids=observation('polar-baseline',grids)
        res['initial_geometry']=summary(old);res['initial_orbits']=[g['stats'] for g in grids]
        reference=merit(old,grids,cfg)
        weights=np.asarray(job['working_merit_weights'],float)
        def score(v):return float(weights@np.log(v/reference))
        previous_score=0.
        for stage in range(job['spatial_rounds']):
            save(['derive two-bridge spatial changes',stage])
            port.set_shape(c,patches,x)
            _,observations=collect(port,z,models,cfg,summary(old),'base')
            save_json(out/('original-ordered-observations-'+str(stage)+'.json'),observations)
            packed=host.book.unit('R938_positive_projected_polar_density_azimuth_height_and_outgoing_joint_columns',
              [port.port_id,aid(z),job['solver_identity'],stage],lambda:proposals(port,z,observations,job,cfg['radius']))
            row=dict(stage=stage,initial_polar=x.tolist(),initial_correction=aid(c),reported=packed['critical'],
                directional_counts=packed['directional_counts'],reference=packed['reference'],model=packed['models'],trials=[])
            res['rounds'].append(row);save_json(out/('shape-directions-'+str(stage)+'.json'),packed)
            print('R938_POLAR_TWO_BRIDGE_DIRECTIONS',stage,len(packed['axes']),json.dumps(packed['critical']),flush=True)
            choices=list(packed['axes'])
            if stage==0:
                for mix in job['additional_height_blends']:
                    dd=np.zeros(NCTRL+24);dd[30]=mix-x[30]
                    if dd[30]:choices.append(dict(d=dd.tolist(),weights=['true height alternative']))
            outer=np.asarray(packed['additional_outer_coefficients'])
            take=None
            for k,choice in enumerate(choices):
                d=np.asarray(choice['d']);dc=np.zeros(SIZE);dc[SIZE//2:]=outer@d[NCTRL:]
                for j,h in enumerate(job['full_step_lengths'] if isinstance(choice['weights'][0],(int,float)) else [1.]):
                    y=x+h*d[:NCTRL];v=c+h*dc
                    tr=dict(choice=k,scale=h,polar=y.tolist(),outer=aid(v),model=choice['weights']);row['trials'].append(tr)
                    port.set_shape(v,patches,y);save(['observe complete nonlinear shell',stage,k,j])
                    try:full,newgrids=observation('polar-'+str(stage)+'-'+str(k)+'-'+str(j),grids)
                    except (ValueError,ArithmeticError,FloatingPointError) as err:
                        tr['domain_failure']=repr(err);continue
                    m=merit(full,newgrids,cfg);sc=score(m);tr.update(whole=summary(full),merit=m.tolist(),score=sc,
                          original_failures=measured_failures(full,old,cfg),
                          orbit_lower=[g['stats']['PL_ratio_lower'] for g in newgrids])
                    oldrat=[Fraction(g['stats']['PL_ratio_lower']) for g in grids]
                    orbit=all(Fraction(q)>=min(Fraction(3,10),b) for q,b in zip(tr['orbit_lower'],oldrat,strict=True))
                    tr['entire_original_observer_pass']=bool(good(full,old,cfg) and orbit)
                    improvement=(np.max(full['eta'])<np.max(old['eta'])-1.e-8 or
                                 np.max(full['geometry'])<np.max(old['geometry'])-1.e-8)
                    original=bool(tr['entire_original_observer_pass'] and improvement)
                    tr['original_step_eligible']=original
                    admissible=original or (sc<previous_score-1.e-5 and np.all(m[:5]<=merit(old,grids,cfg)[:5]*job['working_increase_caps']))
                    if admissible and (take is None or (not original,sc)<take[0]):
                        take=((not original,sc),y,v,full,newgrids,k,j)
                    if original:break
                if take is not None and not take[0][0]:break
            if take is None:save(['all trials recorded',stage]);break
            (working,sc),x,c,old,grids,k,j=take;previous_score=sc
            move=dict(stage=stage,choice=k,trial=j,polar=x.tolist(),correction=aid(c),whole=summary(old),
                      separate_working_merit_only=working)
            res['working_updates'].append(move)
            if not working:res['whole_accepted'].append(move)
            res.update(polar_controls=x.tolist(),correction=c.tolist(),retained_whole=summary(old))
            save(['retained complete physical state',stage])
        res['retained_whole']=summary(old);res['retained_orbit']=[g['stats'] for g in grids]
        for i,g in enumerate(grids):
            np.savez_compressed(out/('polar-shell-mesh-'+str(i)+'.npz'),base_q=z,polar=x,correction=c,t=g['t'],
                   phi=g['phi'],vertices=g['vertices'],faces=g['faces'],labels=g['piece'])
        res['complete']=True;save(None)
    except ClockStop:res['clock_limit']=True;save(book['fresh'].next)
    except Exception as err:res['error']=repr(err);save(res.get('stage'));raise
    finally:print('R938_GLOBAL_POLAR_SHELL_FINAL',json.dumps({k:res.get(k) for k in
         ('complete','error','new_units','new_exclusive_seconds','elapsed_science_wall_seconds','retained_whole')}),
         'working_updates',len(res['working_updates']),'original_whole_steps',len(res['whole_accepted']),flush=True)


def main():
    parser=argparse.ArgumentParser()
    for key in ('single','previous','curvature','common','request','config','schedule'):
        parser.add_argument('--'+key,type=Path,required=True)
    args=parser.parse_args();job=read(args.schedule);out=Path('r938-projected-regular-shell');out.mkdir(exist_ok=True)
    for p,h in job['source_sha256'].items():
        if sha256(Path(p).read_bytes()).hexdigest()!=h:raise ValueError('different bound source '+p)
    save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        solve(args,job,out)


if __name__=='__main__':main()
