"""Resolve the two measured surface extrema at the 270-degree spring-held 0.4 mm field."""
import argparse
from copy import copy
from io import BytesIO
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
from zipfile import ZipFile
import inspect
import json
import traceback
import contact_H040_soft_free_out270_independent_material_rules_at_the_2447_field_4f20805d as previous

np = previous.np

BASE, check, raw, digest, save = previous.BASE, previous.check, previous.raw, previous.digest, previous.save
common = previous.common


def load_parent(a, p, archived, ctrl):
    receipt, report, terminal, contract, x, d, forces = archived
    summary = common.signed(p['measured_2447'])
    ident = raw(x) + '_' + raw(d)
    check(summary['accepted_updates'] == [] and summary['all_sources_stationary'] and
          summary['final_x'] == raw(x) == p['x'] and summary['final_d'] == raw(d) == p['d'] and
          summary['original_endpoint'] == terminal['endpoint_sha256'] == p['endpoint'] and
          summary['operator'] == ctrl.operator_identity == p['operator'] and
          summary['retained_space'] == [2451,2445,2] and contract['A'] == raw(ctrl.A) and contract['W'] == raw(ctrl.W),
          'Different accepted 2447 field or physical owner')
    axes = summary['source_results'][ident]
    grids = summary['faces'][ident]
    check(report['actual_face']['envelope'] == grids['48x512']['envelope'] and
          report['actual_face']['coordinates'] == grids['48x512']['coordinates'] and
          all(axes[tag]['stationary'] and axes[tag]['actual']['projected_inf'] <= ctrl.p.gtol
              for tag in ('g5t4096','g3t4096','g5t8192')), 'Different independent equilibrium')
    for source in axes.values():
        for value in source['versus_g5t4096'].values():
            for item in value if isinstance(value,list) else [value]:
                check(item['within_two_percent'] is not False,'Different received independent-source comparison')
    for label in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'):
        check(grids['comparison'][label]['within_two_percent'] is True,'Different received angular surface comparison')
    for label in ('exterior_min','interior_max'):
        check(grids['48x512']['coordinates'][label] == grids['48x1024']['coordinates'][label] and
              grids['48x512']['coordinates'][label] == p['sites'][label], 'Different measured surface extremum')
    spec = p['material_archive']
    path = a.grid_dir/'actual_338_independent_material.zip'
    common.download(spec,path)
    check(path.stat().st_size == spec['archive_bytes'] and digest(path) == spec['archive_sha256'],
          'Different archive of the completed 2447 material sources')
    materials = {'g5t4096': (terminal['final'], forces['shell_gradient'], forces['projected_total'])}
    with ZipFile(path) as z:
        check(len(z.namelist()) == len(set(z.namelist())), 'Duplicate source members')
        check(common.extract(z,None,Path(p['measured_2447'][0]).name,p['measured_2447'][1]) ==
              (BASE/p['measured_2447'][0]).read_bytes(), 'Different measured source summary')
        for tag, tiles in [('g3t4096',1308),('g5t8192',2218)]:
            prefix = 'fields/'+ident+'/'+tag+'/'
            def extract(member):
                meta = p['complete_members'][prefix+member]
                check(z.getinfo(prefix+member).file_size == meta['bytes'], 'Changed complete-source member')
                return common.extract(z,None,prefix+member,meta['sha256'])
            record = json.loads(extract('observed.json'))
            ref = axes[tag]['force_arrays']['arrays']
            observed = record['actual']
            check(record['arrays'] == ref and observed == axes[tag]['actual'] and
                  observed['operator_identity'] == p['operator'] and observed['x_sha256'] == raw(x) and
                  observed['d_sha256'] == raw(d) and record['rule'] == tag, 'Different complete-source record')
            values = []
            for key, n in [('shell_gradient',2451),('projected_total',2447)]:
                r = ref[key]
                with np.load(BytesIO(extract(r['path'])),allow_pickle=False) as f:
                    val = f['values'].copy()
                check(val.shape == (n,) and raw(val) == r['raw_sha256'] and
                      r['npz_sha256'] == p['complete_members'][prefix+r['path']]['sha256'],
                      'Different source gradient or projection')
                values.append(val)
            with np.load(BytesIO(extract('original_uniform_tiles/current_source_partial.npz')),allow_pickle=False) as f:
                check(json.loads(f['metadata'].item())['next_tile'] == tiles and
                      np.array_equal(f['gradient'],values[0]) and np.allclose(
                      f['sums'][:2],1000*np.array([observed['membrane_J'],observed['bending_J']]),rtol=1e-12,atol=1e-12),
                      'Different complete measured material integral')
            materials[tag] = (observed,*values)
    return summary, materials


def material_curvature(shell,x,old,face):
    from contact_readback_4f20805d import Sample
    from contact_material_footprint_ritz_4f20805d import Footprints
    from q151_ritz import forms
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows

    class PrincipalWindows(PeakWindows):
        def scalar_jets(self,chart,q,u,side):
            original=Footprints.scalar_jets(self,chart,q,u,side)
            result=[]
            for i,p in enumerate(self.patches):
                aa,ab,bb=p['principal_quadratic_coefficients']
                xx,xy,yy=np.moveaxis(original[...,6*i+3:6*i+6],-1,0)
                result.append(aa*xx+ab*xy+bb*yy)
            return np.stack(result,axis=-1)

    rows=face['coordinates']
    peaks=[rows['exterior_min'],rows['interior_max']]
    check(len(old.old.patches)==2 and len(old.added.patches)==4 and old.size==48 and
          all(v['side']==1 and v['chart']=='shoulder' and v['u_rad']==np.pi for v in peaks),
          'Different two surface extrema or existing displacement windows')
    parent_windows=[r for r in old.added.patches if r['label'].endswith('_faces') and r['u0']==peaks[0]['u_rad']]
    check(len(parent_windows)==1 and parent_windows[0]['radius_to_equivalent_active_disk']==2.5,
          'Different retained surface window or support width')
    patches=[]
    witnesses=[]
    for i,p in enumerate(peaks):
        q,u=p['q'],p['u_rad']
        ref=parent_windows[0]
        check(ref['source_peak']['side']==p['side'] and ref['u0']==u,'Different retained contact side')
        request=dict(label=('exterior' if i==0 else 'interior')+'_principal_curvature',
                     area_mm2=np.pi*ref['radius_mm']**2,
                     pressure_peak_material=dict(chart='shoulder',side=p['side'],q=q,u=u))
        window=Footprints.from_pressure(shell,[request],(1.,)).patches[0]
        check(np.isclose(window['radius_mm'],ref['radius_mm'],rtol=2e-15,atol=0),'Different measured width')
        s=Sample(shell,'shoulder',p['side'],np.array([q]),np.array([u]))
        a,b,_,_=forms(s.field.jets(x))
        e=np.asarray(s.components([(v-w)/2 for v,w in zip(a,s.a)]))
        k=np.asarray(s.components([v-w for v,w in zip(b,s.b)]))
        e00,e01,e11=(e+(-1 if i==0 else 1)*s.offset*k).reshape(3)
        ev,vec=np.linalg.eigh([[e00,e01],[e01,e11]])
        check(np.isclose(ev[i],p['strain'],atol=2e-11,rtol=2e-8),'Different signed face principal strain')
        v=vec[:,i]
        dq,du=float(s.t11.item()*v[0]),float(s.t21.item()*v[0]+s.t22.item()*v[1])
        aq,au,bb=window['g_sigma_sigma'],window['g_u_u'],window['g_sigma_u']
        sq=np.sqrt(aq)
        n=np.array([p['side']*sq*dq+(bb/sq)*du,np.sqrt(au-bb*bb/aq)*du])
        check(abs(float(n@n)-1)<1e-8,'Different reference material direction')
        nx,ny=n/np.linalg.norm(n)
        window['principal_quadratic_coefficients']=[float(nx*nx),float(2*nx*ny),float(ny*ny)]
        patches.append(window)
        witnesses.append(dict(face=p,eigenvalues=ev.tolist(),material_direction=n.tolist()))
    local=PrincipalWindows(patches)
    q=np.array([r['q'] for r in peaks])
    u=np.array([r['u_rad'] for r in peaks])
    jets=local.scalar_jets('shoulder',q,u,1)
    check(jets.shape==(6,2,2) and np.linalg.matrix_rank(jets[3:].reshape(-1,2))==2 and
          all(np.max(abs(jets[:3,i,i]))<1e-10 for i in range(len(peaks))),'Different value, gradient or curvature at either measured face extremum')
    return local,dict(signed_sites=witnesses,retained_surface_windows=parent_windows,
                      new_curvature_windows=local.patches,paired_material_jets=jets.tolist())


def next_space(a,p,archived,ctrl,old_rule,origin,contract,guard):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H040_M16_pressure_footprint_correct_4f20805d import saved,frame
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows, PeakStream, compare
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_source_predict_correct_4f20805d import ShellRule
    _,report,t,original_contract,x,d,arrays=archived
    old=old_rule.stream
    check(contract==original_contract and origin==t['origin'] and origin['index']==54 and origin['theta_deg']==270 and
          original_contract['A']==raw(ctrl.A) and original_contract['W']==raw(ctrl.W) and
          original_contract['H0']==raw(ctrl.shell._reference) and ctrl.A.shape==(6,2451) and ctrl.W.shape==(2451,2445) and
          (ctrl.soft,ctrl.stiffness,ctrl.p.end,ctrl.p.h,ctrl.p.contact_radial,ctrl.p.contact_angular,ctrl.p.penalty,ctrl.p.gtol)==
          (True,1.,'free',.4,96,3072,128.,2e-5) and old_rule.name=='g5t4096' and
          old.old.size==2403 and old.foot.size==48,'Different original material, six controls or two springs')
    summary,materials=load_parent(a,p,archived,ctrl)
    close=lambda v,w: np.allclose(v,w,rtol=2e-7,atol=2e-8)
    f=t['final']
    old_rule.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],{k:f[k] for k in previous.PARTS})
    evaluations=old_rule.traversals
    previous_measure=ctrl.read(old_rule,x,d)
    check(old_rule.traversals==evaluations and ctrl.allowed(previous_measure[2]) and
          close(previous_measure[1],arrays['projected_total']), 'Different retained equilibrium or gradient')
    face=report['actual_face']
    added,hits=material_curvature(ctrl.shell,x,old.foot,face)
    windows=JoinedWindows(old.foot,added)
    sh=augmented_shell(old.old,windows)
    cp=augmented_contact(type(ctrl.cp)(old.old,96,3072,10.),sh,windows)
    parent=dict(field=p['endpoint'],x=raw(x),d=raw(d),operator=ctrl.operator_identity,
                A=raw(ctrl.A),W=raw(ctrl.W),H0=raw(ctrl.shell._reference),windows=added.patches,
                plan=a.plan_sha256,source=p['measured_2447'])
    # Curvature can be nonzero on a node where the displacement shape itself vanishes.
    active_terms=common.replace(shell_terms,'np.any(scalar[0]!=0.,axis=(0,2))',
                                'np.any(scalar!=0.,axis=(0,1,3))')
    def increment(order,nt):
        tag='g%dt%d'%(order,nt)
        def work():
            direction=np.cos(.713*(1+np.arange(6)));direction/=np.linalg.norm(direction)
            rule=RadialRule(old.sp.geometry,order,nt,32 if order==5 else 16)
            g,G,V,details=active_terms(ctrl.shell,x,added,rule,nt,direction)
            fd=details['central_shell_action_Nmm'];value=details['source_action_Nmm']
            check(abs(value-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(value)),
                  'Different directional material work at the two surface extrema')
            return dict(g=g,gram=G,source_map=V),details
        return saved(a.out/'new_material_work'/tag,dict(parent,rule=tag),work)
    partial,witness=increment(5,4096)
    mats,native=saved(a.out/'new_natural_frame',parent,lambda:frame(sh,ctrl.shell,added,ctrl.A,ctrl.W,
                                        ctrl.shell._reference,partial['source_map'],guard))
    H=np.block([[ctrl.shell._reference,mats['cross']],[mats['cross'].T,mats['small']]])
    W=np.block([[ctrl.W,mats['top']],[np.zeros((6,2445)),mats['local']]])
    A=np.column_stack((ctrl.A,np.zeros((6,6))))
    check(W.shape==(2457,2451) and np.array_equal(W[:2451,:2445],ctrl.W) and
          np.array_equal(H[:2451,:2451],ctrl.shell._reference) and
          np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Changed retained coordinates or gauge')
    sh._reference=H
    def whiten(rows):
        check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
              'Different original upper control rows')
        return W
    sh.whitener=whiten
    try:ex=type(ctrl.ex)(sh,None,ctrl.p)
    finally:del sh.whitener
    ex.W=ex.Wrel=W;ex.constraint_rows=A
    contract=dict(parent=parent,A=raw(A),W=raw(W),H0=raw(H),source='g5t4096')
    fresh=type(ctrl)(sh,ex,cp,W,ctrl.p,ctrl.theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
    z=np.r_[x,np.zeros(6)]
    cg,contact_work=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
    _,gc,gd,_,_=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:2451],arrays['contact_gradient']) and close(gc[2451:],cg) and close(gd,arrays['contact_travel_gradient'])
          and close(ctrl.stiffness*d,arrays['spring_gradient']), 'Different contact gradient or either spring')
    class Source(PeakStream):
        def __init__(self,order,nt,cap):
            check(len(old.old.basis.extra)==27 and (windows.old.size,windows.added.size)==(48,6),
                  'Different retained windows or six new curvature columns')
            StreamedShell.__init__(self,old.old,old.sp,None,'source',nt,None,cap,order,
                                   a.grid_dir/'new_source',0.,a.tile_rings,guard)
            self.foot=windows;self.size=old.old.size+windows.size;self.calibrated=set()
            def record(row):
                with (a.out/'peak_tangent.jsonl').open('a') as out:out.write(json.dumps(row)+'\n')
            self.record=record
    (a.grid_dir/'new_source').mkdir(parents=True,exist_ok=True)
    output=a.out/'actual_H040_soft_free270_surface_curvature_space_and_measured_material_sources.json'
    result=dict(field=p['endpoint'],origin=origin,material_parent=p['measured_2447'],
                old_dimensions=[2451,2445,2],new_dimensions=[2457,2451,2],old_operator=ctrl.operator_identity,
                operator=fresh.operator_identity,frame={k:contract[k] for k in ('A','W','H0')},
                windows=hits,witness=witness,natural_frame=dict(native,scope='Six surface-curvature displacement coordinates'),
                contact_work=contact_work,accepted_updates=[],source_results={},face_grids={},new_path_controls=0)
    save(output,result)
    def measure(xx,dd,order,nt):
        tag='g%dt%d'%(order,nt)
        directory=a.out/'fields'/(raw(xx)+'_'+raw(dd))/tag
        path=directory/'observed.json'
        if not path.exists():
            guard()
            rule=ShellRule(Source(order,nt,32 if order==5 else 16),tag)
            try:
                if np.array_equal(xx,z) and np.array_equal(dd,d):
                    observed,parent_g,parent_proj=materials[tag]
                    new_g=partial['g'] if tag=='g5t4096' else increment(order,nt)[0]['g']
                    rule.bind_signed(xx,1000*observed['shell_J'],np.r_[parent_g,new_g],{k:observed[k] for k in previous.PARTS})
                    unused=rule.traversals
                    _,proj,obs=fresh.read(rule,xx,dd)
                    check(rule.traversals==unused and close(np.r_[proj[:2445],proj[-2:]],parent_proj) and
                          close(obs['total_potential_J'],observed['total_potential_J']),'Changed retained source at zero embedding')
                else:
                    common.radial(directory,fresh,xx,dd,rule,origin)
                    _,proj,obs=fresh.read(rule,xx,dd)
                directory.mkdir(parents=True,exist_ok=True)
                refs=preserve_arrays(directory,dict(shell_gradient=rule(xx)[1],projected_total=proj))
                save(path,dict(rule=tag,actual=obs,arrays=refs))
            finally:rule.stream.close()
        rec=json.loads(path.read_bytes());obs=rec['actual']
        check(obs['source_rule']==rec['rule']==tag and obs['operator_identity']==fresh.operator_identity and
              (obs['x_sha256'],obs['d_sha256'])==(raw(xx),raw(dd)), 'Different measured trial field')
        proj=common.array(directory,rec['arrays']['projected_total'],2453)
        g=common.array(directory,rec['arrays']['shell_gradient'],2457)
        return dict(rule=tag,arrays=rec['arrays']),(1000*obs['total_potential_J'],proj,obs,g)
    start=measure(z,d,5,4096)[1]
    result.update(stage='surface virtual works measured',initial=start[2],new_projected_work=start[1][2445:2451].tolist())
    save(output,result)
    xx,dd,_,v=solve(a,p,fresh,z,d,guard,lambda X,D,o:measure(X,D,5,4096),result,output)
    result.update(stage='primary material field measured',final_x=raw(xx),final_d=raw(dd),
                  primary_stationarity=bool(fresh.allowed(v[2])),primary=v[2])
    save(output,result)
    if not result['primary_stationarity']:
        return
    _,contact,travel,_,_=fresh.cp.value(xx,fresh.theta,dd,fresh.p.penalty)
    (a.out/'terminal').mkdir(parents=True,exist_ok=True)
    refs=preserve_arrays(a.out/'terminal',dict(shell_gradient=v[3],projected_total=v[1],contact_gradient=contact,
                         contact_travel_gradient=travel,spring_gradient=fresh.stiffness*dd))
    endfile=a.out/'terminal'/'field.npz'
    meta=dict(plan=a.plan_sha256,origin=origin,operator=fresh.operator_identity,model_contract=contract,
              parent=p['endpoint'],x=raw(xx),d=raw(dd),gradient_arrays=refs,observed=v[2])
    temp=endfile.with_suffix('.tmp')
    with temp.open('wb') as handle:
        np.savez_compressed(handle,metadata=np.array(json.dumps(meta,allow_nan=False)),x=xx,d=dd)
    temp.replace(endfile)
    result['endpoint']=dict(member='terminal/field.npz',sha256=digest(endfile),bytes=endfile.stat().st_size,gradient_arrays=refs)
    save(output,result)
    obs0=v[2]
    keys=('membrane_J','bending_J','shell_J','total_potential_J','contact_J','finger_J','amplitude_ratio',
          'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
    def compare_load(other,actual):
        result={k:compare(other[k],actual[k],near_zero=k.endswith('_Nm')) for k in keys}
        for k in ('finger_N','finger_travel_mm'):
            result[k]=[compare(v,w) for v,w in zip(other[k],actual[k],strict=True)]
        return result
    for order,nt in previous.RULES:
        rec,current=measure(xx,dd,order,nt)
        row=current[2];delta=compare_load(obs0,row)
        for name in ('middle','exterior','interior'):
            def absolute(ob):
                ext=ob['quadrature_strain_extrema'];return max(abs(ext[name+'_min']),abs(ext[name+'_max']))
            delta[name+'_max_abs_strain']=compare(absolute(obs0),absolute(row))
        result['source_results'][rec['rule']]=dict(actual=row,forces=rec['arrays'],stationary=bool(fresh.allowed(row)),
            versus_g5t4096=delta,projected_difference_inf=float(np.max(abs(v[1]-current[1]))))
        save(output,result)
    stats=fresh.cp.value(xx,fresh.theta,dd,fresh.p.penalty)[-1]
    original=summary['faces'][raw(x)+'_'+raw(d)]
    for nt in (512,1024):
        key='48x'+str(nt)
        if np.array_equal(xx,z) and np.array_equal(dd,d):
            rec=original[key]
        else:
            guard()
            lvl=read_level(sh,[('loaded',origin['index'],stats,xx,dd)],48,nt)[0]
            rec=dict(envelope=envelope(lvl),coordinates=lvl['extrema'])
        result['face_grids'][key]=rec
        save(output,result)
    cur=result['face_grids']['48x512']['envelope'];fine=result['face_grids']['48x1024']['envelope']
    result['angular_face_comparison']={k:compare(cur[k],value) for k,value in fine.items()}
    delta=compare_load(f,obs0)
    for k in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'):
        delta[k]=compare(original['48x512']['envelope'][k],cur[k])
    result.update(stage='adjacent space, independent material rules and two face grids measured',
                  surface_and_load_comparison_2447_to_2453=delta,
                  all_sources_stationary=all(row['stationary'] for row in result['source_results'].values()))
    save(output,result)


def solve(a,p,ctrl,x0,d0,guard,measure,result,output):
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    import contact_H040_return105_positive_material_search_after_the_measured_direction_mismatch_4f20805d as journal
    folder=a.out/'surface_search'
    def saved_direction(i,x,d,v,h,radius):
        owner=dict(i=i,plan=a.plan_sha256,endpoint=p['endpoint'],operator=ctrl.operator_identity,
                   x=raw(x),d=raw(d),g=raw(v[1]),radius=radius,potential_Nmm=v[0])
        path=folder/str(i)/'direction.npz'
        if path.exists():
            meta,arr=journal.read_arrays(path,owner)
            check(raw(arr['x'])==owner['x'] and raw(arr['d'])==owner['d'] and raw(arr['g'])==owner['g'],
                  'Different stored parent force for this search')
            delta=arr['delta'];shift=meta['shift']
        else:
            delta,shift=direction(h,v[1],radius)
            journal.write_arrays(path,dict(owner,shift=float(shift)),x=x,d=d,g=v[1],delta=delta)
        check(delta.shape==v[1].shape and np.isfinite(delta).all() and float(delta@v[1])<0,
              'Invalid measured material descent')
        return delta,shift
    def trial(i,x,d,delta,alpha):
        path=folder/str(i)/('trial_'+float(alpha).hex()+'.npz')
        owner=dict(i=i,plan=a.plan_sha256,operator=ctrl.operator_identity,
                   parent=raw(x),travel=raw(d),delta=raw(delta),alpha=alpha)
        if path.exists():
            _,arr=journal.read_arrays(path,owner)
            return arr['x'],arr['d']
        nx,nd=ctrl.trial(x,d,alpha*delta)
        journal.write_arrays(path,owner,x=nx,d=nd)
        return nx,nd
    def lengths(i,x,d,v,delta,slope):
        alpha=1.;seen=set()
        for _ in range(13):
            nx,nd=trial(i,x,d,delta,alpha)
            key=(raw(nx),raw(nd))
            if key==(raw(x),raw(d)) or key in seen:break
            seen.add(key)
            yield alpha
            following=alpha/2
            if (a.out/'fields'/(key[0]+'_'+key[1])/'g5t4096'/'observed.json').is_file():
                _,other=measure(nx,nd,5)
                curved=[(float(other[1]@delta)-slope)/alpha,2*((other[0]-v[0])-alpha*slope)/alpha**2]
                known=[b for b in curved if np.isfinite(b) and b>0]
                if known:following=min(following,-slope/max(known))
            if not np.isfinite(following) or following<=0:break
            alpha=following
    base=inspect.getsource(common.after)
    begin='    x,d=x0.copy(),d0.copy()';end='    lower,_=measure(x,d,3)'
    check(base.count(begin)==base.count(end)==1,'Different original spring-held material corrector')
    body=begin+base.split(begin,1)[1].split(end,1)[0]
    for old,new in [
        ('delta,shift=direction(hc,v[1],radius)','delta,shift=saved_direction(it,x,d,v,hc,radius)'),
        ('for j in range(13):\n                guard();alpha=2.**(-j)',
         'for alpha in lengths(it,x,d,v,delta,slope):\n                guard()'),
        ('nx,nd=ctrl.trial(x,d,alpha*delta)','nx,nd=trial_point(it,x,d,delta,alpha)'),
        ('other[0]<=v[0]+1.e-4*alpha*slope','(other[0]-v[0])<=1.e-4*alpha*slope')]:
        check(body.count(old)==1,'Different checked Armijo search')
        body=body.replace(old,new)
    body=body.replace('positive material','surface-curvature material').replace('positive_source_trials.jsonl','surface_source_trials.jsonl')
    env=dict(common.after.__globals__,assemble_loaded=assemble_loaded,saved_direction=saved_direction,
             lengths=lengths,trial_point=trial)
    exec(compile('def correct(a,p,ctrl,x0,d0,guard,measure,result,output):\n'+body+
                 '    return x,d,data,v\n',__file__+'::surface_correction','exec'),env)
    return env['correct'](a,dict(endpoint=p['endpoint'],correct=True),ctrl,x0,d0,guard,measure,result,output)


def restore(a,p):
    if a.resume is None:return
    reg=common.signed([str(a.resume),a.resume_sha256])
    check(reg['entry']==digest(__file__) and reg['plan']==a.plan_sha256 and reg['endpoint']==p['endpoint'],
          'Different adjacent-space restart')
    path=a.grid_dir/'continued_space.zip';common.download(reg['archive'],path)
    check(path.stat().st_size==reg['archive']['archive_bytes'] and digest(path)==reg['archive']['archive_sha256'],
          'Different adjacent-space archive')
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate adjacent-space member')
        for name,ref in reg['members'].items():
            parts=Path(name).parts
            check(parts and not Path(name).is_absolute() and '..' not in parts and
                  (name=='accepted_material_field.npz' or parts[0] in ('new_material_work','new_natural_frame',
                  'fields','surface_search')) and Path(name).suffix in ('.json','.npz') and
                  z.getinfo(name).file_size==ref['bytes'],'Unexpected adjacent-space checkpoint member')
            common.extract(z,a.out,name,ref['sha256'])


def run(a):
    p=common.signed([str(a.plan),a.plan_sha256])
    for name,sig in p['operators']:
        check(digest(BASE/name)==sig,'Different registered solver '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore(a,p)
    child=copy(a);child.plan=BASE/p['assembly'][0];child.plan_sha256=p['assembly'][1]
    child.out=a.grid_dir/'retained_2447';child.resume=child.resume_sha256=None
    def enlarged(unused_args,old_plan,archived,ctrl,rule,origin,model,guard,make):
        check(old_plan['endpoint']==p['endpoint'],'Different original 2447 field')
        return next_space(a,p,archived,ctrl,rule,origin,model,guard)
    with patch.object(previous,'assess',enlarged):
        return previous.run(child)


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
        save(a.out/'failure_2453_surface_curvature_field.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
