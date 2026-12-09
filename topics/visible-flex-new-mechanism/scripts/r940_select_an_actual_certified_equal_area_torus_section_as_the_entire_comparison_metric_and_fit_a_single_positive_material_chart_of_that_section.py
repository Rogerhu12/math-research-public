"""Use a genuine embedded section of the certified h16 movie as the target.

All added diffeomorphisms change this single reference chart. No phase
of the tested physical movie can choose a different comparison tensor.
Its target area is precisely the prescribed physical initial area.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN
from reprice_specific_failed_trial_contacts_and_area import known
from joint_true_area_material_torus import area_and_gradient
from both_positive_material_shears_and_shared_tensor import lift
from constant_area_parallel_repair import report

SZ=(8,10);Q=2**30
def ordered_shear(z,J,U,c):
    for k in range(2):
        v=Basis(z,*c.shape[:2],2).jets(c[:,:,k:k+1])[:,:,0];g=v[:,1:3]
        hh=v[:,[3,4,4,5]].reshape(-1,2,2)
        h=J@hh@J.swapaxes(1,2)+np.einsum('pija,pa->pij',U,g)
        u=(J@g[...,None])[:,:,0]
        U[:,:,:,k]+=h;J[:,:,k]+=u;z[:,k]+=v[:,0]
def reference(K,f,t,kt,mc,q,layers,original_area,BA):
    P=mix(f['time'],t,K)/DEN
    scale=np.sqrt(original_area/area_and_gradient(P,BA))
    z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();U=np.zeros((len(q),2,2,2))
    for c in layers:ordered_shear(z,J,U,c)
    ordered_shear(z,J,U,mix(kt,t,mc));z+=mix(f['shift_time'],t,f['registered_shift'])
    w=scale*Basis(z,*SH,2).jets(P);T=J@w[:,1:3]
    A=np.einsum('pia,pabk,pjb->pijk',J,w[:,[3,4,4,5]].reshape(-1,2,2,3),J)
    A+=np.einsum('pija,pak->pijk',U,w[:,1:3])
    H=T@T.swapaxes(1,2);dH=np.einsum('piab,pjb->paij',A,T)
    return H,dH+dH.swapaxes(-1,-2)
def measured(K,f,kt,mc,times,q,AR,BA):
    mats=[]
    for t in times:
        P=mix(f['time'],t,K)/DEN;y,M=lift(q,mix(kt,t,mc));y+=mix(f['shift_time'],t,f['registered_shift'])
        T=M@Basis(y,*SH,1).jets(P)[:,1:3]
        mats.append(AR/area_and_gradient(P,BA)*(T@T.swapaxes(1,2)))
    return np.array(mats)
def bounds(G,H,vectors=False):
    u=np.linalg.inv(np.linalg.cholesky(H));Z=u@G@u.swapaxes(-1,-2)
    if not vectors:
        e=np.linalg.eigvalsh(Z)
        return np.array([e[:,:,0].min(),e[:,:,1].max()])
    e,v=np.linalg.eigh(Z);v=u.swapaxes(1,2)@v;ix=np.arange(len(H))
    a=e[:,:,0].argmin(0);b=e[:,:,1].argmax(0)
    return [(e[a,ix,0],v[a,ix,:,0],-1),(e[b,ix,1],v[b,ix,:,1],1)]
def error(r):return float(max(1-r[0],r[1]-1))
def layer(G,H,dH,q):
    B=Basis(q,*SZ,1);n=np.prod(SZ);A=[];c=[];tests=[]
    for e,v,sg in bounds(G,H,True):
        a=np.einsum('pi,pkij,pj->pk',v,dH,v);z=(H@v[:,:,None])[:,:,0]
        d=B.b[1].multiply(v[:,0,None])+B.b[2].multiply(v[:,1,None])
        cols=[]
        for k in range(2):
            cols.append((B.b[0].multiply(a[:,k,None])+d.multiply(2*z[:,k,None])).toarray())
        J=-sg*e[:,None]*np.concatenate(cols,axis=1)
        A.append(np.column_stack((J,-np.ones(len(q)))));c.append(-sg*(e-1));tests.append(J)
    sol=linprog(np.r_[np.zeros(2*n),1.],A_ub=np.vstack(A),b_ub=np.concatenate(c),bounds=[(-.012,.012)]*(2*n)+[(0,None)],method='highs')
    if not sol.success:raise ArithmeticError('target registration '+sol.message)
    C=sol.x[:-1].reshape(2,*SZ).transpose(1,2,0)
    return C,float(sol.x[-1]),tests
def det_bound(C):
    L=[]
    for k in range(2):
        D=np.roll(C[...,k],-1,axis=k)-C[...,k]
        L.append(1+SZ[k]*D.min())
    return L
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    get=lambda name:np.load(p/name)
    f=get('all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=get('full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=get('released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=get('all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    h=get('free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    c=get('two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz')
    k=get('finite_covariant_repaired_torus_world_on_true_between_cell_material_contact_coordinates.npz')
    z=get('actual_world_integrated_from_contracted_initial_relative_grams_and_oriented_frames.npz')
    d=get('shared_full_log_cholesky_field_and_selected_clipped_physical_coframe_increment.npz')
    K0,stage=known(f,v,b,a,h);hs=int(k['steps'][int(k['selected'])])
    K1=K0+(hs*k['increments']+128)//256+z['increment']
    code=int(d['selected_parent']);K=(K0,K1)[code]+d['increment']
    ix=int(h['shear_parent']);kt=c['time'];mc=c['chart'][ix]/int(c['chart_denominator'])
    ts=f['time'];BA=Basis(points((83,91),.149),*SH,1);AR=area_and_gradient(b['initial'][5]/DEN,BA)
    work=np.unique(np.r_[ts[::6],ts[:8],1.,np.linspace(0.,1.,31)])
    test=np.unique(np.r_[ts[::4],ts[:9],(np.arange(97)+.707)/97,1.])
    q=points((33,39),.191);qq=points((49,57),.597);G=measured(K,f,kt,mc,work,q,AR,BA);GH=measured(K,f,kt,mc,test,qq,AR,BA)
    candidates=np.unique(np.r_[ts[::15],0.,1.,.25,.5,.75])
    baseline=[]
    for tau in candidates:
        H,_=reference(K0,f,tau,kt,mc,q,[],AR,BA);ranges=bounds(G,H)
        baseline.append([tau,*ranges,error(ranges)])
    trial=np.array(baseline);head=np.argsort(trial[:,-1]);kept=[]
    for j in head:
        if all(abs(trial[j,0]-trial[p,0])>.07 for p in kept):kept.append(j)
        if len(kept)>=3:break
    records=[];hist=[];layer_sets=[]
    for idx in kept:
        tau=trial[idx,0];layers=[];steps=[];fd=None
        for step in range(9):
            H,dh=reference(K0,f,tau,kt,mc,q,layers,AR,BA);before=error(bounds(G,H))
            C,pred,JJ=layer(G,H,dh,q)
            if step==0:
                vec=C.transpose(2,0,1).ravel();ds=1.e-5
                plus=reference(K0,f,tau,kt,mc,q,[ds*C],AR,BA)[0]
                minus=reference(K0,f,tau,kt,mc,q,[-ds*C],AR,BA)[0]
                true=(plus-minus)/(2*ds);bt=Basis(q,*SZ,1).jets(C)
                D=bt[:,1:3];exp=D@H+H@D.swapaxes(1,2)+np.einsum('pi,pijk->pjk',bt[:,0],dh)
                fd=float(abs(true-exp).max()/max(1.,abs(exp).max()))
                if fd>2.e-6:raise ArithmeticError('real location/connection chart derivative '+str(fd))
            best=(before,0,None,None)
            for kq in (256,128,64,32,16,8,4):
                cp=np.rint(Q*C*kq/256).astype(np.int64);cc=cp/Q
                signs=det_bound(cc)
                if min(signs)<=.70:continue
                hnew=reference(K0,f,tau,kt,mc,q,[cc,*layers],AR,BA)[0]
                er=error(bounds(G,hnew))
                if er<best[0]-1e-8:best=(er,kq,cc,signs)
            if best[2] is None:break
            layers.insert(0,best[2]);steps.append([step,before,pred,best[0],best[1],*best[3]])
        H0=reference(K0,f,tau,kt,mc,qq,[],AR,BA)[0]
        H1=reference(K0,f,tau,kt,mc,qq,layers,AR,BA)[0]
        a0=bounds(GH,H0);a1=bounds(GH,H1)
        rec=dict(section=float(tau),layer_count=len(layers),old_held=a0.tolist(),new_held=a1.tolist(),
                 old_error=error(a0),new_error=error(a1),direction_difference=fd,steps=steps)
        layer_sets.append(np.rint(Q*np.asarray(layers).reshape(-1,*SZ,2)).astype(np.int64));records.append(rec)
        print('actual embedded fixed tensor with independent two-shear material chart',rec,flush=True)
    sel=int(np.argmin([r['new_error'] for r in records]));chosen=records[sel]
    np.savez_compressed(o/'one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz',
        parent=code,physical_increment_index=int(d['selected']),section=chosen['section'],layers=layer_sets[sel],denominator=Q,
        working=work,checked=test,baseline=trial,source_diameter=[10711953,4194304])
    report(o,'the_true_embedded_equal_area_sections_as_fixed_torus_targets_for_the_whole_changed_world.json',
        dict(physical_parents=[stage,hs,code],selected=sel,times=len(work),held_times=len(test),candidate_sections=len(trial),records=records))
if __name__=='__main__':main()
