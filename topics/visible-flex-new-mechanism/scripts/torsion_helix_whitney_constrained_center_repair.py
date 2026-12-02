"""Repair actual returned skin neck cells by admissible centers in the old hull.

Pass the previous public checkpoints JSONL or one complete archived mixed-cell
row. The archived initial mixed complex is not rerun. Candidate packs use
convex weights and the exact feasible intervals of each proposed segment.
"""
import argparse
import hashlib
import json
import os
import time

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')

import numpy as np
from itertools import combinations
from scipy.spatial.distance import cdist
import torsion_helix_whitney_global_skin as skin
from torsion_helix_true_band_minimax import Core,ROWS,ScientificCheckpoint,json_safe


def source_row(path,rank,ns,shrink,radius):
    with open(path,'rb') as stream:
        raw=stream.read()
    try:
        single=json.loads(raw)
    except json.JSONDecodeError:
        single=None
    if isinstance(single,dict) and 'critical_centers' in single:
        rows=[single]
    else:
        rows=[]
        for line in raw.splitlines():
            q=json.loads(line)
            if q.get('kind')=='full_analytic_finite_skin_mixed_cells':
                rows.extend(q['value']['rows'])
    rows=[x for x in rows if x['rank']==rank and x['all_finite_jets_interpolate'] and (ns==0 or x['s_samples']==ns)
          and (shrink==0. or abs(x['shrink']-shrink)<1.e-10)
          and (radius==0. or abs(x['inward_r']-radius)<1.e-8)]
    if not rows:
        raise ValueError('No complete matching mixed-cell result in the archived input')
    mesh=max(x['s_samples'] for x in rows)
    rows=[v for v in rows if v['s_samples']==mesh]
    return max(rows,key=skin.score),hashlib.sha256(raw).hexdigest()


def topology_error(b):
    b=(list(b)+[0,0,0])[:3]
    return abs(b[0]-1)+abs(b[1]-1)+abs(b[2])


def symmetry(ns,nu):
    if ns%2:
        raise ValueError('Use even s samples for the actual half-turn')
    idx=np.arange(ns*nu)
    j,k=np.divmod(idx,ns)
    v=(nu-1)/2
    off=((j-v)*.2718281828459045)%1.
    jr=nu-1-j
    offr=((jr-v)*.2718281828459045)%1.
    kr=np.rint(-k-off-offr).astype(int)%ns
    return np.stack([idx,j*ns+(k+ns//2)%ns,jr*ns+kr,jr*ns+(kr+ns//2)%ns])


def limited_meb(c):
    best=None
    for n in range(1,len(c)+1):
        for ids in combinations(range(len(c)),n):
            sub=c[list(ids)]
            if n==1:
                weights=np.array([1.])
            else:
                v=sub[1:]-sub[0]
                gram=v@v.T
                a=np.linalg.lstsq(gram,.5*np.diag(gram),rcond=1.e-13)[0]
                weights=np.r_[1.-np.sum(a),a]
            if min(weights)<-2.e-9:
                continue
            weights=np.maximum(0.,weights);weights/=sum(weights)
            ball=weights@sub
            d2=np.sum((c-ball)**2,axis=1)
            radius=float(np.max(d2[list(ids)]))
            if max(d2)>radius+2.e-9*(1+radius):
                continue
            if best is None or radius<best[0]:
                w=np.zeros(len(c));w[list(ids)]=weights
                best=(radius,w)
    if best is None:
        raise ArithmeticError('Could not reconstruct a convex enclosing-center proposal')
    return best[1]


def allowed_intervals(a,b,c0,n,r,t,slack):
    v=b-a
    A=t*np.dot(v,v)
    if A<1.e-16:
        return []
    d=a-c0
    B=2*t*(d@v)-2*r*(n@v)
    C=t*np.einsum('ij,ij->i',d,d)-2*r*np.einsum('ij,ij->i',n,d)-slack
    disc=B*B-4*A*C
    ix=disc>0.
    square=np.sqrt(disc[ix])
    lower=np.maximum(0.,(-B[ix]-square)/(2*A))
    upper=np.minimum(1.,(-B[ix]+square)/(2*A))
    spans=sorted((float(l),float(h)) for l,h in zip(lower,upper) if l<h)
    left=0.;good=[]
    for lo,hi in spans:
        if lo>left:
            good.append((left,lo))
        left=max(left,hi)
    if left<1.:
        good.append((left,1.))
    return good


def worst_faces(model,r,t,count):
    sc=t*(1.-t)
    lo=np.maximum(0.,(r*r-t*t*model.B)/sc)
    hi=np.minimum(model.M,(r*r-t*t*model.A)/sc)
    good=(hi>=lo-2.e-13*(1.+r*r))&(hi>=-2.e-13)
    ids=np.where(good)[0]
    ids=ids[np.argsort(hi[ids])[::-1]]
    ret=[]
    for i in ids:
        key=list(model.keys[i])
        center=np.mean(model.centers[key],axis=0)
        if all(np.linalg.norm(center-z)>.16*r for z,_ in ret):
            ret.append((center,key))
        if len(ret)>=count:
            break
    q=np.sort(hi[good])[-min(16,int(np.sum(good))):]
    return [j for _,j in ret],float(np.mean(q))


def candidates(faces,centers,perm,base,n,r,t,slack,limit):
    # Each vector is represented by nonnegative weights over existing centers.
    # Orbit copies use the exact material D2 permutations, preserving convexity.
    proposals=[]
    for ids in faces:
        if len(ids)<2:
            continue
        ids=np.asarray(ids,int)
        w=limited_meb(centers[ids])
        center=w@centers[ids]
        nearby=np.argsort(np.linalg.norm(centers-center,axis=1))
        far=[int(i) for i in nearby if i not in ids][:6]
        plan=[(ids,w)]
        for j in far:
            # An interior detour can avoid an original exterior forbidden ball.
            for f in (.18,.36):
                plan.append((np.r_[ids,j],np.r_[(1.-f)*w,f]))
        for support,top in plan:
            dest=top@centers[support]
            for i in ids:
                a=centers[i]
                intervals=allowed_intervals(a,dest,base,n,r,t,slack)
                for low,high in intervals:
                    if high-low<1.e-5:
                        continue
                    for u in (low+.997*(high-low),low+.62*(high-low)):
                        vv=np.r_[i,support]
                        ww=np.r_[1.-u,u*top]
                        pack=np.stack([ww@centers[perm[g,vv]] for g in range(4)])
                        # Original symmetries can repeat a center; keep the full
                        # orbit only if distinct. Fixed-axis proposals are handled below.
                        dist=cdist(pack,pack)
                        groups=[]; reps=[]
                        for k in range(4):
                            same=next((q for q,j in enumerate(reps) if dist[k,j]<1.e-8),None)
                            if same is None:
                                same=len(reps);reps.append(k)
                            groups.append(same)
                        unique=pack[reps]
                        if np.min(cdist(unique,centers))<.018*r:
                            continue
                        d=unique[:,None,:]-base[None,:,:]
                        clearance=np.min(t*np.sum(d*d,axis=-1)-2*r*np.einsum('uij,ij->ui',d,n))
                        if clearance<slack*.8:
                            continue
                        score=float(u/(1+np.linalg.norm(unique[0]-center)/r))
                        rec=dict(priority=score,sites=unique,group=groups,reps=reps,
                                 support=vv,weights=ww,from_cell=ids,margin=clearance)
                        if all(np.min(cdist(unique,p['sites']))>.05*r for p in proposals):
                            proposals.append(rec)
                        else:
                            for j,p in enumerate(proposals):
                                if np.min(cdist(unique,p['sites']))<=.05*r and score>p['priority']:
                                    proposals[j]=rec;break
    proposals.sort(key=lambda q:q['priority'],reverse=True)
    return proposals[:limit]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True)
    ap.add_argument('--rank',type=int,choices=(4,6),default=6)
    ap.add_argument('--s-samples',type=int,default=0)
    ap.add_argument('--shrink',type=float,default=0.)
    ap.add_argument('--inward-r',type=float,default=0.)
    ap.add_argument('--stages',type=int,default=5)
    ap.add_argument('--proposals',type=int,default=3)
    ap.add_argument('--worst-cells',type=int,default=4)
    ap.add_argument('--clearance',type=float,default=1.e-8)
    ap.add_argument('--checkpoint-file',default='skin_center_repair_checkpoints.jsonl')
    o=ap.parse_args()
    if skin.gudhi.__version__!='3.11.0' or min(o.stages,o.proposals,o.worst_cells)<1 or o.clearance<=0.:
        ap.error('Use the archived GUDHI build and positive continuation controls')
    start=time.perf_counter_ns()
    cp=ScientificCheckpoint(o.checkpoint_file)
    try:
        prev,sha=source_row(o.input_checkpoint,o.rank,o.s_samples,o.shrink,o.inward_r)
        row=next(q for q in ROWS if q['index']==o.rank)
        core=Core(row,stored_period=row['source_period'])
        r,t=prev['inward_r'],prev['shrink']
        ns,nu=prev['s_samples'],prev['u_rows']
        p,n,labels=skin.sample(core,ns,nu,prev['halfwidth'])
        base=p-r*n
        centers=base.copy()
        perm=symmetry(ns,nu)
        ids=prev['critical_cell']
        verified=np.max(abs(centers[ids]-np.asarray(prev['critical_centers'])))
        diam=np.sqrt(np.max(cdist(base,base,'sqeuclidean')))+2*r
        if verified>1.e-8 or abs(diam-prev['skin_D'])>1.e-8 or not prev['all_finite_jets_interpolate']:
            raise ArithmeticError('Source does not reconstruct the archived admissible input sites')
        cp.save('actual_previous_mixed_cell',dict(sha256=sha,row=prev,reconstruction=verified))
        faces=[ids]
        topology=topology_error(prev['betti'])
        best=prev['skin_radius_bound']; tail=None
        trail=[]; evaluations=0
        for stage in range(o.stages):
            props=candidates(faces,centers,perm,base,n,r,t,o.clearance,o.proposals)
            if not props and stage==0:
                # The old checkpoint stores one extremal simplex, not its runners-up.
                # Reconstruct this one selected complex only if those omitted cells are needed.
                model=skin.Mixed(centers)
                initial_obs=model.level(r,t)
                if abs(initial_obs['skin_radius_bound']-best)>2.e-8:
                    raise ArithmeticError('The selected initial mixed-cell level changed')
                faces,tail=worst_faces(model,r,t,max(2,o.worst_cells))
                cp.save('previously_unrecorded_initial_ranked_cells',dict(cells=faces,tail=tail))
                props=candidates(faces,centers,perm,base,n,r,t,o.clearance,o.proposals)
            if not props:
                cp.save('constrained_segments_blocked',dict(stage=stage,faces=faces))
                break
            choices=[]
            for ix,q in enumerate(props):
                sites=q['sites']
                newc=np.vstack((centers,sites))
                state=skin.Mixed(newc)
                obs=state.level(r,t)
                newfaces,score=worst_faces(state,r,t,o.worst_cells)
                dcalc=np.sqrt(np.max(cdist(newc,newc,'sqeuclidean')))+2*r
                if abs(dcalc-diam)>2.e-8:
                    raise ArithmeticError('Convex sites changed the exact extreme diameter')
                g=topology_error(obs['betti'])
                reach=obs['skin_radius_bound']
                moved=all(set(faces[0])!=set(v) for v in newfaces[:1])
                equal=reach>=best-1.e-8*max(1.,best)
                improve=(g<topology or (g==topology and (reach>best+1.e-8 or
                         (equal and (score<tail-1.e-10 if tail is not None else moved)))))
                key=(-g,reach,-score)
                dep=dict(stage=stage,proposal=ix,old_center_count=len(centers),
                    generated=q,received=obs,D=dcalc,radius_over_D=reach/dcalc,
                    archived_band_material_over_D=skin.MATERIAL[o.rank][0]/dcalc,
                    tail_variance_mean=score,worst_cells=newfaces,eligible=bool(improve))
                cp.save('fully_remeasured_constrained_center_proposal',dep)
                evaluations+=1
                if improve:
                    choices.append((key,ix,q,obs,score,newfaces))
            if not choices:
                cp.save('guard_rejected_all_center_additions',dict(stage=stage,old_radius=best,
                      old_topology=topology,old_tail=tail,evaluations=evaluations))
                break
            _,ix,q,obs,tail,faces=max(choices,key=lambda item:item[0])
            offset=len(centers)
            centers=np.vstack((centers,q['sites']))
            extra=np.array([[offset+q['group'][g^j] for j in q['reps']] for g in range(4)])
            perm=np.column_stack((perm,extra))
            topology=topology_error(obs['betti']);best=obs['skin_radius_bound']
            chosen=dict(stage=stage,selected_proposal=ix,sites=q['sites'],support=q['support'],
                  weights=q['weights'],reps=q['reps'],group=q['group'],margin=q['margin'],
                  critical=obs['critical_cell'],betti=obs['betti'],reach_bound=best,
                  radius_over_D=best/diam,unchanged_D=diam)
            trail.append(chosen);cp.save('accepted_feasible_hull_orbit',chosen)
            if topology==0 and best>.1005*diam and skin.MATERIAL[o.rank][0]>.3*diam:
                break
        result=dict(options=vars(o),source_sha256=sha,source_rank=o.rank,source_r=r,
             source_shrink=t,source_s=ns,source_u=nu,source_initial_radius=prev['skin_radius_bound'],
             source_initial_betti=prev['betti'],accepted=trail,new_sites=centers[len(base):],
             final_radius_bound=best,final_radius_over_D=best/diam,D=diam,
             evaluations=evaluations,science_ns=time.perf_counter_ns()-start,
             scope='Each trial is a real closed geometric finite-site skin. The true continuum ribbon and a common metric require independent checks.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('SKIN_CENTER_REPAIR_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
