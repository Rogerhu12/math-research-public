"""Whole-sphere physical hull, fixed material mesh, and actual trajectory diagnostics."""
from pathlib import Path
import os,json
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
import positive as cap

OUT=Path('body');OUT.mkdir(exist_ok=True)
R=.445
A0=.004
Q=.054
H=.0625
NANG=256
NR=40
NF=100
U=np.arange(NANG)*2*np.pi/NANG
def dot(a,b):return np.sum(a*b,axis=-1)
def unit(a):return a/np.maximum(1e-19,np.linalg.norm(a,axis=-1,keepdims=True))
def depth(t):return 3.30-1.15*t
def lam(t):return 1/14+(16-1/14)*t

def eight_mark():
    ctx.prec=160
    H=arb(1)/16;q=arb(27)/500
    def axis(l,k):
        c=l+1/l;z=q*q*k
        return (2*q/H*(1-q*q/3-2*z*k/3),4/(3*H*c)*((1-c*z).sqrt()**3-1))
    i=arb(1)/14;f=arb(16)
    x,y=axis(i,i),axis(i,1/i)
    X,Y=axis(f,f),axis(f,1/f)
    za=(x[1]+y[1])/2;zb=(X[1]+Y[1])/2
    da=(x[1]-y[1])/2;db=(X[1]-Y[1])/2;w=arb(2)/25
    di=arb(33)/10;df=arb(43)/20
    cov=(1-w)*(da*db+w*(di+za)*(df+zb))
    ds=(1-w)*(((x[0]-X[0])**2+(y[0]-Y[0])**2)/2+(da-db)**2)+w*(1-w)*(di+za-df-zb)**2
    if not(cov>arb(27)/1000 and ds.sqrt()>arb(1342)/1000):raise ValueError('mark branches')
    return dict(vertical_covariance=str(cov),five_mark_all_O3=str(ds.sqrt()))

def finite_support(n,l,dep):
    # Every selected core site belongs to the true convex core. The finite rim
    # mesh and the radial polytope are recorded as approximations to that core.
    T=np.array([l,1/l]);c=T.sum();h=n[:,:2];z=1+n[:,2]
    J=np.sqrt(z*z+c*np.sum(h*h/T,axis=-1))
    xi=h/np.maximum(J[:,None],1e-30)/T
    inside=(np.sum(xi*xi,axis=1)<=Q**2)&(J>1e-12)
    u=np.arange(2048)*2*np.pi/2048
    rim,rn=cap.polar(np.full(len(u),Q),u,l)
    a=rim[:,0]-R*rn
    C=np.c_[A0*unit(h),np.full(len(n),-dep+R)]
    P=C.copy()
    for i in range(0,len(n),256):
        d=n[i:i+256];ind=np.argmax(d@a.T,axis=1)
        v=a[ind];w=P[i:i+len(d)];yes=dot(d,v)>dot(d,w);w[yes]=v[yes]
    j=np.flatnonzero(inside)
    X,N=cap.analytic(xi[j],l)
    v=X[:,0]-R*N;yes=dot(n[j],v)>dot(n[j],P[j])
    P[j[yes]]=v[yes]
    return P+R*n

def fixed_material(t):
    l=lam(t);dep=depth(t)
    O=np.array([0.,0.,-.85])
    rr,uu=np.meshgrid(Q*np.arange(1,NR+1)/NR,U,indexing='ij')
    W,N=cap.polar(rr,uu,l);rim=W[-1,:,0]
    # Additional true cap coordinates form the top of the inscribed hull.
    top=W[:,:,0];pole=np.zeros((1,3));lo=np.array([[0.,0.,-dep]])
    # Equal area spherical directions and both polar sentinels supply exposed
    # sites on all sides. Repeat at the final required material angles.
    k=np.arange(32000);nz=1-2*(k+.5)/len(k);rr0=np.sqrt(1-nz*nz)
    phi=k*np.pi*(3-np.sqrt(5));n=np.vstack([np.c_[rr0*np.cos(phi),rr0*np.sin(phi),nz],[[0,0,1],[0,0,-1]]])
    P=finite_support(n,l,dep)
    lower=np.c_[A0*np.cos(U),A0*np.sin(U),np.full(NANG,-dep)]
    P=np.vstack([P,top.reshape(-1,3),pole,lo,lower])
    hull=ConvexHull(P);normal=hull.equations[:,:3];offset=-hull.equations[:,3]-normal@O
    if offset.min()<=0:raise ValueError('radial origin outside')
    rel=rim-O; phi=np.unwrap(np.arctan2(rel[:,1],rel[:,0]))
    if np.min(np.diff(np.r_[phi,phi[0]+2*np.pi]))<=0:raise ValueError('folded rim receiving angles')
    alpha=np.arctan2(np.linalg.norm(rel[:,:2],axis=1),rel[:,2])
    frac=np.arange(1,NF)/NF
    b=alpha+(np.pi-alpha)*frac[:,None];dirs=np.stack([np.sin(b)*np.cos(phi),np.sin(b)*np.sin(phi),np.cos(b)],axis=-1).reshape(-1,3)
    outer=[];outN=[]
    for i in range(0,len(dirs),64):
        dl=dirs[i:i+64];v=normal@dl.T
        idx=np.argmax(v/offset[:,None],axis=0)
        rho=offset[idx]/v[idx,np.arange(len(dl))]
        outer.append(O+rho[:,None]*dl);outN.append(normal[idx])
    F=np.vstack([pole,top.reshape(-1,3),*outer,lo])
    FN=np.vstack([[[0,0,1]],N.reshape(-1,3),*outN,[[0,0,-1]]])
    return F,FN,dict(normals=n,exposed_sites=P[:len(n)],rim_six=W[-1],rim_normal=N[-1],
      lower_depth=dep,lambda_axis=l,cover_hull_vertices=len(hull.vertices))

def topology():
    # Native angular order at the two poles gives a consistently outward mesh.
    n=NR+NF-1; rings=(1+np.arange(n*NANG)).reshape(n,NANG)
    south=n*NANG+1
    faces=[]
    for j in range(NANG):faces.append([0,rings[0,j],rings[0,(j+1)%NANG]])
    for a,b in zip(rings[:-1],rings[1:]):
        j=(np.arange(NANG)+1)%NANG
        faces.extend(np.stack([a,b,b[j]],1));faces.extend(np.stack([a,b[j],a[j]],1))
    for j in range(NANG):faces.append([rings[-1,j],south,rings[-1,(j+1)%NANG]])
    return np.array(faces),rings[NR-1]

def routes(F,faces,rim):
    # These are finite inscribed-polytope paths. Close chords use the intrinsic
    # upper comparison for radius R only as a numerical indicator here.
    dist,ind=cKDTree(F).query(F,k=29,workers=1)
    e=np.unique(np.sort(np.r_[faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]],np.c_[np.repeat(np.arange(len(F)),28),ind[:,1:].ravel()]],axis=1),axis=0)
    length=np.linalg.norm(F[e[:,0]]-F[e[:,1]],axis=1)
    short=length<.36;e=e[short];length=length[short]
    u=2*R*np.arcsin(length/(2*R))
    adj=coo_matrix((np.r_[u,u],(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(F),len(F))).tocsr()
    d,pred=dijkstra(adj,directed=False,indices=rim,return_predecessors=True)
    return d,pred

if __name__=='__main__':
    t=float(os.environ['PHASE']);F,N,info=fixed_material(t)
    tri,rim=topology()
    report=dict(phase=t,marks=eight_mark(),vertices=len(F),triangles=len(tri),
                low_anchor=F[-1].tolist(),peak_unit_normal_defect=float(np.abs(np.linalg.norm(N,axis=1)-1).max()),
                convex_input_hull_vertices=info['cover_hull_vertices'])
    if t==0:
        d,pred=routes(F,tri,rim);L=d[:,rim]
        en=np.zeros_like(L);when=np.zeros_like(L)
        for it,time in enumerate(np.linspace(0,1,65)):
            W,_=cap.polar(np.full(NANG,Q),U,lam(time));X=W[:,0]
            dist=np.linalg.norm(X[:,None]-X[None],axis=-1)
            when[dist>en]=time;en=np.maximum(en,dist)
        err=en-L;x,y=np.unravel_index(np.argmax(err),err.shape);route=[int(rim[y])]
        while route[-1]!=rim[x]:
            p=int(pred[x,route[-1]])
            if p<0:raise ValueError('path disconnected')
            route.append(p)
        report.update(max_rim_shortcut=float(err[x,y]),worst_labels=[int(x),int(y)],worst_time=float(when[x,y]),
           strong_axis_initial_route=float(L[64,192]),strong_axis_future_chord=float(en[64,192]))
        np.savez_compressed(OUT/'initial-rim-paths-and-witness.npz',initial=L,ever=en,phase=when,
                             witness=np.array(route[::-1]),actual_world_chain=F[route[::-1]],material_rim_ids=rim)
    np.savez_compressed(OUT/'whole-sphere-of-material-points.npz',world=F,normal=N,faces=tri,rim=rim,
                        rim_u=U,top_r=Q*np.arange(1,NR+1)/NR,free_fraction=np.arange(1,NF)/NF,**info)
    (OUT/'report.json').write_text(json.dumps(report,indent=2))
    print('FULL_ANCHOR',json.dumps(report),flush=True)
