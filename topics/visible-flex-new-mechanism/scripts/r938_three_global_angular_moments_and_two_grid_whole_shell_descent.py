"""Measure an exactly closed angular primitive and take true two-grid and four-chart physical steps."""
import argparse
import hashlib
import sys
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch
import numpy as np
from r938_common_descent_for_both_complete_registered_meshes import (
    prepare,ID,ROOT,setup,pack,make_models,full,summary,good,read,nets,material_nets,local_rows,real_array,common_step,ClockStop,plain)
from r851_native_paid_book import aid,save_json
from r938_complete_insertion_and_identical_physical_operands import same_input_observers
from r938_registered_short_chords_with_division_free_signed_ball_defects import signed_contacts
from r938_true_positive_ray_and_volterra_whole_shell_step import selected
from r938_balanced_angular_rings_on_the_whole_three_shoulder_geometry import Atlas,Candidate,VERSION
from r938_balanced_three_moment_clock_and_cartesian_angular_primitive import diagnostics,PHI,gram_radius,L,EPS
from r938_signed_spatial_pose_blend_rows_and_connection_bounds import selectors,residual,screen_ok
from r938_radial_mixed_and_physical_rows_for_balanced_registered_rings import extra as drift,full_ring_operators
from r938_true_two_jet_integrals_for_distinct_registered_short_segments import stable_segments
from r938_reuse_stationary_partner_blocks_with_identical_local_six_and_material import identical_stationary_blocks
import r938_take_two_field_steps_on_the_entire_registered_shell as shell
OUT=Path('r938-three-moment-registered-whole-shell')


@contextmanager
def checkpoints():
    prior=shell.complete;cut=Candidate.cuts;known=set();completed=[]
    def cuts(port):
        vals=cut(port)
        tag=tuple(float(v).hex() for v in vals)
        if tag not in known:
            file=OUT/f'registered-material-cut-generators-{len(known)}.json'
            save_json(file,port.cut_provenance);known.add(tag)
            print('R938_TRUE_TC_CUT_GENERATORS',plain(port.cut_provenance['terminal_same_circle']),flush=True)
        return vals
    def complete(book,model,port,q,a,b,k,sc,net,level_key,level,opt):
        chart=prior(book,model,port,q,a,b,k,sc,net,level_key,level,opt)
        record=dict(id=aid(q),amplitude=float(a),insertion=float(b),material_grids=[aid(x) for x in net],
                    model_configuration=level_key,physical_configuration=level,gram=chart['gram'],
                    reports=chart['reports'],phase_plan=chart['phase_plan'],
                    reference_diameter_upper=chart['reference_PL_diameter_upper'],
                    observed_separation_lower=chart['best_whole_image_lower'])
        completed.append(record);save_json(OUT/'finished-physical-charts.json',completed)
        print('R938_TRUE_FINISHED_PHYSICAL_CHART',len(completed),plain([record['id'],chart['gram']['peak'],
              chart['gram']['rms'],chart['reference_PL_diameter_upper'],chart['best_whole_image_lower']]),flush=True)
        return chart
    with patch.object(Candidate,'cuts',cuts),patch.object(shell,'complete',complete):yield


def check_field():
    q=np.zeros(36);at=Atlas(q);p=np.array([.37,1.31,2.76,5.89])
    x=np.array([.012,.28,.461,.805,1.09]);v=at.six(x,p);checks=[]
    def err(a,b):
        return float(np.linalg.norm(a-b)/max(1.e-11,np.linalg.norm(a),np.linalg.norm(b)))
    for h in (8.e-6,2.e-6):
        am=(at.six(x,p+h)-at.six(x,p-h))/(2*h);sm=(at.six(x+h,p)-at.six(x-h,p))/(2*h)
        checks.append(dict(h=h,angle=[err(am[0],v[2]),err(am[1],v[4]),err(am[2],v[5])],
                              radius=[err(sm[0],v[1]),err(sm[1],v[3]),err(sm[2],v[4])]))
    d=np.sin(.31+np.arange(36));d/=np.linalg.norm(d);actual=at.derivative(d).six(x,p)
    for h in (2.e-5,6.e-6):
        diff=(Atlas(q+h*d).six(x,p)-Atlas(q-h*d).six(x,p))/(2*h)
        checks.append(dict(h=h,shape=[err(a,b) for a,b in zip(diff,actual,strict=True)]))
    report=diagnostics(x,p,q)
    probe=q.copy();probe[9:18]=.33;probe[18:27]=-.38
    nonzero=diagnostics(x,p,probe)
    if nonzero['max_unbalanced_mean']<1.e-10:
        raise ArithmeticError('two active shape fields did not exercise the three moment multipliers')
    for case,vec in (('initial',q),('nonzero',probe)):
        s=np.array([.31*L,.54*L,.79*L]);p4=PHI+np.pi*np.arange(4)/2+.17
        p4=np.mod(p4,2*np.pi)
        yy=Atlas(vec).six(s,p4)
        D=gram_radius(s)[0][:,None,None];B=yy[2]/D
        centered=np.sum(B,axis=1)
        gram=float(np.max(abs(np.sum(B*B,axis=2)-1.)))
        checks.append(dict(case=case,angular_gram_error=gram,
                     direct_quarter_tangent_sums=centered.tolist()))
        if gram>2.e-9:raise ArithmeticError('represented nonlinear inverse lost its prescribed angular Gram')
        if case=='initial' and np.max(abs(centered))<1.e-9:
            raise ArithmeticError('initial six-turn field remained fourfold covariant')
    xx=Atlas(probe).derivative(d).six(x,p)
    hh=6.e-6;dif=(Atlas(probe+hh*d).six(x,p)-Atlas(probe-hh*d).six(x,p))/(2*hh)
    check_nonzero=[err(a,b) for a,b in zip(xx,dif,strict=True)]
    data=dict(unwrapped_clock_and_primitive=report,nonzero_moment_balance=nonzero,
              signed_check_with_nonzero_multipliers=check_nonzero,actual_q=aid(q),
              material_s=x.tolist(),material_angles=p.tolist(),checks=checks,world=at.info)
    save_json(OUT/'unwrapped-angular-primitive-period-and-cartesian-six-direction.json',data)
    if max([*check_nonzero,*[z for tag,c in enumerate(checks) if tag in (1,3) for name,x in c.items() if name!='h' for z in x]])>.01:
        raise ArithmeticError('direct material angle, radial or shape derivative failed at registered off-grid points')
    print('R938_BALANCED_JETS_AND_CLOCK',plain(data),flush=True)



def fit(q,cfg,progress):
    q=np.array(q,copy=True);initial=q.copy();history=[]
    grids=[nets(i) for i in range(2)]
    labels,baseline=zip(*(selectors(s,p,q) for s,p in grids),strict=True)
    for i,(s,p) in enumerate(grids):
        stats=dict(**drift(s,p,q,[])[2],registration=diagnostics(s,p,q))
        save_json(OUT/(f'initial-direct-normalized-gram-grid-{i}.json'),stats)
        print('R938_DIRECT_RING_GRAM',i,plain(stats),flush=True)
    def persist():
        save_json(OUT/'angular-ring-step-and-all-physical-signs.json',
                  dict(source=initial.tolist(),baseline=baseline,history=history))
    shapes=([2,6,10,15,20,24,29,33],[0,2,4,6,9,11,14,16,18,20,22,25,27,29,32,34],list(range(36)))
    for dims in shapes:
        dims=list(dims);progress(['actual shape columns on both source grids',aid(q),dims])
        data=[residual(s,p,q,tags,dims) for (s,p),tags in zip(grids,labels,strict=True)]
        R=[item[0] for item in data];J=[item[1] for item in data]
        def fixed(t):
            return [residual(s,p,t,tags,[])[0] for (s,p),tags in zip(grids,labels,strict=True)]
        h=2.e-5;d=np.zeros(36);vec=np.sin(np.arange(len(dims))+.37);vec/=np.linalg.norm(vec);d[dims]=vec
        plus=fixed(q+h*d);minus=fixed(q-h*d);err=[]
        for a,b,m in zip(plus,minus,J,strict=True):
            obs=(a-b)/(2*h);pred=m@vec
            err.append(float(np.linalg.norm(obs-pred)/max(1.e-9,np.linalg.norm(obs),np.linalg.norm(pred))))
        base_merits=[float(r@r) for r in R]
        row=dict(dimensions=dims,independent_signed_checks=err,frozen_merits=base_merits,trials=[],
                 direct_matrix_checks=[drift(s,p,q,[])[2] for s,p in grids])
        history.append(row);persist()
        if not np.isfinite(err).all() or max(err)>.015:continue
        step,slopes,info=common_step(J,R,q[dims],np.full(len(dims),-9.),np.full(len(dims),9.),min(.8,cfg['trust']))
        row.update(slopes=slopes,solver=info);persist()
        if max(slopes)>=0:continue
        for back in range(8):
            scale=.5**back;t=q.copy();t[dims]+=scale*step
            record=dict(backtrack=back,q=t.tolist(),scale=scale);row['trials'].append(record)
            try:
                values=fixed(t);merits=[float(v@v) for v in values];record['frozen_merits']=merits
                if not all(x<y+2.e-4*scale*g for x,y,g in zip(merits,base_merits,slopes,strict=True)):continue
                new_labels,physical=zip(*(selectors(s,p,t) for s,p in grids),strict=True)
                costs=[residual(s,p,t,tag,[])[0] for (s,p),tag in zip(grids,new_labels,strict=True)]
                record.update(fresh_merits=[float(v@v) for v in costs],actual_fresh_geometry=physical,
                              direct_matrix_checks=[dict(**drift(s,p,t,[])[2],registration=diagnostics(s,p,t)) for s,p in grids])
                if not all(np.isfinite(v).all() and v@v<before and screen_ok(actual,old)
                           for v,before,actual,old in zip(costs,base_merits,physical,baseline,strict=True)):continue
                row['proposed_to_four_shell_charts']=True
                return dict(source=initial.tolist(),trial=t.tolist(),history=history,whole_shell_acceptance=False)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:record['rejected']=repr(ex)
            finally:persist()
    return dict(source=initial.tolist(),trial=q.tolist(),history=history,whole_shell_acceptance=False)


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
        state.update(initial_q=z.tolist(),initial_id=aid(z),q=z.tolist(),actual_parent=aid(base),material_target=ID)
        key=[VERSION,aid(z[338:374]),[list(map(float,nets(j)[0])) for j in (0,1)],cfg['trust']]
        local=host.book.unit('R938_real_three_angular_moment_steps_on_both_complete_grids',key,
                           lambda:fit(z[338:374],cfg,progress))
        save_json(OUT/'first-bridge-measurements.json',local)
        trial=z.copy();trial[338:374]=np.asarray(local['trial']);state['proposed_q']=trial.tolist();state['proposed_id']=aid(trial);progress(['begin four original closed shell observations',aid(z),aid(trial)])
        print('R938_BALANCED_PROPOSED',plain(dict(initial=aid(z),trial=aid(trial),whole_decision_pending=True)),flush=True)
        for tag,t in [('baseline',z),('proposed',trial)]:
            at=port.world.cached(t[338:374]);s,p=nets(1);jets=at.six(s,p)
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
                state['whole_accepted'].append(dict(method='36 balanced full-ring angular and latitude coordinates',from_q=aid(z),to_q=aid(trial)))
                z,current,net=trial,after,after_net
        state['q']=z.tolist();state['q_id']=aid(z);lo,hi=port.limits()
        names={tuple(row):338+i for i,row in enumerate(port.names)}
        dims=[338+c for c in (0,4,6,12,19,25,30,35)]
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
                block=host.book.unit('R938_two_registered_meshes_full_physical_columns',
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
    check_field();receipts=[];contacts=[];shorts=[]
    try:
        with full_ring_operators(),identical_stationary_blocks(),same_input_observers(receipts),signed_contacts(contacts),stable_segments(shorts),checkpoints():
            solve(req,read(args.config))
    finally:
        save_json(OUT/'actual-identical-operands.json',receipts)
        save_json(OUT/'ordered-contact-addresses-and-raw-signed-gaps.json',contacts)
        save_json(OUT/'true-distinct-short-segments-8-and-16.json',shorts)
        print('R938_ORDERED_SHORT_CONTACTS',len(contacts),len(shorts),plain(shorts[:2]),flush=True)


if __name__=='__main__':main()
