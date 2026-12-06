"""Restore the actual initial surface and find intrinsic paths and one-free-label upper-ball obstructions."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
import entire
import inclined


def closegraph(X,cfg):
    tr=cKDTree(X);edges=[]
    for stride,cut in cfg['edges']:
        ids=np.arange(0,len(X),stride);pair=cKDTree(X[ids]).query_pairs(cut,output_type='ndarray')
        edges.append(ids[pair])
    _,j=tr.query(X,k=18)
    k=np.repeat(np.arange(len(X)),j.shape[1]);edges.append(np.sort(np.column_stack([k,j.ravel()]),axis=1))
    p=np.unique(np.concatenate(edges),axis=0);p=p[p[:,0]!=p[:,1]]
    d=np.linalg.norm(X[p[:,1]]-X[p[:,0]],axis=1);p=p[d<1.8];d=d[d<1.8]
    length=2*np.arcsin((d+cfg['working_coordinate_allowance'])/2)
    # Integer nonnegative edge weights avoid spuriously short floats.
    unit=cfg['weight_scale'];w=np.ceil(length*unit).astype(np.int64)
    G=coo_matrix((np.r_[w,w],(np.r_[p[:,0],p[:,1]],np.r_[p[:,1],p[:,0]])),shape=(len(X),len(X))).tocsr()
    return G,p,w


def run(cfg,prior,out):
    out.mkdir(parents=True,exist_ok=True);f=np.load(next(prior.rglob('fixed-shared-geometry.npz')))
    xs=f['held_x'];az=f['held_u'];rr=f['X0held'].reshape(len(xs),len(az),6,3)
    # Avoid a large pile of nearly identical nodes at the entrance.
    take=np.r_[True,np.diff(np.floor(xs/cfg['spatial_bin']))!=0]
    moved=rr[take,:,0].reshape(-1,3);xm=np.broadcast_to(xs[take,None],(take.sum(),len(az))).ravel();um=np.tile(az,int(take.sum()))
    static=f['stationary_points'];normal=f['stationary_normals'];nb=len(az)
    layers=np.arange(len(static))//nb;angles=np.arange(len(static))%nb
    mask=np.isin(layers,cfg['static_layers'])&(angles%cfg['static_step']==0)
    # All selected exterior points stay put; both upper coordinates are
    # fixed at the original certified terminal positions only.
    si=np.flatnonzero(mask);A=static[si];na=normal[si];marks=f['initial_hard'];N=len(moved)
    X=np.vstack([moved,A,marks]);anchor=np.arange(N,len(X));nr=len(A)
    Y=np.vstack([A,inclined.spin(marks,2.38)+[0.,0.,-.96]])
    Lg,P,ed=closegraph(X,cfg);length,pred=dijkstra(Lg,directed=False,indices=anchor,return_predecessors=True)
    U=length/cfg['weight_scale'];dil=np.sqrt((1+1e-6)/(1-1e-6));U*=dil
    def path(i,j):
        ans=[int(j)]
        while ans[-1]!=anchor[i]:
            nex=int(pred[i,ans[-1]])
            if nex<0:raise ValueError('unconnected graph')
            ans.append(nex)
        return ans[::-1]
    summaries=[]
    for h in [0,1]:
        target=N+nr+h;ch=Y[-2+h]-A;d=np.linalg.norm(ch,axis=1)
        alpha=np.arcsin(np.clip(abs(np.einsum('ij,ij->i',na,ch))/d,0.,1.))
        upper=U[:nr,target];w=np.minimum(alpha,upper/cfg['r'])
        penalty=cfg['r']*(w-np.sin(alpha)+np.sin(alpha-w))
        direct=d-upper;diff=direct+penalty
        i=int(np.argmax(diff));k=int(np.argmax(direct))
        rows=[]
        for ix in [i,k]:
            chain=path(ix,target)
            rows.append(dict(static=int(si[ix]),initial_vertices=chain,chord=float(d[ix]),dilated_length=float(upper[ix]),
                endpoint_tilt_cost=float(penalty[ix]),gap=float(diff[ix]),direct_gap=float(direct[ix])))
        summaries.append(rows)
        print('TWO_REAL_MARKS_AND_A_STATIONARY_END_NORMAL',h,json.dumps(rows),flush=True)
    # Every admissible location of free material label j lies in the
    # intersection of balls B(Y_i,U_ij). One convex combination of
    # squared radii has the exact center-and-radius identity below.
    M=N;mu=Y[np.argmin(U[:,:M],axis=0)].copy()
    h=-np.min(U[:,:M],axis=0)**2;bounds=U[:,:M].T**2
    y2=np.einsum('ij,ij->i',Y,Y);ii=np.arange(M);selection=[];step=[];best=[];results=[]
    allc=np.concatenate([A+cfg['r']*na,A-cfg['r']*na])
    tc=cKDTree(allc)
    for it in range(cfg['dual_steps']):
        D=np.maximum((mu*mu).sum(1)[:,None]-2*mu@Y.T+y2[None,:],0.)
        residual=D-bounds-h[:,None];idx=np.argmax(residual,axis=1);gg=residual[ii,idx]
        t=np.clip(gg/(2*np.maximum(D[ii,idx],1.e-40)),0.,1.)
        h+=t*gg-t*t*D[ii,idx];mu+=t[:,None]*(Y[idx]-mu);selection.append(idx);step.append(t)
        if it in [1,7,23,cfg['dual_steps']-1]:
            # A selected upper ball may already lie strictly inside an
            # exterior tangent open ball. This includes both signs.
            dist,nearest=tc.query(mu)
            inside=cfg['r']-dist-np.sqrt(np.maximum(0,-h))
            top=np.argsort(-h)[:6];inner=np.argsort(-inside)[:6]
            best.extend(top);best.extend(inner)
            result=dict(it=it,upper_gap=float(np.max(h)),stationary_ball_gap=float(np.max(inside)),top=top.tolist(),inner=inner.tolist())
            results.append(result);print('ALL_TRUE_FREE_POINTS_AND_THE_TWO_FIXED_TARGETS',json.dumps(result),flush=True)
    ids=np.unique(best);weights=np.zeros((len(ids),len(anchor)))
    weights[np.arange(len(ids)),np.argmin(U[:,ids],axis=0)]=1
    for sel,tt in zip(selection,step):
        weights*=1-tt[ids,None]
        weights[np.arange(len(ids)),sel[ids]]+=tt[ids]
    np.savez_compressed(out/'actual-graph-and-rigid-exterior-upper-balls.npz',X=X,free_x=xm,free_u=um,anchors=anchor,
        fixed_static_indices=si,terminal=Y,graph_edges=P,integer_weights=ed,anchor_lengths=length,predecessors=pred,
        selected_free=ids,chosen_simplex=weights,upper_gap=h[ids],enclosing_centers=mu[ids])
    (out/'source-geodesics-to-the-two-required-nose-points.json').write_text(json.dumps(dict(
        vertices=len(X),pairs=len(P),anchors=len(anchor),marks=summaries,dual=results),indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
