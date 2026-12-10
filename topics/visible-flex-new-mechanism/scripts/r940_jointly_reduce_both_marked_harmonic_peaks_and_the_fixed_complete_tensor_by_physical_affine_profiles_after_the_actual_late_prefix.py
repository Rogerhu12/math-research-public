"""Jointly reduce the complete registered metric and the worst marked periods from the accepted late physical change."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import eigh
from flint import arb,ctx
from late_compact_period_physics import (Basis,SH,DEN,E,points,unique_rows,digest,reconstruct,frame,context_at,
    spectrum,hg,both,fit,integrate,distance,ratio,price,report)
from joint_period_physical_torus_step import material
from affine_conformal_rows import Periods


def restore(p):
    ts,g,K,proof,layers,target,cache,paid,inputs=reconstruct(p)
    prev=json.loads((p/'directed_marked_period_and_registered_full_tensor_of_the_late_physical_affine_change_on_prefix_four.json').read_text())
    z=np.load(p/'new_late_compact_raw_affine_world_on_the_actual_fourth_prefix.npz')
    if (prev['chosen']!=0 or prev['trials'][0]['gain']!=1 or str(z['parent'])!=digest(K)
            or str(z['target'])!=target.sha or not arb(prev['updated_H_at_328'][1]).upper()<arb('1.115927')):
        raise ArithmeticError('the accepted compact late physical parent is required')
    K=K.copy();K[z['knots']]=z['selected_controls']
    if digest(K)!=str(z['world']):raise ArithmeticError('late physical controls')
    return ts,g,K,proof,layers,target,cache,paid,inputs,prev


def profiles(k,centers,radii):
    return np.maximum(0.,1.-((np.asarray(k)[...,None]-centers)/radii)**2)**3


def field(K,w,coef,gain):
    Z=K.copy();active=np.flatnonzero(w.max(axis=1)>0)
    A=np.eye(3)+gain*np.einsum('kt,tb,bij->kij',w[active],coef,E)
    if np.min(np.linalg.eigvalsh(A))<=.75:raise ArithmeticError('affine chart left the fixed positive window')
    Z[active]=np.rint(K[active]@A[:,None,:,:]).astype(np.int64)
    if not np.array_equal(Z[[0,-1]],K[[0,-1]]):raise ArithmeticError('endpoint world')
    return Z


def metric(K,ts,g,layers,target,A,q,times):
    L=np.linalg.inv(np.linalg.cholesky(target.at(q)));out=[]
    for t in times:
        U=L@frame(K,ts,t,context_at(g,ts,t,layers),q,A)[0]
        vals=np.linalg.eigvalsh(U@U.swapaxes(-1,-2))
        out.append((1.-vals[:,0].min(),vals[:,1].max()-1.))
    return np.asarray(out)


def hscan(K,ids,grid):
    basis=Basis(points(grid),*SH,1);base=fit(K[0],grid,basis)
    return np.asarray([np.max(np.abs(np.log(eigh(fit(K[k],grid,basis),base,eigvals_only=True)))) for k in ids])


def propose(K,ts,g,layers,target,A,q,ks,weights,baseE,baseH):
    # Each physical matrix acts on a full spatial surface at its time.
    # The varying displacement coefficients are shared by every material point.
    n=weights.shape[1]*6;D=np.zeros(n);en=[];rows=[];bounds=[]
    H=target.at(q);grid=(33,37);b=Basis(points(grid),*SH,1)
    ref=Periods(b.jets(K[0]/DEN)[:,1:3].reshape(*grid,2,3)).H
    step=2**-11
    for k in ks:
        t=ts[k];w=weights[k];context=context_at(g,ts,t,layers)
        h,j=both(*hg(b.jets(K[k]/DEN)[:,1:3],grid),ref)
        d=(w[None,:,None]*j[:,None,:]).reshape(4,n)
        rows.extend(np.column_stack((d,np.zeros(4),-np.ones(4))))
        bounds.extend(-h)
        T=frame(K,ts,t,context,q,A)[0];err,L,U,V=spectrum(T,H)
        p,side=np.unravel_index(np.argsort(err.ravel())[-70:],err.shape)
        a=np.einsum('pi,pij->pj',V[p,:,side],L[p]);tangent=np.einsum('pi,pia->pa',a,T[p])
        work=K[k].copy();J=[]
        for direction in E:
            try:
                K[k]=np.rint(work@(np.eye(3)+step*direction)).astype(np.int64)
                plus=frame(K,ts,t,context,q[p],A)[0]
                K[k]=np.rint(work@(np.eye(3)-step*direction)).astype(np.int64)
                minus=frame(K,ts,t,context,q[p],A)[0]
            finally:K[k]=work
            J.append((2*side-1)*np.einsum('pa,pi,pia->p',tangent,a,(plus-minus)/step))
        d=(w[None,:,None]*np.stack(J,axis=1)[:,None,:]).reshape(len(p),n)
        rows.extend(np.column_stack((d,-np.ones(len(p)),np.zeros(len(p)))))
        bounds.extend(-err[p,side])
    opt=linprog(np.r_[D,1./baseE,.8/baseH],A_ub=np.asarray(rows),b_ub=np.asarray(bounds),
        bounds=[(-.012,.012)]*n+[(0.,baseE+3e-4),(0.,baseH+3e-4)],method='highs')
    return (opt.x[:n].reshape(-1,6) if opt.success else np.zeros((weights.shape[1],6))),str(opt.message)


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    ts,g,K,proof,layers,target,cache,paid,inputs,prev=restore(p);parent=digest(K)
    A=Basis(points((97,109),.437),*SH,1);g['BA']=A;g['proof']=proof
    g['D']=float(np.nextafter(float(arb(proof['initial_physical_diameter']).upper()),np.inf))
    q=unique_rows(np.vstack((points((31,37),.391),cache['held_material'][::15])))
    ids=np.arange(len(K));phi=hscan(K,ids,(33,37))
    e=metric(K,ts,g,layers,target,A,q,ts).max(axis=1)
    centers=[140,164,193,328];radii=[24,18,18,4]
    for series in (e,phi,e,phi,e):
        for i in np.argsort(series)[::-1]:
            i=int(i)
            if 2<i<len(K)-3 and min(abs(i-c) for c in centers)>6:
                centers.append(i);radii.append(min(23,i,len(K)-1-i));break
    centers=np.array(centers);radii=np.array(radii)
    weights=profiles(ids,centers,radii)
    anchors=np.unique(np.r_[centers,ids[np.argsort(e)[-26:]],ids[np.argsort(phi)[-26:]],centers-1,centers+1,ids[::7]])
    anchors=anchors[(anchors>0)&(anchors<len(K)-1)&(weights[anchors].max(axis=1)>0)]
    coef,status=propose(K,ts,g,layers,target,A,q,anchors,weights,float(e.max()),float(phi.max()))
    if digest(K)!=parent:raise ArithmeticError('directions altered parent')
    active=np.flatnonzero(weights.max(axis=1)>0)
    def relevant(times):
        j=np.clip(np.searchsorted(ts,times,side='right')-1,0,len(K)-2)
        return times[(weights[j].max(axis=1)>0)|(weights[j+1].max(axis=1)>0)]
    held=relevant(cache['held_time']);cg=relevant(cache['geometry_time']);hq=cache['held_material']
    base=metric(K,ts,g,layers,target,A,hq,held).max(axis=0)
    # Outside the union this child equals the accepted parent. Its prior held bound is an upper bound.
    outside=float(paid['held']['peak'])
    hg=(49,55);h0=hscan(K,ids,hg);rows=[];selected=None;Hbound=float(h0.max())
    L=np.linalg.inv(np.linalg.cholesky(target.at(hq)))
    gq=unique_rows(np.vstack((g['BG'].x,points((45,53),.591),inputs['actual_hotspots'][:,1:3],points((61,67),.749))))
    full=dict(g,BG=Basis(gq,*SH,2),q=hq,Hinv=L)
    full['material_map']=lambda xy,t:material(xy,t,context_at(g,ts,t,layers))
    variants=[]
    for gain in (1.,.5,.25,.125,.0625):
        Z=field(K,weights,coef,gain);h=h0.copy();h[active]=hscan(Z,active,hg)
        row=dict(gain=gain,period=float(h.max()),period_at_140_328=h[[140,328]].tolist());rows.append(row)
        if h.max()>=Hbound-1e-6:continue
        new=metric(Z,ts,g,layers,target,A,hq,held).max(axis=0);row['changed_held']=new.tolist()
        if new.max()>max(outside,base.max())+1e-10:continue
        gprice=price(Z,ts,cg,full,())[0];cost=float(gprice[:,2:4].max());row['geometry']=cost
        if cost>=1:continue
        variants.append((Z,gain,len(rows)-1))
        break
    candidate=variants[0][0] if variants else None
    # Test the *same* two physical sites before and after the selected change, using certified complete integrals.
    watched=[140,328];bodies=[K[0],*[K[k] for k in watched]]
    if candidate is not None:bodies.extend(candidate[k] for k in watched)
    mats,counts=integrate(bodies,o)
    old=[list(map(str,distance(z,mats[0]))) for z in mats[1:3]]
    new=[list(map(str,distance(z,mats[0]))) for z in mats[3:]]
    if variants and all(arb(a[1]).upper()<arb(b[0]).lower() for a,b in zip(new,old)):
        candidate,gain,selected=variants[0]
        np.savez_compressed(o/'accepted_physical_two_peak_and_complete_metric_world_after_late_prefix_four.npz',
            parent=parent,world=digest(candidate),selected_controls=candidate[active],knots=active,target=target.sha,
            gain=gain,centers=centers,radii=radii,coefficients=coef)
    np.savez_compressed(o/'finite_two_period_and_registered_tensor_direction_from_the_actual_late_parent.npz',centers=centers,radii=radii,weights=weights,coef=coef,parent=parent)
    rec=dict(parent_run=48504768268,original=parent,frozen_target=target.sha,fit=status,profile_centers=centers.tolist(),
        work=[float(e.max()),float(phi.max())],old_changed_held=base.tolist(),unchanged_held_upper=outside,
        old_period=Hbound,harmonic_knots=len(ids),changed_time_geometry=[len(held),len(cg)],trials=rows,chosen=selected,
        directed_old=old,directed_new=new,integral_counts=counts,endpoint_diameter=proof['initial_physical_diameter'],endpoint_signed=proof['signed'],endpoint_image=proof['image_motion'])
    report(o,'the_two_physical_marked_period_peaks_and_complete_registered_metric_after_the_late_fourth_prefix.json',rec)
    print('physical two-peak full-metric and geometry verdict',rows,old,new,selected,flush=True)

if __name__=='__main__':main()
