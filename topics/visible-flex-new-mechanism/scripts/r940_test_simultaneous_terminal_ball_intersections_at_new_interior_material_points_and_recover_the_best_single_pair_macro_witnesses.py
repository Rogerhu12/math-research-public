"""Use interior-source path budgets to multiple prescribed terminal positions; no geometric point regenerated."""
import itertools,json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import load_npz
from scipy.sparse.csgraph import dijkstra
from scipy.spatial.distance import cdist
def candidate(Y,rs,S):
    ids=np.asarray(S,int);P=Y[ids];radius=rs[ids]
    if len(S)==1:return -radius[0]**2,P[0],np.ones(1)
    D=P[1:]-P[0];gram=D@D.T
    if np.linalg.cond(gram)>1.e12:return None
    rhs=np.diag(gram)-radius[1:]**2+radius[0]**2
    b=np.linalg.solve(2*gram,rhs);alpha=np.r_[1-b.sum(),b]
    if alpha.min()<-1.e-12:return None
    alpha=np.maximum(0,alpha);alpha/=alpha.sum();center=alpha@P
    objective=alpha@(np.sum((P-center)**2,axis=1)-radius**2)
    return float(objective),center,alpha
def solve_exact(Y,R):
    ids=[int(np.argmin(R))];value,center,alpha=candidate(Y,R,ids)
    for step in range(30):
        q=np.sum((Y-center)**2,axis=1)-R*R
        j=int(q.argmax());gap=float(q[j]-value)
        if gap<2.e-9 or j in ids:break
        tested=ids+[j];best=(value,center,alpha);bestids=ids
        for k in range(2,min(4,len(tested))+1):
            for small in itertools.combinations(ids,k-1):
                sub=list(small)+[j];trial=candidate(Y,R,sub)
                if trial is not None and trial[0]>best[0]+1.e-13:best=trial;bestids=sub
        if bestids==ids:break
        ids=bestids;value,center,alpha=best
    q=np.sum((Y-center)**2,axis=1)-R*R
    return dict(lower=float(value),upper=float(q.max()),indices=ids,alpha=alpha.tolist(),center=center.tolist(),steps=step+1)
def fw(Y,R):
    # Every convex combination gives an actual lower bound even before stationarity.
    n=len(R);s1=np.sum(Y*Y,axis=1);R2=R*R
    ids=np.argmin(R,axis=1);m=Y[ids].copy();a=s1[ids]-R2[np.arange(n),ids]
    for it in range(90):
        v=s1[None,:]-R2-2*m@Y.T;j=np.argmax(v,axis=1);u=Y[j]-m
        b=s1[j]-R2[np.arange(n),j];dq=b-a-2*np.sum(u*m,axis=1)
        t=np.clip(dq/(2*np.sum(u*u,axis=1)+1.e-22),0,1)
        a+=t*(b-a);m+=t[:,None]*u
    lower=a-np.sum(m*m,axis=1)
    hi=np.max(s1[None,:]+np.sum(m*m,axis=1)[:,None]-2*m@Y.T-R2,axis=1)
    return lower,hi
def main(src,out):
    tic=time.perf_counter();A=load_npz(src/'new-all-circle-augmented-initial-BLW-graph.npz')
    f=np.load(src/'all-circle-augmented-nodes.npz',allow_pickle=False);X=f['xyz'];tag=f['part'];p1=f['p1'];p2=f['p2'];ell=f['l'];mid=f['selected'];up=f['upper']
    h=np.load(src/'all-new-terminal-circles-and-upper-path-costs.npz',allow_pickle=False);lam=h['lambda_grid'];physical=h['physical'];U=h['U'];n=len(ell)
    old=cdist(X[mid],X[mid]);summary=[];starget=[.77,.78,.79,.8,.81,.82,.83,.84,.85]
    selected=[]
    # The 0.3 collar probes already have all distances; use new strictly free sources only.
    for part,nwant in [('wall',420),('fan',460),('roof',460)]:
        ids=np.flatnonzero((tag==part)&(X[:,1]>.37))
        selected.extend(ids[np.linspace(0,len(ids)-1,min(len(ids),nwant),dtype=int)])
    selected=np.unique(selected);v=np.empty((len(selected),2*n))
    for ii in np.array_split(np.arange(len(selected)),(len(selected)+13)//14):
        ds=dijkstra(A,directed=True,indices=selected[ii])
        v[ii]=ds[:,np.r_[mid,up]]
    # An explicit path through a true equator vertex connects to a lower rim point by reflection.
    opposite=np.full((len(v),n),np.inf);via=np.zeros_like(opposite,dtype=int)
    for k in range(n):
        w=v[:,k,None]+U[k,None,n:]
        choose=w<opposite;via[choose]=mid[k];opposite[choose]=w[choose]
    rad=np.column_stack((v,opposite))*np.sqrt((1+1.e-6)/(1-1.e-6))
    np.savez_compressed(out/'new-free-source-budgets-to-all-three-labelled-circles.npz',selected=selected,costs=v,opposite=opposite,via=via,l=ell,X=X[selected],p1=p1[selected],p2=p2[selected],part=tag[selected])
    for t in starget:
        it=int(np.argmin(abs(lam-t)));Y=physical[it]
        if abs(lam[it]-t)>1.e-9:raise ValueError('missing original phase')
        dist=cdist(Y,Y);diff=abs(dist-old)
        ia,ib=np.unravel_index(diff.argmax(),diff.shape);da,db=np.unravel_index(dist.argmax(),dist.shape)
        mrow=dict(phase=t,macro_l=[float(ell[ia]),float(ell[ib])],macro_initial=float(old[ia,ib]),macro_terminal=float(dist[ia,ib]),delta_mat=float(diff[ia,ib]/2),
            diameter_l=[float(ell[da]),float(ell[db])],hard_diameter=float(dist[da,db]),delta_image=float((dist[da,db]-9.978000000000001)/2))
        target=np.vstack((Y,Y+[0.,.30,0.],Y-[0.,.30,0.]))
        lo,hi=fw(target,rad)
        strongest=None;details=[]
        # Rankings from both feasible dual mixtures and explicit pointwise primal radii.
        dense=np.unique(np.r_[np.argsort(lo)[-28:],np.argsort(hi)[-28:],np.flatnonzero(lo>0)[:90]])
        for i in dense:
            rep=solve_exact(target,rad[i]);rep['free_index']=int(selected[i]);rep['free_patch']=str(tag[selected[i]])
            rep['free_parameter']=[float(p1[selected[i]]),float(p2[selected[i]])]
            rep['hard_material']=[[float(ell[j%n]),[0.,.30,-.30][j//n]] for j in rep['indices']]
            rep['radii']=[float(rad[i,j]) for j in rep['indices']]
            details.append(rep)
            if strongest is None or rep['lower']>strongest['lower']:strongest=rep
        mrow.update(fw_positive=int(np.count_nonzero(lo>1.e-8)),fw_peak=float(lo.max()),max_primal_upper=float(hi.max()),
            strongest=strongest,refined_free=len(dense))
        print('CANDIDATE_REDUCED_CROWN',json.dumps(mrow),flush=True)
        summary.append(mrow)
        (out/f'active-free-constraints-{it}.json').write_text(json.dumps(details)+'\n')
    rec=dict(poses=summary,new_interior_sources=len(selected),actual_geometry_calls=0,seconds=time.perf_counter()-tic,
        scope='A positive dual combination would exclude the fixed label assignment following coordinate and path enclosures. A negative sampled margin does not establish an intrinsic extension or existence of a shared metric.')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('CROWN_ALL_FREE_MULTIBALL',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
