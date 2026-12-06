"""Material receivers and path lengths on the complete new nonplanar initial reference."""
from pathlib import Path
import sys,json,math
import numpy as np
from scipy.spatial import cKDTree,distance
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
import cycle
import mild
import roof
def materials():
    u=np.linspace(0,2*np.pi,160,endpoint=False)
    s=cycle.PERIMETER*u/(2*np.pi)
    s0=np.linspace(.0,1.2,14)
    qu=np.array([s0,2*cycle.QUARTER-s0,2*cycle.QUARTER+s0,4*cycle.QUARTER-s0])
    arc,x=np.meshgrid(s,[-.15,0,.15],indexing='ij')
    ss,yy=np.meshgrid(qu.ravel(),[-1.68,-.96,-.45,.45,.96,1.68],indexing='ij')
    h=np.unique(np.round(np.r_[np.column_stack((arc.ravel(),x.ravel())),np.column_stack((ss.ravel(),yy.ravel()))],13),axis=0)
    # The first coordinate of the roof chart is physical x. The second is the original center's height.
    sr=np.linspace(.0,cycle.QUARTER,83);_,_,_,_,_,C,*_=roof.curvej(sr,1.)
    v=np.linspace(-1,1,13)
    xx=np.broadcast_to(C[:,0,None],(len(C),len(v))).ravel();z=(C[:,2,None]*v).ravel()
    p=np.unique(np.round(np.r_[np.c_[xx,z],np.c_[-xx,z]],13),axis=0)
    return h,p
def wall(h,phase):
    y=h[:,1];u=h[:,0]*2*np.pi/cycle.PERIMETER;J,N=mild.cylinder(y,u,phase)
    # The exact new material tongue has the same global height change as in the initial construction.
    q,dp,_=roof.bump(y);fy=np.sqrt(1-(dp/phase)**2)
    J=np.moveaxis(J,1,0);M=roof.move(J,phase)
    # Contravariant normal dependence of the physical shear; original N_y=0.
    nn=N.copy();nn[:,1]=-N[:,2]*dp/(phase*fy);nn/=np.linalg.norm(nn,axis=1)[:,None]
    return M[0],nn
def roof0(p,side=1):
    x,z=p.T;return roof.roof(x,np.arcsin(z/roof.B0),1.,roof.B0,side)[0]
def build(raw,out):
    raw=Path(raw);out=Path(out);out.mkdir(exist_ok=True,parents=True)
    P=[]
    for nm in ('two_walls','two_edge_fans','actual-roof-in-its-own-isometric-chart'):
        P.append(np.load(raw/(nm+'.npz'))['six'][0])
    h,p=materials();hw,_=wall(h,1.);rp=roof0(p);rm=roof0(p,-1);anchors=np.vstack((hw,rp,rm))
    cloud=np.vstack(P);_,cells=np.unique(np.floor(cloud/.100).astype(int),axis=0,return_index=True)
    X=np.vstack((anchors,cloud[np.sort(cells)]))
    # Duplicate anchor vertices count as zero-length edges and must remain present in sparse CSR.
    ids=cKDTree(X).query_pairs(.62,output_type='ndarray');d=np.linalg.norm(X[ids[:,0]]-X[ids[:,1]],axis=1)
    radius=.9954
    # Endpoints are numerical physical receiver evaluations. A future strict exclusion must re-enclose winning chains.
    edge=2*radius*np.arcsin((d+4e-8)/(2*radius))
    i,j=ids.T
    g=csr_matrix((np.r_[edge,edge],(np.r_[i,j],np.r_[j,i])),shape=(len(X),len(X)))
    D=np.empty((len(anchors),len(anchors)));pred=[]
    for start in range(0,len(anchors),48):
        ids=np.arange(start,min(start+48,len(anchors)))
        A,pre=dijkstra(g,indices=ids,return_predecessors=True)
        D[ids]=A[:,:len(anchors)]
        if start<len(h): pred.append(pre[:min(len(pre),len(h)-start)].astype(np.int32))
    np.savez_compressed(out/'complete-receiver-materials-and-initial-path-costs.npz',h=h,p=p,X=X,receiver_X=anchors,D=D,
        radius=radius,edges=g.nnz//2)
    np.savez_compressed(out/'predecessors-from-every-moving-wall-and-mixed-patch.npz',precedent=np.vstack(pred))
    t=np.linspace(.02,1,39);worst=[]
    for l in t:
        y,_=wall(h,l);c=distance.cdist(y,y);v=c-D[:len(h),:len(h)]
        separation=np.linalg.norm(hw[:,None,:]-hw[None,:,:],axis=2)
        v[separation<.35]=-100.;a,b=np.unravel_index(v.argmax(),v.shape)
        worst.append(dict(lam=float(l),margin=float(v[a,b]),indices=[int(a),int(b)]))
    ri=[int(np.argmin(np.linalg.norm(h-np.array([i*cycle.QUARTER,0.]),axis=1))) for i in (1,3)]
    rec=dict(n=len(X),edges=g.nnz//2,hard=len(h),roof=len(p),all_receivers=len(anchors),
        right_left_path=float(D[tuple(ri)]),largest_actual_hard_price=max(worst,key=lambda x:x['margin']),phases=worst)
    print('ENTIRE_INITIAL_CAP_GRAPH',json.dumps({k:v for k,v in rec.items() if k!='phases'},separators=(',',':')),flush=True)
    (out/'whole-initial-roof-paths.json').write_text(json.dumps(rec,separators=(',',':')))
if __name__=='__main__':build(*sys.argv[1:])
