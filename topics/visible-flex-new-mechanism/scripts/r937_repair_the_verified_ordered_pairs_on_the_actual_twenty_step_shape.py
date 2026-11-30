"""Repair actual two-ended ordered sphere defects on the twenty-step physical shape."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r937_recover_the_actual_twenty_steps_and_rejected_witnesses import Twenty,LocalPoint
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import replay_pair,TAU2
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import (Local,Dense,charts,rows,matrix,LEFT,HIGH)
from r937_release_the_two_cartesian_sides_in_material_arclength import TerminalObserver
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_curvature_and_two_ordered_contact_derivatives import Cloud
from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_repair_the_actual_bvp_contact_and_curvature import costs,put


def atoms(d):
    # Keep both signs and both actual geometric partners. A separate shape column near
    # the target can resolve a collision which a source-only normal correction cannot.
    ans=[]
    for side,sign,j,values in d.contacts:
        finite=np.where(np.isfinite(values))[0]
        order=finite[np.argsort(values[finite])[-12:]]
        for i in order:ans.append((int(i),int(j[i]),side,sign,float(values[i])))
    return ans


def centres(d,active):
    old,_=charts(d);res=[]
    for i,j,side,sign,v in sorted(active,key=lambda z:-z[-1])[:18]:
        for k in (i,j):
            t,p=d.t[k],d.p[k];clear=min(t-LEFT,HIGH-t)
            for depth,angle in ((.065,.17),(.018,.07)):
                h=min(depth/d.m[k],.89*clear);a=min(1.,angle/d.D[k])
                if h<2.e-6 or any(abs(t-c)<.3*min(h,w) and abs((p-z+np.pi)%(2*np.pi)-np.pi)<.33*min(a,b)
                                   and .6<h/w<1.6 for c,z,w,b in res):continue
                res.append((float(t),float(p),float(h),float(a)))
        if len(res)>=18:break
    return res+old


def pair_data(F,d,atoms):
    i=np.array([z[0] for z in atoms]);j=np.array([z[1] for z in atoms])
    side=np.array([z[2] for z in atoms]);sg=np.array([z[3] for z in atoms])
    reflect=np.column_stack((np.ones(len(j)),np.ones(len(j)),side))
    Z=d.P[j]*reflect-d.P[i];L2=np.einsum('ni,ni->n',Z,Z)
    if min(L2)<=0:raise ValueError('unidentified coinciding labels')
    factor=2*sg*d.r/L2;val=factor*np.einsum('ni,ni->n',d.N[i],Z)-1.
    A=matrix(F,d,i);B=matrix(F,d,j);D=B[:,0]*reflect[:,:,None]-A[:,0]
    rhs=-np.einsum('ni,naij->naj',d.N[i],A[:,1:3])
    coef=np.linalg.solve(d.L[i].swapaxes(1,2),np.linalg.solve(d.L[i],rhs))
    dn=np.einsum('nai,naj->nij',d.T[i],coef)
    J=factor[:,None]*(np.einsum('ni,nij->nj',Z,dn)+np.einsum('ni,nij->nj',d.N[i],D))
    J-=(2*(val+1)/L2)[:,None]*np.einsum('ni,nij->nj',Z,D)
    return val,J


def pair_values(Y,ids,radius):
    A=Y[[z[0] for z in ids]];B=Y[[z[1] for z in ids],0].copy()
    B[:,2]*=np.array([z[2] for z in ids]);n=np.cross(A[:,1],A[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
    z=B-A[:,0]
    return 2*radius*np.array([r[3] for r in ids])*np.einsum('ni,ni->n',n,z)/np.einsum('ni,ni->n',z,z)-1


def options(groups,n,trust,old):
    # Minimize true local sphere ratio first while preserving the available curvature and metric budget.
    candidate=[];report=[]
    for room in (.0006,.005):
        mat=[];rhs=[]
        for tag,val,J in groups:
            ball=tag in ('dense_signed_ball','actual_old_labels')
            if ball:
                mat.append(np.column_stack((J,-np.ones(len(val)))))
                rhs.append(-val)
            else:
                if tag=='gram':bound=np.full(len(val),old['eta']+room)
                elif tag=='dense_curvature':bound=np.maximum(.001,val+room*.2)
                else:bound=np.maximum(0.,val)+room*.03
                mat.append(np.column_stack((J,np.zeros(len(val)))));rhs.append(bound-val)
        z=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(mat),b_ub=np.concatenate(rhs),
                  bounds=[(-trust,trust)]*n+[(-.08,None)],method='highs')
        report.append(dict(room=room,status=z.message,lp=float(z.fun) if z.success else None))
        if z.success:candidate.append((room,z.x[:-1]))
    return candidate,report


class Increment:
    def __init__(self,parent,c,q):self.parent=parent;self.inc=LocalPoint(c,q)
    def directed(self,t,p):
        y=[list(x) for x in self.parent.directed(t,p)];self.inc.add(y,t,p);return y


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','out'):
        ap.add_argument(k,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,steps=[],whole_moving_reach=False,whole_metric=False,source_steps=20)
    try:
        F=Twenty(a);labels,Y,t,p,err=F.survey(12,128);index={v:i for i,v in enumerate(labels)}
        fixed=[]
        for bad in F.bad:
            u,v=(tuple(map(Q,bad[k])) for k in ('source','target'));i,j=index[u],index[v]
            for left,right in ((i,j),(j,i)):
                for sign in (-1,1):fixed.append((left,right,int(bad['reflected']),sign,0.))
        fixed=list(dict.fromkeys(fixed))
        if not fixed:raise ValueError('no published original bad pair to repair')
        def exact(field,records):
            out=[]
            for i,j,side,*_ in records:
                key=(labels[i],labels[j],int(side))
                if key in seen:continue
                seen.add(key);out.append(replay_pair(field,*key))
            return out
        seen=set();state['original17_bad']=F.bad;state['at_twenty']=exact(F,fixed)
        print(json.dumps(dict(actual_twenty_same_pairs=state['at_twenty']),separators=(',',':')),flush=True)
        put(a.out/'summary.json',state)
        g=[TerminalObserver(8,37,False,F.end),TerminalObserver(10,47,True,F.end)];phase=np.linspace(0.,np.pi,11)
        ut,ix=np.unique(t,return_inverse=True);mapping=tuple(v[ix] for v in target(ut,np.zeros(3)))
        base=F.registered;direct=F;parentY=Y;all_events=[]
        for iteration in range(7):
            old,sweep=measure(base,g,phase)
            radius=max(float(TAU2)**.5,max(s['tau'] for s in sweep));d=Dense((t,p),parentY,mapping,radius)
            hot=atoms(d);orig=[(*z[:4],h) for z,h in zip(fixed,pair_values(parentY,fixed,radius),strict=True)]
            pool=orig+hot
            cc=centres(d,pool);f=Local(base,cc);f.w=F.end.w
            groups=rows(f,d);val,J=pair_data(f,d,pool);groups.append(('actual_old_labels',val,J))
            for i,gg in enumerate(g):
                for beta in (0.,np.pi/2,np.pi):
                    cloud=Cloud(gg,f,beta);groups.extend(cloud.rows(12))
                    if beta==0:groups.extend(Swept(cloud).rows(12))
            # Verify actual derivatives on both sides of these two-end constraints, with the
            # original and reflected target's physical displacement separately included.
            err=[]
            for seed in (93517,93720):
                direction=np.random.default_rng(seed).normal(size=f.q.shape);direction/=np.linalg.norm(direction)
                dv=J@direction.ravel();h=1.e-6
                ys=[f.with_q(sign*h*direction).add(t,p,parentY) for sign in (1.,-1.)]
                fd=(pair_values(ys[0],pool,radius)-pair_values(ys[1],pool,radius))/(2*h)
                err.append(float(np.linalg.norm(dv-fd)/max(1.,np.linalg.norm(dv))))
            if max(err)>4.e-4:raise ArithmeticError('signed pair directional derivative mismatch '+str(err))
            record=dict(state=d.stats,full=costs(old),derivative=err,accepted=None,trials=[])
            state['steps'].append(record);win=None;score=None
            for trust in (.0008,.004):
                directions,info=options(groups,f.q.size,trust,d.stats);record.setdefault('models',[]).append(info)
                for room,v in directions:
                    for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                        xx=f.with_q((alpha*v).reshape(f.q.shape));newY=xx.add(t,p,parentY)
                        n=Dense((t,p),newY,mapping,radius)
                        pair=pair_values(newY,pool,radius)
                        rr=dict(line=[trust,room,alpha],dense=n.stats,worst_prior_or_active=float(pair.max()))
                        record['trials'].append(rr)
                        def merit(x):return max(0.,x['ball_defect'],x['curvature']-1.)
                        if not (merit(n.stats)<merit(d.stats)-2.e-5 and n.stats['eta']<=d.stats['eta']+room
                                and n.stats['rms']<=d.stats['rms']+.0008 and pair.max()<val.max()):continue
                        ob,sw=measure(xx,g,phase);rr['full']=costs(ob)
                        R=max(float(TAU2)**.5,max(s['tau'] for s in sw))
                        n=Dense((t,p),newY,mapping,R)
                        if not (merit(n.stats)<merit(d.stats)-2.e-5 and
                            all(z['eta']<=o['eta']+room and z['rms']<=o['rms']+.0008 and z['k']<=max(1.,o['k'])+1.e-7
                                and z['ball']>=min(-1.e-10,o['ball']) and z['held']>=.3*z['D']
                                for z,o in zip(ob,old,strict=True)) and
                            all(z['k']<=max(1.,o['k'])+1.e-7 and z['ball']>=min(-1.e-10,o['ball']) for z,o in zip(sw,sweep,strict=True))):continue
                        vscore=(merit(n.stats),n.stats['eta'])
                        if score is None or vscore<score:
                            score=vscore;win=(xx,newY,rr['line'])
            if win:
                base,parentY,line=win;direct=Increment(direct,cc,base.q)
                record['accepted']=line;record['after_dense']=score
                np.savez(a.out/f'pair-step-{iteration}.npz',centres=np.asarray(cc),q=base.q)
                all_events.extend(sorted(hot,key=lambda z:-z[-1])[:2])
            put(a.out/'summary.json',state)
            if not win:break
        seen=set();state['final_original_and_active_directed']=exact(direct,fixed+all_events)
        state['complete']=True
    except Exception as ex:
        state['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),
              accepts=[s['accepted'] for s in state['steps']],final_exact=state.get('final_original_and_active_directed')),
              separators=(',',':')),flush=True)

if __name__=='__main__':main()
