"""Evaluate and vary the full finite angular path graph on one fixed material chart."""
from copy import copy
import numpy as np
from r937_boundary_path_support_graph_and_smooth_inverse_angles import Graph
from r937_spatial_gradients_of_the_conserved_angular_path_costs import operands,solve_with_flow

class AffineGraph:
    def __init__(self,space,C,chart,frozen,rings=42,angles=38):
        self.source=Graph(space,C,chart,frozen,rings,angles)
        h=self.source;count=h.metry.shape[0]*h.metry.shape[1]
        T=[];columns=[];g=[]
        for ids in np.array_split(np.arange(count),max(1,(count+255)//256)):
            r=operands(h,ids,space,C,chart,frozen,True)
            T.append(r.T);columns.append(r.d);g.append(r.sites.g)
        self.T=np.concatenate(T);self.columns=np.concatenate(columns)
        target=np.concatenate(g);self.D=np.sqrt(target[:,1,1])
        self.m=np.sqrt(np.linalg.det(target))/self.D;self.c=target[:,0,1]/self.D**2
        i,j=np.divmod(h.I,h.n);k,l=np.divmod(h.J,h.n)
        dj=np.rint(h.dp*h.n/(2*np.pi)).astype(int);width=2*h.n
        self.stencil=(2*i*width+2*j,(i+k)*width+(2*j+dj)%width,2*k*width+2*l)
        origin=self.at(None)
        if np.max(abs(origin.metry-h.metry))>2.e-8:raise ArithmeticError('affine graph does not match the actual material tangent table')

    def at(self,change):
        T=self.T if change is None else self.T+self.columns@change
        U,V=T[:,0],T[:,1];v=np.linalg.norm(V,axis=1)
        mu=np.linalg.norm(np.cross(U,V),axis=1)/v;b=-np.sum(U*V,axis=1)/v**2
        if np.min(v*mu)<=0 or not np.isfinite(v*mu).all():raise ArithmeticError('singular graph tangents')
        tab=np.column_stack((self.m/mu,v/self.D,mu/self.D,b,self.c));g=copy(self.source)
        g.metry=tab.reshape(g.metry.shape);g.P,g.Q,g.R=(tab[i] for i in self.stencil)
        g.bound=float(np.max(abs((mu/self.m)**2-1.)))
        return g

def operating_tolerance(graph):
    # Locate a nonempty lens and record whether a signed path is actually limiting.
    low=graph.bound+3.e-4;high=.983
    if low>=high:return None,[]
    ans=[];test=min(high,low+2.e-3)
    f,flow,r=solve_with_flow(graph,test)
    ans.append((float(test),float(r['value'])))
    if r['value']<=1.e-7:return test,ans
    f,flow,r=solve_with_flow(graph,high);ans.append((high,float(r['value'])))
    if r['value']>1.e-7:return high,ans
    low=test
    for _ in range(7):
        mid=(low+high)/2
        f,flow,r=solve_with_flow(graph,mid);ans.append((float(mid),float(r['value'])))
        if r['value']>1.e-7:low=mid
        else:high=mid
    return low,ans
