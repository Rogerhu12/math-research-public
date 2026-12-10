"""Act separately at the two measured period peaks and reprice the genuine time intervals."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh
from two_peak_full_physical_torus import (
    restore,points,Basis,SH,DEN,E,fit,frame,context_at,metric,unique_rows,material,price,report,integrate,distance,digest)
from late_compact_period_physics import raw_matrices


def main():
    ctx.prec=184;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    ts,g,K,proof,layers,target,cache,paid,inputs,late=restore(p)
    last=json.loads((p/'the_two_physical_marked_period_peaks_and_complete_registered_metric_after_the_late_fourth_prefix.json').read_text())
    saved=np.load(p/'finite_two_period_and_registered_tensor_direction_from_the_actual_late_parent.npz')
    prior=np.load(p/'new_late_compact_raw_affine_world_on_the_actual_fourth_prefix.npz')
    parent=digest(K)
    if (last['chosen'] is not None or last['original']!=parent or str(saved['parent'])!=parent or
            str(prior['world'])!=parent or last['frozen_target']!=target.sha):
        raise ArithmeticError('wrong two-period physical input')
    upper=float(paid['held']['peak']);hmax=float(last['old_period'])
    ids=np.arange(len(ts));inside=(abs(ids-140)<25)
    taper=np.maximum(0.,1.-((ids-140)/25.)**2)**3
    delta=taper[:,None,None]*np.einsum('kt,tb,bij->kij',saved['weights'],saved['coef'],E)
    late_window=np.asarray(prior['knots'],dtype=int)
    if np.any(inside[late_window]):raise ArithmeticError('the two real physical supports intersect')
    delta[late_window]=raw_matrices(late_window,prior['direction'])-np.eye(3)
    active=np.flatnonzero(np.max(abs(delta),axis=(1,2))>0.)
    if 0 in active or len(ts)-1 in active:raise ArithmeticError('endpoint physical surface moved')
    if np.max(np.linalg.norm(delta[active],axis=(1,2)))>=.3:raise ArithmeticError('positive raw physical matrices')
    levels=np.array([0,1,2,4,8,16],dtype=int)
    def control(k,lev):
        return np.rint(K[k]@(np.eye(3)+levels[lev]/16*delta[k])).astype(np.int64)
    A=Basis(points((97,109),.437),*SH,1);g['BA']=A;g['proof']=proof
    g['D']=float(np.nextafter(float(arb(proof['initial_physical_diameter']).upper()),np.inf))
    q=cache['held_material'];L=np.linalg.inv(np.linalg.cholesky(target.at(q)))
    grid=(49,55);basis=Basis(points(grid),*SH,1);H0=fit(K[0],grid,basis)
    allcost=np.full((len(ts),len(levels),3),np.nan);choice=np.zeros(len(ts),int);Z=K.copy()
    for k in active:
        t=ts[k];context=context_at(g,ts,t,layers)
        for j in range(len(levels)):
            Z[k]=control(k,j)
            T=L@frame(Z,ts,t,context,q,A)[0]
            eig=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
            h=np.max(abs(np.log(eigh(fit(Z[k],grid,basis),H0,eigvals_only=True))))
            allcost[k,j]=(1.-eig[:,0].min(),eig[:,-1].max()-1.,h)
        Z[k]=K[k]
        eligible=[j for j in range(1,len(levels)) if allcost[k,j,:2].max()<=upper+1e-10 and
                  allcost[k,j,2]<allcost[k,0,2]-1e-9]
        if eligible:choice[k]=min(eligible,key=lambda j:allcost[k,j,2])
    def apply():
        for k in active:Z[k]=control(k,choice[k])
    def touched(times):
        ix=np.clip(np.searchsorted(ts,times,side='right')-1,0,len(ts)-2)
        return times[(choice[ix]>0)|(choice[ix+1]>0)]
    def shrink(times):
        bad=set()
        for t in times:
            k=int(np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2))
            if t==ts[k]:bad.add(k)
            elif t==ts[k+1]:bad.add(k+1)
            else:bad.update([k,k+1])
        changed=[]
        for k in sorted(bad):
            if choice[k]<=0:continue
            smaller=[j for j in range(1,choice[k]) if allcost[k,j,:2].max()<=upper+1e-10 and
                     allcost[k,j,2]<allcost[k,0,2]-1e-9]
            choice[k]=max(smaller,default=0);changed.append(k)
        if not changed:raise ArithmeticError('violating unchanged physical slab')
        return changed
    gq=unique_rows(np.vstack((g['BG'].x,points((45,53),.591),inputs['actual_hotspots'][:,1:3],points((61,67),.749))))
    full=dict(g,BG=Basis(gq,*SH,2),q=q,Hinv=L)
    full['material_map']=lambda xy,t:material(xy,t,context_at(g,ts,t,layers))
    log=[];end=None;geometry=None;combined=None;counts=[];newratio=[];ok=False
    for it in range(1+int(choice.sum())):
        apply()
        if min(choice[140],choice[328])==0:break
        times=touched(cache['held_time'])
        m=metric(Z,ts,g,layers,target,A,q,times)
        failure=times[m.max(axis=1)>upper+1e-10]
        if len(failure):
            log.append(['metric',float(m.max()),len(failure),shrink(failure)]);continue
        gt=touched(cache['geometry_time'])
        test=price(Z,ts,gt,full,())[0];fail=gt[test[:,2:4].max(axis=1)>=1.]
        if len(fail):
            log.append(['geometry',float(test[:,2:4].max()),len(fail),shrink(fail)]);continue
        end=m.max(axis=0).tolist();geometry=float(test[:,2:4].max())
        combined=float(max(hmax,allcost[active,choice[active],2].max()))
        changed=[k for k in (140,328) if not np.array_equal(K[k],Z[k])]
        if len(changed)!=2 or combined>hmax+1e-8:break
        mats,counts=integrate([Z[k] for k in changed],o)
        reference=list(map(arb,late['actual_true_matrices'][0]))
        newratio=[list(map(str,distance(v,reference))) for v in mats]
        ok=all(arb(new[1]).upper()<arb(old[0]).lower() for new,old in zip(newratio,last['directed_old']))
        break
    if digest(K)!=parent or not np.array_equal(K[[0,-1]],Z[[0,-1]]):raise ArithmeticError('saved endpoints or parent changed')
    np.savez_compressed(o/'two_disjoint_physical_peak_gains_on_the_saved_affine_directions.npz',levels=levels,choice=choice,active=active,
                        initial_costs=allcost[active],parent=parent,raw_matrix_increment=delta[active])
    if ok:
        ix=np.flatnonzero(choice)
        np.savez_compressed(o/'changed_physical_raw_spline_controls_after_disjoint_piecewise_gain_repair.npz',
              parent=parent,world=digest(Z),target=target.sha,knots=ix,selected_controls=Z[ix])
    rec=dict(parent=parent,parent_run=48507681644,frozen_target=target.sha,selected=ok,world=digest(Z) if ok else parent,
             old_harmonic_envelope=hmax,new_harmonic_envelope=combined,unmodified_slab_metric_bound=upper,changed_held=end,
             changed_geometry=geometry,knot_levels=levels[choice].tolist(),levels_denominator=16,curves_at_140_328=allcost[[140,328]].tolist(),
             failures_and_reductions=log,directed_parent=last['directed_old'],directed_new=newratio,new_integral_counts=counts,
             original_endpoints=proof['initial_physical_diameter'],endpoint_motion=proof['image_motion'])
    report(o,'disjoint_knot_gains_and_the_real_registered_tensor_on_every_changed_held_time_interval.json',rec)
    print('disjoint physical period profile verdict',ok,end,geometry,combined,levels[choice[[140,328]]].tolist(),
          allcost[[140,328]].tolist(),newratio,log[-2:],flush=True)

if __name__=='__main__':main()
