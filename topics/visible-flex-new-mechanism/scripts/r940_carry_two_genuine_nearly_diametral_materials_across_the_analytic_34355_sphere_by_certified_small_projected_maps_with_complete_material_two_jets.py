"""A geometry-preserving initializer with two nearly diametral materials and no anchored donor."""
import hashlib
import io
import json
import time
from pathlib import Path
import zipfile
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree,ConvexHull,distance
from entropy_field import EntropyWells,reference_six
from original_projection import TrueNearestProjection
from stable_graph import one,signed_sharp
from ambient_basis import farthest_indices
from seed import shape,diag

R=.43570

class Stable(EntropyWells):
    def __init__(self,A):
        super().__init__(A,.5,.5,2**-27)
        self.folder=Path('result/sharp-addresses');self.folder.mkdir(parents=True,exist_ok=True)
        with (self.folder/'sites').open('w') as f:
            f.write(f'{len(A)} .5 .5\n');np.savetxt(f,A,fmt='%.17g')
    def evaluate(self,X,warm=None,**kw):
        X=np.array(X)
        if len(X)<12 and warm is not None:
            anchors=2*X-warm
        else:
            raw=signed_sharp(X,self.folder)
            anchors=X+.5*raw[:,1:4]
        q=[one(x,self.A,self.tree,self.epsilon,y,np.zeros(3)) for x,y in zip(X,anchors)]
        q=list(zip(*q))
        if max(q[5])>3e-8:raise ArithmeticError(('centered mean',max(q[5])))
        return dict(value=np.array(q[0]),gradient=np.array(q[1]),hessian=np.array(q[2]),mean=np.array(q[3]),
                    mean_residual=np.array(q[5]),status=['converged']*len(X))
    def thirds(self,X,M):
        y=2*X-M
        out=np.empty((len(X),3,3,3))
        todo=np.arange(len(X))
        k=24
        while len(todo):
            d,ids=self.tree.query(y[todo],k=min(k+1,len(self.A)))
            ok=(.5*(d[:,-1]**2-d[:,0]**2)/self.epsilon>55) | (k+1>=len(self.A))
            indices=todo[ok]
            if len(indices):
                sites=self.A[ids[ok,:k]]
                first=sites[:,:1]
                offs=sites-first
                scores=-.5*np.sum(offs*(offs+2*(first-y[indices,None])),axis=2)/self.epsilon
                scores-=scores.max(axis=1,keepdims=True)
                w=np.exp(scores);w/=w.sum(axis=1,keepdims=True)
                mid=np.einsum('nk,nkd->nd',w,offs)
                dc=offs-mid[:,None]
                cov=np.einsum('nk,nki,nkj->nij',w,dc,dc)
                L=np.linalg.inv(np.eye(3)[None]+cov/self.epsilon)
                v=dc@L
                out[indices]=-8/self.epsilon**2*np.einsum('nk,nki,nkj,nkl->nijl',w,v,v,v,optimize=True)
            todo=todo[~ok];k=min(len(self.A),k*2)
        return out


def project_six(E,P,W,oldX,warm):
    Y,q,_,info=P(W[:,0],start=oldX,warm_mean=warm,differential=False)
    g=q['gradient'];H=q['hessian']
    lam=np.einsum('ni,ni->n',W[:,0]-Y,g)/np.sum(g**2,axis=1)
    K=P.kkt(q,lam)
    arr=np.zeros((len(W),4,2));arr[:,:3]=W[:,1:3].transpose(0,2,1)
    D=np.linalg.solve(K,arr)
    T=D[:,:3].transpose(0,2,1);dl=D[:,3]
    C=E.thirds(Y,q['mean']);rhs=np.zeros((len(W),4,3))
    for slot,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        ha=np.einsum('nij,nj->ni',H,T[:,a]);hb=np.einsum('nij,nj->ni',H,T[:,b])
        cc=np.einsum('nijk,nj,nk->ni',C,T[:,a],T[:,b])
        rhs[:,:3,slot]=W[:,3+slot]-dl[:,a,None]*hb-dl[:,b,None]*ha-lam[:,None]*cc
        rhs[:,3,slot]=-np.einsum('ni,ni->n',T[:,b],ha)
    DD=np.linalg.solve(K,rhs)[:,:3].transpose(0,2,1)
    return np.concatenate([Y[:,None],T,DD],axis=1),q,info


def read():
    raw=Path('analytic.zip').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='fb795fffb93d99c1a5b3d63129dc4a68a833b3b1ade4eacbba8a37eb637063fa'
    arc=zipfile.ZipFile(io.BytesIO(raw))
    return np.load(io.BytesIO(arc.read(next(n for n in arc.namelist() if n.endswith('unconstrained-seven-time-world-field.npz')))))


def poles(D,E):
    A=D['centers'];h=ConvexHull(A).vertices;ds=distance.cdist(A[h],A[h])
    ia,ib=np.unravel_index(ds.argmax(),ds.shape)
    sites=h[[ia,ib]];edge=A[sites[1]]-A[sites[0]];length=np.linalg.norm(edge)
    e=edge/length;N=np.stack([-e,e])
    raw=A[sites]+.5*N
    X=raw.copy()
    for it in range(3):
        q=E.evaluate(X,A[sites]);X-=q['value'][:,None]*N/np.sum(q['gradient']*N,axis=1)[:,None]
    q=E.evaluate(X,A[sites]);W,NN=reference_six(X,q['gradient'],q['hessian'])
    return sites,raw,W,q['mean']


def line(P,pred,source,end):
    seq=[int(end)]
    while seq[-1]!=source:
        j=int(pred[seq[-1]])
        if j<0:raise ValueError('disconnected material guide')
        seq.append(j)
    pts=P[seq[::-1]]
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    t,distinct=np.unique(t,return_index=True)
    return t/t[-1],pts[distinct]


def choose_guides(X,ms,limit):
    tree=cKDTree(X);ds,js=tree.query(X,k=22)
    rr=np.broadcast_to(np.arange(len(X))[:,None],ds.shape)
    ok=(ds>.000001)&(ds<.36)
    cost=2*R*np.arcsin(ds[ok]/(2*R))
    graph=coo_matrix((cost,(rr[ok],js[ok])),shape=(len(X),len(X))).tocsr()
    graph=graph.maximum(graph.T)
    dist,pre=dijkstra(graph,indices=ms,return_predecessors=True)
    best=None
    for i in range(len(X)):
        if not (.25<dist[0,i]<3.1):continue
        ids=np.array(tree.query_ball_point(X[i],limit-.016),int)
        if not len(ids):continue
        d=np.linalg.norm(X[ids]-X[i],axis=1)
        good=(d>limit-.16)&(dist[1,ids]<3.1)&(dist[1,ids]>.25)
        if not np.any(good):continue
        ids=ids[good];d=d[good]
        score=np.maximum(dist[0,i],dist[1,ids])+.25*(dist[0,i]+dist[1,ids])+.25*abs(dist[0,i]-dist[1,ids])+.3*(limit-d)
        j=int(np.argmin(score));record=(float(score[j]),int(i),int(ids[j]))
        if best is None or record<best:best=record
    if best is None:raise ArithmeticError('no two true world targets in coarse gate')
    guides=[line(X,p,src,tgt) for p,src,tgt in zip(pre,ms,best[1:])]
    return best,guides


def skew(w):
    x,y,z=w
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])


def coefficients(x,y,sigma,eta):
    center=x.mean(axis=0);edge=x[1]-x[0];nrm=np.linalg.norm(edge);v=y-x
    translation=eta*v.mean(axis=0)
    O=eta*skew(np.cross(edge,v[1]-v[0])/nrm**2)
    rem=v-translation-(x-center)@O.T
    matrix=np.exp(-distance.cdist(x,x,'sqeuclidean')/(2*sigma**2))
    C=np.linalg.solve(matrix,rem)
    return dict(center=center,O=O,translation=translation,anchors=x.copy(),coeff=C,sigma=sigma)


def world(W,p,frac=1.):
    C=p['coeff'];X=W[:,0];s=p['sigma']
    D=X[:,None]-p['anchors'][None];g=np.exp(-np.sum(D**2,axis=2)/(2*s**2))
    shift=p['translation']+(X-p['center'])@p['O'].T+g@C
    dg=-g[:,:,None]*D/s**2
    Hd=g[:,:,None,None]*(D[:,:,:,None]*D[:,:,None,:]/s**4-np.eye(3)[None,None]/s**2)
    J=p['O'][None]+np.einsum('ak,nai->nki',C,dg)
    H=np.einsum('ak,naij->nkij',C,Hd)
    Y=W.copy();Y[:,0]+=frac*shift
    Y[:,1:]+=frac*np.einsum('nij,nkj->nki',J,W[:,1:])
    for m,(a,b) in enumerate(((1,1),(1,2),(2,2))):
        Y[:,m+3]+=frac*np.einsum('nijk,nj,nk->ni',H,W[:,a],W[:,b])
    return Y,shift,J


def guide_sequence(P,E,X,guides,n):
    t=np.linspace(0,1,n+1)
    raw=np.stack([np.stack([np.interp(t,u,points[:,j]) for j in range(3)],axis=1) for u,points in guides],axis=1)
    flat=raw.reshape(-1,3)
    # Every raw target lies on an actual sampled chord shorter than .36, inside the proved tube.
    Y,q,_,report=P(flat,differential=False)
    return Y.reshape(n+1,2,3),report


def motion(W,N,paths):
    controls=[];gates=[]
    farea=np.ones(len(W))
    b=np.einsum('ni,nki->nk',N,W[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    for j,(x,y) in enumerate(zip(paths[:-1],paths[1:])):
        best=None
        for s in (.72,1.00,1.42,1.88):
            for eta in (0.,.55,1.):
                p=coefficients(x,y,s,eta)
                sumC=np.linalg.norm(p['coeff'],axis=1).sum()
                d=np.linalg.norm(p['translation'])+4.346153*np.linalg.norm(p['O'],ord=2)+sumC
                lip=np.linalg.norm(p['O'],ord=2)+np.exp(-.5)*sumC/s
                if d>=.205:continue
                inv=np.sqrt(1-(2*d/R)**2)-lip
                if inv<.20:continue
                _,v,J=world(W,p)
                tangent=W[:,1:3]
                mat=tangent@J@tangent.transpose(0,2,1)
                strain=mat+mat.transpose(0,2,1)+2*np.sum(v*N,axis=1)[:,None,None]*b
                ss=np.sum(strain*strain,axis=(1,2))
                loss=np.mean(ss)+.035*np.max(ss)+.01*np.mean(np.sum(v*v,axis=1))
                if best is None or loss<best[0]:best=(loss,p,(float(d),float(lip),float(inv)))
        if best is None:return None,None
        controls.append(best[1]);gates.append(best[2])
    return controls,np.array(gates)


def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    D=read();E=Stable(D['centers']);P=TrueNearestProjection(E,R,tolerance=3e-10,max_iterations=15)
    site,raw,wpol,mpol=poles(D,E)
    Wfull=np.concatenate([D['all_reference_six'],wpol]);mfull=np.concatenate([D['reference_mean'],mpol])
    ms=[len(Wfull)-2,len(Wfull)-1]
    L=np.linalg.norm(wpol[1,0]-wpol[0,0]);limit=L-.6*4.346153
    best,guide=choose_guides(Wfull[:,0],ms,limit)
    test=farthest_indices(Wfull[:,0],220);sample=Wfull[test]
    sampleN=np.cross(sample[:,1],sample[:,2])
    for steps in (18,30,48,72,108):
        path,rr=guide_sequence(P,E,Wfull[:,0],guide,steps)
        controls,gates=motion(sample,sampleN,path)
        if controls is not None:break
    if controls is None:raise ArithmeticError('no small globally regular transport')
    hids=farthest_indices(Wfull[:,0],1050)
    ids=np.unique(np.r_[hids,ms])
    W=Wfull[ids].copy();war=mfull[ids].copy();lm=[np.flatnonzero(ids==i)[0] for i in ms]
    snapshots=[W.copy()];reports=[];savedphi=[0.]
    ctrl={k:np.stack([z[k] for z in controls]) for k in controls[0]}
    np.savez_compressed(out/'actual-diametral-normal-graph-labels-and-all-projected-map-controls.npz',reference_six=Wfull,reference_mean=mfull,
        centers=D['centers'],sharp_poles=raw,sharp_site_ids=site,marks=ms,ids=ids,path=path,smallness=gates,**ctrl)
    for j,p in enumerate(controls):
        Y,_,_=world(W,p);W,ans,rp=project_six(E,P,Y,W[:,0],war);war=ans['mean']
        # Contracting with the actual image normal discards parameter-dependent tangential accelerations.
        nr=ans['gradient']/np.linalg.norm(ans['gradient'],axis=1)[:,None]
        G,N,shape_k=shape(W);err=np.max(np.linalg.norm(N-nr,axis=1))
        b=np.einsum('nai,nij,nbj->nab',W[:,1:3],ans['hessian'],W[:,1:3])/np.linalg.norm(ans['gradient'],axis=1)[:,None,None]
        c=-np.einsum('ni,nki->nk',nr,W[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
        reports.append(dict(kkt=rp['maximum_normal_equation'],entropy=rp['maximum_mean_residual'],
                 realized_marker_error=float(np.linalg.norm(W[lm,0]-path[j+1],axis=1).max()),
                 normal=err,second_form_error=float(np.max(abs(b-c))),kappa=float(np.max(abs(shape_k))),
                 max_gram=float(np.max(abs(np.linalg.eigvalsh(G)-1)))))
        if (j+1)%(steps//6)==0:
            snapshots.append(W.copy());savedphi.append((j+1)/steps)
            print('WHOLE_THICK_PROJECTED_MATERIAL_STEP',j+1,reports[-1],flush=True)
    V=np.array(snapshots);chord=np.linalg.norm(V[:,lm[0],0]-V[:,lm[1],0],axis=1)
    assert len(V)==7 and (chord[0]-chord[-1])/2>.3*4.346153
    np.savez_compressed(out/'true-canonical-sphere-first-and-second-material-jets-through-seven-diametral-pair-positions.npz',
      W=V,source_ids=ids,all_source_six=Wfull,all_source_mean=mfull,mark_indices=lm,times=.30*np.array(savedphi),pair_chord=chord)
    summary=dict(runtime=time.monotonic()-tic,actual_stations=len(ids),site_ids=site.tolist(),initial_chord=L,required_endpoint_limit=limit,
        selected_endpoint_indices=list(best[1:]),steps=steps,largest_displacement_bound=float(gates[:,0].max()),
        largest_derivative_bound=float(gates[:,1].max()),least_projection_transversality=float(gates[:,2].min()),
        intrinsic_material_map_isotopy='nearest projections of spatial maps with proven small displacement and derivative on the complete source; final image is identical',
        realized_chord=chord.tolist(),macro=float((chord[0]-chord[-1])/2),max_normal_check=max(z['normal'] for z in reports),
        max_shape_contraction=max(z['second_form_error'] for z in reports),max_mark=max(z['realized_marker_error'] for z in reports),
        max_kappa=max(z['kappa'] for z in reports),max_gram=max(z['max_gram'] for z in reports),reports=reports)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('ACTUAL_NEAR_DIAMETRAL_TWO_JET_ISOTOPY',json.dumps({k:v for k,v in summary.items() if k!='reports'}),flush=True)


if __name__=='__main__':
    main()
