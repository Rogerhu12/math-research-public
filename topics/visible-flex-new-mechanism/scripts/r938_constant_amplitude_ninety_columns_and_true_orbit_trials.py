"""Compute the 90-column two-core raw-angle Jacobian, take bounded steps, then retest material charts and the closed shell."""
import argparse
import hashlib
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from r851_native_paid_book import aid,ClockStop
from r859_material_two_jets_with_variations import Jet,variable
from r929_actual_broadened_Enneper_connector_and_whole_world import pack,unpack
from r938_take_whole_shell_steps_in_both_registered_cartesian_angle_fields import (
    ROOT,setup,read,selected,prepare,Candidate,actual_material,operator,save_json,ID,VERSION,
    full_ring_operators,identical_stationary_blocks,same_input_observers,signed_contacts,stable_segments,
    driver,make_models,full,good,summary,common_step)
from r938_vectorized_registered_angular_core_gram_variations import (
    measure,nodes,cache_existing_middle_world,EXTENSION,CENTERS,MID,DEN)
from fractions import Fraction as Q


def vectors(port):
    ia=[*range(36),*[port.names.index(c) for c in CENTERS[:9]]]
    ib=[*[port.names.index(c) for c in MID],*[port.names.index(c) for c in CENTERS[9:]]]
    return np.asarray(ia),np.asarray(ib)


def eigen_peak(rows):
    e,f,g=np.moveaxis(rows,-1,0)
    return float(np.max((abs(e+g)+np.hypot(e-g,2*f))*.5))


def true_t(port,side,r):
    if side=='middle':return r
    return np.array([brentq(lambda x:float(port.clock.at(Jet(x)).value)-float(EXTENSION)-s,
                        0.,1.,xtol=3.e-15) for s in r])


def material_rows(port,t,p,values,amp):
    six=port.meridians(t,p,amp,values)['six']
    tar=[]
    for x in t:
        q=Q.from_float(float(x));m,d=port.world.law.law.bound(q,q)
        tar.append(((m.lo+m.hi)/(2*DEN),(d.lo+d.hi)/(2*DEN)))
    m,d=np.asarray(tar,float).T
    X=six[1]/m[:,None,None];B=six[2]/d[:,None,None]
    dot=lambda x,y:np.sum(x*y,axis=-1)
    return np.stack((dot(X,X)-1,dot(X,B),dot(B,B)-1),axis=-1),six[0],m*d


def verify(port,z,out):
    q,a,b=unpack(z);values=port.split(q)[-1];spans=vectors(port);diagnostics={}
    for arm,side in enumerate(('first','middle')):
        r,y=nodes(port,side,0);r=r[[len(r)//3]];y=y[[1,5,13]]
        rr,J,phi,pos,rho,Jrho,_,_=measure(side,r,y,port,values,a)
        fixed,actual,_=material_rows(port,true_t(port,side,r),np.mod(phi[0],2*np.pi),values,a)
        norm=lambda x,v:float(np.linalg.norm(x-v)/max(1.e-10,np.linalg.norm(x),np.linalg.norm(v)))
        direction=np.cos(np.arange(45)+.37);direction/=np.linalg.norm(direction)
        delta=np.zeros_like(values);delta[spans[arm]]=direction
        derivative=J@direction
        errors=[]
        for h in (4.e-5,8.e-6):
            plus=measure(side,r,y,port,values+h*delta,a,False)
            minus=measure(side,r,y,port,values-h*delta,a,False)
            errors.append(max(norm((plus[0]-minus[0])/(2*h),derivative),
                              norm((plus[4]-minus[4])/(2*h),Jrho@direction)))
        diagnostics[side]=dict(co_moving_centered_direction_errors=errors,
             same_world_registered_Gram=norm(fixed,rr),same_world_registered_position=norm(actual,pos),
             t=true_t(port,side,r).tolist(),raw_y=y.tolist(),actual_material_phi=phi.tolist())
    save_json(out/'raw-J-vs-two-original-physical-fields.json',diagnostics)
    for v in diagnostics.values():
        if (not np.isfinite([*v['co_moving_centered_direction_errors'],v['same_world_registered_Gram'],
                             v['same_world_registered_position']]).all() or
            v['co_moving_centered_direction_errors'][-1]>2.e-3 or v['same_world_registered_Gram']>5.e-6 or
            v['same_world_registered_position']>5.e-7):raise ArithmeticError('raw Jacobian or original material field mismatch')
    return diagnostics


def sample(port,z,j,registered=False,with_columns=True):
    q,a,blend=unpack(z)
    if blend!=1.:raise ValueError('raw-angle solver addresses complete insertion only')
    values=port.split(q)[-1];rows=[];js=[];peaks=[];peak_columns=[]
    amps=list(dict.fromkeys(port.amplitude(q,a,p) for p in (0.,np.pi/4,np.pi/2,np.pi/8)))
    for arm,side in enumerate(('first','middle')):
        r,y=nodes(port,side,j)
        for amp in ([amps[0]] if arm==0 else amps):
            if registered:
                v,_,area=material_rows(port,true_t(port,side,r),np.mod(y+np.pi/2,2*np.pi),values,amp)
                if side=='first':
                    tt=true_t(port,side,r);arc=port.clock.at(variable(tt[:,None],(1,0,0)))
                    area=area/np.broadcast_to(arc.at(1,0),arc.value.shape)[:,0]
                rho=np.ones(v.shape[:2])
            else:
                v,dv,_,_,rho,drho,area,_=measure(side,r,y,port,values,amp,with_columns)
            widths=np.empty(len(r));widths[0]=(r[1]-r[0])/2;widths[-1]=(r[-1]-r[-2])/2
            widths[1:-1]=(r[2:]-r[:-2])/2
            radial_weight=widths*area
            weight=np.sqrt((radial_weight/radial_weight.sum())[:,None]*rho/(3*len(y)))
            if not registered and with_columns:
                weighted=weight[:,:,None,None]*(dv+.5*v[:,:,:,None]*drho[:,:,None,:]/rho[:,:,None,None])
                J=np.zeros((v.size,90));J[:,45*arm:45*(arm+1)]=weighted.reshape(-1,45);js.append(J)
                E0,F0,G0=np.moveaxis(v,-1,0)
                rad=(abs(E0+G0)+np.hypot(E0-G0,2*F0))*.5
                i,k=np.unravel_index(np.argmax(rad),rad.shape)
                mat=np.array([[E0[i,k],F0[i,k]],[F0[i,k],G0[i,k]]])
                lam,V=np.linalg.eigh(mat);ii=int(np.argmax(abs(lam)));u,w=V[:,ii]
                peak_col=np.zeros(90);peak_col[45*arm:45*(arm+1)]=np.sign(lam[ii])*(
                    u*u*dv[i,k,0]+2*u*w*dv[i,k,1]+w*w*dv[i,k,2])
                peak_columns.append(peak_col.tolist())
            rows.append((weight[:,:,None]*v).ravel());peaks.append(eigen_peak(v))
    flat=np.concatenate(rows)
    return flat,(None if not js else np.row_stack(js)),dict(peak=max(peaks),individual=peaks,square=float(flat@flat),
                peak_column=peak_columns[int(np.argmax(peaks))] if peak_columns else [])


from r938_constant_positive_phase_witness_rows_and_complete_retests import (
    ConstantCandidate,official,renew,linearize,common_shape)


def solve(req,cfg,history,state_source,out):
    req['scope']['active_spatial_input']=VERSION+'/positive-constant-amplitude-entire-orbit';req['scope']['active_metric_variant']=ID
    rec={'physical_world':VERSION,'material':ID,'history':'same gamma=.08 at every phase','whole_accepted':[],'raw_steps':[],'continuous_qualification':False}
    opening={}
    def save(stage):
        rec['frontier']=stage
        if 'fresh' in opening:rec.update(new_units=opening['fresh'].new,new_exclusive_seconds=opening['fresh'].cost)
        save_json(out/'raw-angle-search-state.json',rec)
    try:
        host=setup(req,cfg,ROOT,opening);data=prepare(host);method,sign=cfg['shoulder_constructions'][0]
        widths,offset=cfg['transition_widths_and_six_start_offsets'][0]
        port=ConstantCandidate(host,data,method,sign,cfg['cone_radial_cells'],cfg['angular_control_nodes'],
                       cfg['positive_length_nodes'],widths,cfg['radius'],offset)
        if not state_source:raise ValueError('the real initial swept-orbit artifact is required')
        z,world,old=official(state_source)
        q,g,insertion=unpack(z);port.amplitude(q,g,0.)
        if insertion!=1. or g!=.08 or old['input_metric']!=ID:raise ValueError('different actual history base')
        rec['source_artifact']=15346683223;rec['preserved_original_ratios']=[v['stats']['PL_ratio_lower'] for v in world]
        initial=z.copy();rec['input_q']=z.tolist();rec['input_q_id']=aid(z)
        save(['compare co-moving Gram, physical five terms and signed shape variations against the registered world'])
        marker='R938-comoving-first-middle-45-plus-45-same-raw-world-v1'
        verification=host.book.unit('R938_actual_registered_coordinates_and_raw_signed_variations',
                        [marker,port.port_id,aid(z)],lambda:verify(port,z,out))
        save_json(out/'raw-J-vs-two-original-physical-fields.json',verification)
        def measured(y,j,registered=False,with_columns=True):
            key=[marker,port.port_id,aid(y),j,registered,with_columns]
            def compute():
                r,J,stats=sample(port,y,j,registered,with_columns)
                return dict(r=r,J=J if J is not None else np.empty((0,0)),stats=stats)
            result=host.book.unit('R938_two_buffered_shoulders_actual_raw_or_fixed_material_Gram',key,compute)
            return result['r'],result['J'],result['stats']
        ix=np.r_[vectors(port)[0]+338,vectors(port)[1]+338];lo,hi=port.limits()
        for it in range(history['coupled_steps']):
            stages=[measured(z,j) for j in (0,1)]
            r=[v[0] for v in stages];J=[v[1] for v in stages]
            fit=[]
            for j in (0,1):
                def lin(j=j):
                    rate,diam,details=linearize(port,z,world[j],it==0)
                    return dict(rate=rate,diameter_gradient=diam,details=details)
                fit.append(host.book.unit('R938_actual_barycentric_orbit_and_diameter_shape_columns',
                      [marker,port.port_id,aid(z),j,world[j]['stats']['best'],world[j]['stats']['diameter_vertices']],lin))
            step,info=common_shape(J,r,z[ix],lo[ix],hi[ix],[v['rate'] for v in fit],
                         [v['diameter_gradient'] for v in fit],world,cfg['trust'],
                         [s[2]['peak_column'] for s in stages])
            slopes=[float(R@(D@step)) for R,D in zip(r,J,strict=True)]
            rec['frozen_macro_and_diameter']=[v['details'] for v in fit]
            save_json(out/('orbit-support-J-'+str(it)+'.json'),fit)

            rec['raw_steps'].append(dict(at=aid(z),mesh_reports=[v[2] for v in stages],direction_info=info,
                                         slopes=slopes,trials=[],accepted_in_raw_objective=False))
            trace=rec['raw_steps'][-1]
            np.savez_compressed(out/('actual-90-columns-'+str(it)+'.npz'),q=z,indices=ix,J0=J[0],J1=J[1],r0=r[0],r1=r[1],step=step)
            save(['two true raw-coordinate grids',it])
            if max(slopes)>=0:break
            changed=False
            for back in range(cfg['backtracks']):
                y=z.copy();y[ix]=np.clip(z[ix]+2.**-back*step,lo[ix],hi[ix]);h=y[ix]-z[ix]
                signs=[float(R@(D@h)) for R,D in zip(r,J,strict=True)]
                test=[measured(y,j,False,False)[2] for j in (0,1)]
                yes=max(signs)<0 and all(t['square']<s[2]['square']+2.e-4*d and
                    t['peak']<=s[2]['peak']*(1+1.e-5) for s,t,d in zip(stages,test,signs,strict=True))
                newworld=[];swept=[]
                if yes:
                    for j in (0,1):
                        v=host.book.unit('R938_reselected_all_yaw_signed_macro_and_complete_diameter',
                            [marker,port.port_id,aid(y),j,aid(world[j]['t']),aid(world[j]['phi']),
                             world[j]['stats']['subdivisions_per_quadrant']],lambda j=j:renew(port,y,world[j]))
                        newworld.append(v);swept.append(v['stats']['PL_ratio_lower'])
                    before=[Q(v['stats']['PL_ratio_lower']) for v in world];after=[Q(s) for s in swept]
                    yes=all(x>=min(y0,Q(3,10)) for x,y0 in zip(after,before)) and (
                        any(x>y0 for x,y0 in zip(after,before)) or min(before)>=Q(3,10))
                trace['trials'].append(dict(q=aid(y),signed=signs,test=test,entire_swept_ratio_lowers=swept,
                                           accepted_in_raw_objective=yes))
                if yes:
                    z=y;world=newworld;changed=True;trace['accepted_in_raw_objective']=True
                    rec['latest_raw_q']=z.tolist();rec['latest_raw_q_id']=aid(z);save(['retained real raw-angle step',it,back])
                    print('R938_TWO_BUFFER_90_RAW_STEP',it,back,aid(z),[v['peak'] for v in test],flush=True)
                    break
            if not changed:break
        save(['original fixed material grids for both buffered spatial cores'])
        rec['material_core_initial']=[measured(initial,j,True,False)[2] for j in (0,1)]
        rec['material_core_proposal']=[measured(z,j,True,False)[2] for j in (0,1)]
        rec['final_swept_PL']=[v['stats'] for v in world]
        for j,v in enumerate(world):
            np.savez_compressed(out/('retained-swept-reference-'+str(j)+'.npz'),q=z,
                vertices=v['vertices'],faces=v['faces'],labels=v['piece'],t=v['t'],phi=v['phi'])
        rec['last_raw_q']=z.tolist();save(['whole base over the two original models and two independent physical nets'])
        schedule=cfg['levels'][0];settings=[schedule[v] for v in ('work','independent')];models=make_models(host,cfg,schedule)
        baseline,_=full(host,models,settings,port,initial,cfg,save);rec['baseline_full']=summary(baseline)
        if not np.array_equal(initial,z):
            save(['whole proposed shell including original signed pairs and reach observables',aid(z)])
            trial,_=full(host,models,settings,port,z,cfg,save);rec['trial_full']=summary(trial)
            if good(trial,baseline,cfg):
                rec['whole_accepted'].append(dict(source=aid(initial),accepted=aid(z)))
                rec['q']=z.tolist()
        if 'q' not in rec:rec['q']=initial.tolist()
        rec['complete']=True;save(None)
    except ClockStop:
        rec['clock_limit']=True;save(opening['fresh'].next)
    except Exception as e:
        rec['error']=repr(e);save(rec.get('frontier'));raise


def main():
    sys.set_int_max_str_digits(1000000);p=argparse.ArgumentParser()
    for name in ('request','config','schedule'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--state',type=Path,required=True);args=p.parse_args();req=read(args.request);cfg=read(args.config);history=read(args.schedule)
    for path,sha in history['source_sha256'].items():
        if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=sha:raise ValueError('different co-moving scientific input '+path)
    if history['fixed_material']!=ID or history['coupled_steps']!=5:raise ValueError('different two-buffer schedule')
    out=Path('r938-constant-positive-macro-and-two-buffer-raw-90');out.mkdir(exist_ok=True);save_json(Path('selected-actual-ray.json'),selected())
    hits=[];contacts=[];shorts=[]
    try:
        with actual_material(out),operator(out),full_ring_operators(),identical_stationary_blocks(),same_input_observers(hits),signed_contacts(contacts),stable_segments(shorts),driver.checkpoints(),cache_existing_middle_world():
            solve(req,cfg,history,args.state,out)
    finally:
        save_json(out/'actual-shell-reuse.json',hits);save_json(out/'actual-short-pairs.json',shorts)


if __name__=='__main__':main()
