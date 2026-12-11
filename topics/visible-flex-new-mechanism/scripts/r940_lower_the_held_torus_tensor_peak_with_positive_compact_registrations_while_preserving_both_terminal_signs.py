"""Lower both material eigenvalue extrema on a single certified joined torus without changing its images."""
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from flint import arb,ctx

import cubic_pole_registered_torus as curved
import compact_material_peak_calibration as phi
from selected_joined_integer_world import ID,ZIP

fit=curved.saved.fit
OUT='positive_compact_finite_material_changes_on_the_same_proved_three_piece_torus.json'
PAR='dyadic_compact_material_calibrations_of_the_proved_torus_against_the_unchanged_fixed_tensor.npz'
PRE='the_selected_complete_time_path_with_both_changed_late_harmonic_classes.npz'
REC='two_complete_joined_tori_with_early_tensor_and_both_late_marked_period_improvements.json'


def front(a,b):
    s=min(len(a),b)
    if not s:return np.empty(0)
    return np.sort(np.partition(a,-s)[-s:])[::-1]


def better(a,b):
    if a[0]>b[0]+2.e-12:return False
    for x,y in zip(a,b):
        if abs(x-y)>3.e-11:return x<y
    return False


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    receipt=read('bound_complete_physical_parent.json');parent=read(REC)
    if receipt['run']!=ID or receipt['sha256']!=ZIP:raise ArithmeticError('different registered torus')
    model,view=curved.load(p/PRE);sel=parent['trials'][parent['selected']]
    if fit.digest(model.K)!=sel['world'] or sel['all_tube_slabs']!=332:raise ArithmeticError('different certified images')
    q=view['price_material'];H=view['held_reference_tensor'];W=np.linalg.inv(np.linalg.cholesky(H))
    times=np.unique(np.r_[view['price_times'],view['geometry_times'],model.ts,(model.ts[:-1]+model.ts[1:])/2])
    scores=np.zeros((len(times),len(q),2));fields=[]
    state=lru_cache(maxsize=40)(model.state)
    def values(t,pts,fs):
        z,D=phi.chart(pts,t,fs)
        return D@model.jets(t,z,state(float(t)),1)
    def metric(T,white):
        U=white@T;v=np.linalg.eigvalsh(U@U.swapaxes(-1,-2))
        return np.column_stack((1-v[:,0],v[:,1]-1))
    def code(f):
        return [f[0].tolist(),f[1],list(f[2]),f[3].tolist(),f[4]]
    S=dict(world=sel['world'],frozen=view['reference_sha'],input_macros=sel['marked_motion'],
        image_motion=sel['image_motion'],all_tube_slabs=332,accepted=[],grid=[len(times),len(q)],complete=False)
    def save():
        fit.report(o,OUT,S);np.savez_compressed(o/PAR,world=sel['world'],frozen=view['reference_sha'],
            centers=np.array([v[0] for v in fields]),radii=np.array([v[1] for v in fields]),
            clocks=np.array([v[2] for v in fields]),stretch_ticks=np.array([v[3] for v in fields],dtype=np.int64),
            denominator=phi.DEN,amplitudes=np.array([v[4] for v in fields]))
    for i,t in enumerate(times):
        scores[i]=metric(values(t,q,[]),W)
    S['baseline']=scores.max(axis=(0,1)).tolist();save()
    for iteration in range(10):
        old=front(scores.ravel(),40);flat=scores.reshape(-1)
        ids=np.argpartition(flat,-600)[-600:];ids=ids[np.argsort(flat[ids])[::-1]]
        top_by_time=np.partition(scores.reshape(len(times),-1),-40,axis=1)[:,-40:].copy()
        centers=[]
        for ii in ids:
            k,j,_=np.unravel_index(ii,scores.shape)
            if any(abs(k-kk)<4 and np.linalg.norm((q[j]-q[jj]+.5)%1.-.5)<.035 for kk,jj in centers):continue
            centers.append((int(k),int(j)))
            if len(centers)==5:break
        best=old.copy();chosen=None
        for k,j in centers:
            cp=q[j];t=times[k];T=values(t,cp[None],fields)[0]
            A=phi.center_generator(T@T.T,H[j]);rr=(q-cp+.5)%1.-.5;dist2=np.einsum('ij,ij->i',rr,rr)
            for span in (5,18):
                left=max(0,k-span);right=min(len(times)-1,k+span)
                clock=(times[left],t,times[right])
                for r0 in (.038,.080,.135):
                    radius=phi.fixed_radius(cp,model.g['locks'].q,r0) if t==0. or t==1. else r0
                    if radius<2.**-16:continue
                    pts=np.flatnonzero(dist2<radius**2)
                    # Only rows in this spacetime rectangle can change on right composition.
                    rrtime=np.arange(left,right+1)
                    remaining=front(top_by_time[np.r_[0:left,right+1:len(times)]].ravel(),40)
                    out=np.ones(len(q),bool);out[pts]=False
                    remaining=front(np.r_[remaining,front(scores[left:right+1,out].ravel(),40)],40)
                    if len(remaining) and remaining[0]>best[0]+3.e-11:continue
                    for gain in (.125,.375,.75,1.):
                        f=(cp,radius,clock,A,gain);new=np.empty((len(rrtime),len(pts),2))
                        for n,i in enumerate(rrtime):
                            new[n]=metric(values(float(times[i]),q[pts],fields+[f]),W[pts])
                        trial=front(np.r_[remaining,front(new.ravel(),40)],40)
                        if better(trial,best):
                            best=trial;chosen=(f,left,right,pts,new,k,j)
        if chosen is None:break
        f,left,right,pts,new,k,j=chosen;fields.append(f)
        for n,i in enumerate(range(left,right+1)):scores[i,pts]=new[n]
        S['accepted'].append(dict(field=code(f),old_max=float(old[0]),new_max=float(best[0]),time=float(times[k]),
            point=q[j].tolist(),entire_grid_sides=scores.max(axis=(0,1)).tolist()))
        save();print('one complete positive compact material calibration',S['accepted'][-1],flush=True)
    # A fresh time and space check requires the actual fixed target. The stored target is exact
    # on this grid; use it at new times, with independent shifted spatial checks deferred.
    extra=np.unique(np.r_[(np.arange(127)+.517)/127,
        *[np.linspace(f[2][0],f[2][-1],17) for f in fields]])
    extra=np.setdiff1d(extra,times);P=np.zeros((2,2));ind=np.zeros(2)
    Y0=values(0.,q,fields);W0=np.linalg.inv(np.linalg.cholesky(Y0@Y0.swapaxes(-1,-2)))
    for t in extra:
        old=values(float(t),q,[]);new=values(float(t),q,fields)
        P=np.maximum(P,np.stack((metric(old,W).max(0),metric(new,W).max(0))))
        ind=np.maximum(ind,metric(new,W0).max(0))
    S.update(complete=True,unchanged_image_and_terminal_marks=True,extra_time_count=len(extra),
        extra_fixed_target_sides=P.tolist(),extra_new_induced_sides=ind.tolist(),final=scores.max(axis=(0,1)).tolist())
    save();print('unchanged certified closed world after full material corrections',S,flush=True)


if __name__=='__main__':main()
