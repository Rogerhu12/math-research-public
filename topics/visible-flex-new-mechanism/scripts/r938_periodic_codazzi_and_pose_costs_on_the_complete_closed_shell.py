"""Fit a complete periodic registered first bridge, then compare the same closed shell on all four actual grids."""
import argparse
import hashlib
import sys
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid,save_json,plain,ClockStop
from r884_actual_whole_transferred_cone_and_paired_shoulders import make_models
from r893_actual_larger_static_shoulder_and_complete_active_world import good
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import prepare,ID
from r929_actual_broadened_Enneper_connector_and_whole_world import pack,unpack,local_rows
from r931_direct_registered_world_from_selected_checkpoints import ROOT,setup,read
from r931_bounded_registered_coordinates_before_full_shell_linearization import coordinate_step,summary
from r938_take_two_field_steps_on_the_entire_registered_shell import full
from r938_periodic_darboux_whole_first_bridge_and_physical_six import Atlas,measure,L,EPS,contacts
from r938_darboux_bridge_on_the_same_closed_marked_shell import Candidate,VERSION
from r938_complete_insertion_and_identical_physical_operands import same_input_observers

OUT=Path('r938-darboux-whole')


def nets(which):
    n=18 if not which else 27;nr=17 if not which else 27
    s=np.unique(np.r_[0,EPS,2*EPS,np.linspace(.015,L-.015,nr),L-2*EPS,L-EPS,L])
    p=2*np.pi*(np.arange(n)+(.33 if which else 0.))/n
    return s,p


def safe(r):
    return r['ordered_pairs'] is None or r['ordered_pairs']['coincident'] is None


def screen(q,prior=None):
    a=Atlas(q);r0,d0=measure(a,*nets(0),None if prior is None else prior[0])
    r1,d1=measure(a,*nets(1),None if prior is None else prior[1])
    return r0,r1,d0,d1


def fit(q,cfg,progress):
    q=q.copy();history=[]
    schedules=([2,6,9,15,20,24,27,33],
               [0,3,4,7,10,12,14,17,18,21,23,25,28,30,32,35],
               list(range(36)))
    source=q.copy()
    for it,dims in enumerate(schedules):
        r,v,base,iv=screen(q);marks=[base['labels'],iv['labels']]
        progress(['whole first bridge signed 8/16/36 coordinates',it,aid(q)])
        h=2.e-5;cols=[]
        for col in dims:
            d=np.zeros(36);d[col]=h
            rp=measure(Atlas(q+d),*nets(0),marks[0])[0]
            rm=measure(Atlas(q-d),*nets(0),marks[0])[0]
            cols.append((rp-rm)/(2*h))
        J=np.column_stack(cols)
        probe=np.sin(np.arange(len(dims))+.41);probe/=np.linalg.norm(probe)
        dv=np.zeros(36);dv[dims]=probe*h/2
        observed=(measure(Atlas(q+dv),*nets(0),marks[0])[0]-measure(Atlas(q-dv),*nets(0),marks[0])[0])/h
        predicted=J@probe
        err=float(np.linalg.norm(predicted-observed)/max(1.e-9,np.linalg.norm(predicted),np.linalg.norm(observed)))
        if not np.isfinite(err) or err>.025:
            history.append(dict(indices=dims,source_q=aid(q),relative_direction_error=err,accepted_first_bridge=False,
                                gate='finite signed direction unresolved at fixed physical labels'))
            continue
        lo=np.full(len(dims),-9.);hi=-lo
        step,slope=coordinate_step(J,r,q[dims],lo,hi,cfg,min(.8,float(cfg['trust'])))
        node=dict(indices=dims,source_q=aid(q),signed_slope=slope,relative_direction_error=err,work=base,independent=iv,trials=[],accepted_first_bridge=False)
        history.append(node)
        for back in range(7):
            if slope>=0:break
            t=q.copy();t[dims]+=step*.5**back
            try:
                rt,vt,dt,di=screen(t);rf,vf,_,_=screen(t,marks)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                node['trials'].append(dict(scale=.5**back,q=t.tolist(),rejected=str(ex)));continue
            report=dict(scale=.5**back,q=t.tolist(),work=dt,independent=di)
            node['trials'].append(report)
            if (safe(dt) and safe(di) and rf@rf < r@r+2.e-4*slope*.5**back and vf@vf<v@v
                    and rt@rt<r@r and vt@vt<v@v):
                q=t;node['accepted_first_bridge']=True;break
    return dict(source=source.tolist(),trial=q.tolist(),history=history,complete_shell_acceptance=False)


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
        local=host.book.unit('R938_two_Codazzi_fields_and_true_physical_8_16_36_coordinate_trials',key,
                           lambda:fit(z[338:374],cfg,progress))
        save_json(OUT/'first-bridge-measurements.json',local)
        trial=z.copy();trial[338:374]=np.asarray(local['trial']);state['proposed_q']=trial.tolist()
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
                state['whole_accepted'].append(dict(method='36 periodic Gauss field coordinates',from_q=aid(z),to_q=aid(trial)))
                z,current,net=trial,after,after_net
        state['q']=z.tolist();state['q_id']=aid(z);lo,hi=port.limits()
        names={tuple(row):338+i for i,row in enumerate(port.names)}
        dims=[338+c for c in (0,4,6,12,19,25,30,35)]
        dims.extend([0,168,names[('middle','rate',0,0,0,0)],names[('middle','roll',0,0,2,1)],
                     names[('outer','trace',0,2,0,0)],port.endpoint_column,len(lo)-2,len(lo)-1])
        tags=current['charts'][0]['tags']
        def rows(y,cols):
            return local_rows(host,models[0],port,y,settings[0],net,cfg,current['k'],current['sc'],tags,cols)
        rr=rows(z,[])[0];blocks=[]
        for i in range(0,len(dims),4):
            cols=dims[i:i+4];progress(['full fixed marked shell column block',aid(z),cols])
            blocks.append(host.book.unit('R938_Codazzi_world_frozen_physical_columns',
                        [port.port_id,aid(z),[aid(x) for x in net],cols],lambda cols=cols:rows(z,cols)[1]))
        J=np.column_stack(blocks)
        step,slope=coordinate_step(J,rr,z[dims],lo[dims],hi[dims],cfg,cfg['trust'])
        state['coupled_direction']=dict(indices=dims,slope=slope,step=step.tolist(),trials=[])
        if slope<0:
            for back in range(cfg['backtracks']):
                t=z.copy();t[dims]=np.clip(z[dims]+step*.5**back,lo[dims],hi[dims])
                signed=float(rr@(J@(t[dims]-z[dims])));progress(['coupled full shape trial',aid(t),back])
                rt=rows(t,[])[0]
                if not signed<0 or not rt@rt<rr@rr+2.e-4*signed:continue
                after,_=full(host,models,settings,port,t,cfg,progress)
                state['coupled_direction']['trials'].append(dict(q=aid(t),signed=signed,full=summary(after)))
                if good(after,current,cfg):
                    state['whole_accepted'].append(dict(method='coupled full shell actual directions',from_q=aid(z),to_q=aid(t)))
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
        print('R938_PERIODIC '+plain({k:state.get(k) for k in ('q_id','whole_accepted','clock_limit','new_units','new_exclusive_seconds','completed','error','continuous_qualification')}),flush=True)


if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    parser=argparse.ArgumentParser()
    for field in ('request','config'):parser.add_argument('--'+field,type=Path,required=True)
    args=parser.parse_args();request=read(args.request)
    if hashlib.sha256(args.config.read_bytes()).hexdigest()!=request['source_sha256'][str(args.config)]:
        raise ValueError('different complete solver configuration')
    receipts=[];OUT.mkdir(exist_ok=True)
    try:
        with same_input_observers(receipts):solve(request,read(args.config))
    finally:
        save_json(OUT/'full-insertion-same-operand-checks.json',receipts)
