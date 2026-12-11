"""Bind the accepted integer world and material shift before recomputing the complete harmonic and tensor direction."""
import hashlib
import inspect
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import score_saved_actual_fourier_directions as previous
from full_interpolated_box_minimax import full_direction
from selected_embedded_reference import frame

old=previous.old
fit=old.fit
ID=48684254976
ZIP='a8c16e6dda02473788b44695870126bb71713b6c2037d0bbc419e99616dcd1d3'
OUT='the_full_registered_metric_and_harmonic_field_after_the_actual_one_thirty_second_torus_step.json'
PAR='actual_world_updates_after_the_new_saved_one_thirty_second_torus_step.npz'


def main():
    ctx.prec=185
    p=Path('previous')
    o=Path('world')
    o.mkdir(exist_ok=True)
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    parent=json.loads((p/previous.OUT).read_text())
    rec=json.loads((p/'the_next_complete_world_and_material_step_on_the_accepted_ninth_torus_mixture.json').read_text())
    if bound['run']!=ID or bound['sha256']!=ZIP or rec['selected']!=3 or parent['selected']!=14 or not rec['all_candidates_processed']:
        raise ArithmeticError('wrong returned physical mixture')
    trial=rec['trials'][3]
    with np.load(p/previous.PAR) as data:
        if int(data['selected'])!=14 or str(data['source'])!=parent['source'] or str(data['target'])!=rec['target']:
            raise ArithmeticError('wrong returned world or static metric')
        C0=data['selected_ticks'].copy();M0=data['material_ticks'].copy()
        qheld=data['held_material'].copy();held=data['held_time'].copy()
    with np.load(p/'true_controls_and_directions_after_the_accepted_ninth_torus_mixture.npz') as data:
        C1=data['selected_ticks'].copy();M1=data['material_ticks'].copy()
        prior_clock=data['geometry_time'].copy()
        if (str(data['source'])!=rec['source'] or str(data['target'])!=rec['target'] or
                not np.array_equal(data['held_material'],qheld) or not np.array_equal(data['held_time'],held)):
            raise ArithmeticError('changed actual ninth grid or frozen reference')
    last=json.loads((p/'returned_full_box_receipt.json').read_text())
    n=8+int(last['chosen'] is not None)
    original=fit.restore_selected_steps
    def restore(p,manifest,K,layers,proof,proj,target,radius):
        K,proof,radii=original(p,manifest,K,layers,proof,proj,target,radius)
        if fit.digest(K)!=parent['source'] or target!=rec['target'] or np.min(fit.det_margin(M0,radius))<=0:
            raise ArithmeticError('physical or material ancestry mismatch')
        K=proj.world(K,C0)
        if fit.digest(K)!=parent['world_sha'] or fit.digest(K)!=rec['source'] or np.min(fit.det_margin(M1,radius))<=0:raise ArithmeticError('wrong first selected update')
        layers.append(M0)
        K=proj.world(K,C1)
        if fit.digest(K)!=rec['world_sha'] or fit.digest(K)!='543129787d545947505276c236f9386a8203f2035899bce7922007f98b926e57':raise ArithmeticError('wrong new one thirty-second world')
        layers.append(M1)
        return K,rec['endpoint'],radii+[str(parent['endpoint']['initial_physical_diameter']),str(rec['endpoint']['initial_physical_diameter'])]
    old.seven.CACHE['audit']=[]
    old.AUDITS.clear()
    hotspots=np.asarray(trial['held_sites'])
    src=inspect.getsource(fit.main)
    src=src[:src.index('    dirs=[];ls=[]')]+"""    return K,ts,g,layers,ref,proof,proj,A,qheld,Lwide,work,gt,wide,st,rows,motion,nodes,vref,spots
"""
    change=old.exchange.replace_one
    src=change(src,"    _,hotq,hott=stats","    pre=np.unique(np.r_[pre,PEAK[:,0]])\n    _,hotq,hott=stats")
    src=change(src,"qheld[np.argsort(-hotq)[:96]])))","qheld[np.argsort(-hotq)[:96]],PEAK[:,1:])))")
    src=change(src,"    work=np.unique(","    nodes=np.unique(np.r_[nodes,PEAK[:,0]])\n    work=np.unique(")
    src=change(src,"    st=[];rows=[];ends=[];audits=[]","    vref=np.r_[vref,metric_values(ref,g['hgrid'])]\n    st=[];rows=[];ends=[];audits=[]")
    env={**fit.__dict__,'restore_selected_steps':restore,'Values':old.Values,'metric_values':old.metric_values,'PEAK':hotspots}
    exec(compile(src,'differentiate-at-the-selected-ninth-physical-mixture','exec'),env)
    K,ts,g,layers,ref,proof,proj,A,q,L,work,gt,wide,st,rows,motion,nodes,vref,spots=env['main'](
        [old.seven.TAG+str(j).zfill(4) for j in range(1,n+1)],continue_frozen=True)
    if not np.array_equal(qheld,q):raise ArithmeticError('independent material net changed')
    with np.load(p/'returned_full_box_directions.npz') as oldnet:
        gt=np.unique(np.r_[gt,oldnet['geometry_time'],prior_clock])
    before=max(trial['held_sides'])
    S=dict(source=fit.digest(K),target=ref.sha,baseline=trial['held_sides'],fields=[],trials=[],selected=None)
    raw=dict(nodes=nodes,held_material=q,held_time=held,geometry_time=gt)
    directions=[]
    def save():
        fit.report(o,OUT,S)
        np.savez_compressed(o/PAR,source=S['source'],target=ref.sha,**raw,complete_directions=np.stack(directions))
    direction,meta=full_direction(rows,motion,nodes,vref,.005)
    if not np.isfinite(direction).all():raise ArithmeticError('nonfinite full direction')
    directions.append(direction)
    S['fields'].append(dict(method='full temporal box',meta=meta))
    save()
    print('saved first actual global direction at the accepted ninth mixture',direction.shape,flush=True)
    from directed_energy_pairs import integrate,distance
    from scipy.linalg import eigvalsh
    coarse=np.unique(np.r_[np.arange(0,len(ts),7),0,24,140,164,len(ts)-1])
    hh=fit.sample_H(K,ts,ts[coarse],fit.Basis(fit.points((31,35)),*fit.SH,1),(31,35))
    qa,qb=max(((i,j) for i in range(len(coarse)) for j in range(i)),key=lambda v:eigvalsh(hh[v[0]],hh[v[1]])[-1])
    ids=sorted(set(map(int,[0,164,coarse[qa],coarse[qb],len(ts)-1])))
    matrices,leaves=integrate([K[j] for j in ids],o)
    pairs=[]
    for j,matrix in enumerate(matrices):
        for a in range(j):
            l,h=distance(matrix,matrices[a])
            pairs.append([ids[a],ids[j],str(l),str(h),str(((l-1)/(l+1)).lower())])
    S['current_world_certified_marked_matrices']=dict(ids=ids,matrices=[list(map(str,m)) for m in matrices],counts=leaves,pairs=pairs)
    save()
    print('directed actual recovered parent harmonic pairs',pairs,flush=True)
    direction,meta=fit.augmented(st,rows,motion,ts,nodes,vref,1.35,2.9,1.10)
    if not np.isfinite(direction).all():raise ArithmeticError('nonfinite integrated direction')
    directions.append(direction)
    S['fields'].append(dict(method='full integrated three Gram and measured harmonic least squares',meta=meta))
    save()
    del rows,st
    subset=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//340)),
        [np.argmin(np.linalg.norm((q-xy+.5)%1.-.5,axis=1)) for xy in hotspots[:,1:]]])
    ht=np.unique(np.r_[hotspots[:,0],held[::11],nodes[::5],0.,1.])
    order=np.r_[np.intersect1d(held,ht),np.setdiff1d(held,ht)]
    geometry=fit.unique_rows(np.vstack((g['BG'].x,fit.points((45,53),.591),spots[:,1:3],fit.points((61,67),.749))))
    wide.update(BG=fit.Basis(geometry,*fit.SH,2),q=q,Hinv=L)
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    bank=[directions[0],directions[1],.5*(directions[0]+directions[1])]
    screened=[]
    for j,a in enumerate(bank):
        for gain in (.125,.0625,.046875,.03125,.0234375,.015625,.0078125):
            C=fit.ticks(ts,nodes,a[:,:fit.ND],gain);M=fit.material_ticks(ts,nodes,a[:,fit.ND:],gain)
            Y=proj.world(K,C);ls=layers+[M]
            det=float(np.min(fit.det_margin(M,g['locks'].radius)))
            i=len(S['trials']);r=dict(family=j,gain=gain,determinant=det);S['trials'].append(r)
            if det>0:
                val,sites,num=previous.local_price(Y,ts,g,ls,q[subset],L[subset],A,ht,before)
                r.update(screen=val.tolist(),first_sites=sites.tolist(),screen_times=num)
                if max(val)<=before+1e-9:screened.append((float(max(val)),i))
            save()
    best=before
    for _,i in sorted(screened):
        r=S['trials'][i];gain=r['gain'];a=bank[r['family']]
        C=fit.ticks(ts,nodes,a[:,:fit.ND],gain);M=fit.material_ticks(ts,nodes,a[:,fit.ND:],gain)
        Y=proj.world(K,C);ls=layers+[M]
        ends=fit.preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,proof)
        d=float(arb(ends['initial_physical_diameter']).upper());marks=[float(arb(a['lower']).lower()) for a in ends['signed']]
        r.update(diameter=d,signed=marks,image=ends['image_motion'])
        if min(marks)<=.3 or not arb(r['image'])>0:save();continue
        val,sites,num=previous.local_price(Y,ts,g,ls,q,L,A,order,best-1e-7)
        r.update(held_sides=val.tolist(),held_sites=sites.tolist(),held_times=num);save()
        if num!=len(held) or max(val)>=best-1e-7:continue
        eval_env=dict(wide)
        eval_env['material_map']=lambda xy,t:fit.material(xy,t,fit.context_at(g,ts,t,ls))
        geom=[]
        for block in np.array_split(gt,max(1,(len(gt)+15)//16)):
            u=fit.price(Y,ts,block,eval_env,())[0];geom.extend(u.tolist())
            if np.max(u[:,2:4])*d/g['D']>=1.:break
        k=float(np.max(np.asarray(geom)[:,2:4])*d/g['D']);r.update(geometry=k,geometry_times=len(geom));save()
        if k>=1. or len(geom)!=len(gt):continue
        best=float(max(val));S.update(selected=i,world_sha=fit.digest(Y),endpoint=ends)
        raw.update(selected_ticks=C,material_ticks=M,selected_geometry=np.array(geom));save()
        ht2=np.unique(np.r_[gt[::4],hotspots[:,0],0.,1.])
        r['characters']=old.world_values(Y,ts,g,ht2,ref,(39,45))
        HH=fit.sample_H(Y,ts,ht2,fit.Basis(fit.points((39,45)),*fit.SH,1),(39,45))
        r['marked_H_peak']=float(np.max(fit.distances(HH,ref.period((39,45)))));save()
    S['all_candidates_processed']=True;save()
    print('full new directions on the retained third physical mix',dict(selected=S['selected'],base=S['baseline'],
               world=S.get('world_sha'),winner=S['trials'][S['selected']] if S['selected'] is not None else None),flush=True)


if __name__=='__main__':main()
