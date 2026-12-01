"""Fit the full fixed saddle sphere with integrated strain fields and both bending functions."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from r935_global_saddle_face_spins_and_spatial_fields import World,NewMesh
from r935_quadratic_saddle_bendings_and_global_spatial_corrections import prepare
from r935_interval_registration_of_both_saddle_correction_fields import certificate
from r935_global_upper_and_two_sided_tangent_fits_in_physical_coordinates import methods
from r935_solve_the_eight_cap_stadium_on_its_fixed_initial_tensor import weights,native
from r935_solve_the_opposite_spins_on_the_complete_eight_cap_stadium import certified_radius_proposal
from r935_predict_and_correct_a_material_chord_on_the_full_closed_sphere import pole_report


def short(r):
    return {k:r[k] for k in ('eta','rms','k_tau','ball','shared_chord','material_lower_over_initial_upper_D')}


def local_centers(W,labels,radii,cap):
    out=[]
    for u,p in labels:
        X=W.basis(np.array([u]),np.array([p]))[0][0,0].copy()
        from r935_saddle_on_the_two_faces_and_the_thick_parallel_rim import HEIGHT
        if u<=2:X[2]=HEIGHT
        if u>=3:X[2]=-HEIGHT
        for rad in radii:
            if all(r!=rad or np.linalg.norm(X-np.array(c))>.12 for c,r in out):
                out.append((X.tolist(),rad))
                if len(out)>=cap:return out
    return out


def label_set(r):
    g=max(r['phases'],key=lambda z:z['eta'])
    k=max(r['phases'],key=lambda z:z['k_tau'])
    b=min(r['phases'],key=lambda z:z['minimum_signed_squared_ball'])
    ls=[g['gram_point'],k['curvature_point'],*b['ball'][:2]]
    for p in r['short_long_partners'][:2]:ls.extend(p['labels'])
    return ls,[g['beta'],k['beta'],b['beta']]


def independent_line(q,W,d,t):
    u=np.array([.31,1.61,2.43,2.89,3.2,4.86]);p=np.array([.18,1.02,2.2,4.32,5.57,.32])
    old,J=W.six(u,p,t,q,True);h=2.e-5;fd=(W.six(u,p,t,q+h*d)-W.six(u,p,t,q-h*d))/(2*h)
    err=abs(fd-J@d)
    return dict(time=t,unit_direction=float(np.linalg.norm(d)),max_error_by_jet=err.max(axis=(0,2)).tolist())


def main(cfg,src,out):
    t0=time.monotonic_ns();costs={};io_cost=0
    def pay(key,fn):
        st=time.monotonic_ns()
        try:return fn()
        finally:
            a=costs.setdefault(key,[0,0]);a[0]+=1;a[1]+=time.monotonic_ns()-st
    def io(fn):
        nonlocal io_cost
        st=time.monotonic_ns()
        try:return fn()
        finally:io_cost+=time.monotonic_ns()-st
    par=io(lambda:json.loads((src/'summary.json').read_text()))
    h=hashlib.sha256(json.dumps(cfg['material_descriptor'],sort_keys=True,ensure_ascii=False,separators=(',',':')).encode('utf-8')).hexdigest()
    if h!=cfg['target'] or par['fixed_sha256']!=h:raise ValueError('wrong fixed whole material')
    from fractions import Fraction as Q
    S=Q(281,100);kap=Q(cfg['material_descriptor']['exact_parameters']['shear']);upper=Q(cfg['certified_initial_diameter_upper_rational'])
    if 4*S*S+kap**2*S**4>=upper**2 or float(upper)!=cfg['certified_initial_diameter_upper']:raise ValueError('diameter enclosure mismatch')
    cand=[r for r in par['search_branches'] if r.get('independent') and r.get('controls')]
    if not cand:raise ValueError('the exact selected official parent has no completed measured branch')
    rec=min(cand,key=lambda r:weights([r['independent']]))
    if rec['kind']!=cfg['parent_kind'] or rec['accepted']!=cfg['parent_branch_accepted']:raise ValueError('changed branch selection')
    op=pay('restore actual saddle, complete position and eight witnesses',lambda:World(cfg))
    op.kind=rec['kind'];op.par=tuple(rec['parameters']);oldq=np.asarray(rec['controls'])
    extra,carry=label_set(rec['independent']);extra.extend(op.Wlabels.T.tolist())
    g0=[pay('material sites to resolve the old measured residual in horizontal coordinates',lambda s=s:NewMesh(op,oldq,s,extra)) for s in cfg['training']]
    centers=pay('local broad Cartesian supports on current complete-shell residuals',lambda:local_centers(op,extra,cfg['local_radii'],cfg['local_cap']))
    W,fits=pay('true face strains, two atomic bending functions and all their polarized second-order corrections',
               lambda:prepare(cfg,op,oldq,g0,centers))
    q=np.zeros(W.dim)
    grids=[pay('same reference and polar tangents for whole spatial response',lambda s=s:NewMesh(W,q,s,extra)) for s in cfg['training']]
    hold=pay('independent angular and radial grid',lambda:NewMesh(W,q,cfg['validation'],[]))
    ph=sorted(set(cfg['times']+carry));iv=cfg['validation_times']
    doc=dict(identity=cfg['identity'],fixed_sha256=h,parent_run=cfg['parent_run'],parent_branch=rec['kind'],
        parameters=op.par,parent_accepted_spatial=rec['accepted'],parent_controls=oldq.tolist(),
        parent_exclusive_science_ns=par['exclusive_science_ns'],actual_source_fit=fits,
        original_space_dimension=W.n_orig,original_witnesses=W.Wlabels.T.tolist(),
        foreign_branch_counts=[(r['kind'],r.get('accepted')) for r in par['search_branches'] if r['kind']!=rec['kind']],
        local_centers=centers,faces=[[[a.tolist() for a in p] for p in face] for face in W.polys],
        scales=W.scales.tolist(),additional_controls=q.tolist(),accepted_spatial=0,iterations=[],
        source_work_times=ph,proved_initial_diameter_upper=float(upper),new_testing_radius=.1*float(upper),qualified=False,continuous_qualification=False)
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    def save():
        k='unitemized numerical setup, state selection and complete-trajectory comparisons'
        costs[k]=[1,max(0,time.monotonic_ns()-t0-io_cost-sum(v[1] for a,v in costs.items() if a!=k))]
        doc.update(costs=costs,exclusive_science_ns=sum(v[1] for v in costs.values()),additional_controls=q.tolist())
        def dump():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(dump)
    cache={}
    def read(grid,t,co,grad):
        key=id(grid),tuple(t),co.tobytes(),grad
        if key not in cache:
            def calc():
                r,rows=grid.residuals(co,t,grad,cfg['active'])
                poles=[]
                for g in t:
                    v,j=pole_report(W,co,g,grad,grid.tau);rows.extend(j);poles.append(v)
                r['eta']=max(r['eta'],max(v['eta'] for v in poles));r['k_tau']=max(r['k_tau'],grid.tau*max(v['absolute_curvature_peak'] for v in poles));r['physical_poles']=poles
                return r,rows
            if len(cache)>36:cache.clear()
            cache[key]=pay('whole new shape on material labels, true six jets, poles, signed balls and shared chords',calc)
        return cache[key]
    doc['initial_independent']=read(hold,iv,q,False)[0];save()
    print('INTEGRAL_START',op.kind,rec['accepted'],W.dim,short(doc['initial_independent']),flush=True)
    rng=np.random.default_rng(cfg['seed']);dr=rng.normal(size=W.dim)*W.scales;dr/=max(1.,np.linalg.norm(dr))
    doc['signed_independent_differential']=pay('centered two-sided position and derivative check',lambda:independent_line(q,W,dr,.68123))
    for ni in range(cfg['iterations']):
        if time.monotonic_ns()-t0>(cfg['seconds']-cfg['reserve'])*10**9:break
        base=[read(g,ph,q,True) for g in grids];s0=weights([r for r,_ in base])
        proposals,model=pay('all position, bending, local side and curvature columns in common polar and cone steps',
            lambda:methods(q,W,grids,ph,base,ni,cfg))
        # Use a true finite saddle bending correction to the proposed first-order field as an extra curve.
        options=[(name,d,ni%2==0) for name,d in proposals]
        options.extend((name,d,ni%2!=0) for name,d in proposals)
        if ni==0:
            d=np.zeros_like(q)
            for f in (0,1):
                a=W.n_orig+f*W.np+W.nv+len(W.pairs);d[a:a+W.nt]=1.
            options.insert(0,('direct rectangular strain integral on the two full faces',d,False))
        step=dict(model=model,attempts=[]);doc['iterations'].append(step);accepted=False
        for name,d,second in options:
            for a in cfg['scales']:
                move=a*d
                if second:
                    # This is a finite correction of the proposed direction; existing columns remain in the body.
                    move=W.compensation(move)
                if np.max(abs(move))<1e-13:continue
                move,trace=pay('eight actual terminal labels and both rigid registration branches',
                    lambda:certified_radius_proposal(W,q,move))
                nc=q+move
                if np.max(abs(move))<1e-13 or W.macro(nc)[0]['affine_debt']>=0:continue
                try:res=[read(g,ph,nc,False)[0] for g in grids]
                except (np.linalg.LinAlgError,ValueError,FloatingPointError) as exc:
                    step['attempts'].append(dict(name=name,scale=a,second=second,error=repr(exc)));continue
                score=weights(res);accepted=bool(score<s0-1e-8 and min(r['min_distinct_node_distance'] for r in res)>1e-11)
                step['attempts'].append(dict(name=name,scale=a,second=second,actual_controls_linf=float(np.max(abs(move))),
                    score=score,accepted=accepted,observations=[short(r) for r in res],amplitude_preprojection=trace))
                if accepted:
                    q=nc;doc['accepted_spatial']+=1;step['actual_controls']=q.tolist();break
            if accepted:break
        save()
        if not accepted:break
    final=read(hold,iv,q,False)[0];doc['independent']=final
    doc['registration']=pay('independent true two-hand rigid fits',lambda:hold.registered(q,iv[::2]))
    doc['certificates']=pay('eight source points and the two material marks using exact stored polynomial coefficients',
        lambda:{str((c,a)):certificate(W,q,c,a) for c in (False,True) for a in ((True,False) if op.kind=='ruled' else (True,))})
    save()
    ls,st=label_set(final)
    print('INTEGRAL_FINAL',h,doc['accepted_spatial'],short(final),'actual_worst_labels',ls[:4],'phases',st,
        {k:[v['terminal_two_chiralities'],v['noncongruence']] for k,v in doc['certificates'].items()},
        'paid',sum(k[0] for k in costs.values()),doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('config','parent','output'):ap.add_argument('--'+k,type=Path,required=True)
    ns=ap.parse_args();main(json.loads(ns.config.read_text()),ns.parent,ns.output)
