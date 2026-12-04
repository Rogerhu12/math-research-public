"""Keep a true open receiving collar and impose affine length supports for physical rim-to-rim paths."""
import numpy as np
from scipy.interpolate import BSpline
import r938_pull_the_physical_wide_cartesian_variations_back_to_the_actual_harmonic_latitudes as angular
body=angular.body


class Restricted:
    def __init__(self,knots,degree,stop):
        n=len(knots)-degree-1
        self.base=BSpline(knots,np.eye(n)[:,3:-3],degree,extrapolate=False)
        self.stop=stop;self.t=self.base.t
    def __call__(self,x,nu=0):
        x=np.asarray(x);out=self.base(np.minimum(self.stop,x),nu=nu)
        return np.where((x<self.stop)[...,None],out,0.)


class Shape(body.Basis):
    def __init__(self,X,knots,freq,stop):
        end=X.x[stop];self.X=X;self.freq=freq
        selected=np.unique(np.r_[0,np.clip(np.around(stop*np.asarray(knots)).astype(int),1,stop-1),stop])
        self.indices=selected
        t=np.r_[[0.]*5,X.x[selected],[end]*5]
        self.R=Restricted(t,5,end);self.nr=len(t)-12
        self.terms=[(d,k,j) for d in range(3) for k in range(0 if d==2 else 1,freq+1,2) for j in range(self.nr)]
        self.radial=[self.R(X.x,nu=i)/float(X.L)**i for i in range(3)]


def radial_watch(x,base,levels):
    c=(x[:-1]+x[1:])/2;selected=(c<.045)|(c>.91)
    cluster=np.concatenate([x[:-1][selected]+f*np.diff(x)[selected] for f in levels])
    return np.unique(np.r_[base,cluster,x[:-1][selected],x[1:][selected],.9979887640449437])


def path_rows(Y,space,length,op):
    x=Y.x;start=np.linspace(0,np.pi/2,op['length_angles'])
    u=np.stack([v+d*np.sin(np.pi*x) for d in op['path_drifts'] for v in start])
    xx=np.broadcast_to(x,u.shape);W=angular.core.paired(Y,xx,u)[0]
    E=np.diff(W,axis=1);h=np.linalg.norm(E,axis=2)
    if h.min()<1e-12:raise ArithmeticError('Collapsed sampled path edge')
    unit=E/h[:,:,None];ls=h.sum(axis=1);r=(ls-length)/length
    select=np.flatnonzero(r<op['length_activation'])
    if not len(select):select=np.argsort(r)[:2]
    angle=u[select];slope=unit[select]
    R=space.R(x);columns=[]
    for d,k,j in space.terms:
        V=R[:,j]*(np.sin(k*angle) if d==1 else np.cos(k*angle))
        columns.append(np.sum(slope[:,:,d]*np.diff(V,axis=1),axis=1)/length)
    J=np.array(columns).T
    return (J,r[select],np.full(len(select),14,dtype=int),np.empty((0,J.shape[1]))),dict(
        target_length=float(length),shortest_sampled_polygon=float(ls.min()),longest_sampled_polygon=float(ls.max()),
        number_of_physical_curves=len(ls),selected=len(select),shortest_curve=int(ls.argmin()),
        note='The old unit chord directions supply an affine lower support for each new polygon length. A short polygon alone is not an upper bound for its smooth path.')
