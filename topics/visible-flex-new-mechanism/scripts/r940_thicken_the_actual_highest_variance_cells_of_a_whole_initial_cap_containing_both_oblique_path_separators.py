"""Refine the true highest-variance cells of a new two-separator initial surface."""
import json,sys,zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
import wells
from surface import R,uniq
from second import DATA
out=Path('active');out.mkdir(exist_ok=True)
def circles(X,T):
    x=X[T].astype(np.longdouble);u=x[:,1:]-x[:,:1];dim=u.shape[1]
    a=u[:,0];aa=np.einsum('ij,ij->i',a,a)
    if dim==1:return ((x[:,0]+a/2).astype(float),(aa/4).astype(float),np.ones(len(T),bool))
    b=u[:,1];bb=np.einsum('ij,ij->i',b,b);ax=np.cross(a,b)
    def dt(p,q):return np.einsum('ij,ij->i',p,q)
    if dim==2:
        den=dt(ax,ax)
        if np.any(den==0):raise ArithmeticError('An actual sampled face is collinear')
        v=(aa[:,None]*np.cross(b,ax)+bb[:,None]*np.cross(ax,a))/(2*den[:,None])
        coef=np.stack((dt(np.cross(v,b),ax),dt(np.cross(a,v),ax)),axis=1)/den[:,None]
    else:
        c=u[:,2];cc=dt(c,c);bc=np.cross(b,c);ca=np.cross(c,a);den=dt(a,bc)
        if np.any(den==0):raise ArithmeticError('An actual sampled tetrahedron is flat')
        v=(aa[:,None]*bc+bb[:,None]*ca+cc[:,None]*ax)/(2*den[:,None]);coef=np.stack((dt(v,bc),dt(v,ca),dt(v,ax)),axis=1)/den[:,None]
    return (x[:,0]+v).astype(float),dt(v,v).astype(float),((coef.min(axis=1)>=-1e-11)&(coef.sum(axis=1)<=1+1e-11))
def diam(A):
    v=A[ConvexHull(A).vertices];return max(cdist(x,v).max() for x in np.array_split(v,max(1,len(v)//220)))+2*R
def active_sites(A,B,rec):
    ids=rec['top_cells'];bt=cKDTree(B);at=cKDTree(A);ix=np.arange(58);z=2*(ix+.5)/len(ix)-1;angle=ix*np.pi*(3-np.sqrt(5.))
    directions=np.c_[np.sqrt(1-z*z)*np.cos(angle),np.sqrt(1-z*z)*np.sin(angle),z]
    V=A[ConvexHull(A).vertices];added=[];written={};reported=[]
    for cell in ids:
        vert=A[cell['ids']];key=np.round(vert.mean(axis=0)/.04).astype(int);key=tuple(key)
        if key in written:continue
        written[key]=True
        cc=vert.mean(axis=0);v=cc-B[bt.query(cc)[1]]
        directions1=np.vstack((directions,v/max(1e-12,np.linalg.norm(v))))
        probes=np.vstack((cc[None,:],*[cc+s*directions1 for s in (.05,.095,.15,.22,.31,.405,.50)]))
        gap,j=bt.query(probes);bad=gap<2*R+.003
        # Try projecting onto the exterior of each active forbidden ball, not just dropping its interior.
        for it in range(4):
            if not bad.any():break
            d=probes[bad]-B[j[bad]];probes[bad]=B[j[bad]]+(2*R+.005)*d/np.maximum(np.linalg.norm(d,axis=1)[:,None],1e-12)
            gap,j=bt.query(probes);bad=gap<2*R+.003
        probes=probes[~bad]
        if not len(probes):continue
        dist=at.query(probes)[0];rad=cdist(probes,vert).max(axis=1)
        score=rad+.12*np.linalg.norm(probes-cc,axis=1)-.10*np.minimum(dist,.4)
        ok=dist>.045
        for j in np.argsort(np.where(ok,score,np.inf))[:20]:
            if not ok[j]:break
            p=probes[j];far=max(np.linalg.norm(V-p,axis=1).max(),np.linalg.norm(np.asarray(added)-p,axis=1).max() if added else 0)
            if far+2*R>4.817:continue
            if added and np.linalg.norm(np.asarray(added)-p,axis=1).min()<.052:continue
            added.append(p);reported.append([cell['variance'],float(dist[j]),float(rad[j])]);break
        if len(added)>=350:break
    return np.asarray(added).reshape(-1,3),reported
def report(A,B,step):
    z,_=wells.dual_envelope(A,R,6275);ds=float(diam(A));item=dict(step=step,count=len(A),Ds=ds,margin=z['global_gradient_radius']-ds/10,whole=z);print(json.dumps({k:v for k,v in item.items() if k!='whole'}), 'r=',z['global_gradient_radius'], 'topology=',z['finite_topology'],flush=True)
    return item
if __name__=='__main__':
    mode=sys.argv[1];wells.circles=circles
    with zipfile.ZipFile('previous.zip') as z:
        ar=np.load(z.open(next(x for x in z.namelist() if x.endswith('.npz'))));X=ar['hard_X'];N=ar['hard_N'];B=ar['B'];A=ar['all_centers']
    new=np.asarray(DATA['centers'])/DATA['scale'];A=uniq(np.vstack((A,new)),1e-8)
    hist=[];best=-1;rr=None
    for i in range(10):
        rec=report(A,B,i);hist.append(rec);margin=rec['margin']
        if margin>best:
            best=margin;rr=i
            np.savez_compressed(out/'best-entire-two-separator-initial-source.npz',A=A,B=B,hard_X=X,hard_N=N,new_separator_centers=new)
        (out/'history.json').write_text(json.dumps(dict(records=hist,best_stage=rr),indent=2))
        if margin>.0005:break
        p,rows=active_sites(A,B,rec['whole'])
        if len(p)==0:break
        A=uniq(np.vstack((A,p)),1e-7);print('admitted independent worse-cell centers',len(p),flush=True)
