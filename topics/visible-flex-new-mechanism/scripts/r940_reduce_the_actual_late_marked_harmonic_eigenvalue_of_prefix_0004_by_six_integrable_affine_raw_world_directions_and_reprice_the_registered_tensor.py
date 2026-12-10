"""A physical change around knot 328, with both ends fixed and the selected complete tensor retained."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.linalg import eigh
from joint_period_physical_torus_step import (
    Basis,Frozen,JointTarget,Projector,SH,accepted,context_at,digest,load_actual,load_world,
    points,price,report,restore_selected_steps,unique_rows)
from selected_embedded_reference import frame
from directed_energy_pairs import distance,fit,integrate,ratio
from affine_conformal_rows import Periods
from direct_positive_harmonic_torus import DEN
from finite_cylindrical_world_cones import spectrum,period_data


def reconstruct(p):
    tags=[f'accepted_full_period_step_{j:04d}' for j in range(1,5)]
    saved=json.loads((p/(tags[-1]+'_receipt.json')).read_text());trial=saved['trials'][saved['chosen']]
    if (trial['gain']!=3/16 or saved['checkpoint_run']!=48466367215 or
            saved['target_sha']!='2353fd2469e0447f7a060568b11c1a94804e910af6f20f5b3f63ea7bb431edfd'):
        raise ArithmeticError('incorrect fourth physical prefix')
    seed,ts,g,_=load_world();old,_,_,_,_=accepted();(half,_,_,_),_,_=load_actual()
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    frozen=Frozen(p,seed,old,half,ts,g,prior);proj=Projector()
    data=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    quar=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    K=proj.world(half,data['selected_ticks']);layers=[prior,data['material_ticks']];proof=quar['actual_new_endpoint']
    bridge=json.loads((p/'prices_of_the_genuinely_changed_cartesian_bridges_with_two_released_physical_endpoints.json').read_text())
    if bridge['physical_parent']!=digest(K):raise ArithmeticError('physical quarter identity')
    if bridge['selected'] is not None:
        v=np.load(p/'the_changed_torus_bridges_and_both_released_endpoints_with_the_complete_accepted_integer_world_if_any.npz')
        K=v['selected_full_integer_world'];proof=bridge['accepted_endpoint']
        if digest(K)!=bridge['selected_sha']:raise ArithmeticError('physical bridge identity')
    if frozen.sha!=bridge['frozen_target']:
        frozen=JointTarget(frozen,p/'full_positive_additive_static_tensor_on_the_accepted_registered_quarter_step.npz',g['astar'],bridge['candidate_joint_target_index'])
    K,proof,radii=restore_selected_steps(p,tags,K,layers,proof,proj,frozen.sha,g['locks'].radius)
    full=np.load(p/(tags[-1]+'_directions.npz'))
    if digest(K)!=str(full['world_sha']) or len(K)!=333:raise ArithmeticError('late world time grid')
    return ts,g,K,proof,layers,frozen,full,trial,data


PAIRS=((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))
E=np.zeros((6,3,3))
for k,(i,j) in enumerate(PAIRS):E[k,i,j]=E[k,j,i]=1


def clock(k):
    # Three compact overlapping profiles give a broad, central and terminal-side deformation without moving either endpoint.
    anchors=np.array([316,324,329]);radii=np.array([13,8,3])
    return np.maximum(0.,1-((k-anchors)/radii)**2)**3


def raw_matrices(knots,x):
    return np.eye(3)+np.einsum('ti,ik,kab->tab',np.array([clock(k) for k in knots]),x.reshape(3,6),E)


def trial_world(K,x,h=1.):
    changed=np.flatnonzero(np.any(np.array([clock(k) for k in range(len(K))]),axis=1))
    S=raw_matrices(changed,h*x)
    if np.min(np.linalg.eigvalsh(S))<.6:raise ArithmeticError('singular physical change')
    Y=K.copy();Y[changed]=np.rint(K[changed]@S[:,None,:,:]).astype(np.int64)
    if not np.array_equal(Y[[0,-1]],K[[0,-1]]):raise ArithmeticError('changed protected endpoint')
    return Y,changed


def hg(T,grid):
    obj=Periods(T.reshape(*grid,2,3));H=obj.H
    ds=np.einsum('pia,kab->pibk',T,E)
    vectors=np.array([[1.,0.],[0.,1.],[1.,1.]])
    _,en,grad=period_data(T,grid,vectors,[(np.arange(len(T)),np.concatenate((np.zeros_like(ds[:,:1]),ds),axis=1))])
    vals=np.exp(en)
    return H,np.stack((vals[0]*grad[0],(vals[2]*grad[2]-vals[0]*grad[0]-vals[1]*grad[1])/2,vals[1]*grad[1]))


def both(H,J,target):
    l,V=eigh(H,target)
    a,b=V[0],V[1];rows=(np.column_stack((a*a,2*a*b,b*b))@J)/l[:,None]
    return np.r_[-np.log(l),np.log(l)],np.vstack((-rows,rows))


def proposed(K,ts,g,layers,gtarget,q,A,late,grid):
    B=Basis(points(grid),*SH,1)
    Tg=[B.jets(K[k]/DEN)[:,1:3] for k in [0,*late]]
    target=Periods(Tg[0].reshape(*grid,2,3)).H
    old=[];hd=[]
    for j,k in enumerate(late):
        e,d=both(*hg(Tg[j+1],grid),target);old.extend(e)
        hd.extend((clock(k)[None,:,None]*d[:,None,:]).reshape(4,18))
    dt=2**-12;W=[]
    for k in late:
        ctx=context_at(g,ts,ts[k],layers)
        W.append(frame(K,ts,ts[k],ctx,q,A)[0])
    Arows=[];bounds=[];maxold=max(spectrum(v,gtarget)[0].max() for v in W)
    # The full current registered tangent includes the physical conformal and area factors.
    for z,k in enumerate(late):
        if not clock(k).any():continue
        e,L,U,V=spectrum(W[z],gtarget);p,j=np.unravel_index(np.argsort(e.ravel())[-60:],e.shape)
        a=np.einsum('pi,pij->pj',V[p,:,j],L[p]);Z=np.einsum('pi,pij->pj',a,W[z][p])
        cases=[];ctx=context_at(g,ts,ts[k],layers)
        for i in range(6):
            rows=[]
            for sign in (1,-1):
                # frame() only reads the current knot and the adjacent endpoint; the blend is exactly 0 or 1.
                S=np.eye(3)+sign*dt*E[i]
                temp=K[k].copy()
                try:
                    K[k]=np.rint(temp@S).astype(np.int64)
                    rows.append(frame(K,ts,ts[k],ctx,q[p],A)[0])
                finally:K[k]=temp
            d=(rows[0]-rows[1])/(2*dt)
            cases.append(2*(2*j-1)*np.einsum('pa,pi,pia->p',Z,a,d))
        J=np.stack(cases,axis=1)
        Arows.extend((clock(k)[None,:,None]*J[:,None,:]).reshape(-1,18))
        bounds.extend(np.maximum(0.,maxold-e[p,j])+3e-5)
    hh=np.asarray(hd);Arows=np.asarray(Arows)
    lhs=np.vstack((np.column_stack((hh,-np.ones(len(hh)))),np.column_stack((Arows,np.zeros(len(Arows))))))
    rhs=np.r_[-np.asarray(old),bounds]
    ans=linprog(np.r_[np.zeros(18),1],A_ub=lhs,b_ub=rhs,bounds=[(-.018,.018)]*18+[(0.,max(old)+1e-6)],method='highs')
    if not ans.success:return np.zeros(18),max(old),None
    return ans.x[:18],max(old),float(ans.x[-1])


def main():
    ctx.prec=184;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    ts,g,K,proof,layers,target,cache,paid,inputs=reconstruct(p)
    A=Basis(points((97,109),.437),*SH,1);g['BA']=A;g['proof']=proof
    g['D']=float(np.nextafter(float(arb(proof['initial_physical_diameter']).upper()),np.inf))
    q=unique_rows(np.vstack((points((33,39),.321),cache['held_material'][::13])))
    late=[310,316,320,324,327,328,329,330,331]
    direction,before,forecast=proposed(K,ts,g,layers,target.at(q),q,A,late,(35,41))
    Y,parent_ids=trial_world(K,direction)
    if digest(K)!=str(cache['world_sha']):raise ArithmeticError('derivative probe modified its physical parent')
    q=cache['held_material'];held=cache['held_time'];gt=cache['geometry_time']
    start=ts[parent_ids.min()-1];end=ts[parent_ids.max()+1]
    times=held[(held>=start)&(held<=end)]
    cg=gt[(gt>=start)&(gt<=end)]
    L=np.linalg.inv(np.linalg.cholesky(target.at(q)))
    def measured(world):
        e=np.zeros(2)
        for t in times:
            T=L@frame(world,ts,t,context_at(g,ts,t,layers),q,A)[0]
            v=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
            e=np.maximum(e,[1-v[:,0].min(),v[:,1].max()-1])
        return e
    grid=(49,55);B=Basis(points(grid),*SH,1);H0=fit(K[0],grid,B)
    def harmonic(world):
        return max(float(np.max(abs(np.log(eigh(fit(world[k],grid,B),H0,eigvals_only=True))))) for k in late)
    oldH=harmonic(K);base=measured(K);ans=[];selected=None
    gq=unique_rows(np.vstack((g['BG'].x,points((45,53),.591),inputs['actual_hotspots'][:,1:3],points((61,67),.749))))
    full=dict(g,BG=Basis(gq,*SH,2),q=q,Hinv=L)
    from joint_period_physical_torus_step import material
    full['material_map']=lambda xy,t:material(xy,t,context_at(g,ts,t,layers))
    for h in (1.,.5,.25,.125,.0625):
        Z,_=trial_world(K,direction,h);H=harmonic(Z);row=dict(gain=h,old_full_peak=paid['held']['peak'],late_H=H)
        ans.append(row)
        if H>=oldH-1e-6:continue
        G=measured(Z);row['held_changed_part']=G.tolist()
        if G.max()>paid['held']['peak']:continue
        z=price(Z,ts,cg,full,())[0]
        v=float(z[:,2:4].max())
        row['changed_geometry']=v
        if v>=1:continue
        selected=len(ans)-1
        Y=Z
        break
    ids=[0,140,328,332]
    bodies=[K[j] for j in ids]
    if selected is not None:bodies.append(Y[328])
    mats,counts=integrate(bodies,o)
    direct=list(map(str,distance(mats[2],mats[0])))
    marked=list(map(str,ratio(mats[1],mats[0],(11,12))))
    improved=None
    if selected is not None:
        improved=list(map(str,distance(mats[-1],mats[0])))
        if not arb(improved[1]).upper()<arb(direct[0]).lower():
            ans[selected]['directed_328_gain']=False;selected=None
    if selected is not None:
        np.savez_compressed(o/'new_late_compact_raw_affine_world_on_the_actual_fourth_prefix.npz',direction=direction,gain=ans[selected]['gain'],
            knots=parent_ids,selected_controls=Y[parent_ids],parent=digest(K),world=digest(Y),target=target.sha)
    rec=dict(parent=digest(K),frozen_target=target.sha,trajectory='three compact symmetric affine profiles before the physical conformal map',
             unchanged_initial_diameter=proof['initial_physical_diameter'],unchanged_endpoint_witnesses=proof['signed'],unchanged_image=proof['image_motion'],
             original_H_at_328=direct,updated_H_at_328=improved,original_class_140=marked,
             actual_true_matrices=[list(map(str,q)) for q in mats],counts=counts,previous_target_peak=paid['held']['peak'],
             work_H=before,modeled_H=forecast,held_old_support=base.tolist(),held_H=oldH,trials=ans,chosen=selected,
             affected_knots=parent_ids.tolist(),held_time_inside=len(times),geometry_time_inside=len(cg))
    report(o,'directed_marked_period_and_registered_full_tensor_of_the_late_physical_affine_change_on_prefix_four.json',rec)
    print('late physical reduction and directed old and new energies',direct,improved,marked,ans,selected,counts,flush=True)


if __name__=='__main__':main()
