"""Eliminate all unknown annular vertices by true materials, stress flows and upper length bounds."""
from collections import deque

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree

P=1<<27
J=1<<22
L=P*J


def up(a,b):return -((-a)//b)


def upper_ticks(a,b):
    # Both endpoint inputs admit one dyadic coordinate tick of uncertainty.
    d=sum((abs(int(x)-int(y))+2)**2 for x,y in zip(a,b))
    u=up(L*d*100**2,4*27**2*P**2)
    if u>=L:raise ArithmeticError('the chord cell exceeds the known diameter of a rolling ball')
    term=total=L
    for k in range(32):
        term=up(term*u*(2*k+1)**2,L*(2*k+2)*(2*k+3))
        total+=term
    total+=up(term*u,L-u)
    return up(1000001*d*total**2,999999*P**2*L)


def network(ref,r,m,inner,hard):
    # All selected upper material labels are real. The bottom labels are their
    # actual antipodes. The 32 conservative equatorial rotation labels are
    # not admissible length anchors and do not enter this graph.
    rr=np.unique([np.argmin(abs(r-x)) for x in np.r_[np.linspace(.025,1.05,18),inner]])
    aa=np.arange(0,m,max(1,m//24));ids=(rr[:,None]*m+aa).ravel()
    X=np.r_[ref[0,ids],-ref[0,ids],hard,-hard]
    known=np.r_[np.tile(np.repeat(r[rr]<=inner,len(aa)),2),np.full(2*len(hard),True)]
    if not np.any(~known):raise ArithmeticError('the free annular graph lost the entire transition')
    D=np.rint(X*P).astype(np.int64);ed=cKDTree(X).query_pairs(.465,output_type='ndarray')
    delta=X[ed[:,0]]-X[ed[:,1]];sq=np.einsum('ij,ij->i',delta,delta)
    # Complete the short network for unknowns; direct anchored pairs are
    # tested independently and are excluded from the free-vertex dual.
    ed=ed[(sq>.028**2)&(~known[ed[:,0]]|~known[ed[:,1]])]
    adjacency=[[] for x in X]
    for k,(a,b) in enumerate(ed):
        adjacency[a].append((b,k));adjacency[b].append((a,k))
    sequence=list(np.flatnonzero(known));seen=set(sequence);queue=deque(sequence);pred={}
    while queue:
        a=queue.popleft()
        for b,k in adjacency[a]:
            if b in seen:continue
            seen.add(b);pred[b]=(a,k);sequence.append(b);queue.append(b)
    selected=np.array([i for i,(a,b) in enumerate(ed) if a in seen],dtype=int)
    old_to_new={int(v):i for i,v in enumerate(selected)};ed=ed[selected]
    pred={b:(a,old_to_new[k]) for b,(a,k) in pred.items()}
    free=np.array(sorted(pred),dtype=int);anchor=np.flatnonzero(known)
    caps=np.array([upper_ticks(D[a],D[b]) for a,b in ed],dtype=np.int64)
    return dict(ids=ids,edges=ed,cap=caps,pred=pred,order=list(reversed(sequence)),free=free,anchor=anchor,
                init=D,hard=hard,known=known)


def harmonic(g,Y,conduct):
    a,b=g['edges'].T;n=len(Y);known=g['anchor'];free=g['free']
    M=coo_matrix((np.r_[conduct,conduct,-conduct,-conduct],(np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(n,n)).tocsc()
    z=Y.copy()
    if len(free):z[free]=spsolve(M[free,:][:,free],-(M[free,:][:,known]@Y[known]))
    return z


def certify(g,Y,conduct):
    a,b=g['edges'].T
    # Fix integer weights before the final linear solve. Rounding its flows
    # need not preserve equilibrium, so route all interior residues to anchors.
    c=np.maximum(1,np.rint(conduct/max(conduct)*2**20)).astype(np.int64)
    y=np.rint(P*Y).astype(np.int64);z=harmonic(g,y/P,c.astype(float))
    initial_flow=J*c[:,None]*(z[b]-z[a])
    if not np.isfinite(initial_flow).all() or np.max(abs(initial_flow))>=2**52:raise ArithmeticError('flow scale is too large')
    F=np.rint(initial_flow).astype(np.int64).astype(object)
    net=np.zeros((len(Y),3),dtype=object);np.add.at(net,a,-F);np.add.at(net,b,F)
    for i in g['order']:
        if i not in g['pred']:continue
        j,k=g['pred'][i];v=net[i].copy();F[k]+=v if a[k]==i else -v
        net[j]+=v;net[i]=0
    if np.any(net[g['free']]):raise ArithmeticError('rounded flux failed exact interior balance')
    # Tree repairs and all certificate arithmetic use arbitrary-size integers.
    if max(np.max(abs(F)),np.max(abs(net)))>=2**62:raise ArithmeticError('the stored flow exceeds its signed integer format')
    F=F.astype(np.int64);net=net.astype(np.int64)
    boundary=2*sum(int(v)*int(x)-abs(int(v)) for i in g['anchor'] for v,x in zip(net[i],y[i]))
    energy=sum(up(L*sum(int(v)**2 for v in row),int(w)*J**2) for row,w in zip(F,c))
    upper=sum(int(w)*int(h) for w,h in zip(c,g['cap']))
    return dict(lower=int(boundary-energy),upper=int(upper),ratio=float((boundary-energy)/upper),
                conductance=c,flows=F,boundary_load=net[g['anchor']],anchors=y[g['anchor']])


def solve(g,world,epochs=42):
    """Return a genuine three-coordinate free placement and a sharpest stress seen."""
    Y=np.r_[world[0,g['ids']],-world[0,g['ids']],g['hard'],-g['hard']]
    a,b=g['edges'].T;U=g['cap']/L
    w=np.ones(len(a))/len(a);best=(-np.inf,None);primal=np.inf;placed=Y.copy();mean=None
    for k in range(epochs):
        c=w/U;z=harmonic(g,Y,c)
        sq=np.sum((z[b]-z[a])**2,axis=1)/U;lo=float(w@sq);hw=float(sq.max())
        if lo>best[0]:best=lo,c.copy()
        if hw<primal:primal=hw;placed=z.copy()
        mean=z.copy() if mean is None else (.87*mean+.13*z)
        mp=float(np.max(np.sum((mean[b]-mean[a])**2,axis=1)/U))
        if mp<primal:primal=mp;placed=mean.copy()
        # A positive entropy update keeps every connected interior block pinned.
        grad=np.clip(sq/max(1.,lo)-1.,-1.,4.)
        w*=np.exp(min(.9,3./np.sqrt(k+1))*grad);w/=w.sum()
        w=(1.-.0004)*w+.0004/len(w)
    cert=certify(g,Y,best[1])
    return dict(heuristic_upper=primal,all_soft_count=len(g['free']),edge_count=len(a),
                certificate=cert,placed=placed)
