"""Connect actual registered torus sections in Euclidean space and price one frozen tensor."""
import inspect
import json
from pathlib import Path

import numpy as np
from flint import ctx

import physical_chord_path as raw
import selected_embedded_reference as reg
from selected_physical_section_graph_input import ID,ZIP

fit=raw.fit
OUT='a_complete_piecewise_physical_torus_movie_with_rigidly_aligned_sections_and_a_fixed_tensor.json'
PAR='actual_clock_sections_integer_quaternion_edges_and_the_white_torus_tensor_comparison.npz'
QDEN=2**24


def restore(p):
    # Recover the world before the latest nonadjacent raw replacements, then restore those replacements.
    code=inspect.getsource(raw.recover)
    code=code.replace("env=dict(parent.__dict__)",
                      "env={**parent.__dict__,'ID':ID,'ZIP':ZIP}")
    env={**raw.__dict__,'ID':ID,'ZIP':ZIP}
    exec(compile(code,'restore-the-whole-material-chord-parent','exec'),env)
    K,ts,g,old,ref,proof,spots=env['recover']()
    rec=json.loads((p/raw.OUT).read_text())
    if rec['source']!=fit.digest(K) or rec['target']!=ref.sha or not rec['finished']:
        raise ArithmeticError('inconsistent nonadjacent physical parent')
    if rec['selected']:
        with np.load(p/raw.PAR) as saved:
            arcs=saved['selected_arcs']
            if not np.array_equal(arcs,rec['selected_arcs']):raise ArithmeticError('different accepted raw chords')
            Y=K.copy();M=[z.copy() for z in old]
            for a in arcs:
                raw.replace(Y,K,ts,a)
                if a[3]&1:
                    for u,v in zip(M,old):raw.replace(u,v,ts,a)
            if fit.digest(Y)!=rec['world_sha'] or not np.array_equal(saved['material_digests'],[fit.digest(v) for v in M]):
                raise ArithmeticError('raw world or anchored material state failed restoration')
            K,old=Y,M
    return K,ts,g,old,ref,proof,spots,rec


def section(K,k,ts,g,layers,A,q):
    t=float(ts[k]);c=fit.context_at(g,ts,t,layers)
    code=inspect.getsource(reg.material)
    old="return (z+mix(g['f']['shift_time'],t,g['f']['registered_shift']))%1.,J"
    if code.count(old)!=1:raise ArithmeticError('background registration changed')
    code=code.replace(old,old+',U')
    env=reg.__dict__.copy();exec(compile(code,'preserve-the-full-spatial-material-two-jet','exec'),env)
    z,J,U=env['material'](q,t,c)
    origin=g['maps'];j,a=reg.time_row(origin['knots'],t)
    b=a@(origin['centers'][j:j+2]/int(origin['denominator']))
    P=K[k]/reg.DEN
    orig=reg.rational_jets(A.jets(P),b)
    scale=np.sqrt(g['astar']/np.linalg.norm(np.cross(orig[:,1],orig[:,2]),axis=1).mean())
    jet=scale*reg.rational_jets(reg.Basis(z,*reg.SH,2).jets(P),b)
    T=J@jet[:,1:3]
    H=np.einsum('pia,pabk,pjb->pijk',J,jet[:,[3,4,4,5]].reshape(-1,2,2,3),J)
    H+=np.einsum('pija,pak->pijk',U,jet[:,1:3])
    return np.concatenate([jet[:,:1],T,H[:,[0,0,1],[0,1,1]]],axis=1)


def rotations(A,B,X,Y):
    from scipy.spatial.transform import Rotation
    covariance=[np.eye(3),B.reshape(-1,3).T@A.reshape(-1,3),(Y-Y.mean(0)).T@(X-X.mean(0))]
    result=[]
    for m in covariance:
        u,_,v=np.linalg.svd(m)
        u[:,-1]*=np.linalg.det(u@v)
        quat=Rotation.from_matrix(u@v).as_quat()
        if quat[np.argmax(abs(quat))]<0:quat=-quat
        ticks=np.rint(QDEN*quat).astype(np.int64)
        if not any(np.array_equal(ticks,p[0]) for p in result):result.append((ticks,Rotation.from_quat(ticks).as_matrix()))
    return result


def extremes(T):
    G=T@T.swapaxes(-1,-2)
    mid=(G[...,0,0]+G[...,1,1])*.5
    rad=np.hypot((G[...,0,0]-G[...,1,1])*.5,G[...,0,1])
    return np.array([np.max(1.-mid+rad),np.max(mid+rad-1.)])


def entire(A,B,sub,beta=0.):
    diff=B-A;C=diff@diff.swapaxes(-1,-2)
    rel=(C[:,0,0]+C[:,1,1])*.5+np.hypot((C[:,0,0]-C[:,1,1])*.5,C[:,0,1])
    if not -4<beta<=0:raise ArithmeticError('invalid physical edge scale')
    vals=[extremes((A+x*diff)/np.sqrt(1+beta*x*(1-x))) for x in np.linspace(0.,1.,sub+1)]
    lo,upper=np.max(vals,axis=0);qmin=1.+beta/4
    low_slip=max(0.,float(rel.max())+(1.-lo)*beta)
    up_slip=max(0.,-(1.+upper)*beta)
    err=max(lo,upper)
    return float(err),float(max(lo+low_slip/(4*sub*sub*qmin),upper+up_slip/(4*sub*sub*qmin))),[float(lo),float(upper)]


def choose_scales(A,B):
    angles=np.arange(14)*np.pi/14
    v=np.stack((np.cos(angles),np.sin(angles)),axis=1)
    a=v@A;b=v@B
    d=np.sum((a-b)**2,axis=2);x=np.sum(a*a,axis=2);y=np.sum(b*b,axis=2)
    def span(e):
        if min(x.min(),y.min())<1-e or max(x.max(),y.max())>1+e:return 1.,-1.
        lower=np.max((-d-(np.sqrt(np.maximum(0.,1+e-x))+np.sqrt(np.maximum(0.,1+e-y)))**2)/(1+e))
        upper=np.min(((np.sqrt(np.maximum(0.,x-1+e))+np.sqrt(np.maximum(0.,y-1+e)))**2-d)/(1-e))
        return max(-3.75,float(lower)),min(0.,float(upper))
    l=0.;h=.998
    if span(h)[0]>span(h)[1]:return [0]
    for j in range(12):
        mid=(l+h)/2
        low,high=span(mid)
        if low<=high:h=mid
        else:l=mid
    low,high=span(h)
    vals=(0.,(low+high)/2)
    return list(dict.fromkeys(int(np.rint(w*2**20)) for w in vals))


def geometry(F,r,fun):
    X=F[:,0];T=F[:,1:3];N=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(N,axis=1)
    if np.min(area)<=1e-10:return np.full(3,np.inf)
    N=N/area[:,None];G=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G))
    b=np.einsum('pik,pk->pi',F[:,[3,4,4,5]],N).reshape(-1,2,2)
    k=float(np.max(np.abs(np.linalg.eigvalsh(L@b@L.swapaxes(1,2)))))
    best=np.empty((len(X),2));idx=np.empty((len(X),2),dtype=np.int32)
    fun(len(X),np.ascontiguousarray(X),np.ascontiguousarray(N),best,idx)
    D=X[idx]-X[:,None];square=np.einsum('pib,pib->pi',D,D)
    if np.min(square)<=0:return np.full(3,np.inf)
    chord=2*np.einsum('pb,pib->pi',N,D)/square
    return r*np.array([k,np.max(-chord),np.max(chord)])


def best(incoming,n,first,last,scale):
    costs=np.full(n,np.inf);count=np.full(n,2**30,int);prev=np.full(n,-1,int)
    costs[first]=0.;count[first]=0
    for j in range(1,n):
        for k,e in incoming[j]:
            i=e['i']
            if e['geometry'] is not None and e['geometry']*scale>=1.:continue
            v=max(costs[i],e['cost'])
            if (v,count[i]+1)<(costs[j],count[j]):
                costs[j],count[j],prev[j]=v,count[i]+1,k
    if not np.isfinite(costs[last]):return np.inf,[]
    path=[];j=last
    while j!=first:
        k=prev[j];path.append(k)
        j=next(e['i'] for m,e in incoming[j] if m==k)
    return float(costs[last]),path[::-1]


def finite_edge_floor(initial,g,endpoint,edges):
    from flint import arb
    from forward_bounds import I,Spline,radius
    from affine_conformal_rows import DEN
    shape=Spline(I(initial/DEN))
    b=I(g['maps']['centers'][0].astype(float)/int(g['maps']['denominator']))
    pole=I(1.)-I(radius(b))*shape.radius
    if pole.l<=0:raise ArithmeticError('global bound on the initial conformal map lost')
    x,y=shape.first
    largest=0.
    for i in range(-8,9):
        for j in range(-8,9):
            z=I(np.roll(y.l,(i,j),axis=(0,1)),np.roll(y.h,(i,j),axis=(0,1)))
            largest=max(largest,radius(x+z),radius(x-z))
    # A straight shortest parameter lift has each material coordinate increment at most 1/2.
    length=arb(float((I(largest)/(2*pole.sq())).h))
    sig=arb(endpoint['signed'][0]['lower']).lower()
    diameter=arb(endpoint['raw_diameter']).lower()
    motion=(sig*diameter).lower()
    floor=(motion**2/(motion**2+3*edges**2*length**2)).lower()
    n=1
    while arb(3*n*n)*length**2/999999 < motion**2:n+=1
    a=6*edges**2*length**2
    free_scale_floor=min((arb(1)/3).lower(),(2*motion**2/(a+(a*a+4*motion**4).sqrt())).lower())
    e=arb(1)/1000000;m=1
    while 6*m*m*length**2*e<motion**2*(1-e*e):m+=1
    return dict(free_continuous_scale_relative_lower=str(free_scale_floor),
                free_continuous_scale_necessary_edges_for_one_ppm=m,
                raw_intrinsic_diameter_upper=str(length),raw_centered_motion_lower=str(motion),
                straight_edges=edges,common_epsilon_lower=str(floor),necessary_edges_for_one_ppm=n)


def main():
    from scipy.spatial.transform import Rotation
    from flint import arb
    from affine_conformal_rows import Periods
    from simultaneous_physical_edge_rotations import options
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,g,layers,ref,ep,spots,old=restore(p)
    with np.load(p/'true_controls_and_directions_after_the_accepted_ninth_torus_mixture.npz') as a:
        q=a['held_material'].copy();held=a['held_time'].copy();gt=a['geometry_time'].copy()
        nodes=a['nodes'].copy();dirs=a['complete_directions'].copy()
    A=fit.Basis(fit.points((97,109),.437),*fit.SH,1)
    qg=fit.unique_rows(np.vstack((g['BG'].x,fit.points((45,53),.591),spots[:,1:3],fit.points((61,67),.749))))
    hshape=(31,35);qh=fit.points(hshape)
    pool=np.vstack((q,qg,qh))
    qi=np.arange(len(q));gi=len(q)+np.arange(len(qg));hi=len(q)+len(qg)+np.arange(len(qh))
    L=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    cand=np.unique(np.r_[np.linspace(0,len(ts)-1,49).astype(int),[np.argmin(abs(ts-t)) for t in np.linspace(0,1,33)],
                         0,1,2,3,4,7,12,23,32,64,140,164,168,192,193,194,292,315,len(ts)-1])
    modes=[(0,0.),(0,.125),(1,.125),(0,-.125)]
    proj=fit.Projector()
    endpoint_nets=[]
    for f,s in modes:
        C=fit.ticks(ts,nodes,dirs[f][:,:fit.ND],s)
        M=fit.material_ticks(ts,nodes,dirs[f][:,fit.ND:],s)
        ends=proj.world(K[[0,-1]],C[[0,-1]])
        fit.det_margin(M[[0,-1]],g['locks'].radius)
        endpoint_nets.append((ends,M))
    from released_affine_harmonic_endpoints import candidates as affine_candidates
    physical,affine_info=affine_candidates(K[[0,-1]],fit,ref)
    for j,ends in enumerate(physical):
        if any(np.array_equal(ends,m[0]) for m in endpoint_nets):continue
        endpoint_nets.append((ends,np.zeros_like(endpoint_nets[0][1])))
        modes.append(('affine_harmonic',j))
    released=np.array([164,315],dtype=int)
    interior,interior_response=affine_candidates(K[released],fit,ref)
    new_sections={}
    for slot,k in enumerate(released):
        new_sections[int(k)]={}
        for idx,world in enumerate(interior[:,slot]):
            if np.array_equal(world,K[k]):continue
            if any(np.array_equal(world,v) for v in new_sections[int(k)].values()):continue
            new_sections[int(k)][-idx-1]=world
    vertices=[];jets=[];groups=[]
    length=len(cand)
    for z,k in enumerate(cand):
        ids=[]
        options_here=range(len(modes)) if z in (0,length-1) else (0,*new_sections.get(k,{}))
        for mode in options_here:
            Y=K;ls=layers
            if mode>0:
                Y=K.copy();ends,M=endpoint_nets[mode];Y[k]=ends[0 if z==0 else -1]
                ls=layers+[M]
            elif mode<0:
                Y=K.copy();Y[k]=new_sections[k][mode]
            ids.append(len(vertices));vertices.append((int(k),mode))
            jets.append(section(Y,int(k),ts,g,ls,A,pool))
        groups.append(ids)
    cand=np.asarray([k for k,mode in vertices]);tt=ts[cand];n=len(cand)
    weights=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    endpoints={};proofs={};cache={}
    # Exact argument-wise memoization leaves the native area enclosures and diameter tree unchanged.
    globals_end=fit.preserved.__globals__['end_proof'].__globals__
    def memo(fn):
        found={}
        def apply(P,b,*args):
            key=(fit.digest(P),np.asarray(b.l).tobytes(),np.asarray(b.h).tobytes(),args)
            if key not in found:found[key]=fn(P,b,*args)
            return found[key]
        return apply
    original={k:globals_end[k] for k in ('initial_cap','endpoint_area')}
    globals_end.update({k:memo(fn) for k,fn in original.items()})
    try:
        for first in groups[0]:
            for last in groups[-1]:
                a,b=vertices[first][1],vertices[last][1]
                pair=(fit.digest(endpoint_nets[a][0][0]),fit.digest(endpoint_nets[b][0][-1]))
                if pair in cache:cp=cache[pair]
                elif a or b:
                    Y=K.copy();Y[0]=endpoint_nets[a][0][0];Y[-1]=endpoint_nets[b][0][-1]
                    cp=fit.preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],weights,ep)
                else:cp=ep
                cache[pair]=cp
                valid=all(arb(x['lower'])>arb(3)/10 for x in cp['signed']) and arb(cp['image_motion'])>0
                endpoints[str((a,b))]=dict(valid=bool(valid),diameter=cp['initial_physical_diameter'],
                     signed=[v['lower'] for v in cp['signed']],image=cp['image_motion'])
                if valid:proofs[first,last]=cp
    finally:
        globals_end.update(original)
    white=[L@x[qi,1:3] for x in jets]
    sample=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//245)),
       [np.argmax(np.linalg.eigvalsh(h@h.swapaxes(-1,-2))[:,1]) for h in white],
       [np.argmin(np.linalg.eigvalsh(h@h.swapaxes(-1,-2))[:,0]) for h in white]])
    radius=float(arb(ep['initial_physical_diameter']).upper())/10
    gates=ep['signed']
    if min(float(arb(v['lower']).lower()) for v in gates)<=.3 or not arb(ep['image_motion'])>0:
        raise ArithmeticError('endpoint motion gates do not hold')
    base=old.get('peak',old['baseline'])
    S=dict(source=fit.digest(K),target=ref.sha,baseline=base,endpoint=ep,
           material_sites=len(q),geometric_sites=len(qg),times=tt.tolist(),selected=False,rounds=[],
           endpoint_modes=modes,endpoint_pairs=endpoints,vertices=vertices,affine_period_trials=affine_info,interior_marked_response=interior_response,
           endpoint_proofs={str(v):pr for v,pr in proofs.items()},
           released_interior_knots=released.tolist())
    incoming=[[] for _ in tt];edges=[];raw_save=dict(knot_index=cand,material=q,geometry=qg)
    def save():
        if edges:
            raw_save['edge_vertices_quaternions_and_scales']=np.asarray([
                [e['i'],e['j'],*e['q'],e['beta_ticks']] for e in edges],dtype=np.int64)
            raw_save['edge_measured_costs']=np.asarray([
                [e['lower'],e.get('upper',np.nan),np.nan if e['geometry'] is None else e['geometry'],
                 float(e['full'])] for e in edges],dtype=float)
        fit.report(o,OUT,S);np.savez_compressed(o/PAR,**raw_save)
    save()
    arcs=[]
    for h in range(length-1):
        js=sorted(set(j for j in (h+1,h+2,h+4,h+7,h+12,h+21,h+35,length-1) if h<j<length))
        arcs.extend((i,j) for b in js for i in groups[h] for j in groups[b])
    for i,j in arcs:
        a=white[i][sample];b=white[j][sample]
        X=jets[i][qi[sample],0];Y=jets[j][qi[sample],0]
        for ticks,R in rotations(a,b,X,Y):
            for bt in choose_scales(a,b@R):
                lo,_,_=entire(a,b@R,4,bt/2**20)
                e=dict(i=i,j=j,q=ticks.tolist(),beta_ticks=bt,cost=lo,lower=lo,full=False,geometry=None)
                incoming[j].append((len(edges),e));edges.append(e)
    S['edges']=len(edges);S['endpoint_sampled_sides']={str(j):extremes(white[j]).tolist() for j in groups[0]+groups[-1]};save()
    enriched=set()
    def enrich(k,threshold,scale):
        e=edges[k];i,j=e['i'],e['j']
        if (i,j) in enriched or len(enriched)>=26:return 0
        enriched.add((i,j))
        geo_sample=np.arange(0,len(qg),max(1,len(qg)//260))
        F,G=jets[i][gi[geo_sample]],jets[j][gi[geo_sample]]
        X,Y=jets[i][qi[sample],0],jets[j][qi[sample],0]
        a,b=white[i][sample],white[j][sample]
        seed=[R for _,R in rotations(a,b,X,Y)]
        proposed,count=options(a,b,F,G,radius*scale,g['fun'],threshold,seed,joint_scale=True)
        existing={(*v['q'],v['beta_ticks']) for _,v in incoming[j] if v['i']==i}
        added=0
        for state in proposed:
            if tuple(state.tolist()) in existing:continue
            qhat=state[:4];bt=int(state[4])
            R=Rotation.from_quat(qhat).as_matrix()
            lo,_,_=entire(a,b@R,4,bt/2**20)
            v=dict(i=i,j=j,q=qhat.tolist(),beta_ticks=bt,cost=lo,lower=lo,full=False,geometry=None,pressure_rows=count)
            incoming[j].append((len(edges),v));edges.append(v);added+=1
        S.setdefault('aligned_contact_choices',[]).append([i,j,count,added])
        return added
    best_seen=base
    for epoch in range(64):
        contenders=[]
        for (first,last),cp in proofs.items():
            scale=float(arb(cp['initial_physical_diameter']).upper())/(10*radius)
            bound,path=best(incoming,n,first,last,scale)
            if path:contenders.append((bound,len(path),first,last,scale,path))
        if not contenders:break
        lower,_,first,last,scale,path=min(contenders,key=lambda row:row[:4])
        S['last_finite_graph_lower']=float(lower) if np.isfinite(lower) else None
        if not path:break
        if lower>=best_seen-1e-7:
            useful=sorted(path,key=lambda k:-edges[k]['lower'])[:3]
            if sum(enrich(k,best_seen,scale) for k in useful)>0:save();continue
            break
        r=dict(round=epoch,path=path,lower=lower,endpoints=[first,last]);S['rounds'].append(r)
        for k in path:
            e=edges[k]
            if e['full']:continue
            i,j=e['i'],e['j'];R=Rotation.from_quat(e['q']).as_matrix()
            low,upper,side=entire(white[i],white[j]@R,48,e['beta_ticks']/2**20)
            e.update(cost=low,lower=low,upper=upper,full=True,sides=side)
        bound=max(edges[k]['upper'] for k in path)
        if bound>=best_seen-1e-7:
            # Refine the one-dimensional bound when its width changes the decision.
            for k in path:
                e=edges[k]
                if e['upper']<best_seen-1e-7 or e['lower']>=best_seen-1e-7:continue
                i,j=e['i'],e['j'];R=Rotation.from_quat(e['q']).as_matrix()
                lo,refined_upper,side=entire(white[i],white[j]@R,192,e['beta_ticks']/2**20)
                e.update(cost=lo,lower=lo,upper=refined_upper,sides=side)
            bound=max(edges[k]['upper'] for k in path)
            if bound>=best_seen-1e-7:
                if max(edges[k]['lower'] for k in path)<best_seen-1e-7:
                    r['unresolved_time_margin']=bound;save();break
                r['full_tensor_lower']=max(edges[k]['lower'] for k in path)
                for k in sorted(path,key=lambda k:-edges[k]['lower'])[:2]:enrich(k,best_seen,scale)
                save();continue
        for k in path:
            e=edges[k]
            if e['geometry'] is not None:continue
            i,j=e['i'],e['j'];R=Rotation.from_quat(e['q']).as_matrix()
            f,h=jets[i][gi],jets[j][gi]@R
            # The physical chords use this C2 temporal reparameterization at every junction.
            clock=np.unique(np.r_[np.linspace(0.,1.,11),(gt[(gt>=tt[i])&(gt<=tt[j])]-tt[i])/(tt[j]-tt[i])])
            geom=np.zeros(3)
            for u in clock:
                v=u**3*(10.-15.*u+6.*u*u)
                denom=1+(e['beta_ticks']/2**20)*v*(1-v)
                geom=np.maximum(geom,geometry((1-v)*f+v*h,radius*np.sqrt(denom),g['fun']))
                if not np.all(np.isfinite(geom)):break
            e['geometry']=float(max(geom));e['geometric_sides']=geom.tolist()
            # The radius factor depends on the chosen endpoints, so this edge can remain admissible elsewhere.
        if any(edges[k]['geometry']*scale>=1 for k in path):
            r['geometric_exclusions']=[k for k in path if edges[k]['geometry']*scale>=1]
            for k in r['geometric_exclusions'][:2]:enrich(k,best_seen,scale)
            save();continue
        from section_edge_polynomials import verify
        wrong=[];tensor_wrong=[];unresolved=0
        for k in path:
            e=edges[k];i,j=e['i'],e['j']
            key=str((first,last))
            box=e.setdefault('all_time_binary_jets',{})
            if key not in box or box[key]['epsilon']>best_seen-1e-7:
                box[key]=verify(jets[i][gi],jets[j][gi],white[i],white[j],
                                np.asarray(e['q']),radius*scale,best_seen-1e-7,g['fun'],e['beta_ticks']/2**20)
                box[key]['epsilon']=best_seen-1e-7
            proof=box[key]
            if any(w['negative'] for w in proof['metric']):
                e['lower']=max(e['lower'],proof['epsilon']);e['cost']=max(e['cost'],e['lower'])
                tensor_wrong.append([k,proof['metric']])
            if any(w['negative'] for w in proof['focal']+proof['pair']):
                e['geometry']=max(e['geometry'],float(np.nextafter(1./scale,np.inf)))
                wrong.append([k,proof['focal'],proof['pair']])
            unresolved+=sum(w['undecided'] for w in proof['focal']+proof['pair']+proof['metric'])
        if wrong or tensor_wrong:
            r['all_time_signed_foot_exclusions']=wrong;r['all_time_tensor_exclusions']=tensor_wrong;save();continue
        r['all_time_polynomial_remainders']=unresolved
        r['all_time_binary_site_rows']=[dict(edge=k,**edges[k]['all_time_binary_jets'][str((first,last))]) for k in path]
        r['physical_upper']=bound
        best_seen=bound
        rows=[[int(cand[edges[k]['i']]),int(cand[edges[k]['j']]),*edges[k]['q']] for k in path]
        S.update(selected=True,peak_interval=[max(edges[k]['lower'] for k in path),bound],
                 geometry_peak=scale*max(edges[k]['geometry'] for k in path),pose_edges=rows,
                 endpoint=proofs[first,last],selected_endpoint_modes=[vertices[first][1],vertices[last][1]])
        S['scale_denominator_ticks']=[edges[k]['beta_ticks'] for k in path]
        S['selected_edge_indices']=list(path)
        raw_save['scale_denominator_ticks']=np.array(S['scale_denominator_ticks'],dtype=np.int64)
        S['pose_vertex_modes']=[[vertices[edges[k]['i']][1],vertices[edges[k]['j']][1]] for k in path]
        raw_save.update(pose_edges=np.array(rows,dtype=np.int64),endpoint_modes=np.array(S['selected_endpoint_modes']),
                        pose_vertex_modes=np.array(S['pose_vertex_modes'],dtype=int));save()
        hmax=0.;area=[];Hstar=ref.period(hshape)
        for k in path:
            e=edges[k];i,j=e['i'],e['j'];R=Rotation.from_quat(e['q']).as_matrix()
            f,h=jets[i][hi,1:3],jets[j][hi,1:3]@R
            for u in (0.,.25,.5,.75,1.):
                T=((1.-u)*f+u*h)/np.sqrt(1+(e['beta_ticks']/2**20)*u*(1.-u))
                H=Periods(T.reshape(*hshape,2,3))
                hmax=max(hmax,float(fit.distances(H.H[None],Hstar)[0]))
                area.append(float(H.density.mean()))
        S['geometric_sides']=(scale*np.max([edges[k]['geometric_sides'] for k in path],axis=0)).tolist()
        S['marked_H_peak']=hmax;S['area_ratio_window']=[min(area)/area[0],max(area)/area[0]];save()
        if bound-lower<1e-6:break
    if S['selected']:
        m=S['selected_endpoint_modes'][0]
        limits=finite_edge_floor(endpoint_nets[m][0][0],g,S['endpoint'],len(S['pose_edges']))
        if any(S['scale_denominator_ticks']):
            limits.pop('common_epsilon_lower');limits.pop('necessary_edges_for_one_ppm')
        S['polygonal_metric_floor']=limits
        save()
    if S['selected']:
        from positive_area_edge_scale import prices as area_prices
        path=S['selected_edge_indices']
        area_rows=[];a0,b0=S['selected_endpoint_modes'];cp=S['endpoint']
        scale=float(arb(cp['initial_physical_diameter']).upper())/(10*radius)
        for k in path:
            e=edges[k];i,j=e['i'],e['j'];R=Rotation.from_quat(e['q']).as_matrix()
            args=(white[i],white[j]@R,jets[i][hi,1:3],jets[j][hi,1:3]@R,e['beta_ticks']/2**20)
            try:
                out=area_prices(*args)
                if out['all_time_site_upper']-max(out['sampled_sides'])>1.5e-3:
                    out=area_prices(*args,160)
            except ArithmeticError as err:
                S['area_interpolation_unresolved_at_edge']=[k,str(err)]
                break
            out['finite_geometric_upper']=scale*e['geometry']*out['radius_factor']
            area_rows.append(out)
        if len(area_rows)==len(path):
            S['separate_quadrature_area_movie']=dict(endpoint_modes=[a0,b0],area_grid=hshape,edges=area_rows,
                all_time_site_upper=max(v['all_time_site_upper'] for v in area_rows),
                sampled_sides=np.max([v['sampled_sides'] for v in area_rows],axis=0).tolist(),
                finite_geometric_upper=max(v['finite_geometric_upper'] for v in area_rows))
        save()
    if S['selected'] and any(S['selected_endpoint_modes']):
        from directed_energy_pairs import integrate,distance
        a,b=S['selected_endpoint_modes']
        ends=[endpoint_nets[a][0][0],endpoint_nets[b][0][1]]
        cache={}
        known=p/'the_full_registered_metric_and_harmonic_field_after_the_actual_one_thirty_second_torus_step.json'
        if known.exists():
            previous=json.loads(known.read_text())
            if previous['source']==old['source']:
                prior=previous['current_world_certified_marked_matrices']
                for k,H in zip(prior['ids'],prior['matrices']):
                    if k in (0,len(K)-1):cache[fit.digest(K[k])]=list(map(arb,H))
        missing={fit.digest(C):C for C in ends if fit.digest(C) not in cache}
        if missing:
            values,_=integrate(list(missing.values()),o);cache.update(zip(missing,values))
        H=[cache[fit.digest(C)] for C in ends]
        lo,up=distance(*H)
        S['directed_endpoint_H']=dict(matrices=[list(map(str,V)) for V in H],
            generalized_range=[str(lo),str(up)],common_lower=str(((lo-1)/(lo+1)).lower()))
    # The free denominator also searches rotations whose one-parameter scale missed the window.
    from continuous_scales_on_the_section_graph import search as free_scale_search
    def save_free(data):
        S['free_world_scale_graph']=data
        save()
    free=free_scale_search(white,jets,gi,sample,edges,proofs,geometry,g['fun'],best_seen,save_free)
    if free['selected']:
        left,right=free['endpoint_vertices']
        cp=proofs[left,right]
        free['endpoint']=cp
        free['endpoint_modes']=[vertices[left][1],vertices[right][1]]
        free['motion_edge_lower_bound']=finite_edge_floor(
            endpoint_nets[vertices[left][1]][0][0],g,cp,len(free['relative_poses_and_clock_denominators']))
        free['motion_edge_lower_bound'].pop('common_epsilon_lower')
        free['motion_edge_lower_bound'].pop('necessary_edges_for_one_ppm')
        Hstar=ref.period(hshape)
        hmax=0.;area=[]
        for edge in free['relative_poses_and_clock_denominators']:
            i,j=edge['source_vertex'],edge['target_vertex'];R=Rotation.from_quat(edge['relative_quaternion']).as_matrix()
            A0=jets[i][hi,1:3];A1=jets[j][hi,1:3]@R
            den=np.asarray(edge['q_ticks'])/free['denominator']
            for pos in (0.,.25,.5,.75,1.):
                qval=np.interp(pos,np.linspace(0.,1.,len(den)),den)
                T=((1.-pos)*A0+pos*A1)/np.sqrt(qval)
                H=Periods(T.reshape(*hshape,2,3))
                hmax=max(hmax,float(fit.distances(H.H[None],Hstar)[0]))
                area.append(float(H.density.mean()))
        free['finite_marked_H_peak']=hmax
        free['area_relative_to_initial']=[min(area)/area[0],max(area)/area[0]]
        save_free(free)
    # Audit the strongest retained edge on small true material rectangles with
    # exact endpoint area intervals and the full ordered registered two-jets.
    chosen=None
    if free['selected']:
        edge=max(free['relative_poses_and_clock_denominators'],key=lambda v:max(v['finite_geometry']))
        chosen=(edge['source_vertex'],edge['target_vertex'],edge['relative_quaternion'],
                dict(q_ticks=edge['q_ticks'],denominator=free['denominator']),
                proofs[tuple(free['endpoint_vertices'])])
    elif S['selected']:
        k=max(S['selected_edge_indices'],key=lambda idx:edges[idx]['geometry'])
        edge=edges[k]
        chosen=(edge['i'],edge['j'],edge['q'],dict(beta_ticks=edge['beta_ticks']),S['endpoint'])
    if chosen is not None:
        from true_registered_section_edge_boxes import run as verify_boxes
        i,j,ticks,profile,cp=chosen
        try:
            S['true_spatial_feet_on_one_edge']=verify_boxes(qg,jets,gi,vertices,K,ts,g,layers,
                new_sections,endpoint_nets,cp,i,j,ticks,profile)
        except ArithmeticError as exc:
            S['true_spatial_box_remainder']=str(exc)
        save()
    S['finished']=True;save()
    print('whole straight physical sections in proper relative poses', {k:S.get(k) for k in
        ('source','baseline','selected','peak_interval','geometry_peak','pose_edges')},flush=True)


if __name__=='__main__':
    main()
