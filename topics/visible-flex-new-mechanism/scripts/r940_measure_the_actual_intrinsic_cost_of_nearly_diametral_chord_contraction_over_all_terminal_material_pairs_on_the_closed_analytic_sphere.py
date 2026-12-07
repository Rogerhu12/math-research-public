"""All-pairs intrinsic upper paths on one sampled complete analytic sphere and its actual physical deformations."""
import hashlib,heapq,io,json,time,zipfile
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from floating import Model,read as read_maps

RAD=.43570
CUTS=np.array([1.70,1.7375,1.76,1.80,1.85,1.90,1.95,2.00,2.10,2.20,2.30,2.45,2.60])

def model():
    D,ctrl=read_maps()
    raw=Path('moving.zip').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='f737d396863905c0343b771ed057a0efe5f7f875c860b7670e5a3619833ad557'
    z=zipfile.ZipFile(io.BytesIO(raw))
    C=np.load(io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith('34355-world-fields-and-diameter-pair.npz')))))
    return Model(D,ctrl),C['coefficients'],ctrl

def radial(d,r):
    t=np.maximum(1.-(d/r)**2,1e-10)
    return np.exp(-1/t)

def edge_lip(mid,rad,centers,co,r,bg):
    # Bound DB throughout the Euclidean ball containing an actual minimum source geodesic.
    a=co[4:-1];c0=co[-1];M=np.eye(3)+co[1:4].T/2
    result=[]
    for j in range(0,len(mid),320):
        m=mid[j:j+320];rr=rad[j:j+320,None]
        dis=np.linalg.norm(m[:,None]-centers,axis=2)
        lo=np.maximum(0.,dis-rr);hi=dis+rr
        f0=radial(dis,r);flo=radial(hi,r);fhi=radial(lo,r)
        w0=(f0@a+bg*c0)/(bg+f0.sum(axis=1))[:,None]
        delta=a[None]-w0[:,None]
        fw=(fhi-flo)/2;fc=(fhi+flo)/2
        zl=bg+flo.sum(axis=1)
        num=np.einsum('nk,nki->ni',fc,delta)+bg*(c0-w0)
        spread=(np.linalg.norm(num,axis=1)+np.sum(fw*np.linalg.norm(delta,axis=2),axis=1))/zl
        vl=1/np.maximum(1-(lo/r)**2,1.e-10)
        vh=1/np.maximum(1-(hi/r)**2,1.e-10)
        v=np.maximum(vl,np.minimum(vh,2.))
        df=2*np.minimum(hi,r)/r**2*np.exp(-v)*v**2
        grad=np.sum(df*(np.linalg.norm(delta,axis=2)+spread[:,None]),axis=1)/zl
        result.append(np.linalg.norm(M,ord=2)+grad)
    return np.concatenate(result)

def main():
    m,C,ctrl=model();X=m.ref[:,0];tic=time.monotonic()
    tree=cKDTree(X);pairs=tree.query_pairs(.34,output_type='ndarray')
    i,k=pairs.T;ch=np.linalg.norm(X[i]-X[k],axis=1)
    U=2*RAD*np.arcsin(np.clip((ch+2e-9)/(2*RAD),0,1))+2e-9
    mid=(X[i]+X[k])/2
    cases=[];field={}
    for scale in (0.,.70,1.):
        W=m.geo(scale*C.ravel(),np.array([0.,1.]));P0=W[0,:,0];Y=W[1,:,0]
        M0=ctrl['marks']
        l0=float(np.linalg.norm(P0[M0[0]]-P0[M0[1]]));target=l0-.6*4.346153
        co=scale*sum(C[j]*v for j,v in enumerate(m.tm[-1]))
        lip=np.ones_like(U) if scale==0. else edge_lip(mid,U/2+1e-9,m.centers,co,1.35,.003)
        costs=(lip+1e-9)*U
        graph=coo_matrix((np.r_[costs,costs],(np.r_[i,k],np.r_[k,i])),shape=(len(X),len(X))).tocsr()
        cuts=np.r_[target,CUTS]
        rec=np.zeros(len(cuts));best=np.zeros((len(cuts),2),int)
        count=np.zeros(len(cuts),np.int64);can=np.zeros(len(cuts),np.int64)
        table=[]
        for st in range(0,len(X),48):
            ids=np.arange(st,min(len(X),st+48))
            d=dijkstra(graph,directed=False,indices=ids)
            chord=np.linalg.norm(Y[ids,None]-Y[None],axis=-1)
            mask=ids[:,None]<np.arange(len(X))[None]
            for b,c in enumerate(cuts):
                near=(chord<=c)&mask
                count[b]+=near.sum();can[b]+=np.sum(near&(d>=l0))
                temp=np.where(near,d,-1.)
                ix=np.unravel_index(temp.argmax(),temp.shape);value=temp[ix]
                if value>rec[b]:
                    rec[b]=value;best[b]=[ids[ix[0]],ix[1]]
        trees=[]
        for b,p in enumerate(best):
            dist,prev=dijkstra(graph,directed=False,indices=int(p[0]),return_predecessors=True)
            chain=[int(p[1])]
            while chain[-1]!=p[0]:
                chain.append(int(prev[chain[-1]]))
                if chain[-1]<0:raise ValueError('unreachable graph labels')
            trees.append(chain[::-1])
        src,tar=ctrl['path'][0],ctrl['path'][-1];nj=tree.query(tar)[1]
        dd=dijkstra(graph,directed=False,indices=int(nj[0]),return_predecessors=False)
        dist_old=float(dd[nj[1]])
        tag=str(scale);field['edge_lengths_'+tag]=costs;field['edge_lipschitz_'+tag]=lip
        data=dict(scale=scale,initial_chord=l0,necessary_terminal_cap=target,cutoff=cuts.tolist(),
           allpair_upper=rec.tolist(),worst_ids=best.tolist(),worst_paths=trees,npairs=count.tolist(),
           candidates_with_upper_at_least_initial=can.tolist(),maximum_edge_Lipschitz=float(lip.max()),
           original_guide_endpoint_nearest_ids=nj.tolist(),original_guide_endpoint_upper=dist_old)
        cases.append(data);print('WHOLE_REGISTERED_PAIR_WINDOWS',json.dumps({k:v for k,v in data.items() if k!='worst_paths'}),flush=True)
    base=dict(runtime=time.monotonic()-tic,centers=len(X),edges=len(U),cases=cases,
       scope='Shortest graph routes provide upper bounds for pairs of the retained material labels. No coverage of arbitrary surface points follows without a whole-surface fill-distance certificate. Floating evaluation with explicit small pads is not interval verification.')
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'summary.json').write_text(json.dumps(base,indent=2)+'\n')
    np.savez_compressed(out/'all-terminal-pairs-on-three-shapes-and-actual-registered-intrinsic-path-graph.npz',
        source_points=X,pairs=pairs,source_geodesic_upper=U,physical_coefficients=C,**field)

if __name__=='__main__':
    main()
