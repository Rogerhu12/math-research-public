"""Independently move the three actual interior material charts on fixed physical caps."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r940_change_three_complete_physical_caps_on_every_exact_three_way_material_cell_with_six_harmonic_loads_and_an_exact_initial_diameter_cone as q
cap=q.cap
def region(T,U,k):
    r=T[2*k:]-k
    signs=np.array([cap.p.orient(*[tuple(map(int,a)) for a in U[t]]) for t in r],dtype=object)
    sg=1 if signs[0]>0 else -1
    if any(sg*v<=0 for v in signs):return None
    return (None,r,U,sg)
def rebuild(T,U,k):
    regions=[region(t,u,k) for t,u in zip(T,U)]
    if any(r is None for r in regions):return None,None
    same=np.column_stack((np.arange(2*k),np.arange(2*k)))
    pairs=[np.vstack((same,cap.overlaps(regions[i],regions[j])+2*k)) for i,j in [(0,1),(0,2),(2,1)]]
    tri=q.triple(T,k,U,pairs[1],pairs[0],pairs[2]);return pairs,tri
def grads(T,U,base,k,scale):
    return [np.concatenate((init[:2*k],cap.planar_grad(u/scale,t[2*k:]-k))) for t,u,init in zip(T,U,base)]
def project(X,T,G,U,PP,k):
    sizes=[len(u) for u in U];off=np.r_[0,np.cumsum(sizes)];nv=2*off[-1]
    free=np.concatenate([np.repeat(np.arange(n)>=k,2) for n in sizes]);data=[];bounds=[]
    def node_op(st,t,val):
        rows=np.broadcast_to(np.arange(len(t))[:,None,None],val.shape).ravel()
        cols=2*(off[st]+t[:,:,None])+np.arange(2)
        return sparse.coo_matrix((val.ravel(),(rows,cols.ravel())),shape=(len(t),nv)).tocsr()[:,free]
    def eq(matrix,rhs,epi):
        data.append(sparse.hstack((matrix,sparse.csr_matrix(np.full((len(rhs),1),epi))),format='csr'));bounds.append(rhs)
    vcount=int(free.sum())
    for j,(t,gr) in enumerate(zip(T,G)):
        tt=t[2*k:]-k;weight=gr[2*k:];N=len(tt)
        for p in range(2):
            for a in range(2):
                vv=np.zeros((N,3,2));vv[:,:,p]=weight[:,:,a];M=node_op(j,tt,vv)
                eq(M,np.full(N,.23),0);eq(-M,np.full(N,.23),0)
    FR=[cap.p.frames(x,t,g) for x,t,g in zip(X,T,G)]
    pk=[]
    for (i,j),pairs in zip([(0,1),(0,2),(2,1)],PP):
        pairs=pairs[pairs[:,0]>=2*k];a,b=pairs.T
        Gi=cap.p.fundamental(FR[i][a]);Gj=cap.p.fundamental(FR[j][b]);L=np.linalg.cholesky((Gi+Gj)/2)
        FF=[np.linalg.solve(L,f) for f in (FR[i][a],FR[j][b])]
        u,V=np.linalg.eigh((cap.p.fundamental(FF[1])-cap.p.fundamental(FF[0]))/2)
        v=np.linalg.solve(np.swapaxes(L,1,2),V)
        for m in range(2):
            w=v[:,:,m];t=u[:,m]
            v0=np.einsum('fij,fj->fi',Gi,w)
            z0=np.einsum('fji,fi->fj',G[i][a],w)
            v1=np.einsum('fij,fj->fi',Gj,w)
            z1=np.einsum('fji,fi->fj',G[j][b],w)
            J=node_op(i,T[i][a]-k,(1+t)[:,None,None]*z0[:,:,None]*v0[:,None,:])-node_op(j,T[j][b]-k,(1-t)[:,None,None]*z1[:,:,None]*v1[:,None,:])
            pk.append(np.max(abs(t)));eq(J,-t,-1);eq(-J,t,-1)
    A=sparse.vstack(data,format='csr');B=np.concatenate(bounds);c=np.r_[np.zeros(vcount),1.]
    ans=linprog(c,A_ub=A,b_ub=B,bounds=[(-.022,.022)]*vcount+[(0,None)],method='highs-ipm',options={'time_limit':105.,'ipm_optimality_tolerance':2e-8})
    if ans.x is None:return None,dict(status=str(ans.message),rows=A.shape[0],unknowns=vcount)
    co=np.zeros(nv);co[free]=ans.x[:-1];co=co.reshape(-1,2);inc=[co[off[j]:off[j+1]] for j in range(3)]
    return inc,dict(status=str(ans.message),predicted=float(ans.fun),frozen_pair_peak=float(max(pk)),rows=A.shape[0],unknowns=vcount,inequality_violation=float(np.max(A@ans.x-B)))
def main(src,out):
    tic=time.perf_counter();z=[np.load(src/f'joint-real-three-cap-{j}.npz') for j in range(3)];X=[v['world'] for v in z];T=[v['faces'] for v in z];k=len(z[0]['l'])
    scale=max(10**14,max(int(v['scale']) for v in z))
    U=[v['parameter_after_collar']*(scale//int(v['scale'])) for v in z];base=[v['gradient'] for v in z];G=grads(T,U,base,k,scale)
    old=np.load(src/'every-positive-area-three-body-material-cell.npz');P=[old[a] for a in ('initial_middle','initial_terminal','terminal_middle')];tri=old['triple'];entry=q.three_obs(X,T,G,tri);orig=entry
    logs=[]
    for s in range(4):
        d,rep=project(X,T,G,U,P,k);trials=[];accepted=False
        if d is not None:
            for a in (1.,.5,.25,.125,.0625,.03125):
                Y=[u+np.rint(a*scale*e).astype('int64') for u,e in zip(U,d)]
                assert all(np.array_equal(u[:k],y[:k]) for u,y in zip(U,Y))
                p,ts=rebuild(T,Y,k)
                if p is None:trials.append(dict(alpha=a,orientation=False));continue
                g=grads(T,Y,base,k,scale);obs=q.three_obs(X,T,g,ts);trials.append(dict(alpha=a,common=obs,cells=len(ts)))
                if obs['upper']<entry['upper']-1e-6 and obs['p95_upper']<=entry['p95_upper']+.004:
                    U=Y;G=g;P=p;tri=ts;entry=obs;accepted=True;break
        logs.append(dict(model=rep,trials=trials,accepted=accepted))
        if not accepted:break
    for j,v in enumerate(z):
        fields={a:v[a] for a in v.files}
        fields.update(gradient=G[j],parameter_after_collar=U[j],scale=scale)
        np.savez_compressed(out/f'full-cap-with-accepted-material-{j}.npz',**fields)
    np.savez_compressed(out/'new-full-three-way-material-overlay.npz',triple=tri,initial_middle=P[0],initial_terminal=P[1],terminal_middle=P[2])
    rec=dict(start=orig,final=entry,cells=len(tri),accepted=sum(v['accepted'] for v in logs),seconds=time.perf_counter()-tic,physical_points_moved=0,energy_systems_resolved=0)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');(out/'all-chart-trials.json').write_text(json.dumps(logs)+'\n');print('THREE_ACTUAL_CHARTS',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
