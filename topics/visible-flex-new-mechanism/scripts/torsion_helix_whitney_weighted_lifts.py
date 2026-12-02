"""Power-cell continuation from the returned equal-radius ribbon skin repair.

Every new site starts at a convex mixture's redundant weight, then receives
only an admissible increase. The weighted alpha filtration uses the actual
regular triangulation. Its weighted enclosing power is evaluated separately.
"""
import argparse
from fractions import Fraction
from itertools import combinations
import json
import os
import time

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')

import numpy as np
from scipy.spatial.distance import cdist
import torsion_helix_whitney_global_skin as skin
import torsion_helix_whitney_constrained_center_repair as repair
from torsion_helix_true_band_minimax import Core,ROWS,ScientificCheckpoint,json_safe


def exact_support(points,weights):
    # Exact arithmetic on the represented doubles for uncertain barycentric signs.
    p=[[Fraction.from_float(float(v)) for v in h] for h in points]
    w=[Fraction.from_float(float(v)) for v in weights]
    e=[[b-a for a,b in zip(p[0],v)] for v in p[1:]]
    n=len(e)
    g=[[sum(a*b for a,b in zip(e[i],e[j])) for j in range(n)] for i in range(n)]
    rhs=[(g[i][i]+w[0]-w[i+1])/2 for i in range(n)]
    m=[a+[b] for a,b in zip(g,rhs)]
    for i in range(n):
        j=next((j for j in range(i,n) if m[j][i]),None)
        if j is None:
            return None
        m[i],m[j]=m[j],m[i]
        top=m[i][i]
        m[i]=[k/top for k in m[i]]
        for j in range(n):
            if j!=i:
                f=m[j][i]
                if f:
                    m[j]=[a-f*b for a,b in zip(m[j],m[i])]
    a=[v[-1] for v in m]
    if min(a)<0 or sum(a)>1:
        return None
    return float(sum(v*b for v,b in zip(a,rhs))-w[0])


class Powers:
    def __init__(self,centers,q2,t):
        self.centers,self.q2,self.t=centers,q2,t
        self.w=q2/t
        reg=skin.gudhi.DelaunayComplex(points=centers.tolist(),weights=self.w.tolist(),precision='exact')
        self.tree=reg.create_simplex_tree(filtration='alpha',output_squared_values=True)
        alpha={tuple(sorted(s)):v for s,v in self.tree.get_filtration()}
        if self.tree.dimension()!=3:
            raise ArithmeticError('Regular triangulation lost dimension')
        far={s:-np.inf for s in alpha}
        nfacet={}
        blocks=[[] for _ in range(4)]
        for simplex,power in alpha.items():
            blocks[len(simplex)-1].append(simplex)
            if len(simplex)==4:
                for sub in skin.all_faces(simplex):
                    far[sub]=max(far[sub],power)
                for tri in combinations(simplex,3):
                    nfacet[tri]=nfacet.get(tri,0)+1
        for tri,count in nfacet.items():
            if count==1:
                for sub in skin.all_faces(tri):
                    far[sub]=np.inf
            elif count!=2:
                raise ArithmeticError('Invalid weighted triangulation incidence')
        cap={k:-self.w[k[0]] for k in blocks[0]}
        self.exact_fallbacks=0
        for d in (1,2,3):
            keys=blocks[d]
            if not keys:
                continue
            ids=np.asarray(keys,dtype=int)
            pts=centers[ids]; weights=self.w[ids]
            v=pts[:,1:]-pts[:,:1]
            gram=v@v.transpose(0,2,1)
            rhs=(np.diagonal(gram,axis1=1,axis2=2)+weights[:,:1]-weights[:,1:])*.5
            eig=np.linalg.eigvalsh(gram)
            safe=eig[:,0]>2.e-10*np.maximum(eig[:,-1],1.e-25)
            a=np.zeros_like(rhs)
            a[safe]=np.linalg.solve(gram[safe],rhs[safe,:,None])[:,:,0]
            minimum=np.minimum(1.-np.sum(a,axis=1),np.min(a,axis=1))
            distance=np.abs(minimum)
            uncertain=(~safe)|(distance<3.e-8)
            self.exact_fallbacks+=int(uncertain.sum())
            R=np.sum(a*rhs,axis=1)-weights[:,0]
            for i,key in enumerate(keys):
                face_max=max(cap[ch] for ch in combinations(key,d))
                if uncertain[i]:
                    exact=exact_support(pts[i],weights[i])
                    cap[key]=face_max if exact is None else max(face_max,exact)
                else:
                    cap[key]=max(face_max,R[i]) if minimum[i]>0 else face_max
        self.keys=list(alpha)
        self.A=np.array([alpha[s] for s in self.keys])
        self.B=np.array([far[s] for s in self.keys])
        self.U=np.array([cap[s] for s in self.keys])
        self.L=np.array([-max(self.w[list(s)]) for s in self.keys])
        self.dim=np.array([len(s)-1 for s in self.keys])
        if not np.isfinite(self.A).all() or not np.isfinite(self.U).all():
            raise ArithmeticError('Nonfinite weighted powers')
        self.tree.compute_persistence(homology_coeff_field=2,persistence_dim_max=True)

    def level(self):
        t=self.t
        lo=np.maximum(self.A,-(1.-t)*self.U/t)
        hi=np.minimum(self.B,-(1.-t)*self.L/t)
        good=lo<=hi+1.e-12
        if not np.any(good):
            raise ArithmeticError('No weighted zero surface')
        ids=np.flatnonzero(good)
        ids=ids[np.argsort(lo[ids])]
        i=int(ids[0])
        key=self.keys[i]
        reach=min(1.,(1.-t)/t)*t*np.sqrt(max(float(lo[i]),0.)/(1.-t))
        b=list(self.tree.persistent_betti_numbers(0.,0.))
        counts=np.bincount(self.dim[self.A<=0],minlength=4)
        euler=int(counts[0]-counts[1]+counts[2]-counts[3])
        if euler!=sum((-1)**j*x for j,x in enumerate(b)):
            raise ArithmeticError('Weighted persistence disagrees with Euler count')
        worst=[]
        for j in ids:
            s=list(self.keys[int(j)])
            y=np.mean(self.centers[s],axis=0)
            if all(np.linalg.norm(y-z)>.035 for z,_ in worst):
                worst.append((y,s))
            if len(worst)>=5:
                break
        return dict(reach=reach,exact_reach_formula=t==.5,minimum_power=lo[i],
            critical_cell=list(key),critical_centers=self.centers[list(key)],critical_q2=self.q2[list(key)],
            critical_A=self.A[i],critical_U=self.U[i],critical_L=self.L[i],
            critical_B=self.B[i] if np.isfinite(self.B[i]) else 'unbounded',
            betti=b,euler=euler,threshold_gap=np.min(abs(self.A)),runners=[s for _,s in worst],
            worst16_mean_power=float(np.mean(lo[ids[:16]])),exact_barycentric_fallbacks=self.exact_fallbacks,
            visible_vertices=int(np.sum(self.dim==0)),total_vertices=len(self.centers))


def controls():
    p=np.array([[0.,0.,0.],[2.,0.,0.],[0.,7.,0.],[0.,0.,8.],[1.,0.,0.]])
    base=Powers(p[:-1],np.ones(4),.5).level()
    neutral=Powers(p,np.array([1.,1.,1.,1.,.5]),.5).level()
    raised=Powers(p,np.ones(5),.5).level()
    error=max(abs(base['reach']-np.sqrt(.5)),abs(neutral['reach']-np.sqrt(.5)),
              abs(raised['reach']-np.sqrt(.875)))
    if error>2.e-9 or any(q['betti'][0]!=3 for q in (base,neutral,raised)):
        raise ArithmeticError('Redundant/elevated analytic ball-chain control failed')
    return dict(error=error,original=base,neutral=neutral,raised=raised)


def options_for(faces,c,q2,perm,base,n,r,t,limit,levels):
    out=[]
    for face in faces:
        ids=np.array(face,dtype=int)
        if len(ids)<2:
            continue
        mid=repair.limited_meb(c[ids])
        combinations_w=[mid]
        for j in range(len(ids)):
            direction=np.zeros(len(ids));direction[j]=1.
            for part in (.37,.66):
                combinations_w.append(part*mid+(1.-part)*direction)
        for weights in combinations_w:
            y=weights@c[ids]
            var=float(weights@np.sum((c[ids]-y)**2,axis=1))
            qold=weights@q2[ids]-t*var
            pack=np.stack([weights@c[perm[g,ids]] for g in range(4)])
            reps=[];groups=[]
            for point in pack:
                found=next((j for j,k in enumerate(reps) if np.linalg.norm(pack[k]-point)<1.e-8),None)
                if found is None:
                    found=len(reps);reps.append(len(groups))
                groups.append(found)
            sites=pack[reps]
            if np.min(cdist(sites,c))<.002*r:
                continue
            dif=sites[:,None,:]-base[None,:,:]
            signed=t*np.sum(dif*dif,axis=-1)-2*r*np.einsum('bij,ij->bi',dif,n)
            cap=min(r*r,float(r*r+np.min(signed)))
            span=cap-qold
            if span<1.e-7 or cap<=0:
                continue
            for fraction in levels:
                wt=qold+fraction*span
                if wt<=0 or r*r+np.min(signed)-wt<1.e-9:
                    continue
                # Cover the worst simplex, retaining several distinct weight heights.
                out.append(dict(priority=float(span*max(var,0.)),weight_fraction=fraction,
                    sites=sites,reps=reps,group=groups,support=ids,probability=weights,
                    redundant_q2=qold,maximum_q2=cap,q2=wt,finite_jet_slack=r*r+np.min(signed)-wt))
    out.sort(key=lambda x:x['priority'],reverse=True)
    selected=[]
    for rec in out:
        if any(abs(rec['weight_fraction']-p['weight_fraction'])<1.e-9 and
               np.min(cdist(rec['sites'],p['sites']))<.035*r for p in selected):
            continue
        selected.append(rec)
        if len(selected)>=limit:
            break
    return selected


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True)
    ap.add_argument('--equal-repair',required=True,help='Actual equal-radius continuation summary JSON')
    ap.add_argument('--stages',type=int,default=5)
    ap.add_argument('--proposals',type=int,default=6)
    ap.add_argument('--weight-fractions',type=float,nargs='+',default=[.32,.66,.94])
    ap.add_argument('--checkpoint-file',default='weighted_skin_lift_checkpoints.jsonl')
    o=ap.parse_args()
    if (skin.gudhi.__version__!='3.11.0' or min(o.stages,o.proposals)<1 or
        min(o.weight_fractions)<=0. or max(o.weight_fractions)>=1.):
        ap.error('Use gudhi==3.11.0 and interior positive weight fractions')
    start=time.perf_counter_ns()
    cp=ScientificCheckpoint(o.checkpoint_file)
    try:
        qcal=controls()
        cp.save('analytic_weighted_redundancy_and_neck',qcal)
        with open(o.equal_repair,'rb') as f:
            raw=f.read()
        eq=json.loads(raw)
        r,t=float(eq['source_r']),float(eq['source_shrink'])
        ns,nu=int(eq['source_s']),int(eq['source_u'])
        rank=int(eq['source_rank'])
        prev,sha=repair.source_row(o.input_checkpoint,rank,ns,t,r)
        # Support either the whole prior JSONL or the exact compact selected row.
        # Their digests can differ; the geometry is independently compared below.
        row=next(q for q in ROWS if q['index']==rank)
        core=Core(row,stored_period=row['source_period'])
        p,n,labels=skin.sample(core,ns,nu,prev['halfwidth'])
        base=p-r*n
        c=base.copy();perm=repair.symmetry(ns,nu)
        if np.max(abs(c[prev['critical_cell']]-prev['critical_centers']))>1.e-8:
            raise ArithmeticError('The published original core and extremal labels differ')
        for a in eq['accepted']:
            extra=np.asarray(a['sites'],dtype=float)
            reconstructed=np.stack([np.asarray(a['weights'])@c[perm[g,np.asarray(a['support'],int)]]
                           for g in a['reps']])
            if np.max(abs(extra-reconstructed))>1.e-8:
                raise ArithmeticError('Equal-radius hull provenance failed to reproduce its coordinates')
            offset=len(c)
            group, reps=a['group'],a['reps']
            addperm=np.array([[offset+group[g^j] for j in reps] for g in range(4)])
            perm=np.column_stack((perm,addperm));c=np.vstack((c,extra))
        oldsites=np.asarray(eq['new_sites'],dtype=float).reshape(-1,3)
        if c[len(base):].shape!=oldsites.shape or (len(oldsites) and np.max(abs(c[len(base):]-oldsites))>1.e-8):
            raise ArithmeticError('Actual repair summary and accepted orbit sequence differ')
        q2=np.full(len(c),r*r)
        D=float(eq['D'])
        if abs(np.sqrt(np.max(cdist(c,c,'sqeuclidean')))+2*r-D)>2.e-8:
            raise ArithmeticError('Actual seed diameter changed')
        model=Powers(c,q2,t)
        actual=model.level()
        if abs(actual['reach']-eq['final_radius_bound'])>2.e-7 or repair.topology_error(actual['betti'])!=repair.topology_error(
                eq['accepted'][-1]['betti'] if eq['accepted'] else eq['source_initial_betti']):
            raise ArithmeticError('Weighted dual does not recover the returned equal-radius skin')
        initial_c=c.copy()
        best=actual['reach'];top=repair.topology_error(actual['betti']);tail=actual['worst16_mean_power']
        cp.save('actual_equal_radius_whole_level_in_weighted_coordinates',dict(
            input_file_sha256=sha,equal_result_sha256=repair.hashlib.sha256(raw).hexdigest(),
            equal_accepted=len(eq['accepted']),source_rank=rank,diameter=D,state=actual))
        trail=[];count=0;faces=actual['runners']
        for stage in range(o.stages):
            candidates=options_for(faces,c,q2,perm,base,n,r,t,o.proposals,o.weight_fractions)
            cp.save('admissible_weight_lift_candidates',dict(stage=stage,count=len(candidates),source_cells=faces))
            if not candidates:
                break
            offers=[]
            for j,cand in enumerate(candidates):
                sites=cand['sites']
                new=np.vstack((c,sites))
                weights=np.r_[q2,np.full(len(sites),cand['q2'])]
                state=Powers(new,weights,t).level()
                count+=1
                if np.sqrt(np.max(cdist(new,new,'sqeuclidean')))+2*r>D+2.e-8:
                    raise ArithmeticError('Generated weights failed original hull-diameter guard')
                g=repair.topology_error(state['betti'])
                reach=state['reach'];qtail=state['worst16_mean_power']
                eligible=(g<top or (g==top and (reach>best+1.e-8 or
                    (reach>=best-1.e-9 and qtail>tail+2.e-11))))
                cp.save('fully_remeasured_power_lift_proposal',dict(stage=stage,index=j,
                     generator=cand,state=state,diameter=D,radius_over_D=reach/D,
                     protected_material_over_D=skin.MATERIAL[rank][0]/D,eligible=bool(eligible)))
                if eligible:
                    offers.append(((-g,reach,qtail),j,cand,state))
            if not offers:
                cp.save('all_admissible_weight_lifts_rejected',dict(stage=stage,old=best,old_tail=tail))
                break
            _,j,a,state=max(offers,key=lambda v:v[0])
            offset=len(c)
            extra=np.array([[offset+a['group'][g^k] for k in a['reps']] for g in range(4)])
            perm=np.column_stack((perm,extra))
            c=np.vstack((c,a['sites']));q2=np.r_[q2,np.full(len(a['sites']),a['q2'])]
            best=state['reach'];top=repair.topology_error(state['betti']);tail=state['worst16_mean_power']
            faces=state['runners']
            rec=dict(stage=stage,selected=j,sites=a['sites'],squared_radius=a['q2'],
                redundant_squared_radius=a['redundant_q2'],jet_slack=a['finite_jet_slack'],
                support=a['support'],probability=a['probability'],group=a['group'],reps=a['reps'],
                reach=best,radius_over_D=best/D,betti=state['betti'],critical=state['critical_cell'])
            trail.append(rec);cp.save('accepted_weighted_skin_continuation',rec)
            if top==0 and best>.1005*D and skin.MATERIAL[rank][0]>.3*D:
                break
        result=dict(options=vars(o),source_rank=rank,source_s=ns,source_u=nu,
              source_r=r,source_shrink=t,original_equal_reach=actual['reach'],
              unchanged_D=D,added_sites=c[len(initial_c):],added_squared_radii=q2[len(initial_c):],
              accepted=trail,actual_new_weighted_evaluations=count,final_whole_radius=best,
              final_whole_radius_over_D=best/D,protected_material_over_D=skin.MATERIAL[rank][0]/D,
              final_critical_cells=faces,science_ns=time.perf_counter_ns()-start,
              scope='Whole closed regular weighted skins from finite points; continuum ribbon/intrinsic metric need separate verification.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('WEIGHTED_SKIN_LIFT_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
