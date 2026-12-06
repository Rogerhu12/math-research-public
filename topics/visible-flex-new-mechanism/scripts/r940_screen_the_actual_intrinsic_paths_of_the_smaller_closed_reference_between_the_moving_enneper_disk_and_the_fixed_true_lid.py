"""True initial-node BLW graph, compared to all moving hard material chords and endpoint tangent losses."""
from pathlib import Path
import json, sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from small_model import configuration,model
from sewn_native import base

def cap(p,u,t,H):
    z=p*np.exp(1j*(u+t))
    h=(z-np.conjugate(z)**3/3)*np.exp(-1j*t)
    n=-2*np.conjugate(z)*np.exp(-1j*t)/(1+p*p)
    return np.column_stack((h.real,h.imag,H+(z*z).real)),np.column_stack((n.real,n.imag,(1-p*p)/(1+p*p)))

def vertices(w,n):
    c=w.c;u=2*np.pi*(np.arange(n)+.071)/n
    positions=[];labels=[];hard=[];normals=[]
    def put(P,meta,category=0,N=None):
        positions.append(P);labels.append(meta);hard.extend([category]*len(meta))
        normals.append(np.zeros_like(P) if N is None else N)
    for p in c['rho']*np.linspace(0,1,17):
        U=u if p else u[:1]*0;P=np.full_like(U,p)
        X,N=cap(P,U,0,c['height']);put(X,np.column_stack((0*P,P,U)),1,N)
    for i in range(1,6):
        v=np.unique(np.r_[np.linspace(0,1,21),.001,.011,.033,.971,.987])
        for j in v:
            xx=np.full(n,j*w.W[i])
            Z=w.raw(i,xx,u)
            put(Z[:,0],np.column_stack((np.full(n,i),xx,u)))
    # Only the fixed flat opening and the true two circular arcs of the smoothed capsule are used.
    # On |c sin theta|>smoothing the support point equals ell*n (+ (0,c) on the positive half).
    cc=c['eccentricity'];ell=c['top_radius'];g=c['g']
    outer=u[abs(cc*np.sin(u))>c['smoothing']]
    A=np.column_stack((np.cos(outer),np.sin(outer)))
    shift=np.column_stack((0*outer,cc*(np.sin(outer)>0)))
    B=np.column_stack((np.cos(u),np.sin(u)))
    for frac in np.linspace(0,1,3):
        rho=c['hole']+frac*(ell-c['hole']);X=np.column_stack((rho*B,0*u))
        N=np.zeros_like(X);N[:,2]=1
        put(X,np.column_stack((np.full(n,6),np.full(n,rho),u)),2,N)
    for s in np.linspace(0,w.end,15):
        ww,dd,angle,_,_=base.quarter(np.array([s]),c['roll'],c['ramp'])
        for lower in (False,True):
            z=(-2*g-c['cylinder']+dd[0]) if lower else -dd[0]
            normal=np.column_stack((np.sin(angle[0])*A, np.full(len(A),(-1 if lower else 1)*np.cos(angle[0]))))
            X=np.column_stack(((ell+ww[0])*A+shift,np.full(len(A),z)))
            put(X,np.column_stack((np.full(len(A),8 if lower else 7),np.full(len(A),s),outer)),2,normal)
    for rho in np.linspace(0,ell,15):
        U=u if rho else u[:1]*0
        X=np.column_stack((rho*np.cos(U),rho*np.sin(U),np.full_like(U,-2*g-c['cylinder'])))
        N=np.zeros_like(X);N[:,2]=-1
        put(X,np.column_stack((np.full(len(U),9),np.full(len(U),rho),U)),2,N)
    return np.concatenate(positions),np.concatenate(labels),np.asarray(hard),np.concatenate(normals)

def graph(P,m):
    tree=cKDTree(P);ids=np.arange(len(P));rows=[];cols=[];n=len(ids)
    for stride,knn in ((1,35),(3,42),(7,52),(13,65)):
        sub=ids[::stride];_,nei=cKDTree(P[sub]).query(P,k=min(len(sub),knn))
        dst=sub[nei].ravel();src=np.repeat(ids,nei.shape[1])
        good=(dst!=src)&(np.linalg.norm(P[dst]-P[src],axis=1)<.48)
        rows.append(np.minimum(src[good],dst[good]));cols.append(np.maximum(src[good],dst[good]))
    code=np.unique(np.concatenate(rows)*n+np.concatenate(cols))
    i,j=code//n,code%n
    chord=np.linalg.norm(P[i]-P[j],axis=1)
    price=2*m*np.arcsin((chord+1e-9)/(2*m))+1e-9
    return coo_matrix((np.r_[price,price],(np.r_[i,j],np.r_[j,i])),shape=(n,n)).tocsr()

def evaluate(c,n,out):
    w=model(c);c=w.c;P,meta,kind,N=vertices(w,n)
    G=graph(P,.4698)
    sel=np.where((kind==1)&(np.isclose(meta[:,1],c['rho']*np.round(meta[:,1]/c['rho']*4)/4)))[0]
    lids=np.where(kind==2)[0];others=np.r_[sel,lids]
    # Every queried point belongs to the same true closed reference; its ambient separation lower bounds D0.
    loD=max(float(np.linalg.norm(P[others]-P[i],axis=1).max()) for i in sel[::2])
    rf=.1*(loD-1e-6)
    costs=dijkstra(G,indices=sel)[:,others]
    if not np.isfinite(costs).all():raise ValueError('disconnected hard labels')
    k=np.sqrt(1.000001/.999999)
    upper=k*costs
    distinct=costs>.08
    records=[];best=None;best_value=-np.inf
    for t in np.linspace(0,np.pi/2,25):
        Q,M=cap(meta[sel,1],meta[sel,2],t,c['height'])
        T=np.vstack((Q,P[lids]));N2=np.vstack((M,N[lids]))
        active=None
        for first in range(0,len(sel),16):
            sl=slice(first,min(len(sel),first+16))
            delta=T[None,:,:]-Q[sl,None,:];dist=np.linalg.norm(delta,axis=2)
            direction=delta/np.maximum(dist[:,:,None],1e-30)
            u0=upper[sl]
            def loss(v):
                ang=np.arcsin(np.minimum(1.,abs(v)));q=np.minimum(ang,u0/(2*rf))
                return rf*(q-np.sin(ang)+np.sin(ang-q))
            fine=dist-u0+loss(np.einsum('ijd,id->ij',direction,M[sl]))+loss(np.einsum('ijd,jd->ij',direction,N2))
            fine[~distinct[sl]]=-np.inf
            # Save cross-piece and upper/upper independently. The 0-distance identity would hide a negative margin.
            for cat,ids in [('cap-lid',np.arange(len(sel),len(others))),('cap-cap',np.arange(len(sel)))]:
                i0,j0=np.unravel_index(np.argmax(fine[:,ids]),(fine.shape[0],len(ids)))
                i=i0+first;j=ids[j0]
                record=dict(category=cat,t=float(t),value=float(fine[i0,j]),chord=float(dist[i0,j]),
                            path=float(costs[i,j]),terminal_radius=rf,initial=int(sel[i]),target=int(others[j]))
                if active is None:active={}
                if cat not in active or record['value']>active[cat]['value']:active[cat]=record
        records.extend(active.values())
        cross=active['cap-lid']
        if cross['value']>best_value:
            best=cross;best_value=cross['value']
    pathdist,prev=dijkstra(G,indices=best['initial'],return_predecessors=True)
    chain=[best['target']]
    while chain[-1]!=best['initial']:
        chain.append(int(prev[chain[-1]]))
        if chain[-1]<0 or len(chain)>len(P):raise ValueError('invalid path')
    chain=chain[::-1]
    longest=max(records,key=lambda r:r['value'])
    print('TRUE_SMALLER_HARD_PATHS',json.dumps(dict(n=n,vertices=len(P),arcs=G.nnz,source=len(sel),targets=len(others),
            Dlower=loD,cross=best,overall=longest,chain_edges=len(chain)-1,
            last_cross=[r for r in records if r['t']==np.pi/2 and r['category']=='cap-lid'][0])),flush=True)
    np.savez_compressed(out/f'smaller-actual-paths-{n}.npz',positions=P,labels=meta,hard=kind,normal=N,
                       selected=sel,targets=others,true_upper=costs,optimal_chain=chain)
    (out/f'protected-hard-chord-screen-{n}.json').write_text(json.dumps(dict(diameter_lower_sample=loD,rows=records,
            cross=best,chain=chain,labels=meta[chain].tolist(),initial_xyz=P[chain].tolist()),indent=2,allow_nan=False))

def main(parent,small,out):
    c=configuration(json.loads(parent.read_text()),json.loads(small.read_text()))
    out.mkdir(exist_ok=True,parents=True)
    for n in (48,96):
        evaluate(c,n,out)
if __name__=='__main__':main(*map(Path,sys.argv[1:4]))
