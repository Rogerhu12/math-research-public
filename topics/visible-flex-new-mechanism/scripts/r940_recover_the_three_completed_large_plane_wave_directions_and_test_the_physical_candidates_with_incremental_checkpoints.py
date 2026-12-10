"""Reuse the completed true large directions, streaming real endpoint, geometry and fixed metric trials."""
from pathlib import Path
import inspect,json,hashlib
import numpy as np
from flint import arb,ctx
import coupled_full_character_spectra as old
from joint_period_physical_torus_step import *
from selected_embedded_reference import frame
from selected_cancelled_full_world_directions import ARCHIVE
from affine_conformal_rows import Periods

OUT='recovering_the_actual_complete_world_directions_on_the_ninth_physical_torus.json'
PAR='recovered_ninth_torus_world_directions_and_tested_physical_controls.npz'


def restore(p,n):
    src=inspect.getsource(old.fit.main)
    k=src.index('    A=Basis(points((97,109),.437)')
    src=src[:k]+"""    return K,ts,g,layers,ref,proof,proj,oldt,f['actual_hotspots'],geo_time,original
"""
    env=old.fit.__dict__.copy();exec(compile(src,'restore-only-no-new-direction-calculation','exec'),env)
    return env['main']([old.seven.TAG+str(j).zfill(4) for j in range(1,n+1)],continue_frozen=True)


def local_price(Y,ts,g,layers,q,L,A,times,ceiling=None):
    peak=np.zeros(2);where=np.zeros((2,3));tested=0
    for t in times:
        c=context_at(g,ts,float(t),layers)
        u=L@frame(Y,ts,t,c,q,A)[0];ev=np.linalg.eigvalsh(u@u.swapaxes(1,2))
        vals=np.stack((1.-ev[:,0],ev[:,1]-1.),axis=1);ii=vals.argmax(0)
        for k in range(2):
            v=vals[ii[k],k]
            if v>peak[k]:peak[k]=v;where[k]=[t,*q[ii[k]].tolist()]
        tested+=1
        if ceiling is not None and max(peak)>ceiling+1e-9:break
    return peak,where,tested


def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    rec=json.loads((p/'returned_full_box_receipt.json').read_text())
    steps=8+int(rec['chosen'] is not None)
    K,ts,g,layers,ref,proof,proj,oldt,spots,gt0,original=restore(p,steps)
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if bound['run']!=old.PARENT or bound['sha256']!=old.ZIP:raise ArithmeticError('different successful physical parent')
    with np.load(p/'checkpoint_from_cancelled_full_physical_movie.npz') as a:
        if str(a['physical_parent'])!=digest(K) or str(a['frozen_target'])!=ref.sha:raise ArithmeticError('archived directions do not fit this physical movie')
        nodes=a['nodes'].copy();D=a['full_integrated_directions'].copy();reduced=a['direction'].copy()
        if len(D)!=3 or D[2].shape!=reduced.shape or not np.all(np.isfinite(D)) or not np.all(np.isfinite(reduced)):raise ArithmeticError('three genuine completed world and material directions required')
    with np.load(p/'returned_full_box_directions.npz') as a:
        if str(a['target_sha'])!=ref.sha:raise ArithmeticError('wrong frozen tensor for old metric comparison')
        stored_world=str(a['world_sha'] if rec['chosen'] is not None else a['previous_sha'])
        if stored_world!=digest(K):raise ArithmeticError('wrong source of held metrics')
        q=a['held_material'].copy();times=a['held_time'].copy();gt=a['geometry_time'].copy()
    before=rec['trials'][rec['chosen']]['held'] if rec['chosen'] is not None else rec['base']
    g['BA']=A=Basis(points((97,109),.437),*SH,1);L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    ex=json.loads((p/old.seven.SAVED).read_text());extra=np.asarray(ex['rows'])[:,:3]
    # Keep exactly the verified previous sites for the held-peak comparison.
    lookup={tuple(v):i for i,v in enumerate(np.rint(q*2**31).astype(np.int64))}
    hot=np.array(sorted({lookup[tuple(x)] for x in np.rint(extra[:,1:]*2**31).astype(np.int64)}),int)
    subset=np.unique(np.r_[hot,np.arange(0,len(q),max(1,len(q)//281))])
    priority=np.unique(np.r_[extra[:,0],ts[[0,23,140,164,168,192,193,194,292,315,328,-1]],nodes[::6]])
    short=q[subset];hs=L[subset];ref_small,active,_=local_price(K,ts,g,layers,short,hs,A,priority)
    candidate_time=np.unique(np.r_[np.intersect1d(times,priority),times[::13],np.intersect1d(times,active[:,0])])
    source_peak=float(before['peak']);testorder=np.r_[np.intersect1d(times,candidate_time),np.setdiff1d(times,candidate_time)]
    geometry=unique_rows(np.vstack((g['BG'].x,points((45,53),.591),spots[:,1:3],points((61,67),.749))))
    wide=dict(g,BG=Basis(geometry,*SH,2),q=q,Hinv=L)
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    raw={};trials=[];best=source_peak;winner=None
    S=dict(source=digest(K),target=ref.sha,previous_archive_sha256=ARCHIVE,baseline=before,selected=None,
           coefficients=int(reduced.size),direction_families=['reduced','full_box','half_mix'],old_grid=[len(times),len(q),len(gt)],trials=trials)
    def save():
        report(o,OUT,S)
        np.savez_compressed(o/PAR,source=np.array(S['source']),target=np.array(S['target']),nodes=nodes,selected=-1 if winner is None else winner,**raw)
    save();bank=[reduced,D[2],.5*(reduced+D[2])];screen=[]
    for j,vec in enumerate(bank):
        for gain in (.375,.1875,.09375,.046875,.0234375,.01171875):
            C=ticks(ts,nodes,vec[:,:ND],gain);M=material_ticks(ts,nodes,vec[:,ND:],gain)
            Y=proj.world(K,C);ls=layers+[M];margin=np.min(det_margin(M,g['locks'].radius))
            row=dict(family=j,gain=gain,material_det_floor=float(margin));trials.append(row);i=len(trials)-1
            if margin>0:
                v,w,k=local_price(Y,ts,g,ls,short,hs,A,candidate_time,source_peak)
                row.update(screen=v.tolist(),seen=k,hot=w.tolist())
                if max(v)<=source_peak+1e-9:screen.append((float(max(v)),i))
            save()
    for _,i in sorted(screen):
        row=trials[i];vec=bank[row['family']];gain=row['gain']
        C=ticks(ts,nodes,vec[:,:ND],gain);M=material_ticks(ts,nodes,vec[:,ND:],gain);Y=proj.world(K,C);ls=layers+[M]
        end=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,proof)
        dd=float(arb(end['initial_physical_diameter']).upper());sig=[float(arb(a['lower']).lower()) for a in end['signed']]
        row.update(diameter=dd,signed=sig,image=end['image_motion'])
        if min(sig)<=.3 or not arb(end['image_motion'])>0:save();continue
        vv,ww,num=local_price(Y,ts,g,ls,q,L,A,testorder,best-1e-7)
        row.update(held_sides=vv.tolist(),held_witnesses=ww.tolist(),held_times_tested=num)
        save()
        if num!=len(times) or max(vv)>=best-1e-7:continue
        local=dict(wide);local['material_map']=lambda xy,t:material(xy,t,context_at(g,ts,t,ls))
        allgeo=[];passed=True
        for part in np.array_split(gt,max(1,(len(gt)+15)//16)):
            z=price(Y,ts,part,local,())[0];allgeo.extend(z.tolist())
            ge=float(np.max(z[:,2:4])*dd/g['D'])
            if ge>=1.:passed=False;break
        row.update(geometry_peak=float(np.max(np.asarray(allgeo)[:,2:4])*dd/g['D']),geometry_times=len(allgeo));save()
        if not passed:continue
        best=float(max(vv));winner=i;S.update(selected=i,world_sha=digest(Y),endpoint=end)
        raw=dict(selected_ticks=C,material_ticks=M,held_material=q,held_time=times,selected_geometry=np.array(allgeo))
        save()
        # The true endpoint motion and complete sampled geometry are saved before the more expensive harmonic solves.
        measure_t=np.unique(np.r_[gt[::4],priority,0.,1.])
        row['marked_harmonic_characters']=old.world_values(Y,ts,g,measure_t,ref,(39,45))
        mat=sample_H(Y,ts,measure_t,Basis(points((39,45)),*SH,1),(39,45))
        row['marked_H_peak']=float(distances(mat,ref.period((39,45))).max())
        save()
    S['all_candidates_processed']=True;save()
    print('recovered complete physical direction trials',dict(selected=winner,source=S['source'],world=S.get('world_sha'),before=before,
         candidates=len(trials),final=trials[winner] if winner is not None else None),flush=True)


if __name__=='__main__':main()
