"""Choose coherent integer knot updates from returned actual fields and price their true interpolated movie."""
import inspect
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx

import next_two_physical_world_updates as incoming
from selected_slab_parent import ID, ZIP

fit = incoming.fit
OUT = 'one_integer_knot_path_through_the_returned_whole_world_and_material_torus_fields.json'
PAR = 'actual_knot_states_continuous_world_material_coefficients_and_frozen_torus_metric.npz'


def recover():
    # The host checks the immediate archive and each additional historical ZIP before extraction.
    source = inspect.getsource(incoming.main).split("    old.seven.CACHE['audit']")[0]
    source += """    stage=inspect.getsource(fit.main)
    anchor='    A=Basis(points((97,109),.437)'
    if stage.count(anchor)!=1:raise ArithmeticError('cannot uniquely locate the first post-restore station assembly')
    stage=stage[:stage.index(anchor)]
    stage+="    return K,ts,g,layers,ref,proof,proj,f['actual_hotspots']\\n"
    env={**fit.__dict__,'restore_selected_steps':restore}
    exec(compile(stage,'restore-the-two-retained-physical-steps','exec'),env)
    return env['main']([old.seven.TAG+str(j).zfill(4) for j in range(1,n+1)],continue_frozen=True)
"""
    env = {**incoming.__dict__, 'ID': ID, 'ZIP': ZIP}
    exec(compile(source, 'restore-the-physical-ancestor-of-the-knot-search', 'exec'), env)
    return env['main']()


def best_path(cost, states, base, first, last):
    n, m, _ = cost.shape
    dist = np.full(m, np.inf)
    dist[first] = 0.
    changes = np.full(m, 10**8, dtype=int)
    changes[first] = 0
    prev = np.full((n,m),-1,dtype=int)
    for j in range(n):
        new = np.full(m,np.inf)
        count = np.full(m,10**8,dtype=int)
        for b in states[j+1]:
            scores = np.maximum(dist,cost[j,:,b])
            a = min(states[j],key=lambda x:(scores[x],changes[x]+(x!=b),x!=base,x))
            new[b] = scores[a]
            count[b] = changes[a]+(a!=b)
            prev[j,b] = a
        dist, changes = new,count
    path = np.zeros(n+1,dtype=int)
    path[-1] = last
    for j in range(n-1,-1,-1):
        path[j] = prev[j,path[j+1]]
    return float(dist[last]),path


def main():
    ctx.prec = 185
    p,o = Path('previous'),Path('world')
    o.mkdir(exist_ok=True)
    record = json.loads((p/incoming.OUT).read_text())
    if not record.get('all_candidates_processed'):
        raise ArithmeticError('the previous physical search did not finish')
    K,ts,g,layers,ref,old_end,proj,spots = recover()
    if fit.digest(K)!=record['source'] or ref.sha!=record['target']:
        raise ArithmeticError('different starting world or frozen metric')
    sel = record['selected']
    with np.load(p/incoming.PAR) as archive:
        if str(archive['source'])!=record['source'] or str(archive['target'])!=ref.sha:
            raise ArithmeticError('different physical direction archive')
        nodes,vec,q,held,gt = [archive[k].copy() for k in
            ('nodes','complete_directions','held_material','held_time','geometry_time')]
        if len(vec)!=2 or not np.all(np.isfinite(vec)):
            raise ArithmeticError('two full actual directions required')
        accepted = None if sel is None else (archive['selected_ticks'].copy(),archive['material_ticks'].copy())
    field = [vec[0],vec[1],(vec[0]+vec[1])*.5]
    menus = [(0,0.),(0,.03125),(0,.125),(1,.03125),(1,.125),(2,.0625),(0,-.046875),(1,-.046875)]
    base = 0
    endpoint = old_end
    peak = max(record['baseline'])
    if sel is not None:
        tr=record['trials'][sel]
        actual=(tr['family'],tr['gain'])
        if actual not in menus:menus.append(actual)
        base=menus.index(actual)
        endpoint=record['endpoint']
        peak=max(tr['held_sides'])
    ws,ms,cs=[],[],[]
    for j,(f,s) in enumerate(menus):
        C=fit.ticks(ts,nodes,field[f][:,:fit.ND],s)
        M=fit.material_ticks(ts,nodes,field[f][:,fit.ND:],s)
        if j==base and accepted is not None:
            if not np.array_equal(C,accepted[0]) or not np.array_equal(M,accepted[1]):
                raise ArithmeticError('selected knot controls differ from the archive')
        cs.append(C);ms.append(M);ws.append(proj.world(K,C))
    if fit.digest(ws[base])!=record.get('world_sha',record['source']):
        raise ArithmeticError('the uniform admitted state is a different movie')
    d=float(arb(endpoint['initial_physical_diameter']).upper())
    marks=[str(v['lower']) for v in endpoint['signed']]
    if any(not arb(v)>arb(3)/10 for v in marks) or not arb(endpoint['image_motion'])>0:
        raise ArithmeticError('endpoint and signed material inputs do not pass')
    Y,M=ws[base].copy(),ms[base].copy()
    # Every new shear fixes the same material labels used by the endpoint witnesses.
    g['proof']=endpoint;g['D']=d
    A=g['BA']=fit.Basis(fit.points((97,109),.437),*fit.SH,1)
    L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    xyz=fit.unique_rows(np.vstack((g['BG'].x,fit.points((45,53),.591),spots[:,1:3],fit.points((61,67),.749))))
    geom=dict(g,BG=fit.Basis(xyz,*fit.SH,2),q=q,Hinv=L)
    current=layers+[M]
    geom['material_map']=lambda xy,t:fit.material(xy,t,fit.context_at(g,ts,t,current))
    n,m=len(ts)-1,len(menus)
    si=np.clip(np.searchsorted(ts,held,side='right')-1,0,n-1)
    gi=np.clip(np.searchsorted(ts,gt,side='right')-1,0,n-1)
    ht=[held[si==j] for j in range(n)]
    geo=[gt[gi==j] for j in range(n)]
    e0=np.zeros((n,2));feet=np.zeros((n,2,3))
    for j,t in enumerate(ht):
        if len(t):
            e0[j],feet[j],_=incoming.previous.local_price(Y,ts,g,current,q,L,A,t)
    real=float(e0.max())
    if abs(real-peak)>3e-9:
        raise ArithmeticError(('unchanged frozen tensor calibration did not reproduce',real,peak))
    candidates=np.flatnonzero(np.max(e0,axis=1)>=real-.012)
    pick=sorted(candidates,key=lambda j:-e0[j].max())[:18]
    active={t for j in pick for t in range(max(1,j-1),min(n,j+3))}|{1,n-1}
    endpoint_states=sorted({base,0,2,4})
    states=[list(range(m)) if j in active else [base] for j in range(n+1)]
    states[0]=endpoint_states;states[-1]=endpoint_states
    nearby=set(j for j in range(n) if j in active or j+1 in active)
    quick=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//105)),
        [np.argmin(np.linalg.norm((q-xy+.5)%1.-.5,axis=1)) for xy in feet[pick,:,1:].reshape(-1,2)]])
    cost=np.full((n,m,m),np.inf)
    full=np.zeros((n,m,m),bool)
    sides=np.zeros((n,m,m,2))
    geom_peak=np.zeros((n,m,m))
    safe=np.zeros((n,m,m),bool)
    def put(j,a,b):
        Y[j],Y[j+1]=ws[a][j],ws[b][j+1]
        M[j],M[j+1]=ms[a][j],ms[b][j+1]
    def tensor(j,idx):
        if not len(ht[j]):return np.zeros(2),np.zeros((2,3))
        val,site,_=incoming.previous.local_price(Y,ts,g,current,q[idx],L[idx],A,ht[j])
        return val,site
    def install(path):
        ix=np.arange(len(ts))
        for k in range(m):
            js=ix[path==k];Y[js]=ws[k][js];M[js]=ms[k][js]
        return np.stack([cs[b][j] for j,b in enumerate(path)])
    S=dict(source=fit.digest(ws[base]),parent_world=fit.digest(K),target=ref.sha,baseline=real,
           marks=marks,diameter=endpoint['initial_physical_diameter'],image=endpoint['image_motion'],
           menus=menus,uniform=base,knots=len(ts),registered_grid=[len(held),len(q)],geometry_grid=[len(gt),len(xyz)],
           free_knots=sorted(active),active_slabs=sorted(nearby),rounds=[],selected=False)
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    pairs={}
    endpoints={}
    for a in endpoint_states:
        for b in endpoint_states:
            Y[0]=ws[a][0];Y[-1]=ws[b][-1]
            ep=endpoint if (a,b)==(base,base) else fit.preserved(
                Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,old_end)
            good=all(arb(x['lower'])>arb(3)/10 for x in ep['signed']) and arb(ep['image_motion'])>0
            info=dict(accepted=bool(good),diameter=ep['initial_physical_diameter'],
                marks=[x['lower'] for x in ep['signed']],image=ep['image_motion'])
            endpoints[str((a,b))]=info
            if good:
                pairs[(a,b)]=(ep,float(arb(ep['initial_physical_diameter']).upper())/d)
    S['endpoint_pairs']=endpoints
    if (base,base) not in pairs:raise ArithmeticError('missing uniform retained endpoints')
    saved=dict(nodes=ts,initial_slab_peaks=e0,initial_slab_witnesses=feet,held_time=held,held_material=q,geometry_time=gt)
    def save():
        fit.report(o,OUT,S)
        np.savez_compressed(o/PAR,source=S['source'],target=ref.sha,finite_edge_lower=cost,
            full_edge_checked=full,full_material_sides=sides,geometry_edge_checked=safe,
            geometry_edge_peak=geom_peak,**saved)
    for j in range(n):
        cost[j,base,base]=e0[j].max();sides[j,base,base]=e0[j];full[j,base,base]=True
        for a in states[j]:
            for b in states[j+1]:
                if a==base and b==base:continue
                put(j,a,b)
                try:
                    fit.det_margin(M[j:j+2],g['locks'].radius)
                except ArithmeticError as err:
                    if 'nonpositive continuous material chart margin' not in str(err):raise
                    continue
                score,_=tensor(j,quick);cost[j,a,b]=max(score)
                if not len(ht[j]):full[j,a,b]=True
        if j%32==0:
            save()
    allq=np.arange(len(q))
    for attempt in range(48):
        lowpaths=[]
        for (a,b),(ep,scale) in pairs.items():
            admissible=np.where(safe & (geom_peak*scale>=1.),np.inf,cost)
            bound,path=best_path(admissible,states,base,a,b)
            lowpaths.append((bound,a!=base or b!=base,np.count_nonzero(path!=base),a,b,path))
        lower,_,_,first,last,path=min(lowpaths,key=lambda row:row[:5])
        ep,scale=pairs[first,last]
        r=dict(attempt=attempt,lower=lower,first=first,last=last,changes=int(np.count_nonzero(path!=base)))
        S['rounds'].append(r);save()
        if lower>=real-1e-7:
            S['finite_graph_lower']=lower;break
        C=install(path)
        if any(not np.array_equal(Y[j],ws[k][j]) or not np.array_equal(M[j],ms[k][j])
               for j,k in ((0,first),(-1,last))):
            raise ArithmeticError('endpoint material or physical data changed in reconstruction')
        margin=min(float(np.min(fit.det_margin(M[j:j+2],g['locks'].radius))) for j in range(n))
        if margin<=0:raise ArithmeticError('unexpected failure of the edgewise positive material bound')
        edges=[(j,int(a),int(b)) for j,(a,b) in enumerate(zip(path[:-1],path[1:]))]
        actual=[];witness=[]
        for j,a,b in edges:
            if full[j,a,b]:continue
            v,w=tensor(j,allq);cost[j,a,b]=v.max();sides[j,a,b]=v;full[j,a,b]=True
            actual.append([j,a,b,*map(float,v)]);witness.append(w.tolist())
        achieved=max(cost[e] for e in edges)
        r.update(peak=float(achieved),real_edges=actual,sites=witness)
        if achieved>=real-1e-7:save();continue
        failed=[];gp=0.
        for j,a,b in edges:
            if safe[j,a,b]:
                if geom_peak[j,a,b]*scale>=1.:raise ArithmeticError('excluded geometry edge on selected path')
                continue
            if len(geo[j]):
                v=fit.price(Y,ts,geo[j],geom,())[0]
                z=float(np.max(v[:,2:4]));geom_peak[j,a,b]=z;gp=max(gp,z)
                if z*scale>=1.:
                    failed.append([j,a,b,z*scale])
            safe[j,a,b]=True
        r.update(new_geometry_peak=gp*scale,failed_edges=failed)
        if failed:save();continue
        if achieved< S.get('peak',real)-1e-7:
            S.update(selected=True,peak=float(achieved),world_sha=fit.digest(Y),
                material_sides=np.max([sides[e] for e in edges],axis=0).tolist(),
                actual_world_changed=fit.digest(Y)!=S['source'],
                full_geometry_peak=scale*max(float(geom_peak[e]) for e in edges),
                diameter=ep['initial_physical_diameter'],marks=[v['lower'] for v in ep['signed']],
                image=ep['image_motion'],endpoint=ep,material_det_floor=margin,selected_round=attempt)
            saved.update(path=path.copy(),selected_ticks=C.copy(),material_ticks=M.copy())
            save()
            times=np.unique(np.r_[gt[::5],ts[list(active)],0.,1.])
            H=fit.sample_H(Y,ts,times,fit.Basis(fit.points((39,45)),*fit.SH,1),(39,45))
            r['actual_registered_H_peak']=float(np.max(fit.distances(H,ref.period((39,45)))))
            old_H=fit.sample_H(ws[base],ts,times,fit.Basis(fit.points((39,45)),*fit.SH,1),(39,45))
            r['same_times_initial_H_peak']=float(np.max(fit.distances(old_H,ref.period((39,45)))))
        save()
        # A fully priced minimizing path whose realized score equals the graph lower bound is optimal.
        if achieved<=lower+1e-13:
            S['finite_graph_lower']=lower;break
    if S['selected']:
        from directed_energy_pairs import integrate,distance
        prior=record['current_world_certified_marked_matrices']
        cache={fit.digest(K[i]):[arb(v) for v in mat] for i,mat in zip(prior['ids'],prior['matrices'])}
        chosen=saved['path']
        ends=[ws[int(chosen[k])][k] for k in (0,-1)]
        new={fit.digest(x):x for x in ends if fit.digest(x) not in cache}
        if new:
            matrices,_=integrate(list(new.values()),o)
            cache.update(zip(new,matrices))
        low,high=distance(cache[fit.digest(ends[0])],cache[fit.digest(ends[1])])
        S['directed_final_endpoint_pair']=dict(range=[str(low),str(high)],
            relative_common_lower=str(((low-1)/(low+1)).lower()),
            raw_physical_worlds=[fit.digest(x) for x in ends],
            matrices=[list(map(str,cache[fit.digest(x)])) for x in ends])
    S['finished']=True;save()
    print('actual knot graph full material tensor and endpoint-preserving world',
          {k:S.get(k) for k in ('baseline','selected','peak','finite_graph_lower','world_sha',
                                    'diameter','marks','image','selected_round')},flush=True)


if __name__=='__main__':
    main()
