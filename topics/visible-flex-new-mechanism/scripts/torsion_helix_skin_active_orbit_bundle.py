"""Move the returned four-site orbit against actual active weighted-alpha branches."""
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
from torsion_helix_skin_actual_state import State,read
from torsion_helix_skin_hull_dual_cut import affine_center,compact,powers_at
from torsion_helix_whitney_constrained_center_repair import symmetry
from torsion_helix_whitney_weighted_lifts import Powers
from torsion_helix_whitney_global_skin import MATERIAL
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe

# Exact archive transcription from public 46905249192/job143545547627, checkpoint 11.
HULL_IDS=np.array([741,742,822])
PROB=np.array([.43998450793076277,.3331109064785504,.22690458559068674])
INITIAL_Q=.060416556453568915
INITIAL_R=.21860552622749188
SITES=np.array([[-.1275750339239557,-.3574345234558252,-.3087453590100926],
  [.2280317323451872,-1.4889017140599003,.24413237195111887],
  [.12757503392476463,-.3574345234559442,.3087453590096465],
  [-.22803173234466714,-1.4889017140597647,-.2441323719520145]])


class Moving:
    def __init__(self,c,q2,N,n,r,t,perm):
        self.base=c[:N];self.basec=c;self.q=q2;self.N=N;self.n=n;self.r=r;self.t=t
        ids=perm[:,HULL_IDS];face=c[ids];self.anchor=face[:,0]
        # Coordinates are two hull-face barycentrics, the original whole-hull
        # centroid barycentric, and the common squared power-ball size.
        self.J=np.stack((face[:,1]-face[:,0],face[:,2]-face[:,0],
                      np.mean(self.base,axis=0)-face[:,0]),axis=2)
        self.src=np.r_[PROB[1:],0.,INITIAL_Q]
        self.first=len(c)

    def sites(self,x):
        return self.anchor+np.einsum('gij,j->gi',self.J,x[:3])

    def data(self,x):
        return np.vstack((self.basec,self.sites(x))),np.r_[self.q,np.full(4,x[3])]

    def guards(self,x):
        z=self.sites(x);d=z[:,None,:]-self.base
        jet=self.r**2+self.t*np.sum(d*d,axis=2)-2*self.r*np.einsum('gni,ni->gn',d,self.n)-x[3]
        slope=np.einsum('gni,gij->gnj',2*self.t*d-2*self.r*self.n,self.J)
        A=np.column_stack((-slope.reshape(-1,3),np.ones(jet.size)))
        A=np.vstack((A,[-1,0,0,0],[0,-1,0,0],[0,0,-1,0],[1,1,1,0],[0,0,0,-1],[0,0,0,1]))
        b=np.r_[jet.ravel(),x[:3],1-sum(x[:3]),x[3],self.r**2-x[3]]
        return A,b,float(jet.min())

    def gradient(self,P,ids):
        z=affine_center(P.centers,P.w,ids)
        if z is None:return None
        p=P.centers[list(ids)]
        if len(p)==1:lam=np.array([1.])
        else:
            aa=np.linalg.lstsq((p[1:]-p[0]).T,z-p[0],rcond=1.e-12)[0]
            lam=np.r_[1-aa.sum(),aa]
        if np.linalg.norm(lam@p-z)>2.e-8:return None
        g=np.zeros(4)
        for k,v in zip(ids,lam):
            j=k-self.first
            if j>=0:
                g[:3]+=2*v*((P.centers[k]-z)@self.J[j])
                g[3]-=v/self.t
        alpha=float(np.sum((z-p[0])**2)-P.w[ids[0]])
        return alpha,g,float(lam.min()),z


def active_bundle(M,P,limit,window):
    t=P.t
    lo=np.maximum(P.A,-(1.-t)*P.U/t);hi=np.minimum(P.B,-(1.-t)*P.L/t)
    good=np.flatnonzero(lo<=hi+1.e-12);worst=lo[good].min()
    take=good[np.argsort(lo[good])];take=take[lo[take]<=worst+window][:limit]
    focus={P.keys[i] for i in take};cofaces={k:[] for k in focus}
    for key in P.keys:
        for d in range(1,len(key)+1):
            for sub in combinations(key,d):
                if sub in focus:cofaces[sub].append(key)
    forms=[];cache={}
    def info(s):
        if s not in cache:cache[s]=M.gradient(P,s)
        return cache[s]
    for i in take:
        key=P.keys[i];branches=[]
        if P.A[i]>=lo[i]-3.e-9:
            for s in cofaces[key]:
                rec=info(s)
                if rec is None:continue
                val,g,lam,a=rec
                if abs(val-P.A[i])<2.e-8 and val-powers_at(a,P.centers,P.w).min()<3.e-8:
                    branches.append(('alpha',s,g,val))
        if -(1.-t)*P.U[i]/t>=lo[i]-3.e-9:
            for d in range(1,len(key)+1):
                for s in combinations(key,d):
                    rec=info(s)
                    if rec is None:continue
                    val,g,lam,a=rec
                    if lam>=-2.e-8 and abs(val-P.U[i])<2.e-8:
                        branches.append(('negative_simplex_power',s,-(1.-t)/t*g,-(1.-t)/t*val))
        for tag,s,g,v in branches:
            forms.append(dict(cell=key,support=s,kind=tag,at=v,gradient=g))
        if not branches:
            forms.append(dict(cell=key,support=(),kind='unresolved_frozen',at=lo[i],gradient=np.zeros(4)))
    return forms,worst,len(take)


def step_candidates(M,x,P,window,limit,trust,onlyweight):
    forms,worst,taken=active_bundle(M,P,limit,window)
    Ag,bg,jet=M.guards(x)
    h=trust*np.array([.16,.12,.016,.0026])
    choices=[]
    for tag,box in [('full_hull_tangent',h),('new_weight_only',h*np.array([0,0,0,1.])),
                    ('keep_current_weight',h*np.array([1.,1.,1.,0]))]:
        if onlyweight and tag!='new_weight_only':continue
        g=np.asarray([p['gradient'] for p in forms]);v=np.asarray([p['at'] for p in forms])
        A=np.vstack((np.column_stack((Ag,np.zeros(len(Ag)))),np.column_stack((-g,np.ones(len(g))))))
        b=np.r_[np.maximum(bg,0.),v-worst]
        result=linprog([0,0,0,0,-1],A_ub=A,b_ub=b,bounds=[(-s,s) for s in box]+[(None,None)],
               method='highs',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
        if not result.success:continue
        dx=result.x[:4]
        for frac in (1.,.5,.22):
            u=x+frac*dx
            if np.linalg.norm(dx)<1.e-10 or any(np.linalg.norm(q['x']-u)<2.e-8 for q in choices):continue
            choices.append(dict(tag=tag,fraction=frac,x=u,predicted_power=np.min(v+g@(u-x)),lp_peak=result.x[4]))
    # A one-dimensional finite secant protects against a flat tied active branch
    # whose next genuine positive change only appears at second order.
    for d in [-.00055,.00055,-.0011]:
        u=x+np.array([0.,0.,0.,d])*trust
        if all(np.linalg.norm(q['x']-u)>2.e-8 for q in choices):
            choices.append(dict(tag='guarded_weight_secant',fraction=1.,x=u,predicted_power=None,lp_peak=None))
    return choices,dict(near_cell_count=taken,branches=len(forms),minimum_power=worst,old_jet=jet,
              representative_active=[p for p in forms if p['at']<worst+1.e-7][:12])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True);ap.add_argument('--equal-repair',required=True)
    ap.add_argument('--weighted-repair',required=True);ap.add_argument('--radius-return',required=True)
    ap.add_argument('--max-stages',type=int,default=6);ap.add_argument('--trust',type=float,default=1.)
    ap.add_argument('--near-cells',type=int,default=128);ap.add_argument('--power-window',type=float,default=.026)
    ap.add_argument('--stop-margin',type=float,default=.001)
    ap.add_argument('--checkpoint-file',default='actual_orbit_bundle.jsonl')
    o=ap.parse_args()
    if min(o.max_stages,o.near_cells)<1 or min(o.trust,o.power_window)<=0:ap.error('Invalid continuation controls')
    cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        st=State(o.input_checkpoint,o.equal_repair,o.weighted_repair)
        rr=read(o.radius_return)['best'];r=rr['r'];t=st.t
        cc,qq,meta=st.build(r,fraction_scale=np.asarray(rr['all_weight_scales']))
        D=meta['D'];N=len(st.p)
        M=Moving(cc,qq,N,st.n,r,t,symmetry(st.ns,st.nu));x=M.src.copy()
        c,q=M.data(x);P=Powers(c,q,t);lev=P.level()
        position=np.max(np.linalg.norm(c[-4:]-SITES,axis=1))
        if position>2.e-8 or abs(lev['reach']-INITIAL_R)>2.e-8:
            raise ArithmeticError('The official twelve-site hull-cut endpoint did not reconstruct')
        mat=MATERIAL[st.rank][0]
        cp.save('actual_twelve_auxiliary_sites_continued',dict(seed_x=x,whole=compact(lev),
              center_reconstruction=position,D=D,archived_material_over_D=mat/D))
        history=[];trust=o.trust;records=[]
        for k in range(o.max_stages):
            opts,diag=step_candidates(M,x,P,o.power_window,o.near_cells,trust,False)
            cp.save('actual_active_power_bundle_and_shape_derivatives',dict(stage=k,trust=trust,parameter=x,
                       diagnostics=diag,local_proposals=opts))
            best=(lev['reach'],lev['worst16_mean_power']);winner=None
            for j,row in enumerate(opts):
                u=row['x'];Ag,bg,jet=M.guards(u)
                if jet< -1.e-9 or bg.min()< -1.e-9 or u[3]<=0:continue
                z,sz=M.data(u);test=Powers(z,sz,t);q=test.level()
                score=(q['reach'],q['worst16_mean_power'])
                actual=dict(stage=k,proposal=j,parameter=u,jet_min=jet,tag=row['tag'],
                       actual_geometry=compact(q),reach_over_D=q['reach']/D)
                cp.save('full_regular_skin_after_active_orbit_update',actual);records.append(actual)
                if (list(q['betti'][:3])==[1,1,0] and
                  (score[0]>best[0]+1.e-9 or (abs(score[0]-best[0])<1.e-10 and score[1]>best[1]+1.e-8))):
                    best=score;winner=(u.copy(),test,q,jet,j)
            if winner is None:
                history.append(dict(stage=k,accepted=False,trust=trust));trust*=.4
                if trust<.015:break
                continue
            x,P,lev,jet,proposal=winner;sites=M.sites(x)
            accepted=dict(stage=k,accepted=True,parameter=x,sites=sites,new_q2=x[3],source_hull_ids=HULL_IDS,
                  hull_weights=np.r_[1.-sum(x[:3]),x[:3]],whole_hull_centroid_weight=x[2],
                  true_jet=jet,actual_geometry=compact(lev),reach_over_D=lev['reach']/D,proposal=proposal)
            history.append(accepted);cp.save('accepted_repaired_orbit_from_real_active_members',accepted)
            if lev['reach']/D>=.1+o.stop_margin:break
            trust=min(1.3,trust*1.2)
        c,q=M.data(x);Ag,bg,jet=M.guards(x)
        out=dict(D=D,r=r,t=t,archived_material_lower=mat,archived_material_over_D=mat/D,
              source_twelve_radius=INITIAL_R,state_parameter=x,final_whole=compact(lev),
              reach_over_D=lev['reach']/D,actual_ribbon_jet=jet,all_extra_centers=c[N:],all_extra_q2=q[N:],
              accepted_history=history,trials=len(records),science_ns=time.perf_counter_ns()-start)
        print(json.dumps(json_safe(out),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('ACTIVE_ORBIT_BUNDLE_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
