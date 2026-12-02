"""Globally optimize original-jet-admissible power sites at actual critical dual points."""
import argparse
from itertools import combinations
import json
import os
from pathlib import Path
import time
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist
from torsion_helix_skin_actual_state import State,read
from torsion_helix_whitney_constrained_center_repair import symmetry
from torsion_helix_whitney_global_skin import MATERIAL
from torsion_helix_whitney_weighted_lifts import Powers
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


def affine_center(c,w,ids):
    p=c[list(ids)];ww=w[list(ids)]
    if len(p)==1:return p[0]
    E=p[1:]-p[0]
    rhs=.5*(np.sum(E*E,axis=1)+ww[0]-ww[1:])
    u=np.linalg.lstsq(E,rhs,rcond=2.e-13)[0]
    if max(abs(E@u-rhs))>2.e-8:return None
    return p[0]+u


def powers_at(a,c,w):
    return np.sum((c-a)**2,axis=1)-w


def points_on_face(P,ids,theta,max_points):
    c=P.centers;w=P.w
    sub=set(ids);allcells=[key for key in P.keys if sub.issubset(key)]
    cand=[]
    for cells in allcells:
        a=affine_center(c,w,cells)
        if a is None:continue
        dv=powers_at(a,c,w)
        if np.ptp(dv[list(ids)])<2.e-7 and dv[list(ids)].mean()-dv.min()<2.e-8:
            cand.append((float(dv[ids[0]]),a))
    if not cand:return []
    cand.sort(key=lambda z:z[0]);mn,x=cand[0]
    if mn>theta+1.e-8:return []
    pts=[]
    if abs(mn-theta)<2.e-8:pts.append(x)
    for mx,y in reversed(cand):
        if mx<theta-3.e-10:continue
        if mx<theta+2.e-10:point=y
        else:
            # The nearest point is sufficient; convexity keeps the segment in the power face.
            # If the squared norm initially decreases, the later positive root is still unique.
            E=y-x;u=x-c[ids[0]]
            aa=E@E;bb=2*(u@E);cc=u@u-w[ids[0]]-theta
            if aa<1.e-25:continue
            disc=bb*bb-4*aa*cc
            if disc< -2.e-12:continue
            z=(-bb+np.sqrt(max(0.,disc)))/(2*aa)
            if z< -1.e-7 or z>1+1.e-7:continue
            point=x+np.clip(z,0.,1.)*E
        d=powers_at(point,c,w)
        if abs(d.min()-theta)>2.e-7 or max(abs(d[list(ids)]-theta))>2.e-7:continue
        if all(np.linalg.norm(point-p)>2.e-5 for p in pts):pts.append(point)
    if len(pts)<=max_points:return pts
    chosen=[0];p=np.asarray(pts);dist=np.linalg.norm(p-p[0],axis=1)
    for _ in range(max_points-1):
        k=int(np.argmax(dist));chosen.append(k)
        dist=np.minimum(dist,np.linalg.norm(p-p[k],axis=1))
    return list(p[chosen])


def defects(P,N,goal,count,per_face):
    t=P.t
    lo=np.maximum(P.A,-(1.-t)*P.U/t);hi=np.minimum(P.B,-(1.-t)*P.L/t)
    level=(1.-t)*(goal/(t*min(1.,(1.-t)/t)))**2
    bad=np.flatnonzero((lo<=hi+1.e-12)&(lo<level+1.e-10))
    exposed=[]
    for i,(key,a,b) in enumerate(zip(P.keys,P.A,P.B)):
        if len(key)!=1 or key[0]<N:continue
        q=P.q2[key[0]];g=(1.-t)*q/t**2
        # A strict interior power point suffices for full dimension. A bounded LP
        # with an inconclusive margin is deliberately not classified as exposed.
        jj=key[0];others=np.arange(len(P.centers))!=jj
        dif=P.centers[others]-P.centers[jj]
        factor=2*np.linalg.norm(dif,axis=1);extent=max(np.ptp(P.centers,axis=0))*3.
        rr=np.sum(dif*dif,axis=1)+P.w[jj]-P.w[others]
        ds=linprog([0,0,0,-1],A_ub=np.column_stack((2*dif,np.maximum(factor,1.e-14))),
                   b_ub=rr,bounds=[(-extent,extent)]*3+[(None,extent)],method='highs')
        slack=float(np.min((rr-2*dif@ds.x[:3])/np.maximum(factor,1.e-14))) if ds.success else None
        full=slack is not None and slack>1.e-8
        exposed.append(dict(id=key[0],radius=np.sqrt(q),A=a,B=b if np.isfinite(b) else None,
                            required_power=g,full_dimensional_witness=full,interior_power_halfspace_distance=slack,
                            strictly_exposed=bool(full and a+3.e-10<g<b-3.e-10)))
    order=list(bad[np.argsort(lo[bad])]);pool=[];chosen=[];near=[]
    for j in order:
        key=P.keys[j];y=P.centers[list(key)].mean(axis=0)
        if any(np.linalg.norm(y-v)<.013 and len(key)==d for v,d in near):continue
        pp=points_on_face(P,key,lo[j],per_face)
        if not pp:continue
        near.append((y,len(key)));chosen.append(dict(face=list(key),theta=lo[j],dual=np.asarray(pp)))
        pool.extend(pp)
        if len(chosen)>=count:break
    return chosen,exposed,int(len(bad))


def global_cut(base,n,hull,r,t,c,q2,targets,iterations):
    a=np.mean(targets,axis=0);d=targets-a
    old=np.max(q2[None,:]-t*cdist(targets,c,'sqeuclidean'),axis=1)
    e=a-base
    jet=r*r+t*np.einsum('ij,ij->i',e,e)-2*r*np.einsum('ij,ij->i',e,n)
    slope=2*t*e-2*r*n
    H=hull.equations[:,:3];off=hull.equations[:,3]
    # Unknowns are v[0:3], eta, minimum improvement.
    A0=np.vstack((np.column_stack((H,np.zeros((len(H),2)))),
                  np.column_stack((-slope,np.ones(len(n)),np.zeros(len(n)))),
                  np.column_stack((-2*t*d,-np.ones(len(d)),np.ones(len(d))))))
    b0=np.r_[-off-H@a,jet,-old-t*np.sum(d*d,axis=1)]
    cuts=[np.zeros(3)];best=None;lower=-np.inf;upper=np.inf
    if np.max(H@a+off)<=1.e-11:
        cap=float(min(r*r,np.min(jet)));lower=float(np.min(cap-t*np.sum(d*d,axis=1)-old))
        best=(a.copy(),cap,float(np.max(H@a+off)))
    for k in range(iterations):
        v=np.asarray(cuts)
        A=np.vstack((A0,np.column_stack((2*t*v,np.ones(len(v)),np.zeros(len(v))))))
        b=np.r_[b0,r*r+t*np.sum(v*v,axis=1)]
        res=linprog([0,0,0,0,-1],A_ub=A,b_ub=b,bounds=[(None,None)]*5,method='highs',
                    options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
        if not res.success:raise ArithmeticError('Convex whole-hull cut LP: '+str(res.message))
        v=res.x[:3];eta=res.x[3];upper=min(upper,float(res.x[4]))
        z=a+v
        allowed=min(r*r, float(np.min(r*r+t*np.sum((z-base)**2,axis=1)-
                      2*r*np.einsum('ij,ij->i',z-base,n))))
        actual=float(np.min(allowed-t*np.sum((z-targets)**2,axis=1)-old))
        if actual>lower:
            lower=actual;best=(z.copy(),allowed,float(np.max(H@z+off)))
        if upper-lower<3.e-9:break
        cuts.append(v)
    return dict(center=best[0],q2_cap=best[1],hull_residual=best[2],numeric_lower=lower,
                LP_relaxation_upper=upper,rounds=k+1,targets=targets,
                maximal_source_support=old,objective_interval=upper-lower)


def orbit(rec,base,n,r,t,perm,hull):
    z=rec['center'];ids=hull.vertices;pts=base[ids]
    ans=linprog(np.sum((pts-z)**2,axis=1),A_eq=np.vstack((np.ones(len(ids)),pts.T)),
                b_eq=np.r_[1.,z],bounds=(0.,None),method='highs',
                options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    if not ans.success:return None
    take=ans.x>2.e-11;iv=ids[take];w=ans.x[take]
    w=w/sum(w);sites=np.stack([w@base[q[iv]] for q in perm])
    if np.linalg.norm(sites[0]-z)>2.e-7:return None
    keep=[]
    for s in sites:
        if all(np.linalg.norm(s-x)>1.e-8 for x in keep):keep.append(s)
    sites=np.asarray(keep)
    dif=sites[:,None,:]-base
    allowed=float(min(r*r,np.min(r*r+t*np.sum(dif*dif,axis=2)-2*r*np.einsum('nki,ki->nk',dif,n))))
    return dict(sites=sites,cap=allowed,original_hull_vertices=iv,original_hull_probability=w,
                reconstruction_error=np.linalg.norm(sites[0]-z))


def run_control():
    b=np.array([[1.,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
    # At the center a=0 every jet permits q=1 for outward normals n=b.
    # The unique maximum of q2-.5|z|2 is 1, while the old support is .5.
    rec=global_cut(b,b,ConvexHull(b),1.,.5,b,np.ones(6),np.zeros((1,3)),24)
    if abs(rec['numeric_lower']-.5)>2.e-7 or abs(rec['LP_relaxation_upper']-.5)>2.e-7:
        raise ArithmeticError('Analytic octahedral oracle for global power separation failed')
    return rec



def options(P,chosen,st,base,hull,perm,r,cap_it):
    t=P.t;c=P.centers;q=P.q2
    individual=[];clusters=[]
    for row in chosen:
        pts=np.asarray(row['dual'])
        individual.extend(pts[:min(len(pts),2),None,:])
        if len(pts)>1:clusters.append(pts)
    if not individual:return []
    allpts=np.vstack([x['dual'] for x in chosen])
    for ai in individual[:4]:
        d=np.linalg.norm(allpts-ai[0],axis=1)
        near=allpts[(d>1.e-5)&(d<1.6*r)]
        if len(near):clusters.append(np.vstack((ai,near[:9])))
    candidates=[]
    for group in individual+clusters:
        rec=global_cut(base,st.n,hull,r,t,c,q,np.asarray(group),cap_it)
        if rec['numeric_lower']<=3.e-7:continue
        new=orbit(rec,base,st.n,r,t,perm,hull)
        if new is None:continue
        pack=new['sites'];cap=new['cap']
        if np.min(cdist(pack,c))<2.e-6 or cap<1.e-8:continue
        # The old support threshold is measured for this actual target cluster.
        threshold=float(np.max(rec['maximal_source_support']+t*np.sum((group-pack[0])**2,axis=1)))
        span=cap-threshold
        if span<1.e-7:continue
        for fraction in (.62,.94):
            size=cap-(1.-fraction)*span
            if size<=0 or size>r*r+1.e-12:continue
            obj=fraction*span
            row=dict(center_info=new,targeted_faces=[x['face'] for x in chosen if any(
                       min(np.linalg.norm(np.asarray(x['dual'])-p,axis=1))<1.e-7 for p in group)],
                     dual_target_count=len(group),whole_hull_cut=rec,new_q2=size,weight_fraction=fraction,
                     positive_dual_cut=obj,finite_jet_gap=cap-size)
            if any(abs(other['new_q2']-size)<1.e-6 and np.min(cdist(pack,other['center_info']['sites']))<.003*r
                   for other in candidates):continue
            candidates.append(row)
    # Interleave high-support one-point and simultaneous cuts, keeping both admitted weight fractions.
    candidates.sort(key=lambda z:(z['positive_dual_cut'],z['dual_target_count']),reverse=True)
    bins=[[x for x in candidates if (x['dual_target_count']>1)==cluster and
           abs(x['weight_fraction']-frac)<1.e-12] for cluster,frac in
          ((True,.94),(False,.94),(True,.62),(False,.62))]
    order=[]
    for k in range(max([len(z) for z in bins]+[0])):
        order.extend(v[k] for v in bins if k<len(v))
    return order


def compact(lev):
    return {k:lev[k] for k in ('reach','critical_cell','critical_A','critical_B','critical_U','minimum_power',
                       'worst16_mean_power','betti','runners','threshold_gap','visible_vertices')}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True);ap.add_argument('--equal-repair',required=True)
    ap.add_argument('--weighted-repair',required=True);ap.add_argument('--radius-return',required=True)
    ap.add_argument('--stages',type=int,default=3);ap.add_argument('--proposals',type=int,default=9)
    ap.add_argument('--critical-faces',type=int,default=8);ap.add_argument('--per-face',type=int,default=5)
    ap.add_argument('--lp-cuts',type=int,default=36)
    ap.add_argument('--checkpoint-file',default='dual_skin_cuts_checkpoints.jsonl')
    ap.add_argument('--drop-last-orbit',action='store_true',help='Run an additional trajectory after removing the small last orbit')
    o=ap.parse_args()
    if min(o.stages,o.proposals,o.critical_faces,o.per_face,o.lp_cuts)<1:ap.error('Use positive controls')
    cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        ctrl=run_control();cp.save('analytic_convex_dual_cut_oracle',ctrl)
        st=State(o.input_checkpoint,o.equal_repair,o.weighted_repair)
        rr=read(o.radius_return)['best'];r=rr['r'];t=st.t
        c0,q0,meta=st.build(r,fraction_scale=np.asarray(rr['all_weight_scales']))
        D=meta['D'];N=len(st.p);goal=D/10
        if (np.max(abs(c0[N:]-rr['extra_sites']))>1.e-8 or np.max(abs(q0[N:]-rr['extra_q2']))>1.e-8 or
            abs(D-rr['D'])>1.e-8):
            raise ArithmeticError('Original rank4 source did not reproduce the actual corrected-radius return')
        base=c0[:N];hull=ConvexHull(base);perm=symmetry(st.ns,st.nu)
        mainP=Powers(c0,q0,t);original=mainP.level()
        if abs(original['reach']-rr['whole_skin_reach'])>1.e-7:raise ArithmeticError('Actual whole-radius mismatch')
        m=MATERIAL[st.rank][0]
        cp.save('source_true_finite_skin_power_cells',dict(initial=compact(original),D=D,goal=goal,
                  source_material_lower=m,material_lower_over_D=m/D,radius=r,sites=len(c0)))
        starts=[('all_eight_actual_repair_centers',len(c0))]
        if o.drop_last_orbit:
            starts.append(('remove_last_weighted_orbit',len(c0)-len(st.rec[-1]['reps'])))
        tracks=[]
        for name,num in starts:
            c=c0[:num].copy();q2=q0[:num].copy()
            P=mainP if num==len(c0) else Powers(c,q2,t)
            lev=P.level();accepted=[];history=[]
            for stage in range(o.stages):
                chosen,exposed,bad=defects(P,N,goal,o.critical_faces,o.per_face)
                cp.save('actual_zero_level_bad_shape_cells_and_singleton_exposure',dict(track=name,
                         stage=stage,current=compact(lev),bad_mixed_cells=bad,selected_dual_points=chosen,
                         actual_auxiliary_exposure=exposed))
                if lev['reach']>=goal or not chosen:break
                opts=options(P,chosen,st,base,hull,perm,r,o.lp_cuts)[:o.proposals]
                cp.save('whole_hull_convex_power_separations',dict(track=name,stage=stage,proposals=opts))
                winner=None;best=(lev['reach'],lev['worst16_mean_power'])
                scored=[]
                for j,op in enumerate(opts):
                    sites=op['center_info']['sites'];w=op['new_q2']
                    cc=np.vstack((c,sites));qq=np.r_[q2,np.full(len(sites),w)]
                    test=Powers(cc,qq,t);row=test.level()
                    score=(row['reach'],row['worst16_mean_power'])
                    new=dict(track=name,stage=stage,proposal=j,whole_geometry=compact(row),
                             radius_over_D=row['reach']/D,material_over_D=m/D)
                    cp.save('whole_regular_complex_after_actual_dual_cut',new);scored.append(new)
                    if (list(row['betti'][:3])==[1,1,0] and
                        (score[0]>best[0]+1.e-9 or (abs(score[0]-best[0])<1.e-10 and score[1]>best[1]+1.e-8))):
                        winner=(j,cc,qq,test,row);best=score
                history.append(dict(stage=stage,scientific_candidates=len(opts),tested=scored))
                if winner is None:break
                j,c,q2,P,lev=winner
                rec=opts[j];accepted.append(rec)
                cp.save('accepted_global_hull_weighted_cut',dict(track=name,stage=stage,accepted=rec,
                        shape=compact(lev),all_extra_sites=c[N:],all_extra_q2=q2[N:]))
            tracks.append(dict(track=name,final=compact(lev),reach_over_D=lev['reach']/D,
                          material_over_D=m/D,new_sites=c[N:],new_q2=q2[N:],accepted=accepted,history=history))
        out=dict(control=ctrl,restored_actual=compact(original),D=D,r=r,goal=goal,
              source_material_lower=m,trajectories=tracks,science_ns=time.perf_counter_ns()-start,
              scope='Actual finite regular complexes. Numerical dual-support separation, whole finite radius, archived band witness and a marked global metric are distinct conditions.')
        print(json.dumps(json_safe(out),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('HULL_DUAL_POWER_CUT_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
