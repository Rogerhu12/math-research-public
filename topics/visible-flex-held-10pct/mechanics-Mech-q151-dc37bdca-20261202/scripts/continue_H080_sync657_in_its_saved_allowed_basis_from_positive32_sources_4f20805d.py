"""Positive32 continuation in the actual saved H080 synchronous 657 allowed basis.

The old natural reference is not recovered. Only the signed W, original physical
columns and separately measured control are used; the 650 model is approximate.

Original coupled proposal/search algebra is retained through exact source
substitutions. Paired work is a compensated finite-precision estimate, not a
rigorous rounding-error enclosure. Old rect8 histories remain explicit donors.
"""
import ast
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
import math
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-sync657-saved-basis-positive32-v1'
FOLDER='saved_basis_positive32_epoch'
PAIR=["scripts/pair_H080_sync657_in_the_saved_allowed_basis_without_a_natural_reference_4f20805d.py","b03722ce5302d45b55d29e84ca44ad70f8da9d1be7a8c30d92c1ba003aa4c3d2"]
DIRECTION=['scripts/contact_phase_fine_trust_4f20805d.py',
           '2bc104bf1ad538264fac8eb68cf0803c2d363c541fc61e753a72257dca464a6a']
AFTER=['scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py',
       '6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed']
SEARCH=['scripts/contact_H040_soft_free270_two_surface_curvature_directions_at_the_measured_2447_field_4f20805d.py',
        '97b83d6d0a7a65a78de6d43850209c1ed84b30b88836e4d0290c38214d5d8114']
TANGENT=['scripts/contact_loaded_tangent_4f20805d.py',
         '5921a92e176f60077a028f27bb7ca49cb5f517e79bf9498430a287fa1f084f8f']
QUALITY=['scripts/contact_H040_return105_measured_model_quality_radius_4f20805d.py',
         'be5a44fa9dc1a4c91d97f971148afdc6f2789293cce3fddb684ac1d323163441']
POLICY=['parameters/contact_H040_return105_measured_model_quality_radius_policy_4f20805d.json',
        'c2a3ee0e1273e3c7cd4aab89dcc7baf5fede7d1c7e9de994f7327e9ccf460ebd']
MODE='shifted Newton with measured shell secants and assembled contact'
INITIAL_RADIUS_POLICY={"schema":"q151-H080-sync657-initial-model-radius-v1","base_radius":1e-8,"original_radius_cap":100,"selection":"max(base,min(original_cap_solve_norm,positive_Cauchy_norm,cap))","nonpositive_or_unavailable_Cauchy":"base_radius","only_new_iteration":48,"first_segment_limit":13,"fallback_segment_limit":13,"fallback":"same direction, absolute alpha bounded by base_radius/direction_norm; original feedback and true rejection required"}
LEGACY_RADIUS=("                if alpha<.5:radius=max(1e-8,radius*.5)\n"
               "                elif alpha==1 and np.linalg.norm(delta)>=.65*radius:radius=min(100.,2*radius)")


def check(ok,message):
    if not ok:raise ValueError(message)


def raw(v):
    return sha256(np.ascontiguousarray(v).tobytes()).hexdigest()


def encoded(v):
    return (json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def plain(v):
    if isinstance(v,np.generic):return plain(v.item())
    if isinstance(v,dict):return {str(k):plain(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [plain(x) for x in v]
    if v is None or isinstance(v,(str,bool,int)):return v
    if isinstance(v,float):
        check(math.isfinite(v),'Nonfinite scalar record');return v
    raise TypeError('Unregistered JSON value '+type(v).__name__)


def save(path,v,immutable=False):
    body=encoded(plain(v));check(len(body)<100000,'Oversized whole epoch JSON')
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    if immutable and path.exists():
        check(path.read_bytes()==body,'Changed immutable epoch record '+path.name);return
    tmp=path.with_suffix('.tmp');tmp.write_bytes(body);tmp.replace(path)


def ref(path,root):
    path=Path(path);root=Path(root)
    check(path.resolve().is_relative_to(root.resolve()),'Member escaped the epoch')
    body=path.read_bytes()
    return [path.relative_to(root).as_posix(),len(body),sha256(body).hexdigest()]


def checked_bytes(root,r):
    path=Path(r[0])
    check(not path.is_absolute() and '..' not in path.parts and path.as_posix()==r[0],'Unsafe epoch member')
    body=(root/path).read_bytes()
    check(len(body)==r[1] and sha256(body).hexdigest()==r[2],'Different epoch member '+r[0])
    return body


def once(body,old,new):
    check(body.count(old)==1,'Different unique original source line '+old)
    return body.replace(old,new)


def named(root,r):
    with np.load(BytesIO(checked_bytes(root,r)),allow_pickle=False) as z:
        m=json.loads(z['metadata'].item())
        arrays={k:z[k].copy() for k in z.files if k!='metadata'}
    check(isinstance(m['payload'],dict) and
          m['payload']=={k:raw(v) for k,v in arrays.items()},'Different named epoch payload')
    return m,arrays


def content_arrays(root,folder,owner,arrays):
    meta=dict(owner=owner,payload={k:raw(v) for k,v in arrays.items()})
    target=root/folder;target.mkdir(parents=True,exist_ok=True)
    index=target/('record_'+sha256(encoded(meta)).hexdigest()+'.json')
    if index.exists():
        old=json.loads(index.read_bytes());m,vs=named(root,old['source'])
        check(m==meta and set(vs)==set(arrays) and all(np.array_equal(vs[k],v) for k,v in arrays.items()),
              'Different immutable array transaction')
        return old['source']
    temp=target/'writing.tmp'
    with temp.open('wb') as f:np.savez_compressed(f,metadata=np.array(encoded(meta).decode()),**arrays)
    body=temp.read_bytes();check(len(body)<5000000,'Oversized array container')
    dest=target/(sha256(body).hexdigest()+'.npz')
    if dest.exists():
        check(dest.read_bytes()==body,'Changed content-addressed array');temp.unlink()
    else:temp.replace(dest)
    result=ref(dest,root)
    save(index,dict(source=result),True)
    return result


def original_update(inner):
    source=inspect.getsource(inner.native.ORIGINAL_AFTER)
    tree=ast.parse(source)
    nodes=[n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='update']
    check(len(nodes)==1,'Different original shell secant update')
    import textwrap
    body=textwrap.dedent(ast.get_source_segment(source,nodes[0]))
    env=dict(inner.native.ORIGINAL_AFTER.__globals__)
    exec(compile(body,str(BASE/AFTER[0])+'::original_shell_secant','exec'),env)
    return env['update']


def selected_value(inner,root,data,order=32):
    row=data['orders'][str(order)];obs=row['actual']
    folder=root/row['storage']
    return (obs['total_potential_J']*1000,
            inner.physical.array(folder,row['arrays']['projected_total'],652),obs,
            inner.physical.array(folder,row['arrays']['shell_gradient'],657))


def anchored_positive_sources(a,p,inner,original,completed,ctrl,root,x,d):
    """Reuse signed material sums; read the actual new control twice at this same point."""
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    old=json.loads(original.prior.signed(p['received']))
    path=root/'initial_positive_sources.json'
    if path.exists():
        initial=json.loads(path.read_bytes())
        check(initial['point']==[raw(x),raw(d)] and initial['operator']==ctrl.operator_identity and
              initial['completed_observation']==p['completed_actual'] and
              initial['new_material_integrations']==0 and initial['natural_reference'] is None,
              'Different already committed initial material/control source')
        for n in ('16','32'):
            check(initial['orders'][n]['historical_source']==completed['actual']['positive_sources']['orders'][n],
                  'Changed original completed source')
            value=selected_value(inner,root,initial,int(n))
            check(value[2]['operator_identity']==ctrl.operator_identity and
                  (value[2]['x_sha256'],value[2]['d_sha256'])==(raw(x),raw(d)),
                  'Different preserved initial live control')
            named(root,initial['contact_replays'][n]['arrays'])
        return initial
    initial=dict(point=[raw(x),raw(d)],operator=ctrl.operator_identity,orders={},contact_replays={},
        selected_order=32,meridional_spans=95,completed_observation=p['completed_actual'],
        uniform_source=old['current_sources']['g5t512']['uniform'],
        original_row0_source=old['current_sources']['g5t512']['rectangles'],
        new_material_integrations=0,natural_reference=None,
        source_shell_energy_and_gradient_reused=True,old_observations_relabelled=False)
    close=lambda lhs,rhs:bool(np.allclose(lhs,rhs,rtol=2e-7,atol=2e-8))
    for n,item in completed['actual']['positive_sources']['orders'].items():
        check(n in ('16','32'),'Unregistered completed source order')
        where=completed['vector_root']/original.FOLDER/'g5t512'/('order_'+n)
        old_obs=item['actual']
        gs=inner.physical.array(where,item['arrays']['shell_gradient'],657)
        old_projection=inner.physical.array(where,item['arrays']['projected_total'],652)
        check((old_obs['x_sha256'],old_obs['d_sha256'],old_obs['source_rule'])==
              (raw(x),raw(d),'g5t512_rect'+n),'Completed source belongs to a different physical point')
        historical=root/'historical_initial'/'g5t512'/('order_'+n)
        historical.mkdir(parents=True,exist_ok=True)
        for key in ('shell_gradient','projected_total'):
            r=item['arrays'][key];body=(where/r['path']).read_bytes()
            check(sha256(body).hexdigest()==r['npz_sha256'],'Different signed completed source container')
            dest=historical/r['path'];dest.parent.mkdir(parents=True,exist_ok=True)
            if dest.exists():check(dest.read_bytes()==body,'Changed retained original source container')
            else:dest.write_bytes(body)
        local=ShellRule(None,'g5t512_rect'+n)
        fields={key:old_obs[key] for key in ('membrane_J','bending_J','shell_J')}
        local.bind_signed(x,1000*old_obs['shell_J'],gs,fields)
        calls=[];real=ctrl.cp.value
        def capture(*args,**kwargs):
            value=real(*args,**kwargs)
            calls.append((float(value[0]),value[1].copy(),value[2].copy()))
            return value
        with patch.object(ctrl.cp,'value',capture):
            live=ctrl.read(local,x,d)
            repeated=ctrl.read(local,x,d)
        check(local.traversals==0 and len(calls)==2,'The initial replay must not traverse material tiles')
        ec,gc,gd=calls[0];ec2,gc2,gd2=calls[1]
        physical=gs+gc;travel=gd+ctrl.stiffness*d
        physical2=gs+gc2;travel2=gd2+ctrl.stiffness*d
        check(np.array_equal(live[1],np.r_[ctrl.W.T@physical,travel]) and
              np.array_equal(repeated[1],np.r_[ctrl.W.T@physical2,travel2]),
              'Different actual same-point TOTAL assembly')
        keys=('total_potential_J','contact_J','finger_J','finger_N','finger_travel_mm',
              'projected_C_mm','projected_S_mm','amplitude_ratio',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
        comparisons={key:dict(historical=old_obs[key],live=live[2][key],
            maximum_absolute_difference=float(np.max(abs(np.asarray(live[2][key])-np.asarray(old_obs[key])))),
            within_original_same_point_tolerance=close(live[2][key],old_obs[key])) for key in keys}
        check(live[2]['proper_pose'] and live[2]['constraint_residual']<1e-7 and
              all(row['within_original_same_point_tolerance'] for row in comparisons.values()) and
              close(live[1],old_projection),
              'Different physical field or contact at the signed material anchor')
        check(repeated[2]['proper_pose'] and repeated[2]['constraint_residual']<1e-7 and
              close(live[1],repeated[1]) and close(gc,gc2) and close(gd,gd2) and
              close(live[0],repeated[0]),'The repeated same-point control did not replay')
        owner=dict(role='Actual new-control same-point replay, with original material sums bound without traversal',
            point=[raw(x),raw(d)],operator=ctrl.operator_identity,completed=p['completed_actual'],
            source_rule=local.name,W=raw(ctrl.W),A=raw(ctrl.A),natural_reference=None)
        arrays=content_arrays(root,Path('initial_contact'),owner,
            dict(x=x,d=d,shell_gradient=gs,historical_projected=old_projection,
                 contact_gradient=gc,contact_travel=gd,physical_total=physical,travel_total=travel,projected=live[1],
                 repeated_contact_gradient=gc2,repeated_contact_travel=gd2,
                 repeated_physical_total=physical2,repeated_travel_total=travel2,repeated_projected=repeated[1]))
        target=root/'initial'/'g5t512'/('order_'+n);target.mkdir(parents=True,exist_ok=True)
        refs=preserve_arrays(target,dict(shell_gradient=gs,projected_total=live[1]))
        initial['orders'][n]=dict(actual=live[2],allowed=ctrl.allowed(live[2]),arrays=refs,
            storage=target.relative_to(root).as_posix(),historical_source=item,
            historical_storage=historical.relative_to(root).as_posix())
        initial['contact_replays'][n]=dict(arrays=arrays,live=live[2],repeated=repeated[2],
            live_total_potential_Nmm=float(live[0]),repeated_total_potential_Nmm=float(repeated[0]),
            live_contact_Nmm=ec,repeated_contact_Nmm=ec2,
            source_shell_Nmm=1000*old_obs['shell_J'],spring_Nmm=.5*ctrl.stiffness*float(d@d),
            material_traversals=local.traversals,contact_reads=len(calls),
            historical_projected_max_abs_difference_Nmm=float(np.max(abs(live[1]-old_projection))),
            repeated_projected_max_abs_difference_Nmm=float(np.max(abs(live[1]-repeated[1]))),
            historical_observable_comparisons=comparisons,
            same_point_tolerance_source=p['same_point_tolerance_source'],
            relative_tolerance=2e-7,absolute_tolerance=2e-8,
            scope='Only this signed initial point; future trials retain the original acceptance checks.')
    save(path,initial,True)
    return initial


def seeded_initial(a,p,inner,original,old_doc,restore,completed,ctrl):
    x,d,row,base,g,owner,cm,ee,gg,cc,old_proj=original.retained_current(inner,a.out,old_doc,restore)
    check(ctrl.W.shape==(657,650) and ctrl.A.shape==(7,657) and ctrl.soft and
          (ctrl.p.h,ctrl.p.gap,ctrl.p.end,ctrl.p.gtol,ctrl.stiffness)==(.8,'compliant','sync',2.e-5,1.) and
          raw(ctrl.W)==old_doc['registered_geometry_and_frame']['frame']['W'] and
          ctrl.shell._reference is None,
          'Different actual saved projection, springs or original scientific gate')
    meta,(xx,dd,S,Y)=original.arrays(inner,a.out,old_doc['accepted_state']['source'],
        ('x','d','secant_s','secant_y'),[(657,),(2,),(48,650),(48,650)])
    check(meta['radius']==1.e-8 and np.array_equal(xx,x) and np.array_equal(dd,d),
          'Different actual inherited radius or accepted point')
    root=a.out/FOLDER;root.mkdir(parents=True,exist_ok=True)
    initial=anchored_positive_sources(a,p,inner,original,completed,ctrl,root,x,d)
    value=selected_value(inner,root,initial)
    proposal=old_doc['registered_geometry_and_frame']['registration']['proposal_model']
    identity=json.loads(original.member(a.out,proposal['source']))
    retirement_path=root/'retired_rect8_pending_i48.json'
    seed_owner=dict(role='Initial approximate shell model; original signed proposal plus 48 chronological rect8 SHELL secants.',
        proposal=proposal,proposal_identity=identity,accepted_source=old_doc['accepted_state']['source'],
        secants_used_once=48,old_total_pairs_used=0,current_exact_hessian=False,natural_reference=False)
    if retirement_path.exists():
        retirement=json.loads(retirement_path.read_bytes());seed=retirement['old_shell_seed']
        hm,hv=named(root,seed['matrix']);pm,pv=named(root,seed['donor_pairs'])
        check(hm['owner']==pm['owner']==seed_owner and np.array_equal(pv['old_shell_s'],S) and
              np.array_equal(pv['old_shell_y'],Y) and hv['H'].shape==(650,650),
              'Different already committed approximate model or donated shell secants')
        donor=hv['H']
    else:
        H=original.values(inner,a.out,proposal['arrays']['H'],(650,650))
        check(np.array_equal(H,H.T),'Different original symmetric shell proposal')
        donor=H.copy();update=original_update(inner)
        for s,y in zip(S,Y,strict=True):donor=update(donor,s,y)
        seed=dict(matrix=content_arrays(root,Path('seed'),seed_owner,dict(H=donor)),
            donor_pairs=content_arrays(root,Path('seed'),seed_owner,dict(old_shell_s=S,old_shell_y=Y)),
            original_base=proposal,old_updates_used_once=48)
    projection=content_arrays(root,Path('frame'),
        dict(epoch=SCHEMA,operator=ctrl.operator_identity,natural_reference=None,
             physical_model=ctrl.physical_model,original_W=old_doc['registered_geometry_and_frame']['frame']['W']),
        dict(W=ctrl.W,A=ctrl.A))
    save(root/'actual_physical_frame.json',dict(source=projection,physical_model=ctrl.physical_model,
        operator=ctrl.operator_identity,reference_inputs=ctrl.reference_inputs,
        historical_frame=old_doc['registered_geometry_and_frame'],natural_reference=None,
        original_W_raw_verified=True,original_A_or_H0_recreated=False),True)
    retirement=dict(schema=SCHEMA+'/retired-source',old_archive=restore['archive'],old_restore=p['restore'],
        old_current_point=p['current_point'],accepted_count=48,inventory_sha256=p['retained_inventory_sha256'],
        immutable_members=740,retired_pending_iteration=48,
        reason='A separately registered physical-source entry with original W starts positive32 paired work at the same accepted point.',
        old_pending_integration_not_relabelled=True,old_decisions_not_revised=True,
        old_history_energy_differences_are_paired_evidence=False,
        completed_positive_sources=p['completed_actual'],initial_radius=meta['radius'],
        fresh_total_history_count=0,old_shell_seed=seed,natural_reference=None,
        original_W_retained=True,old_A_H0_not_fabricated=True)
    save(retirement_path,retirement,True)
    return SimpleNamespace(root=root,x=x,d=d,meta=meta,H=donor,seed=seed,initial=initial,value=value,
                           owner=owner,row=row,uniform=base,uniform_g=g)


class Epoch:
    def __init__(self,a,p,inner,original,doc,restore,completed,ctrl,make,sites,guard,request):
        self.a,self.p,self.inner,self.original=a,p,inner,original
        self.ctrl,self.make,self.sites,self.guard=ctrl,make,sites,guard
        self.request=request;self.pair=original.prior.script(PAIR)
        check(p['initial_radius_policy']==INITIAL_RADIUS_POLICY,'Different registered initial scale or fallback policy')
        self.quality=original.prior.script(QUALITY);self.policy=self.quality.policy()
        for signed in (DIRECTION,AFTER,SEARCH,TANGENT,POLICY):original.prior.signed(signed)
        self.initial=seeded_initial(a,p,inner,original,doc,restore,completed,ctrl)
        self.root=self.initial.root
        self.epoch=dict(schema=SCHEMA,entry=p['entry'],plan=request,paired_helper=PAIR,
            primary='g5t512_rect32',adjacent='g5t512_rect16',current_source=p['completed_actual'],
            physical_frame=dict(W=raw(ctrl.W),A=raw(ctrl.A),H0=None),
            historical_frame=doc['registered_geometry_and_frame']['frame'],natural_reference=None,
            operator=ctrl.operator_identity,retained_archive=restore['archive'],initial_point=p['current_point'])
        self.context=None;self.measurements={};self.coupled=None
        self.original_history=doc['accepted_updates']
        self.initialize_state()


    def radius_choice(self):
        path=self.root/'initial_model_radius.json'
        if not path.exists():return None
        row=json.loads(path.read_bytes())
        check(row['schema']==SCHEMA+'/initial-model-radius' and row['policy']==INITIAL_RADIUS_POLICY and
              row['epoch']==self.epoch and row['point']==self.p['current_point'] and
              row['gradient']==raw(self.initial.value[1]) and
              row['base_radius']==INITIAL_RADIUS_POLICY['base_radius'] and
              row['source_order']==32 and 1.e-8<=row['selected_radius']<=100.,
              'Different committed initial search scale')
        meta,values=named(self.root,row['arrays'])
        check(meta['owner']==row['owner'] and raw(values['matrix'])==row['matrix'] and
              np.array_equal(values['gradient'],self.initial.value[1]),
              'Different initial-scale model or source')
        return row

    def install_initial_radius(self,row):
        path=self.root/'accepted_material_field.npz'
        with np.load(path,allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            x,d,S,Y=[f[k].copy() for k in ('x','d','secant_s','secant_y')]
        check(meta['history']==self.original_history and len(meta['history'])==48 and
              [raw(x),raw(d)]==self.p['current_point'] and S.shape==Y.shape==(0,650) and
              meta['origin']==self.p['completed_actual_member'][2] and meta['plan']==self.request[1] and
              meta['payload']==[raw(v) for v in (x,d,S,Y)] and
              meta['radius'] in (row['base_radius'],row['selected_radius']),
              'Initial search radius cannot replace a different field or an accepted update')
        if meta['radius']!=row['selected_radius']:
            check(not (self.root/'surface_search'/'48'/'direction.npz').exists(),
                  'An existing direction cannot change radius')
            meta['radius']=row['selected_radius']
            tmp=path.with_suffix('.radius.tmp')
            with tmp.open('wb') as f:
                np.savez(f,metadata=np.array(json.dumps(meta)),x=x,d=d,secant_s=S,secant_y=Y)
            tmp.replace(path)
        self.resumed=dict(metadata=meta,x=x,d=d,S=S,Y=Y)
        return row['selected_radius']

    def choose_initial_radius(self,i,x,d,v,h,radius):
        if i!=48:return radius
        recorded=self.radius_choice()
        if recorded is not None:
            _,saved=named(self.root,recorded['arrays'])
            check(h.shape==saved['matrix'].shape==(652,652),'Different committed initial model shape')
            h[:]=saved['matrix']
            check(raw(h)==recorded['matrix'],'Changed committed initial model at direction construction')
            return self.install_initial_radius(recorded)
        check(radius==1.e-8 and [raw(x),raw(d)]==self.p['current_point'] and
              raw(v[1])==raw(self.initial.value[1]) and
              not (self.root/'surface_search'/'48'/'direction.npz').exists(),
              'Initial model scale applies only before the first new direction')
        check(h.shape==(652,652) and np.isfinite(h).all() and np.isfinite(v[1]).all(),
              'Different complete actual coupled model')
        method=self.original.prior.script(DIRECTION)
        gradient=v[1];empty=np.empty((0,),dtype=float)
        capped=empty.copy();cauchy=empty.copy();shift=None;cap_norm=None;cauchy_norm=None
        curvature=None;error=None;selected=radius;available=False
        try:
            with np.errstate(over='raise',invalid='raise',divide='raise'):
                capped,shift=method.direction(h,gradient,100.)
                cap_norm=float(np.linalg.norm(capped))
                sym=(h+h.T)*.5
                gg=float(gradient@gradient);curvature=float(gradient@(sym@gradient))
                if np.isfinite(gg) and gg>0 and np.isfinite(curvature) and curvature>0:
                    cauchy=-gradient*(gg/curvature)
                    cauchy_norm=float(np.linalg.norm(cauchy))
                    if (np.isfinite(cauchy).all() and np.isfinite(cauchy_norm) and cauchy_norm>0 and
                            np.isfinite(cap_norm) and cap_norm>0):
                        selected=max(radius,min(cap_norm,cauchy_norm,100.));available=True
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            error=dict(type=type(exc).__name__,message=str(exc))
        if not available:selected=radius
        if not np.isfinite(capped).all():capped=empty.copy()
        if not np.isfinite(cauchy).all():cauchy=empty.copy()
        def detail(step):
            if step.shape!=(652,):return None
            with np.errstate(over='ignore',invalid='ignore'):
                slope=float(step@gradient);q=float(step@(h@step));prediction=-slope-.5*q
                physical=self.ctrl.W@step[:650]
                scalars=[float(np.linalg.norm(step)),slope,q,prediction,
                         float(np.linalg.norm(physical)),float(np.max(abs(physical))),
                         float(np.linalg.norm(step[-2:]))]
            if not np.isfinite(scalars).all():return dict(finite_scalar_diagnostics=False)
            return dict(finite_scalar_diagnostics=True,norm=scalars[0],slope_Nmm=slope,
                model_quadratic_Nmm=q,predicted_decrease_Nmm=prediction,
                physical_coefficient_l2=scalars[4],physical_coefficient_max_abs=scalars[5],
                finger_travel_increment_l2_mm=scalars[6])
        owner=dict(epoch=self.epoch,i=48,point=self.p['current_point'],gradient=raw(gradient),
                   matrix=raw(h),base_radius=radius,source_order=32,policy=INITIAL_RADIUS_POLICY)
        record=content_arrays(self.root,Path('initial_radius_model'),owner,
            dict(matrix=h,gradient=gradient,at_original_cap=capped,cauchy=cauchy))
        row=dict(schema=SCHEMA+'/initial-model-radius',policy=INITIAL_RADIUS_POLICY,epoch=self.epoch,
            point=self.p['current_point'],gradient=raw(gradient),matrix=raw(h),owner=owner,arrays=record,
            base_radius=radius,selected_radius=float(selected),candidate_available=available,
            source_order=32,original_cap_shift=float(shift) if shift is not None and np.isfinite(shift) else None,
            original_cap_norm=cap_norm if cap_norm is not None and np.isfinite(cap_norm) else None,
            Cauchy_norm=cauchy_norm if cauchy_norm is not None and np.isfinite(cauchy_norm) else None,
            Cauchy_denominator=curvature if curvature is not None and np.isfinite(curvature) else None,
            capped_model_step=detail(capped),Cauchy_model_step=detail(cauchy),diagnostic_error=error,
            model_role='Approximate shell plus current assembled contact and springs; not natural H0 or a measured work difference',
            selection_is_a_search_setting=True,new_material_traversals=0,
            actual_direction_still_uses_original_solver_at_selected_radius=True,
            paired_Armijo_and_original_scientific_gates_unchanged=True)
        save(self.root/'initial_model_radius.json',row,True)
        return self.install_initial_radius(row)

    def fallback_eligible(self,i):
        if i!=48:return False
        choice=self.radius_choice()
        return choice is not None and choice['selected_radius']>choice['base_radius']

    def record_unmeasured_rejection(self,i,alpha,x,d,nx,nd,delta,kind,pose=None,constraint=None,error=None):
        check(kind in ('pose','original_material_exception'),'Unknown original trial rejection')
        row=dict(schema=SCHEMA+'/unmeasured-rejection',epoch=self.epoch,i=i,alpha=float(alpha),
            parent=[raw(x),raw(d)],trial=[raw(nx),raw(nd)],delta=raw(delta),kind=kind,
            pose=(dict(proper_pose=bool(pose['proper_pose'])) if pose is not None else None),
            constraint_residual=constraint,error=error,accepted=False,
            original_gate_unchanged=True,material_trial_not_declared_complete=True)
        save(self.root/'surface_search'/str(i)/('unmeasured_rejection_'+float(alpha).hex()+'.json'),row,True)

    def start_small_step_segment(self,i,x,d,delta,next_alpha,attempts):
        check(i==48 and self.fallback_eligible(i) and len(attempts)==13,
              'Fallback may only follow the original initial thirteen trial lengths')
        evidence=[]
        for attempt in attempts:
            alpha=attempt['alpha'];where=self.root/'surface_search'/str(i)
            trial=where/('trial_'+float(alpha).hex()+'.npz')
            tm,ta=named(self.root,ref(trial,self.root))
            check(tm['parent']==raw(x) and tm['travel']==raw(d) and tm['delta']==raw(delta) and
                  tm['alpha']==alpha and [raw(ta['x']),raw(ta['d'])]==attempt['point'],
                  'Different first-segment actual trial')
            decision=where/('decision_'+float(alpha).hex()+'.json')
            missing=where/('unmeasured_rejection_'+float(alpha).hex()+'.json')
            source=decision if decision.exists() else missing
            check(source.exists(),'A partial or pending first-segment trial cannot start fallback')
            row=json.loads(source.read_bytes())
            check(row['epoch']==self.epoch and row['accepted'] is False and row['alpha']==alpha and
                  row['parent']==[raw(x),raw(d)] and row['trial']==attempt['point'] and row['delta']==raw(delta),
                  'Fallback cannot supersede an accepted trial or a different measured point')
            evidence.append(dict(alpha=alpha,point=attempt['point'],trial=ref(trial,self.root),
                                 rejection=ref(source,self.root)))
        norm=float(np.linalg.norm(delta));choice=self.radius_choice()
        check(np.isfinite(norm) and norm>0,'Invalid stored direction for fallback')
        start=min(float(next_alpha),choice['base_radius']/norm)
        if not np.isfinite(start) or start<=0:return None
        check(start<attempts[-1]['alpha'] and start*norm<=choice['base_radius']*(1+8*np.finfo(float).eps),
              'Fallback is not the registered smaller same-direction step scale')
        row=dict(schema=SCHEMA+'/initial-radius-fallback',epoch=self.epoch,i=i,
            parent=[raw(x),raw(d)],delta=raw(delta),direction_norm=norm,
            initial_radius_source=ref(self.root/'initial_model_radius.json',self.root),
            selected_radius=choice['selected_radius'],base_radius=choice['base_radius'],
            alpha_after_first_segment=float(next_alpha),starting_alpha=start,
            first_segment=evidence,fallback_limit=13,
            scope='Absolute alpha on the same saved direction; at most the original1e-8 norm scale, not a newly solved secular direction')
        path=self.root/'initial_radius_fallback.json'
        save(path,row,True)
        return row['starting_alpha']


    def initialize_state(self):
        path=self.root/'accepted_material_field.npz'
        if not path.exists():
            S=np.empty((0,650));Y=S.copy()
            meta=dict(origin=self.p['completed_actual_member'][2],plan=self.request[1],
                payload=[raw(v) for v in (self.initial.x,self.initial.d,S,Y)],
                history=self.original_history,radius=self.initial.meta['radius'])
            temp=path.with_suffix('.tmp')
            with temp.open('wb') as f:
                np.savez(f,metadata=np.array(json.dumps(meta)),x=self.initial.x,d=self.initial.d,
                         secant_s=S,secant_y=Y)
            temp.replace(path)
        with np.load(path,allow_pickle=False) as z:
            m=json.loads(z['metadata'].item());x,d,S,Y=[z[k].copy() for k in ('x','d','secant_s','secant_y')]
        count=len(m['history'])-48
        check(m['origin']==self.p['completed_actual_member'][2] and m['plan']==self.request[1] and
              m['history'][:48]==self.original_history and count>=0 and S.shape==Y.shape==(count,650) and
              m['payload']==[raw(v) for v in (x,d,S,Y)] and
              all(np.isfinite(v).all() for v in (x,d,S,Y)), 'Different new-epoch accepted checkpoint')
        self.resumed=dict(metadata=m,x=x,d=d,S=S,Y=Y)
        if count:
            update=json.loads((self.root/'accepted_updates'/(str(47+count)+'.json')).read_bytes())
            data=json.loads(checked_bytes(self.root,update['source_record']))
            check(data['point']==[raw(x),raw(d)],'Different resumed accepted material point')
            self.measurements[tuple(data['point'])]=data
        else:
            choice=self.radius_choice()
            check([raw(x),raw(d)]==self.p['current_point'] and
                  m['radius'] in ((1.e-8,choice['selected_radius']) if choice is not None else (1.e-8,)),
                  'Different initial new-source field or radius')
            if choice is not None:self.install_initial_radius(choice)

    def source(self,xx,dd):
        key=(raw(xx),raw(dd))
        if key==tuple(self.p['current_point']):
            return self.initial.initial,self.initial.value
        data=self.measurements.get(key)
        if data is not None and self.context and self.context['trial']==list(key):
            expected={k:self.context[k] for k in ('i','alpha','parent','trial','delta')}
            if data.get('trial_owner')!=expected:data=None
        if data is None:
            check(self.context and self.context['trial']==list(key),'Missing explicit paired parent')
            data=self.evaluate(self.context)
            self.measurements[key]=data
        return data,selected_value(self.inner,self.root,data)

    def measure(self,x,d,order):
        check(order==5,'The optimizer may only consume the registered primary source')
        return self.source(x,d)

    def activate(self,i,x,d,delta,alpha,nx,nd):
        self.context=dict(i=int(i),alpha=float(alpha),parent=[raw(x),raw(d)],trial=[raw(nx),raw(nd)],
            delta=raw(delta),x=x.copy(),d=d.copy(),nx=nx.copy(),nd=nd.copy())
        return nx,nd

    def measure_file(self,i,alpha):
        return self.root/'paired_trials'/str(i)/('trial_'+float(alpha).hex()+'.json')

    def has_measure(self,i,alpha):
        return self.measure_file(i,alpha).is_file()

    def evaluate(self,context):
        i,alpha=context['i'],context['alpha']
        path=self.measure_file(i,alpha)
        ownership={k:context[k] for k in ('i','alpha','parent','trial','delta')}
        if path.exists():
            data=json.loads(path.read_bytes())
            check(data['epoch']==self.epoch and data['trial_owner']==ownership,'Different saved paired trial owner')
            for name in ('uniform_checkpoint','rectangle_checkpoint'):
                checked_bytes(self.root,data[name])
            self.verify_point(data,context['nx'],context['nd'])
            return data
        x,d,nx,nd=[context[k] for k in ('x','d','nx','nd')]
        guard=self.guard;guard();rule=self.make(5)
        try:
            check(rule.name=='g5t512' and rule.stream.foot.patches==self.sites and
                  rule.stream.size==657,'Different original material schedule')
            uniform=self.pair.uniform_pair(self.root,self.ctrl,rule,x,d,nx,nd,self.epoch,guard)
            _,_,base=self.ctrl.read(rule,nx,nd)
            rectangles=self.pair.rectangle_pair(self.root,self.ctrl,rule,x,d,nx,nd,base,
                uniform['gradient'],self.sites,guard,self.epoch,[16,32],uniform)
            contact=self.pair.contact_and_springs(self.ctrl,x,d,nx,nd)
            totals={str(n):self.pair.total_work(rectangles,contact,n) for n in (16,32)}
            parent_data,parent=self.source(x,d)
            result=rectangles['endpoint_sources']
            sourcebase=(self.root/rectangles['checkpoint']['path']).parent
            orders={}
            for n,item in result['orders'].items():
                folder=sourcebase/('order_'+n)
                orders[n]=dict(item,storage=folder.relative_to(self.root).as_posix())
                totals[n]['ordinary_energy_difference_Nmm']=(1000*item['actual']['total_potential_J']-
                    1000*parent_data['orders'][n]['actual']['total_potential_J'])
            u=uniform['checkpoint'];r=rectangles['checkpoint']
            data=dict(schema=SCHEMA+'/paired-trial',epoch=self.epoch,trial_owner=ownership,point=ownership['trial'],
                orders=orders,uniform=base,meridional_spans=95,
                uniform_checkpoint=[u['path'],u['bytes'],u['sha256']],
                rectangle_checkpoint=[r['path'],r['bytes'],r['sha256']],
                uniform_owner=uniform['owner'],uniform_work_raw=uniform['work_payload_sha256'],
                rectangle_work_raw=rectangles['work_payload_sha256'],
                shell_work_terms_Nmm=rectangles['shell_work_terms_Nmm'],contact_and_springs=contact,
                paired_totals=totals,rounding_error_bound=None,
                accumulator_second_row='Neumaier compensation, not an error bound',
                initial_uniform_reused=False,existing_trial_owner_relabelled=False)
            self.verify_point(data,nx,nd)
            save(path,data,True)
            return data
        finally:rule.stream.close()

    def verify_point(self,data,x,d):
        for n in ('16','32'):
            value=selected_value(self.inner,self.root,data,int(n))
            obs=value[2]
            check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                  (raw(x),raw(d),self.ctrl.operator_identity,'g5t512_rect'+n),
                  'Different measured paired endpoint source')
            check(np.isfinite(value[1]).all(),'Nonfinite original projected force')

    def paired(self,i,alpha,x,d,nx,nd):
        data=json.loads(self.measure_file(i,alpha).read_bytes())
        owner=data['trial_owner']
        check(owner['i']==i and owner['alpha']==alpha and owner['parent']==[raw(x),raw(d)] and
              owner['trial']==[raw(nx),raw(nd)] and data['epoch']==self.epoch,
              'Different paired-work decision endpoints')
        return data['paired_totals']['32']['paired_work_Nmm']

    def model(self,owner,h,delta,shift):
        check(h.shape==(652,652) and np.isfinite(h).all(),'Different complete coupled model')
        curvature=float(delta@(h@delta))
        matrix=content_arrays(self.root,Path('proposal_inputs'),dict(epoch=self.epoch,owner=owner,
            approximation='Original saved shell proposal and donated rect8 SHELL secants, then new32 SHELL updates, plus current assembled contact and springs',
            original_seed=self.initial.seed,source_order=32,shift_method=DIRECTION),
            dict(matrix=h,g=self.source(self.coupled['x'],self.coupled['d'])[1][1],delta=delta))
        return dict(schema=SCHEMA+'/coupled-proposal',epoch=self.epoch,mode=MODE,
            matrix=matrix,matrix_shape=[652,652],matrix_sha256=raw(h),
            delta=raw(delta),g=owner['g'],shift=float(shift),radius=owner['radius'],
            norm=float(np.linalg.norm(delta)),slope_Nmm=float(delta@self.source(self.coupled['x'],self.coupled['d'])[1][1]),
            curvature_Nmm=curvature if math.isfinite(curvature) else None,original_seed=self.initial.seed,
            exact_current_hessian=False,new_material_hessian_integrations=0)

    def before_direction(self,i,x,d,v,h,radius):
        self.coupled=dict(i=int(i),x=x.copy(),d=d.copy(),g=raw(v[1]))
        return self.choose_initial_radius(i,x,d,v,h,radius)

    def decision(self,i,alpha,x,d,nx,nd,v,other,delta,slope,ok):
        path=self.root/'surface_search'/str(i)/'direction.npz'
        with np.load(path,allow_pickle=False) as z:
            direction=json.loads(z['metadata'].item())
        model=direction['positive32_coupled_model']
        check(model['epoch']==self.epoch and model['delta']==raw(delta) and
              model['g']==raw(v[1]) and model['radius']==direction['radius'],
              'Different committed direction model or live source')
        work=self.paired(i,alpha,x,d,nx,nd)
        q=self.quality.scalar_model(alpha,slope,model['curvature_Nmm'],0.,work)
        next_radius,reason=(self.quality.quality_radius(self.policy,MODE,alpha,model['norm'],
                             direction['radius'],q) if ok else (None,None))
        row=dict(schema=SCHEMA+'/decision',i=i,alpha=alpha,epoch=self.epoch,parent=[raw(x),raw(d)],
            trial=[raw(nx),raw(nd)],delta=raw(delta),parent_g=raw(v[1]),trial_g=raw(other[1]),
            slope_Nmm=float(slope),armijo_work_Nmm=1.e-4*alpha*slope,paired_work_Nmm=work,
            ordinary_energy_difference_Nmm=other[0]-v[0],accepted=bool(ok),
            source_record=ref(self.measure_file(i,alpha),self.root),model=ref(path,self.root),
            model_prediction=q,previous_radius=direction['radius'],next_radius=next_radius,reason=reason,
            radius_policy=POLICY,rounding_error_bound=None)
        save(self.root/'surface_search'/str(i)/('decision_'+float(alpha).hex()+'.json'),row,True)
        return next_radius

    def length_record(self,i,alpha,x,d,nx,nd,v,other,delta,slope,curved,following):
        work=self.paired(i,alpha,x,d,nx,nd)
        row=dict(schema=SCHEMA+'/length-feedback',epoch=self.epoch,i=i,alpha=alpha,
            parent=[raw(x),raw(d)],trial=[raw(nx),raw(nd)],delta=raw(delta),
            parent_g=raw(v[1]),trial_g=raw(other[1]),slope_Nmm=slope,
            paired_work_Nmm=work,curvature_estimates=[float(t) if np.isfinite(t) else None for t in curved],
            next_alpha=float(following) if np.isfinite(following) else None,
            source_record=ref(self.measure_file(i,alpha),self.root),
            original_energy_curvature_replaced=True,rigorous_rounding_error_bound=None)
        save(self.root/'surface_search'/str(i)/('length_after_'+float(alpha).hex()+'.json'),row,True)

    def accepted(self,i,alpha,x,d,nx,nd,v,other,delta,radius):
        s=alpha*delta;y=other[1]-v[1]
        shell_s=s[:650];shell_y=self.ctrl.W.T@(other[3]-v[3])
        owner=dict(epoch=self.epoch,i=i,parent=[raw(x),raw(d)],trial=[raw(nx),raw(nd)],
            parent_g=raw(v[1]),trial_g=raw(other[1]),source_order=32)
        values=content_arrays(self.root,Path('new_total_pairs'),owner,
            dict(s=s,y=y,parent_g=v[1],trial_g=other[1],shell_s=shell_s,shell_y=shell_y))
        row=dict(schema=SCHEMA+'/accepted-update',i=i,alpha=alpha,parent=owner['parent'],trial=owner['trial'],
            total_pair=values,total_history_role='New32 TOTAL endpoints recorded separately; not mixed into the shell seed',
            shell_update_role='Original 1e-9 positive-curvature SHELL update in the same650 coordinates',
            source_record=ref(self.measure_file(i,alpha),self.root),next_radius=radius,
            new_total_curvature=float(s@y),old_total_pairs_used=0)
        save(self.root/'accepted_updates'/(str(i)+'.json'),row,True)

    def solver(self):
        inner=self.inner
        body=inspect.getsource(inner.native.ORIGINAL_AFTER)
        body=once(body,'baseHs=ctrl.W.T@ctrl.shell._reference@ctrl.W','baseHs=epoch.initial.H.copy()')
        body=once(body,'            delta,shift=direction(hc,v[1],radius)',
            '            radius=epoch.before_direction(it,x,d,v,hc,radius)\n            delta,shift=direction(hc,v[1],radius)')
        body=once(body,'and other[0]<=v[0]+1.e-4*alpha*slope',
            'and epoch.paired(it,alpha,x,d,nx,nd)<=1.e-4*alpha*slope')
        body=once(body,"                if not pose['proper_pose'] or np.max(abs(ctrl.rows@nx))>=1.e-7:continue","                constraint=float(np.max(abs(ctrl.rows@nx)))\n                if not pose['proper_pose'] or constraint>=1.e-7:\n                    epoch.record_unmeasured_rejection(it,alpha,x,d,nx,nd,delta,'pose',pose,constraint)\n                    continue")
        body=once(body,"'Invalid material shell evaluation','Invalid original material rectangle'):raise\n                    continue",
            "'Invalid material shell evaluation','Invalid original material rectangle'):raise\n                    epoch.record_unmeasured_rejection(it,alpha,x,d,nx,nd,delta,'original_material_exception',error=str(exc))\n                    continue")
        body=once(body,'                if not ok:continue',
            '                corrected_radius=epoch.decision(it,alpha,x,d,nx,nd,v,other,delta,slope,ok)\n'
            '                if not ok:continue\n'
            '                epoch.accepted(it,alpha,x,d,nx,nd,v,other,delta,corrected_radius)')
        body=once(body,LEGACY_RADIUS,'                radius=corrected_radius')
        # The original search itself rewrites the old ordinary-energy condition.
        # Its exact expected old/new pair is narrowed to the already paired condition.
        base_pair="('other[0]<=v[0]+1.e-4*alpha*slope','(other[0]-v[0])<=1.e-4*alpha*slope')"
        paired_condition='epoch.paired(it,alpha,x,d,nx,nd)<=1.e-4*alpha*slope'
        edits=[
            ("        alpha=1.;seen=set()\n        for _ in range(13):","        alpha=1.;seen=set();attempts=[]\n        for search_step in range(26 if epoch.fallback_eligible(i) else 13):\n            if search_step==13:\n                alpha=epoch.start_small_step_segment(i,x,d,delta,alpha,attempts)\n                if alpha is None:break"),
            ('            seen.add(key)','            seen.add(key)\n            attempts.append(dict(alpha=float(alpha),point=list(key)))'),
            ('base=inspect.getsource(common.after)','base=signed_after'),
            (base_pair,repr((paired_condition,paired_condition))),
            ("a.out/'fields'/(key[0]+'_'+key[1])/'g5t4096'/'observed.json'",
             "epoch.measure_file(i,alpha)"),
            ("2*((other[0]-v[0])-alpha*slope)/alpha**2",
             "2*(epoch.paired(i,alpha,x,d,nx,nd)-alpha*slope)/alpha**2"),
            ('                if known:following=min(following,-slope/max(known))',
             '                if known:following=min(following,-slope/max(known))\n'
             '                epoch.length_record(i,alpha,x,d,nx,nd,v,other,delta,slope,curved,following)'),
            ("            return arr['x'],arr['d']",
             "            return epoch.activate(i,x,d,delta,alpha,arr['x'],arr['d'])"),
            ('        return nx,nd','        return epoch.activate(i,x,d,delta,alpha,nx,nd)'),
            ('journal.write_arrays(path,dict(owner,shift=float(shift)),x=x,d=d,g=v[1],delta=delta)',
             'journal.write_arrays(path,dict(owner,shift=float(shift),positive32_coupled_model=epoch.model(owner,h,delta,shift)),x=x,d=d,g=v[1],delta=delta)'),
            ('env=dict(common.after.__globals__,assemble_loaded=assemble_loaded,',
             'env=dict(original_after_globals,epoch=epoch,assemble_loaded=assemble_loaded,')]
        return inner.native.native_method(BASE/SEARCH[0],'solve',edits,
            dict(signed_after=body,epoch=self,original_after_globals=inner.native.ORIGINAL_AFTER.__globals__))

    def run(self):
        args=copy(self.a);args.out=self.root
        result=dict(schema=SCHEMA+'/progress',epoch=self.epoch,accepted_updates=self.original_history.copy(),
                    inherited_accepted_count=48,new_total_history_started_empty=True,
                    initial_radius=self.initial.meta['radius'],initial_source=self.p['completed_actual'],
                    retired_source=ref(self.root/'retired_rect8_pending_i48.json',self.root))
        output=self.root/'progress.json'
        solver=self.solver()
        xx,dd,data,v=solver(args,dict(endpoint=self.p['completed_actual_member'][2]),self.ctrl,
            self.initial.x,self.initial.d,self.guard,self.measure,result,output)
        choice=self.radius_choice()
        fallback=self.root/'initial_radius_fallback.json'
        if result.get('step_stop') and fallback.exists():
            result['inherited_search_stop_text']=result['step_stop']
            result['step_stop']='No tested length in the original segment or its registered smaller same-direction fallback met the original acceptance rule'
        result.update(initial_radius_is_historical_baseline=True,
            initial_radius_fallback=ref(fallback,self.root) if fallback.exists() else None,
            initial_search_radius=choice['selected_radius'] if choice is not None else self.initial.meta['radius'],
            initial_radius_model=ref(self.root/'initial_model_radius.json',self.root) if choice is not None else None,
            current=v[2],current_point=[raw(xx),raw(dd)],
            primary_order=32,neighbor_order=16,primary_stationary=bool(self.ctrl.allowed(v[2])),
            new_accepted_count=len(result['accepted_updates'])-48,
            paired_work_rounding_error_bound=None,original_scientific_thresholds=dict(stationarity=2e-5,adjacent_relative_change=.02))
        save(output,result)
        return xx,dd,data,v,result


def final_sources(epoch,req,origin,parent_doc,parent_actual,original_integrate,original_radial):
    """Run the original adjacent-source and common face reads only after primary stationarity."""
    inner=epoch.inner;ctrl=epoch.ctrl
    field=epoch.root/'accepted_material_field.npz'
    with np.load(field,allow_pickle=False) as z:x,d=[z[k].copy() for k in ('x','d')]
    data,v=epoch.source(x,d)
    result=dict(primary_stationary=bool(ctrl.allowed(v[2])),source_results={},face_grids={},
                stationarity_threshold=2.e-5,relative_change_threshold=.02,final_accepted=None)
    if not result['primary_stationary']:
        save(epoch.root/'final_sources.json',result);return result
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    source=inspect.getsource(original_integrate)
    for old,new in [
        ('    ab={n:np.polynomial.legendre.leggauss(n) for n in (4,8)}',
         '    ab={n:np.polynomial.legendre.leggauss(n) for n in (16,32)}'),
        ('        H0=raw(ctrl.shell._reference),W=raw(ctrl.W),A=raw(ctrl.A),orders=[4,8],material_gradient=raw(base_gradient),',
         '        H0=None,W=raw(ctrl.W),A=raw(ctrl.A),orders=[16,32],material_gradient=raw(base_gradient),'),
        ('        for ri,n in enumerate((4,8),1):','        for ri,n in enumerate((16,32),1):'),
        ('    for ix,n in enumerate((4,8),1):','    for ix,n in enumerate((16,32),1):')]:
        source=once(source,old,new)
    env=dict(original_integrate.__globals__)
    exec(compile(source,str(HERE)+'::adjacent_original_positive_sources','exec'),env)
    values={'g5t512':data}
    rule=epoch.make(3)
    try:
        where=epoch.root/'final_material_sources'/(raw(x)+'_'+raw(d))
        record=where/'g3t512_measured.json'
        if record.exists():
            low=json.loads(record.read_bytes())
        else:
            epoch.guard();original_radial(where/rule.name,ctrl,x,d,rule,origin)
            _,_,base=ctrl.read(rule,x,d)
            low=env['integrate'](where,ctrl,rule,x,d,base,rule(x)[1],epoch.sites,epoch.guard)
            low['uniform']=base
            for n,item in low['orders'].items():item['storage']=(where/rule.name/('order_'+n)).relative_to(epoch.root).as_posix()
            save(record,low)
        values['g3t512']=low
    finally:rule.stream.close()
    def changes(a0,a1):
        keys=('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
              'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
        ret={k:inner.compare(a0[k],a1[k],near_zero=k.endswith('_Nm')) for k in keys}
        for k in ('finger_N','finger_travel_mm'):
            ret[k]=[inner.compare(t,w) for t,w in zip(a0[k],a1[k],strict=True)]
        return ret
    for tag,value in values.items():
        for n,item in value['orders'].items():
            obs=item['actual']
            check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==
                  (raw(x),raw(d),ctrl.operator_identity),'Different final material field')
            result['source_results'][tag+'_rect'+n]=dict(actual=obs,arrays=item['arrays'],
                stationary=bool(ctrl.allowed(obs)),versus_primary=changes(obs,v[2]))
    hand=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)[-1]
    for nr,nt in req['face_grids']:
        key=str(nr)+'x'+str(nt);path=epoch.root/'face_grids'/(key+'.json')
        owner=dict(x=raw(x),d=raw(d),operator=ctrl.operator_identity,grid=[nr,nt],origin=origin)
        if path.exists():
            cached=json.loads(path.read_bytes());check(cached['owner']==owner,'Different saved face owner')
            face=cached['face']
        else:
            epoch.guard();row=read_level(ctrl.shell,[('loaded',origin['index'],hand,x,d)],nr,nt)[0]
            face=dict(envelope=envelope(row),coordinates=row['extrema'])
            save(path,dict(owner=owner,face=face))
        result['face_grids'][key]=face
    result['load_comparison_654_to_657']=changes(parent_actual,v[2])
    fine=result['face_grids']['48x512'];prior=parent_doc['face_grids']['48x512']
    result['common_middle_654_to_657']=inner.compare(prior['envelope']['middle_max_abs_strain'],
                                                       fine['envelope']['middle_max_abs_strain'])
    result['baseline_grid']=[48,512]
    result['read_grid_comparisons']={k:{name:inner.compare(face['envelope'][name],value)
        for name,value in fine['envelope'].items()} for k,face in result['face_grids'].items() if k!='48x512'}
    result['final_accepted']=None
    result['final_gate_scope']='Original stationarity and material/common-face relative comparisons are reported; no new absolute gradient-difference gate.'
    save(epoch.root/'final_sources.json',result)
    return result
