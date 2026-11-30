"""Convex whole-angular registration and physical Gram updates constrained by the actual ordered bad pairs."""
import argparse,json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
from r937_recover_the_actual_twenty_steps_and_rejected_witnesses import Twenty
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import atoms,pair_data,pair_values
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Dense
from r937_global_compatible_projection_of_material_tangent_frames import Surface,Geometry,collocation,row
from r937_release_the_two_cartesian_sides_in_material_arclength import PositiveMeridian,TerminalObserver,LEFT,HIGH
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap,Registered,sampled,normalized
from r937_solve_the_closed_angular_form_and_deform_the_retained_seventeen_step_shape import batches,stat,serial_sweep
from r937_minimax_angular_registration_by_the_two_true_spectral_cones import solve_angular
from r937_whole_cartesian_minimax_steps_from_five_global_updates import directions,minimax,selected_physical
from r937_continue_real_contact_and_fold_with_time_eliminated import measure,strict
from r937_repair_the_actual_bvp_contact_and_curvature import costs,put
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import TAU2


def transform(seq,f,map_rows=False):
    P=f[:,2];u=-f[:,1]/P;v=1/P
    a=-(f[:,3]+2*f[:,4]*u+f[:,5]*u*u)/P
    b=-(f[:,4]+f[:,5]*u)*v/P;c=-f[:,5]*v*v/P
    mul=row if map_rows else lambda w,X:w[:,None]*X
    p,t,h,tt,th,hh=seq
    return [p,t+mul(u,h),mul(v,h),tt+mul(2*u,th)+mul(u*u,hh)+mul(a,h),
            mul(v,th+mul(u,hh))+mul(b,h),mul(v*v,hh)+mul(c,h)]


def details_after_registration(Y,t,w,S,chart,p):
    f=chart.forward(t,p);y=np.stack(transform([Y[:,j] for j in range(6)],f),axis=1)
    return Geometry(y,t,w*f[:,2]),transform(S,f,True)


def evaluated_cone(tab,chart):
    res=[]
    for y,t,p,w,s,S in tab:
        ep=chart.forward(t,p);z=normalized(y,s,ep)
        res.append(stat(z,w*s['m']*s['D']*ep[:,2]))
    return res


def broad(Y,t,p,chart,mapping):
    f=np.concatenate([chart.forward(t[k:k+300],p[k:k+300]) for k in range(0,len(t),300)])
    s=dict(zip(('c','m','D'),mapping,strict=True))
    e=normalized(Y,s,f)
    return stat(e,f[:,2])


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','out'):
        ap.add_argument(k,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,input=46339739008,physical_steps=20,branches=[],whole_reach=False,whole_same_metric=False)
    try:
        F=Twenty(a);labels,Y,t,p,replay=F.survey(12,128);ids={v:i for i,v in enumerate(labels)}
        g=[TerminalObserver(8,37,False,F.end),TerminalObserver(10,47,True,F.end)]
        phase=np.linspace(0.,np.pi,11);old,sweep=measure(F.registered,g,phase)
        r=max(float(TAU2)**.5,max(s['tau'] for s in sweep))
        u,ix=np.unique(t,return_inverse=True);mapping=tuple(x[ix] for x in target(u,np.zeros(3)))
        actual=Dense((t,p),Y,mapping,r)
        clock=PositiveMeridian(LEFT,HIGH,16,np.unique(np.r_[g[0].t,g[1].t]));N=22
        empty=AngularMap(clock,N);spatial=Surface(F.registered,clock,N)
        tab=[];all_data=[]
        for j,gg in enumerate(g):
            rt,rp,w=collocation(clock,gg.t,48+11*j,.341 if j==0 else .689)
            y=batches(F.registered,rt,rp);s=sampled(y,rt)
            tab.append((y,rt,rp,w,s,spatial.sparse_basis(rt,rp)));all_data.append((s,rt,rp))
        # Include the metrics at real dense peaks and at both actual endpoints of certified earlier violations.
        pool=atoms(actual)
        fixed=[]
        for z in F.bad:
            i,j=[ids[tuple(map(Q,z[tag]))] for tag in ('source','target')]
            for v,h in ((i,j),(j,i)):
                for sign in (-1,1):fixed.append((v,h,int(z['reflected']),sign,0.))
        pool=fixed+pool;index=set()
        for i,j,*_ in pool:index.update((i,j))
        index.update(np.argsort(np.max(np.abs(actual.e),axis=1))[-65:])
        hull=np.array(sorted(index),int);hot=sampled(Y[hull],t[hull]);all_data.append((hot,t[hull],p[hull]))
        state.update(unregistered_full=costs(old),unregistered_dense=actual.stats,replay=replay,
                     confirmed17_labels=F.bad)
        put(a.out/'summary.json',state)
        solutions,record=solve_angular(all_data,empty);state['initial_cone']=record
        initial=[(max(v['eta'] for v in evaluated_cone(tab,empty)),empty)]
        initial.extend((max(v['eta'] for v in evaluated_cone(tab,AngularMap(clock,N,q))),AngularMap(clock,N,q))
                       for _,q in solutions)
        initial.sort(key=lambda s:s[0]);chart=initial[0][1]
        # Record a new material registration separately from any physically new shape.
        pure=Registered(F.registered,chart);reg_old,reg_sw=measure(pure,g,phase)
        state.update(broad_before=broad(Y,t,p,empty,mapping),broad_registered=broad(Y,t,p,chart,mapping),
            pure_complete_replay=costs(reg_old),pure_dense_grids=evaluated_cone(tab,chart),
            pure_swept=serial_sweep(reg_sw),pure_changes_physical_image=False)
        np.savez(a.out/'registration-on-input.npz',q=chart.q,nodes=clock.nodes,knots=clock.columns.t,
                 speed_hermite=clock.speed.c,angular_count=N)
        put(a.out/'summary.json',state)
        M=[];S=[]
        for y,rt,rp,w,s,basis in tab:
            z,b=details_after_registration(y,rt,w,basis,chart,rp);M.append(z);S.append(b)
        val,J=pair_data(spatial,actual,pool)
        phys,_=selected_physical(spatial,g)
        phys.append(('certified_endpoint_and_dense_pair',val,J))
        U,brief=directions(M,S,r,phys)
        # Add true pair-removal directions with their two endpoints and both reflected signs held on the actual shape.
        extra=[]
        for threshold in (-.20,.02):
            use=val>threshold
            if not use.any():continue
            A=J[use];rhs=-np.maximum(val[use]+.05,0.)
            H=A@A.T;ridge=max(1.e-9,5e-5*np.diag(H).max())
            step=A.T@np.linalg.solve(H+ridge*np.eye(len(H)),rhs)
            if np.max(abs(step))>1.e-10:
                step*=min(1.,.04/max(1e-12,np.linalg.norm(step.reshape(-1,3),axis=1).max()))
                extra.append(step)
        if extra:U=np.column_stack([U,*extra])
        state['spatial_modes']=brief
        # These are geometry-only inequalities on the physical raw sites. The active density is only a label change.
        best=None;win=None
        for trust in (.008,.024,.045):
            dq,rep=minimax(U,M,S,r,phys,trust);dq=dq.reshape(spatial.q.shape)
            branch=dict(trust=trust,model=rep,tests=[]);state['branches'].append(branch)
            dy=[np.stack([b@dq for b in B],axis=1) for _,_,_,_,_,B in tab]
            dgrid=[]
            for k in range(0,len(t),300):
                dgrid.append(np.stack([b@dq for b in spatial.sparse_basis(t[k:k+300],p[k:k+300])],axis=1))
            dgrid=np.concatenate(dgrid)
            best_short=[]
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                y=Y+alpha*dgrid;v=Dense((t,p),y,mapping,r)
                z=pair_values(y,pool,r)
                raw=[(old_y+alpha*d,rt,rp,w,sampled(old_y+alpha*d,rt),B)
                     for (old_y,rt,rp,w,_,B),d in zip(tab,dy,strict=True)]
                dense=evaluated_cone(raw,chart);tr=dict(scale=alpha,cached_chart=dense,
                    dense_raw=v.stats,max_original_and_active_pairs=float(z.max()))
                branch['tests'].append(tr)
                if (v.stats['ball_defect']>actual.stats['ball_defect']+1e-7 or
                    v.stats['curvature']>max(1.,actual.stats['curvature'])+1e-7 or z.max()>val.max()+1e-7):continue
                baseline=state['pure_dense_grids']
                if all(j['eta']<k['eta'] and j['rms']<k['rms'] for j,k in zip(dense,baseline,strict=True)):
                    best_short.append((max(j['eta'] for j in dense),alpha,tr,raw,y))
            for _,alpha,tr,raw,y in sorted(best_short,key=lambda z:z[0])[:1]:
                cand=spatial.with_q(alpha*dq)
                fixed_hot=sampled(y[hull],t[hull]);inputs=[(s,rt,rp) for _,rt,rp,_,s,_ in raw]+[(fixed_hot,t[hull],p[hull])]
                fresh,desc=solve_angular(inputs,chart);tr['reoptimized_cone']=desc
                tests=[chart]+([AngularMap(clock,N,fresh[-1][1])] if fresh else [])
                for ch in tests:
                    model=Registered(cand,ch);obs,sw=measure(model,g,phase);tr.setdefault('full',[]).append(costs(obs))
                    radius=max(float(TAU2)**.5,max(z['tau'] for z in sw))
                    fine=Dense((t,p),y,mapping,radius)
                    fixed_val=pair_values(y,pool,radius)
                    if (fine.stats['ball_defect']>actual.stats['ball_defect']+1e-7 or
                        fine.stats['curvature']>max(1.,actual.stats['curvature'])+1e-7 or fixed_val.max()>val.max()+1e-7):continue
                    dense_metric=broad(y,t,p,ch,mapping);tr.setdefault('broad_registered',[]).append(dense_metric)
                    if any(dense_metric[k]>=min(state['broad_before'][k],state['broad_registered'][k]) for k in ('eta','rms')):continue
                    if not strict(obs,reg_old,sw,reg_sw) or not strict(obs,old,sw,sweep):continue
                    score=max(x['eta'] for x in obs)
                    if best is None or score<best:
                        best=score;win=(alpha*dq,ch.q.copy(),[trust,alpha],costs(obs),fine.stats,serial_sweep(sw),dense_metric)
            put(a.out/'summary.json',state)
        if win is not None:
            q,c,choice,v,d,sw,dm=win
            np.savez(a.out/'joint-accepted.npz',spatial=q,angular=c,nodes=clock.nodes,knots=clock.columns.t,
                     speed_hermite=clock.speed.c,angular_count=N)
            state.update(chosen=choice,chosen_full=v,chosen_dense_raw=d,chosen_dense_registered=dm,chosen_swept=sw)
        state['complete']=True
    except Exception as ex:
        state['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),chosen=state.get('chosen'),
              pure=state.get('pure_complete_replay'),final=state.get('chosen_full'),dense=state.get('chosen_dense_raw'),
              original_dense=state.get('unregistered_dense')),separators=(',',':')),flush=True)

if __name__=='__main__':main()
