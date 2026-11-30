"""Two independent capacity meshes and one full Cartesian update on the original fixed eight-angle material."""
import argparse,json
from pathlib import Path
from fractions import Fraction
from copy import copy
from scipy import sparse
import numpy as np
from scipy.optimize import linprog
from r937_implicit_capacity_derivatives_on_the_original_fixed_eight_angle_metric import Material,cells,Capacity
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Dense,Local,rows
from r937_release_the_two_cartesian_sides_in_material_arclength import PositiveMeridian,TerminalObserver,LEFT,HIGH
from r937_global_compatible_projection_of_material_tangent_frames import Surface
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import pair_data,pair_values,centres
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_curvature_and_two_ordered_contact_derivatives import Cloud
from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import TAU2
from r937_repair_the_actual_bvp_contact_and_curvature import put,costs
from r937_solve_the_closed_angular_form_and_deform_the_retained_seventeen_step_shape import batches


class Combined:
    """Shared global shape coordinates plus local columns at the actual limiting pairs."""
    def __init__(self,base,clock,charts):
        self.cap=base;self.w=base.w;self.global_field=Surface(base,clock,14);self.local=Local(base,charts)
        self.ng=len(self.global_field.q);self.q=np.zeros((self.ng+len(self.local.q),3))
    def with_q(self,q):
        s=copy(self);s.q=np.asarray(q).reshape(self.q.shape);return s
    def basis(self,t,p):
        return np.concatenate((self.global_field.basis(t,p),self.local.basis(t,p)),axis=-1)
    def sparse_basis(self,t,p):
        b=self.global_field.sparse_basis(t,p);piece=[[] for _ in b]
        for i in range(0,len(t),128):
            r=self.local.basis(t[i:i+128],p[i:i+128])
            for j,col in enumerate(piece):col.append(sparse.csr_matrix(r[:,j]))
        return [sparse.hstack((u,sparse.vstack(v)),format='csr') for u,v in zip(b,piece,strict=True)]
    def apply(self,t,p):
        Y=self.global_field.with_q(self.q[:self.ng]).apply(t,p)
        return self.local.with_q(self.q[self.ng:]).add(t,p,Y)
    def field(self,t,p):return self.cap.field(t,p)+self.apply(t,p)


def jac(cap,B):
    k=B[1].shape[1];mod=[];profile=[];trace=[]
    for l in range(0,k,5):
        r=min(k,l+5);b=np.stack((B[1][:,l:r].toarray(),B[2][:,l:r].toarray()),axis=1)
        dT=(b[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]).reshape(len(b),2,3,3*(r-l))
        v,z,a=cap.variation(dT);mod.append(v);profile.append(z);trace.append(a)
    return np.concatenate(mod),np.column_stack(profile),np.column_stack(trace)


def applied(B,q):
    return np.stack([x@q for x in B],axis=1)


def check(grid,m,cap,B,J,Q):
    result=[]
    for seed in (2341,9227):
        d=np.random.default_rng(seed).normal(size=Q.shape);d/=np.linalg.norm(d)
        dy=applied(B,d);v=J[0]@d.ravel();z=J[1]@d.ravel();aa=J[2]@d.ravel();one=[]
        for h in (1.e-5,2.5e-6):
            plus=Capacity(grid,cap.Y+h*dy,m);minus=Capacity(grid,cap.Y-h*dy,m)
            vm=(np.log(plus.B)-np.log(minus.B))/(2*h);zm=(plus.res-minus.res)/(2*h)
            if plus.hard_angles['twist_winding']!=minus.hard_angles['twist_winding']:
                raise ArithmeticError('actual signed perturbations changed the selected hard angular winding')
            da=(plus.trace-minus.trace)/(2*h)
            one.append([h,float(abs(vm-v)/max(1.,abs(v))),float(np.linalg.norm(zm-z)/max(1.,np.linalg.norm(z))),
                        float(np.linalg.norm(da-aa)/max(1.,np.linalg.norm(aa)))])
        result.append(dict(seed=seed,probes=one,passes=max(one[-1][1:])<5.e-4))
    return result


def direction(F,cap_data,geometry,trust,geom_goal):
    A=[];b=[]
    for cap,J0,J1,Jh in cap_data:
        # One shared upper bound on absolute pointwise conformal-profile error and modulus discrepancy.
        use=np.unique(np.r_[np.argsort(cap.res)[:150],np.argsort(cap.res)[-150:]])
        v=np.r_[cap.res[use],np.log(cap.B/cap.mat.B),cap.trace]
        W=np.vstack((J1[use],J0,Jh))
        for sg in (-1,1):
            A.append(np.column_stack((sg*W,-np.ones(len(v)))));b.append(-sg*v)
    for name,val,W in geometry:
        if name=='gram':bound=np.full(len(val),np.max(val)+.003)
        elif name=='limiting':bound=np.full(len(val),geom_goal)
        else:bound=np.maximum(0,val)+2.e-5
        A.append(np.column_stack((W,np.zeros(len(val)))));b.append(bound-val)
    z=linprog(np.r_[np.zeros(F.q.size),1.],A_ub=np.vstack(A),b_ub=np.concatenate(b),
              bounds=[(-trust,trust)]*F.q.size+[(0,None)],method='highs')
    return (z.x[:-1].reshape(F.q.shape) if z.success else None),dict(status=z.message,optimum=float(z.fun) if z.success else None)


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run','radius_sha','out'):
        ap.add_argument(k,type=str if k=='radius_sha' else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,finite_only=True,models=[],trials=[],chosen=None,certified_whole_metric=False,
               certified_whole_reach=False,full_hard_boundary_registration=False)
    try:
        W=restore(a,a.radius_sha);m=Material();labels,Y,t,p,gap=W.survey(12,128);base=W.registered
        obs=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        phases=np.linspace(0.,np.pi,11);old,sw=measure(base,obs,phases)
        R=max(float(TAU2)**.5,max(x['tau'] for x in sw));ut,ix=np.unique(t,return_inverse=True)
        mapping=tuple(q[ix] for q in target(ut,np.zeros(3)));big=Dense((t,p),Y,mapping,R)
        lim,diag=sampled_limit(big)
        ctl=PositiveMeridian(LEFT,HIGH,10,np.unique(np.r_[obs[0].t,obs[1].t]))
        source_index={v:i for i,v in enumerate(labels)}
        known=[]
        for b in W.radius_already_tested:
            if b['reject']:
                x,y=(tuple(map(Fraction,b[k])) for k in ('source','target'))
                known.append((source_index[x],source_index[y],b['reflected'],b['sign'],0.))
        known=[(*z[:4],value) for z,value in zip(known,pair_values(Y,known,R),strict=True)]
        # Both separated natural contact bands supply local spatial degrees of freedom.
        charts=[]
        for z in sorted(known,key=lambda a:-a[-1]):
            for i in z[:2]:
                ti,phi=t[i],p[i];width=min(.019/big.m[i],.9*(ti-LEFT),.9*(HIGH-ti));angle=min(.45,.1/big.D[i])
                if width<=1e-7:continue
                if any(abs(ti-v[0])<.55*width and abs((phi-v[1]+np.pi)%(2*np.pi)-np.pi)<.5*angle for v in charts):continue
                charts.append((float(ti),float(phi),float(width),float(angle)))
        if not charts:charts=centres(big,lim)[:2]
        F=Combined(base,ctl,charts);state.update(actual_input_steps=W.number,original_dense=big.stats,original_limiting=diag,
                                           original_physical=costs(old),original_receipts=W.receipt)
        data=[];prep=[]
        for nr,nj,off in ((32,48,.19),(47,65,.63)):
            grid=cells(nr,nj,off,list(W.parent.base.model.edges)+[h for t0,_,dt,_ in charts for h in (t0-dt,t0,t0+dt)])
            t0,p0=grid[3].T;y=batches(base,t0,p0);B=F.sparse_basis(t0,p0)
            cap=Capacity(grid,y,m)
            row=dict(mesh=[nr,nj,off],actual_triangles=len(t0),before=cap.summary(),directions=[])
            state['models'].append(row);put(a.out/'summary.json',state)
            J=jac(cap,B);tests=check(grid,m,cap,B,J,F.q);row['directions']=tests
            put(a.out/'summary.json',state)
            if not all(x['passes'] for x in tests):raise ArithmeticError('implicit physical Dirichlet derivative mismatch')
            data.append((cap,*J));prep.append((grid,B,cap));np.savez_compressed(a.out/f'capacity-{nr}-{nj}.npz',
                chi=cap.chi,period=cap.B,profile=cap.res,coords=cap.coords,modulus_jacobian=J[0],profile_jacobian=J[1],hard_angular_residual=cap.trace,hard_angular_jacobian=J[2])
        geo=rows(F,big);val,J=pair_data(F,big,lim+known);geo.append(('limiting',val,J))
        for g in obs:
            for phase in (0.,np.pi/2,np.pi):
                c=Cloud(g,F,phase);geo.extend(c.rows(12))
                if phase==0:geo.extend(Swept(c).rows(12))
        winners=[]
        for trust in (.004,.014,.035):
            q,report=direction(F,data,geo,trust,lim[0][4]-.0004)
            state['trials'].append(dict(trust=trust,lp=report,lines=[]));ls=state['trials'][-1]['lines']
            if q is None:continue
            local=[applied(B,q) for grid,B,v in prep]
            dense_increment=np.concatenate([F.with_q(q).apply(t[k:k+256],p[k:k+256]) for k in range(0,len(t),256)])
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                proposed=[Capacity(grid,cap.Y+alpha*z,m).summary() for (grid,B,cap),z in zip(prep,local,strict=True)]
                rec=dict(scale=alpha,actual_capacity=proposed);ls.append(rec)
                def hard(s):
                    h=s['angular_boundary']
                    return max(h['inlet_angular_trace_max'],h['outlet_angular_trace_max'])
                def merit(s):return max(abs(s['log_modulus_error']),s['profile_peak'],hard(s))
                if not all(v['range_ok'] and merit(v)<merit(oldc.summary()) and v['profile_rms']<oldc.summary()['profile_rms']
                           and v['profile_peak']<=oldc.summary()['profile_peak']+.0002
                           and hard(v)<=hard(oldc.summary())+.0002
                           and v['angular_boundary']['conjugate_differential_rms']<=oldc.hard_angles['conjugate_differential_rms']+.0002
                           for v,(oldc,*_) in zip(proposed,data,strict=True)):continue
                field=F.with_q(alpha*q);ob,ss=measure(field,obs,phases);R1=max(float(TAU2)**.5,max(w['tau'] for w in ss))
                ys=Y+alpha*dense_increment;d=Dense((t,p),ys,mapping,R1);active,info=sampled_limit(d)
                observed=pair_values(ys,known,R1);prior=np.asarray([k[-1] for k in known])
                rec.update(full=costs(ob),dense=d.stats,actual_limiting=info,original_source_ratios=observed.tolist())
                if np.any(observed>prior+2e-5):continue
                if (active[0][4]>lim[0][4]-2e-5 or d.stats['curvature']>max(1.,big.stats['curvature'])+1e-7
                    or d.stats['eta']>big.stats['eta']+.002 or d.stats['rms']>big.stats['rms']+.0005):continue
                if not all(z['eta']<=w['eta']+.002 and z['rms']<=w['rms']+.0005 and z['k']<=max(1.,w['k'])+1e-7 and z['ball']>=min(-1e-10,w['ball']) and z['held']>=.3*z['D']
                           for z,w in zip(ob,old,strict=True)):continue
                if not all(z['k']<=max(1.,w['k'])+1e-7 and z['ball']>=min(-1e-10,w['ball']) for z,w in zip(ss,sw,strict=True)):continue
                winners.append((max(map(merit,proposed)),trust,alpha,(alpha*q).copy(),rec))
            put(a.out/'summary.json',state)
        if winners:
            _,trust,alpha,q,rec=min(winners,key=lambda v:v[0])
            state['chosen']=dict(trust=trust,scale=alpha,physical=rec)
            np.savez(a.out/'capacity-spatial-update.npz',q=q,nodes=ctl.nodes,knots=ctl.columns.t,
                     speed_hermite=ctl.speed.c,angular_count=14,global_rows=F.ng,local_centres=np.asarray(charts))
        state['complete']=True
    except Exception as exc:
        state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),source=state.get('actual_input_steps'),
            work=[v['before'] for v in state['models']],accept=state['chosen']),separators=(',',':')),flush=True)

if __name__=='__main__':main()
