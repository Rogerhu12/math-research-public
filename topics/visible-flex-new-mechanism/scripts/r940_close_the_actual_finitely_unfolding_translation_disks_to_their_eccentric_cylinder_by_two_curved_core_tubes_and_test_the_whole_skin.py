"""Link two true moving translation disks to the true cylindrical waist by a three-dimensional core.
The prescribed exterior pool at reflection height prevents a second passage opposite the true port.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist,pdist
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.sparse.csgraph import dijkstra,connected_components
from skimage.measure import marching_cubes
import body
R=1.005;Y=body.OFFSET;h=body.HEIGHT;a=body.CYLINDER_RADIUS;L=body.LENGTH;b=a-R
def norm(x):return np.linalg.norm(x,axis=-1)
def dot(x,y):return np.einsum('...i,...i->...',x,y)
def mirror(x):
    v=x.copy();v[...,2]=2*h-v[...,2];return v
def limits(x):
    xx=np.unique(np.r_[np.linspace(-3.3,3.3,89),[-3.23,-3.22,-3.21,-3.2,3.2,3.21,3.22,3.23]])
    yy=np.unique(np.r_[np.linspace(-1.,1.,29),[-.88,-.87,-.86,-.85,.85,.86,.87,.88]])
    xx,yy=np.meshgrid(xx,yy,indexing='ij');sel=(xx/3.30)**128+yy**128<=1.
    return xx[sel],yy[sel]
def patches(lam):
    x,y=limits(lam);J,N=body.cartesian(x,y,lam);P=J[:,0]
    # Independent material rays include the true mouth and its open intrinsic flat collar.
    s,u=np.meshgrid(np.array([.979,.985,.993,1.]),np.arange(512)*2*np.pi/512,indexing='ij')
    j,n=body.rim_chart(s,u,lam);return np.vstack((P,j[...,0,:].reshape(-1,3))),np.vstack((N,n.reshape(-1,3)))
def cylinder(nu=100):
    s,u=np.meshgrid(np.linspace(-L,L,9),2*np.pi*np.arange(nu)/nu,indexing='ij')
    j,n=body.cylinder(s,u);return j[...,0,:].reshape(-1,3),n.reshape(-1,3)
def ucore(bend):
    # Positive-y entry and negative-z exit, followed by the exact straight cylindrical core.
    theta=np.linspace(0.,np.pi/2,73);co=np.cos(theta);si=np.sin(theta)
    axis=np.c_[0*theta,Y-bend+bend*si,h+L+bend*co]
    angle=np.arange(36)*2*np.pi/36
    # The curvature normal toward the circle center has horizontal-y and vertical-z components.
    cross=np.stack(np.broadcast_arrays(np.cos(angle)[None,:],np.sin(angle)[None,:]*si[:,None],
                                             np.sin(angle)[None,:]*co[:,None]),axis=-1)
    shell=axis[:,None,:]+b*cross
    return axis,shell
def hull_data(A,step):
    hull=ConvexHull(A);eq=hull.equations;lo=A.min(axis=0);hi=A.max(axis=0)
    axis=[np.arange(lo[i],hi[i]+.6*step,step) for i in range(3)]
    grid=np.stack(np.meshgrid(*axis,indexing='ij'),axis=-1).reshape(-1,3)
    chunks=[]
    for xx in np.array_split(grid,max(1,len(grid)//600)):
        ok=((xx@eq[:,:3].T+eq[:,3])<-.00001).all(axis=1);chunks.append(xx[ok])
    # Close each long face as an actual spread of additional sites while preserving its convex budget.
    faces=[]
    for ids in hull.simplices:
        tri=A[ids];span=max(norm(tri[1]-tri[0]),norm(tri[2]-tri[0]),norm(tri[2]-tri[1]))
        n=max(1,int(np.ceil(span/step)))
        if n<2:continue
        for i in range(n+1):
            j=np.arange(n+1-i)[:,None]
            faces.append(tri[0]+(i*(tri[1]-tri[0])+j*(tri[2]-tri[0]))/n)
    return np.vstack([A]+chunks+faces)
def prescribed(P,N):
    Q,V=cylinder();PM=mirror(P);NM=N.copy();NM[:,2]*=-1
    x=np.vstack((P,PM,Q));n=np.vstack((N,NM,V))
    return x,n
class Guards:
    def __init__(self,P,N):
        self.P=P;self.N=N;self.tree=cKDTree(np.vstack((P+R*N,mirror(P+R*N))))
    def distance(self,X):
        rho=np.hypot(X[:,0],X[:,1]-Y);z=abs(X[:,2]-h)
        dcyl=np.hypot(rho-(a+R),np.maximum(0.,z-L))
        # The entire virtual exterior annulus is in the single reflection plane, with no extra slab height.
        dext=np.hypot(np.maximum(0.,a+R-rho),z)
        return np.minimum.reduce((self.tree.query(X)[0],dcyl,dext))
def sorted_unique(x,step):
    return x[np.sort(np.unique(np.round(x/step).astype(np.int64),axis=0,return_index=True)[1])]
def alloc(P,N,bend,weighted):
    guards=Guards(P,N);Xh,Nh=prescribed(P,N)
    Hard=Xh-R*Nh;U=P-R*N;axis,shell=ucore(bend)
    # A second transverse ring on the straight entry lets the upper end of the curved core carry a real overlap.
    e0=shell[0];e1=e0-np.array([0.,.22,0.])
    entry=hull_data(np.vstack((U,e0,e1)),.145)
    # The convex transition starts above the upper film and ends at the genuine tangent plane of the arc.
    fill=np.vstack((entry,shell.reshape(-1,3),axis))
    extra=sorted_unique(np.vstack((fill,mirror(fill))),.008)
    sep=guards.distance(extra);extra=extra[sep>=2*R+.0001]
    # Restore the entire cylinder and hard subdomains after filtering only the new free sites.
    A=sorted_unique(np.vstack((Hard,extra)),2.e-10)
    hull=ConvexHull(A);hh=hull.equations;w=np.full(len(A),R)
    if weighted:
        room=[]
        for x in np.array_split(A,max(1,len(A)//250)):
            room.append(-np.max(x@hh[:,:3].T+hh[:,3],axis=1))
        room=np.maximum(0.,np.concatenate(room));db=guards.distance(A)
        cap=np.where(db>=2*R,np.sqrt(np.maximum(0.,db*db/2-R*R)),R)
        hard_distance=cKDTree(Hard).query(A)[0]
        raw=np.minimum.reduce((R+.69*room,cap,R+.69*hard_distance,np.full(len(A),R+.28)))
        # The infimum of cones is computed only within the maximum possible interaction radius.
        tree=cKDTree(A);w=raw.copy();bound=.28/.69+1.e-7
        for j in range(0,len(A),500):
            js=tree.query_ball_point(A[j:j+500],bound)
            for i,near in enumerate(js):
                jj=j+i;w[jj]=min(raw[jj],np.min(raw[near]+.69*norm(A[near]-A[jj])))
    # Every extra weighted input ball stays in the equal-radius convex envelope, independently of the free mesh.
    ds=guards.distance(A);budget=float(pdist(A[hull.vertices]).max()+2*R)
    return A,w,dict(raw_free=len(fill)*2,kept_sites=len(A),actual_hard_sites=len(Hard),
        all_hard_and_virtual_squared_gap=float(np.min(ds*ds-2*w*w-2*R*R)),
        weighted_sites=int(np.sum(w>R+.00001)),max_power=float(w.max()),diameter=budget)
class Power:
    def __init__(self,A,w):
        self.A=A;self.q=dot(A,A)-2*(w*w-R*R)
        self.tree=cKDTree(np.c_[A,np.sqrt(np.maximum(0.,2*(w.max()**2-w*w)))])
    def near(self,x):return self.tree.query(np.c_[x,np.zeros(len(x))])[1]
    def field(self,x,steps,seed=None):
        if seed is None:
            i=self.near(x);c=self.A[i].copy();lift=self.q[i].copy()
        else:c,lift=[a.copy() for a in seed]
        for it in range(steps+1):
            v=2*x-c;j=self.near(v);u=self.A[j]-c;dq=self.q[j]-lift
            gap=np.maximum(0.,dot(v,u)-.5*dq)
            if it==steps:break
            eta=np.clip(gap/np.maximum(1.e-20,dot(u,u)),0.,1.)
            c+=eta[:,None]*u;lift+=eta*dq
        E=lift-dot(c,c);return dot(x-c,x-c)+.5*E-R*R,gap,c,lift
def mesh(A,w,step):
    p=Power(A,w);lo=np.floor((A.min(axis=0)-max(w)-.2)/step)*step
    dims=np.ceil((A.max(axis=0)+max(w)+.26-lo)/step).astype(int)+1
    X=lo+step*np.indices(dims).reshape(3,-1).T;raw=np.zeros(len(X));rawgap=np.zeros(len(X))
    for j in range(0,len(X),9500):
        x=X[j:j+9500];F,g,c,l=p.field(x,22);close=abs(F-g/2)<.5+g/2
        if close.any():F[close],g[close],*_=p.field(x[close],80,(c[close],l[close]))
        raw[j:j+len(x)]=F-g/2;rawgap[j:j+len(x)]=g
    X,T,_,_=marching_cubes(raw.reshape(dims),0.,spacing=(step,)*3,allow_degenerate=False);X+=lo
    for _ in range(3):
        F,g,c,_=p.field(X,115);s=X-c;X-=((F-g/2)/(2*np.maximum(1.e-15,dot(s,s))))[:,None]*s
    F,g,c,_=p.field(X,240);rho=norm(X-c);N=(X-c)/np.maximum(1.e-15,rho)[:,None]
    return dict(X=X,faces=T,N=N,local_radius=rho,active_mean=c,duality_gap=g,zero_residual=F,
                geometry_grid=raw.reshape(dims).astype('f'),grid_gap=rawgap.reshape(dims).astype('f'),step=step,origin=lo)
def graph(X,F):
    E=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],axis=1)
    edges,count=np.unique(E,axis=0,return_counts=True);i,j=edges.T;d=norm(X[i]-X[j])
    G=csr_matrix((np.r_[d,d],(np.r_[i,j],np.r_[j,i])),shape=(len(X),len(X)))
    return G,dict(components=int(connected_components(G,directed=False)[0]),
                  euler=int(len(X)-len(i)+len(F)),nonpaired=int(np.sum(count!=2)))
def intrinsic(X,T):
    v=X[T];normal=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);da=norm(normal)
    vol=abs(float(np.einsum('ij,ij->',v[:,0],normal)))/6.
    out=dict(area=float(da.sum()/2),oriented_volume_absolute=vol,minimum_double_area=float(da.min()))
    # These are intrinsic finite P1 diagnostics. The shared smooth metric would also preserve area and eigenvalues.
    ok=da>1.e-21;T=T[ok];v=v[ok];da=da[ok]
    rows=[];cols=[];val=[]
    for k in range(3):
        i=(k+1)%3;j=(k+2)%3
        w=.5*dot(v[:,i]-v[:,k],v[:,j]-v[:,k])/da
        rows.extend([T[:,i],T[:,j],T[:,i],T[:,j]]);cols.extend([T[:,i],T[:,j],T[:,j],T[:,i]])
        val.extend([w,w,-w,-w])
    B=csr_matrix((np.concatenate(val),(np.concatenate(rows),np.concatenate(cols))),shape=(len(X),len(X)))
    m=np.bincount(T.ravel(),weights=np.repeat(da/6,3),minlength=len(X));keep=m>0
    try:
        lam=eigsh(B[keep][:,keep],k=9,M=diags(m[keep]),sigma=-1.e-5,which='LM',
                  tol=2.e-8,return_eigenvectors=False)
        out['finite_lumped_p1_eigenvalues']=np.sort(lam).tolist()
    except (RuntimeError,ValueError) as exc:
        out['finite_solver_error']=str(exc)
    return out
def material_diagnostics(X,T,lam):
    G,top=graph(X,T);tree=cKDTree(X)
    u=2*np.pi*np.arange(48)/48;s,t=np.meshgrid([0.,.35,.61,.83,.98,1.],u,indexing='ij')
    P=body.rim_chart(s,t,lam)[0][...,0,:].reshape(-1,3)
    q,_=cylinder(32);dp,ip=tree.query(P);dq,iq=tree.query(q);dr,ir=tree.query(mirror(P))
    D=dijkstra(G,directed=False,indices=ip)
    pc=D[:,iq]+dp[:,None]+dq[None,:];pr=D[:,ir]+dp[:,None]+dr[None,:]
    mc=np.zeros_like(pc);mr=np.zeros_like(pr)
    for k in np.linspace(.02,1.,15):
        f=body.rim_chart(s,t,k)[0][...,0,:].reshape(-1,3)
        mc=np.maximum(mc,cdist(f,q));mr=np.maximum(mr,cdist(f,mirror(f)))
    # This is an independent finite graph diagnostic, not a rigorous upper length on the smooth implicit surface.
    return top,dict(max_upper_cylinder_mesh_price=float(np.max(mc-pc)),
        max_upper_reflection_mesh_price=float(np.max(mr-pr)),
        hard_mesh_contact=float(max(dp.max(),dq.max(),dr.max()))),pc,pr
def run(lam,bend,weighted,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);P,N=patches(lam);A,w,meta=alloc(P,N,bend,weighted)
    D=mesh(A,w,.105);top,m,pc,pr=material_diagnostics(D['X'],D['faces'],lam)
    rad=D['local_radius'];vals=dict(lam=lam,turn_radius=bend,weighted=weighted,source=meta,topology=top,
        sample_normal_radii=np.quantile(rad,[0.,.001,.01,.05,.5]).tolist(),max_gap=float(D['duality_gap'].max()),
        intrinsic=intrinsic(D['X'],D['faces']),material=m,target_if_initial=meta['diameter']/10)
    D.update(true_centers=A,weights=w,hard_positions=P,hard_normals=N,
             routes_to_cylinder=pc,routes_to_lower=pr)
    np.savez_compressed(out/'actual-mixed-translation-disks-with-one-whole-u-shaped-center.npz',**D)
    (out/'true-complete-u-core.json').write_text(json.dumps(vals,separators=(',',':')))
    print('TRUE_UPPER_AND_LOWER_TRANSLATION_SKIN',json.dumps(vals,separators=(',',':')),flush=True)
if __name__=='__main__':run(float(sys.argv[1]),float(sys.argv[2]),bool(int(sys.argv[3])),Path(sys.argv[4]))
