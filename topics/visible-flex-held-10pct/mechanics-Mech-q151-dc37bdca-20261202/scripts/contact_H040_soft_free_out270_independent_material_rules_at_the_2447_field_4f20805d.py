"""Read the two independent material sources and the angular face grid of the measured spring-held 270-degree field."""
import argparse
from copy import copy
from io import BytesIO
import inspect
import json
from pathlib import Path
import re
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as physical
import numpy as np
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as common

HERE=Path(__file__).resolve()
BASE,check,raw,digest,save=physical.BASE,physical.check,physical.raw,physical.digest,common.save
RULES=((5,4096),(3,4096),(5,8192))
PARTS=physical.PARTS


def original(a,p,parent_out):
    receipt=common.signed(p['receipt'])
    earlier=common.signed(p['frame_receipt'])
    check(receipt['original_archive']==p['archive'] and receipt['primary_stationarity'] is True and
          receipt['source_axes']=={} and receipt['independent_face_grids']==[] and
          receipt['incoming_material_archive']==earlier['original_archive'] and earlier['physical_plan']==p['physical_plan'],
          'Different original 2447 source, frame, or independent rules')
    path=a.grid_dir/'actual_305.zip'
    common.download(p['archive'],path)
    check(digest(path)==p['archive']['archive_sha256'] and path.stat().st_size==p['archive']['archive_bytes'],
          'Different original 270-degree ZIP')
    current=receipt['current']
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate material member')
        docs={}
        for name,info in receipt['original_documents'].items():
            check(name==info['member'] and z.getinfo(name).file_size==info['bytes'],'Different original document')
            docs[name]=json.loads(common.extract(z,None,name,info['sha256']))
        report=docs['actual_peak_displacement_comparison.json']
        terminal=docs['peak_field/terminal.json']
        check(terminal['stage']=='real source field' and terminal['final']==report['observed']==current['observed'] and
              current['origin']==terminal['origin'] and report['actual_face']['grid']==receipt['face_grid']==[48,512] and
              terminal['operator']==current['operator']==report['current_operator'] and
              current['endpoint']==terminal['endpoint_sha256']==report['endpoint'] and
              current['endpoint_member']=='peak_field/'+terminal['endpoint'],'Different actual measured equilibrium')
        with np.load(BytesIO(common.extract(z,None,current['endpoint_member'],current['endpoint'])),allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            x,d=f['x'].copy(),f['d'].copy()
        contract=meta['model_contract']
        check(raw(x)==current['x'] and raw(d)==current['d'] and x.shape==(2451,) and d.shape==(2,) and
              meta['observed']==terminal['final'] and meta['origin']==current['origin'] and
              contract==earlier['current']['pointer']['model_contract'] and contract['parent']==report['source'],
              'Different physical state or signed material frame')
        arrays={}
        check(terminal['gradient_arrays']==receipt['gradient_arrays'],'Different five source gradients')
        for key,ref in terminal['gradient_arrays'].items():
            body=common.extract(z,None,'peak_field/'+ref['path'],ref['npz_sha256'])
            with np.load(BytesIO(body),allow_pickle=False) as f: val=f['values'].copy()
            check(list(val.shape)==ref['shape'] and raw(val)==ref['raw_sha256'] and np.isfinite(val).all(),
                  'Different archived '+key)
            arrays[key]=val
        check(raw(arrays['shell_gradient'])==current['gradient']['raw'],'Different complete G5/4096 material force')
        progress=[r for r in receipt['scalar_cursors'] if (r['x'],r['d'])==(raw(x),raw(d))]
        check(len(progress)==1 and progress[0]['done']==progress[0]['total']==2218 and
              progress[0]['gradient_sha256']==raw(arrays['shell_gradient']),'Incomplete original G5/4096 source')
        with np.load(BytesIO(z.read(progress[0]['member'])),allow_pickle=False) as saved:
            meta=json.loads(saved['metadata'].item())
            check(meta['next_tile']==2218 and np.array_equal(saved['gradient'],arrays['shell_gradient']) and
                  np.allclose(saved['sums'][:2],progress[0]['sum_membrane_bending_Nmm'],rtol=1e-13,atol=1e-14),
                  'Different complete G5/4096 tile sums or gradient')
        frames={n:r for n,r in earlier['source_members'].items() if n.startswith(('new_natural_frame/','new_material_work/'))}
        check(len(frames)==9,'Incomplete retained natural/material frame')
        for name,ref in frames.items():
            check(z.getinfo(name).file_size==ref['bytes'],'Different retained frame member size')
            common.extract(z,parent_out,name,ref['sha256'])
    return receipt,report,terminal,contract,x,d,arrays


def restore(a,p):
    if a.resume is None:return
    check(digest(a.resume)==a.resume_sha256,'Different continuation request')
    reg=json.loads(a.resume.read_bytes())
    check(reg['entry']==digest(HERE) and reg['plan']==a.plan_sha256 and reg['endpoint']==p['endpoint'],
          'Different source-correction registration')
    path=a.grid_dir/'continuation.zip'
    common.download(reg['archive'],path)
    check(digest(path)==reg['archive']['archive_sha256'] and path.stat().st_size==reg['archive']['archive_bytes'],
          'Different source-correction ZIP')
    pattern=r'accepted_material_field\.npz|fields/[0-9a-f]{64}_[0-9a-f]{64}/g(?:3t4096|5t4096|5t8192)/(?:original_uniform_tiles/current_source_partial\.npz|observed\.json|reference_arrays/(?:shell_gradient|projected_total)\.npz)'
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate continuation member')
        for name,ref in reg['members'].items():
            check(re.fullmatch(pattern,name) and z.getinfo(name).file_size==ref['bytes'],'Different continuation member')
            common.extract(z,a.out,name,ref['sha256'])


def correction(a,p,ctrl,x,d,guard,measure,result,output):
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    text=inspect.getsource(common.after)
    start='    x,d=x0.copy(),d0.copy()'
    end='    lower,_=measure(x,d,3)'
    check(text.count(start)==text.count(end)==1,'Different registered source-correction method')
    body=start+text.split(start,1)[1].split(end,1)[0]
    check('spring_stiffness=ctrl.stiffness' in body and 'hc[:n,:n]+=Hs' in body and 'for j in range(13):' in body,
          'Different spring tangent or Armijo update')
    body=body.replace('positive material','independent material').replace('positive_source_trials.jsonl','independent_source_trials.jsonl')
    env=dict(common.after.__globals__,assemble_loaded=assemble_loaded,direction=direction)
    exec(compile('def correct(a,p,ctrl,x0,d0,guard,measure,result,output):\n'+body+'    return x,d,data,v\n',
                 str(HERE)+'::same_material_space_correction','exec'),env)
    return env['correct'](a,dict(endpoint=p['endpoint'],correct=True),ctrl,x,d,guard,measure,result,output)


def assess(a,p,archived,ctrl,high,origin,model,guard,make):
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    receipt,report,t,contract,x0,d0,arrays=archived
    obs0=t['final']
    check(ctrl.soft and (ctrl.p.h,ctrl.p.end,ctrl.stiffness,ctrl.p.gtol)==(.4,'free',1.,2e-5) and
          ctrl.A.shape==(6,2451) and ctrl.W.shape==(2451,2445) and ctrl.operator_identity==t['operator'] and
          origin==t['origin'] and origin['index']==54 and origin['theta_deg']==270 and model==contract and
          [raw(ctrl.A),raw(ctrl.W),raw(ctrl.shell._reference)]==[contract[k] for k in ('A','W','H0')] and
          t['endpoint_sha256']==p['endpoint'],'Different retained 2447 directions, fixture or material origin')
    high.bind_signed(x0,1000*obs0['shell_J'],arrays['shell_gradient'],{k:obs0[k] for k in PARTS})
    traversals=high.traversals
    e,projected,replay=ctrl.read(high,x0,d0)
    _,cg,dg,_,_=ctrl.cp.value(x0,ctrl.theta,d0,ctrl.p.penalty)
    check(high.traversals==traversals and ctrl.allowed(replay) and np.allclose(e/1000,obs0['total_potential_J'],rtol=1e-10,atol=1e-12) and
          all(np.allclose(v,arrays[k],rtol=2e-7,atol=2e-8) for k,v in [('projected_total',projected),
          ('contact_gradient',cg),('contact_travel_gradient',dg),('spring_gradient',ctrl.stiffness*d0)]) and
          all(np.allclose(replay[k],obs0[k],rtol=2e-8,atol=2e-10) for k in ('finger_N','finger_travel_mm','projected_inf')),
          'Different complete accepted G5/4096 force, two springs or reactions')
    output=a.out/'actual_soft_free270_independent_rules_faces_and_same_space_correction.json'
    result=dict(origin=origin,operator=t['operator'],source_archive=p['archive'],original_endpoint=p['endpoint'],
                x0=raw(x0),d0=raw(d0),retained_space=[2451,2445,2],original_G5_4096=obs0,
                original_2435_to_2447=receipt['previous_and_current'],source_results={},faces={},
                accepted_updates=[],new_path_controls=0)
    save(output,result)
    def measure(xx,dd,order,nt):
        tag='g%dt%d'%(order,nt)
        if tag=='g5t4096' and np.array_equal(xx,x0) and np.array_equal(dd,d0):
            return dict(rule=tag,arrays=t['gradient_arrays'],archive=p['archive']['archive_sha256']),(
                e,arrays['projected_total'],obs0,arrays['shell_gradient'])
        folder=a.out/'fields'/(raw(xx)+'_'+raw(dd))/tag
        record=folder/'observed.json'
        if not record.is_file():
            guard()
            rule=make(order,nt,32 if order==5 else 16,0.)
            try:
                check(rule.name==tag and rule.stream.size==2451 and len(rule.stream.u)==nt and
                      rule.stream.rule['order']==order,'Different uniform source rule')
                common.radial(folder,ctrl,xx,dd,rule,origin)
                _,proj,obs=ctrl.read(rule,xx,dd)
                g=rule(xx)[1]
                refs=preserve_arrays(folder,dict(shell_gradient=g,projected_total=proj))
                save(record,dict(rule=tag,actual=obs,arrays=refs))
            finally:rule.stream.close()
        rec=json.loads(record.read_bytes());obs=rec['actual']
        check(obs['source_rule']==rec['rule']==tag and obs['operator_identity']==ctrl.operator_identity and
              (obs['x_sha256'],obs['d_sha256'])==(raw(xx),raw(dd)) and dd.shape==(2,),'Different material field or spring travel')
        g=common.array(folder,rec['arrays']['shell_gradient'],2451)
        proj=common.array(folder,rec['arrays']['projected_total'],2447)
        return dict(rule=tag,arrays=rec['arrays']),(1000*obs['total_potential_J'],proj,obs,g)
    def read_faces(xx,dd):
        ident=raw(xx)+'_'+raw(dd)
        if ident in result['faces']:return
        levels={}
        stats=ctrl.cp.value(xx,ctrl.theta,dd,ctrl.p.penalty)[-1]
        for nt in (512,1024):
            key='48x'+str(nt)
            if nt==512 and np.array_equal(xx,x0) and np.array_equal(dd,d0):
                levels[key]=dict(envelope=receipt['current_envelope'],coordinates=receipt['current_peaks'])
            else:
                guard()
                lvl=read_level(ctrl.shell,[('loaded',origin['index'],stats,xx,dd)],48,nt)[0]
                levels[key]=dict(envelope=envelope(lvl),coordinates=lvl['extrema'])
        levels['comparison']={k:compare(levels['48x512']['envelope'][k],v) for k,v in levels['48x1024']['envelope'].items()}
        result['faces'][ident]=levels
        save(output,result)
    def read_sources(xx,dd):
        key=raw(xx)+'_'+raw(dd);sources={}
        v0=measure(xx,dd,5,4096)[1]
        for order,nt in RULES:
            data,v=measure(xx,dd,order,nt)
            row=v[2]
            delta={k:compare(v0[2][k],row[k],near_zero=k.endswith('_Nm')) for k in
                ('membrane_J','bending_J','shell_J','total_potential_J','contact_J','finger_J','amplitude_ratio',
                 'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}
            for k in ('finger_N','finger_travel_mm'):
                delta[k]=[compare(f,g) for f,g in zip(v0[2][k],row[k],strict=True)]
            for name in ('middle','exterior','interior'):
                def peak(source):
                    ext=source['quadrature_strain_extrema']
                    return max(abs(ext[name+'_min']),abs(ext[name+'_max']))
                delta[name+'_max_abs_strain']=compare(peak(v0[2]),peak(row))
            sources[data['rule']]=dict(actual=row,force_arrays=data,stationary=bool(ctrl.allowed(row)),
                                       versus_g5t4096=delta,projected_difference_inf=float(np.max(abs(v0[1]-v[1]))))
            result['source_results'][key]=sources
            save(output,result)
        return sources
    read_faces(x0,d0)
    initial=read_sources(x0,d0)
    target=next(((o,n) for o,n in ((5,8192),(3,4096)) if not initial['g%dt%d'%(o,n)]['stationary']),None)
    xx,dd=x0,d0
    if target:
        result['correction_source']='g%dt%d'%target
        save(output,result)
        xx,dd,_,v=correction(a,p,ctrl,x0,d0,guard,lambda x,d,order:measure(x,d,*target),result,output)
        result['corrected_rule_stationary']=bool(ctrl.allowed(v[2]))
        save(output,result)
    final=read_sources(xx,dd)
    read_faces(xx,dd)
    retained=result['faces'][raw(xx)+'_'+raw(dd)]['48x512']['envelope']
    result['final_surface_versus_2435_at_48x512']={k:compare(report['old_face']['envelope'][k],retained[k])
        for k in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')}
    result.update(stage='material and face sources measured at the actual retained field',final_x=raw(xx),final_d=raw(dd),
                  all_sources_stationary=all(item['stationary'] for item in final.values()))
    save(output,result)


class Complete(Exception):
    pass


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different source-check plan')
    p=json.loads(a.plan.read_bytes())
    for name,sig in p['operators']:
        check(digest(BASE/name)==sig,'Different source operator '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    sub=copy(a)
    sub.plan=BASE/p['physical_plan'][0];sub.plan_sha256=p['physical_plan'][1]
    sub.out=a.grid_dir/'signed_2447_frame'
    sub.resume=sub.resume_sha256=None
    archived=original(a,p,sub.out)
    restore(a,p)
    def inspect_field(original_solver,folder,ctrl,high,initial,seed,origin,contract,guard,make,old_face):
        assess(a,p,archived,ctrl,high,origin,contract,guard,make)
        raise Complete()
    # Intercept only the 2447-space window construction. The nested 2435 assembly uses its original windows.
    original_dispatch=physical.owner.run
    def assemble(args):
        import contact_H040_pressure4096_correct_4f20805d as method
        original_solver=method.stationary_field
        def dispatch(*values,**options):
            # The parent has verified and installed its frozen Koiter modules at this point.
            import contact_H040_strain_peak_material_windows_4f20805d as windows
            signed_windows=archived[3]['parent']['new_windows']
            original_windows=windows.windows
            def stored_windows(sh,foot,face):
                added,hits=original_windows(sh,foot,face)
                check(len(added.patches)==len(signed_windows)==4 and all(
                    old['label']==new['label'] and old['source_peak']==new['source_peak'] and
                    all(np.isclose(old[k],new[k],rtol=2e-8,atol=2e-10) for k in old if k not in ('label','source_peak'))
                    for old,new in zip(added.patches,signed_windows,strict=True)),'Different original measured supports')
                return type(added)(signed_windows),hits
            with patch.object(windows,'windows',stored_windows),patch.object(windows,'correct_and_read',inspect_field):
                return original_solver(*values,**options)
        with patch.object(method,'stationary_field',dispatch):
            return original_dispatch(args)
    with patch.object(physical.owner,'run',assemble):
        try:physical.run(sub)
        except Complete:return 0
    raise ValueError('The retained 2447 operator was not reached')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=270.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        save(a.out/'failure_2447_independent_material_sources.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
