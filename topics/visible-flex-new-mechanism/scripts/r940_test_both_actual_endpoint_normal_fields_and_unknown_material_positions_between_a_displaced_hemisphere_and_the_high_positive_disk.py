"""Retain candidate oriented points in the normal tube after a two-chord material comparison against all time phases."""
from pathlib import Path
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.ndimage import label,generate_binary_structure
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
import sys,numpy as np,json
import spherical as sp
S=1.55;DY=.62;L=2.72;H=6.08;D=.980;origin=np.array([0.,DY,0.])
def normals(n):
    j=np.arange(n);z=1-2*(j+.5)/n;theta=j*np.pi*(3-np.sqrt(5))
    return np.vstack((np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]]),
                      np.c_[np.sqrt(1-z*z)*np.cos(theta),np.sqrt(1-z*z)*np.sin(theta),z]))
def lower_points():
    a=np.linspace(-np.pi/2,0,10)[:,None];u=np.arange(56)*np.pi/28
    return origin+S*np.stack(np.broadcast_arrays(np.cos(a)*np.cos(u),np.cos(a)*np.sin(u),np.sin(a)),axis=-1).reshape(-1,3)
def upper(path,it):
    with np.load(path) as a:
        stop=int(a['selected_circles'][3]);m=a['six'].shape[2]
        X=a['six'][:stop+1,0].copy()*L;X[...,2]=H-X[...,2]
        N=a['frame'][:stop+1,...,2].copy();N[...,:2]*=-1
    ix=np.unique(np.r_[np.linspace(0,stop,15).astype(int),stop]);u=np.arange(64)*m//64
    p=[]
    for bi in np.linspace(0,m//4,17).astype(int):
        t=2*np.pi*bi/m;c=np.cos(t);s=np.sin(t)
        rot=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        p.append(X[ix][:,(u+bi)%m].reshape(-1,3)@rot)
    idx=0 if not it else m//4;t=2*np.pi*idx/m;c=np.cos(t);s=np.sin(t)
    rot=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
    ix=np.unique(np.r_[np.linspace(0,stop,38).astype(int),stop]);u=np.arange(128)*m//128
    x=X[ix][:,(u+idx)%m].reshape(-1,3)@rot;n=N[ix][:,(u+idx)%m].reshape(-1,3)@rot
    return np.array(p),x,n
def near_sphere(v,r):
    u=v-origin
    return sp.nearest(np.linalg.norm(u[:,:2],axis=1),u[:,2],r,1.,0.)
def material_grid(ph,which,Q,step,xlo,dims,save):
    P=ph[which];mx=np.maximum.reduce([cdist(p,Q) for p in ph])
    m=np.zeros(dims,dtype=np.float32);top=cKDTree(P);low=cKDTree(Q)
    # A cell which cannot come within two diameters of both particular pieces has no two-chord price.
    slack=step*np.sqrt(3)/2
    xs=xlo[0]+step*np.arange(dims[0]);ys=xlo[1]+step*np.arange(dims[1]);total=0
    for iz in range(dims[2]):
        z=xlo[2]+iz*step
        if z<np.min(P[:,2])-2*D-slack or z>2*D+slack:continue
        Y=np.stack(np.broadcast_arrays(xs[:,None],ys[None,:],z),-1).reshape(-1,3)
        ii=top.query_ball_point(Y,2*D);jj=low.query_ball_point(Y,2*D)
        row=np.zeros(len(Y))
        for a,(i,j) in enumerate(zip(ii,jj)):
            if not i or not j:continue
            pp=np.linalg.norm(Y[a]-P[i],axis=1)+slack;qq=np.linalg.norm(Y[a]-Q[j],axis=1)+slack
            s,t=pp<2*D,qq<2*D
            if not np.any(s) or not np.any(t):continue
            cost=2*D*(np.arcsin(pp[s]/(2*D))[:,None]+np.arcsin(qq[t]/(2*D))[None,:])
            row[a]=max(0.,np.max(mx[np.ix_(np.array(i)[s],np.array(j)[t])]-1.000002*cost))
        m[:,:,iz]=row.reshape(len(xs),len(ys));total+=int(np.count_nonzero(row))
    return m,total
def run(path,endpoint,out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    ph,x,n=upper(path,endpoint);ii=0 if not endpoint else -1
    offp=cKDTree(x+D*n);offm=cKDTree(x-D*n);hard=cKDTree(x)
    step=.14;lo=np.array([-5.,-5.,-1.6]);dims=(73,74,70);Q=lower_points()
    mat,mcount=material_grid(ph,ii,Q,step,lo,dims,out)
    ids=np.indices(dims).reshape(3,-1).T;C=lo+step*ids;d0=offp.query(C)[0]-2*D
    d0=np.minimum(d0,hard.query(C)[0]-D)
    d0=np.minimum(d0,near_sphere(C,S+D)-2*D)
    d0=np.minimum(d0,near_sphere(C,S)-D)
    # Design budget D0<=10; cost of two actual inside balls. No diameter restriction at endpoint one.
    if not endpoint:
        d0=np.minimum(d0,10-2*D-sp.far(np.linalg.norm((C-origin)[:,:2],axis=1),C[:,2],S-D,1.,0.))
        chosen=(x-D*n)[np.unique(np.r_[np.argmax(x[:,2]),np.argmin(x[:,2]),
             np.arange(max(0,len(x)-128),len(x),8)])]
        for v in chosen:d0=np.minimum(d0,10-2*D-np.linalg.norm(C-v,axis=1))
    active=np.flatnonzero(d0>-.045);A=C[active];nn=normals(42);best=np.full(len(A),-100.);who=np.full(len(A),-1,int)
    for j,v in enumerate(nn):
        y=A+D*v;outc=y+D*v;sub=offm.query(outc)[0]-2*D
        sub=np.minimum(sub,near_sphere(outc,S-D)-2*D)
        sub=np.minimum(sub,hard.query(outc)[0]-D);sub=np.minimum(sub,near_sphere(outc,S)-D)
        sub=np.minimum(sub,offp.query(y)[0]-D);sub=np.minimum(sub,near_sphere(y,S+D)-D)
        sub=np.minimum(sub,offm.query(y)[0]-D);sub=np.minimum(sub,near_sphere(y,S-D)-D)
        J=np.rint((y-lo)/step).astype(int);valid=((J>=0)&(J<dims)).all(axis=1)
        price=np.zeros(len(A));price[valid]=mat[tuple(J[valid].T)]
        sub=np.where(price>0,np.minimum(sub,-price),sub)
        take=sub>best;best[take]=sub[take];who[take]=j
    val=np.full(len(C),-100.);val[active]=np.minimum(d0[active],best)
    lower=origin+(S-D)*np.c_[np.cos(np.arange(72)*np.pi/36),np.sin(np.arange(72)*np.pi/36),np.zeros(72)]
    rim=(x-D*n)[-128:];records=[]
    for cut in [-.04,-.012,.002,.025,.075]:
        allowed=(val>cut).reshape(dims);comp,k=label(allowed,structure=generate_binary_structure(3,1))
        j=np.flatnonzero(allowed);T=cKDTree(C[j])
        dl,il=T.query(lower);du,iu=T.query(rim)
        lids=comp.ravel()[j[il]];ups=comp.ravel()[j[iu]];matches=set(lids[dl<.36])&set(ups[du<.36])
        records.append(dict(cut=cut,cells=int(len(j)),components=k,matched=sorted(map(int,matches)),
                            lower_near=int((dl<.36).sum()),upper_near=int((du<.36).sum()),
                            largest_matched=max((int((comp==u).sum()) for u in matches),default=0)))
    np.savez_compressed(out/'actual-center-normal-volume.npz',step=step,origin=lo,field=val.reshape(dims).astype('f'),
        material=mat,active=active,normal_choice=who,directions=nn,lower_inner=lower,upper_inner=rim)
    rec=dict(endpoint=endpoint,grid=list(dims),true_material_clouds=list(ph.shape),lower_marks=len(Q),
             material_forbidden=mcount,allowances=records)
    (out/'center-normal-connectivity.json').write_text(json.dumps(rec,separators=(',',':')))
    print('SIGNED_NORMAL_ROUTE',json.dumps(rec,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))