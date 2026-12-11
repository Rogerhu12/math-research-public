"""Bound possible displacements from all fixed rim labels using the attained initial Hu cap."""
from pathlib import Path
import sys,json
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

def module(p,n):
    a=spec_from_file_location(n,p);m=module_from_spec(a);a.loader.exec_module(m);return m

def layers(F,rad,coef,nr,na):
    rr=np.unique(np.r_[0.,1.06,rad.breaks,np.linspace(.006,1.06,nr)]);rr=rr[(rr>=0)&(rr<=1.06)]
    u=np.arange(na)*2*np.pi/na;points=[];addresses=[];center=None
    for r in rr:
        if r==0:
            # Physical pole is a rigid plate. Average an antipodal pair on an interior plate circle.
            z=F.Fields(rad,[.009],np.array([0.,np.pi]),25,8).world(coef,False)[0].mean(0)[None]
            addresses.append(np.array([[0.,0.]]))
        else:
            z=F.Fields(rad,[r],u,25,8).world(coef,False)[0]
            addresses.append(np.c_[np.full(na,r),u])
        z=z.copy();z[:,2]=.315-z[:,2];points.append(z)
    return np.vstack(points),np.vstack(addresses)

def network(X,R,nphi):
    N=len(X);tree=cKDTree(X);ii=[];jj=[];vv=[]
    for low in range(0,N,200):
        ids=np.arange(low,min(low+200,N));groups=tree.query_ball_point(X[ids],.48)
        for u,neighbors in zip(ids,groups):
            neighbors=np.asarray(neighbors,int);d=X[neighbors]-X[u];dd=np.linalg.norm(d,axis=1)
            # Use the shortest chord in each planar direction and distance band.
            order=np.argsort(dd);order=order[dd[order]>1e-10];nb=neighbors[order];dd=dd[order];d=d[order]
            direction=np.arctan2(d[:,1],d[:,0]);sec=np.minimum(31,((direction+np.pi)*32/(2*np.pi)).astype(int))
            band=np.searchsorted([.035,.07,.115,.18,.265,.355,.42],dd);_,k=np.unique(32*band+sec,return_index=True)
            nb=nb[k];dd=dd[k]
            val=2*R*np.arcsin(dd/(2*R))
            ii.extend(np.full(len(k),u));jj.extend(nb);vv.extend(val)
    # Parallel choices of the same edge must take the minimum. Symmetric_graph duplicates must not add.
    mat=coo_matrix((vv,(ii,jj)),shape=(N,N)).tocsr()
    end=np.arange(N-nphi,N,4)
    L=dijkstra(mat,directed=False,indices=end).T
    if not np.all(np.isfinite(L)):raise ArithmeticError('material path graph is disconnected')
    return L,end

def rays(nt,npoles):
    # Midpoints of a lat/lon cover, including rigorous elementary arc-radius upper per row.
    angles=np.arange(nt)*2*np.pi/nt
    rows=[];cover=[]
    for beta in (np.arange(npoles)+.5)*np.pi/npoles:
        si=np.sin(beta)
        rows.extend(np.c_[si*np.cos(angles),si*np.sin(angles),np.full(nt,np.cos(beta))])
        cover.extend(np.full(nt,np.pi/(2*npoles)+si*np.pi/nt))
    return np.asarray(rows),np.asarray(cover)

def bounds(X,A,L,d0,nt,nlat,heights):
    E,cover=rays(nt,nlat);K=np.sqrt((1+1e-6)/(1-1e-6));result=np.zeros((len(X),len(heights)));direct=np.zeros_like(result)
    for start in range(0,len(X),20):
        ids=np.arange(start,min(start+20,len(X)));d=X[ids,None]-A[None];n2=(d*d).sum(2)
        # For each cap-patch of unit directions e near e0, d.e>=d.e0-|d|cover. Inverting the chord quadratic gives
        # a common upper on the possible displacement along every ray in this patch. d0 is the checked initial tolerance.
        prod=(d.reshape(-1,3)@E.T).reshape(len(ids),len(A),len(E))
        c=np.maximum(0.,(K*L[ids]+d0)**2-n2);den=np.sqrt(n2)
        for q,gap in ((0,direct),(1,result)):
            lo=prod-q*den[:,:,None]*cover
            with np.errstate(invalid='raise'):
                length=np.min(-lo+np.sqrt(lo*lo+c[:,:,None]),axis=1)
            for j,h in enumerate(heights):
                upper=length
                if h is not None:
                    neg=-E[:,2]-q*cover;allowed=np.full((len(ids),len(E)),np.inf)
                    sel=neg>0;allowed[:,sel]=np.maximum(0.,X[ids,2]-h)[:,None]/neg[sel]
                    upper=np.minimum(upper,allowed)
                gap[ids,j]=upper.max(1)
    return result,direct

def main(argv):
    fs,ps,cs,bs,ds,chsrc,initial,radial,out=map(Path,argv)
    F,P,C,B,D,Ch=[module(p,n) for p,n in zip((fs,ps,cs,bs,ds,chsrc),'FPCBDH')]
    rad=D.reference(F,P,C,B,radial);ref=next(initial.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    c=np.load(ref.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(json.loads(ref.read_text())['records'])))['coefficient']
    R=2.7/10 # hypothetical final acceptance implies this lower reach from the fixed side.
    X,q=layers(Ch.instrument(F),rad,c,87,160)
    # Anchors lie on the same hard circle at all times and all allowed compensated registrations.
    L,idx=network(X,R,160);A=X[idx];theta=q[idx,1];exact=np.c_[1.06*np.cos(theta),1.06*np.sin(theta),np.full(len(theta),.315)]
    anchor_error=np.max(np.linalg.norm(A-exact,axis=1))
    if anchor_error>2e-10:raise ArithmeticError(('physical rim labels are not fixed',anchor_error))
    floor=[.278,0.,None];data,raw=bounds(X,A,L,2e-10,96,56,floor)
    finish=[];out.mkdir(parents=True,exist_ok=True)
    for i,h in enumerate(floor):
        ids=np.argsort(-data[:,i]);js=ids[:130]
        fine,grid=bounds(X[js],A,L[js],2e-10,288,146,[h])
        keep=data[:,i].copy();keep[js]=np.minimum(keep[js],fine[:,0]);k=np.argmax(keep)
        finish.append(dict(floor=h,net_upper=float(keep[k]),finite_direction_value=float(raw[:,i].max()),
            material=q[k].tolist(),position=X[k].tolist(),pole_bound=float(keep[0]),above_081=int(np.sum(keep>=.81))))
    (out/'initial-path-ball-budget-for-every-fixed-side-hu-cap.json').write_text(json.dumps(dict(rim_error=float(anchor_error),
      initial_positions=len(X),anchors=len(idx),outputs=finish,numerical_paths=True,whole_material_cover_missing=True)))
    np.savez_compressed(out/'initial-hu-cap-net-and-all-hard-rim-distance-bounds.npz',material=q,xyz=X,anchors=idx,distances=L,upper=data)
    print('MATERIAL LABEL AND DIRECTION COVER AT THE ACTUAL INITIAL HU SURFACE',len(X),len(idx),anchor_error,finish,flush=True)
if __name__=='__main__':main(sys.argv[1:])
