"""Check the full one-parameter space of Cartesian annuli and solve an independent physical area equation."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as geom


class Area:
    def __init__(self,X,Z,order,nangle):
        if not np.array_equal(X.x,Z.x) or X.L!=Z.L:raise ValueError('Different radial charts')
        self.constant=[];self.linear=[];self.quadratic=[]
        z,w=np.polynomial.legendre.leggauss(order);dx=np.diff(X.x)
        mesh=(X.x[:-1,None]+dx[:,None]*(1+z)/2).ravel()
        self.weight=(float(X.L)*dx[:,None]*w/2).ravel()*2*np.pi/nangle
        u=2*np.pi*(np.arange(nangle)+.27413)/nangle
        for block in np.array_split(mesh,max(1,len(mesh)//20)):
            T,U=X.field(block,u)[1:3];V,W=Z.field(block,u)[1:3];V=V-T;W=W-U
            self.constant.append(np.cross(U,T));self.linear.append(np.cross(W,T)+np.cross(U,V))
            self.quadratic.append(np.cross(W,V))
        self.constant=np.concatenate(self.constant);self.linear=np.concatenate(self.linear);self.quadratic=np.concatenate(self.quadratic)

    def value(self,z):
        J=self.constant+z*(self.linear+z*self.quadratic)
        return float(self.weight@np.linalg.norm(J,axis=-1).sum(axis=1))

    def root(self,target):
        f0=self.value(0);f1=self.value(1)
        if not (f0<target<f1):return None
        a=brentq(lambda a:self.value(a)-target,0,1,xtol=4e-14)
        return dict(fraction=float(a),quadrature_area=self.value(a),endpoint_areas=[f0,f1])


def trace_boxes(P,table):
    C=P.C;h=float(P.L)*np.diff(P.x);e=P.error
    H=5*np.diff(C,axis=0)/h[None,:,None,None]
    ev=geom.up(12*(e+4e-15*max(1.,float(abs(C).max())))/min(h))
    X=table.hull(C,0,e);radius=table.origin_upper
    T=table.hull(H,0,ev);U=table.hull(C,1,e)
    return np.array([X,T,U]),radius


def path_graph(X,Z,tab,lam,R,maxdepth):
    Y,r0=trace_boxes(X,tab);W,r1=trace_boxes(Z,tab)
    radius=max(r0,r1);good_radius=F(float(radius))<R
    def at(a):
        if a==0:return Y
        if a==1:return W
        # All recursively generated endpoints are exactly dyadic, 1-a also.
        return np.stack((
            geom.down(geom.down((1-a)*Y[:,:,0])+geom.down(a*W[:,:,0])),
            geom.up(geom.up((1-a)*Y[:,:,1])+geom.up(a*W[:,:,1]))),axis=2)
    def check(a,b):
        l=at(a);r=at(b)
        V=np.stack((np.minimum(l[:,:,0],r[:,:,0]),np.maximum(l[:,:,1],r[:,:,1])),axis=2)
        P,T,U=V
        az=geom.sub(geom.times(P[0],U[1]),geom.times(P[1],U[0]))
        J=[geom.sub(geom.times(U[(i+1)%3],T[(i+2)%3]),geom.times(U[(i+2)%3],T[(i+1)%3])) for i in range(3)]
        tr=geom.add(geom.add(geom.times(J[0],P[0]),geom.times(J[1],P[1])),
                    geom.times(J[2],geom.times(geom.interval(lam,lam),P[2])))
        dl=geom.add(*[geom.times([v[0] for v in P[i]],tab.circle[i]) for i in (0,1)])
        return [float(az[0].min()),float(tr[0].min()),float(P[2][0].min()),float(dl[0].min())]
    pending=[(0.,1.,0)];cells=[]
    while pending:
        a,b,depth=pending.pop();lo=check(a,b)
        if min(lo)>0 or depth>=maxdepth:
            cells.append([a,b,*lo]);continue
        m=(a+b)/2;pending.extend(((m,b,depth+1),(a,m,depth+1)))
    return dict(whole_graph=bool(all(min(v[2:])>0 for v in cells)),within_ball=bool(good_radius),
                origin_upper=radius,minimums=np.min(np.array(cells)[:,2:],axis=0).tolist(),
                fraction_intervals=sorted(cells),angular_cells=tab.N,radial_cells=len(X.x)-1)


def physical_target(metric,order):
    x,w=np.polynomial.legendre.leggauss(order);x=(1+x)/2
    return float(np.pi*metric.L*np.dot(w,np.sqrt(metric.A(x)*metric.Q(x))))


def interpolate(X,Z,a):
    c=X.nodes+a*(Z.nodes-X.nodes);same=np.all(X.nodes==Z.nodes,axis=(1,2,3));c[same]=X.nodes[same]
    return geom.Position(X.x,X.L,c)
