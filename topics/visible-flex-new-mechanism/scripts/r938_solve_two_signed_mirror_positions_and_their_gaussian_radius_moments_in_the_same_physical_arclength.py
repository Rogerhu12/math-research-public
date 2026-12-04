"""Jointly restore both signed mirror displacements, their polar clock, and the physical normal-ball budgets."""
import hashlib
import itertools
import r938_change_two_actual_signed_turn_rates_and_the_complete_polar_metric_in_one_physical_arclength as joint
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
import r938_construct_both_signed_mirror_meridians_and_their_common_signed_gauss_radius_for_the_larger_marked_waist as signed


def plain(o):
    if isinstance(o,dict):return {k:plain(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [plain(v) for v in o]
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    return o


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());arena=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    d=cfg['operator'];start=time.perf_counter_ns()
    doc=dict(status='entered',cases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'next.json';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,v):
        print('COMMON_ARCLENGTH_SIGNED_DISK',k,json.dumps(plain(v),allow_nan=False),flush=True)
    def archive(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        return dict(name=p.name,bytes=p.stat().st_size,sha256=sha)
    try:
        with np.load(arena/d['restart']) as f:
            frame=f['frame'];lmn=f['shape_lmn'];Pj,vj,ppj,qj=f['metric']
            W=f['native_six_physical_jets'];registered=f['registered_six_physical_jets'];ns=frame.shape[1]
            if ns!=16384 or abs(qj-.22)>1e-11 or len(registered)!=6:raise ValueError('Unexpected source register')
            j=np.array([0,ns//4]);i=np.arange(2);T=frame[1,j];X=frame[0,j]
            ends=np.column_stack((X[i,i],X[:,2]));theta=np.arctan2(T[:,2],-T[i,i])
            Kj=-ppj/Pj;ellhard=lmn[0,j];nend=Kj/ellhard
            initial=dict(Pj=Pj,vj=vj,Kj=Kj,ends=ends,theta=theta,raw_lmn=lmn[:,j],target_n=nend,
                raw_axis_normal=-frame[3,j],frame_axis_shape_product=lmn[0,j]*lmn[2,j],angular_mirror_frame_error=np.abs(W[2,j]-Pj*frame[2,j]).max())
        clouds=[[],[]];heldcloud=[[],[]]
        for z in d['cloud_stations']:
            with np.load(arena/f'larger-shoulder-16384-station-{z:03}.npz') as f:
                for ix,k in enumerate((0,3)):
                    data=f['frame'][k]*(1 if ix==0 else -1)
                    clouds[ix].append(data[::d['cloud_stride']])
                    heldcloud[ix].append(data[d['held_offset']::d['held_stride']])
        hard=tuple(np.vstack(g) for g in clouds);heldhard=tuple(np.vstack(g) for g in heldcloud)
        doc['hard_source']=initial;emit('hard',initial);save()
        donors=(ends,theta,nend,Pj,vj,Kj)
        pool=[]
        def model(r,x,order):
            return joint.CommonArc(*donors,r,d['turn_controls'],d['clock_controls'],x,order)
        def read(D,p,g,site):
            A=D.physical(p);ee=A['endpoint_residual'];minratio=np.min(A['P'][1:]/A['rho'][1:])
            qw=signed.quarter(A,D.r) if minratio>0 else np.full((4,len(D.x)-1),1e5)
            X,N=signed.world(A,p[1],g);ball=signed.balls(X,N,D.r)
            shape=D.r*max(abs(A['n']).max(),abs(A['ell']).max())-1
            cross=np.max(np.where(A['K']>1e-9,np.maximum(-np.prod(A['n'],axis=1),0),0))
            positive_loss=max(0,1e-5-minratio)
            radius=float(np.max(np.linalg.norm(X,axis=1)))
            weights=np.array([1,D.r,1,D.r])[:,None]
            score=max(20*abs(ee).max(),shape,cross,positive_loss,radius/D.r-5,
                      float(np.max(weights*qw)),max(t['penetration']/D.r for t in ball))
            rec=dict(grid=site,R=p[0],H=p[1],r=D.r,terminal_residual=ee,signed_n_range=[A['n'].min(axis=0),A['n'].max(axis=0)],
                signed_ell_range=[A['ell'].min(axis=0),A['ell'].max(axis=0)],signed_K_range=[A['K'].min(),A['K'].max()],
                minimum_radius_over_arclength=minratio,actual_shape_excess=shape,opposite_branch_defect=cross,
                quarter_max=qw.max(axis=1),quarter_worst_rho=A['rho'][1:][np.argmax(qw,axis=1)],
                ordered_balls=ball,source_radius=radius,source_radius_over_r=radius/D.r,merit=score,
                hard_n_difference=A['n'][-1]-nend,hard_ell_difference=A['ell'][-1]-ellhard,
                maximum_gauss_product_error=float(np.max(abs(A['n']*A['ell']-A['K'][:,None]))))
            return A,qw,rec
        def snapshot(index,where,p,A,four,r,extra):
            return archive(f'new-joint-signed-physical-pair-{index:02}-{where}.npz',parameters=p,r=r,R=p[0],H=p[1],
                          hard_X=ends,hard_theta=theta,hard_n=nend,hard_ell=ellhard,hard_metric=[Pj,vj,ppj,Kj],
                          quarter=four,**A,**extra)
        for index,design in enumerate(d['initial_designs']):
            r=design['r'];D=model(r,np.linspace(0,1,d['work_points']),d['work_order'])
            p=D.seed(*design['initial_LH'],design['heading_bends'],design['interior_clock'])
            q=D.evaluate(p)
            if index==0:
                direction=np.sin(np.arange(D.V)+.59);direction/=np.linalg.norm(direction);step=2e-7
                qa=D.evaluate(p+step*direction);qb=D.evaluate(p-step*direction)
                err=max(abs((qa['eq']-qb['eq'])/(2*step)-q['deq']@direction))
                e2=max(abs((qa['ineq']-qb['ineq'])/(2*step)-q['dineq']@direction))
                doc['joint_direction_crosscheck']=dict(terminal_jac_absolute_error=err,inequality_jac_absolute_error=e2)
                emit('Jacobian',doc['joint_direction_crosscheck'])
                if err>1e-5:raise ValueError('Joint metric and endpoint Jacobian failed its independent test')
            case=dict(index=index,initial=design,steps=[]);doc['cases'].append(case)
            for step,options in enumerate(d['first_passes']):
                p,diag=joint.optimize(D,p,*options)
                A,four,rec=read(D,p,hard,'work')
                obj=snapshot(index,'work'+str(step),p,A,four,r,{})
                case['steps'].append(dict(solver=diag,measures=rec,object=obj));save()
            pool.append((case['steps'][-1]['measures']['merit'],index,D,p.copy()))
            emit('case',dict(index=index,**rec))
        doc['refinements']=[]
        for initial_score,index,D,p in sorted(pool,key=lambda zz:zz[0])[:d['refine_count']]:
            ref=dict(index=index,physical_stages=[]);doc['refinements'].append(ref)
            previous=None
            for stage,opt in enumerate(d['physical_passes']):
                sel=joint.select_physical_constraints(D,p,hard,d['pair_count'])
                state=(np.round(p,12).tobytes(),str(sel),tuple(opt))
                if previous==state:break
                previous=state
                startp=p.copy();trial,diag=joint.optimize(D,p,*opt)
                A0,q0,before=read(D,p,hard,'work');accepted=False;rows=[]
                direction=trial-startp
                if np.linalg.norm(direction)>1e-10:
                    for fac in [1.,.55,.23,.075]:
                        cand=startp+fac*direction
                        A,four,rec=read(D,cand,hard,'work')
                        rows.append(dict(factor=fac,merit=rec['merit'],terminal_residual=rec['terminal_residual'],quarter=rec['quarter_max']))
                        if rec['merit']<before['merit']-1e-9:
                            accepted=True;p=cand;break
                A,four,rec=read(D,p,hard,'work')
                obj=snapshot(index,'physical'+str(stage),p,A,four,D.r,dict(direction=direction,source_parameters=startp))
                ref['physical_stages'].append(dict(selection=sel,first=before,rows=rows,accepted=accepted,output=rec,solver=diag,object=obj));save()
                if not accepted:break
            held=model(D.r,(np.arange(d['held_points'])+.287)/d['held_points'],d['held_order'])
            A,q,metrics=read(held,p,heldhard,'independent')
            obj=snapshot(index,'held',p,A,q,D.r,{})
            ref['held']=dict(measures=metrics,object=obj);emit('held',dict(index=index,**metrics,object=obj));save()
        doc['status']='complete';save()
        emit('counts',dict(joint_cases=len(pool),independent=len(doc['refinements'])))
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
