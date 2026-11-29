"""Take a localized signed step on the actual R938 whole numerical shell and test both models on both marked grids."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

from r851_native_paid_book import aid,ClockStop,save_json,plain
from r859_material_two_jets_with_variations import Jet,variable
from r859_actual_frozen_Enneper_material_clock_continuation import qualifications
from r879_actual_registered_long_material_closed_shell import choose
from r884_actual_whole_transferred_cone_and_paired_shoulders import make_models
from r893_actual_larger_static_shoulder_and_complete_active_world import good
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION
from r917_whole_four_grid_and_positive_phase_observations import complete,gates,grid
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import prepare,ID
from r929_actual_broadened_Enneper_connector_and_whole_world import local_rows,pack,unpack
from r931_direct_registered_world_from_selected_checkpoints import ROOT,setup,read
from r931_bounded_registered_coordinates_before_full_shell_linearization import coordinate_step,all_finite,summary
from r936_geometric_turn_and_registered_Enneper_shoulder import L
from r938_two_active_fields_and_the_exact_meridian_moment_jacobian import material_radius
from r938_joint_saturated_meridian_fields_on_the_complete_r931_world import Candidate,VERSION

RESULT=Path('r938-whole-current')
STATE=RESULT/'state.json'
COVER_SHA='099c9c768313160bff54d5b8f3faabbdc64075f520f01d8663dbebc51f8686d3'
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def material_time(port,s):
    return brentq(lambda t:float(port.clock.at(Jet(t)).value)-float(EXTENSION)-s,0.,1.,xtol=4.e-15)


def offsets(independent):
    return np.array([-.047,-.028,-.009,.013,.033,.048]) if independent else np.linspace(-.049,.049,7)


def local(port,z,cols,independent):
    q,a,b=unpack(z)
    if b!=1.:raise ValueError('the first inexpensive exact-coordinate step requires complete insertion')
    _,_,_,values=port.split(q)
    s=L*(np.array([.20,.32,.48,.61,.76]) if independent else np.linspace(.18,.80,7))
    times=np.array([material_time(port,x) for x in s])
    ang=np.pi/2+offsets(independent)
    st=np.asarray(port.clock.at(variable(times[:,None],(1,0,0))).at(1,0)).reshape(-1)
    H=st[:,None,None];R=material_radius(s)[:,None,None]
    u=port.amplitude(q,a,0.)
    body=port.meridians(times,ang,u,values)['six']
    T=body[1]/H;V=body[2]/R
    dot=lambda x,y:np.sum(x*y,axis=-1)
    rows=np.stack((dot(T,T)-1,dot(T,V),dot(V,V)-1),axis=-1).ravel()
    columns=[]
    for col in cols:
        der=port.meridians(times,ang,u,values,int(col)-338)['column']
        U=der[1]/H;Z=der[2]/R
        columns.append(np.stack((2*dot(T,U),dot(T,Z)+dot(V,U),2*dot(V,Z)),axis=-1).ravel())
    J=np.column_stack(columns) if columns else np.empty((rows.size,0))
    if not np.all(np.isfinite(np.r_[rows,J.ravel()])):raise ValueError('nonfinite finite physical rows')
    return rows,J


def merge(original,extra):
    # Preserve all original labels. Avoid creating degenerate faces at a near-identical inserted angle.
    out=list(map(float,original))
    for x in extra:
        if all(abs((x-y+np.pi)%(2*np.pi)-np.pi)>1.e-8 for y in out):out.append(float(x))
    return np.sort(out)


def full(host,models,settings,port,z,opt,save_stage):
    q,a,b=unpack(z);base,_,_,_=port.split(q);k,sc,info=choose(*models,base)
    if k is None:raise ValueError(str(info))
    phases,_=port.phase_plan(q,a,opt['phases']);nets=[]
    for j,(model,setting) in enumerate(zip(models,settings,strict=True)):
        mt,mp,t,p=grid(model,port,setting)
        extra=np.mod(np.ravel(np.asarray(phases)[:,None]+np.pi/2+offsets(j)[None,:]),2*np.pi)
        # Both opposing PL meshes keep their complete old vertex sets. Add exact new source labels on every phase.
        # Three interior radii expose the altered region on both independent physical nets.
        rad=[material_time(port,L*x) for x in ((.25,.43,.68) if j else (.23,.45,.71))]
        nets.append((np.unique(np.r_[mt,rad]),merge(mp,extra),np.unique(np.r_[t,rad]),merge(p,extra)))
    charts=[]
    for i,model in enumerate(models):
        for j,net in enumerate(nets):
            ctx=[port.port_id,aid(q),float(a),float(b),int(k),float(sc),i,j,settings[i],settings[j],[aid(x) for x in net]]
            save_stage(['full registered shell',aid(z),i,j])
            chart=host.book.unit('R938_both_models_on_both_complete_shells_including_the_actual_changed_sector',ctx,
                    lambda:complete(host.book,model,port,q,a,b,k,sc,net,settings[i],settings[j],opt))
            charts.append(chart)
    D=max(v['reference_PL_diameter_upper'] for v in charts)
    physical=np.concatenate([gates(v,qualifications,D) for v in charts])
    eta=np.array([v['gram']['peak'] for v in charts]);rms=np.array([v['gram']['rms'] for v in charts])
    result=dict(k=int(k),sc=float(sc),charts=charts,common_diameter=D,geometry=physical,eta=eta,rms=rms,
                rank=[int(np.count_nonzero(physical>1)),float(max(physical)),float(max(eta)),float(sum(rms))])
    if not all_finite(result):raise ValueError('nonfinite whole-assembly measurement')
    return result,nets[0]


def solve(req,cfg,cover):
    req['scope']['active_spatial_input']=VERSION
    if req['scope']['active_metric_variant']!='R924' or cfg['active_target_for_the_new_rows']!=ID:
        raise ValueError('different fixed target for the registered whole shell')
    RESULT.mkdir(exist_ok=True)
    state=dict(family=VERSION,continuous_certificate=False,attempts=[],accepted=[],next='create physical inputs')
    opening={}
    def save_stage(mark):
        state['next']=mark;save_json(STATE,state)
    try:
        host=setup(req,cfg,ROOT,opening);domain=prepare(host)
        method,sign=cfg['shoulder_constructions'][0]
        widths,off=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,domain,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],widths,cfg['radius'],off,cover)
        a,b=cfg['positive_R917_A_and_insertion'][0]
        seed=dict(host.seeds)['893']
        z=pack(port.pack(seed,*host.seed_amplitudes['893']),a,b)
        state.update(q=z.tolist(),q_id=aid(z),initial_true_R893=aid(seed),frozen_ten=aid(z[-10:]),fresh_identity=host.book.fresh.id)
        initial=z.copy();lo,hi=port.limits()
        fields=list(range(port.endpoint_column-8,port.endpoint_column))
        schedule=cfg['levels'][0];settings=[schedule[k] for k in ('work','independent')]
        models=None
        save_stage(['joint eight physical columns on registered points',aid(z),fields])
        r,J=local(port,z,fields,False);v,_=local(port,z,[],True)
        p,slope=coordinate_step(J,r,z[fields],lo[fields],hi[fields],cfg,cfg['trust'])
        rec=dict(method='eight_density_and_transverse_coordinates',source_q=aid(z),columns=fields,
                 original_local_squared=[float(r@r),float(v@v)],slope=slope,trial=[],accepted=False)
        state['attempts'].append(rec);current=net=None
        if slope<0:
            for back in range(cfg['backtracks']):
                d=np.zeros_like(z);d[fields]=p*2.**-back;trial=z+d
                if np.any(trial[:-10]<lo) or np.any(trial[:-10]>hi):raise ValueError('trial outside registered bounds')
                save_stage(['measure localized candidate before large shell blocks',aid(trial)])
                try:
                    t,_=local(port,trial,[],False);w,_=local(port,trial,[],True)
                    report=dict(q=aid(trial),coordinates=trial[fields].tolist(),local_squared=[float(t@t),float(w@w)],
                                scale=2.**-back,global_accept=False)
                    rec['trial'].append(report)
                    if not (t@t<r@r+2.e-4*slope*2.**-back and w@w<v@v):continue
                    state['current_proposal']=trial.tolist();save_stage(['full initial shell baseline',aid(z)])
                    if models is None:models=make_models(host,cfg,schedule)
                    if current is None:current,net=full(host,models,settings,port,z,cfg,save_stage)
                    state['current_full']=summary(current)
                    after,new_net=full(host,models,settings,port,trial,cfg,save_stage);report['whole']=summary(after)
                    if good(after,current,cfg):
                        state['accepted'].append(dict(source=aid(z),trial=aid(trial),method=rec['method']))
                        state.update(q=trial.tolist(),q_id=aid(trial),current_full=summary(after))
                        report['global_accept']=True;rec['accepted']=True;z=trial;current=after;net=new_net;break
                except FAIL as ex:rec.setdefault('trial_errors',[]).append([back,repr(ex)])
        save_stage(['signed whole-shell rows for the expanded sixteen-coordinate step',aid(z)])
        if models is None:models=make_models(host,cfg,schedule)
        if current is None:current,net=full(host,models,settings,port,z,cfg,save_stage)
        state['current_full']=summary(current)
        names={tuple(row):338+i for i,row in enumerate(port.names)}
        dims=fields+[names[('end_displacement',0,2)],names[('end_displacement',1,1)],
                     names[('middle','rate',0,0,0,0)],names[('middle','roll',0,0,2,1)],
                     names[('outer','trace',0,2,0,0)],port.endpoint_column,len(lo)-2,len(lo)-1]
        tags=current['charts'][0]['tags']
        def rows(x,indices):
            return local_rows(host,models[0],port,x,settings[0],net,cfg,current['k'],current['sc'],tags,indices)
        r=rows(z,[])[0];blocks=[]
        for j in range(0,16,4):
            cols=dims[j:j+4];save_stage(['expanded four-column block',aid(z),cols])
            blocks.append(host.book.unit('R938_frozen_whole_physical_column_block', [port.port_id,aid(z),[aid(x) for x in net],cols],
                       lambda cols=cols:rows(z,cols)[1]))
        J=np.column_stack(blocks);p,slope=coordinate_step(J,r,z[dims],lo[dims],hi[dims],cfg,cfg['trust'])
        rec=dict(method='sixteen_full_shell_physical_coordinates',columns=dims,source=aid(z),slope=slope,trial=[])
        state['attempts'].append(rec)
        if slope<0:
            for back in range(cfg['backtracks']):
                trial=z.copy();trial[dims]=np.clip(z[dims]+p*2.**-back,lo[dims],hi[dims])
                save_stage(['signed frozen residual',aid(trial)])
                try:
                    rr=rows(trial,[])[0];signed=float(r@(J@(trial[dims]-z[dims])))
                    node=dict(q=aid(trial),full_frozen_merit_change=float((rr@rr-r@r)/2),signed=signed,accepted=False)
                    rec['trial'].append(node)
                    if signed>=0 or not rr@rr<r@r+2.e-4*signed:continue
                    state['current_proposal']=trial.tolist()
                    after,_=full(host,models,settings,port,trial,cfg,save_stage);node['whole']=summary(after)
                    if good(after,current,cfg):
                        node['accepted']=True;state['accepted'].append(dict(source=aid(z),trial=aid(trial),method=rec['method']))
                        z=trial;state.update(q=z.tolist(),q_id=aid(z),current_full=summary(after));break
                except FAIL as ex:rec.setdefault('trial_errors',[]).append([back,repr(ex)])
        if not np.array_equal(z[-10:],initial[-10:]):raise ValueError('fixed material coordinates changed')
        state['completed']=True;save_stage(None)
    except ClockStop:
        state['clock_limit']=True;state['unpaid']=opening['fresh'].next
    except Exception as ex:
        state['error']=repr(ex);raise
    finally:
        if 'fresh' in opening:state.update(new_units=opening['fresh'].new,new_exclusive_seconds=opening['fresh'].cost)
        save_json(STATE,state)
        print('R938_WHOLE '+plain({k:state.get(k) for k in ('q_id','accepted','clock_limit','new_units','new_exclusive_seconds','completed','error','continuous_certificate')}),flush=True)


if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    for field in ('request','config','certificate'):p.add_argument('--'+field,required=True,type=Path)
    args=p.parse_args();req=read(args.request)
    if hashlib.sha256(args.certificate.read_bytes()).hexdigest()!=COVER_SHA:raise ValueError('different public R938 geometry certificate')
    if req['source_sha256'][str(args.config)]!=hashlib.sha256(args.config.read_bytes()).hexdigest():raise ValueError('different solver configuration')
    solve(req,read(args.config),read(args.certificate))
