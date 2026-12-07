"""Integer/Fraction outward chord and traction certificate, including imperfect registration."""
from fractions import Fraction as F
from functools import lru_cache
import math
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from scipy.optimize import linprog

S=10**6;H=10**4;W=10**7
def ceil_int(x):return -((-x.numerator)//x.denominator)
def normup(v):
    a=sum(int(i)*int(i) for i in v);b=math.isqrt(a);return b+int(b*b<a)
def arcs(d,r):
    # h / d = asin(x) / x, coefficients positive and decreasing. Use
    # seven explicit terms and a geometric majorant of the remaining tail.
    x=F(d,2*H)/r
    if x>=1:raise ArithmeticError('an edge is outside the reach inversion interval')
    z=x*x
    c=lambda k:F(math.comb(2*k,k),4**k*(2*k+1))
    return ceil_int(d*(sum(c(k)*z**k for k in range(8))+c(8)*z**8/(1-z)))

def geom(total,hardvel,ed,nf,r,ef,eh):
    P=np.rint(S*total).astype(np.int64);V=np.rint(S*hardvel).astype(np.int64)
    i,j=ed.T;delta=P[i]-P[j];err=np.r_[np.full(nf,ef,dtype=int),np.full(len(V),eh,dtype=int)]
    e=err[i]+err[j];di=np.array([normup(v) for v in delta],dtype=np.int64)+e
    units=(di*H+S-1)//S
    bins=np.unique(units);table={int(v):arcs(int(v),r) for v in bins};h=np.array([table[int(k)] for k in units],dtype=np.int64)
    graph=sparse.coo_matrix((np.r_[h,h],(np.r_[i,j],np.r_[j,i])),shape=(len(P),len(P))).tocsr()
    dist,prev,roots=dijkstra(graph,directed=False,indices=np.arange(nf,len(P)),min_only=True,return_predecessors=True)
    if np.any(~np.isfinite(dist)):raise ArithmeticError('unreached free point')
    D=np.rint(dist).astype(np.int64)
    if np.any(abs(dist-D)>1e-9):raise ArithmeticError('noninteger registered path')
    # Each predecessor goes to a strictly smaller known integer distance.
    # A path to a genuine hard anchor is therefore verified without using
    # optimality of any shortest-path algorithm.
    short={}
    for a,b,g in zip(i,j,h):
        key=(int(min(a,b)),int(max(a,b)));short[key]=min(short.get(key,int(g)),int(g))
    for v in range(nf):
        q=int(prev[v]);key=(min(q,v),max(q,v))
        if q<0 or key not in short or D[q]+short[key]>D[v] or D[q]>=D[v]:raise ArithmeticError('invalid path')
    return P,V,delta,e,h,D

def price(g,ed,nf,r,Vbound,Gbound,ev,weights,solve=None):
    P,V,delta,e,h,D=g;i,j=ed.T
    v=np.rint(weights/max(1e-30,np.max(abs(weights)))*W).astype(np.int64)
    deg=np.bincount(np.r_[i,j],minlength=len(P))
    safe=int(deg.max())*W*int(abs(delta).max())
    if safe>=2**61:raise ArithmeticError('unsafe integer accumulator')
    f=np.zeros_like(P);np.add.at(f,i,v[:,None]*delta);np.add.at(f,j,-v[:,None]*delta)
    fn=[normup(row) for row in f]
    work=F(abs(sum(int(a)*int(b) for a,b in zip(f[nf:].ravel(),V.ravel()))),W*S*S)
    invalid=F(sum(fn[nf:])*ev,W*S*S)
    free0=F(sum(fn[:nf]),W*S)
    free1=F(sum(a*int(b) for a,b in zip(fn[:nf],D)),W*S*H)
    free2=F(sum(a*int(b)**2 for a,b in zip(fn[:nf],D)),2*W*S*H**2)
    vh=F(Vbound);gh=F(Gbound)
    num=work-invalid-vh*free0-gh*free1
    eorder=0;esecond=0;h4=0
    for weight,xe,he,md in zip(v,e,h,np.minimum(D[i],D[j])):
        w=abs(int(weight));t=int(he);j0=int(xe)
        h4+=w*t**4;eorder+=w*j0*t;esecond+=w*j0*t*(2*int(md)+t)
    regc=F(eorder,W*S*H);reg2=F(esecond,2*W*S*H**2)
    den=F(h4,W*H**4)/(12*r)+free2+reg2;num-=gh*regc
    lo=max(F(0),num/den) if den else F(0)
    summary=dict(geodesic_second_derivative_lower=float(lo),exact_lower=[str(lo.numerator),str(lo.denominator)],
                 hard_work=float(work),edge_error_work=float(gh*regc),free_force_l21=float(free0),
                 max_graph_anchor_path=float(D.max()/H),nonzero_integer_weights=int(np.count_nonzero(v)),
                 hard_velocity_error=ev/S,robust_lp=None if solve is None else float(solve))
    return summary,v

def all_candidates(total,V,ed,nf,r,ef,eh,ev,Vb,Gb,A,raw_w,lp):
    g=geom(total,V,ed,nf,r,ef,eh);P,HH,delta,e,h,D=g;i,j=ed.T
    base,v=price(g,ed,nf,r,Vb,Gb,ev,raw_w)
    if not lp:return base,v
    # Use the same rounded coordinates as the final certificate to select
    # weights. The later integer verification works for arbitrary weights.
    d=delta/S;a=np.zeros(len(ed));inc=j>=nf
    a[inc]=np.einsum('ij,ij->i',d[inc],-HH[j[inc]-nf]/S)
    from scipy import sparse as sp
    rid=np.repeat(np.arange(len(ed)),3);axis=np.tile(np.arange(3),len(ed))
    ck=[];rk=[];vv=[]
    for ends,sign in [(i,1),(j,-1)]:
        keep=np.repeat(ends<nf,3);rk.extend(rid[keep]);ck.extend((np.repeat(ends,3)*3+axis)[keep]);vv.extend(sign*d.ravel()[keep])
    A=sp.coo_matrix((vv,(rk,ck)),shape=(len(ed),3*nf)).tocsr()
    h0=h/H;e0=e/S;md=np.minimum(D[i],D[j])/H
    den=h0**4/(12*float(r))+e0*h0*(md+h0/2)
    allowance=e0*h0*float(F(Gb))+np.linalg.norm(d,axis=1)*(ev/S)*inc
    M=A.multiply((1/den)[:,None]).tocsr()
    op=linprog(np.r_[np.zeros(3*nf),1.],A_ub=sp.vstack([sp.hstack([M,-np.ones((len(ed),1))]),sp.hstack([-M,-np.ones((len(ed),1))])]),
          b_ub=np.r_[(-a+allowance)/den,(a+allowance)/den],bounds=[(None,None)]*(3*nf)+[(0,None)],method='highs',options={'time_limit':120})
    if op.success:
        pp=-np.asarray(op.ineqlin.marginals);ww=(pp[:len(ed)]-pp[len(ed):])/den
        if abs(ww).max()>0:
            other,weights=price(g,ed,nf,r,Vb,Gb,ev,ww,op.fun)
            if other['geodesic_second_derivative_lower']>base['geodesic_second_derivative_lower']:return other,weights
    base['robust_lp_status']=str(op.message);return base,v
