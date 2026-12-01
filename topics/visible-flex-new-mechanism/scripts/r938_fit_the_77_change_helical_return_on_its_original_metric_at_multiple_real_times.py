"""Refit measured cubic helical positions at several times under their original metric and balanced four-frame stresses."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
from fractions import Fraction
import numpy as np
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import CartesianPath,REFERENCE_TIMES,parameter,interval_time,physical_time_for,bracket
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import controls,weights,lookup,world,gram_hull,principal_directions,ordered_ball,exact
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import install
from r938_four_frame_spectral_and_physical_corrections_on_the_complete_cubic_helical_path import direction

def digest(x):
    return hashlib.sha256(np.ascontiguousarray(x,dtype='<f8').tobytes()).hexdigest()

def receive(path,pin,column):
    if path.stat().st_size!=pin['bytes']:raise ValueError('wrong official archive length')
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:raise ValueError('wrong archive digest')
    with zipfile.ZipFile(path) as z:
        names=[n for n in z.namelist() if Path(n).name=='state.json']
        if len(names)!=1:raise ValueError('expected one complete shape state')
        rec=json.loads(z.read(names[0]))
    c=np.asarray(rec[column],dtype='<f8')
    if rec['identity']!=pin['identity'] or digest(c)!=pin['q'] or rec['coefficient_sha256']!=pin['q']:
        raise ValueError('wrong shape field or controls')
    if rec['working_retained']!=pin['accepted'] or rec['total_exclusive_ns']!=pin['exclusive_ns']:
        raise ValueError('wrong scientific account or retained step count')
    return rec,c

def marks(mesh,nodes,table,rows,radius,depth):
    E=len(nodes)-1
    choices=[]
    for key in (lambda v:v['curvature'][0],lambda v:v['balls'][0],lambda v:v['operator']):
        champion=max(rows,key=key)
        tc=champion['geometric_time']
        edge=bracket(nodes,tc)[0]
        if edge not in choices:choices.append(edge)
    records=[]
    for edge in choices:
        cub=world(mesh,nodes,table,edge)
        ids={tuple(k):i for i,k in enumerate(mesh.labels)}
        inside=[r for r in rows if nodes[edge]<=r['geometric_time']<=nodes[edge+1]]
        a=max(inside,key=lambda r:r['curvature'][0])
        site=ids[tuple(a['curvature'][1])]
        result=dict(edge=edge,interval=[float(nodes[edge]),float(nodes[edge+1])],source=mesh.label(site),
            curvature=principal_directions(cub[:,site],radius,depth),ordered=[],exact_data='four frozen binary Cartesian jet control fields')
        bad=max(inside,key=lambda r:r['balls'][0])['balls']
        i,j=ids[tuple(bad[1])],ids[tuple(bad[2])]
        for p,q in ((i,j),(j,i)):
            if (p,q) in mesh.short.index:
                label,k=mesh.short.index[p,q];tab=mesh.short.tables[-1]
                s0,s1=[parameter(t) for t in nodes[edge:edge+2]]
                M=[]
                for l in range(4):
                    s=((3-l)*s0+l*s1)/3
                    v=(1-s)*tab.start[label]+s*tab.end[label]+tab.B[label]@table[3*edge+l,:-6]
                    M.append(v)
                M=np.asarray(M)
                chord=M[:,0];projection=M[:,k]
                source='four frozen binary integrated derivative controls of the eight-node-per-panel rule; spatial quadrature error remains open'
            else:
                # Take the difference as exact dyadics, with no binary subtraction
                # before the rational degree-24 proof. The source normal is independent in reverse order.
                chord=exact(cub[:,q,0])-exact(cub[:,p,0]);projection=chord;source='exact difference of four binary point controls'
            result['ordered'].append(dict(source=mesh.label(p),target=mesh.label(q),representation=source,
                tests=ordered_ball(cub[:,p],chord,projection,radius,depth)))
        records.append(result)
    return records

def main():
    parser=argparse.ArgumentParser()
    for v in ('request','donor','endpoint','out'):parser.add_argument(v,type=Path)
    a=parser.parse_args();cfg=json.loads(a.request.read_bytes())
    a.out.mkdir(exist_ok=True,parents=True)
    donor,previous=receive(a.donor,cfg['parent'],'controls')
    old,original=receive(a.endpoint,cfg['nonlinear_endpoint_parent'],'node_coefficients')
    if donor['nonlinear_endpoint_parent']!=cfg['nonlinear_endpoint_parent'] or tuple(old['time_nodes'])!=REFERENCE_TIMES:
        raise ValueError('different true endpoint or original time parameter')
    nodes=np.asarray(donor['time_nodes'],dtype=float)
    if (donor['physical_clock']['physical_knots']!=donor['time_nodes'] or donor['parent']!=cfg['underlying_72_return']
        or donor['cursor']!=cfg['parent']['cursor'] or donor['trials']!=cfg['parent']['trials'] or donor['radius']!=cfg['radius']):
        raise ValueError('different original cubic clock, cursor, parent or curvature radius')
    entered=time.perf_counter_ns();admin=0;stack=[];fees={};history=[];reports=[];measured=[];bounds=[];cert=[]
    visits=accepted=trials=0;q=None;centers=[tuple(z) for z in donor['localized_cartesian_jet_centers']]
    pose=donor['registered_pose'];seed=tuple(donor['phase_seed']);phases=tuple(donor['angle_phases']);tau=cfg['radius']
    def pay(name,fn):
        start=time.perf_counter_ns();stack.append(0)
        try:return fn()
        finally:
            duration=time.perf_counter_ns()-start;fees[name]=fees.get(name,0)+duration-stack.pop()
            if stack:stack[-1]+=duration
    def io(fn):
        nonlocal admin
        start=time.perf_counter_ns()
        try:return fn()
        finally:
            duration=time.perf_counter_ns()-start;admin+=duration
            if stack:stack[-1]+=duration
    def save(status):
        cost={**fees,'remaining_numerical_control':max(0,time.perf_counter_ns()-entered-admin-sum(fees.values()))}
        out=dict(identity=cfg['identity'],status=status,parent=cfg['parent'],nonlinear_endpoint_parent=cfg['nonlinear_endpoint_parent'],
            time_nodes=nodes.tolist(),physical_clock=donor['physical_clock'],representation='four cubic Bezier controls per geometric time cell, independent unless a shared endpoint',
            received_shape_sha256=cfg['parent']['q'],received_scientific_ns=cfg['parent']['exclusive_ns'],
            initial_field='original helical source wide first form',registered_pose=pose,phase_seed=seed,angle_phases=phases,
            localized_cartesian_jet_centers=centers,jet_support_radius=donor['jet_support_radius'],radius=tau,
            controls=None if q is None else q.tolist(),coefficient_sha256=None if q is None else digest(q),
            grid_and_registration_history=reports,measured=measured,certified_binary_marks=cert,floating_whole_fraction_gram=bounds,
            history=history,cursor=visits,trials=trials,working_retained=accepted,total_exclusive_ns=sum(cost.values()),
            cost_ns=cost,continuous_solution=False)
        def write():
            path=a.out/'state.tmp';path.write_text(json.dumps(out,allow_nan=False)+'\n');os.replace(path,a.out/'state.json')
        io(write);return out
    try:
        hot=set(centers)
        for r in donor['measured'][0]+donor['measured'][1]:
            hot.update(tuple(v) for v in [r['gram_peak'][0],r['minimum'][0],r['component'][0],r['curvature'][1],*r['balls'][1:3]])
        def setup():
            shells=[CartesianPath(n,'helix',hot,independent=i==2) for i,n in enumerate(cfg['grids'])]
            endpoint=original[len(REFERENCE_TIMES)-1]
            for mesh in shells:
                mesh.receive_endpoint(endpoint,seed,phases,tau)
                mesh.set_path(endpoint,np.array(pose['rotation']),np.array(pose['translation']),nodes)
                install(mesh,centers,donor['jet_support_radius'])
                if previous.shape!=(3*len(nodes)-2,mesh.nvar,3) or np.any(previous[0]) or np.any(previous[:,-6:]):
                    raise ValueError('source material controls changed')
            return shells
        meshes=pay('original_complete_material_grids_six_jets_and_short_segment_tables',setup)
        q=previous.copy()
        if digest(q)!=cfg['parent']['q'] or np.any(q[0]):raise ValueError('the returned complete physical cubic table changed')
        def observe(mesh,t,v,parity=False):
            def sample():
                t0=float(t);mesh.select(t0);x=lookup(nodes,v,t0)
                r,packet=mesh.sample(np.stack((x,np.zeros_like(x))),1.,tau)
                r=dict(r,geometric_time=t0,physical_time=physical_time_for(nodes,t0))
                if parity:
                    pp=mesh.parity(packet);r['both_parities']=pp
                return r
            return pay('true_cubic_positions_all_six_jets_curvatures_diameter_and_both_ordered_balls',sample)
        def summary(tag):
            rows=[[],[]]
            for i,mesh in enumerate(meshes[1:]):
                T={*nodes,*cfg['independent_times']}
                for l,r in zip(nodes[:-1],nodes[1:]):
                    for h in ((.33,.67) if i==0 else (.21,.5,.79)):T.add(interval_time(l,r,h))
                rows[i]=[observe(mesh,t,q,t==1.) for t in sorted(T)]
            combo=rows[0]+rows[1]
            peak=lambda k:max(([float(k(r)),r['geometric_time']] for r in combo),key=lambda z:z[0])
            report=dict(tag=tag,accepted=accepted,working={k:v for k,v in rows[0][-1].items() if k!='both_parities'},
                independent={k:v for k,v in rows[1][-1].items() if k!='both_parities'},peak_metric=peak(lambda r:r['operator']),
                peak_curvature=peak(lambda r:r['curvature'][0]),peak_ball=peak(lambda r:r['balls'][0]))
            reports.append(report);measured[:]=rows
            io(lambda:print('R938_FOUR_FRAME_CUBIC_CHECK',json.dumps(report),flush=True));save(tag)
        def score(records):
            val=np.array([x['merit'] for x in records])
            return .5*val.mean()+.35*val.max()+.45*max(x['operator'] for x in records)+.4*max(max(x['curvature'][0],x['balls'][0]) for x in records)
        def passes(rows,base):
            return (not any(r['coincidences'] for r in rows)
                    and max(r['merit'] for r in rows)<=1.01*max(r['merit'] for r in base)+1.e-8
                    and all(r['geometric_time']!=1. or r['registered_trial_lower_millionths']>=cfg['required_material_lower_millionths'] for r in rows))
        summary('the full 77-change cubic state on the original helical metric')
        clock=time.monotonic()
        for visit in range(cfg['visits']):
            if time.monotonic()-clock>cfg['wall_seconds']:break
            allrows=measured[0]+measured[1];ball=max(allrows,key=lambda r:r['balls'][0]);curv=max(allrows,key=lambda r:r['curvature'][0])
            e=visit%(len(nodes)-1)
            active=sorted(set((0.,1.,float(ball['geometric_time']),float(curv['geometric_time']),
                              interval_time(nodes[e],nodes[e+1],(.19,.45,.73)[visit%3]))))
            movable={bracket(nodes,t)[0] for t in active if t>0}
            for t in active:
                if t in nodes and t not in (nodes[0],nodes[-1]):
                    j=int(np.where(nodes==t)[0][0]);movable.update((j-1,j))
            # Every shared endpoint that moves enters both incident arcs at remeasurement.
            incident=set(movable)
            for j in movable:
                if j>0:incident.add(j-1)
                if j+1<len(nodes)-1:incident.add(j+1)
            guard={*active}
            for j in incident:
                l,h=nodes[j:j+2]
                guard.update([l,h,interval_time(l,h,.27),interval_time(l,h,.69)])
                guard.update(t for t in cfg['independent_times'] if l<=t<=h)
            guard=sorted(guard)
            def read(v):return [observe(m,t,v) for m in meshes[1:] for t in guard]
            before=read(q);metric0=max(r['operator'] for r in before)
            kp0=max(r['curvature'][0] for r in before);bp0=max(r['balls'][0] for r in before)
            speed=lambda rs:max(r['operator'] for r in rs)+.43*max(r['curvature'][0] for r in rs)+.65*max(r['balls'][0] for r in rs)+.20*score(rs)
            oldval=speed(before)
            row=dict(visit=visit,times=active,guard=guard,incident_cubic_edges=sorted(incident),attempts=[])
            history.append(row);visits+=1
            try:
                d,meta=pay('cut_the_actual_fixed_gram_and_balanced_four_direction_stresses_with_curvature_and_contact_variations',
                    lambda:direction((meshes[0],meshes[2]),nodes,q,active,tau,cfg['trust'][visit%len(cfg['trust'])],visit,cfg['metric_windows'][visit%len(cfg['metric_windows'])]))
                row['direction_data']=meta;save('computed a multi-time fixed-metric and four-frame direction')
                for f in cfg['fractions']:
                    cand=q+f*d
                    size=np.linalg.norm(cand[:,:-6],axis=2);cap=np.maximum(cfg['absolute_control_norm'],np.linalg.norm(q[:,:-6],axis=2))
                    cand[:,:-6]/=np.maximum(1.,size/cap)[:,:,None]
                    if np.any(cand[0]) or np.any(cand[:,-6:]):raise ValueError('the initial material or unused nonlinear slots changed')
                    if np.array_equal(cand,q):continue
                    trials+=1
                    try:after=read(cand)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                        row['attempts'].append(dict(fraction=f,error=repr(exc)));continue
                    met=max(r['operator'] for r in after);kp=max(r['curvature'][0] for r in after);bp=max(r['balls'][0] for r in after)
                    val=speed(after)
                    keep=bool(val<oldval-1.e-7 and met<=metric0+2.e-6 and kp<=1.025*kp0 and bp<=1.025*bp0 and passes(after,before))
                    row['attempts'].append(dict(fraction=f,operator=met,curvature=kp,ball=bp,score=val,retained=keep))
                    if keep:q=cand;accepted+=1;break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:row['direction_error']=repr(exc)
            save('actual measurements on affected cubic edges')
            if visit%6==5:summary('visit '+str(visit+1))
        summary('final')
        for name,mesh,rows in zip(('working','independent'),meshes[1:],measured,strict=True):
            for e in range(len(nodes)-1):
                item=pay('all_material_points_gram_on_every_fraction_of_the_true_cubic_edge',lambda:gram_hull(mesh,world(mesh,nodes,q,e),cfg['cubic_gram_depth']))
                bounds.append(dict(net=name,edge=e,**item))
            res=pay('exact_dyadic_degree_24_time_and_full_projective_curvature_and_both_ordered_balls',
                    lambda:marks(mesh,nodes,q,rows,Fraction(str(tau)),cfg['cubic_signed_depth']))
            cert.append(dict(net=name,retained=res));save('complete cubic time-and-direction read')
        state=save('finished')
        io(lambda:print('R938_FOUR_FRAME_CUBIC_FINAL',json.dumps({k:state[k] for k in ('identity','coefficient_sha256','cursor','trials','working_retained','total_exclusive_ns','continuous_solution')}),flush=True))
    except BaseException as exc:
        save('failed with retained scientific state: '+repr(exc));raise

if __name__=='__main__':main()
