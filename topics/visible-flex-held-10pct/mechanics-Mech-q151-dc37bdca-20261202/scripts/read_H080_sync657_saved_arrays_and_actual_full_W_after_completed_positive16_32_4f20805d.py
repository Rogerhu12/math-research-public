"""Read saved 657 arrays after the completed 16/32 observation; perform no material integration."""
import argparse
from hashlib import sha256
from io import BytesIO
import importlib
import inspect
import json
import os
from pathlib import Path
import traceback
from types import FunctionType
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-657-saved-arrays-after-positive-16-32-v1'
OUT='H080_657_saved_arrays_and_full_projection_after_positive16_32.json'
ORIGIN='H080_657_readonly_saved_arrays_origin.json'
RESTORED='H080_657_readonly_original_workspace_verified.json'
STOP='H080_657_readonly_saved_arrays_stop.json'
ORIGINAL=['scripts/measure_H080_sync657_same_48_step_field_on_positive_16_and_32_rectangles_4f20805d.py',
          '2e9bf0f4465596f40456efad17e5f44c346544a5864dcad2e002a718e614dfd2']
REQUEST=['parameters/measure_H080_sync657_same_48_step_field_on_positive_16_and_32_rectangles_4f20805d.json',
         '290f570abdb1e8bf3fbf68dd76552e87d31767c2c5c949e1dfa0f5ec47334934']
TRANSPORT=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
           '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
JOURNAL=['scripts/contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d.py',
         '43df6036e512a8caae16ee80115024f6333529a6c0e916ad04428e6fa74e8132']
SEARCH=['scripts/contact_H040_soft_free270_two_surface_curvature_directions_at_the_measured_2447_field_4f20805d.py',
        '97b83d6d0a7a65a78de6d43850209c1ed84b30b88836e4d0290c38214d5d8114']


def check(ok,message):
    if not ok:raise ValueError(message)


def encoded(value):
    return (json.dumps(value,separators=(',',':'),allow_nan=False)+'\n').encode()


def save(path,value):
    body=encoded(value)
    check(len(body)<100000,'Oversized whole diagnostic JSON')
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix('.tmp');temp.write_bytes(body);temp.replace(path)
    return [path.name,len(body),sha256(body).hexdigest()]


def signed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE),'Source outside the task')
    body=path.read_bytes()
    check(sha256(body).hexdigest()==ref[1],'Different signed source '+ref[0])
    return body


def module(ref):
    signed(ref)
    result=importlib.import_module(Path(ref[0]).stem)
    check(Path(result.__file__).resolve()==(BASE/ref[0]).resolve() and
          sha256(Path(result.__file__).read_bytes()).hexdigest()==ref[1],
          'Different imported signed implementation')
    return result


def actual():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def once(body,before,after):
    check(body.count(before)==1,'Different unique read-only source anchor')
    return body.replace(before,after)


def archive_member(z,ref):
    name,size,sig=ref[:3];rel=Path(name)
    check(not rel.is_absolute() and '..' not in rel.parts and rel.as_posix()==name and
          0<size<5000000,'Unsafe or oversized actual member')
    info=z.getinfo(name)
    check(not info.is_dir() and info.file_size==size,'Different actual member size')
    body=z.read(name)
    check(len(body)==size and sha256(body).hexdigest()==sig,'Different actual member bytes')
    return body


def completed_observation(a,p,original):
    cfg=p['completed_observation'];e=cfg['original_execution'];arc=cfg['archive']
    check(cfg['original_step_conclusions']=={'7':'success','10':'success','11':'success','12':'success'} and
          all(arc[k]==e[k] for k in ('run_id','job_id','source_commit')) and e['attempt']==1 and
          arc['archive_name']=='q151-extension-'+str(e['run_id'])+'-1-'+e['case'],
          'Different successful observation execution')
    target=a.grid_dir/'completed_positive_16_32.zip'
    executed=module(TRANSPORT).original_download(cfg,target)
    check(target.stat().st_size==arc['archive_bytes'] and
          sha256(target.read_bytes()).hexdigest()==arc['archive_sha256'],
          'Different complete original observation ZIP')
    destination=a.grid_dir/'completed_positive_16_32_members'
    destination.mkdir()
    with ZipFile(target) as z:
        names=z.namelist()
        check(len(names)==len(set(names)),'Repeated original observation member')
        body=archive_member(z,p['completed_actual_member'])
        check(body==signed(p['completed_actual']),'Different published and archived actual observation')
        doc=json.loads(body)
        mark=doc['producer']
        check(doc['schema']==original.SCHEMA+'/actual' and doc['read_complete'] and
              mark['entry']==ORIGINAL and mark['request']==REQUEST and
              mark['execution']=={k:e[k] for k in ('run_id','attempt','source_commit','case')} and
              mark['received']==p['received'] and mark['restore']==p['restore'] and
              doc['current_point']==p['current_point'] and doc['accepted_count']==48 and
              doc['uniform_reintegrated'] is False and doc['original_4_8_reintegrated'] is False and
              doc['new_accepted_steps']==doc['new_equilibria']==0 and
              set(doc['positive_sources']['orders'])=={'16','32'} and
              doc['positive_sources']['meridional_spans']==95,
              'Different completed same-point numerical source')
        h_ref=doc['optional_observations']['saved_shell_proposal']['source']
        failed_ref=doc['optional_observations']['saved_trial_algebra']['source']
        check(h_ref==p['saved_shell_scale'] and failed_ref==p['failed_array_observation'],
              'Different original optional observation references')
        hbody=archive_member(z,h_ref);hscale=json.loads(hbody)
        failure=json.loads(archive_member(z,failed_ref))
        check(hscale['available'] is True and failure['available'] is False and
              failure['error']['message']=='Different saved material payload',
              'Different successful shell scale or actual array-reader failure')
        refs=[]
        for order,item in doc['positive_sources']['orders'].items():
            observed=item['actual']
            check([observed['x_sha256'],observed['d_sha256']]==p['current_point'] and
                  observed['source_rule']=='g5t512_rect'+order,
                  'Different recorded positive-order point')
            for key in ('shell_gradient','projected_total'):
                r=item['arrays'][key];rel=Path(r['path'])
                check(not rel.is_absolute() and '..' not in rel.parts and rel.as_posix()==r['path'],
                      'Unsafe registered vector member')
                name=(Path(original.FOLDER)/'g5t512'/('order_'+order)/rel).as_posix()
                info=z.getinfo(name)
                ref=[name,info.file_size,r['npz_sha256']]
                value=archive_member(z,ref)
                path=destination/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(value)
                refs.append(ref)
    return dict(actual=doc,archive=arc,executed=executed,vector_root=destination,vector_members=refs,
                shell_scale=hscale,shell_scale_body=hbody,actual_member=p['completed_actual_member'],
                failed_observation=failure,original_zip_fully_verified=True)


def named_arrays(inner,root,ref,keys,shapes):
    # Original 43df journal uses a keyed dict for direction/trial arrays.
    # The 563 list-based material/accepted-state reader remains unchanged.
    m,values=inner.array_file(original_member(root,ref),keys)
    check([value.shape for value in values]==shapes and
          m['payload']=={key:inner.raw(value) for key,value in zip(keys,values,strict=True)},
          'Different named direction or trial payload')
    return m,values


def original_member(root,ref):
    name,size,sig=ref[:3];rel=Path(name)
    check(not rel.is_absolute() and '..' not in rel.parts and rel.as_posix()==name,
          'Unsafe retained member')
    body=(root/rel).read_bytes()
    check(len(body)==size and sha256(body).hexdigest()==sig,'Different immutable retained member '+name)
    return body


def cloned(function,**changes):
    copy=FunctionType(function.__code__,dict(function.__globals__,**changes),
                      function.__name__,function.__defaults__,function.__closure__)
    copy.__kwdefaults__=function.__kwdefaults__
    return copy


def vector_statistics(np,value):
    i=int(np.argmax(abs(value)))
    return dict(norm=float(np.linalg.norm(value)),max_abs=float(abs(value[i])),
                maximum_component=i,maximum_value=float(value[i]),nonzero=int(np.count_nonzero(value)))


def projection_statistics(inner,W,shell,total=None):
    np,raw=inner.np,inner.raw
    dot=W.T@shell;bound=abs(W).T@abs(shell);j=int(np.argmax(bound))
    result=dict(shape=list(W.shape),shell_raw=raw(shell),dot_raw=raw(dot),
                absolute_product_sum_raw=raw(bound),dot=vector_statistics(np,dot),
                absolute_product_sum=vector_statistics(np,bound),
                maximum_absolute_sum_component=j,dot_at_maximum_absolute_sum=float(dot[j]),
                absolute_sum_to_abs_dot_at_maximum=(float(bound[j]/abs(dot[j])) if dot[j]!=0 else None),
                ratio_is_scale_not_a_proven_roundoff_bound=True,
                physical_total_gradient_reconstructed=False)
    if total is not None:
        k=int(np.argmax(abs(total)))
        result['registered_total_projected']=dict(raw=raw(total),statistics=vector_statistics(np,total),
            shell_dot_at_total_maximum=(float(dot[k]) if k<len(dot) else None),
            shell_absolute_sum_at_total_maximum=(float(bound[k]) if k<len(bound) else None),
            total_maximum_is_spring_coordinate=bool(k>=len(dot)))
    return result,dot,bound


def save_full_W(inner,out,ctrl,p,request,original_archive):
    np,raw=inner.np,inner.raw;W=ctrl.W
    check(W.shape==(657,650) and W.dtype==np.dtype('float64') and np.isfinite(W).all(),
          'Different actual complete projection array')
    meta=dict(schema=SCHEMA+'/actual-full-W',entry=p['entry'],request=request,
              execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                             source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE']),
              source_archive=original_archive,current_point=p['current_point'],
              operator=ctrl.operator_identity,frame=dict(W=raw(W),A=raw(ctrl.A),H0=raw(ctrl.shell._reference)),
              payload={'W':raw(W)},shape=[657,650],
              role='Literal complete W from the signed frozen-frame restoration; no new material directions.')
    name='H080_657_actual_complete_W_at_the_48_step_field.npz'
    path=out/name;temp=path.with_suffix('.tmp')
    with temp.open('wb') as f:np.savez_compressed(f,metadata=np.array(encoded(meta).decode()),W=W)
    temp.replace(path);body=path.read_bytes()
    check(0<len(body)<5000000,'Actual full W exceeds the artifact-member bound')
    with np.load(BytesIO(body),allow_pickle=False) as f:
        check(set(f.files)=={'metadata','W'} and json.loads(f['metadata'].item())==meta and
              f['W'].shape==W.shape and f['W'].dtype==W.dtype and raw(f['W'])==raw(W),
              'Different saved complete W round trip')
    return dict(source=[name,len(body),sha256(body).hexdigest()],metadata=meta,
                shape=list(W.shape),raw=raw(W),statistics=vector_statistics(np,W.ravel()),
                column_norm_min=float(np.linalg.norm(W,axis=0).min()),
                column_norm_max=float(np.linalg.norm(W,axis=0).max()),
                new_material_integrations=0)


def column_and_positive_statistics(original,inner,root,doc,ctrl,completed,algebra):
    np,raw=inner.np,inner.raw;registered=doc['registered_geometry_and_frame']
    reg=registered['registration']['new_natural_frame'];refs=reg['arrays']
    identity=json.loads(original.member(root,reg['source']))
    top=original.values(inner,root,refs['top'],(654,3))
    local=original.values(inner,root,refs['local'],(3,3))
    small=original.values(inner,root,refs['small'],(3,3))
    columns=np.vstack((top,local))
    check(np.array_equal(columns,ctrl.W[:,647:650]) and
          np.array_equal(ctrl.W[654:,:647],np.zeros((3,647))),
          'Different actual three-column placement in the complete W')
    positive={}
    for order,item in completed['actual']['positive_sources']['orders'].items():
        check(item['actual']['operator_identity']==ctrl.operator_identity,
              'Different completed positive-order operator')
        folder=completed['vector_root']/original.FOLDER/'g5t512'/('order_'+order)
        shell=inner.physical.array(folder,item['arrays']['shell_gradient'],657)
        total=inner.physical.array(folder,item['arrays']['projected_total'],652)
        full,dot,bound=projection_statistics(inner,ctrl.W,shell,total)
        three,td,tb=projection_statistics(inner,columns,shell)
        three.update(column_indices=[647,648,649],dot_values=td.tolist(),absolute_product_sums=tb.tolist())
        positive[order]=dict(source_rule=item['actual']['source_rule'],arrays=item['arrays'],
                             full_W=full,last_three_columns=three)
    contributions=[]
    if algebra.get('available'):
        for row in algebra['observation']['rows']:
            dm,(x,d,g,delta)=named_arrays(inner,root,row['direction_source'],('x','d','g','delta'),
                                         [(657,),(2,),(652,),(652,)])
            tm,(nx,nd)=named_arrays(inner,root,row['trial_source'],('x','d'),[(657,),(2,)])
            alpha=row['alpha']
            contribution=columns@(alpha*delta[647:650])
            with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
                ulps=abs(nd-d)/np.spacing(abs(d))
            finite=np.isfinite(ulps)
            contributions.append(dict(i=row['i'],alpha=alpha,parent=row['parent'],trial=row['trial'],
                requested_last_three_coordinate_step=(alpha*delta[647:650]).tolist(),
                requested_last_three_physical_contribution=vector_statistics(np,contribution),
                actual_complete_physical_step=vector_statistics(np,nx-x),
                actual_spring_step=vector_statistics(np,nd-d),
                maximum_finite_spring_ulp=(float(np.max(ulps[finite])) if np.any(finite) else None),
                nonfinite_spring_ulp_ratios=int(np.sum(~finite)),
                last_three_are_only_a_contribution_not_the_total_step=True))
    return dict(schema=SCHEMA+'/columns-and-completed-sources',source=reg,identity=identity,
        full_W_raw=raw(ctrl.W),last_three=dict(shape=[657,3],raw=raw(columns),column_indices=[647,648,649],
            column_norms=np.linalg.norm(columns,axis=0).tolist(),column_max_abs=np.max(abs(columns),axis=0).tolist(),
            source_top=refs['top'],source_local=refs['local']),
        natural_small=dict(source=refs['small'],shape=[3,3],raw=raw(small),diagonal=np.diag(small).tolist(),
                           symmetry_difference_inf=float(np.max(abs(small-small.T))),eigenvalues_not_evaluated=True),
        positive_sources=positive,stored_trial_last_three_contributions=contributions,
        physical_total_gradient_available=False,sampled_physical_displacements=None,
        complete_W_available=True,new_material_integrations=0,no_condition_number_gate=True)


def observe_arrays_only(a,p,inner,doc,r,state,ctrl,sites,guard,retained_root,completed,original,request):
    check(state['restored'] and state['observations']==0,'Unexpected read-only frame handoff')
    state['observations']+=1;guard()
    x,d,row,base,g,c,cm,ee,gg,cc,old_proj=original.retained_current(inner,retained_root,doc,r)
    frame=doc['registered_geometry_and_frame']
    check(ctrl.W.shape==(657,650) and ctrl.A.shape==(7,657) and ctrl.soft and
          (ctrl.p.h,ctrl.p.gap,ctrl.p.end,ctrl.p.gtol,ctrl.stiffness)==(.8,'compliant','sync',2.e-5,1.) and
          ctrl.operator_identity==frame['operator'] and
          dict(W=inner.raw(ctrl.W),A=inner.raw(ctrl.A),H0=inner.raw(ctrl.shell._reference))==frame['frame'] and
          sites==c['sites'] and completed['actual']['accepted_source']==doc['accepted_state']['source'] and
          completed['actual']['uniform_source']==row['uniform'] and
          completed['actual']['old_rectangle_source']==row['rectangles'] and
          completed['actual']['producer']['archive']==r['archive'],
          'Different actual field, complete frame or completed positive-source owner')
    W=save_full_W(inner,a.out,ctrl,p,request,r['archive'])
    scale=completed['shell_scale']
    check(scale['observation']['source']==frame['registration']['proposal_model'] and
          scale['observation']['raw']==frame['registration']['proposal_model']['arrays']['H'][3],
          'Different reused actual shell-proposal scale')
    scale_name='H080_657_reused_original_shell_proposal_scale.json'
    (a.out/scale_name).write_bytes(completed['shell_scale_body'])
    scale_ref=[scale_name,len(completed['shell_scale_body']),sha256(completed['shell_scale_body']).hexdigest()]
    read_algebra=cloned(original.saved_trial_algebra,arrays=named_arrays,SCHEMA=SCHEMA)
    algebra_ref=original.optional_record(a.out,'H080_657_corrected_i43_i48_saved_array_algebra.json',
        lambda:read_algebra(inner,retained_root,doc,ctrl,state['records'],p['algebra_search_pages'],
                            (BASE/p['received'][0]).parent))
    algebra=json.loads((a.out/algebra_ref['source'][0]).read_bytes());guard()
    projection_ref=original.optional_record(a.out,'H080_657_full_W_and_three_column_source_scales.json',
        lambda:column_and_positive_statistics(original,inner,retained_root,doc,ctrl,completed,algebra))
    result=dict(schema=SCHEMA+'/actual',entry=p['entry'],request=request,
        execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                       source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE']),
        original_physical_archive=r['archive'],completed_observation_archive=completed['archive'],
        completed_observation_execution=completed['executed'],completed_actual=p['completed_actual'],
        original_observer=ORIGINAL,original_request=REQUEST,payload_writer=JOURNAL,
        current_point=[inner.raw(x),inner.raw(d)],accepted_count=48,original_pending_unchanged=True,
        full_W=W,reused_original_H650_scale=scale_ref,saved_trial_algebra=algebra_ref,
        full_and_three_column_projections=projection_ref,
        read_complete=bool(algebra_ref['available'] and projection_ref['available']),
        retained_original_members=740,retained_inventory_sha256=r['inventory_sha256'],
        original_workspace_storage='Separate immutable grid copy verified again after frame reconstruction.',
        original_740_republished=False,uniform_4_8_16_32_integrations=0,new_material_integrations=0,
        new_equilibria=0,new_accepted_steps=0,new_hessian_integrations=0,
        old_decisions_changed=False,source_or_seed_selected=False,numerical_gate_added=False,
        payload_fix='Only direction/trial use the original named payload dict; old list payload checks remain unchanged.')
    save(a.out/OUT,result)
    return result


def run(a):
    p=json.loads(signed([a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]))
    request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    check(p['schema']==SCHEMA and p['entry']==actual() and p['original_observer']==ORIGINAL and
          p['original_observer_request']==REQUEST and p['transport']==TRANSPORT and
          p['named_payload_writer']==JOURNAL and p['saved_search_implementation']==SEARCH,
          'Different read-only saved-array request')
    signed(JOURNAL);signed(SEARCH)
    original=module(ORIGINAL);old=json.loads(signed(REQUEST))
    check(all(p[k]==v for k,v in old.items() if k not in ('schema','entry','scope')) and
          p['original_observer_scope']==old['scope'] and os.environ['CASE']==p['case'],
          'Changed original current field, material inputs or physical schedule')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    completed=completed_observation(a,p,original)
    retained_root=a.grid_dir/'literal_541_retained_workspace'
    check(not retained_root.exists(),'Immutable read-only copy must start empty')
    source=inspect.getsource(original.run)
    begin='    def observe(args,physical,ctrl,make,sites,guard):\n'
    end='    def forbidden(*args,**kwargs):\n'
    check(source.count(begin)==source.count(end)==1,'Different original observation boundary')
    original_observer=source.split(begin,1)[1].split(end,1)[0]
    check(sha256((begin+original_observer).encode()).hexdigest()==p['original_observe_body_sha256'],
          'Different exact replaced observer body')
    replacement=begin+'        return observe_arrays_only(a,p,inner,doc,r,state,ctrl,sites,guard,retained_root,completed,original,request)\n\n'
    source=once(source,begin+original_observer,replacement)
    source=once(source,'inner.inventory(z,names,a.out)','inner.inventory(z,names,retained_root)')
    source=once(source,"for ref in state['records']:member(a.out,ref)",
                        "for ref in state['records']:member(retained_root,ref)")
    source=once(source,'    save(a.out/ORIGIN,mark)',
        "    mark.update(readonly_saved_array_diagnostic=True,new_material_integrations=0,\n"
        "                completed_observation_archive=completed['archive'],original_740_republished=False)\n"
        "    save(a.out/ORIGIN,mark)")
    env=dict(original.run.__globals__,HERE=HERE,SCHEMA=SCHEMA,OUT=OUT,ORIGIN=ORIGIN,RESTORED=RESTORED,
             actual=actual,observe_arrays_only=observe_arrays_only,retained_root=retained_root,
             completed=completed,original=original)
    exec(compile(source,str(HERE)+'::signed_frame_readonly','exec'),env)
    return env['run'](a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        save(args.out/STOP,dict(schema=SCHEMA+'/stop',entry=actual(),type=type(exc).__name__,
             message=str(exc),trace=traceback.format_exc()[-8000:],new_material_integrations=0,
             new_equilibria=0,original_arrays_changed=False))
        raise
