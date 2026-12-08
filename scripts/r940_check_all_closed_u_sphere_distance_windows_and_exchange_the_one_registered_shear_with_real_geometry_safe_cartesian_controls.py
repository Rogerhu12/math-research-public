"""Test real multi-point distances and a full physical spectral step on the closed two-bend U sphere."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csr_matrix,vstack
from scipy.sparse.csgraph import dijkstra
import tube as f
import metricwork as q
WID=1.10;BUD=.007;TS=np.linspace(0,1,9);q.WIDTH=WID;q.TIMES=TS
def stations(ns,nu,cap):
    s=np.r_[np.linspace(-f.LC,0,cap+1)[1:-1],np.linspace(0,f.L,ns),f.L+np.linspace(0,f.LC,cap+1)[1:-1]]
    u=2*np.pi*np.arange(nu)/nu;return np.meshgrid(s,u,indexing='ij')
def make(ns,nu,cap,gauge):
    s,u=stations(ns,nu,cap);return np.array([f.jet(s,u,t,gauge).reshape(-1,6,3) for t in TS]),s,u
def cp(t):
    s,u=np.meshgrid(np.linspace(-.6*f.LC,f.L+.6*f.LC,17),np.arange(6)*np.pi/3,indexing='ij')
    C=f.jet(s,u,t)[...,0,:].reshape(-1,3);p=f.marks(t);d=np.min(np.linalg.norm(C[:,None]-p,axis=-1),axis=1)
    return C,f.smooth((d-WID-.015)/.1)
def ker(X,C,gate):
    d=X[:,None]-C;v=np.maximum(0.,1.-(d*d).sum(-1)/WID**2);M=v**3*gate
    D=-6/WID**2*(v*v*gate)[...,None]*d
    H=gate[None,:,None,None]*(24/WID**4*v[...,None,None]*d[...,None]*d[...,None,:]-6/WID**2*v[...,None,None]**2*np.eye(3))
    return M,D,H
q.cps=cp;q.derivs=ker
def diameter_audit(ns=91,nu=44,cap=11):
    S,U=stations(ns,nu,cap);nr,n=S.shape;m=nr*n;grid=np.arange(m).reshape(nr,n);LAST=m+1
    es=[];ee=[]
    for dy,dx in [(0,1),(1,0),(1,1),(1,-1),(2,1),(2,-1),(1,2),(1,-2),(3,1),(3,-1),(1,3),(1,-3)]:
        end=nr-dy or nr;es.extend(grid[:end].ravel());ee.extend(np.roll(grid[dy:],-dx,axis=1).ravel())
    es+=list(grid[0])+list(grid[-1]);ee+=[m]*n+[LAST]*n
    es=np.asarray(es);ee=np.asarray(ee);fields=[]
    for t in TS:fields.append(np.vstack([f.jet(S,U,t)[...,0,:].reshape(-1,3),f.marks(t)]))
    fields=np.array(fields);select=np.unique(np.r_[m,LAST,grid[np.ix_(np.linspace(1,nr-2,14).astype(int),np.arange(0,n,4))].ravel()])
    allu=[];ords=[];cover=[];focus_upper=[];focus_lower=[];weight=np.linspace(0,1,21);grid_rad=1.52*np.max(np.diff(np.r_[-f.LC,S[:,0],f.L+f.LC]))/2+f.b*np.sqrt(1+np.pi**2)*np.pi/n+1e-6
    for t,X in zip(TS,fields):
        D=np.linalg.norm(X[es]-X[ee],axis=1)
        if D.max()>=2*.52:raise RuntimeError(('bad claimed short edge',D.max()))
        # Each edge is rigorously a true-world route upper bound modulo nodal evaluation and roundoff.
        length=2*.52*np.arcsin(D/(2*.52));G=coo_matrix((length,(es,ee)),shape=(m+2,m+2)).tocsr()
        dist=dijkstra(G,directed=False,indices=select);allu.append(dist);p=np.where(select==m)[0][0];qq=np.where(select==LAST)[0][0]
        near=np.linalg.norm(X-X[m],axis=1);far=np.linalg.norm(X-X[LAST],axis=1)
        focus_upper.append([float(np.max(w*dist[p]+(1-w)*dist[qq])+grid_rad) for w in weight])
        focus_lower.append([float(np.max(w*near+(1-w)*far)) for w in weight])
        cover.append(float(dist.min(0).max()+2*grid_rad+dist.max()))
        ords.append([float(np.max(dist[p]+dist[qq])),float(np.max(np.linalg.norm(X-X[m],axis=1)+np.linalg.norm(X-X[LAST],axis=1))),float(dist[p,LAST]),float(dist.max()),float(np.max(np.linalg.norm(X[select,None]-X[None],axis=-1)))])
    U_min=np.min(allu,axis=0);full=np.full_like(U_min,-1.);ma=np.zeros_like(U_min,dtype=int)
    for i,X in enumerate(fields):
        k=np.linalg.norm(X[select,None]-X[None],axis=-1);ma[k>full]=i;full=np.maximum(full,k)
    I=np.unravel_index(np.argmax(full-U_min),full.shape);worst=float((full-U_min)[I])
    ref='/';print('true_distance_graph',nr,n,'finite_geometry_bounds_by_time',ords,'registered_worst_chord_minus_route',worst,'sites',int(select[I[0]]),int(I[1]),'time',ma[I],flush=True)
    return dict(continuum_chart_cover_radius=grid_rad,all_source_intrinsic_diameter_upper=cover,weight=weight.tolist(),registered_focus_support_upper=focus_upper,world_focus_support_lower=focus_lower,graph_stations=m+2,selected_sources=len(select),per_time_bounds=ords,registered_worst=worst,source=int(select[I[0]]),target=int(I[1]),chord_phase=int(ma[I]),route_phase=int(np.argmin(np.array(allu)[:,I[0],I[1]])))
def normals(W):
    T=W[...,1:3,:];N=np.cross(T[...,0,:],T[...,1,:]);return N/np.linalg.norm(N,axis=-1,keepdims=True)
def geom(W):
    g=W[...,1:3,:]@W[...,1:3,:].swapaxes(-1,-2);N=normals(W);b=(N[...,None,:]*W[...,3:,:]).sum(-1)
    b=b[...,[0,1,1,2]].reshape(g.shape);Q=q.sr(g);k=np.linalg.eigvalsh(Q@b@Q);return float(np.max(abs(k)))
def main():
    out=Path('result');out.mkdir(exist_ok=True)
    print('integrated_actual_dimensions',f.D,f.b,f.H,f.L,f.LC,'pole_distance',2*f.LC+f.L-np.pi*f.b,flush=True)
    dist=diameter_audit();trials=[];best=None
    for alpha in [0.,.10,.20,.35,.50,.75,1.]:
        W,S,U=make(41,32,6,alpha);err,ids,dirs,g=q.eigrows(W);trials.append((alpha,g))
        if best is None or g['maximum_two_time_log']<best[0]:best=(g['maximum_two_time_log'],alpha,W,S,U,err,ids,dirs,g)
    peak,alpha,W,S,U,err,ids,dirs,g=best;print('material_only_gauges',trials,'chosen',alpha,flush=True)
    zone=np.arange(len(W[0]));regions=[zone[(S.ravel()<=f.L/2)],zone[(S.ravel()>f.L/2)]]
    vals,A=q.rows(W,err,ids,dirs,regions);nc=len(cp(0)[0]);n=A.shape[1];ng=len(TS)
    groups=np.zeros((ng,n))
    for i in range(ng):groups[i,i*3*nc:(i+1)*3*nc]=1
    B=vstack([csr_matrix(np.c_[A,-np.ones(len(vals)),-A]),csr_matrix(np.c_[groups,np.zeros(ng),groups])])
    result=linprog(np.r_[.02*A.mean(0),1.,-.02*A.mean(0)],A_ub=B,b_ub=np.r_[-vals,np.full(ng,BUD)],bounds=[(0,None)]*n+[(None,None)]+[(0,None)]*n,method='highs')
    if not result.success:raise RuntimeError(result.message)
    co=(result.x[:n]-result.x[n+1:]).reshape(ng,nc,3);scans=[]
    for h in [0.,1.,.5,.25,.125]:
        _,_,_,v=q.eigrows(q.displaced(W,h*co));scans.append((h,v))
    scale=min(scans,key=lambda x:(round(x[1]['maximum_two_time_log'],11),x[1]['mean_two_time_log']))[0];co*=scale
    V,s,u=make(87,60,11,alpha);_,_,_,gb=q.eigrows(V);Y=q.displaced(V,co);_,_,_,ga=q.eigrows(Y);curv=geom(Y)
    print('full_material_and_true_ambient_step',result.fun,scale,'budget',np.abs(co).sum((1,2)).max(),'held',gb,ga,'curvature',curv,flush=True)
    report=dict(distance=dist,gauge_trials=trials,chosen_gauge=alpha,world_trials=scans,accepted=scale,held_before=gb,held_after=ga,curvature=curv)
    (out/'whole-physical-and-distance-results.json').write_text(json.dumps(report,indent=1))
    np.savez_compressed(out/'common-material-full-physical-jets-and-actual-world-coefficients.npz',W=Y,s=s,u=u,coef=co,phases=TS,marks=np.array([f.marks(t) for t in TS]))
if __name__=='__main__':main()
