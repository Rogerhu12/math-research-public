"""Construct a new free initial surface around the full intrinsic-distance separator."""
import json,sys,os
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from world import Geometry,unit
from wells import dual_envelope
out=Path('skin');out.mkdir(exist_ok=True)
R=.49;a=2.18;b=a-R
W=unit(np.array([.58,-.325,.75]));Q=np.array([-.95,-1.25,-.1])+2.315*W;C=Q-a*W
ph0=.977802;n=unit(np.array([.957932,-.110852,.264724]));he=R-C[2];rk=np.sqrt(b*b-he*he)
def build(m):
    g=Geometry(m);s,v=np.meshgrid(np.linspace(-1.35,.84,135),np.linspace(-.05,.05,11),indexing='ij')
    X0,N0=g.point(s+v,s-v);X=[g.world(X0).reshape(-1,3)];N=[(N0@g.axes.T).reshape(-1,3)]
    def add(x,nr):
        X.append(x.reshape(-1,3));N.append(np.broadcast_to(nr,x.shape).reshape(-1,3))
    ph=np.linspace(ph0-.003,ph0+.003,7);t=np.linspace(0,1,33)[:,None,None]
    uu=np.stack((np.cos(ph),np.sin(ph),0*ph),axis=1);edge=C+rk*uu+[0,0,he];down=np.array([0.,0.,-1.]);ns=(edge-C)/b
    add((1-t)*np.array([.011,.011,0.])+t*(edge+R*down),down);nr=unit((1-t)*down+t*ns);add(edge+R*nr,nr)
    z=(he+.008*np.linspace(0,1,9)[:,None])/b;nv=np.stack(np.broadcast_arrays(np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z),axis=-1);add(C+a*nv,nv)
    h=(he+.008)/b;D=np.array([np.sqrt(1-h*h)*np.cos(ph0),np.sqrt(1-h*h)*np.sin(ph0),h]);ang=np.arccos(D@W);step=np.linspace(0,1,121)[:,None]
    mid=(np.sin((1-step)*ang)*D+np.sin(step*ang)*W)/np.sin(ang);axis=unit(np.cross(D,W))
    rad=np.linspace(-.0001,.0001,3)[:,None,None];nv=np.cos(rad)*mid+np.sin(rad)*axis;add(C+a*nv,nv)
    # An open material patch exists around the marker. Its sampled rim stays inside the cone used in the interval source.
    theta=np.linspace(0,2*np.pi,32,endpoint=False);e=unit(np.cross(W,[0,0,1.]));f=np.cross(W,e)
    nv=np.cos(.0001)*W+np.sin(.0001)*(np.cos(theta)[:,None]*e+np.sin(theta)[:,None]*f);add(C+a*nv,nv)
    P=g.world(g.point(-1.35,-1.35)[0]);return np.concatenate(X),np.concatenate(N),P
def disk(P):
    mid=(P+Q)/2;e=unit(Q-P);d=np.linalg.norm(Q-P);ax=4.055/2;bx=np.sqrt(ax**2-d**2/4);h=-.15;sh=.125
    zeta=bx**2+d**2*(e@n)**2/4;sn=bx**2*n+d**2*e*(e@n)/4;O=mid+h*sn/zeta+sh*n
    rr=ax*bx/np.sqrt(zeta)*np.sqrt(1-h*h/zeta)-np.sqrt(R**2-sh**2)
    u=unit(np.cross(n,[0,0,1.]));v=np.cross(n,u);rows=[O[None,:]]
    for j,z in enumerate(np.linspace(0,rr,37)[1:]):
        nt=max(12,int(np.ceil(2*np.pi*z/.04)),256 if j==35 else 0)
        th=(np.arange(nt)+.5*(j%2))*2*np.pi/nt;rows.append(O+z*(np.cos(th)[:,None]*u+np.sin(th)[:,None]*v))
    return np.concatenate(rows),O,rr
def uniq(X,h):
    _,idx=np.unique(np.rint(X/h).astype(np.int64),axis=0,return_index=True);return X[np.sort(idx)]
def fill(H,B,h):
    hull=ConvexHull(H);eq=hull.equations;faces=H[hull.simplices];seed=[]
    for tri in faces:
        m=max(1,int(np.ceil(np.max(np.linalg.norm(tri-np.roll(tri,1,axis=0),axis=1))/h)))
        for i in range(m+1):
            u=i/m;v=np.arange(m+1-i)/m;seed.append(tri[0]+u*(tri[1]-tri[0])+v[:,None]*(tri[2]-tri[0]))
    shell=uniq(np.concatenate(seed),h*.6);O=np.mean(H,axis=0);cloud=[shell,O+.88*(shell-O),O+.72*(shell-O),O+.5*(shell-O)]
    xx=np.meshgrid(*[np.arange(l+h*.4,r,h) for l,r in zip(H.min(axis=0),H.max(axis=0))],indexing='ij')
    grid=np.stack(xx,axis=-1).reshape(-1,3);ok=[]
    for row in np.array_split(grid,max(1,len(grid)//400)):
        v=row@eq[:,:3].T+eq[:,3];ok.append(row[np.max(v,axis=1)<-1e-6])
    cloud=uniq(np.concatenate([*cloud,*ok]),h*.45)
    return cloud[cKDTree(B).query(cloud)[0]>2*R+.012]
def main():
    mode=sys.argv[1];X,N,P=build(10.);A=uniq(X-R*N,1e-8);B=uniq(X+R*N,1e-8);disc,O,rr=disk(P);original=uniq(np.vstack([A,disc]),1e-8)
    extra=fill(original,B,float(mode)) if mode!='direct' else np.empty((0,3))
    H=uniq(np.vstack([original,extra]),1e-7);lo,details=dual_envelope(H,R,6275)
    v=H[ConvexHull(H).vertices];diam=max(np.max(cdist(q,v)) for q in np.array_split(v,max(1,len(v)//450)))+2*R
    oldd=H[np.asarray([k['ids'][0] for k in lo['top_cells']])]
    # For any point in the planar focal ellipse section use the closest center on the same ray or on the outermost site ring.
    # This is a finite sampling check; the exact core disk and its complete continuum price are separate.
    np.savez_compressed(out/'all-real-initial-material-and-the-whole-oblique-filled-disk.npz',hard_X=X,hard_N=N,A=A,B=B,separator_sites=disc,separator_center=O,separator_radius=rr,separator_normal=n,free_centers=extra,all_centers=H,marks=[P,Q],worst_site=oldd)
    result=dict(mode=mode,hard_sites=len(A),separator_sites=len(disc),extra=len(extra),D_upper=diam,opposite_margin=float(cKDTree(B).query(disc)[0].min()-2*R),whole=lo)
    print(json.dumps({k:z for k,z in result.items() if k!='whole'}),json.dumps({k:lo[k] for k in ('global_gradient_radius','maximum_active_variance','finite_topology')}),flush=True)
    (out/'result.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
