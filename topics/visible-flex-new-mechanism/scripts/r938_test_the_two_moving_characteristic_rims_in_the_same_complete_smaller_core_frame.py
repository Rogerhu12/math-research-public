"""Read the saved physical cone trial and test moving hard angular traces over the complete reference."""
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from r938_build_a_positive_global_gauss_density_in_physical_conformal_distance_with_both_registered_rim_moments import GlobalDensity,TAU
from r938_propagate_two_moving_angular_traces_from_both_registered_gauss_rims_and_restore_their_common_terminal_moment import Waves
from r938_bound_the_normal_differential_by_full_finite_matrix_cones_on_a_global_registered_longitude_density import grid_angles
from r938_fit_the_spatial_gauss_density_through_every_return_of_the_fixed_small_core_metric_with_coupled_matrix_cones import physical_read,file_info


def geometry(Q,y,theta,curve):
    p,t,ty=curve
    z,d,j,v,phi,u=(Q[:,k] for k in range(6))
    info=dict(density_min=float(np.min(j)),height_modulus=float(np.max(abs(z))))
    if np.min(j)<=0 or np.max(abs(z))>=1:return info
    b=np.sqrt(1-z*z);a=b/j;d=d/(b*j);g=-v*a;h=ty[:,None]*j/b-v*d
    nu=np.hypot(a,d);ny=np.hypot(g,h);total=(nu**2+ny**2)/2
    op=np.sqrt(total+np.sqrt(np.maximum(0,total**2-ty[:,None]**2)))/p[:,None]
    Ny_e=g*np.cos(phi)+h*np.sin(phi)
    tors=(d*np.cos(phi)-a*np.sin(phi)-Ny_e)
    info.update(normal=float(op.max()),angular=float(nu.max()),radial=float(ny.max()),curl=float(np.max(abs(p[:,None]*tors))))
    def peak(value):
        i,k=np.unravel_index(np.argmax(value),value.shape)
        return dict(y=float(y[i]),theta=float(theta[k]),material=float(u[i,k]%TAU),P=float(p[i]),t_y=float(ty[i]),
                    j=float(j[i,k]),Z=float(z[i,k]),Z_theta=float(Q[i,1,k]),u_y=float(v[i,k]),
                    Nu=[float(a[i,k]),float(d[i,k])],Ny=[float(g[i,k]),float(h[i,k])],N_y_dot_e=float(Ny_e[i,k]))
    info['peak_normal']=peak(op);info['peak_angular']=peak(nu)
    info['intervals']=[]
    for lo,hi in ((0,.004),(.004,.035),(.035,.14),(.14,.65),(.65,1.4),(1.4,float(y[-1]))):
        m=(y>=lo)&(y<=hi)
        if np.any(m):info['intervals'].append([lo,hi,float(op[m].max()),float(nu[m].max())])
    return info


def margin(base,delta,floor,ceiling):
    j,z=base[:,2],base[:,0];dj,dz=delta[:,2],delta[:,0]
    if np.min(j)<=floor or np.max(abs(z))>=ceiling:raise ArithmeticError('The retained base chart itself fails the work guard')
    ratio=max(0.,float(np.max(-dj/(j-floor))),float(np.max(dz/(ceiling-z))),float(np.max(-dz/(ceiling+z))))
    return min(1.,.975/ratio) if ratio else 1.


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    opt=cfg['characteristic_rims'];begin=time.perf_counter_ns()
    doc=dict(status='enter',prior_LP_repetitions=0,prior_cone_trial_repetitions=0,waves=[],physical_tests=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-begin;tmp=out/'partial.tmp'
        tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    try:
        files={k:inp/v['name'] for k,v in cfg['input_objects'].items()}
        for k,v in files.items():
            if file_info(v)!=cfg['input_objects'][k]:raise ValueError('Unexpected saved source '+k)
        prev=json.loads(files['anchor_summary'].read_text())
        row=prev['stages'][0]['exchange'][3];idx=opt['paid_trial']
        if (prev['stages'][0]['accepted'] or len(prev['stages'][0]['exchange'])!=5 or
            row['direction']!=cfg['input_objects']['paid_direction'] or
            prev['selected']!=cfg['input_objects']['anchor'] or len(row['trials'])!=5):
            raise ValueError('The stored finite trial does not belong to the archived five exchanges')
        step=row['trials'][idx][0];G=GlobalDensity.load(files['frame'],files['anchor'])
        with np.load(files['paid_direction'],allow_pickle=False) as f:
            if not np.array_equal(f['origin'],G.control) or str(f['reference'])!=cfg['input_objects']['frame']['sha256']:raise ValueError('The paid direction starts from another field')
            G.control=G.control+step*f['delta']
        G.archive(out/'restored-physical-cone-trial.npz',cfg['input_objects']['frame']['sha256'])
        doc['restored']=dict(origin=prev['selected'],direction=row['direction'],amplitude=step,previous_measurement=row['trials'][idx],
            definition=file_info(out/'restored-physical-cone-trial.npz'));save()
        with np.load(files['rims'],allow_pickle=False) as data:
            ends=[data['independent_left'],data['independent_right']];uend=data['independent_u']
            offset=data['left'][0].mean(axis=0)-data['right'][0].mean(axis=0)+np.array(json.loads(files['summary'].read_text())['pose']['pole'])
        turn=np.array(cfg['stored_intrinsic_turns'])
        if abs(turn[-1]-G.T)>1e-9 or np.max(abs(G.raw_clock(turn[1:-1])[1]))>3e-9:raise ValueError('Different reference turns')
        cuts=np.unique(np.r_[G.breaks,turn,.02147873,.02167627,.02666667,.02959932,.51382446])
        doc['restored']['independent_material']=physical_read(G,cuts,opt,ends,uend,offset,out,'restored-physical-cone-trial');save()
        work=[]
        for ny,nt,off in opt['selection_grids']:
            y=np.unique(np.r_[turn,G.T*G.knots,G.C.coordinate(G.C.knots),G.T*(np.arange(ny)+off)/ny,
                              .14*(np.arange(73)+off)/73,.02147873,.02167627,.02666667,.02959932,.51382446])
            theta=grid_angles(G.h,nt,off);base=G.azimuth(y,theta);_,p,t,K,*_=G.radial(y)
            work.append((y,theta,base,(p,t,K*p*p)))
        doc['base_normal_on_new_selection']=[geometry(v,y,th,p) for y,th,v,p in work];save()
        choices=[]
        for index,settings in enumerate(opt['settings']):
            F=Waves(G,settings,opt['order']);delta=[F.azimuth(y,th)-v for y,th,v,p in work]
            b=min(margin(v,dd,opt['density_floor'],opt['height_cap']) for (_,_,v,_),dd in zip(work,delta,strict=True))
            rec=dict(index=index,settings=settings,allowed_step=float(b),moment=float(F.prefix[-1,-1]),
                       terminal_H_spectrum_l1=float(2*np.sum(abs(F.H))),actual=[]);doc['waves'].append(rec)
            for frac in opt['fractions']:
                alpha=frac*b
                if alpha<1e-10:continue
                new=[geometry(v+alpha*d,y,th,q) for (y,th,v,q),d in zip(work,delta,strict=True)]
                if any('normal' not in g for g in new):raise ArithmeticError('Chart guard mismatch')
                score=max(g['normal'] for g in new)
                rec['actual'].append(dict(amplitude=float(alpha),maximum=float(score),angular=max(g['angular'] for g in new),
                                         curl=max(g['curl'] for g in new),density=min(g['density_min'] for g in new),height=max(g['height_modulus'] for g in new)))
                choices.append((score,index,float(alpha)))
            save()
        # Put independent physical tests on genuinely different propagated fields.
        choices.sort();used=set();j=0
        for score,i,mix in choices:
            if i in used:continue
            used.add(i);F=Waves(G,opt['settings'][i],opt['order'],mix);tag='characteristic-gauss-field-%d'%i
            plan=dict(index=i,amplitude=mix,work=score);doc['physical_tests'].append(plan)
            f=out/(tag+'.npz');F.archive(f,cfg['input_objects']['frame']['sha256']);plan['definition']=file_info(f);save()
            U=Waves.load(files['frame'],f)
            G2=Waves(G,opt['settings'][i],opt['second_order'],mix)
            plan['two_order_terminal_correction']=float(np.max(abs(F.H-G2.H)))
            allcuts=np.unique(np.r_[cuts,F.breaks]);y=np.unique(np.r_[allcuts,np.linspace(0,G.T,149),.14*(np.arange(121)+.137)/121])
            th=grid_angles(G.h,opt['held_feature_angles'],.4967);_,p,t,K,*_=G.radial(y)
            vals=geometry(U.azimuth(y,th),y,th,(p,t,K*p*p));plan['independent_azimuth']=vals;save()
            if vals['density_min']<=opt['held_density_floor'] or vals['height_modulus']>=opt['held_height_cap']:
                plan['status']='independent_chart_guard_failed';save();continue
            try:
                plan['independent_material']=physical_read(U,allcuts,opt,ends,uend,offset,out,tag)
            except (ArithmeticError,ValueError) as err:
                plan.update(status='independent_material_inverse_failed',error=str(err));save();continue
            plan['status']='full_registered_field_returned';j+=1;save()
            if j>=opt['physical_finalists']:break
        doc['status']='complete' if j else 'complete_without_admitted_moving_trace'
        doc['scope']='One original stored cone direction receives its first independent physical read. The angular waves replace selected even cosine and sine modes of the two physical hard circles and retain the complete unfiltered residual. Chart, normal, period, height and metric diagnostics are finite. No normal bound or closed reach follows from the existence of an auxiliary frame.'
        save()
    except BaseException as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise
    finally:print('MOVING_TWO_RIMS_RESULT',json.dumps(doc,allow_nan=False),flush=True)


if __name__=='__main__':main()
