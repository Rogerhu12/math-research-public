"""Price all changed endpoint chords against new routes through both halves of the retained original crown."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse.csgraph import dijkstra
from scipy.sparse import save_npz
from scipy.spatial.distance import cdist
import r940_price_every_pair_of_four_actual_crown_marks_with_reach_certified_short_chords_on_the_complete_new_initial_sphere as old
def main(src,out):
    start=time.perf_counter()
    with np.load(next(src.glob('actual-crown-four-mark-paths-652.npz')),allow_pickle=False) as f:
        X=f['xyz'];part=f['part'];p1=f['p1'];p2=f['p2'];marks=f['mark_parameter']
    eq=np.flatnonzero((part=='mark')|((part=='wall')&(p2==0)))
    eq=eq[np.argsort(p1[eq])]
    select=eq[::3].tolist()+np.arange(4).tolist()
    select=np.array(sorted(set(select),key=lambda i:p1[i]));ell=p1[select];N=len(ell)
    upper=X[select]+np.array([0,.30,0])
    cloud=np.vstack((X,upper));upper_id=len(X)+np.arange(N);near=np.r_[select,upper_id]
    A=old.graph(cloud,128)
    save_npz(out/'new-all-circle-augmented-initial-BLW-graph.npz',A)
    np.savez_compressed(out/'all-circle-augmented-nodes.npz',xyz=cloud,part=np.r_[part,np.full(N,'hard')],p1=np.r_[p1,ell],p2=np.r_[p2,np.full(N,.30)],l=ell,equator=eq,selected=select,upper=upper_id)
    # Distances on the upper hemisphere. Routes between opposite sides concatenate
    # at an actual equatorial vertex and reflect the second actual upper route.
    U=np.zeros((2*N,2*N));to_mid=np.zeros((N,len(eq)))
    for ii in np.array_split(np.arange(2*N),max(1,(2*N+15)//16)):
        D=dijkstra(A,directed=True,indices=near[ii])
        U[ii]=D[:,near]
        sel=ii>=N
        if sel.any():to_mid[ii[sel]-N]=D[sel][:,eq]
    cross=np.full((N,N),np.inf);via=np.zeros((N,N),int)
    for k in range(len(eq)):
        d=to_mid[:,k,None]+to_mid[:,k][None,:];up=d<cross
        via[up]=eq[k];cross[up]=d[up]
    assert np.max(abs(U-U.T))<2.e-10 and np.isfinite(U).all()
    lam=np.unique(np.r_[np.arange(2,100)/100,261125/262144,.275,.325,.375,.425,.475,.525,.575])
    target=np.sqrt((1+1.e-6)/(1-1.e-6));records=[];paths={};phase_curve=[]
    min_valid=.0
    def route(i,j):
        ds,pr=dijkstra(A,directed=True,indices=i,return_predecessors=True)
        q=[int(j)]
        while q[-1]!=i:
            q.append(int(pr[q[-1]]))
            if q[-1]<0:raise ArithmeticError('missing route')
        return q[::-1]
    for t in lam:
        F=old.g.Body(t).eval(ell,np.zeros(N))[0];phase_curve.append(F)
        dist=cdist(F,F);oldphase=X[select]
        # Guaranteed marked displacement is at least half the change of any chosen pair of chords.
        amp=np.max(abs(dist-cdist(oldphase,oldphase)))/2
        data=[('eq',dist,U[:N,:N]),('upper',dist,U[N:,N:]),('mixed',np.sqrt(dist**2+.30**2),U[:N,N:]),('opposite',np.sqrt(dist**2+.60**2),cross)]
        worst=None
        for name,ct,ut in data:
            score=ct-target*ut
            if name in ('eq','upper'):np.fill_diagonal(score,-np.inf)
            i,j=np.unravel_index(np.argmax(score),score.shape)
            rec=dict(phase=float(t),kind=name,i=int(i),j=int(j),l=[float(ell[i]),float(ell[j])],chord=float(ct[i,j]),upper=float(ut[i,j]),
                excess=float(score[i,j]),witness_lower_amp=float(amp))
            if worst is None or rec['excess']>worst['excess']:worst=rec
        records.append(worst)
        if np.any(abs(t-np.array([.02,.10,.20,.30,.35,.40,.45,.50,.55,.60]))<1.e-10) and worst['excess']>1.e-7:
            name=worst['kind'];i=worst['i'];j=worst['j']
            if name=='opposite':
                a=route(upper_id[i],via[i,j]);b=route(via[i,j],upper_id[j]);idx=np.r_[a,b[1:]]
                sign=np.r_[np.ones(len(a)),-np.ones(len(b)-1)]
            else:
                left=select[i] if name in ('eq','mixed') else upper_id[i]
                right=select[j] if name=='eq' else upper_id[j]
                idx=np.array(route(left,right));sign=np.ones(len(idx))
            tag=str(t);paths[tag+'_indices']=idx;paths[tag+'_mirror_y']=sign
            path=cloud[idx]*np.column_stack((sign*0+1,sign,sign*0+1))
            paths[tag+'_xyz']=path
    np.savez_compressed(out/'all-new-terminal-circles-and-upper-path-costs.npz',l=ell,U=U,cross=cross,via=via,lambda_grid=lam,physical=np.array(phase_curve),**paths)
    key=[a for a in records if any(abs(a['phase']-t)<1.e-10 for t in [.02,.1,.2,.3,.35,.4,.45,.5,.55,.6,.7,.8,.9])]
    rec=dict(nodes=len(cloud),retained_nodes=len(X),new_exact_collar_points=N,unlabelled_old_new_evaluations=0,half_edges=A.nnz//2,total_dijkstra_sources=2*N,
        sampled_all_phase_upper_obstruction=[z['phase'] for z in records if z['excess']>1.e-6],selected=key,
        scope='One unchanged marked material crop and two true open collar circles. Finite reach edges give possible obstructions. An absence of a found shortcut is not a lower bound on intrinsic distance or a common metric solution.',
        seconds=time.perf_counter()-start)
    (out/'all-phase.json').write_text(json.dumps(records,indent=2)+'\n')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('CROWN_ALL_TERMINAL_CIRCLES',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
