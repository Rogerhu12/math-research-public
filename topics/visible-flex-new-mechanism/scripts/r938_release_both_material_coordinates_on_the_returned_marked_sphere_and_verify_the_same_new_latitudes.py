"""Continue the recorded 2a4c Cartesian candidate with two physical material coordinates and a fixed reference."""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import BPoly

import r938_exchange_the_joint_two_coordinate_metric_and_cartesian_curvature_cones as solve
import r938_join_a_circle_orbit_tail_to_the_actual_wide_sphere_and_solve_its_physical_acceleration as old

w=solve.warp;a=w.atlas


class Disk:
    def __init__(self,folder,ref):
        with np.load(old.checked(folder,ref),allow_pickle=False) as z:
            self.arc=z['arc'].copy();C=z['coefficients'];self.harm=np.arange(C.shape[2])
            self.rim=float(z['rim']);self.ext=float(z['ext_linear']);self.width=float(z['ext_width'])
            h=np.diff(self.arc)[:,None,None]
            B=np.stack([C[:-1,0],C[:-1,0]+h*C[:-1,1]/5,C[:-1,0]+2*h*C[:-1,1]/5+h*h*C[:-1,2]/20,
                        C[1:,0]-2*h*C[1:,1]/5+h*h*C[1:,2]/20,C[1:,0]-h*C[1:,1]/5,C[1:,0]])
            self.poly=BPoly(B,self.arc,extrapolate=False)
            self.polar=z['polar'].copy();self.height=float(z['height'])

    def _arc_jets(self,s):
        d=s-self.rim;x=np.clip((d-self.ext)/self.width,0,1)
        q=np.where(d>self.ext,self.rim+self.ext+self.width*(x-x**3+x**4/2),s)
        return np.clip(q,0,self.arc[-1]),None,None


def rows(parent,root):
    summary=json.loads(old.checked(root,parent['summary']).read_bytes());old.checked(root,parent['state'])
    if summary['state']!=parent['state'] or summary['profile']!=parent['profile'] or summary['final']['files']!=parent['maps']:
        raise ValueError('Previous finite-cone candidate or one of its five maps changed')
    if [s['selected'] for s in summary['stages']]!=[[3,.25],None,[3,.11]]:raise ValueError('Different accepted path')
    groups=[]
    for ref in parent['maps']:
        with np.load(old.checked(root,ref),allow_pickle=False) as z:
            J=np.stack([z[k] for k in a.KEY]);t=z['t'].copy();u=z['source_u'].copy();theta=z['material_theta'].copy()
            if theta.shape!=J.shape[1:3] or J.shape[1:3]!=(len(t),len(u)):raise ValueError('Old map shapes changed')
            groups.append(dict(J=J,t=t,u=u,theta=theta))
    with np.load(old.checked(root,parent['profile']),allow_pickle=False) as z:t=z['t'].copy();speeds=z['speeds'].copy()
    return groups,summary,t,speeds


def compact_groups(groups,which=False):
    # All intervals survive, with additional equally spaced t,u in the reciprocal material check.
    result=[]
    for i,g in enumerate(groups):
        ds=2 if not which else 3
        t=np.unique(np.r_[0,np.arange(i%ds,len(g['t']),ds),len(g['t'])-1])
        step=max([j for j in range(1,17) if len(g['u'])%j==0 and len(g['u'])//j>=56] or [1])
        il=np.arange(i%step,len(g['u']),step)
        result.append(dict(t=g['t'][t],u=g['u'][il],theta=g['theta'][t][:,il],J=g['J'][:,t][:,:,il],ids=t,cols=il))
    return result


def read(groups,bases,I,F,c,ref,disk,op,write=None,parent_only=False):
    r=op['reach'];mx=[0.,None];kk=[max(float(max(abs(disk.polar))),op['prefix_shape']),None]
    fl=[.23*(disk.height-r),None];D=[max(op['prefix_D'],2*disk.height),None]
    rings={};points=[];normal=[];members=[];maxinverse=0.;minarea=1.e8;delta=[0.]*6
    for n,(g,B) in enumerate(zip(groups,bases,strict=True)):
        if parent_only:src,J,err=g['J'],g['J'],0.
        else:src,J,err=w.source_and_fixed_latitude(g,B,I,F,c)
        maxinverse=max(maxinverse,err);t=g['t'];u=g['theta']
        H=ref.at(t);strain,G,e=w.metric(J,H[:,None,:])
        A,gs,N,area,k,_=w.geometry(src);minarea=min(minarea,float(area.min()))
        flow=w.dot((src[0]-r*N)*np.array([1,1,.23]),N);ds=2*np.linalg.norm(src[0],axis=-1)
        for val,rec,low in ((strain,mx,False),(abs(k).max(-1),kk,False),(flow,fl,True),(ds,D,False)):
            ix,iy=np.unravel_index((np.argmin if low else np.argmax)(val),val.shape)
            if float(val[ix,iy])<rec[0] if low else float(val[ix,iy])>rec[0]:
                rec[:]=[float(val[ix,iy]),[n,float(t[ix]),float(u[ix,iy])]]
        delta=np.maximum(delta,np.linalg.norm(src-g['J'],axis=-1).max(axis=(1,2))).tolist()
        for j,ti in enumerate(t):
            rings.setdefault(float(ti),[]).append((G[j,:,0,0],G[j,:,0,1],G[j,:,1,1],u[j]))
        ix=np.unique(np.r_[0,np.linspace(0,len(t)-1,min(len(t),op['ball_rings']),dtype=int),len(t)-1])
        iy=np.unique(np.arange(min(len(g['u']),op['ball_angles']))*len(g['u'])//min(len(g['u']),op['ball_angles']))
        points.append(src[0,ix][:,iy].reshape(-1,3));normal.append(N[ix][:,iy].reshape(-1,3))
        if write is not None:
            members.append(old.record(write/f'new-registered-sphere-{n}.npz',t=t,material_theta=u,H=H,
                registered_six=J,old_label_six=src,old_material_theta=g['theta'],old_source_uniform_angle=g['u'],
                old_versus_new_position_defect=np.linalg.norm(src[0]-g['J'][0],axis=-1)))
    phase=[op['prefix_phase'],None];optimal=[op['prefix_common'],None]
    for t,vs in rings.items():
        E,Q,G,theta=[np.concatenate(v) for v in zip(*vs,strict=True)]
        err,_,_=old.common_ring(E,Q,G);p,i,j=old.ordered(E,Q,G)
        if p>phase[0]:phase=[float(p),[t,float(theta[i]),float(theta[j])]]
        if err>optimal[0]:optimal=[float(err),t]
    if op['prefix_common']>mx[0]:mx=[op['prefix_common'],None]
    points.append(np.array([[0.,0.,disk.height]]));normal.append(np.array([[0.,0.,1.]]))
    balls=w.normal_balls(np.vstack(points),np.vstack(normal),r)
    return dict(fixed_common=mx,reoptimized_common=optimal,all_ordered_phase=phase,curvature=kk,weighted_flow=fl,
                diameter_lower=D,finite_ball_margins=balls,surface_minus_original_six=delta,
                maximum_inverse_residual=maxinverse,minimum_sampled_chart_area=minarea,same_new_latitudes=len(rings),
                files=members)


def cost(v,r):
    thickness=max(1.,r*v['curvature'][0],1-min(q['margin'] for q in v['finite_ball_margins'])/r)
    logcur=np.log(thickness);metric=np.log1p(v['fixed_common'][0]);phase=np.log1p(v['all_ordered_phase'][0])
    return float(max(1.5*metric,phase,logcur)+.3*(1.5*metric+phase+logcur)),float(thickness)


def work(groups,bases,F,op,extra):
    available={}
    for k,g in enumerate(groups):
        for i,t in enumerate(g['t']):
            if F.low<t<F.high and (t not in available or len(g['u'])>available[t][0]):
                available[t]=(len(g['u']),k,i)
    ts=np.array(sorted(available))
    desired=np.r_[np.linspace(F.low,F.high,op['work_rings']),op['field_breaks'],op['focus'],extra]
    wanted=np.unique([ts[np.argmin(abs(ts-v))] for v in desired])
    t,u,J=[],[],[]
    for at in wanted:
        n,j,i=available[at];m=min(n,op['work_angles']);ix=np.arange(m)*n//m
        t.extend([at]*m);u.extend(groups[j]['theta'][i,ix]);J.append(bases[j][:,i,ix])
    return np.asarray(t),np.asarray(u),np.concatenate(J,axis=1)


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['model'];out=args.out
    out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns();doc=dict(status='entered',old_LPs=0,old_trials=0,stages=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        groups,parent,tt,speeds=rows(cfg['parent'],args.input/'parent')
        disk=Disk(args.input/'disk',cfg['disk']['field'])
        ref=a.Reference(tt,speeds,disk,op);I=a.Atlas(groups,op);F=w.Fields(op);c=np.zeros(F.size)
        if not ref.left<F.low<F.high<ref.right or not I.edges[1]<F.low<F.high<I.edges[2]:
            raise ValueError('The free coordinates must be confined to the reconstructible interior')
        name='two-moving-material-coordinate-reference.npz'
        doc['fixed_profile']=old.record(out/name,knots=ref.knots,cubic_coefficients=ref.coeff,
            derivative_bounds=ref.bounds,reference_blends=op['reference_blends'],negative_controls=op['negative_controls'],
            pole_time=op['pole_time'],hard_disk_sha256=cfg['disk']['field']['sha256'])
        doc['position_atlas']=old.record(out/'one-two-coordinate-interior-position.npz',t=I.t,
            primary_x=I.coeff[0],primary_y=I.coeff[1],primary_z=I.coeff[2],edges=I.edges,
            harmonics=op['harmonics'],layout=I.chart,inner_clip_start=I.lower,inner_clip_limit=I.upper,
            old_state=cfg['parent']['state']['sha256'])
        doc.update(source_state=cfg['parent']['state'],old_actual=parent['final'],
            old_shared_profile=parent['final_frozen_common'],upper_D=op['parent_D_upper'],phase_clock_input='2a4c real registered material angle')
        save()
        bases=[I.originals(g) for g in groups];small=compact_groups(groups)
        sliced=[B[:,g['ids']][:,:,g['cols']] for g,B in zip(small,bases,strict=True)]
        def review(x):return read(small,sliced,I,F,x,ref,disk,op)
        doc['old_body_on_new_fixed_metric']=read(groups,bases,I,F,c,ref,disk,op,parent_only=True)
        doc['full_atlas_zero']=read(groups,bases,I,F,c,ref,disk,op)
        doc['reference_derivative_fractions']=ref.bound_fractions
        zero=review(c);doc['new_atlas_zero']=zero;current=zero;save()
        for stage,policy in enumerate(op['policies']):
            angles=[v[1][1 if len(v[1])>2 else 0] for v in (current['curvature'],current['fixed_common']) if v[1]]
            t,u,base=work(groups,bases,F,op,angles)
            worker=solve.Step(F,ref,t,u,base,c,op,policy);s=dict(stage=stage,exchanges=[],trials=[],prior=current)
            doc['stages'].append(s);save()
            def checkpoint(dx,log):
                if dx is not None:log['direction']=old.record(out/f'direction-{stage}-{log["exchange"]}.npz',current=c,increment=dx)
                s['exchanges'].append(log);save()
            ds=worker.directions(checkpoint);best=None;prior,budget=cost(current,op['reach'])
            for j,d in enumerate(ds):
                for alpha in op['fractions']:
                    f=alpha
                    while f>alpha/1024 and not F.positive(c+f*d,I.room):f*=.5
                    c1=c+f*d
                    if not F.positive(c1,I.room):continue
                    try:
                        z=review(c1);score,b=cost(z,op['reach'])
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        s['trials'].append(dict(exchange=j,requested_fraction=alpha,fraction=f,exception=repr(exc)));save();continue
                    s['trials'].append(dict(exchange=j,requested_fraction=alpha,fraction=f,actual=z,score=score,budget=b));save()
                    if z['weighted_flow'][0]<=0 or b>budget+1e-8 or score>=prior-1e-7:continue
                    if best is None or score<best[0]:best=(score,c1.copy(),z,j,f)
            if best is not None:_,c,current,j,fr=best;s['selected']=[j,fr]
            else:s['selected']=None
            s['state']=old.record(out/f'two-material-coordinates-after-stage-{stage}.npz',controls=c)
            save()
        cert=F.exact_certificate(c,I.room)
        if not(cert['positive_degree_one'] and cert['whole_origin_control_pass']):raise ValueError('Full dyadic coefficient proof failed')
        doc['certificate']=cert;doc['state']=old.record(out/'two-coordinate-whole-position-state.npz',controls=c,
            model=json.dumps(op,sort_keys=True),frozen_reference=doc['fixed_profile']['sha256'],
            atlas=doc['position_atlas']['sha256'],parent=cfg['parent']['state']['sha256'])
        save();doc['final']=read(groups,bases,I,F,c,ref,disk,op,out)
        doc['scope']='The positive registered target was fixed before the new solves. Inverse material coordinates and six spatial jets refer to one position. Radius and registration use the stated dyadic control proof. Metric, curvature and ordered normal readouts are sampled. Original 2a4c remains a separate object.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
