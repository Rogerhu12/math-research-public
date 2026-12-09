"""Measure only positive 16/32 rectangles at the signed, unchanged 48-step 657 field."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
import os
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H080_soft_sync90_657_continue_with_recent_total_gradient_proposals_4f20805d as prior

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-657-same-current-positive-16-32-v1'
OUT='H080_657_same_48_step_field_positive_16_32_sources.json'
ORIGIN='H080_657_same_current_positive_16_32_origin.json'
RESTORED='H080_657_same_current_retained_workspace.json'
STOP='H080_657_same_current_positive_16_32_stop.json'
FOLDER='same_current_positive_16_32'
WORKER=['scripts/contact_H080_soft_sync90_657_continue_with_recent_total_gradient_proposals_4f20805d.py',
        '6f7d9c85fb6321f0ba78240e6ec0e22560c9379e2a8828c09417dbf66e62d0b2']
PRIOR_PLAN=['parameters/contact_H080_soft_sync90_657_from_42_steps_with_recent_total_gradients_4f20805d.json',
            '0a31c21a57ccd3bc5c0cb41cbebd7ede3608367020601ca0fc53caa233c281b3']
PANELS=['scripts/contact_positive_two_dimensional_material_quadrature_on_local_shoulder_windows_4f20805d.py',
        'ddbf3d11708d1198ed9873b40fd5e3705af23bb41cf28c72e5937fb3f20d632b']
check=prior.check


def encoded(obj):
    return (json.dumps(obj,separators=(',',':'),allow_nan=False)+'\n').encode()


def save(path,obj):
    body=encoded(obj)
    check(len(body)<100000,'Oversized whole observation')
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix('.tmp');temp.write_bytes(body);temp.replace(path)


def actual():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def once(body,before,after):
    check(body.count(before)==1,'Different signed same-point source anchor')
    return body.replace(before,after)


def member(root,ref):
    name,size,sig=ref[:3];rel=Path(name)
    check(not rel.is_absolute() and '..' not in rel.parts and rel.as_posix()==name,'Unsafe original member')
    body=(root/rel).read_bytes()
    check(len(body)==size and sha256(body).hexdigest()==sig,'Different retained member '+name)
    return body


def arrays(inner,root,ref,keys,shapes):
    m,vs=inner.array_file(member(root,ref),keys)
    check([v.shape for v in vs]==shapes and m['payload']==[inner.raw(v) for v in vs],
          'Different saved material payload')
    return m,vs


def values(inner,root,ref,shape):
    with inner.np.load(BytesIO(member(root,ref)),allow_pickle=False) as bank:
        v=bank['values'].copy()
    check(v.shape==shape and inner.np.isfinite(v).all() and inner.raw(v)==ref[3],
          'Different signed material vector')
    return v


def retained_current(inner,root,doc,restore):
    np,raw=inner.np,inner.raw
    m,(x,d,s,y)=arrays(inner,root,doc['accepted_state']['source'],
                       ('x','d','secant_s','secant_y'),[(657,),(2,),(48,650),(48,650)])
    check(m['history']==doc['accepted_updates'] and len(m['history'])==restore['accepted_count']==48 and
          sha256(inner.encoded(m['history'])).hexdigest()==restore['history_sha256'] and
          m['plan']==restore['plan'][1] and m['payload']==doc['accepted_state']['payload'] and
          m['radius']==doc['accepted_state']['radius'] and [raw(x),raw(d)]==doc['current_point'],
          'Different literal current accepted field or original history')
    row=doc['current_sources']['g5t512']
    check(row['point']==doc['current_point'] and row['rule']=='g5t512' and
          row['uniform']['done']==row['uniform']['total']==2218 and row['uniform']['remaining']==0 and
          row['rectangles']['done']==row['rectangles']['total']==95 and row['rectangles']['remaining']==0,
          'Current field does not have its own completed source; a trial is not interchangeable')
    um,(sums,g,peaks)=arrays(inner,root,row['uniform']['source'],
                            ('sums','gradient','peaks'),[(3,),(657,),(3,2)])
    cm,(ee,gg,cc)=arrays(inner,root,row['rectangles']['source'],
                        ('energy','gradient','counters'),[(3,2),(3,657),(5,)])
    u=json.loads(um['identity']);c=json.loads(cm['field']);frame=doc['registered_geometry_and_frame']
    check(um['next_tile']==u['tiles']==2218 and cm['done']==cm['total']==95 and
          um['payload']==row['uniform']['payload'] and cm['payload']==row['rectangles']['payload'] and
          sha256(um['identity'].encode()).hexdigest()==row['uniform']['owner_sha256'] and
          sha256(cm['field'].encode()).hexdigest()==row['rectangles']['owner_sha256'] and
          (u['x'],u['travel'],u['operator'],u['A'],u['W'],u['size'])==
          (raw(x),raw(d),frame['operator'],frame['frame']['A'],frame['frame']['W'],657) and
          (u['source']['order'],u['source']['nt'])==(5,512) and
          (c['x'],c['d'],c['model'])==(raw(x),raw(d),frame['operator']) and
          all(c[k]==frame['frame'][k] for k in ('A','W','H0')) and c['orders']==[4,8] and
          c['material_gradient']==raw(g) and (c['rule']['order'],c['rule']['nt'])==(5,512),
          'Different actual field, frame, rule or retained original rectangle baseline')
    data=json.loads(member(root,row['source']));base=data['uniform']
    check(set(data['orders'])=={'4','8'} and data['meridional_spans']==95 and
          (base['x_sha256'],base['d_sha256'],base['operator_identity'])==
          (raw(x),raw(d),frame['operator']) and
          c['base_energy']==[base['membrane_J'],base['bending_J']],
          'Different saved uniform energy or material response')
    projections={}
    for ix,n in enumerate(('4','8'),1):
        r=row['orders'][n]
        sg=values(inner,root,r['shell_gradient'],(657,))
        projections[n]=values(inner,root,r['projected_total'],(652,))
        check(np.array_equal(sg,g+gg[ix]-gg[0]) and data['orders'][n]['actual']==r['actual'] and
              float(np.max(abs(projections[n])))==r['actual']['projected_inf'],
              'Different original full material gradient or published response')
    return x,d,row,base,g,c,cm,ee,gg,cc,projections


ORIGINAL_RECTANGLE_LOOP="""        for tile,ring,q,w in original:
            e,g,ratio=row_integrals(stream,x,side,q,w,nodes,section)
            check(ratio>0 and np.isfinite(g).all(),'Invalid original material rectangle')
            energy[0]+=e[0];gradient[0]+=g[0]
            side_key=str(side)
            if side_key not in witnesses:
                witnesses[side_key]=direct_midpoint_check(stream,tile,ring,[(k,None) for k in cells],x,e[0],g[0])
"""


def high_orders(inner,epoch,row,cm,old_energy,old_gradient,old_counters,original_integrate):
    panels=inner.physical.panels
    check([Path(panels.__file__).resolve().relative_to(BASE).as_posix(),
           sha256(Path(panels.__file__).read_bytes()).hexdigest()]==PANELS,
          'Different original positive rectangle implementation')
    source=inspect.getsource(original_integrate)
    source=once(source,'    witnesses={}','    witnesses=dict(retained_witnesses)')
    source=once(source,'    check(len(groups)>0,',
                '    check(len(groups)==95,')
    source=once(source,'    ab={n:np.polynomial.legendre.leggauss(n) for n in (4,8)}',
                '    ab={n:np.polynomial.legendre.leggauss(n) for n in (16,32)}')
    initial='    energy=np.zeros((3,2));gradient=np.zeros((3,len(x)));counters=np.zeros(5,dtype=np.int64)'
    source=once(source,initial,initial+'\n    energy[0]=retained_energy[0];gradient[0]=retained_gradient[0]')
    before='        H0=raw(ctrl.shell._reference),W=raw(ctrl.W),A=raw(ctrl.A),orders=[4,8],material_gradient=raw(base_gradient),'
    after='        H0=raw(ctrl.shell._reference),W=raw(ctrl.W),A=raw(ctrl.A),orders=[16,32],material_gradient=raw(base_gradient),\n        same_point_epoch=source_epoch,retained_uniform=uniform_ref,retained_original_rectangles=rectangle_ref,'
    source=once(source,before,after)
    source=once(source,ORIGINAL_RECTANGLE_LOOP,
                '        # The complete original-node baseline and its witnesses were read with their signed owner.\n')
    source=once(source,'        for ri,n in enumerate((4,8),1):','        for ri,n in enumerate((16,32),1):')
    source=once(source,'    rows={}',
        "    check(np.array_equal(energy[0],retained_energy[0]) and np.array_equal(gradient[0],retained_gradient[0]) and\n"
        "          np.array_equal(counters[[0,3,4]],retained_counters[[0,3,4]]) and witnesses==retained_witnesses,\n"
        "          'Different same 95 domains or changed retained original-node baseline')\n    rows={}")
    source=once(source,'    for ix,n in enumerate((4,8),1):','    for ix,n in enumerate((16,32),1):')
    env=dict(original_integrate.__globals__,retained_witnesses=cm['witnesses'],
             retained_energy=old_energy,retained_gradient=old_gradient,retained_counters=old_counters,
             source_epoch=epoch,uniform_ref=row['uniform']['source'],rectangle_ref=row['rectangles']['source'])
    exec(compile(source,str(HERE)+'::same_original_positive_kernel_16_32','exec'),env)
    return env['integrate'],sha256(source.encode()).hexdigest()



def saved_trial_algebra(inner,root,doc,ctrl,records,search_pages,publication_root):
    np,raw=inner.np,inner.raw
    refs={v[0]:v for v in records}
    observed=[]
    def quantities(v):
        return dict(norm=float(np.linalg.norm(v)),max_abs=float(np.max(abs(v))),nonzero=int(np.count_nonzero(v)))
    def source(point):
        name=inner.WORK+'/material_fields/'+'_'.join(point)+'/g5t512_measured.json'
        if name not in refs:return None
        record=json.loads(member(root,refs[name]))
        a=record['orders']['8']['actual']
        check([a['x_sha256'],a['d_sha256']]==point and a['operator_identity']==ctrl.operator_identity and
              a['source_rule']=='g5t512_rect8','Different retained same-rule endpoint')
        folder=root/Path(name).parent/'g5t512'/'order_8'
        components=record['orders']['8']['arrays']
        return dict(reference=refs[name],actual=a,
                    projected=inner.physical.array(folder,components['projected_total'],652),
                    shell=inner.physical.array(folder,components['shell_gradient'],657))
    for page in search_pages:
        check(page in doc['search_pages'],'Unregistered original semantic search page')
        rows=json.loads(member(publication_root,page))
        for row in rows:
            i=row['i']
            if i not in (43,48):continue
            dm,(x,d,g,delta)=arrays(inner,root,row['source'],('x','d','g','delta'),
                                    [(657,),(2,),(652,),(652,)])
            check([raw(x),raw(d)]==row['parent'] and raw(g)==row['g'] and raw(delta)==row['delta'] and
                  dm['operator']==ctrl.operator_identity and dm['i']==i,'Different actual saved direction')
            trials=(row['trials'] if i==43 else [row['trials'][0],row['trials'][-1]])
            before=source(row['parent'])
            check(before is not None and raw(before['projected'])==raw(g),'Different saved parent total gradient')
            for trial in trials:
                tm,(nx,nd)=arrays(inner,root,trial['source'],('x','d'),[(657,),(2,)])
                alpha=trial['alpha']
                check(tm['i']==i and tm['alpha']==alpha and
                      [tm['parent'],tm['travel']]==row['parent'] and tm['delta']==row['delta'] and
                      [raw(nx),raw(nd)]==trial['point'] and tm['operator']==ctrl.operator_identity,
                      'Different actual saved trial endpoint')
                requested_x=ctrl.W@(alpha*delta[:650]);requested_d=alpha*delta[650:]
                dx=nx-x;dd=nd-d
                rx,rd=ctrl.trial(x,d,alpha*delta)
                with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
                    ulps=abs(dx)/np.spacing(abs(x))
                finite=np.isfinite(ulps)
                after=source(trial['point'])
                delta_g=None
                if after is not None:
                    dg=after['projected']-g;j=int(np.argmax(abs(dg)))
                    delta_g=dict(norm=float(np.linalg.norm(dg)),max_abs=float(abs(dg[j])),
                                 maximum_component=j,parent_value=float(g[j]),trial_value=float(after['projected'][j]),
                                 parent_raw=raw(g),trial_raw=raw(after['projected']),source_rule='g5t512_rect8')
                shell_projection={}
                for label,record in (('parent',before),('trial',after)):
                    if record is None:continue
                    shell_g=record['shell'];projected=ctrl.W.T@shell_g
                    bound=abs(ctrl.W).T@abs(shell_g)
                    shell_projection[label]=dict(shell_raw=raw(shell_g),projected_inf=float(np.max(abs(projected))),
                                                 absolute_product_sum_inf=float(np.max(bound)),
                                                 scope='Stored SHELL gradient only; no physical TOTAL or contact decomposition asserted.')
                observed.append(dict(i=i,alpha=alpha,direction_source=row['source'],trial_source=trial['source'],
                    frame_W=raw(ctrl.W),parent=row['parent'],trial=trial['point'],direction_652_norm=float(np.linalg.norm(delta)),
                    requested_657_shell=quantities(requested_x),requested_spring=quantities(requested_d),
                    actual_657_shell=quantities(dx),actual_spring=quantities(dd),
                    actual_minus_requested_shell=quantities(dx-requested_x),
                    actual_minus_requested_spring=quantities(dd-requested_d),
                    original_trial_mapping_replay_raw=[raw(rx),raw(rd)],
                    original_trial_mapping_matches_saved=bool(np.array_equal(rx,nx) and np.array_equal(rd,nd)),
                    max_parent_ulp_step=(float(np.max(ulps[finite])) if np.any(finite) else None),
                    nonfinite_ulp_ratios=int(np.sum(~finite)),same_rule_projected_change=delta_g,
                    shell_projection=shell_projection,physical_total_gradient_available=False,
                    sampled_physical_displacement=None,old_decision=trial.get('decision'),
                    source='Immutable stored parent/trial arrays; mapping and scalar algebra only.',
                    new_material_integrations=0,old_decision_changed=False))
    check({row['i'] for row in observed}=={43,48},'Missing requested literal saved direction observations')
    return dict(schema=SCHEMA+'/saved-trial-algebra',rows=observed,new_material_integrations=0,
                observed_mapping_is_not_a_new_trial=True,no_new_acceptance_or_condition_number_gate=True)

def matrix_scale(inner,root,doc):
    ref=doc['registered_geometry_and_frame']['registration']['proposal_model']
    identity=json.loads(member(root,ref['source']))
    H=values(inner,root,ref['arrays']['H'],(650,650))
    np=inner.np;diag=np.diag(H)
    check(np.array_equal(H,H.T),'Different saved symmetric shell proposal')
    return dict(source=ref,identity=identity,shape=list(H.shape),raw=inner.raw(H),
                diagonal_min=float(diag.min()),diagonal_max=float(diag.max()),
                diagonal_max_abs=float(np.max(abs(diag))),positive_diagonal_count=int(np.sum(diag>0)),
                max_abs_entry=float(np.max(abs(H))),max_absolute_row_sum=float(np.max(np.sum(abs(H),axis=1))),
                role='Saved 650-coordinate shell proposal before chronological shell updates and fresh contact assembly.',
                current_loaded_hessian_evaluated=False,new_hessian_integrations=0,
                eigenvalue_or_condition_number_claim=None)



def optional_record(root,name,compute):
    try:
        value=dict(available=True,observation=compute())
        # The same whole-file bound applies to diagnostic output.
        check(len(encoded(value))<100000,'Optional observation exceeds the whole-file bound')
    except Exception as exc:
        value=dict(available=False,error=dict(type=type(exc).__name__,message=str(exc),
                   trace=traceback.format_exc()[-2000:]))
    save(root/name,value)
    body=(root/name).read_bytes()
    return dict(available=value['available'],source=[name,len(body),sha256(body).hexdigest()])

def run(a):
    request=prior.actual(a.plan,a.plan_sha256)
    p=json.loads(prior.signed(request))
    check(p['schema']==SCHEMA and p['entry']==actual() and p['prior_worker']==WORKER and
          p['prior_plan']==PRIOR_PLAN and p['panel_kernel']==PANELS and p['orders']==[16,32] and
          (a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.),
          'Different same-current observation request')
    prior.signed(WORKER);prior.signed(PANELS)
    previous=prior.plan(PRIOR_PLAN);old=prior.legacy.plan(previous['legacy_plan'])
    doc=json.loads(prior.signed(p['received']));r=json.loads(prior.signed(p['restore']))
    check(doc['read_complete'] and doc['physical_plan']==PRIOR_PLAN and
          doc['physical_job']==r['recent_total_producer']['job'] and doc['archive']==r['archive'] and
          doc['current_point']==p['current_point'] and len(doc['accepted_updates'])==p['accepted_count']==48 and
          r['entry']==old['inner_worker'] and r['plan']==old['inner_plan'] and
          r['work_members']==740 and r['inventory_sha256']==p['retained_inventory_sha256'],
          'Different actual completed readback, current field or retained workspace')
    inner=prior.script(old['inner_worker'])
    original_integrate=inner.physical.panels.integrate
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    mark=dict(schema=SCHEMA,entry=p['entry'],request=request,received=p['received'],restore=p['restore'],
              prior_worker=WORKER,prior_plan=PRIOR_PLAN,archive=r['archive'],orders=[16,32],
              current_point=doc['current_point'],accepted_count=48,
              execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                             source_commit=os.environ['GITHUB_SHA'],case=os.environ['CASE']),
              original_pending_retained=True,new_equilibria=0)
    save(a.out/ORIGIN,mark)
    epoch=dict(schema=SCHEMA,entry=p['entry'],request=request,orders=[16,32],
               current_point=doc['current_point'],panel_kernel=PANELS)
    child=copy(a);child.plan=BASE/old['inner_plan'][0];child.plan_sha256=old['inner_plan'][1]
    child.resume=BASE/p['restore'][0];child.resume_sha256=p['restore'][1]
    child.out=a.grid_dir/'same_current_657_reconstruction'
    check(not child.out.exists(),'Reconstruction scratch must start empty')
    child.out.mkdir()
    original_restore=inner.restore_work;state=dict(restored=False,observations=0,records=[])

    def restore(opts,physical,physical_ref):
        got=original_restore(opts,physical,physical_ref)
        check(got==p['restore'],'Different actual predecessor restore')
        with ZipFile(opts.grid_dir/'resume657.zip') as z:
            proof=prior.prior_origin(z,r,previous,PRIOR_PLAN,p['restore'])
            names=inner.work_names(z)
            check(inner.inventory(z,names,a.out)==(r['work_members'],r['inventory_sha256']),
                  'Different original workspace copied for permanent retention')
            state['records']=[[n,z.getinfo(n).file_size,sha256(z.read(n)).hexdigest()] for n in names]
        state['restored']=True
        save(a.out/RESTORED,dict(schema=SCHEMA+'/restored',archive=r['archive'],restore=p['restore'],
             prior_producer=proof,work_members=r['work_members'],inventory_sha256=r['inventory_sha256'],
             original_inventory_fully_verified=True,original_workspace_mutated=False,
             reconstruction_workspace='separate grid directory',new_material_integrations=0))
        return got

    def observe(args,physical,ctrl,make,sites,guard):
        check(state['restored'] and state['observations']==0,'Unexpected same-point handoff')
        state['observations']+=1
        x,d,row,base,g,c,cm,ee,gg,cc,old_proj=retained_current(inner,a.out,doc,r)
        frame=doc['registered_geometry_and_frame']
        check(ctrl.W.shape==(657,650) and ctrl.A.shape==(7,657) and ctrl.soft and
              (ctrl.p.h,ctrl.p.gap,ctrl.p.end,ctrl.p.gtol,ctrl.stiffness)==(.8,'compliant','sync',2.e-5,1.) and
              ctrl.operator_identity==frame['operator'] and
              dict(W=inner.raw(ctrl.W),A=inner.raw(ctrl.A),H0=inner.raw(ctrl.shell._reference))==frame['frame'] and
              sites==c['sites'],'Different reconstructed physical field, source windows or original gate')
        statistics={
            'saved_shell_proposal':optional_record(a.out,'H080_657_saved_shell_proposal_scale_at_the_same_field.json',
                lambda:matrix_scale(inner,a.out,doc)),
            'saved_trial_algebra':optional_record(a.out,'H080_657_original_i43_i48_saved_array_algebra.json',
                lambda:saved_trial_algebra(inner,a.out,doc,ctrl,state['records'],p['algebra_search_pages'],
                                          (BASE/p['received'][0]).parent))}
        rule=make(5)
        try:
            check(rule.name=='g5t512' and json.loads(json.dumps(rule.stream.rule))==c['rule'] and
                  rule.stream.size==657 and rule.stream.foot.patches==sites,
                  'Different same-point source constructor')
            rule.bind_signed(x,1000*base['shell_J'],g,{k:base[k] for k in ('membrane_J','bending_J','shell_J')})
            integrate,compiled_sha=high_orders(inner,epoch,row,cm,ee,gg,cc,original_integrate)
            where=a.out/FOLDER
            data=integrate(where,ctrl,rule,x,d,base,g,sites,guard)
            data['uniform']=base
            check(set(data['orders'])=={'16','32'} and data['meridional_spans']==95 and
                  [inner.raw(x),inner.raw(d)]==doc['current_point'],'Incomplete or changed same-point source')
            comparisons={}
            new_proj={}
            for n,item in data['orders'].items():
                out=where/rule.name/('order_'+n)
                val=inner.physical.array(out,item['arrays']['projected_total'],652);new_proj[n]=val
                comparisons[n]=dict(projected_inf=item['actual']['projected_inf'],
                    difference_to_saved_8_inf=float(inner.np.max(abs(val-old_proj['8']))),
                    total_potential_difference_to_saved_8_Nmm=1000*(item['actual']['total_potential_J']-row['orders']['8']['actual']['total_potential_J']))
            comparisons['16_to_32_projected_inf']=float(inner.np.max(abs(new_proj['32']-new_proj['16'])))
            comparisons['old_4_to_8_projected_inf']=row['projected_4_to_8_inf']
            result=dict(schema=SCHEMA+'/actual',producer=mark,epoch=epoch,read_complete=True,
                 current_point=[inner.raw(x),inner.raw(d)],accepted_count=48,
                 accepted_source=doc['accepted_state']['source'],original_pending_unchanged=True,
                 uniform_source=row['uniform'],old_rectangle_source=row['rectangles'],old_material_record=row['source'],
                 exact_compiled_kernel_sha256=compiled_sha,positive_sources=data,comparisons=comparisons,
                 optional_observations=statistics,
                 original_gtol=ctrl.p.gtol,new_equilibria=0,new_accepted_steps=0,
                 original_4_8_reintegrated=False,uniform_reintegrated=False,
                 numerical_difference_gate_added=False,surface_tolerance_unchanged=True,
                 energy_differences_are_paired_work=False)
            save(a.out/OUT,result)
            return result
        finally:rule.stream.close()

    def forbidden(*args,**kwargs):
        raise ValueError('This same-point observation cannot recompute an old material field or enter an optimizer')

    saved_line='    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved'
    saved_new=saved_line+' as original_saved\n    def saved(folder,owner,compute):\n        check((folder/"identity.json").is_file(),"Missing retained natural or material input")\n        return original_saved(folder,owner,forbidden_old_compute)'
    # Build the new-space copy only after the genuine frozen-geometry context is installed.
    with patch.object(inner,'restore_work',restore),prior.legacy.bind_geometry(inner,child,old), \
            patch.object(inner.physical,'radial',forbidden),patch.object(inner.physical.panels,'integrate',forbidden), \
            patch.object(inner,'only_new_rectangle_columns',forbidden),patch.object(inner,'material_solver',forbidden):
        source=inspect.getsource(inner.new_space)
        source=once(source,saved_line,saved_new)
        source=once(source,'        initial=measure(z,d,5)[1]',
                    '        return observe_current(a,p,fresh,rule,sites,guard)\n        initial=measure(z,d,5)[1]')
        env=dict(inner.new_space.__globals__,observe_current=observe,forbidden_old_compute=forbidden)
        exec(compile(source,str(HERE)+'::same_point_after_true_frame','exec'),env)
        try:
            with patch.object(inner,'new_space',env['new_space']):
                result=inner.run(child)
            check(state['observations']==1,'No actual same-point observation')
            return result
        finally:
            if state['restored']:
                for ref in state['records']:member(a.out,ref)
                save(a.out/'H080_657_original_740_members_preserved.json',
                     dict(schema=SCHEMA+'/retained',archive=r['archive'],restore=p['restore'],
                          members=len(state['records']),inventory_sha256=sha256(inner.encoded(state['records'])).hexdigest(),
                          all_original_bytes_unchanged=True,accepted_count=48,new_accepted_steps=0))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        progress=None
        cursor=args.out/FOLDER/'g5t512'/'material_rectangles.npz'
        if cursor.is_file():
            import numpy as np
            with np.load(cursor,allow_pickle=False) as f:meta=json.loads(f['metadata'].item())
            progress=dict(member=cursor.relative_to(args.out).as_posix(),bytes=cursor.stat().st_size,
                          sha256=sha256(cursor.read_bytes()).hexdigest(),done=meta['done'],total=meta['total'],
                          owner_sha256=sha256(meta['field'].encode()).hexdigest(),payload=meta['payload'])
        save(args.out/STOP,dict(schema=SCHEMA+'/stop',type=type(exc).__name__,message=str(exc),
             trace=traceback.format_exc()[-8000:],new_equilibria=0,new_accepted_steps=0,new_rectangle_cursor=progress))
        raise
