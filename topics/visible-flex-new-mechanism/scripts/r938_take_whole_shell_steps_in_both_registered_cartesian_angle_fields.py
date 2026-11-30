"""Actual nonlinear bounded steps on one fixed three-bridge shell with two new curvature buffers."""
import argparse
import hashlib
import sys
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid
from r938_common_descent_for_both_complete_registered_meshes import (
    ROOT,setup,pack,make_models,full,summary,good,read,material_nets,local_rows,real_array,common_step,ClockStop,plain)
from r938_complete_insertion_and_identical_physical_operands import same_input_observers
from r938_registered_short_chords_with_division_free_signed_ball_defects import signed_contacts
from r938_true_positive_ray_and_volterra_whole_shell_step import selected
from r938_true_two_jet_integrals_for_distinct_registered_short_segments import stable_segments
from r938_reuse_stationary_partner_blocks_with_identical_local_six_and_material import identical_stationary_blocks
from r938_two_buffered_spaces_without_the_retired_R924_reference import (
    ID,prepare,CENTERS,actual_material,save as save_json,driver)
from r938_radial_mixed_and_physical_rows_for_balanced_registered_rings import full_ring_operators
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import VERSION
from r938_cartesian_circumference_on_the_second_buffered_bridge import Candidate,MID
from r938_signed_metric_and_registered_derivatives_of_both_cartesian_rings import (
    operator,first_direction,second_direction)
OUT=Path('r938-two-buffered-Cartesian-ring-shell')


def nets(index):
    return driver.nets(index)


def fit(q,cfg,progress):
    return driver.fit(q,cfg,progress)


def solve(req,cfg):
    req['scope']['active_spatial_input']=VERSION
    if cfg['active_target_for_the_new_rows']!=ID:raise ValueError('wrong fixed g')
    req['scope']['active_metric_variant']=ID
    OUT.mkdir(exist_ok=True);opening={};state=dict(identity=VERSION,whole_accepted=[],continuous_qualification=False)
    def progress(mark):
        state['next']=mark;save_json(OUT/'state.json',state)
    try:
        host=setup(req,cfg,ROOT,opening);domain=prepare(host)
        save_json(OUT/'exact-buffered-material-and-two-transport-budgets.json',domain['reference']['two_buffered_bridges'])
        state['fixed_material_inputs']=domain['target'].law.input
        print('R938_NEW_TWO_BUFFERED_MATERIALS',plain(domain['reference']['two_buffered_bridges']),flush=True)
        method,sign=cfg['shoulder_constructions'][0]
        widths,off=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],widths,cfg['radius'],off)
        a,b=cfg['positive_R917_A_and_insertion'][0]
        base=dict(host.seeds)['893'];z=pack(port.pack(base,*host.seed_amplitudes['893']),a,b)
        state.update(second_cartesian_modes=[list(v) for v in MID],shape_center_columns=[list(v) for v in CENTERS],actual_seed_role='original spatial gamma and frame only',initial_q=z.tolist(),initial_id=aid(z),q=z.tolist(),actual_parent=aid(base),material_target=ID)
        second_direction(port,z,a,OUT)
        key=[VERSION,ID,port.port_id,aid(z[338:374]),[list(map(float,nets(j)[0])) for j in (0,1)],cfg['trust']]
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
                state['whole_accepted'].append(dict(method='bounded first-bridge Cartesian angular coordinates',from_q=aid(z),to_q=aid(trial)))
                z,current,net=trial,after,after_net
        state['q']=z.tolist();state['q_id']=aid(z);lo,hi=port.limits()
        names={tuple(row):338+i for i,row in enumerate(port.names)}
        dims=[338+c for c in (2,10,20,30)]+[names[MID[k]] for k in (2,10,20,30)]
        for side in ('first','middle'):
            dims.extend(names[(side,'center',j,k)] for j,k in ((0,1),(1,2)))
        dims.extend([names[('outer','trace',0,2,0,0)],port.endpoint_column,len(lo)-2,len(lo)-1])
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
    args=parser.parse_args();req=read(args.request);cfg=read(args.config)
    if hashlib.sha256(args.config.read_bytes()).hexdigest()!=req['source_sha256'][str(args.config)]:
        raise ValueError('different fixed schedule')
    OUT.mkdir(exist_ok=True);doc=selected()
    save_json(Path('selected-actual-ray.json'),doc);save_json(OUT/'actual-axial-spatial-seed.json',doc)
    receipts=[];contacts=[];shorts=[]
    try:
        with actual_material(OUT),operator(OUT),full_ring_operators(),identical_stationary_blocks(),same_input_observers(receipts),signed_contacts(contacts),stable_segments(shorts),driver.checkpoints():
            first_direction(OUT)
            solve(req,cfg)
    finally:
        save_json(OUT/'actual-identical-operands.json',receipts)
        save_json(OUT/'ordered-contact-addresses-and-raw-signed-gaps.json',contacts)
        save_json(OUT/'true-distinct-short-segments-8-and-16.json',shorts)
        print('R938_ORDERED_SHORT_CONTACTS',len(contacts),len(shorts),plain(shorts[:2]),flush=True)


if __name__=='__main__':main()
