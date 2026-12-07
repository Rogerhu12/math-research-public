"""Recover the entire physical mounted sphere, its two material landmarks, and the true rigid-portal labels."""
from pathlib import Path
import numpy as np,json,sys
from scipy.special import ellipeinc
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
out=Path('mounted');out.mkdir(exist_ok=True)
S=.92;A=.075;R=.465;b=1.85;C=np.array([-.95,-1.25,-.1]);ell=np.pi/4
def unit(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
class Geometry:
    def __init__(self,m):
        self.m=m;self.inverse_error=0.
        X,Z,u,p=self.axis(ell,m);Y,U,v,q=self.axis(ell,-1/m)
        self.origin=np.array([X,Y,Z+U]);eu=np.array([u,0,p]);e=np.array([0,v,q]);nn=unit(np.cross(eu,e))
        self.axes=np.array([eu,np.cross(nn,eu),nn]);self.C=C@self.axes+self.origin
    def axis(self,x,m):
        y=np.clip(x,-ell,ell);q=m*A*np.sin(2*y);a=np.sqrt(1-q*q)
        return S*(.5*ellipeinc(2*y,(m*A)**2)+(x-y)*a),S*(m*A*(1-np.cos(2*y))/2+(x-y)*q),a,q
    def point(self,x,y):
        X,Z,u,p=self.axis(x,self.m);Y,H,v,q=self.axis(y,-1/self.m)
        P=np.stack(np.broadcast_arrays(X,Y,Z+H),axis=-1);N=unit(np.stack(np.broadcast_arrays(p*v,u*q,-u*v),axis=-1))
        return P,N
    def inverse(self,X,m):
        s=X/S
        for j in range(8):
            x,z,a,p=self.axis(s,m);s=s-(x-X)/(S*a)
        return s
    def lower_at(self,Q):
        # Newton solves the physical horizontal inverse of the inward normal offset.
        u=Q.copy()
        for j in range(18):
            x=self.inverse(u[...,0],self.m);y=self.inverse(u[...,1],-1/self.m)
            P,N=self.point(x,y);a=P-R*N;er=a[...,:2]-Q
            if np.max(np.abs(er))<8e-14:break
            def hess(z,m):
                w=self.axis(z,m)[2];return 2*m*A*np.where(np.abs(z)<ell,np.cos(2*z),0)/(S*w**3)
            H=np.stack((hess(x,self.m),hess(y,-1/self.m)),axis=-1)
            nh=N[...,:2];d=np.eye(2)-R*(np.eye(2)-nh[..., :,None]*nh[...,None,:])*H[...,None,:]*(-N[...,2,None,None])
            u-=np.linalg.solve(d,er[...,None])[...,0]
        res=float(np.max(np.abs(er)));self.inverse_error=max(self.inverse_error,res)
        if res>1e-10:raise ValueError(('inward horizontal inverse',res))
        return P,N,a,x,y
    def world(self,X):return (X-self.origin)@self.axes.T
    def run(self,t,n=384,k=60,w=20):
        th=np.arange(n)*2*np.pi/n;dr=np.stack((np.cos(th),np.sin(th)),axis=-1)
        lo=np.zeros(n);hi=lo+b
        for j in range(46):
            md=(lo+hi)/2;a=self.lower_at(self.C[:2]+md[:,None]*dr)[2];v=np.linalg.norm(a-self.C,axis=-1)
            lo=np.where(v<b,md,lo);hi=np.where(v<b,hi,md)
        re=(lo+hi)/2;P,N,a,x,y=self.lower_at(self.C[:2]+re[:,None]*dr);ns=(a-self.C)/b
        ang=np.arccos(np.sum(ns*N,axis=-1).clip(-1,1))
        rows=[];norms=[];labels=[];address=[]
        def put(p,nr,label,mat=None):
            rows.append(p);norms.append(nr);labels.append(np.full(p.shape[:-1],label));address.append(mat if mat is not None else np.full(p.shape[:-1]+(2,),np.nan))
        for z in np.linspace(0,1,k+1):
            p,nr,a0,x0,y0=self.lower_at(self.C[:2]+(z*re)[:,None]*dr);put(p,nr,0,np.stack((x0,y0),axis=-1))
        for z in np.linspace(0,1,w+1)[1:]:
            nr=(np.sin((1-z)*ang)[:,None]*N+np.sin(z*ang)[:,None]*ns)/np.sin(ang)[:,None]
            put(a+R*nr,nr,1,np.stack((x,y),axis=-1))
        theta0=np.arccos(ns[:,2].clip(-1,1))
        for z in np.linspace(0,1,k+1)[1:]:
            theta=theta0*(1-z);nr=np.concatenate((np.sin(theta)[:,None]*dr,np.cos(theta)[:,None]),axis=1)
            put(self.C+(b+R)*nr,nr,2)
        def closed(rows):return np.concatenate([rows[0][:1],*rows[1:-1],rows[-1][:1]])
        pts=self.world(closed(rows));nm=closed(norms)@self.axes.T;lab=closed(labels);xy=closed(address)
        rings=np.arange(1,len(pts)-1).reshape(-1,n);nr=np.roll(rings,-1,axis=1)
        faces=np.concatenate([np.stack((np.zeros(n,dtype=int),nr[0],rings[0]),axis=1),np.stack((rings[:-1],nr[:-1],nr[1:]),axis=-1).reshape(-1,3),np.stack((rings[:-1],nr[1:],rings[1:]),axis=-1).reshape(-1,3),np.stack((rings[-1],nr[-1],np.full(n,len(pts)-1)),axis=1)])
        triple=np.cross(pts[faces[:,1]]-pts[faces[:,0]],pts[faces[:,2]]-pts[faces[:,0]])
        sign=np.sum(triple*np.mean(nm[faces],axis=1),axis=1)
        if np.all(sign<0):faces=faces[:,::-1];sign=-sign
        if np.any(sign<=0):raise ValueError(('mesh orientation',sign.min(),sign.max()))
        mark=unit(np.array([.58,-.325,.75]));Q=C+(b+R)*mark;P0=self.world(self.point(-1.35,-1.35)[0])
        tree=cKDTree(pts);d,ids=tree.query([P0,Q]);e=np.concatenate([faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]]])
        e=np.unique(np.sort(e,axis=1),axis=0);weight=np.linalg.norm(pts[e[:,0]]-pts[e[:,1]],axis=1)
        adj=coo_matrix((weight,(e[:,0],e[:,1])),shape=(len(pts),)*2).tocsr()
        dd,prev=dijkstra(adj,directed=False,indices=ids[0],return_predecessors=True);path=[int(ids[1])]
        while path[-1]!=ids[0]:path.append(int(prev[path[-1]]))
        ph=np.arctan2(.8,.6)+np.linspace(-.01,.01,33);hh=.565;rk=np.sqrt(b*b-hh*hh);edge=C+np.stack((rk*np.cos(ph),rk*np.sin(ph),hh+0*ph),axis=1)
        es=(edge-C)/b;down=np.array([0.,0.,-1.]);al=np.arccos(es@down);vv=np.linspace(0,1,41)[:,None]
        rigidN=(np.sin((1-vv)*al)[...,None]*down+np.sin(vv*al)[...,None]*es)/np.sin(al)[None,:,None]
        np.savez_compressed(out/'entire-mounted-saddle-and-sphere.npz',phase=t,mu=self.m,xyz=pts,normal=nm,triangles=faces,chart=lab,lower_material_xy=xy,theta=th,native_rim_material=np.stack((x,y),axis=1),mounted_frame=self.axes,native_center=self.C,mark_pair=np.array([P0,Q]),mesh_path=np.array(path),portal_angles=ph,full_rigid_rounding_X=edge+R*rigidN,full_rigid_rounding_N=rigidN)
        return dict(phase=t,points=len(pts),faces=len(faces),inward_inverse_error=self.inverse_error,edge_error=float(np.max(np.abs(np.linalg.norm(a-self.C,axis=1)-b))),pair_chord=float(np.linalg.norm(P0-Q)),literal_mesh_path=float(dd[ids[1]]),mesh_endpoint_errors=d.tolist(),triangulated_area=float(np.linalg.norm(triple,axis=1).sum()/2))
if __name__=='__main__':
    t=float(sys.argv[1]);result=Geometry(10**(1-2*t)).run(t);print(json.dumps(result));(out/'result.json').write_text(json.dumps(result,indent=2))
