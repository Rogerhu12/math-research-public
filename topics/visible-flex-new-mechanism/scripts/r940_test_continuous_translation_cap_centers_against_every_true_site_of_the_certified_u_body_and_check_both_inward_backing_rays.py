"""Price the unmodified exact-certified weighted U input against the entire continuous-cap problem.
The numerical stage retains the actual contacts and deficient sites for directed follow-up.
"""
from pathlib import Path
import sys,json
import numpy as np
from scipy.spatial import cKDTree
import body
R=1.005;RREQ=.974;h=body.HEIGHT
def norm(x):return np.linalg.norm(x,axis=-1)
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def reflected(x,normal=False):
    y=x.copy();y[...,2]=(-x[...,2] if normal else 2*h-x[...,2]);return y
def cloud(n,m,edge):
    xs=np.unique(np.r_[np.linspace(-3.3,3.3,n),np.linspace(3.19,3.23,85),np.linspace(-3.23,-3.19,85)])
    ys=np.unique(np.r_[np.linspace(-1,1,m),np.linspace(.845,.875,25),np.linspace(-.875,-.845,25)])
    X=[];Ns=[];key=[]
    for i in range(0,len(xs),50):
        x,y=np.meshgrid(xs[i:i+50],ys,indexing='ij');valid=(x/3.3)**128+y**128<=1.
        x=x[valid];y=y[valid];j,no=body.cartesian(x,y,1.)
        X.append(j[:,0]);Ns.append(no);key.append(np.column_stack((x,y)))
    u=2*np.pi*np.arange(edge)/edge
    jj,n=body.rim_chart(np.ones_like(u),u,1.)
    X.append(jj[:,0]);Ns.append(n)
    rad=((np.cos(u)/3.3)**128+np.sin(u)**128)**(-1/128)
    key.append(np.c_[rad*np.cos(u),rad*np.sin(u)])
    return np.vstack(X),np.vstack(Ns),np.vstack(key),len(u)
def back(A,w,P,N):
    b=P-R*N;t=cKDTree(np.c_[A,np.sqrt(np.maximum(0.,2*(w.max()**2-w*w)))])
    lo=np.sqrt(2)*R;hi=np.sqrt(2*(R*R+RREQ**2));price=[];winner=[]
    for i in range(0,len(P),3000):
        a=b[i:i+3000];n=N[i:i+3000];ids=[]
        for s in (lo,np.mean([lo,hi]),hi):
            _,j=t.query(np.c_[a-s*n,np.zeros(len(a))],k=4);ids.append(j)
        ids=np.hstack(ids);d=A[ids]-a[:,None,:];e=np.sum(d*d,axis=2)-2*(w[ids]**2-R**2)
        v=2*np.einsum('nki,ni->nk',d,n)
        val=e+np.maximum(lo*v,hi*v);q=np.argmin(val,axis=1);rr=np.arange(len(a))
        price.append(val[rr,q]);winner.append(ids[rr,q])
    return np.concatenate(price),np.concatenate(winner)
def run(path,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);src=np.load(path);A=src['true_centers'];w=src['weights']
    P,N,xy,nedge=cloud(1001,331,8192)
    ai=P-R*N;bi=P+R*N;H=np.vstack((bi,reflected(bi)));tree=cKDTree(H)
    db,ij=tree.query(A);outside=db**2-2*w*w-2*R**2
    # The full cylinder guard is analytic, and so is the outlet-plane obstacle already used in the parent.
    rad=np.hypot(A[:,0],A[:,1]-body.OFFSET);absz=abs(A[:,2]-h)
    cyl=(rad-body.CYLINDER_RADIUS-R)**2+np.maximum(0.,absz-body.LENGTH)**2-2*w*w-2*R**2
    ext=np.minimum(cyl,outside)
    Hard=np.vstack((ai,reflected(ai)));dh,ih=cKDTree(Hard).query(A)
    lips=.5*dh**2-(w-R)**2
    bt,biid=back(A,w,P,N);bl,biil=back(A,w,reflected(P),reflected(N,True))
    u=np.arange(1024)*2*np.pi/1024;z,u=np.meshgrid(np.linspace(-body.LENGTH,body.LENGTH,25),u,indexing='ij');jc,nc=body.cylinder(z,u)
    cy=jc[...,0,:].reshape(-1,3);nn=nc.reshape(-1,3);bc,bic=back(A,w,cy,nn)
    allb=np.r_[bt,bl,bc];nonedge=np.r_[bt[:-nedge],bl[:-nedge],bc[1024:-1024]]
    rec=dict(actual_sites=len(A),actual_one_cap_points=len(P),full_rim_samples=nedge,
             min_exterior_sample=float(ext.min()),exterior_worst_id=int(ext.argmin()),
             below_1e6=int((ext< -1.e-6).sum()),below_1e4=int((ext< -1.e-4).sum()),
             min_inner_weight_lipschitz_sample=float(lips.min()),
             max_inward_backing_upper=float(bt.max()),max_inward_backing_lower=float(bl.max()),max_inward_backing_cylinder=float(bc.max()),
             backing_interior_max=float(nonedge.max()),backing_interior_exceed=int((nonedge>=0).sum()),
             backing_max_label=xy[bt.argmax()].tolist(),backing_max_cylinder=cy[bc.argmax()].tolist())
    np.savez_compressed(out/'whole-cap-continuum-compatibility-samples-and-active-sites.npz',a=A,w=w,xy=xy,
         check_outer=ext,closest_bearing=ij,inner_lips=lips,upper_back=bt,upper_witness=biid,
         lower_back=bl,lower_witness=biil,cylinder_back=bc,cylinder_witness=bic,
         rim_upper=bt[-nedge:],rim_lower=bl[-nedge:],rim_xy=xy[-nedge:])
    (out/'true-cap-compatibility.json').write_text(json.dumps(rec,separators=(',',':')))
    print('CONTINUOUS_CAP_SUPPORT',json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
