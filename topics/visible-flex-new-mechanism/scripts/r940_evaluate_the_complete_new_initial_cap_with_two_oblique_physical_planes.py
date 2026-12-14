"""Positions and normals of every sheet of the polar-cut physical initial cap."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.spatial import cKDTree
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import original_points
from r940_register_a_whole_spindle_complement_on_its_actual_two_body_rolling_receiver import dot,norm,unit

B=.796;R=.204;BE=1.2;AL=.38
U=np.cos(BE);W=np.sin(BE);H=B*np.cos(AL);D=B*np.sin(AL)
Q=B*np.cos(brentq(lambda a:B*(a+np.sin(a))+R*np.pi-2.814,1.735,1.8))


def switch(c):
    z=2*(H+Q*U)/(W+np.sqrt(W*W+4*c*U*(H+Q*U)))
    x=Q-c*z*z;y=np.sqrt(B*B-z*z-x*x)
    t=-np.arccos(y/D)
    return z,x,y,t


def area(c):
    z,x,y,t0=switch(c)
    def old(z):
        x=Q-c*z*z;fp=-2*c*z
        y=np.sqrt(B*B-z*z-x*x);w=np.hypot(1,fp)
        return (B+2*R)*np.arctan2(y,x)+y*(w-2*R*c/w**2)+R*np.hypot(w,(z+x*fp)/y)*np.arccos((-x+z*fp)/(B*w))
    def cap(t):
        x=-H*U+W*D*np.sin(t);y=D*np.cos(t)
        return (B+2*R)*np.arctan2(y,x)*U*D*np.cos(t)+y*y+R*D*AL
    return 4*(quad(old,0,z,epsabs=2e-12)[0]+quad(cap,t0,np.pi/2,epsabs=2e-12)[0]+R*y*(BE+np.arctan(2*c*z)))+4*np.pi*R*R


class Inclined:
    def __init__(self,res=1200):
        self.center=np.array([.60,0.,0.])
        self.q=Q;self.c=c=brentq(lambda c:area(c)-12.157,1.095,1.14)
        zs,xs,ys,t0=switch(c);self.zs=zs
        self.ns=[np.array([-U,0.,W]),np.array([-U,0.,-W])]
        points=[];normals=[]
        def sheet(p,n):
            points.append((p+R*n).reshape(-1,3));normals.append(n.reshape(-1,3))
        def arc(p,n,m):
            l=np.linspace(0,1,max(80,res//10))[None,:,None]
            nn=unit((1-l)*n[:,None,:]+l*m[:,None,:])
            sheet(p[:,None,:],nn)
        def par(z):return Q-c*z*z
        def npg(z):return unit(np.column_stack((-np.ones_like(z),0*z,-2*c*z)))
        # Each curved edge is parameterized separately from its conical corners.
        z=np.linspace(-zs,zs,res);x=par(z)
        for sf in [-1,1]:
            y=sf*np.sqrt(B*B-x*x-z*z)
            p=np.column_stack([x,y,z]);arc(p,p/B,npg(z))
        for sn,n1 in zip([1,-1],self.ns):
            t=np.linspace(t0,np.pi/2,res//2)
            z=sn*(H*W+U*D*np.sin(t));x=-H*U+W*D*np.sin(t)
            for sy in [-1,1]:
                p=np.column_stack((x,sy*D*np.cos(t),z))
                arc(p,p/B,np.broadcast_to(n1,p.shape))
                # The spherical polygon of a true triple-active corner.
                corner=np.array([xs,sy*ys,sn*zs])
                n2=npg(np.array([sn*zs]))[0]
                st=np.linspace(0,1,max(70,res//10))
                A,T=np.meshgrid(st,st,indexing='ij')
                nn=unit((corner/B)*(1-A[:,:,None])+A[:,:,None]*((1-T[:,:,None])*n1+T[:,:,None]*n2))
                sheet(corner,nn)
            y=np.linspace(-ys,ys,res//3)
            p=np.column_stack([0*y+xs,y,0*y+sn*zs])
            arc(p,npg(p[:,2]),np.broadcast_to(n1,p.shape))
        self.raw=np.concatenate(points);self.n=np.concatenate(normals)
        self.tree=cKDTree(unit(self.raw-self.center))

    def axis(self,s,v):
        return unit(original_points(s,v)-self.center)

    def surface(self,axis):
        c=self.c
        ad=axis@self.center
        dist=-ad+np.sqrt(ad*ad+1-dot(self.center,self.center))
        X=self.center+dist[:,None]*axis;N=X.copy()
        P=B*X
        take=(P[:,0]>=Q-c*P[:,2]**2)&(-U*P[:,0]+W*np.abs(P[:,2])<=H)
        for normal in self.ns:
            ids=np.flatnonzero((~take)&((axis@normal)>.02))
            if not len(ids):continue
            ray=axis[ids];d=(H+R-self.center@normal)/(ray@normal)
            Z=self.center+ray*d[:,None];p=Z-R*normal
            ok=(norm(p)<=B)&(p[:,0]>=Q-c*p[:,2]**2)&(-U*p[:,0]+W*np.abs(p[:,2])<=H+2.e-12)
            j=ids[ok];X[j]=Z[ok];N[j]=normal;take[j]=True
        ids=np.flatnonzero((~take)&(axis[:,0]<-.05))
        if len(ids):
            uu=axis[ids];lo=np.full(len(ids),-self.zs);hi=np.full(len(ids),self.zs)
            def at(z):
                ww=np.hypot(1,2*c*z)
                dist=(Q-c*z*z-R/ww-self.center[0])/uu[:,0]
                return z*(1-2*R*c/ww)-dist*uu[:,2],dist
            left,_=at(lo);right,_=at(hi)
            valid=(left<=0)&(right>=0)
            for _ in range(48):
                mid=(lo+hi)/2;val,_=at(mid);low=val<0
                lo=np.where(low,mid,lo);hi=np.where(low,hi,mid)
            z=(lo+hi)/2;_,d=at(z)
            nn=unit(np.column_stack((-np.ones_like(z),0*z,-2*c*z)))
            xx=self.center+d[:,None]*uu;p=xx-R*nn
            ok=valid&(norm(p)<=B+1.e-12)&(-U*p[:,0]+W*np.abs(p[:,2])<=H+1.e-12)
            j=ids[ok];X[j]=xx[ok];N[j]=nn[ok];take[j]=True
        ids=np.flatnonzero(~take)
        if len(ids):
            sub=axis[ids];ds,k=self.tree.query(sub,k=14)
            wt=1/(ds**4+1.e-26);wt/=np.sum(wt,axis=1)[:,None]
            n=self.n[k];d=np.sum(wt*dot(self.raw[k]-self.center,n)/dot(sub[:,None,:],n),axis=1)
            X[ids]=self.center+d[:,None]*sub;N[ids]=unit(np.sum(wt[:,:,None]*n,axis=1))
        return X,N

if __name__=='__main__':
    import json
    from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import jet
    o=Inclined(1400);n=481;m=251
    s,v=np.meshgrid(2*np.pi*(np.arange(n)+.47)/n-np.pi,np.pi*(np.arange(m)+.32)/m-np.pi/2)
    s=s.ravel();v=v.ravel()
    X,U0,V0,sp=jet(o,s,v)
    am=norm(np.cross(U0,V0))
    reg=(np.abs(s)>np.pi-.12)&(np.abs(v)>.985)&(np.abs(v)<.995)
    print('TWO_PLANE_REAR_PATCH',json.dumps(dict(c=o.c,area_exact=area(o.c),
          full_area=float(np.mean(am*np.cos(v))*2*np.pi**2),positive_radial=float(sp.min()),
          sheet_metric_max=float(np.max(dot(U0,U0)[reg])),max_radius=float(norm(X).max()))),flush=True)
