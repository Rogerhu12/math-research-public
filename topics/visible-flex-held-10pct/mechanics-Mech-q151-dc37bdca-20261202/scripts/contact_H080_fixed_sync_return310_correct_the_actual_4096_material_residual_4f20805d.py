"""Correct the measured return-310 state on its 4096-node rule in the original held space."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
import re
import traceback
from zipfile import ZipFile

import numpy as np
import contact_H080_fixed_sync_return310_independent_material_rules_at_the_actual_3599_field_4f20805d as source
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as common

HERE=Path(__file__).resolve()
BASE,check,digest,raw,save=source.BASE,source.checked,source.digest,source.raw,common.save
MEMBER='actual_return310_same_3599_field_independent_material_rules.json'
SAVED='independent/g5t4096/current_source_partial.npz'


def original_integral(a,p):
    spec=p['archive']
    archive=a.grid_dir/'original_301_4096.zip'
    common.download(spec,archive)
    check(archive.stat().st_size==spec['archive_bytes'] and digest(archive)==spec['archive_sha256'],
          'Different actual 4096 source archive')
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate original source member')
        body=common.extract(z,None,MEMBER,p['report_sha256'])
        doc=json.loads(body)
        check(doc['stage']=='same-field material sources measured' and list(doc['sources'])==['g5t4096'] and
              doc['x']==p['x'] and doc['endpoint']==p['endpoint'] and doc['operator']==p['operator'] and
              (doc['origin']['index'],doc['origin']['theta_deg'],doc['origin']['direction'])==(82,310,'decreasing'),
              'Different original held state')
        record=doc['sources']['g5t4096']
        check(not record['stationary'] and record['six_within_two_percent'] and
              record['projected_inf']==record['actual']['projected_inf'] and record['actual']['source_rule']=='g5t4096',
              'Different starting material residual')
        root=a.out/'original_4096'
        folder=root/'independent/g5t4096'
        for ref in record['complete_gradient_arrays'].values():
            common.extract(z,root,'independent/g5t4096/'+ref['path'],ref['npz_sha256'])
        path=root/SAVED
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_bytes(z.read(SAVED))
        forces=record['complete_gradient_arrays']
        g=common.array(folder,forces['shell_gradient'],3606)
        proj=common.array(folder,forces['projected_total'],3599)
        check(raw(proj)==record['projected_sha256'],'Different saved projected material force')
    return doc,root,g,proj


def restore(a,p):
    if a.resume is None:return
    check(digest(a.resume)==a.resume_sha256,'Different correction resume registration')
    reg=json.loads(a.resume.read_bytes())
    check(reg['entry']==digest(HERE) and reg['plan']==a.plan_sha256 and reg['endpoint']==p['endpoint'],
          'Different measured correction source')
    zfile=a.grid_dir/'last_correction.zip'
    common.download(reg['archive'],zfile)
    check(digest(zfile)==reg['archive']['archive_sha256'] and zfile.stat().st_size==reg['archive']['archive_bytes'],
          'Different actual correction archive')
    names=r'(accepted_material_field\.npz|proposals/[0-9]+\.npz|fields/[0-9a-f]{64}_[0-9a-f]{64}/g(?:3t2048|5t2048|5t4096)/(?:original_uniform_tiles/current_source_partial\.npz|observed\.json|reference_arrays/(?:shell_gradient|projected_total)\.npz))'
    with ZipFile(zfile) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate continuation member')
        for name,ref in reg['members'].items():
            check(re.fullmatch(names,name) is not None and z.getinfo(name).file_size==ref['bytes'],
                  'Different correction member or size')
            common.extract(z,a.out,name,ref['sha256'])


def proposal(folder,i,ctrl,x,d,v,radius,Hs,guard):
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    target=folder/'proposals'/('%d.npz'%i)
    owner=dict(operator=ctrl.operator_identity,x=raw(x),d=raw(d),projected=raw(v),radius=radius,iteration=i)
    if target.exists():
        with np.load(target,allow_pickle=False) as f:
            rec=json.loads(f['metadata'].item());delta=f['delta'].copy()
        check(rec['owner']==owner and rec['sha256']==raw(delta) and delta.shape==(3599,),
              'Different saved trial direction')
        return delta,rec['shift']
    hk,_,_,_=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=None,guard=guard)
    hk+=Hs
    delta,shift=direction(hk,v,radius)
    target.parent.mkdir(parents=True,exist_ok=True)
    tmp=target.with_suffix('.tmp')
    with tmp.open('wb') as f:
        np.savez(f,delta=delta,metadata=np.array(json.dumps(dict(owner=owner,sha256=raw(delta),shift=shift))))
    tmp.replace(target)
    return delta,shift


def trust_steps(a,p,ctrl,x0,d0,guard,measure,result,output):
    # Keep the registered held-shell BFGS, sign of work, trial constraints, Armijo and state persistence.
    text=inspect.getsource(common.after)
    start='    x,d=x0.copy(),d0.copy()'
    end='    lower,_=measure(x,d,3)'
    check(text.count(start)==text.count(end)==1,'Changed original trust-correction body')
    body=start+text.split(start,1)[1].split(end,1)[0]
    c0='            hc,_,_,active=assemble_loaded('
    c1='            delta,shift=direction(hc,v[1],radius)'
    check(body.count(c0)==body.count(c1)==1,'Changed contact tangent search')
    pre,rest=body.split(c0,1)
    body=pre+'            n=ctrl.W.shape[1]\n            delta,shift=proposal(a.out,it,ctrl,x,d,v[1],radius,Hs,guard)'+rest.split(c1,1)[1]
    body=body.replace('original positive material rules measured','measured 4096 balance at accepted field')
    body=body.replace('accepted positive material correction','accepted measured 4096 correction')
    body=body.replace('positive_source_trials.jsonl','actual_4096_trials.jsonl')
    env=dict(common.after.__globals__,proposal=proposal)
    exec(compile('def correct(a,p,ctrl,x0,d0,guard,measure,result,output):\n'+body+'    return x,d,data,v\n',
                 str(HERE)+'::registered_held_correction','exec'),env)
    return env['correct'](a,dict(correct=True,endpoint=p['endpoint']),ctrl,x0,d0,guard,measure,result,output)


def correct(a,p,prior,ctrl,make,t,ptr,x,d,arrays,old_report,origin,model,guard):
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    doc,root,gg,pp=prior
    check(doc['endpoint']==t['endpoint_sha256'] and doc['operator']==ctrl.operator_identity and doc['origin']==origin and
          doc['actual_2048']==t['final'] and doc['original_archive']==source.document(p['original_plan'])['archive'] and
          ctrl.A.shape==(7,3606) and ctrl.W.shape==(3606,3599) and (raw(x),raw(d))==(doc['x'],doc['d']) and
          not ctrl.soft and ctrl.p.gap=='fixed' and ctrl.p.end=='sync' and ctrl.p.gtol==2e-5,
          'Different original 7 constraints, held state or material space')
    old=doc['sources']['g5t4096'];oldrow=old['actual']
    rule=make(5,4096,32,0.)
    try:
        path=root/SAVED
        with np.load(path,allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            check(meta['next_tile']==len(rule.stream.schedule) and np.array_equal(f['gradient'],gg),
                  'The original 4096 source is missing material tiles or has a different gradient')
        # Original accumulator revalidates every metadata field, tile schedule and array payload.
        # Its cursor is already at len(schedule), so its material loop has zero iterations.
        source.checkpoint(root,ctrl,t,rule)
        en,pj,row=ctrl.read(rule,x,d)
        check(np.array_equal(rule(x)[1],gg) and np.allclose(pj,pp,rtol=2e-7,atol=2e-8) and
              abs(en/1000-oldrow['total_potential_J'])<1.e-12 and
              source.observables(row)==source.observables(oldrow),'Different recovered complete 4096 evaluation')
    finally:rule.stream.close()
    output=a.out/'actual_return310_4096_correction_and_final_sources.json'
    result=dict(origin=origin,operator=ctrl.operator_identity,space=[3606,3599],A=model['A'],W=model['W'],H0=model['H0'],
                original_field=p['endpoint'],original_archive=p['archive'],original_4096=oldrow,
                original_source_tiles=meta['next_tile'],old_4096_partial_sha256=digest(path),accepted_updates=[],
                stage='complete original 4096 source restored')
    save(output,result)
    def measure(xx,dd,order,nt=4096):
        tag='g%dt%d'%(order,nt)
        folder=a.out/'fields'/(raw(xx)+'_'+raw(dd))/tag
        same=np.array_equal(x,xx) and np.array_equal(d,dd)
        if same and tag=='g5t4096':
            return dict(rule=tag,x=raw(x),d=raw(d),arrays=old['complete_gradient_arrays']),(en,pp,oldrow,gg)
        if same and tag=='g5t2048':
            f=t['final']
            return dict(rule=tag,x=raw(x),d=raw(d),arrays=t['gradient_arrays']),(1000*f['total_potential_J'],
                    arrays['projected_total'],f,arrays['shell_gradient'])
        record=folder/'observed.json'
        if not record.is_file():
            guard()
            rule=make(order,nt,32 if order==5 else 16,0.)
            try:
                check(rule.name==tag and list(rule.stream.rule[k] for k in ('order','nt','cap_panels'))==
                      [order,nt,32 if order==5 else 16],'Different material rule')
                common.radial(folder,ctrl,xx,dd,rule,origin)
                _,projected,obs=ctrl.read(rule,xx,dd)
                full=rule(xx)[1]
                refs=preserve_arrays(folder,dict(shell_gradient=full,projected_total=projected))
                save(record,dict(rule=tag,actual=obs,arrays=refs))
            finally:rule.stream.close()
        r=json.loads(record.read_bytes());obs=r['actual']
        check(r['rule']==obs['source_rule']==tag and obs['operator_identity']==ctrl.operator_identity and
              (obs['x_sha256'],obs['d_sha256'])==(raw(xx),raw(dd)) and dd.shape==(2,) and np.array_equal(dd,d),
              'Different saved source or fixed-gap state')
        grad=common.array(folder,r['arrays']['shell_gradient'],3606)
        projected=common.array(folder,r['arrays']['projected_total'],3599)
        return dict(rule=tag,x=raw(xx),d=raw(dd),arrays=r['arrays']),(1000*obs['total_potential_J'],projected,obs,grad)
    xx,dd,meta,v=trust_steps(a,p,ctrl,x,d,guard,measure,result,output)
    result.update(current=v[2],primary=meta,primary_stationary=ctrl.allowed(v[2]),current_x=raw(xx),current_d=raw(dd))
    save(output,result)
    if not result['primary_stationary']:return
    sources={}
    for order,nt in ((5,2048),(3,2048)):
        s,vv=measure(xx,dd,order,nt)
        obs=vv[2]
        six={k:compare(source.observables(obs)[k],value) for k,value in source.observables(v[2]).items()}
        sources[s['rule']]=dict(actual=obs,arrays=s['arrays'],stationary=ctrl.allowed(obs),versus_4096=six,
             reactions={k:compare(obs[k],v[2][k],near_zero=True) for k in
                        ('upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')})
        result['same_field_sources']=sources
        save(output,result)
    stats=ctrl.cp.value(xx,ctrl.theta,dd,ctrl.p.penalty)[-1]
    result['faces']={}
    levels=[]
    for nr,nt in ((48,512),(96,512)):
        guard()
        level=read_level(ctrl.shell,[('loaded',origin['index'],stats,xx,dd)],nr,nt)[0]
        levels.append(level)
        result['faces'][str(nr)+'x'+str(nt)]=dict(envelope=envelope(level),coordinates=level['extrema'])
        save(output,result)
    result.update(stage='corrected 4096 field and independent material and face sources measured',
                  face_comparison=compare_envelopes(*levels),previous_face=old_report['current_face'],
                  signed_face_changes={k:compare(old_report['current_face']['coordinates'][k]['strain'],hit['strain'])
                  for k,hit in levels[-1]['extrema'].items()})
    save(output,result)


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different return-310 correction plan')
    p=json.loads(a.plan.read_bytes())
    for path,signature in p['operators']:
        check(digest(BASE/path)==signature,'Changed registered correction or physical entry '+path)
    source.document(p['original_plan'])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a,p)
    previous=original_integral(a,p)
    parent=copy(a);parent.out=a.grid_dir/'recovered_301';parent.out.mkdir(exist_ok=True)
    parent.plan,parent.plan_sha256=BASE/p['original_plan'][0],p['original_plan'][1]
    parent.resume=None;parent.resume_sha256=None
    anchor='        from contact_H040_strain_peak_material_windows_4f20805d import compare'
    invoke='        correction(ctrl,make_rule,t,ptr,x,d,arrays,report,origin,model,guard)\n        raise Finished()\n'
    rebuilt=common.replace(source.run,anchor,invoke+anchor,
                    correction=lambda *args:correct(a,p,previous,*args))
    return rebuilt(parent)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=4);cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_return310_4096_correction.json',dict(type=type(exc).__name__,error=str(exc),
             trace=traceback.format_exc()[-6000:]))
        raise
