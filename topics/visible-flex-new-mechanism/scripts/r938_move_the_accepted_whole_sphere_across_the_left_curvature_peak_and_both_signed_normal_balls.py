"""One affine, ball-preserving physical field on the actual registered two-coordinate position."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree

import r938_evaluate_both_material_coordinates_and_the_cartesian_field_on_the_same_sphere as two

ORD=two.ORD
dot=two.dot


class Shape:
    def __init__(self,op):
        self.A,self.B=op['A'],op['B'];self.Rq=Fraction(op['whole_D'])/2;self.R=float(self.Rq)
        self.knots=np.r_[[self.A]*4,op['shape_knots'],[self.B]*4]
        m=len(self.knots)-4;self.b=BSpline(self.knots,np.eye(m)[:,3:-3],3)
        self.nr=m-6;self.nm=op['shape_modes'];self.count=self.nr*self.nm;self.size=3*self.count
        self.k=[1+2*np.arange(self.nm),1+2*np.arange(self.nm),2*np.arange(self.nm)]
        self.sin=[False,True,False]

    def envelope(self,J):
        R2=self.R*self.R
        return np.stack((1-dot(J[0],J[0])/R2,-2*dot(J[0],J[1])/R2,-2*dot(J[0],J[2])/R2,
            -2*(dot(J[1],J[1])+dot(J[0],J[3]))/R2,-2*(dot(J[1],J[2])+dot(J[0],J[4]))/R2,
            -2*(dot(J[2],J[2])+dot(J[0],J[5]))/R2))

    def tables(self,t,u,J,axis):
        t,u=np.broadcast_arrays(t,u);B=[self.b(np.clip(t,self.A,self.B),nu=i)*((self.A<t)&(t<self.B))[...,None] for i in range(3)]
        k=self.k[axis];Z=[two.atlas.phase(u,k,j,self.sin[axis]) for j in range(3)]
        H=self.envelope(J)
        q=[(B[i][...,None]*Z[j][...,None,:]).reshape(*t.shape,self.count) for i,j in ORD]
        L=[H[0,:,None]*x for x in q]
        L[1]+=H[1,:,None]*q[0];L[2]+=H[2,:,None]*q[0]
        for h,i,j in ((3,1,1),(4,1,2),(5,2,2)):
            L[h]+=H[i,:,None]*q[j]+H[j,:,None]*q[i]+H[h,:,None]*q[0]
        return L

    def field(self,t,u,J,c):
        t,u=np.broadcast_arrays(t,u);shape=t.shape;t=t.ravel();u=u.ravel();J=J.reshape(6,-1,3)
        coef=c.reshape(3,self.nr,self.nm);out=J.copy()
        mask=np.flatnonzero((t>self.A)&(t<self.B))
        for start in range(0,len(mask),768):
            ix=mask[start:start+768];ts=t[ix];us=u[ix];H=self.envelope(J[:,ix])
            B=[self.b(ts,nu=i) for i in range(3)]
            for axis,k in enumerate(self.k):
                Z=[two.atlas.phase(us,k,j,self.sin[axis]) for j in range(3)]
                b=[z@coef[axis] for z in B]
                v=np.stack([np.sum(b[i]*Z[j],axis=-1) for i,j in ORD])
                h=H[0]*v;h[1]+=H[1]*v[0];h[2]+=H[2]*v[0]
                for j,l,r in ((3,1,1),(4,1,2),(5,2,2)):h[j]+=H[l]*v[r]+H[r]*v[l]+H[j]*v[0]
                out[:,ix,axis]+=h
        return out.reshape(6,*shape,3)

    def exact_ball(self,c):
        q=Fraction.from_float;C=c.reshape(3,self.nr,self.nm)
        bounds=[max(sum(q(abs(float(x))) for x in rr) for rr in v) for v in C]
        s=sum(x*x for x in bounds)
        return dict(squared_displacement_field=str(s),maximum_allowed_squared=str(self.Rq*self.Rq/4),
                    passed=s<=self.Rq*self.Rq/4)

    def step_limits(self,op):
        width=(self.knots[7:7+self.nr]-self.knots[3:3+self.nr])/4
        raw=np.minimum(op['physical_control_limit'],op['curvature_control_factor']*width**2+op['control_floor'])
        return np.tile(np.repeat(raw,self.nm),3)


def geom(J):
    A,G,N,area,e,r=two.geometry(J)
    return A,G,N,area,e,r


def ball_cloud(J):
    C=np.cross(J[2],J[1]);n=np.linalg.norm(C,axis=-1)
    if n.min()<=1e-14:raise ArithmeticError('Degenerate physical point in the ordered ball cloud')
    N=C/n[:,None];mirror=np.array([1.,1.,-1.])
    return np.vstack((J[0],J[0]*mirror)),np.vstack((N,N*mirror))


def signed_pairs(J,r,howmany=0,short=.025):
    X,N=ball_cloud(J);tree=cKDTree(X);nums=np.arange(len(X))
    out=[];ids=[]
    for side in (-1,1):
        dist,j=tree.query(X+side*r*N,k=1);i=int(np.argmin(dist));p=int(j[i]);D=X[p]-X[i];d2=dot(D,D)
        out.append(dict(sign=side,margin=float(dist[i]-r),source=i,target=p,chord_squared=float(d2),
                   normal_radius_ratio=2*r*abs(float(dot(N[i],D)))/d2 if d2>1e-20 else None))
        if howmany:
            # Rank signed penetrations, then add distinct source/target cells to avoid spending all rows on repeated samples.
            idx=np.argsort(dist);used=set();pairs=[]
            for i in idx:
                p=int(j[i]);ds=X[p]-X[i];k=tuple(np.floor(np.r_[X[i],X[p]]/.022).astype(int))
                if k in used or dot(ds,ds)<short**2:continue
                used.add(k);pairs.append((int(i),p))
                if len(pairs)>=howmany:break
            ids.append(pairs)
    return out,ids


def position_rows(S,t,u,J,ids,coeff):
    v=np.asarray(ids,int);co=np.asarray(coeff)

    out=np.zeros((len(v),S.size))
    for axis in range(3):
        a=S.tables(t[v],u[v],J[:,v],axis)
        block=out[:,axis*S.count:(axis+1)*S.count]
        for k,row in enumerate(a):block+=co[:,k,axis,None]*row
    return out


def pair_cuts(S,cloud,base,jet,ids,r):
    t,u=cloud;R=np.array([1.,1.,-1.]);n=len(t)
    def dsel(J,ii):
        return J[:,ii%n]*np.where(ii[:,None,None]>=n,R[None,None,:],1).transpose(1,0,2)
    i,j=np.array(ids,dtype=int).T
    J0=dsel(base,i);D0=dsel(base,j)[0]-J0[0];A0=np.moveaxis(J0[1:3],0,-1)
    G=A0.swapaxes(-1,-2)@A0;xi=np.linalg.solve(G,A0.swapaxes(-1,-2)@D0[...,None])[...,0]
    J=dsel(jet,i);D=dsel(jet,j)[0]-J[0];A=np.moveaxis(J[1:3],0,-1)
    V=D-(A@xi[...,None])[...,0];vnorm=np.linalg.norm(V,axis=1);unit=V/np.maximum(vnorm,1.e-30)[:,None]
    denom=np.maximum(dot(D0,D0),.08*r*r)
    value=(2*r*vnorm-2*dot(D0,D)+dot(D0,D0))/denom
    cp=np.zeros((len(i),6,3));cm=cp.copy()
    cp[:,0]=(2*r*unit-2*D0)/denom[:,None];cm[:,0]=-cp[:,0]
    cm[:,1]=-2*r*unit*xi[:,0,None]/denom[:,None];cm[:,2]=-2*r*unit*xi[:,1,None]/denom[:,None]
    for ii,c in ((i,cm),(j,cp)):c*=np.where(ii[:,None,None]>=n,R[None,None,:],1)
    return value,position_rows(S,t,u,base,i%n,cm)+position_rows(S,t,u,base,j%n,cp)
