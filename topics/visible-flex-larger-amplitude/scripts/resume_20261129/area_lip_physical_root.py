"""One genuine physical area target at both true rims, with disjoint interior Cartesian patch directions."""
from collections import OrderedDict
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from harmonic_lip_coordinates import TAU,gate
import mixed_type_lip_waypoints as controls

def quadrature(edges,order):
    z,w=leggauss(order);edges=np.unique(edges);d=np.diff(edges)
    return (edges[:-1,None]+(z+1)*d[:,None]/2).ravel(),(d[:,None]*w/2).ravel()

def profile(x):
    ok=abs(x)<1.;v=np.where(ok,x,0.);a=1-v*v
    return ok*a**4,ok*(-8*v*a**3),ok*(-8*a**3+48*v*v*a*a)

class Patches:
    def __init__(self,origin,side,level):
        sp=origin.sp;self.side=side;self.piece=1+2*side;self.origin=origin
        edge=brentq(lambda y:float(controls.clock(np.array([y]))[0][0])-origin.edge,0.,.5)
        opposite=brentq(lambda y:float(controls.clock(np.array([y]))[0][0])-(controls.L-origin.edge),.5,1.)
        lo,hi=(edge,opposite) if side==0 else (1-opposite,1-edge)
        lo+=.02;hi-=.02
        self.nr=sp["area_patch_radial_count"];self.nq=sp["area_patch_angular_count"]
        self.dr=(hi-lo)/self.nr;self.da=TAU/self.nq
        self.rc=lo+(np.arange(self.nr)+.5)*self.dr
        self.qc=(np.arange(self.nq)+.5)*self.da
        self.rx=.47*self.dr;self.rq=.47*self.da
        self.band=sp["area_collar_band"]
        gx=np.r_[0,1,self.band,2*self.band,1-2*self.band,1-self.band,self.rc-self.rx,self.rc,self.rc+self.rx]
        gq=np.r_[0,TAU,self.qc-self.rq,self.qc,self.qc+self.rq]
        order=max(3,round(sp["physical_area_gauss_order"]*level))
        x,wx=quadrature(gx,order);q,wq=quadrature(gq,order)
        self.xx,self.qq=np.meshgrid(x,q,indexing="ij")
        self.weights=wx[:,None]*wq[None,:]*gate(self.xx,self.band)
    def anchors(self,t):
        x,q=np.meshgrid(self.rc,self.qc,indexing="ij")
        j=self.origin.chart(self.piece,x,q,t);n=np.cross(j[...,1,:],j[...,2,:])
        a=np.linalg.norm(n,axis=-1)
        if np.min(a)<=0 or not np.all(np.isfinite(a)):raise ArithmeticError("a genuine area patch anchor is singular")
        return n/a[...,None]
    def jet(self,x,q,directions):
        i=np.clip(np.floor((x-self.rc[0])/self.dr+.5).astype(int),0,self.nr-1)
        qq=np.mod(q,TAU);k=np.clip((qq/self.da).astype(int),0,self.nq-1)
        a=profile((x-self.rc[i])/self.rx);b=profile((qq-self.qc[k])/self.rq)
        sign=1.-2*((i+k)%2)
        e=directions[i,k]*sign[...,None]
        values=(a[0]*b[0],a[1]*b[0]/self.rx,a[0]*b[1]/self.rq,a[2]*b[0]/self.rx**2,
                      a[1]*b[1]/(self.rx*self.rq),a[0]*b[2]/self.rq**2)
        return np.stack([v[...,None]*e for v in values],axis=-2)
    def background(self,t):
        j=self.origin.chart(self.piece,self.xx,self.qq,t);u=np.cross(j[...,1,:],j[...,2,:])
        e=self.anchors(t);v=self.jet(self.xx,self.qq,e)
        delta=np.cross(j[...,1,:],v[...,2,:])+np.cross(v[...,1,:],j[...,2,:])
        rho=np.linalg.norm(u,axis=-1)
        if np.min(rho)<=0 or not np.all(np.isfinite(rho)):raise ArithmeticError("baseline area quadrature has a singular site")
        return u,delta,e

class Rooted:
    def __init__(self,origin,sp,level):
        object.__setattr__(self,"origin",origin);object.__setattr__(self,"enabled",False)
        object.__setattr__(self,"patches",[Patches(origin,i,level) for i in (0,1)])
        object.__setattr__(self,"roots",{});object.__setattr__(self,"root_failures",{})
        object.__setattr__(self,"pilot",{});object.__setattr__(self,"targets",[None,None])
    def __getattr__(self,k):return getattr(self.origin,k)
    def __setattr__(self,k,v):
        if k in self.__dict__:object.__setattr__(self,k,v)
        else:setattr(self.origin,k,v)
    def freeze(self,targets=None):
        self.roots.clear();self.root_failures.clear();self.pilot.clear()
        if targets is not None:self.targets=list(targets)
        else:
            out=[];times=np.linspace(0,1,self.sp["area_target_pilot_phases"])
            for i,P in enumerate(self.patches):
                values=[];bad=[]
                for t in times:
                    try:
                        U,_,_=P.background(float(t));values.append(float(np.sum(P.weights*np.linalg.norm(U,axis=-1))))
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:bad.append(dict(phase=float(t),error=str(e)))
                # One static target from all returned physical pilots. Unavailable
                # phases remain separate real domain failures on every later call.
                target=(1+self.sp["area_target_slack"][self.family])*max(values) if values else None
                out.append(target);self.pilot[str(i)]=dict(requested=len(times),returned=len(values),failures=bad,
                    smallest=min(values) if values else None,largest=max(values) if values else None,frozen_target=target)
            self.targets=out
        self.enabled=True
        return self.targets
    def root(self,side,t):
        key=side,float(t)
        if key in self.root_failures:raise ArithmeticError(self.root_failures[key])
        if key in self.roots:return self.roots[key]
        try:
            P=self.patches[side];target=self.targets[side]
            if target is None:raise ArithmeticError("this actual lip has no represented target-setting phase")
            U,V,E=P.background(t);W=P.weights
            def fun(s):
                cur=U+s*V;b=np.linalg.norm(cur,axis=-1)
                d=np.sum(cur*V,axis=-1)/np.maximum(b,1.e-300)
                return float(np.sum(W*b)-target),float(np.sum(W*d))
            f0,g0=fun(0.);v=float(np.sum(W*np.linalg.norm(V,axis=-1)))
            if not v>0:raise ArithmeticError("the physical area actuator has zero weighted cross variation")
            if f0>0 and g0>=0:raise ArithmeticError("the fixed whole-lip target is below this monotone positive branch")
            area0=f0+target
            # A(hi) >= hi*v-A(0). Bracket above both A(0) and target so
            # that a negative initial slope also brackets its convex minimum.
            hi=(area0+max(area0,target))/v+1.e-9
            while np.isfinite(hi):
                fhi,ghi=fun(hi)
                if fhi>=0 and (g0>=0 or ghi>0):break
                hi*=2
            if not np.isfinite(hi):raise ArithmeticError("no finite increasing-branch area bracket")
            low=0.
            if g0<0:
                low=brentq(lambda s:fun(s)[1],0,hi,xtol=2.e-14)
                if fun(low)[0]>0:raise ArithmeticError("frozen area target is below the physical convex minimum")
            s=brentq(lambda value:fun(value)[0],low,hi,xtol=2.e-14)
            gap,der=fun(s)
            if not der>0:raise ArithmeticError("frozen area target has no strictly increasing regular root")
            newnorm=np.linalg.norm(U+s*V,axis=-1)
            x=P.xx;q=P.qq;j=P.jet(x,q,E);support=np.linalg.norm(j[...,0,:],axis=-1)>0
            normal=j[...,0,:]/np.maximum(np.linalg.norm(j[...,0,:],axis=-1)[...,None],1.e-300)
            lower=float(np.min(abs(np.sum(normal*U,axis=-1))[support]/np.linalg.norm(U,axis=-1)[support]))
            facts=dict(phase=float(t),target=target,prior_weighted_area=f0+target,amplitude=float(s),physical_weighted_area=gap+target,
                 signed_area_residual=gap,weighted_area_derivative=der,weighted_cross_cost=v,
                 minimum_sampled_projected_normal_absolute=lower,minimum_corrected_sampled_density=float(np.min(newnorm)),
                 target_above_baseline=bool(f0<0),continuum_between_node_area_error=None)
            self.roots[key]=(s,E,facts);return self.roots[key]
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            self.root_failures[key]=str(exc);raise
    def chart(self,piece,x,q,t):
        j=self.origin.chart(piece,x,q,t)
        if not self.enabled or piece in (0,2):return j
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));side=(piece-1)//2
        P=self.patches[side]
        active=(x>P.rc[0]-P.rx)&(x<P.rc[-1]+P.rx)
        if not np.any(active):return j
        s,e,_=self.root(side,t)
        return j+s*P.jet(x,q,e)
    def grid(self,side,x,q,t):return self.chart(1+2*side,*np.meshgrid(x,q,indexing="ij"),t)
    def read_pairs(self,x,q,t):
        x,q=np.broadcast_arrays(np.asarray(x),np.asarray(q));v=np.mod(x,4.);out=np.empty(x.shape+(6,3))
        for i in range(4):
            which=v.astype(int)==i
            if np.any(which):out[which]=self.chart(i,v[which]-i,q[which],t)
        return out
    read=read_pairs
