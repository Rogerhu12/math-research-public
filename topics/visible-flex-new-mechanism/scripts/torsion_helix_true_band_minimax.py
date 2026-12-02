"""Bound the actual admissible-phase minimax motion of four archived BM ribbons.

For fixed (Q,t), the displacement is affine in the transverse material u, so
the complete ribbon supremum is attained on u=+/-w. A weighted, centered SVD
gives a lower bound on the finite-label minimax for each determinant class;
the minimum of those two lower bounds covers all O(3). Explicit candidate
alignments give upper bounds. Their continuum arclength padding uses both a
Lipschitz and a second derivative bound. Phase envelopes use arclength
Lipschitz continuity and retain intervals never selected for refinement.
Scientific values are floating until actual Frenet integration, closure and
SVD/padding arithmetic have outward error enclosures.
"""
import argparse
import heapq
import json
import os
import time

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]=os.environ.get('TORUS_BLAS_THREADS','1')

import numpy as np
from scipy.optimize import minimize

import torsion_bm_helix_corridor_continuation as hel
import torsion_full_torus_periodic_fit as geom
from torsion_helix_rolling_center_whole_bvp import Core,ScientificCheckpoint,json_safe,RETURN_SHA

ROWS=[{"index":4,"side":0,"width":0.56,"policy":0,"z":[1.490995815196249,0.1700072314112605,-0.02022427681613084,0,-0.10232417638943103],"mat":0.6266336915367638,"h":0.8879241686003363,"win":{"lower":1.846696547337218,"sign":-1,"upper":2.088778971789213},"source_period":{"frame":2.7766004755463023e-12,"position":2.669845440431462e-12},"core_d":1.846336237515679,"nominal_k":-3.1425587226191007,"corridor":1.7295218588389163,"radius_ceiling":0.29122875650170854,"rolling":[1.846696547337218,3.077420919415046]},{"index":7,"side":1,"width":0.44,"policy":0,"z":[-0.8092358020647988,-1.421836304589837,0.06941468908337613,0,-0.05392454143136175],"mat":0.7429722292130767,"h":1.3979345246625587,"win":{"lower":2.2932472734124643,"sign":-1,"upper":2.4765740973769224},"source_period":{"frame":3.82476894082797e-11,"position":4.175198305062857e-11},"core_d":2.2929081435653047,"nominal_k":1.2810866161253618,"corridor":1.4262984135687558,"radius_ceiling":0.25349242951737344,"rolling":[2.2932472734124643,3.821651415897628]},{"index":1,"side":0,"width":0.6,"policy":0,"z":[2.1535395326008047,0.19648081999209552,-0.03681841603203083,0,-0.06517936051988475],"mat":0.619202586654845,"h":0.8814598001851411,"win":{"lower":2.059879957052848,"sign":-1,"upper":2.0640086221828167},"source_period":{"frame":1.1702689655077722e-11,"position":7.989769197007697e-12},"core_d":1.6110304535479893,"nominal_k":-3.1425587226191007,"corridor":1.9231850185857624,"radius_ceiling":0.25170254452977775,"rolling":[2.059879957052848,2.6852647522624244]},{"index":6,"side":0,"width":0.56,"policy":1,"z":[0.8901255994736385,-0.1946300774483089,-0.06154156691837005,-0.28952666837512053,0.07803014386242252],"mat":0.7128368727413144,"h":1.0402972380920912,"win":{"lower":2.4121435262419646,"sign":-1,"upper":2.3761229091377145},"source_period":{"frame":1.4008867705006673e-11,"position":6.681523472106569e-12},"core_d":2.1693309451100884,"nominal_k":-2.4925481652378974,"corridor":2.0713473896233636,"radius_ceiling":0.3517045576923125,"rolling":[2.4121435262419646,3.6157091678847717]}]
EXCLUDED=[
    dict(rank=0,negative_D_min=3.0827661973497396,positive_D_min=3.145618010814165,
         opposite_ball_radius_ceiling=.2805160367988479),
    dict(rank=5,negative_D_min=2.1406906075012975,positive_D_min=2.4232847316230286,
         opposite_ball_radius_ceiling=.165767968310507)]
TAU=2*np.pi


def constrained_kabsch(x,y,w,orientation):
    total=float(np.sum(w))
    w=w/total
    bx,by=w@x,w@y
    xc,yc=x-bx,y-by
    u,sv,vt=np.linalg.svd((w[:,None]*xc).T@yc)
    d=1. if np.linalg.det(u@vt)>=0. else -1.
    diag=np.array([1.,1.,orientation*d])
    q=(u*diag)@vt
    trans=by-bx@q
    e=np.sum((x@q+trans-y)**2,axis=1)
    energy=float(w@e)
    return energy,e,q,trans,sv


def fit_branch(x,y,orientation,opt):
    count=len(x);m=count//2
    long=np.unique(np.floor(np.arange(9)*m/9).astype(int))
    support=np.r_[long,m+long]
    w=np.ones(len(support))/len(support)
    best_lower=-1.;best_upper=np.inf
    cert=None;actual=None;history=[]
    for iteration in range(opt.exchanges+1):
        xs,ys=x[support],y[support]
        def target(weights):
            wc=np.maximum(weights,0.)
            if np.sum(wc)<1.e-10:
                return 1.e5,np.zeros_like(wc)
            f,e,_,_,_=constrained_kabsch(xs,ys,wc,orientation)
            # On the simplex these are the residual-squared supergradients
            # of the concave minimum weighted loss. No dual exactness assumed.
            return -f,-(e-f)/np.sum(wc)
        ans=minimize(target,w,jac=True,method='SLSQP',bounds=[(0.,1.)]*len(w),
                constraints=[dict(type='eq',fun=lambda a:a.sum()-1.,jac=lambda a:np.ones_like(a))],
                options=dict(ftol=2.e-12,maxiter=opt.active_iterations,disp=False))
        guess=ans.x if np.isfinite(ans.x).all() and np.max(ans.x)>0. else w
        ww=np.maximum(guess,0.);ww/=ww.sum()
        hit=ww>1.e-11
        if hit.sum()<1:
            raise ArithmeticError('No positive probability weights')
        ss=support[hit];w0=ww[hit];w0=w0/w0.sum()
        energy,_,q,t,sv=constrained_kabsch(x[ss],y[ss],w0,orientation)
        err=np.linalg.norm(x@q+t-y,axis=1)
        low=float(np.sqrt(max(0.,energy)));upper=float(err.max())
        if low>best_lower:
            best_lower=low
            cert=dict(labels=[[(-1 if i<m else 1),int(i%m)] for i in ss],weights=w0.copy(),
                      cross_singular_values=sv,weight_sum=float(w0.sum()))
        if upper<best_upper:
            best_upper=upper
            actual=dict(rotation=q,translation=t,max_label=[(-1 if int(err.argmax())<m else 1),
                        int(err.argmax()%m)],determinant=np.linalg.det(q))
        history.append([len(ss),best_lower,best_upper])
        if best_upper-best_lower<=opt.dual_tolerance:
            break
        order=np.argsort(err)[::-1]
        # Add the largest violations with separated arclength labels; both
        # boundary components remain available to the active set.
        new=[]
        exclusion=max(1,m//55)
        for jj in order:
            j=int(jj)
            if j in ss or j in new:
                continue
            same=[i for i in new if i//m==j//m]
            if any(min((i-j)%m,(j-i)%m)<exclusion for i in same):
                continue
            new.append(j)
            if len(new)>=opt.add_labels:
                break
        if not new:
            break
        support=np.r_[ss,new].astype(int)
        w=np.r_[w0*(1.-1.e-5),np.full(len(new),1.e-5/len(new))]
    return dict(orientation=orientation,weighted_lower=best_lower,finite_upper=best_upper,
                certificate=cert,alignment=actual,iterations=iteration+1,last_history=history[-2:])


class Band:
    def __init__(self,row,coef_bound,opt):
        self.row=row
        self.core=Core(row,stored_period=row['source_period'])
        self.width=opt.halfwidth
        self.speed=np.hypot(1.,self.width)
        # Profile is a convex blend: masked endpoint plateau and original
        # finite cosine curvature plus the three freely weighted modes.
        self.kbound=max(abs(row['nominal_k']),coef_bound+sum(abs(c) for c in row['z'][:3]))
        self.k2=np.hypot(self.speed*self.kbound,self.width)
        self.cache={}

    def points(self,m,h):
        t=TAU*np.arange(m)/m+h/self.core.d
        p,_,_,b,_=self.core.frame(t)
        return np.concatenate((p-self.width*b,p+self.width*b))

    def phase(self,m,h,opt):
        if m not in self.cache:
            self.cache[m]=self.points(m,0.)
        x=self.cache[m];y=self.points(m,h)
        if not h:
            return dict(phase=0.,nodes=m,lower=0.,finite_upper=0.,upper=0.,orientation_results=[])
        branches=[fit_branch(x,y,k,opt) for k in (-1,1)]
        lower=min(z['weighted_lower'] for z in branches)
        finite=min(z['finite_upper'] for z in branches)
        ds=self.core.length/m
        # Interpolation of each vector displacement has error <= Delta^2/8
        # times its second derivative supremum, which is <=2*k2.
        arcpad=min(self.speed*ds,.25*ds*ds*self.k2)
        # Identity and the actual half-turn on the core give independent
        # uniform upper alignments, even when SVD maximization is nonsmooth.
        trivial=self.speed*min(h,abs(self.core.length/2-h))
        return dict(phase=h,nodes=m,lower=lower,finite_upper=finite,
                    upper=min(trivial,finite+arcpad),speed_bound=self.speed,
                    curvature_spatial_padding=arcpad,trivial_upper=trivial,
                    orientation_results=branches)


def interval_upper(pa,pb,speed):
    d=speed*(pb['phase']-pa['phase'])
    return min(pa['upper']+d,pb['upper']+d,(pa['upper']+pb['upper']+d)/2.)


def compact(rec):
    return {k:rec[k] for k in ('phase','nodes','lower','finite_upper','upper')}


def run_core(row,coef_bound,opt,cp):
    band=Band(row,coef_bound,opt)
    full=band.core.length
    limit=row['corridor']-opt.reserve
    # Delta(h+L/2)=Delta(h)=Delta(-h) on this exact D2 ribbon. Thus phase
    # folding preserves the entire accessible maximum and all witnesses used.
    right=min(row['corridor'],full/4)
    protected_right=min(limit,right)
    if right<=0:
        raise ValueError('No open material corridor is left')
    table={}
    def evaluate(h,m):
        h=float(h)
        got=band.phase(m,h,opt)
        if h in table:
            old=table[h]
            low=old if old['lower']>got['lower'] else got
            high=old if old['upper']<got['upper'] else got
            sel=dict(low)
            sel.update(upper=high['upper'],upper_nodes=high['nodes'],
                       upper_alignment_record=compact(high),upper_orientation_results=high['orientation_results'])
            table[h]=sel
        else:
            table[h]=got
        return got
    phase0=np.unique(np.r_[np.linspace(0.,right,opt.initial_phases),min(right,row['h']),protected_right])
    for h in phase0:evaluate(h,opt.nodes)
    cp.save('edge_phase_initial',dict(rank=row['index'],values=[compact(table[h]) for h in sorted(table)]))
    def info():
        ts=sorted(table)
        best=max((v for v in table.values() if v['phase']<=protected_right),key=lambda v:v['lower'])
        heap=[(-interval_upper(table[a],table[b],band.speed),a,b) for a,b in zip(ts,ts[1:])]
        heapq.heapify(heap)
        return best,heap
    def checkpoint(label):
        best,heap=info()
        cp.save(label,dict(rank=row['index'],phase_count=len(table),best=best,
                            all_phase_upper=-heap[0][0],unresolved_interval=heap[0][1:],
                            phase_list=[compact(table[h]) for h in sorted(table)]))
    rounds=0
    while len(table)<opt.phase_budget:
        best,heap=info()
        u,lo,hi=heap[0]
        if -u-best['lower']<=opt.phase_tolerance:
            break
        midpoint=.5*(lo+hi)
        if midpoint in table:
            break
        evaluate(midpoint,opt.nodes)
        rounds+=1
        if rounds%12==0:
            checkpoint('edge_phase_search_progress')
    best,heap=info()
    order=sorted(table,key=lambda z:table[z]['lower'],reverse=True)
    extra=[h for _,lo,hi in sorted(heap)[:opt.fine_phases] for h in (lo,hi,(lo+hi)/2)]
    fine=np.unique(np.r_[order[:opt.fine_phases],extra])
    for h in fine:evaluate(h,opt.fine_nodes)
    best,heap=info();upper=-heap[0][0]
    # Intervals with a known witness lower that could already dominate are
    # included in this maximum; all upper records remain explicit.
    upper=max(upper,max(v['lower'] for v in table.values()))
    protected_intervals=[(-u,a,b) for u,a,b in heap if b<=protected_right]
    protected_upper=max(v[0] for v in protected_intervals)
    ledger=[]
    for h,v in sorted(table.items()):
        key='upper_orientation_results' if 'upper_orientation_results' in v else 'orientation_results'
        branch=(min(v[key],key=lambda z:z['finite_upper']) if v[key] else None)
        ledger.append(dict(phase=h,nodes=v.get('upper_nodes',v['nodes']),continuum_upper=v['upper'],
            sampled_orthogonal_motion=None if branch is None else branch['alignment'],
            finite_max_residual=None if branch is None else branch['finite_upper'],
            trivial_alignment_bound=band.speed*min(h,abs(full/2-h))))
    cp.save('edge_continuum_alignment_ledger',dict(rank=row['index'],records=ledger))
    new_cap=min(best['lower']/.3,10*row['radius_ceiling'])
    windows=[dict(sign=sign,rolling_lower=dlo,rolling_upper=10*row['radius_ceiling'],
               combined_certificate_upper=new_cap,margin_for_this_material_certificate=new_cap-dlo,
               required_material_at_rolling_floor=.3*dlo)
            for sign,dlo in zip((-1,1),row['rolling'])]
    return dict(rank=row['index'],source=row,arclength=full,guaranteed_patch_reserve=opt.reserve,
                admissible_phase_interval=[0.,row['corridor']],protected_folded_interval=[0.,protected_right],
                folded_interval=[0.,right],protected_phase_upper=protected_upper,
                actual_mark_reserve_at_witness=row['corridor']-best['phase'],kappa_bound=band.kbound,
                edge_acceleration_bound=band.k2,sampled_phase_count=len(table),fine_phases=fine,
                all_admissible_material_lower=best['lower'],all_admissible_material_upper=upper,
                bracket_width=upper-best['lower'],best=best,
                all_phase_upper_interval=heap[0][1:],windows=windows,
                previous_center_witness=row['mat'],improvement=best['lower']-row['mat'],
                endpoint_bounds=[compact(table[h]) for h in sorted(table)])

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ranks',nargs='+',type=int,default=[4,7,1,6])
    ap.add_argument('--nodes',type=int,default=320)
    ap.add_argument('--fine-nodes',type=int,default=640)
    ap.add_argument('--initial-phases',type=int,default=10)
    ap.add_argument('--phase-budget',type=int,default=46)
    ap.add_argument('--fine-phases',type=int,default=4)
    ap.add_argument('--phase-tolerance',type=float,default=.004)
    ap.add_argument('--dual-tolerance',type=float,default=.00022)
    ap.add_argument('--exchanges',type=int,default=11)
    ap.add_argument('--active-iterations',type=int,default=55)
    ap.add_argument('--add-labels',type=int,default=4)
    ap.add_argument('--reserve',type=float,default=.006)
    ap.add_argument('--halfwidth',type=float,default=.015)
    ap.add_argument('--checkpoint-file',default=os.environ.get('EDGE_MINIMAX_CHECKPOINT','helix_minimax_checkpoints.jsonl'))
    opt=ap.parse_args()
    if (set(opt.ranks)-{4,7,1,6} or len(set(opt.ranks))!=len(opt.ranks)
        or opt.nodes<30 or opt.fine_nodes<opt.nodes or opt.initial_phases<4 or opt.fine_phases<1
        or opt.phase_budget<opt.initial_phases+3 or min(opt.phase_tolerance,opt.dual_tolerance,opt.reserve)<=0
        or min(opt.exchanges,opt.active_iterations,opt.add_labels)<1 or opt.halfwidth!=.015):
        ap.error('Invalid four-core search, material grid or protected open band')
    start=time.perf_counter_ns()
    cp=ScientificCheckpoint(opt.checkpoint_file)
    try:
        # A non-coplanar tetrahedron, physically reflected and translated.
        # The full orthogonal optimum is zero and the proper one is positive.
        a=np.array([[0.,0.,0.],[1.,0.,0.],[0.,1.,0.],[0.,0.,.8]])
        b=a@np.diag([-1.,1.,1.])+np.array([.2,-.3,.4])
        w=np.array([.10,.25,.35,.30])
        positive=constrained_kabsch(a,b,w,1)[0]
        negative=constrained_kabsch(a,b,w,-1)[0]
        if negative>1.e-20 or positive<.005:
            raise ArithmeticError('Orthogonal/reflection Kabsch calibration failed')
        cp.save('two_orientation_control',dict(proper_weighted_squared=positive,improper_weighted_squared=negative))
        orbit=geom.Orbit(geom.BASE,-1,8192)
        _,coef,_=hel.cosine_reference(orbit,128)
        cb=float(np.sum(abs(coef)))
        cp.save('pure_geometry_inversions',dict(reference=RETURN_SHA,rows=EXCLUDED,
             meaning='Both directions at ranks 0 and 5 violate rolling diameter lower <= ten times opposite-radius ceiling independently of material. Floating source values.'))
        final=[]
        for i in opt.ranks:
            row=next(z for z in ROWS if z['index']==i)
            result=run_core(row,cb,opt,cp)
            final.append(result)
            cp.save('complete_edge_band',result)
        out=dict(parameters=vars(opt),source_run=46868420228,source_job=143415851612,source_summary_sha256=RETURN_SHA,
                 recovered_ranks=opt.ranks,original_scan_repeated=False,pure_geometry=EXCLUDED,
                 base_cosine_absolute_sum=cb,results=final,exec_ns=time.perf_counter_ns()-start,
                 limits='The two edge maxima are exact for this affine ribbon. Numerical Frenet trajectories, their period, optimization and arithmetic have no interval certificate. An upper bound for this band never bounds additional labels on a closed extension.')
        print(json.dumps(json_safe(out),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close()
        print('EDGE_MINIMAX_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
