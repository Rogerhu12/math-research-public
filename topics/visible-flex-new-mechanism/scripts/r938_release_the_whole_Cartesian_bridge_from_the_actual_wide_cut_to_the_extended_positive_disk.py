"""Restore the meridian forced by the multi-rim return, and solve for Cartesian positions on its full open bridge."""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np

import r938_solve_shared_velocity_frames_and_signed_curvatures_on_a_free_Cartesian_bridge as cart
import r938_upgrade_only_the_accepted_disk_trace_and_test_every_returned_spatial_latitude as trace
import r938_vary_the_spatial_bridge_by_complete_latitude_velocity_and_curvature_equations as vel

old=vel.old
axis=np.array([1.,1.,.23])


def previous(cfg,root,doc):
    sr=cfg['spatial'];folder=root/'spatial'
    p=json.loads(old.checked(folder,sr['summary']).read_bytes())
    if p['state']!=sr['state'] or p['final']['files']!=sr['maps']:
        raise ValueError('The physical 7c8 input has changed')
    old.checked(folder,sr['state'])
    new=cfg['width'];folder2=root/'width'
    result=json.loads(old.checked(folder2,new['summary']).read_bytes())
    if result['status']!='complete':
        raise ValueError('Expected completed three-object width result')
    start=result['objects']['new']['earlier_fixed_edges'][0]
    if start['t']!=cfg['design']['left'] or start['t_right']!=cfg['design']['right']:
        raise ValueError('Using boundaries different from the measured ones')
    if result['objects']['spatial']['registered_members']!=sr['maps']:
        raise ValueError('Earlier edge evidence belongs to another parent')
    prior=result['objects']['new']['restored_five_box_checks']
    if len(prior)!=5 or prior[0]['t']!=1.3 or 'contradiction' not in prior[0]['status']:
        raise ValueError('Missing the paid first-circle witness')
    ds=cfg['disk']
    receipt=json.loads(old.checked(root/'disk',ds['summary']).read_bytes())
    D=trace.restore_disk(old.checked(root/'disk',ds['field']))
    opt=cfg['design']
    overlap_arc=opt['pole_time']-opt['right']+opt['hard_collar']
    bounds=[rec for rec in receipt['refinements'][1]['hard_extent_rational_bounds']
            if rec['covered_through_arc']>=overlap_arc and rec['proves_entire_hard_disk_unclipped']
            and Fraction(rec['upper_radius'])<Fraction.from_float(opt['clip_start'])]
    if not bounds:
        raise ValueError('Original rational position bound does not enclose the complete hard overlap')
    doc['authenticated_disk_bound']=min(bounds,key=lambda rec:rec['covered_through_arc'])
    if not opt['right']>=opt['pole_time']-.5 or not opt['pole_time']-opt['right']+opt['hard_collar']<=.5:
        raise ValueError('Actual hard overlap beyond studied polar arc')
    if Fraction.from_float(opt['ball'])>5*Fraction.from_float(opt['reach']):
        raise ValueError('Exact centered ball exceeds intended reach budget')
    if not Fraction.from_float(opt['clip_start'])>Fraction(cfg['old_D_upper'])/2:
        raise ValueError('New clip cuts old bounded body')
    out=[];errs=[]
    for ref in sr['maps']:
        with np.load(old.checked(folder,ref),allow_pickle=False) as a:
            t,u,cl=a['t'],a['source_u'],a['chart_jets'];M=np.stack([a[k] for k in cart.FIELDS])
            if np.min(cl[2])<=0 or not np.array_equal(cl[0],a['material_theta']):
                raise ValueError('Changed transported material angle')
            if not np.array_equal(a['pole_shape'],D.polar_curvatures):
                raise ValueError('Different true polar chart')
            err=float(np.max(abs(cart.material_to_source(M,cl)-a['source_jets'])))
            if err>1e-8:raise ValueError('The sole real parent charts fail six-jet inversion')
            errs.append(err)
            out.append(cart.Layout(t,u,cl,M,D,opt))
    doc['raw_material_to_source_errors']=errs
    doc['restored_7c8']={k:p['final'][k] for k in ('common','phase','k','flow','D_sample_lower')}
    doc['hard_polar_arc_and_overlap']=[opt['pole_time']-opt['right'],opt['pole_time']-opt['right']+opt['hard_collar']]
    doc['origin_guard']=dict(inherited_whole_D_upper=cfg['old_D_upper'],clip_start_dyadic=str(Fraction.from_float(opt['clip_start'])),
        new_ball_dyadic=str(Fraction.from_float(opt['ball'])),global_D_upper=str(2*Fraction.from_float(opt['ball'])),
        required_r_dyadic=str(Fraction.from_float(opt['reach'])))
    return out,D


def make_lift(groups,disk,opt,decay):
    b=opt['right']
    available=[(len(a.u),i,a,int(row)) for i,a in enumerate(groups) for row in np.flatnonzero(a.t==b)]
    if not available:raise ValueError('Prescribed right latitude missing from actual maps')
    _,i,a,row=max(available,key=lambda item:item[0])
    th=a.th[row];d=np.stack(disk.eval(np.array([b]),th,opt['pole_time'],1.))[:,0]
    fit=min(opt['trace_mode_cap'],len(th)//2-2)
    lift=cart.Lift(opt['left'],b,th,a.P[:,row],d,fit,decay)
    raw=[]
    for _,j,other,idx in available:
        x=other.th[idx:idx+1]
        allJ=other.P[:,idx:idx+1]+lift.evaluate(np.array([b]),x)
        dd=np.stack(disk.eval(np.array([b]),x,opt['pole_time'],1.))
        raw.append(dict(layout=j,max_component_errors=[float(np.max(abs(v))) for v in (allJ-dd)]))
    return lift,dict(layout=i,t=float(b),modes=fit,endpoint_decay=decay,three_trace_fit=lift.rim_error,
        provisional_six_jets_before_open_true_disk_join=raw)


def assess(groups,seeds,model,c,disk,cfg,save_as=None):
    pr=cfg['prefix'];k=[max(pr['k'],max(abs(disk.polar_curvatures))),None]
    D=[max(pr['D_lower'],2*disk.height),None];support=[.23*(disk.height-model.radius),['polar point']]
    common=[pr['common'],None];phase=[pr['phase'],None];unions={}
    files=[];clip=0;rawmax=0.;mrank=math.inf
    for i,(a,base) in enumerate(zip(groups,seeds,strict=True)):
        raw=base.copy()
        if a.free.any():raw[:,a.free]+=model.evaluate(c,a.t[a.free],a.th[a.free])
        rr=np.linalg.norm(raw[0],axis=-1)
        clip+=int(np.sum(rr>model.r0));rawmax=max(rawmax,float(rr.max()))
        J=cart.cap_ball(raw,model.r0,model.L)
        N,area,G,ev,V=cart.shape(J)
        support_field=cart.dot((J[0]-model.radius*N)*axis,N)
        val=np.max(abs(ev),axis=-1);mrank=min(mrank,float(area.min()))
        for f,rec,fun,mode in ((val,k,np.argmax,1),(2*np.linalg.norm(J[0],axis=-1),D,np.argmax,1),
                                (support_field,support,np.argmin,-1)):
            ii,jj=np.unravel_index(fun(f),f.shape);vv=float(f[ii,jj])
            if mode*vv>mode*rec[0]:
                rec[:]=[vv,[i,float(a.t[ii]),float(a.th[ii,jj]),float(a.u[jj])]]
        for j,ti in enumerate(a.t):
            unions.setdefault(float(ti),[]).append((G[j,:,0,0],G[j,:,0,1],G[j,:,1,1],a.th[j]))
        if save_as:
            source=cart.material_to_source(J,a.clock)
            p=np.mean(np.linalg.norm(source[2],axis=-1),axis=1)
            files.append(old.record(save_as/f'physical-latitude-map-{i}.npz',t=a.t,source_u=a.u,
                material_theta=a.th,chart_jets=a.clock,p=p,source_jets=source,pole_shape=disk.polar_curvatures,
                **dict(zip(cart.FIELDS,J,strict=True))))
    clocks=[]
    for t,entries in sorted(unions.items()):
        e,f,g,u=[np.concatenate(z) for z in zip(*entries,strict=True)]
        p=np.sqrt(np.mean(g));s,h0,h1=old.common_ring(e,f/p,g/p**2)
        d,i,j=old.ordered(e,f/p,g/p**2)
        if d>phase[0]:phase[:]=[float(d),[t,float(u[i]),float(u[j])]]
        if s>common[0]:common[:]=[float(s),t]
        if save_as:clocks.append([t,h0,p*p*h1,s,d])
    focal=max(0.,model.radius*k[0]-1);score=max(focal,2*common[0],phase[0],max(0.,.02-support[0])/.15)
    clrec=old.record(save_as/'entire-shared-diagonal-metric.npz',rows=clocks) if save_as else None
    return dict(common=common,phase=phase,k=k,flow=support,D_sample_lower=D,design_focal_excess=focal,
        combined_score=score,min_area=mrank,raw_radius_max=rawmax,clipped_position_sites=clip,
        shared_physical_times=len(unions),files=files,clocks=clrec)


def work(groups,seeds,model,opt,focus):
    times={}
    for idx,a in enumerate(groups):
        for j in np.flatnonzero(a.free):
            ti=float(a.t[j]);times.setdefault(ti,[]).append((idx,j))
    avail=sorted(times)
    x=np.asarray(opt['radial_breaks'])
    wants=list(model.a+model.width*np.r_[x,(x[:-1]+x[1:])/2])
    wants+=list(np.linspace(model.a,model.b,opt['work_rings']))+opt['additional_work_latitudes']+list(focus)
    all_times=sorted(set(min(avail,key=lambda t:abs(t-q)) for q in wants if model.a<=q<=model.b))
    blocks=[];tv=[];th=[];ids=[]
    for i,t in enumerate(all_times):
        # Use an actual complementary angle source at duplicate physical radii as well.
        choices=sorted(times[t],key=lambda v:-len(groups[v[0]].u))
        if t not in focus:choices=choices[:2]
        for ix,j in choices:
            a=groups[ix];n=len(a.u)
            count=min(n,max(16,opt['working_angles']//len(choices)))
            pick=np.unique(np.floor((np.arange(count)+(.27 if len(choices)>1 and ix==choices[-1][0] else 0))*n/count).astype(int))
            if t in focus:
                extras=[int(np.argmin(abs(np.angle(np.exp(1j*(a.th[j]-ang)))))) for ang in focus[t]]
                pick=np.unique(np.r_[pick,np.array(extras,dtype=int)])
            blocks.append(seeds[ix][:,j,pick]);tv.extend([t]*len(pick));ids.extend([i]*len(pick));th.extend(a.th[j,pick])
    base=np.concatenate(blocks,axis=1);t=np.asarray(tv);u=np.asarray(th)
    design=model.design(t,u)
    return base,t,u,np.asarray(ids,dtype=int),design


def linear_position(design,c,model):
    coeff=np.split(c,np.cumsum(model.sizes)[:-1])
    return np.stack([D@z for D,z in zip(design,coeff,strict=True)],axis=-1)


def fit(groups,seeds,model,c,disk,cfg,out,doc,save):
    opt=cfg['design'];tried={}
    oldvalue=assess(groups,seeds,model,c,disk,cfg)
    for tag,stage in enumerate(opt['stages']):
        if stage in tried and np.array_equal(c,tried[stage]):
            doc.setdefault('skipped_identical_linearizations',[]).append([tag,stage]);save();continue
        tried[stage]=c.copy()
        focus={}
        for key in ('k','flow','phase','common'):
            point=oldvalue[key][1]
            if point is None or (isinstance(point,list) and isinstance(point[0],str)):continue
            if key=='common':ti=float(point);angles=[]
            elif key=='phase':ti,ang1,ang2=point;angles=[ang1,ang2]
            else:_,ti,ang,_=point;angles=[ang]
            if model.a<ti<model.b:focus.setdefault(ti,[]).extend(angles)
        base,t,u,ids,des=work(groups,seeds,model,opt,focus)
        doc['work']=dict(sites=len(t),radii=int(max(ids)+1),unknown_cartesian=model.n,
            zero_donors_at=[model.a,model.b],rank_witness_times=sorted(set(t)),active_sites=focus)
        raw=base+linear_position(des,c,model)
        direction,info=cart.compute_step(raw,model,c,ids,t,u,des,opt,stage)
        # Measure the actual six-jet radius of this proposal before choosing an amplitude.
        disp=linear_position(des,direction,model)
        maxima=[float(np.max(np.linalg.norm(x,axis=-1))) for x in disp]
        scale=min(1.,opt['max_step_position']/max(maxima[0],1e-14),
                  opt['max_step_tangent']/max(maxima[1],maxima[2],1e-14))
        delta=direction*scale
        state=old.record(out/f'station-frame-direction-{tag}.npz',anchor=c,direction=delta,unscaled=direction,
            working_t=t,working_theta=u,shared_speed_fractions=info.pop('direction_speed_fractions'),
            ls=info.pop('current_ls'),ps=info.pop('current_ps'))
        # Two independent directional derivative checks from the actual clipped position, at all work sites.
        # Shape rows include both eigenbranches; omit near-multiple eigenvalues only in that diagnostic.
        comp=cart.cap_ball(raw,model.r0,model.L);m=np.linalg.norm(raw[0],axis=-1)>model.r0
        local=cart.clipped_gradients(raw,m,model);grads=cart.shape_rows(comp,model)
        evals=cart.shape(comp)[3];simple=abs(evals[:,1]-evals[:,0])>1e-4
        check=[]
        for h in (2e-6,1e-6):
            plus=cart.shape_rows(cart.cap_ball(raw+h*scale*disp,model.r0,model.L),model)
            minus=cart.shape_rows(cart.cap_ball(raw-h*scale*disp,model.r0,model.L),model)
            vals=[]
            for (g,_,name),(_,zp,_),(_,zm,_) in zip(grads,plus,minus,strict=True):
                ana=cart.coefficient_rows(des,cart.pullback(g,m,local))@delta
                err=abs((zp-zm)/(2*h)-ana)
                keep=simple if name=='curvature' else np.ones_like(simple)
                if name=='curvature':keep=keep & (abs(zp)>1e-4) & (abs(zm)>1e-4)
                vals.append(None if not keep.any() else float(np.max(err[keep]/(1+abs(ana[keep])))))
            check.append(dict(h=h,relative_errors=vals))
        row=dict(tag=tag,stage=stage,plan=state,solve=info,unscaled_six_jet_norms=maxima,trust_scale=scale,
            physical_direction_checks=check,trials=[],accepted=None)
        doc['iterations'].append(row);save()
        picks=[]
        for j,frac in enumerate(opt['fractions']):
            q=c+frac*delta
            member=old.record(out/f'true-position-step-{tag}-{j}.npz',coefficients=q)
            try:got=assess(groups,seeds,model,q,disk,cfg)
            except (ValueError,np.linalg.LinAlgError) as e:
                row['trials'].append(dict(fraction=frac,state=member,error=str(e)));save();continue
            ok=got['combined_score']<oldvalue['combined_score']-1e-7
            if stage=='bend':ok=ok and got['k'][0]<=oldvalue['k'][0]+1e-6
            else:
                # Keep the largest thickness violation from buying a metric-only decrease.
                ok=ok and got['design_focal_excess']<=max(.01,oldvalue['design_focal_excess'])+1e-5
            row['trials'].append(dict(fraction=frac,state=member,metrics=got,accepted_by_gate=ok))
            if ok:picks.append((got['combined_score'],j,q,got))
            save()
        if picks:
            _,row['accepted'],c,oldvalue=min(picks,key=lambda v:v[0]);doc['accepted_steps']+=1
            doc['latest_accepted_member']=row['trials'][row['accepted']]['state']
        doc['last_completed_stage']=tag;save()
    return c


def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns()
    doc=dict(status='entered',old_PDE=0,old_fits=0,old_disk_ODE=0,accepted_steps=0,iterations=[],seeds=[])
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        path=out/'summary.tmp';path.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n')
        path.replace(out/'summary.json')
    save()
    try:
        groups,disk=previous(cfg,a.input,doc);opt=cfg['design'];model=cart.DirectField(opt)
        c=np.zeros(model.n);best=None
        for decay in opt['trace_decays']:
            lift,read=make_lift(groups,disk,opt,decay);seeds=[a.base(lift) for a in groups]
            got=assess(groups,seeds,model,c,disk,cfg)
            doc['seeds'].append(dict(decay=decay,rim=read,whole=got));save()
            if best is None or got['combined_score']<best[0]:best=(got['combined_score'],decay,lift,seeds)
        _,decay,lift,seeds=best;doc['selected_decay']=decay
        doc['selected_seed_definition']=old.record(out/'restored-spatial-seed-and-right-trace-correction.npz',
            coefficients=c,decay=decay,left=model.a,right=model.b,**{f'right_trace_{k}':z for k,z in enumerate(lift.coeff)})
        save()
        c=fit(groups,seeds,model,c,disk,cfg,out,doc,save)
        doc['state']=old.record(out/'free-Cartesian-bridge-from-cut68-to-the-actual-hard-polar-disk.npz',
            coefficients=c,normalized_radial_knots=model.knots,left=model.a,right=model.b,shared_derivative_orders=cart.ORDERS,
            clip_start=model.r0,ball=model.L,reach=model.radius,trace_decay=decay,hard_overlap=opt['hard_collar'],
            **{f'rim_difference_three_traces_{axis}':co for axis,co in enumerate(lift.coeff)})
        save()
        doc['final']=assess(groups,seeds,model,c,disk,cfg,out)
        doc['scope']='Five actual whole finite layout readings of a single piecewise C2 spatial expression. The protected frozen prefix has a separately certified .3005 tube; the new r=.306 remains a goal. Target metrics at finite radii and all phase extrema are numerical. The ambient radial map gives a global diameter upper bound to the defined position. No benefit is claimed solely from the working Stiefel fit.'
        doc['status']='complete';save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
