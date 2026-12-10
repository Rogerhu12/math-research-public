"""A marked all-pairs intrinsic necessary test on the actual fixed initial surface of the fifth sphere."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.optimize import linprog
from r940_repair_the_entire_real_macro_cap_by_equator_fixed_gauss_supports_with_both_signed_radius_pencils_and_one_registered_initial_metric import Parent
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import rim
R=.205084
TAU=2*np.pi

def grid(M,n,m):
    u=TAU*np.arange(m)/m
    # The common marked upper rim consists of the very first m nodes.
    levels=np.linspace(1.,.0005,n)
    r,theta=np.meshgrid(levels,u,indexing='ij')
    # Alternate the interior rings to reduce preferred chord directions in a discrete path.
    theta[1::2]+=np.pi/m
    y,x=1-r.ravel()**2,theta.ravel()
    world=[]
    for j in range(0,len(y),100):
        q=M.pack(y[j:j+100],x[j:j+100]);world.append(q.left[:,0])
    world=np.concatenate(world)
    base,final,*_=rim(M.S.p,u,1.);F=final[:,0];T=final[:,1]
    N=np.c_[T[:,1],-T[:,0],np.zeros(m)]
    N=N/np.linalg.norm(N,axis=1)[:,None]
    if abs(base[:,0]-world[:m]).max()>2e-8:raise ArithmeticError('the graph nodes and actual marked initial rim differ')
    return world,y,x,F,N

def lower(F,N,i,j):
    d=F[j]-F[i];ell=np.linalg.norm(d,axis=1)
    ax=np.arctan2(d[:,1],d[:,0]);best=ell.copy();direction=ax.copy()
    for relative in np.linspace(-1.27,1.27,121):
        a=ax+relative;e=np.c_[np.cos(a),np.sin(a),np.zeros(len(a))]
        h=np.arcsin(np.clip(abs(np.sum(e*N[i],axis=1)),0.,1.));k=np.arcsin(np.clip(abs(np.sum(e*N[j],axis=1)),0.,1.))
        v=np.sum(e*d,axis=1)+R*(h+k-np.sin(h)-np.sin(k))
        ok=(ell>=R*(h+k))&(v>best);best[ok]=v[ok];direction[ok]=a[ok]
    return best,direction

def common_center_and_normal(U,F,N):
    ang=TAU*np.arange(24)/24;directions=[]
    for z in (-1.,-.78,-.43,-.18,0.,.18,.43,.78,1.):
        directions.extend([[np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z] for t in (ang[:1] if abs(z)==1 else ang)])
    E=np.array(directions);beta=np.arcsin(np.clip(abs(E@N.T),0.,1.));c=R*(beta-np.sin(beta));ue=U[None,:]
    end=np.where(ue>=R*beta,ue-c,R*(np.sin(beta)-np.sin(beta-ue/R)))
    upper=np.min(E@F.T+end,axis=1);rows=[np.c_[E,np.zeros_like(E)]];bounds=[upper]
    large=U>=np.pi*R
    if np.any(large):
        both=np.min((E@F.T+ue-c)[:,large],axis=1)
        for b in (.23,.49,.73,.87,.95,.986):
            slope=R*(1/np.sqrt(1-b*b)-1);intercept=R*(np.arcsin(b)-b)-slope*b
            for sign in (-1.,1.):
                rows.append(np.c_[E,sign*slope*E]);bounds.append(both-intercept)
    near=U<np.pi*R
    if np.any(near):
        rows.append(np.c_[np.zeros((sum(near),3)),-N[near]]);bounds.append(-np.cos(U[near]/R))
    A=np.vstack(rows);b=np.concatenate(bounds);loss=[]
    # The six closed caps |n_j|>=1/sqrt(3) cover the unit sphere.
    for j in range(3):
        for sign in (-1.,1.):
            box=[(None,None)]*3+[(-1.,1.)]*3+[(None,None)]
            box[3+j]=(-1.,-1/np.sqrt(3)) if sign<0 else (1/np.sqrt(3),1.)
            lp=linprog(np.r_[np.zeros(6),1.],A_ub=np.c_[A,-np.ones(len(b))],b_ub=b,bounds=box,method='highs')
            if not lp.success:raise ArithmeticError(('normal/position trial',lp.message))
            loss.append(float(lp.fun))
    return loss

def run(M,n,m,cut):
    P,y,u,F,N=grid(M,n,m);pairs=cKDTree(P).query_pairs(cut,output_type='ndarray')
    d=np.linalg.norm(P[pairs[:,1]]-P[pairs[:,0]],axis=1)
    w=2*R*np.arcsin(d/(2*R))
    A=coo_matrix((np.r_[w,w],(np.r_[pairs[:,0],pairs[:,1]],np.r_[pairs[:,1],pairs[:,0]])),shape=(len(P),len(P))).tocsr()
    distance,prior=dijkstra(A,directed=False,indices=np.arange(m),return_predecessors=True)
    i,j=np.triu_indices(m,1);L,angle=lower(F,N,i,j);high=distance[i,j]
    if not np.isfinite(high).all():raise ValueError('some admissible waist paths were disconnected')
    # A near-neighbour ratio approaches one without testing the macroscopic mechanism.
    eligible=(np.linalg.norm(F[j]-F[i],axis=1)>.7)&((j-i)>m//12)
    order=np.flatnonzero(eligible);order=order[np.argsort((L/high)[order])[::-1]][:12]
    rows=[]
    for k in order:
        a,b=int(i[k]),int(j[k]);path=[b];v=b
        while v!=a:
            v=int(prior[a,v])
            if v<0:raise ValueError('unreachable material nodes')
            path.append(v)
        rows.append(dict(mark_indices=[a,b],marked_material_angles=[float(u[a]),float(u[b])],lower=float(L[k]),upper=float(high[k]),
                         ratio=float(L[k]/high[k]),epsilon_if_directed=float((L[k]/high[k])**2-1),
                         support_direction=float(angle[k]),path_yu=np.c_[y[path],u[path]].tolist()))
    # Also retain the long diameter pair even when it is not the worst ratio.
    a=0;b=m//2;ll,aa=lower(F,N,np.array([a]),np.array([b]))
    internal=[]
    if n>=69:
        for ring in (3,8,16,28,43,57,67):
            for col in (0,m//16,m//8,3*m//16,m//4):
                node=ring*m+col;loss=common_center_and_normal(distance[:,node],F,N)
                internal.append(dict(node=node,y=float(y[node]),u=float(u[node]),minimum_slack_of_best_branch=min(loss),six_closed_cap_slacks=loss))
    return dict(n=n,m=m,contact_cutoff=cut,nodes=len(P),edges=len(d),all_mark_pairs=len(i),
                best_eligible=rows,long_axis=[float(ll[0]),float(distance[a,b])],common_inner_marks=internal)

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Parent(root,aux);f=out/'all-waist-terminal-tangent-cones-and-actual-initial-short-chord-graph.json'
    rows=[]
    for n,m,cut in ((29,80,.19),(49,128,.16),(69,192,.14)):
        q=run(M,n,m,cut);rows.append(q);f.write_text(json.dumps(rows))
        print('TRUE ALL-MARK TERMINAL NECESSARY DISTANCES',n,m,q['nodes'],q['edges'],q['all_mark_pairs'],q['long_axis'],
              [(v['mark_indices'],v['lower'],v['upper'],v['ratio']) for v in q['best_eligible'][:4]],
               max((v['minimum_slack_of_best_branch'] for v in q['common_inner_marks']),default=None),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
