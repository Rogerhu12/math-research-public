"""Search the two hard-end Cartesian fields and retain full marks at each observed spatial maximum."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np
from r851_native_paid_book import aid,ClockStop
from r859_material_two_jets_with_variations import Jet
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_take_whole_shell_steps_in_both_registered_cartesian_angle_fields import (
    ROOT,setup,read,selected,prepare,actual_material,operator,save_json,ID,
    full_ring_operators,identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,
    driver,make_models,full,good,summary)
from r938_constant_amplitude_ninety_columns_and_true_orbit_trials import vectors
from r938_constant_positive_phase_witness_rows_and_complete_retests import common_shape,renew,frozen_support
from r938_hard_end_cartesian_fields_with_one_positive_clock import Candidate,VERSION,limits
from r938_single_cartesian_clock_both_complete_bridge_columns import measure,labels,box_measure,check_peak
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import columns,solve_angle
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END


def receive(path):
    src=path.read_bytes()
    if len(src)!=10026156 or sha256(src).hexdigest()!='1fc8bc34b684e51374fca35034627101746f7d1d7929a24916a302331f23a12a':
        raise ValueError('different two-buffer 90-column result')
    with ZipFile(BytesIO(src)) as arc:
        def take(name):
            cand=[v for v in arc.namelist() if v.rsplit('/',1)[-1]==name]
            if len(cand)!=1:raise ValueError('missing '+name)
            return arc.read(cand[0])
        report=json.loads(take('raw-angle-search-state.json'));q=np.asarray(report['last_raw_q'],dtype=float)
        if aid(q)['sha256']!='32ce6a1a4c6252799bff52ba96805f241e87e8f78475909399ffaad94faa8e1d' or aid(q)!=report['latest_raw_q_id']:
            raise ValueError('different retained spatial shape')
        grids=[]
        for j in (0,1):
            with np.load(BytesIO(take('retained-swept-reference-'+str(j)+'.npz')),allow_pickle=False) as g:
                if not np.array_equal(g['q'],q):raise ValueError('different retained mesh and source')
                data=dict(t=g['t'],phi=g['phi'],faces=g['faces'],piece=g['labels'],stats=report['final_swept_PL'][j])
                if aid(data['t'])!=data['stats']['true_radial_labels'] or aid(data['phi'])!=data['stats']['angular_labels']:
                    raise ValueError('different recorded mesh labels')
                grids.append(data)
    return q,grids,report


def macro_grad(port,z,grid,ix):
    q,a,b=unpack(z);v=z[ix];P=grid['vertices'];lab=grid['piece'];tt=grid['t'];pp=grid['phi']
    first=int(np.flatnonzero(lab==1)[0]);memo={}
    def grad(i):
        if i in memo:return memo[i]
        G=np.zeros((3,90));memo[i]=G
        if lab[i]!=1:return G
        row,col=divmod(i-first,len(pp));t=float(tt[row]);p=float(pp[col])
        s=float(port.clock.at(Jet(t)).value)
        for arm,o in enumerate((EXTENSION,RING_END)):
            loc=s-float(o);l,r=limits(arm)
            if l<loc<r:
                vv=v[45*arm:45*(arm+1)]
                clock,_,_=port.world.bank(arm,columns([t]),float(a),columns(vv),columns(np.zeros(45)),0.)
                angle=solve_angle(clock,np.array([p]))[0][0]
                G[:,45*arm:45*(arm+1)]=measure(port.world,arm,np.array([loc]),angle,a,vv)[-1][0,0]
        return G
    ch,di,addr=frozen_support(grid,lambda i:P[i]);J,K,_=frozen_support(grid,grad)
    L=np.linalg.norm(ch);D=np.linalg.norm(di)
    if not np.isfinite([L,D]).all() or min(L,D)<=0:raise ArithmeticError('invalid actual orbit address')
    dk=(di/D)@K
    return ((ch/L)@J-L/D*dk)/D,dk,addr


def neighboring_cone_position(world,arc,phi,a):
    """Differentiate the actual first finite cone cell independently of the new shoulder."""
    from r895_registered_shoulder_and_right_cone_world import angular,bridge
    rec=world.physical_cone(a);edges=rec['radial'][:2]
    end=[angular((rec['real'][:,:,j],rec['imag'][:,:,j]),phi,Jet(0.))[0] for j in (0,1)]
    return bridge(*end,edges[1]-edges[0],(arc-edges[0])/(edges[1]-edges[0]))


def cone_source_comparison(world,angles,a):
    from r859_material_two_jets_with_variations import variable
    from r884_complete_nonrotational_cone_and_all_six_jets import evaluate as developed
    from r895_registered_shoulder_and_right_cone_world import angular
    from r938_hard_end_cartesian_fields_with_one_positive_clock import output_rows
    rec=world.physical_cone(a);left=float(rec['radial'][0]);d0=float(world.clock.d0)
    rad=d0-.75*(left-float(world.clock.right))
    p=variable(angles[None,:],(0,1,0));s=variable(np.array([[left]]),(1,0,0))
    finite=output_rows(neighboring_cone_position(world,s,p,a),(1,len(angles)),0)
    native,inv=developed(world.joined.source(a),np.array([[rad]]),angles[None,:],d0,-.75)
    _,debit=angular((rec['real'][:,:,0],rec['imag'][:,:,0]),p,Jet(0.))
    diff=np.linalg.norm(finite-native,axis=-1)
    if not np.isfinite(diff).all():raise ArithmeticError('nonfinite cone-source comparison')
    return dict(material_angle_grid=aid(angles),s_left=left,cone_radius=rad,angular_count=len(angles),
                physical_arclength_orders=['X','X_s','X_phi','X_ss','X_sphi','X_phiphi'],
                maximum_finite_to_native_euclidean_difference=diff.max(axis=(1,2)).tolist(),
                actual_native_inverse_maximum=float(np.max(np.abs(inv['inverse_residual']))),
                projection_adjustment=debit,continuous_approximation_bound=False)

def end_measurements(port,z,ix,grid):
    from r859_material_two_jets_with_variations import variable
    from r938_hard_end_cartesian_fields_with_one_positive_clock import held,output_rows,end_pair
    from r938_single_cartesian_clock_both_complete_bridge_columns import true_material_time
    pp=grid['phi'];rows=[];vv=z[ix];w=port.world;a=.08
    for arm in (0,1):
        for edge in (0,1):
            s0=limits(arm)[edge];t=true_material_time(port,arm,s0)
            native,_,record=w.charts(arm,np.array([t]),pp,a,vv[45*arm:45*(arm+1)],np.zeros(45),0.)
            arc=w.clock.at(variable(np.array([[t]]),(1,0,0)))-float((EXTENSION,RING_END)[arm])
            # Neighbor's exact expression extends on both sides of its true seam.
            phi=variable(pp[None,:],(0,1,0))
            if arm==1 and edge:
                ref=neighboring_cone_position(w,arc+float(RING_END),phi,a)
            elif arm==0 and edge==0:
                from r910_complete_short_cone_and_two_spatial_shoulders import radius_at,enneper
                ref=enneper(radius_at(arc+float(EXTENSION)),phi)
            else:
                from r917_two_Enneper_fields_and_three_registered_shoulders import tilted_at
                ref=tilted_at(arc+float((EXTENSION,RING_END)[arm]),phi)
            original=output_rows(ref,(1,len(pp)),0)
            diff=np.max(abs(original-native),axis=(1,2,3))
            rows.append(dict(arm=arm,edge=edge,t=t,ideal_arclength=s0,represented_arclength=float(arc.value[0,0]),
                             angular_nodes=aid(pp),max_each_six_difference=diff.tolist(),inverse=record))
            if not np.isfinite(diff).all() or max(diff)>2.e-6:raise ArithmeticError('hard-end finite traces mismatch '+str(rows[-1]))
    return rows


def observe_full(out,host,models,settings,port,z,cfg,save):
    from unittest.mock import patch
    import r917_whole_four_grid_and_positive_phase_observations as instrument
    old=instrument.field;seen=[]
    def watched(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase):
        record=old(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase)
        if not cols:
            eta=np.asarray(record['qualifier']['eta']);i,j=np.unravel_index(np.argmax(eta),eta.shape)
            six=np.asarray(record['body'])[:,i,j,:];m,d=np.asarray(record['source'])[i]
            T=six[1]/m.mean();C=six[2]/d.mean()
            original=float(joined.clock.at(Jet(float(t[i]))).value)
            ca,sa=np.cos(phase),np.sin(phase);R=np.array([[ca,-sa,0.],[sa,ca,0.],[0.,0.,1.]])
            seen.append(dict(q=aid(q),model=next(n for n,mod in enumerate(models) if model is mod),
                material_time_grid=aid(t),material_angle_grid=aid(p),sample_indices=[int(i),int(j)],phase=float(phase),
                t=float(t[i]),bridge_arclengths=[original-float(EXTENSION),original-float(RING_END)],
                unrotated_material_azimuth=float(p[j]),actual_material_azimuth=float((p[j]+phase)%(2*np.pi)),
                eta=float(eta[i,j]),relative_Gram=[float(T@T-1),float(T@C),float(C@C-1)],
                physical_six=(six@R.T).tolist(),radial_target_interval=m.tolist(),angular_target_interval=d.tolist()))
            save_json(out/('whole-worst-'+aid(z)['sha256']+'.json'),seen)
        return record
    with patch.object(instrument,'field',watched):
        data,_=full(host,models,settings,port,z,cfg,save)
    return data,seen


def solve(req,cfg,job,source,out):
    req['scope']['active_spatial_input']=VERSION;req['scope']['active_metric_variant']=ID
    opening={};res=dict(input_world=VERSION,material=ID,geometry_source='two Hermite end traces plus a single raw angle registration',
                         previous_state_role='warm controls and marked material grids; the physical world is new',
                         seeds=[],steps=[],whole_accepted=[],continuous_qualification=False)
    def save(stage):
        res['stage']=stage
        if 'fresh' in opening:res.update(new_units=opening['fresh'].new,new_exclusive_seconds=opening['fresh'].cost)
        save_json(out/'hard-end-single-clock.json',res)
    try:
        host=setup(req,cfg,ROOT,opening);data=prepare(host);method,sign=cfg['shoulder_constructions'][0]
        widths,offset=cfg['transition_widths_and_six_start_offsets'][0]
        port=Candidate(host,data,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],widths,cfg['radius'],offset)
        prior,grids,old=receive(source);ix=np.r_[vectors(port)[0]+338,vectors(port)[1]+338]
        res['old_q']=aid(prior);res['old_four_grid']=old.get('trial_full');res['old_whole_acceptance']=old['whole_accepted']
        res['old_core']=old['material_core_proposal'];res['old_orbit']=[x['PL_ratio_lower'] for x in old['final_swept_PL']]
        a=.08;lo,hi=port.limits()
        def evaluate(z,j,der):
            def fn():
                rr,jj,st=box_measure(port,z[ix],a,j,der)
                return dict(r=rr,J=jj if der else np.empty((0,0)),stats=st)
            item=host.book.unit('R938_both_global_hard_end_fields_raw_full_angle_J_or_value',
                          [VERSION,port.port_id,aid(z),j,der],fn)
            return item['r'],item['J'],item['stats']
        def sweeps(z):
            return [host.book.unit('R938_reselect_entire_two_directed_shell_operands_for_single_clock',
                 [VERSION,port.port_id,aid(z),j,aid(g['t']),aid(g['phi']),g['stats']['subdivisions_per_quadrant']],
                 lambda j=j,g=g:renew(port,z,g)) for j,g in enumerate(grids)]
        candidates=[]
        for factor in (1.,0.,.5):
            seed=prior.copy();seed[ix]*=factor;rec=dict(factor=factor,q=aid(seed));res['seeds'].append(rec)
            save(['measure new full-bridge seed',factor])
            try:
                stats=[evaluate(seed,j,False)[2] for j in (0,1)]
                rec['raw']=stats
                candidates.append((max(x['peak'] for x in stats),sum(x['square'] for x in stats),factor,seed))
            except (ArithmeticError,ValueError,FloatingPointError) as e:rec['domain_error']=repr(e)
        if not candidates:raise ValueError('no regular measured hard-end source')
        z=world=None
        for _,_,factor,seed in sorted(candidates,key=lambda x:x[:3]):
            try:
                full_world=sweeps(seed)
            except (ArithmeticError,ValueError,FloatingPointError) as e:
                res.setdefault('seed_geometry_errors',[]).append([factor,repr(e)]);continue
            z=seed;world=full_world;res['selected_factor']=factor;break
        if z is None:raise ValueError('no seed supplied both whole physical orbit meshes')
        start=z.copy();res['initial_q']=start.tolist()
        res['finite_hard_seams']=[end_measurements(port,z,ix,g) for g in grids]
        res['finite_cone_vs_developed_source']=[cone_source_comparison(port.world,p,a) for p in
            (np.asarray(port.world.physical_cone(a)['angles']),grids[0]['phi'],grids[1]['phi'])]
        save(['all finite seams and native cone deviations measured'])
        def mark(gr,st,z):
            return [check_peak(port,z,ix,gr,arm,item) for arm,item in enumerate(st['labels'])]
        for it in range(job['coupled_steps']):
            save(['signed 90-column search',it,aid(z)])
            stages=[evaluate(z,j,True) for j in (0,1)];rs=[x[0] for x in stages];js=[x[1] for x in stages]
            desc=[x[2] for x in stages];chk=[mark(j,x,z) for j,x in enumerate(desc)]
            if it==0:
                direction=np.sin(.23+np.arange(90));direction/=np.linalg.norm(direction);ds=[]
                for h in (4.e-5,8.e-6):
                    zp=z.copy();zm=z.copy();zp[ix]+=h*direction;zm[ix]-=h*direction
                    ds.append([float(np.linalg.norm((evaluate(zp,j,False)[0]-evaluate(zm,j,False)[0])/(2*h)-js[j]@direction)/
                           max(1.,np.linalg.norm(js[j]@direction))) for j in (0,1)])
                res['signed_direction_checks']=ds
                if not np.all(np.isfinite(ds)) or max(ds[-1])>3.e-4:raise ArithmeticError('90-column signed variation unresolved')
            rate=[macro_grad(port,z,g,ix) for g in world]
            step,report=common_shape(js,rs,z[ix],lo[ix],hi[ix],[v[0] for v in rate],[v[1] for v in rate],world,
                                      job['spatial_box'],[s['peak_column'] for s in desc])
            row=dict(q=aid(z),stats=desc,fixed_material_six_at_the_peaks=chk,
                     attaining_macro_addresses=[v[2] for v in rate],proposal=report,trials=[])
            res['steps'].append(row)
            np.savez_compressed(out/('hard-end-J-'+str(it)+'.npz'),q=z,ix=ix,r0=rs[0],r1=rs[1],J0=js[0],J1=js[1],step=step)
            save(['line search',it])
            if not np.any(step):break
            accepted=False
            for back in range(cfg['backtracks']):
                y=z.copy();y[ix]=np.clip(z[ix]+2.**-back*step,lo[ix],hi[ix])
                dif=y[ix]-z[ix];signed=[float(rr@(jj@dif)) for rr,jj in zip(rs,js,strict=True)]
                test=[evaluate(y,j,False)[2] for j in (0,1)]
                same=max(signed)<0 and all(g['square']<x['square']+2.e-4*v and g['peak']<=x['peak']*(1+1.e-5)
                        for g,x,v in zip(test,desc,signed,strict=True))
                info=dict(back=back,q=aid(y),slopes=signed,raw=test);row['trials'].append(info)
                if same:
                    try:new=sweeps(y)
                    except (ArithmeticError,ValueError,FloatingPointError) as e:info['domain_error']=repr(e);continue
                    oldv=[Q(v['stats']['PL_ratio_lower']) for v in world];newv=[Q(v['stats']['PL_ratio_lower']) for v in new]
                    info['orbit']=[str(v) for v in newv]
                    if all(x>=min(Q(3,10),y0) for x,y0 in zip(newv,oldv)):
                        z=y;world=new;accepted=True;row['retained_q']=aid(z);res['last_raw_q']=z.tolist();break
            print('R938_HARD_END_BRIDGE_STEP',it,aid(z),[x['peak'] for x in desc],accepted,flush=True)
            if not accepted:break
        res['final_core']=[evaluate(z,j,False)[2] for j in (0,1)]
        res['final_worst_six']=[mark(j,v,z) for j,v in enumerate(res['final_core'])]
        res['final_orbit']=[g['stats'] for g in world];res['retained_raw_q']=z.tolist()
        for j,g in enumerate(world):
            np.savez_compressed(out/('hard-end-whole-orbit-'+str(j)+'.npz'),q=z,vertices=g['vertices'],faces=g['faces'],
                                labels=g['piece'],t=g['t'],phi=g['phi'])
        save(['both original full physical models on both original marked grids'])
        schedule=cfg['levels'][0];settings=[schedule[v] for v in ('work','independent')];models=make_models(host,cfg,schedule)
        baseline,labs=observe_full(out,host,models,settings,port,start,cfg,save);res['new_base_whole']=summary(baseline)
        res['new_base_worst']=max(labs,key=lambda x:x['eta']) if labs else None
        trial=baseline
        if not np.array_equal(z,start):
            trial,labs=observe_full(out,host,models,settings,port,z,cfg,save)
            res['new_trial_worst']=max(labs,key=lambda x:x['eta']) if labs else None
            if good(trial,baseline,cfg):res['whole_accepted'].append(dict(source=aid(start),adopted=aid(z)))
        res['new_trial_whole']=summary(trial);res['complete']=True;save(None)
    except ClockStop:
        res['clock_limit']=True;save(opening['fresh'].next)
    except Exception as e:
        res['error']=repr(e);save(res.get('stage'));raise
    finally:
        print('R938_HARD_END_COMPLETE',json.dumps({k:res.get(k) for k in ('complete','clock_limit','whole_accepted',
              'new_units','new_exclusive_seconds','new_base_whole','new_trial_whole','error')}),flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('request','config','schedule','source'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();cfg=read(args.config);req=read(args.request);job=read(args.schedule)
    for path,sha in job['source_sha256'].items():
        if sha256(Path(path).read_bytes()).hexdigest()!=sha:raise ValueError('scientific source changed '+path)
    if job['fixed_material']!=ID or job['world']!=VERSION:raise ValueError('wrong fixed metric or spatial world')
    out=Path('r938-single-hard-end-cartesian-clock');out.mkdir(exist_ok=True);save_json(Path('selected-actual-ray.json'),selected())
    hits=[];contacts=[];shorts=[]
    try:
        with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers(hits),signed_contacts(contacts),stable_segments(shorts),driver.checkpoints():
            solve(req,cfg,job,args.source,out)
    finally:
        save_json(out/'shell-reuse.json',hits);save_json(out/'real-short-segment-tests.json',shorts)


if __name__=='__main__':main()
