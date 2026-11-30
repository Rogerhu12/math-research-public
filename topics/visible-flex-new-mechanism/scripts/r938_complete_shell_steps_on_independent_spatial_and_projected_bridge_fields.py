"""Advance the two projected physical shoulders together on one fixed three-bridge shell."""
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
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import VERSION as PARENT,NCTRL
from r938_six_derivative_channels_before_warped_bridge_radial_selection import VERSION as PROJECTED
from r938_independent_spatial_fields_at_the_attained_two_bridge_curvature_supports import Candidate,VERSION,NC
from r938_both_cartesian_and_projected_shape_rows_on_every_opposing_face import proposals,verify_actual
from r938_recover_the_same_two_projected_bridge_controls_and_four_grids import restore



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


def paid_right(path,spec,identity):
    raw=path.read_bytes()
    if len(raw)!=spec['bytes'] or sha256(raw).hexdigest()!=spec['sha256']:
        raise ValueError('different natural right-circle source')
    with ZipFile(BytesIO(raw)) as z:
        def actual(name):
            found=[v for v in z.namelist() if v.rsplit('/',1)[-1]==name]
            if len(found)!=1:raise ValueError('missing original '+name)
            return z.read(found[0])
        stored=actual('right-cone-boundary-curvature.json');right=json.loads(stored)
        state=json.loads(actual('warped-projection-shell-state.json'))
        if state['new_units']!=1726 or state['working_updates'] or state['whole_accepted'] or 'unhashable type' not in state['error']:
            raise ValueError('different failed whole-shell world')
    cells=sorted(right['cover'],key=lambda c:Fraction(c['turns'][0]))
    if right['identity']!=identity or right['right_circle']!=4 or not cells:
        raise ValueError('different previously tested conic boundary')
    at=Fraction(0);keys={'low_height','high_height','polar_orientation','winding_half_plane','projected_curvature_numerator_divided_by_exponential_squared'}
    lower={}
    for c in cells:
        a,b=map(Fraction,c['turns'])
        if a!=at or b<=a or set(c['bounds'])!=keys:raise ValueError('incomplete original right-circle table')
        at=b
        for k,(lo,hi) in c['bounds'].items():
            l,u=Fraction(lo),Fraction(hi)
            if l>u:raise ValueError('reversed prior right-circle bounds')
            lower[k]=min(l,lower.get(k,l))
        if c['passed']!=all(Fraction(l)>0 for l,u in c['bounds'].values()):
            raise ValueError('different original signed tests')
    passed=all(v['passed'] for v in cells)
    if at!=1 or passed!=right['entire_right_boundary_strictly_convex'] or passed!=state['right_projected_boundary_convex']:
        raise ValueError('incomplete original right-circle conclusion')
    info=dict(artifact=spec,original_error=state['error'],original_units=state['new_units'],
            original_exclusive_seconds=state['new_exclusive_seconds'],member_sha256=sha256(stored).hexdigest(),
            right_circle_cells=len(cells),right_boundary_convex=passed,lower={k:str(v) for k,v in lower.items()})
    print('R938_ORIGINAL_RIGHT_CONE_CURVATURE_RESULT',json.dumps(info),flush=True)
    return right,info


def run(args,job,out):
    cfg=read(args.config);req=read(args.request)
    z,c,x,patches,meshes,receipt=parent(args,job)
    blob=args.cover.read_bytes();expected=job['cone_parent']
    if len(blob)!=expected['bytes'] or sha256(blob).hexdigest()!=expected['sha256']:raise ValueError('different public conic projection certificate')
    h=np.zeros(2*NCTRL); h[:NCTRL]=x
    h[NCTRL+30]=job['other_initial_height_blend']
    donor=read(args.donor_info)
    run_info=donor['run'];expected=job['warped_donor']
    if (run_info['id']!=expected['run'] or run_info['head_sha']!=expected['head'] or
        run_info['status']!='completed' or run_info['path']!=expected['workflow']):
        raise ValueError('wrong two-bridge donor lineage')
    if (donor['archive']['id']!=expected['artifact'] or donor['archive']['size_in_bytes']!=expected['bytes'] or
        donor['archive']['digest']!='sha256:'+expected['sha256']):
        raise ValueError('different retained public three-shoulder checkpoint')
    h,old,meshes,info=restore(args.donor,donor,z,c,x,patches,h,meshes,PROJECTED,ID)
    if old is None or info['old_working_updates']!=1 or info['old_whole_comparison_steps']!=0:
        raise ValueError('different measured two-bridge retained state')
    cart=np.zeros(NC)
    receipt['same_world_source']=info
    req['scope']['active_spatial_input']=VERSION;req['scope']['active_metric_variant']=ID
    book={};start=perf_counter()
    res=dict(world=VERSION,fixed_material=ID,parent=receipt,base_q=aid(z),base_coefficients=z.tolist(),
             previous_polar=x.tolist(),correction=c.tolist(),retained_patches=patches,warped_controls=h.tolist(),
             cartesian=cart.tolist(),working_updates=[],whole_accepted=[],stages=[],continuous_qualification=False)
    def save(stage):
        res['stage']=stage;res['elapsed_science_wall_seconds']=perf_counter()-start
        if 'fresh' in book:res.update(new_units=book['fresh'].new,new_exclusive_seconds=book['fresh'].cost)
        save_json(out/'warped-projection-shell-state.json',res)
    def store_grids(grids):
        for i,g in enumerate(grids):
            np.savez_compressed(out/('warped-projection-mesh-'+str(i)+'.npz'),base_q=z,parent_polar=x,correction=c,warped_controls=h,registered_cartesian=cart,
                    t=g['t'],phi=g['phi'],vertices=g['vertices'],faces=g['faces'],labels=g['piece'])
        res['retained_orbit']=[g['stats'] for g in grids]
    save('restore projected physical field')
    try:
        host=setup(req,cfg,ROOT,book);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0];w,o=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],w,cfg['radius'],o)
        port.initialize(c,patches,h,job['radial_labels'])
        res['short_radial_supports']=port.radial_layout
        # Verify that the actual continuous-cover producer and numerical shape
        # refer to exactly the same binary coefficients and primary geometry.
        with ZipFile(args.cover) as cz:
            def file(name):
                names=[p for p in cz.namelist() if p.rsplit('/',1)[-1]==name]
                if len(names)!=1:raise ValueError('missing unique conic source '+name)
                return cz.read(names[0])
            evidence=json.loads(file('exact-entire-finite-cone-projection.json'))
            rec=port.world.physical_cone(job['gamma'])
            got=dict(real=aid(np.asarray(rec['real'])[0]),imag=aid(np.asarray(rec['imag'])[0]),radial=aid(rec['radial']))
            if evidence['identity']!=got:raise ValueError('different finite Fourier/radial cone or material')
            with np.load(BytesIO(file('actual-cone-Fourier-rings-and-binary-knots.npz')),allow_pickle=False) as q:
                if any(not np.array_equal(q[k],rec[k]) for k in ('real','imag','radial')):
                    raise ValueError('different literal conic representation')
            res['continuous_conic_projection']=dict(identity=got,complete=evidence['complete_finite_projection'],
                original=job['cone_parent'],width=evidence['continuation'],counts=evidence['counts'])
            if Fraction(evidence['continuation'])<Fraction(1,2048)+Fraction(1,100):
                raise ValueError('different intended radial extension')
            right,original=paid_right(args.right,job['first_warped'],got)
            res['first_warped_failure']=original
            save_json(out/'right-cone-boundary-curvature.json',right)
            res['right_projected_boundary_convex']=right['entire_right_boundary_strictly_convex']
            save('true conic projection read and separate right-boundary test retained')

        level=cfg['levels'][0];models=make_models(host,cfg,level);settings=[level[k] for k in ('work','independent')]
        def observe(tag,bases):
            path=out/tag;path.mkdir(exist_ok=True)
            full,_=observe_full(path,host,models,settings,port,z,cfg,save)
            return full,[renew(port,z,g) for g in bases]
        if old is None:old,meshes=observe('base',meshes)
        else:print('R938_FOUR_STORED_GRIDS_AND_CURRENT_CONTROLS',json.dumps(info),flush=True)
        res['retained_whole']=summary(old);store_grids(meshes);save('both complete initial material meshes')
        reference=merit(old,meshes,cfg);weights=np.asarray(job['working_merit_weights'])
        def cost(v):return float(weights@np.log(v/reference))
        old_cost=cost(reference)
        for stage,space in enumerate(job['spatial_sequence']):
            port.direction_space(space);port.set_projected(c,patches,h);port.set_cart(cart)
            previous=merit(old,meshes,cfg);record=dict(stage=stage,actual_linear_space=space,columns=port.ncolumns,trials=[])
            res['stages'].append(record);save(['recover original ordered contacts',stage])
            _,marks=collect(port,z,models,cfg,summary(old),'base')
            mesh_ids=[[aid(m[k]) for k in ('vertices','faces','piece','t','phi')] for m in meshes]
            packed=host.book.unit('R938_nonvertical_full_opposing_face_separation_and_closed_diameter_program',
                [port.port_id,aid(z),stage,mesh_ids,space,cfg['radius'],job['solver_identity']],lambda:proposals(port,z,marks,job,cfg['radius'],meshes))
            save_json(out/('warped-direction-'+str(stage)+'.json'),packed)
            record['row_counts']=packed['directional_counts'];record['profiles']=packed['models']
            print('R938_WARPED_PROJECTION_SHAPE_DIRECTIONS',stage,json.dumps(packed['critical']),packed['directional_counts'],flush=True)
            moved=False
            for k,choice in enumerate(packed['axes']):
                for j,alpha in enumerate(job['full_step_lengths']):
                    trial_h=h;trial_cart=cart
                    if space=='projected':trial_h=h+alpha*np.asarray(choice['d'])
                    else:trial_cart=cart+alpha*np.asarray(choice['d'])
                    port.set_projected(c,patches,trial_h);port.set_cart(trial_cart)
                    trial=trial_h if space=='projected' else trial_cart
                    row=dict(choice=k,alpha=alpha,coefficients=aid(trial));record['trials'].append(row)
                    save(['observe complete changed bridges, tilted ring and stationary partners',stage,k,j])
                    try:full,new=observe('warped-'+str(stage)+'-'+str(k)+'-'+str(j),meshes)
                    except (ValueError,ArithmeticError,FloatingPointError) as err:
                        row['domain_failure']=repr(err);continue
                    checked=host.book.unit('R938_verify_true_nonlinear_mesh_planes_and_diameters',
                        [port.port_id,aid(z),choice['witnesses'],mesh_ids,
                         [[aid(g[k]) for k in ('vertices','faces','piece')] for g in new]],
                        lambda:verify_actual(meshes,new,choice))
                    row['actual_ordered_supports_and_diameter']=checked
                    basechecks=[]
                    for selected_witness,candidates in zip(choice['witnesses'],packed['actual_baseline_witnesses'],strict=True):
                        hit=[r for r in candidates if all(r[k]==selected_witness[k] for k in ('order','index','yaw'))]
                        if len(hit)!=1:raise ValueError('different previous moving source or physical yaw')
                        basechecks.append(hit[0])
                    if not all(v['all_target_triangles']==len(meshes[i]['faces']) for i,v in enumerate(checked)):
                        raise ValueError('missing opposing reference triangles')
                    prior_ratio=min(Fraction(v['lower_ratio']) for v in basechecks)
                    trial_ratio=min(Fraction(v['lower_ratio']) for v in checked)
                    row['original_selected_support']=str(prior_ratio)
                    row['renewed_selected_support']=str(trial_ratio)
                    m=merit(full,new,cfg);score=cost(m)
                    before=[Fraction(t['stats']['PL_ratio_lower']) for t in meshes]
                    after=[Fraction(t['stats']['PL_ratio_lower']) for t in new]
                    orb=all(v>=min(Fraction(3,10),b) for v,b in zip(after,before,strict=True))
                    better=np.max(full['eta'])<np.max(old['eta'])-1.e-8 or np.max(full['geometry'])<np.max(old['geometry'])-1.e-8
                    official=bool(good(full,old,cfg) and orb and better)
                    row.update(original_step_eligible=official,whole=summary(full),both_orbits=list(map(str,after)),score=score,
                               original_failures=measured_failures(full,old,cfg))
                    caps=np.all(m[:5]<=previous[:5]*job['working_increase_caps'])
                    work_better=score<old_cost-1.e-5
                    macro_better=trial_ratio>prior_ratio+Fraction(1,100000) and score<=old_cost+job['macro_working_cost_slack']
                    row['only_working_macro_descent']=bool(caps and macro_better and not official)
                    if not (official or (caps and (work_better or macro_better))):continue
                    h,cart,old,meshes,old_cost=trial_h,trial_cart,full,new,score;moved=True
                    move=dict(stage=stage,choice=k,alpha=alpha,space=space,projected=aid(h),cartesian=aid(cart),whole=summary(old),original_step_eligible=official)
                    res['working_updates'].append(move)
                    if official:res['whole_accepted'].append(move)
                    res.update(warped_controls=h.tolist(),cartesian=cart.tolist(),retained_whole=summary(old))
                    store_grids(meshes);save(['retained finite step',stage,k,j]);break
                if moved:break
            if not moved:
                port.set_projected(c,patches,h);port.set_cart(cart)
                record['all_tested_steps_rejected']=True
                save(['advance to next independent spatial subspace',stage])
        res['complete']=True;save(None)
    except ClockStop:res['clock_limit']=True;save(book['fresh'].next)
    except Exception as err:res['error']=repr(err);save(res.get('stage'));raise
    finally:print('R938_WARPED_SPATIAL_FULL_FACE_FINAL',json.dumps({k:res.get(k) for k in
        ('complete','error','new_units','new_exclusive_seconds','elapsed_science_wall_seconds','retained_whole')}),
        'working_updates',len(res['working_updates']),'original_whole_steps',len(res['whole_accepted']),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('parent','topology','cover','right','donor','donor-info','request','config','schedule'):p.add_argument('--'+k,required=True,type=Path)
    args=p.parse_args();job=read(args.schedule);out=Path('r938-both-spatial-coordinates-whole-shell');out.mkdir(exist_ok=True)
    for path,digest in job['source_sha256'].items():
        if sha256(Path(path).read_bytes()).hexdigest()!=digest:raise ValueError('different source '+path)
    save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        run(args,job,out)


if __name__=='__main__':main()
