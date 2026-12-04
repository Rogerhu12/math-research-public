"""Join the exact nonround polar disk to the larger registered negative shoulder along two signed, unit-speed meridians."""
import hashlib
import r938_join_the_actual_nonround_positive_disk_to_the_larger_negative_waist_with_one_shared_simple_curvature_turn as join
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
        print('TWO_HARD_ENDS_SHARED_TURN',k,json.dumps(plain(v),allow_nan=False),flush=True)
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
        def model(design,held):
            cap=join.PolarCap(d['S'],d['h'],design['cut'])
            sw=design['switch']
            if held:
                x=(np.arange(d['held_points'])+.287)/d['held_points']
                order=d['held_order']
            else:
                x=np.linspace(0,1,d['work_points'])
                order=d['work_order']
            x=np.unique(np.r_[0,1,x,sw+np.array([-.003,-.0001,0,.0001,.003])])
            return join.AnnularArc(*donors,d['r'],d['turn_controls'],d['clock_controls'],x,order,cap,sw)
        def read(D,p,g,held):
            A=D.physical(p);r=D.r;cap=D.cap
            shift=.281 if held else 0.
            ntheta=d['cap_held_angles'] if held else d['cap_work_angles']
            ub=np.unique(np.r_[2*np.pi*(np.arange(ntheta)+shift)/ntheta,np.arange(4)*np.pi/2])
            beta=np.r_[0.,cap.alpha*(np.arange(1,d['cap_radii'])-(.317 if held else 0.))/d['cap_radii'],cap.alpha]
            Xc,Nc=cap.points(beta[:,None],ub[None,:],p[1])
            # Store the pole once. Repeated tags at a geometrically identical point are not distinct ball targets.
            Xc=np.vstack((Xc[0,:1],Xc[1:].reshape(-1,3)));Nc=np.vstack((Nc[0,:1],Nc[1:].reshape(-1,3)))
            hardcap=tuple(np.vstack((a,b)) for a,b in zip(g,(Xc,Nc)))
            X,N=signed.world(A,p[1],hardcap);balls=signed.balls(X,N,r)
            minP=np.min(A['P']);minPoverR=np.min(A['P']/A['rho'])
            q=join.all_quarters(A,r) if minP>.000001 else np.full((4,len(D.x)),1e5)
            eq=A['endpoint_residual']
            endell=A['ell'][-1]-ellhard;sn=A['n']
            coeff_bad=max(0.,-np.min(A['turn_controls'][:,D.tail]),-np.min(A['omega_controls']))
            wrong=float(np.max(np.where(A['K']>0,np.maximum(0,-np.prod(sn,axis=1)),0)))
            shape=r*max(np.max(abs(sn)),np.max(abs(A['ell'])),1/(cap.S*cap.h))-1
            radius=np.linalg.norm(X,axis=1).max()
            norm_quarter=np.array([1,r,1,r])[:,None]*q
            score=max(20*np.max(abs(eq)),shape,coeff_bad,wrong,.04-minP,radius/r-5,
                    np.max(norm_quarter),max(z['penetration']/r for z in balls))
            j=np.argmax(q,axis=1)
            m=dict(annular_length=p[0],pole_to_shoulder_length=p[0]+cap.S*cap.alpha,H=p[1],r=r,
                S=cap.S,h=cap.h,cut=cap.alpha,switch=D.switch,minimum_P=minP,minimum_P_over_rho=minPoverR,
                endpoint_residual=eq,core_n_residual=sn[0]-cap.n,core_angle_residual=A['theta'][0]-cap.th,
                core_ell_residual=A['ell'][0]-cap.K/cap.n,core_metric_residual=[A['P'][0]-cap.P,A['v'][0]-cap.v,A['K'][0]-cap.K],
                hard_n_residual=sn[-1]-nend,hard_ell_residual=endell,hard_K_residual=A['K'][-1]-Kj,
                b_spline_sign_violation=coeff_bad,positive_K_wrong_sign_product=wrong,measured_r_kappa_minus_one=shape,
                gauss_product_error=np.max(abs(sn*A['ell']-A['K'][:,None])),quarter_max=q.max(axis=1),quarter_peak_x=D.x[j],
                quarter_peak_K=A['K'][j],axis_n_extrema=[sn.min(axis=0),sn.max(axis=0)],
                sampled_max_radius=radius,radius_over_r=radius/r,balls=balls,contact_cloud_size=len(X),merit=score)
            return A,q,m
        def snapshot(index,label,D,p,A,q,extra):
            return archive(f'positive-disk-to-larger-negative-shoulder-{index:02}-{label}.npz',
                    parameters=p,cap=[D.cap.S,D.cap.h,D.cap.alpha],r=D.r,H=p[1],
                    shoulder_X=ends,shoulder_theta=theta,shoulder_n=nend,shoulder_ell=ellhard,shoulder_metric=[Pj,vj,Kj],
                    real_quarters=q,**A,**extra)
        for index,design in enumerate(d['initial_designs']):
            D=model(design,False);p=D.seed(design['length'],design['H'],design['heading_bends'],design['clock'])
            case=dict(index=index,design=design,steps=[])
            doc['cases'].append(case)
            if index==0:
                ray=np.sin(np.arange(D.V)+.538);ray/=np.linalg.norm(ray);h=2e-7
                qa=D.evaluate(p+h*ray);qb=D.evaluate(p-h*ray);qc=D.evaluate(p)
                err=np.max(abs((qa['eq']-qb['eq'])/(2*h)-qc['deq']@ray))
                e2=abs((qa['ineq']-qb['ineq'])/(2*h)-qc['dineq']@ray)
                check=dict(terminal=err,family=[np.max(t) for t in np.split(e2,np.cumsum(qc['cuts'])[:-1])])
                doc['directional_checks']=check;emit('Jacobian',check);save()
                if err>1e-5:raise ValueError('Both true end positions and the two radius derivatives disagree')
            for step,opt in enumerate(d['first_passes']):
                orig=p.copy();p,diag=join.fit(D,p,*opt)
                A,q,m=read(D,p,hard,False)
                obj=snapshot(index,'work'+str(step),D,p,A,q,dict(source_parameters=orig,direction=p-orig))
                case['steps'].append(dict(solver=diag,measures=m,object=obj));save()
            # Register a fully independent grid for every geometry, including all failed endpoints.
            held=model(design,True);A,q,hmeas=read(held,p,heldhard,True)
            obj=snapshot(index,'independent',held,p,A,q,{})
            case['independent']=dict(measures=hmeas,object=obj);save()
            pool.append((m['merit'],index,D,p.copy()))
            emit('case',dict(index=index,**hmeas,object=obj))
        doc['selected_physical']=[]
        for _,index,D,p in sorted(pool,key=lambda row:row[0])[:d['refine_count']]:
            selection=joint.select_physical_constraints(D,p,hard,d['pair_count'])
            startp=p.copy();A,q,old=read(D,p,hard,False)
            trial,diag=join.fit(D,p,*d['physical_pass'])
            delta=trial-p;measured=[];bestscore=old['merit']
            if np.linalg.norm(delta)>1e-12:
                for fac in [1.,.55,.23,.075]:
                    v=startp+fac*delta;aa,qq,mm=read(D,v,hard,False)
                    measured.append(dict(factor=fac,merit=mm['merit'],endpoint_residual=mm['endpoint_residual'],quarter=mm['quarter_max']))
                    if mm['merit']<bestscore-1e-9:bestscore=mm['merit'];p=v
            held=model(d['initial_designs'][index],True);A,q,m=read(held,p,heldhard,True)
            obj=snapshot(index,'physical-independent',held,p,A,q,dict(source_parameters=startp,direction=delta))
            doc['selected_physical'].append(dict(index=index,solver=diag,selection=selection,initial=old,trial_rows=measured,
                accepted=bool(np.max(abs(p-startp))>0),independent=m,object=obj))
            emit('physical',dict(index=index,**m,object=obj));save()
        doc['status']='complete';save();emit('counts',dict(new_two_hard_end_geometries=len(pool),new_physical_directions=len(doc['selected_physical'])))
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
