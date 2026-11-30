"""Fit the remaining radial and mixed strain with true circle poses on the complete marked shell."""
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
from r938_independent_spatial_fields_at_the_attained_two_bridge_curvature_supports import VERSION as SOURCE,NC
from r938_compact_circle_poses_on_the_angular_length_normalized_physical_bridge import Candidate,VERSION
from r938_positive_height_root_and_outward_angular_registration_on_each_physical_latitude import LAW,L,NODES,KERNEL,angular_clock,EDGE,EXTENSION
from r938_both_cartesian_and_projected_shape_rows_on_every_opposing_face import verify_actual
from r938_true_signed_radial_and_mixed_steps_of_the_complete_latitude_field import proposals
from r938_recover_the_same_two_projected_bridge_controls_and_four_grids import restore,member



from r938_complete_shell_steps_on_independent_spatial_and_projected_bridge_fields import parent,paid_right
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import dataset
from r859_material_two_jets_with_variations import variable


def measured_capacity(path,spec):
    data=path.read_bytes()
    if len(data)!=spec['bytes'] or sha256(data).hexdigest()!=spec['sha256']:
        raise ValueError('different published whole-radius capacity certificate')
    with ZipFile(BytesIO(data)) as arc:
        body=member(arc,'first-bridge-all-radius-angular-capacity.json')
    evidence=json.loads(body)
    if not evidence['complete'] or evidence['fixed_material']!='R938 two curvature buffers' or Fraction(evidence['L'])!=LAW.l:
        raise ValueError('missing positive cover for this fixed metric')
    last=Fraction(0);lower=[];harmonic=[]
    for leaf in evidence['cover']:
        a,b=map(Fraction,leaf['x'])
        if a!=last or b<=a:raise ValueError('gap in capacity certificate')
        lower.append(Fraction(leaf['mean_margin_lower']));harmonic.append(Fraction(leaf['height_second_cosine_lower']))
        last=b
    if last!=LAW.l or min(lower)<=0 or min(harmonic)<=0:raise ValueError('nonpositive or incomplete radial coverage')
    choice=evidence['chosen'];S=(float(Fraction(choice['width'])),int(choice['power']),float(Fraction(choice['linear_fraction'])))
    if not (0<S[0]<=.125 and S[1]>=1 and 0<S[2]<=1):raise ValueError('invalid source radial profile')
    return S,dict(chosen=choice,cells=len(lower),minimum_capacity=str(min(lower)),minimum_harmonic=str(min(harmonic)),
                  archive=spec,member_sha256=sha256(body).hexdigest())


def source_cart(path,z,c,h,initial,mesh):
    with ZipFile(path) as arc:
        state=json.loads(member(arc,'warped-projection-shell-state.json'))
        cart=np.asarray(state['cartesian'],float)
        if cart.shape!=(NC,) or not np.isfinite(cart).all():raise ValueError('invalid retained Cartesian controls')
        if state['retained_whole']:
            for i,g in enumerate(mesh):
                with np.load(BytesIO(member(arc,'warped-projection-mesh-'+str(i)+'.npz')),allow_pickle=False) as arrays:
                    for k,v in [('base_q',z),('correction',c),('parent_polar',initial),('warped_controls',h),
                        ('registered_cartesian',cart),('faces',g['faces']),('vertices',g['vertices'])]:
                        if not np.array_equal(arrays[k],v):raise ValueError('wrong spatial operand '+k)
        stages=[]
        for row in state['stages']:
            trials=row['trials']
            stages.append(dict(stage=row['stage'],space=row['actual_linear_space'],trials=len(trials),
                actual_measured=[dict(alpha=v['alpha'],choice=v['choice'],failures=v.get('original_failures'),
                    domain=v.get('domain_failure'),both_orbits=v.get('both_orbits'),
                    all_faces_and_diameters=v.get('actual_ordered_supports_and_diameter')) for v in trials]))
        print('R938_ORIGINAL_SPATIAL_STAGE_AND_TRIAL_DISPOSITION',json.dumps(stages),flush=True)
        return cart,state['short_radial_supports'],dict(source_cart=aid(cart),
            replaced_first_cartesian=cart[:NC//2].tolist(),retained_second_cartesian=aid(cart[NC//2:]))


def angular_read(port,z,grid):
    d=dataset(port,z,grid,0);A=d['A'];gram=A.transpose(0,2,1)@A
    draw={}
    for name,i,j,ref in [('E',0,0,1.),('F',0,1,0.),('G',1,1,1.)]:
        v=gram[:,i,j]-ref;k=int(np.argmax(abs(v)));it,ip=divmod(k,len(d['p']))
        draw[name]=dict(error=float(v[k]),t=float(d['t'][it]),phi=float(d['p'][ip]))
    ev=np.linalg.eigvalsh(gram);s=np.asarray(port.clock.at(variable(np.asarray(d['t'])[:,None],(1,0,0))).value,float).ravel()-float(EXTENSION)
    samples=[dict(x=float(x),**angular_clock(float(x),port.capacity_spec)[2]) for x in s if EDGE<x<L-EDGE]
    from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
    q,a0,_=unpack(z);amp=port.amplitude(q,a0,0.)
    y=port.meridians(t=d['t'],p=d['p'],a=amp,values=port.split(q)[-1])['six']
    t1,t2=y[2],y[5];sp=np.linalg.norm(t1,axis=-1)
    if not np.all(sp>0):raise ArithmeticError('zero-speed spatial latitude')
    curv=np.linalg.norm(np.cross(t1,t2),axis=-1)/sp**3
    idx=np.flatnonzero((s>=0)&(s<=L))
    gap=[];mismatch=[]
    for i in idx:
        from r938_positive_height_root_and_outward_angular_registration_on_each_physical_latitude import DEN
        R,U,_=LAW.jet(min(LAW.l,max(Fraction(0),Fraction.from_float(float(s[i])))))
        radius=(R.lo+R.hi)/(2*DEN);slope=(U.lo+U.hi)/(2*DEN)
        gap.append(radius*curv[i]-abs(slope))
        mismatch.append(abs(sp[i]/radius-1.))
    gap=np.asarray(gap);i,j=np.unravel_index(np.argmin(gap),gap.shape)
    necessary=dict(sampled_minimum_D_kappa_minus_abs_Dprime=float(gap[i,j]),t=float(d['t'][idx[i]]),
        phi=float(d['p'][j]),maximum_measured_speed_relative_debit=float(np.max(mismatch)),
        exact_ring_class_excluded=False)
    return dict(grid=grid,worst=draw,latitude_curvature_comparison=necessary,min_squared_stretch=float(ev[:,0].min()),max_squared_stretch=float(ev[:,1].max()),
                finite_angular_clock_nodes=NODES,positive_kernel_order=KERNEL,radial_height_roots=samples)


def derivative_debit(port,z,job):
    from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
    from r938_single_cartesian_clock_both_complete_bridge_columns import true_material_time
    from r938_hard_end_cartesian_fields_with_one_positive_clock import limits
    q,ax,_=unpack(z);amp=port.amplitude(q,ax,0.);v=port.split(q)[-1]
    times=[]
    for arm in (0,1):
        a,b=limits(arm);times.extend(true_material_time(port,arm,a+(b-a)*u) for u in (.28,.53,.79))
    t=np.array(times,float);p=np.array([.37,1.18,2.91,4.5])
    c=port.cart.copy();n=np.arange(NC);direction=np.cos(.39+.77*n)
    d=direction.reshape(c.shape);eps=1.e-5
    J=port.shape_jac(t,p,amp,v)
    exact=np.einsum('stpdk,k->stpd',J,direction)
    try:
        port.set_cart(c+eps*d);yp=port.meridians(t,p,amp,v)['six']
        port.set_cart(c-eps*d);ym=port.meridians(t,p,amp,v)['six']
    finally:port.set_cart(c)
    fd=(yp-ym)/(2*eps)
    rel=np.max(abs(fd-exact),axis=(1,2,3))/(1+np.max(abs(exact),axis=(1,2,3)))
    if not np.isfinite(rel).all() or np.max(rel)>2.e-5:
        raise ArithmeticError('physical pose or outer Cartesian directional derivative mismatch: '+repr(rel.tolist()))
    return dict(t=t.tolist(),phi=p.tolist(),step=eps,six_relative_debits=rel.tolist())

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
    h,prior,meshes,info=restore(args.donor,donor,z,c,x,patches,h,meshes,SOURCE,ID)
    if prior is None:raise ValueError('latest spatial source lacks retained meshes')
    parent_control,layout,lineage=source_cart(args.donor,z,c,h,x,meshes)
    cart=parent_control.copy();cart[:NC//2]=0.
    shape,capacity=measured_capacity(args.capacity,job['capacity_parent'])
    old=None
    info.update(lineage)
    print('R938_NEW_LATITUDE_CAPACITY_AND_PHYSICAL_PARENT',json.dumps([capacity,info]),flush=True)
    receipt['retained_outer_shape_source']=info
    req['scope']['active_spatial_input']=VERSION;req['scope']['active_metric_variant']=ID
    book={};start=perf_counter()
    res=dict(world=VERSION,fixed_material=ID,certified_capacity=capacity,finite_registration=dict(nodes=NODES,kernel_order=KERNEL),parent=receipt,base_q=aid(z),base_coefficients=z.tolist(),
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
        port.configure(shape)
        port.initialize(c,patches,h,job['radial_labels']);port.set_cart(cart)
        if port.radial_layout[1]!=layout[1]:raise ValueError('different retained outer radial spline labels')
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
        res['initial_mixed_derivative_debit']=host.book.unit('R938_complete_latitude_pose_and_outer_Cartesian_six_jet_direction',
            [port.port_id,aid(z),'real sine-cosine direction 0.39+0.77j on both hard-end bridges'],lambda:derivative_debit(port,z,job))
        save('independent physical six-jet derivative at the new world')
        res['new_bridge_first_read']=[]
        for g in (0,1):
            value=host.book.unit('R938_angular_normalized_first_bridge_E_F_G_and_implicit_root_on_a_registered_grid',
                [port.port_id,aid(z),g],lambda g=g:angular_read(port,z,g))
            res['new_bridge_first_read'].append(value)
            print('R938_ANGULAR_NORMALIZED_BRIDGE_SIGNED_COMPONENTS',g,json.dumps(value['worst']),flush=True)
            save(['new first bridge read',g])
        old,meshes=observe('base',meshes)
        res['retained_whole']=summary(old);store_grids(meshes);save('both complete initial material meshes')
        reference=merit(old,meshes,cfg);weights=np.asarray(job['working_merit_weights'])
        def cost(v):return float(weights@np.log(v/reference))
        old_cost=cost(reference)
        for stage,space in enumerate(job['spatial_sequence']):
            port.direction_space(space);port.set_projected(c,patches,h);port.set_cart(cart)
            if space!='Cartesian':raise ValueError('unexpected older projection optimizer on the replaced bridge')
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
                save(['no repeat at the same physical controls and identical trial schedule',stage])
                break
        res['last_registered_bridge_read']=[host.book.unit(
            'R938_angular_normalized_first_bridge_E_F_G_and_implicit_root_on_a_registered_grid',
            [port.port_id,aid(z),g],lambda g=g:angular_read(port,z,g)) for g in (0,1)]
        res['complete']=True;save(None)
    except ClockStop:res['clock_limit']=True;save(book['fresh'].next)
    except Exception as err:res['error']=repr(err);save(res.get('stage'));raise
    finally:print('R938_ANGULAR_NORMALIZED_CIRCLE_POSES_FULL_SHELL_FINAL',json.dumps({k:res.get(k) for k in
        ('complete','error','new_units','new_exclusive_seconds','elapsed_science_wall_seconds','retained_whole')}),
        'working_updates',len(res['working_updates']),'original_whole_steps',len(res['whole_accepted']),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('parent','topology','cover','capacity','right','donor','donor-info','request','config','schedule'):p.add_argument('--'+k,required=True,type=Path)
    args=p.parse_args();job=read(args.schedule);out=Path('r938-complete-shell-with-normalized-first-latitudes');out.mkdir(exist_ok=True)
    for path,digest in job['source_sha256'].items():
        if sha256(Path(path).read_bytes()).hexdigest()!=digest:raise ValueError('different source '+path)
    save_json(Path('selected-actual-ray.json'),selected())
    with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers([]),signed_contacts([]),stable_segments([]),driver.checkpoints():
        run(args,job,out)


if __name__=='__main__':main()
