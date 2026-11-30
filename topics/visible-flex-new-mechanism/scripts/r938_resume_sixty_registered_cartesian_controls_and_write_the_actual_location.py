"""Correct actual marked jets and take a common pose-transverse descent step on the same R924 shell."""
import argparse
import hashlib
import sys
from pathlib import Path

import numpy as np
import r938_common_descent_for_both_complete_registered_meshes as joint
from r938_common_descent_for_both_complete_registered_meshes import (
    prepare,ID,ROOT,setup,pack,make_models,full,summary,good,read,nets,material_nets,local_rows,
    real_array,common_step,ClockStop,plain)
from r851_native_paid_book import aid,save_json
from r938_complete_insertion_and_identical_physical_operands import same_input_observers
from r938_registered_short_chords_with_division_free_signed_ball_defects import signed_contacts
from r938_true_positive_ray_and_volterra_whole_shell_step import selected
from r938_pose_blend_with_independent_registered_cartesian_marks import (
    Atlas,Candidate,VERSION,six,polar_increment,pose)
from r938_registered_rank_one_and_independent_physical_jet_operators import (
    initial,registered_operators,drift,polar_proposals)
from r938_signed_spatial_pose_blend_rows_and_connection_bounds import selectors,residual,screen_ok,scalar_pointwise

OUT=DEST=Path('r938-transverse-and-pose-whole')
def check_field():
    q=np.zeros(60);at=Atlas(q);p=np.array([.37,1.31,2.76,5.89])
    x=np.array([.012,.28,.461,.805,1.09]);v=at.six(x,p);checks=[]
    def err(a,b):
        return float(np.linalg.norm(a-b)/max(1.e-11,np.linalg.norm(a),np.linalg.norm(b)))
    for h in (8.e-6,2.e-6):
        am=(at.six(x,p+h)-at.six(x,p-h))/(2*h);sm=(at.six(x+h,p)-at.six(x-h,p))/(2*h)
        checks.append(dict(h=h,angle=[err(am[0],v[2]),err(am[1],v[4]),err(am[2],v[5])],
                              radius=[err(sm[0],v[1]),err(sm[1],v[3]),err(sm[2],v[4])]))
    d=np.sin(.31+np.arange(60));d/=np.linalg.norm(d);actual=at.derivative(d).six(x,p)
    for h in (2.e-5,6.e-6):
        diff=(Atlas(q+h*d).six(x,p)-Atlas(q-h*d).six(x,p))/(2*h)
        checks.append(dict(h=h,shape=[err(a,b) for a,b in zip(diff,actual,strict=True)]))
    data=dict(actual_q=aid(q),material_s=x.tolist(),material_angles=p.tolist(),checks=checks,world=at.info)
    save_json(DEST/'untruncated-cartesian-six-and-actual-shape-direction.json',data)
    if max(z for tag,c in enumerate(checks) if tag in (1,3) for name,x in c.items() if name!='h' for z in x)>.01:
        raise ArithmeticError('direct material angle, radial or shape derivative failed at registered off-grid points')
    print('R938_ACTUAL_TRANSVERSE_AND_SPATIAL_JETS',joint.plain(checks),flush=True)





def clip_scale(q,d,trust):
    hi=np.r_[np.full(36,9.),np.full(24,.65)];lo=-hi
    factor=min(1.,trust/max(np.max(abs(d)),1.e-30))
    pos=d>0;neg=d<0
    if pos.any():factor=min(factor,float(np.min((hi[pos]-q[pos])/d[pos])))
    if neg.any():factor=min(factor,float(np.min((lo[neg]-q[neg])/d[neg])))
    return max(0.,factor)


def fit(q,cfg,progress):
    q=np.asarray(q,float);grids=[nets(j) for j in (0,1)]
    tags,baseline=zip(*(selectors(s,p,q) for s,p in grids),strict=True)
    def fixed(t):
        return [residual(s,p,t,label,[])[0] for (s,p),label in zip(grids,tags,strict=True)]
    R=fixed(q);merits=[float(r@r) for r in R]
    direct,info=polar_proposals(q,grids);history=[]
    def persist():
        save_json(OUT/'all-local-steps-and-true-directional-samples.json',
                  dict(q=q.tolist(),physical=baseline,merits=merits,polar=info,attempts=history))
    def attempt(name,d,slopes=None):
        scale=clip_scale(q,d,min(.8,float(cfg['trust'])))
        row=dict(method=name,initial_allowable_scale=scale,slopes=slopes,trials=[]);history.append(row)
        if scale<=0:persist();return None
        for back in range(7):
            a=scale*.5**back;t=q+a*d
            tr=dict(q=t.tolist(),scale=a);row['trials'].append(tr)
            try:
                new=fixed(t);cost=[float(v@v) for v in new];tr['fixed']=cost
                if not all(x<old+(0. if slopes is None else 2.e-4*a*slopes[j])
                           for j,(x,old) in enumerate(zip(cost,merits,strict=True))):continue
                lab,geom=zip(*(selectors(s,p,t) for s,p in grids),strict=True)
                new=[residual(s,p,t,sel,[])[0] for (s,p),sel in zip(grids,lab,strict=True)]
                tr.update(fresh=[float(v@v) for v in new],physical=geom,true_gram_bounds=[drift(s,p,t,[])[2] for s,p in grids])
                if not all(np.isfinite(v).all() and v@v<old and screen_ok(g,g0)
                           for v,old,g,g0 in zip(new,merits,geom,baseline,strict=True)):continue
                row['test_on_all_four_whole_shell_charts']=True;return t
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:tr['rejected']=repr(ex)
            finally:persist()
        return None
    def result(t):
        return dict(source=q.tolist(),trial=t.tolist(),history=history,marks=info,
                    local_proposal_requires_full_shell_gates=True)
    for name,d in direct:
        progress(['actual registered first-jet polar candidate',name,aid(q)])
        t=attempt(name,d)
        if t is not None:return result(t)
    for dims in ([0,19,36,40,44,48,52,56],
                 [0,5,12,19,26,32,36,37,40,44,45,48,52,54,56,59],list(range(60))):
        progress(['signed pose and transverse full-material derivative',dims,aid(q)])
        mats=[residual(s,p,q,label,dims)[1] for (s,p),label in zip(grids,tags,strict=True)]
        h=2.e-5;d=np.zeros(60);v=np.sin(.37+np.arange(len(dims)));v/=np.linalg.norm(v);d[dims]=v
        plus=fixed(q+h*d);minus=fixed(q-h*d);errors=[]
        for jj,a,b in zip(mats,plus,minus,strict=True):
            obs=(a-b)/(2*h);pred=jj@v
            errors.append(float(np.linalg.norm(obs-pred)/max(1.e-9,np.linalg.norm(obs),np.linalg.norm(pred))))
        rec=dict(source=aid(q),columns=dims,independent_direction_checks=errors);history.append(rec);persist()
        if not np.isfinite(errors).all() or max(errors)>.015:continue
        hi=np.where(np.array(dims)<36,9.,.65)
        step,slopes,solver=common_step(mats,R,q[dims],-hi,hi,min(.8,cfg['trust']))
        rec.update(slopes=slopes,solver=solver);persist()
        if max(slopes)>=0:continue
        d=np.zeros(60);d[dims]=step;t=attempt('signed common physical gradient',d,slopes)
        if t is not None:return result(t)
    return result(q)


def solve(req,cfg):
    req['scope']['active_spatial_input']=VERSION
    if req['scope']['active_metric_variant']!='R924' or cfg['active_target_for_the_new_rows']!=ID:raise ValueError('wrong fixed g')
    OUT.mkdir(exist_ok=True);opening={};state=dict(identity=VERSION,whole_accepted=[],continuous_qualification=False)
    def progress(mark):
        state['next']=mark;save_json(OUT/'state.json',state)
    try:
        host=setup(req,cfg,ROOT,opening);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0]
        widths,off=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],widths,cfg['radius'],off)
        a,b=cfg['positive_R917_A_and_insertion'][0]
        base=dict(host.seeds)['893'];z=pack(port.pack(base,*host.seed_amplitudes['893']),a,b)
        original=Path('r938-official-two-field-state/state.json')
        if original.is_file() and VERSION=='R938-Darboux-full-period-true-both-hard-collars-36-fields-and-complete-R924-shell-v1':
            prior=read(original);saved=real_array(prior['q'],1,'official two-field checkpoint')
            if (saved.shape!=z.shape or aid(saved)!=prior['q_id'] or prior['identity']!=VERSION
                 or prior.get('whole_accepted')!=[] or not np.array_equal(saved[-10:],z[-10:])):
                raise ValueError('different paid periodic two-field checkpoint')
            z=saved.copy();state['starting_two_field_public_q']=prior['q_id']
        state.update(initial_q=z.tolist(),initial_id=aid(z),q=z.tolist(),actual_parent=aid(base),material_target=ID)
        key=[VERSION,aid(z[338:398]),[list(map(float,nets(j)[0])) for j in (0,1)],cfg['trust']]
        local=host.book.unit('R938_actual_two_mark_transverse_and_positive_pose_60_directions',key,
                           lambda:fit(z[338:398],cfg,progress))
        save_json(OUT/'first-bridge-measurements.json',local)
        trial=z.copy();trial[338:398]=np.asarray(local['trial']);state['proposed_q']=trial.tolist()
        for tag,t in [('baseline',z),('proposed',trial)]:
            at=port.world.cached(t[338:398]);s,p=nets(1);jets=at.six(s,p)
            np.savez_compressed(OUT/(tag+'-registered-first-bridge.npz'),**at.raw,
                         measured_s=s,measured_phi=p,actual_six=jets,entire_q=t,raw_constraints=at.raw['curvature_equations'])
        schedule=cfg['levels'][0];settings=[schedule[v] for v in ('work','independent')]
        models=make_models(host,cfg,schedule)
        progress(['entire two by two registered baseline and all original physical phases',aid(z)])
        current,net=full(host,models,settings,port,z,cfg,progress);state['baseline_full']=summary(current)
        if not np.array_equal(z,trial):
            progress(['entire two by two registered proposed shell',aid(trial)])
            after,after_net=full(host,models,settings,port,trial,cfg,progress)
            state['proposed_full']=summary(after)
            if good(after,current,cfg):
                state['whole_accepted'].append(dict(method='60 spatial pose and transverse Cartesian coordinates',from_q=aid(z),to_q=aid(trial)))
                z,current,net=trial,after,after_net
        state['q']=z.tolist();state['q_id']=aid(z);lo,hi=port.limits()
        names={tuple(row):338+i for i,row in enumerate(port.names)}
        dims=[338+c for c in (0,7,19,32,36,37,40,44,45,48,52,54,56)]
        dims.extend([0,168,names[('middle','rate',0,0,0,0)],names[('middle','roll',0,0,2,1)],
                     names[('outer','trace',0,2,0,0)],port.endpoint_column,len(lo)-2,len(lo)-1])
        allnets=material_nets(models,settings,port,z,cfg)
        if any(not np.array_equal(x,y) for x,y in zip(allnets[0],net,strict=True)):
            raise ValueError('work mesh differs from actual four-chart measurement')
        tags=[current['charts'][3*j]['tags'] for j in (0,1)]
        def rows(y,cols,j):
            return local_rows(host,models[j],port,y,settings[j],allnets[j],cfg,current['k'],current['sc'],tags[j],cols)
        typed=[]
        rlist=[real_array(rows(z,[],j)[0],1,'shell baseline '+str(j),typed) for j in (0,1)];jlist=[]
        for j in (0,1):
            blocks=[]
            for i in range(0,len(dims),4):
                cols=dims[i:i+4];progress(['actual paired shell frozen physical columns',aid(z),j,cols])
                block=host.book.unit('R938_two_true_registered_shells_pose_and_independent_mark_columns',
                     [port.port_id,aid(z),j,[aid(x) for x in allnets[j]],cols],
                     lambda cols=cols,j=j:rows(z,cols,j)[1])
                block=real_array(block,2,'actual shell columns '+str([j,cols]),typed)
                if block.shape!=(len(rlist[j]),len(cols)):raise ValueError('actual full physical column shape mismatch')
                blocks.append(block)
                np.savez_compressed(OUT/('current-jacobian-grid-'+str(j)+'-block-'+str(i)+'.npz'),
                       q=z,indices=cols,residual=rlist[j],columns=block)
                save_json(OUT/'current-operator-types.json',typed)
            jlist.append(np.column_stack(blocks))
        step,slopes,info=common_step(jlist,rlist,z[dims],lo[dims],hi[dims],cfg['trust'])
        node=dict(indices=dims,signed_slopes=slopes,solver=info,step=step.tolist(),trials=[])
        state['coupled_direction']=node
        if max(slopes)<0:
            for back in range(cfg['backtracks']):
                scale=.5**back;t=z.copy();t[dims]=np.clip(z[dims]+step*scale,lo[dims],hi[dims])
                signed=[float(r@(j@(t[dims]-z[dims]))) for r,j in zip(rlist,jlist,strict=True)]
                progress(['paired full shape trial',aid(t),back]);rt=[real_array(rows(t,[],j)[0],1,'full coupled trial '+str(j)) for j in (0,1)]
                trial=dict(q=aid(t),scale=scale,signed=signed,frozen_merits=[float(f@f) for f in rt])
                node['trials'].append(trial)
                if max(signed)>=0 or not all(f@f<r@r+2.e-4*sp for f,r,sp in zip(rt,rlist,signed,strict=True)):continue
                after,_=full(host,models,settings,port,t,cfg,progress)
                trial['full']=summary(after)
                if good(after,current,cfg):
                    state['whole_accepted'].append(dict(method='coupled two-grid full shell direction',from_q=aid(z),to_q=aid(t)))
                    z=t;current=after;break
        state['q']=z.tolist();state['q_id']=aid(z);state['current_full']=summary(current)
        state['completed']=True;progress(None)
    except ClockStop:
        state['clock_limit']=True;state['unpaid']=opening['fresh'].next
    except Exception as ex:
        state['error']=repr(ex);raise
    finally:
        if 'fresh' in opening:state.update(new_units=opening['fresh'].new,new_exclusive_seconds=opening['fresh'].cost)
        save_json(OUT/'state.json',state)
        print('R938_COMMON '+plain({k:state.get(k) for k in ('q_id','whole_accepted','clock_limit','new_units','new_exclusive_seconds','completed','error','continuous_qualification')}),flush=True)


def main():
    sys.set_int_max_str_digits(1000000)
    parser=argparse.ArgumentParser()
    for k in ('request','config'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();req=read(args.request)
    if hashlib.sha256(args.config.read_bytes()).hexdigest()!=req['source_sha256'][str(args.config)]:raise ValueError('different fixed schedule')
    OUT.mkdir(exist_ok=True);doc=selected()
    save_json(Path('selected-actual-ray.json'),doc);save_json(OUT/'actual-axial-source.json',doc)
    # These three finite measurements are the original outputs made on the same zero 60-vector.
    import json,zipfile
    from pathlib import PurePosixPath
    archive=Path('r938-original-sixty-start.zip')
    archive_hash=hashlib.sha256(archive.read_bytes()).hexdigest()
    if archive.stat().st_size!=148074 or archive_hash!='0de607e7a2be0f80e45a21230aa5303c088de61654069b6be6c86681cb793e9e':
        raise ValueError('different original sixty-coordinate artifact')
    keep=['scalar-only-rank-one-floors-grid-0.json','scalar-only-rank-one-floors-grid-1.json',
          'untruncated-cartesian-six-and-actual-shape-direction.json','actual-axial-source.json','state.json']
    records={}
    with zipfile.ZipFile(archive) as zz:
        for name in keep:
            z,=[x for x in zz.infolist() if PurePosixPath(x.filename).name==name]
            raw=zz.read(z);records[name]=json.loads(raw)
            (OUT/('previous-'+name)).write_bytes(raw)
    state=records['state.json'];check=records[keep[2]]
    if (state.get('error')!="TypeError('Object of type ndarray is not JSON serializable')" or
        state['new_units']!=885 or check['actual_q']!=aid(np.zeros(60)) or records['actual-axial-source.json']!=doc):
        raise ValueError('different physical source or saved sixty-coordinate failure')
    save_json(OUT/'original-public-inputs-and-cost.json',dict(run=46343700981,job=141601005683,
              official_sha256=archive_hash,previous_units=state['new_units'],
              previous_exclusive_seconds=state['new_exclusive_seconds'],actual_source=check['actual_q']))
    receipts=[];contacts=[]
    try:
        with registered_operators(),same_input_observers(receipts),signed_contacts(contacts):
            solve(req,read(args.config))
    finally:
        save_json(OUT/'actual-identical-operands.json',receipts)
        save_json(OUT/'ordered-contact-addresses-and-both-raw-signed-gaps.json',contacts)
        print('R938_TRANSVERSE_SHORT_CONTACTS',len(contacts),plain([x for x in contacts if 'vertices' in x][:4]),flush=True)


if __name__=='__main__':main()
