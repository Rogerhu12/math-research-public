"""Half-turn parity potentials on one immutable metric; exact clamped angular moments and finite spoke angles."""
import numpy as np
from scipy.interpolate import CubicSpline, CubicHermiteSpline
import codazzi_global_potential as core
import codazzi_world_development as world


FAMILIES={"kernel-balance":"balanced-rays","diameter-closure":"collar-rays","shape-conditioned":"valley-rays"}


class Potential(core.Space):
    def controls(self):
        # Positive m=w exp(q) is an independent variable. The complete mean
        # Gauss residual is solved together with every other even harmonic.
        return None


def count(sp):
    return core.nword(sp)+sp["cells"]-1


def init(sp,design,u):
    return np.r_[core.coeff0(sp,design,u),np.zeros(sp["cells"]-1)]


def prolong(z,old,new):
    n=core.nword(old);x=np.linspace(0,core.L,4*new["cells"]+29)
    q=np.linalg.lstsq(core.spline(new["cells"])(x),core.spline(old["cells"])(x)@z[n:],rcond=1e-13)[0]
    return np.r_[core.prolong(z[:n],old,new),q]


def right(v,x):
    return -core.cum(v[::-1],-x[::-1])[::-1]


def collect(raw,s,n):
    v,vx,b=raw
    return s.eta[:,None]*(v+vx),b,-v*n,v


class Basis:
    def __init__(self,mat,sp,family):
        self.s=s=Potential(mat,sp,FAMILIES[family]);self.mat=mat;self.sp=sp;self.fam=family
        self.base=core.nword(sp);self.size=count(sp)
        self.axis=np.r_[np.tile(np.arange(1,sp["modes"]+1),sp["cells"]-1),2,3]
        self.odd=np.flatnonzero(self.axis%2==1)
        self.even=np.flatnonzero(self.axis%2==0)
        self.rm=core.spline(sp["cells"])(s.x);self.rmx=core.spline(sp["cells"])(s.x,nu=1)
        self.ids=ids=np.unique(np.r_[np.linspace(0,len(s.x)-1,sp["radial_train"],dtype=int),
            np.searchsorted(s.x,np.log(mat.patch.grain()/core.A))]).astype(int)
        self.phi=phi=(np.arange(sp["angular_train"])+.23)*2*np.pi/sp["angular_train"]
        self.P=len(ids)*len(phi)
        self.cols=np.empty((6,self.P,self.base))
        self.ell=np.empty(self.base);self.spoke=np.empty((len(s.x),self.base))
        n=s.n;co=np.cos(n[:,None]*phi);si=np.sin(n[:,None]*phi)
        for j in range(self.base):
            unit=np.zeros(self.base);unit[j]=1.
            raw=s.raw(unit);raw[:,:,n%2!=self.axis[j]%2]=0.
            a,b,y,v=collect(raw,s,n)
            self.spoke[:,j]=v.sum(axis=1)+right(v.sum(axis=1),s.x)
            self.ell[j]=np.trapz(v.sum(axis=1),s.x)
            ar,br,yr=a[ids],b[ids],y[ids]
            self.cols[:,:,j]=np.stack([q.ravel() for q in (ar@co,br@co,yr@si,
                -(ar*n)@si,-(br*n)@si,(yr*n)@co)])
        scale=np.sqrt(np.mean(self.cols[0]**2+self.cols[1]**2+2*self.cols[2]**2,axis=0)+1e-8)
        self.pe=int(self.even[np.argmax(abs(self.ell[self.even])/scale[self.even])])
        self.po=int(self.odd[np.argmax(abs(self.ell[self.odd])/scale[self.odd])])
        if min(abs(self.ell[self.pe]),abs(self.ell[self.po]))<1e-12:
            raise ArithmeticError("no physically active, clamped spoke-angle control in the trial")
        self.fe=self.even[self.even!=self.pe];self.fo=self.odd[self.odd!=self.po]
        self.de=self.null_columns(self.fe,self.pe)
        self.do=self.null_columns(self.fo,self.po)
        self.dP=np.einsum("spi,ij->spj",self.cols,self.de,optimize=True)
        self.dQ=np.einsum("spi,ij->spj",self.cols,self.do,optimize=True)
        self.Xe=self.spoke@self.de;self.Xo=self.spoke@self.do

    def null_columns(self,ids,pivot):
        D=np.zeros((self.base,len(ids)));D[ids,np.arange(len(ids))]=1.
        D[pivot]=-self.ell[ids]/self.ell[pivot]
        return D

    def mean(self,z,derivative=False):
        s=self.s;q=self.rm@z[self.base:];qx=self.rmx@z[self.base:]
        tq=np.tanh(q);sq=1-tq*tq
        exp=np.exp(.74*tq);m=s.w*exp;mx=s.wx*exp+.74*m*sq*qx
        if not derivative:return m,mx
        dm=.74*(m*sq)[:,None]*self.rm
        dmx=(.74*sq*mx-.74*2*m*tq*sq*qx)[:,None]*self.rm+(.74*m*sq)[:,None]*self.rmx
        return m,mx,dm,dmx

    def state(self,z,theta):
        s=self.s;m,mx=self.mean(z)
        target_even=np.trapz(s.ex*(m-s.w),s.x)
        ce=self.de@z[self.fe];co=self.do@z[self.fo]
        ce[self.pe]+=target_even/self.ell[self.pe];co[self.po]+=theta/self.ell[self.po]
        expand=lambda v:np.repeat(v[self.ids],len(self.phi))
        P=np.einsum("spi,i->sp",self.cols,ce);O=np.einsum("spi,i->sp",self.cols,co)
        P[0]+=expand(mx);P[1]+=expand(m)
        pe=np.arcsin(s.w)+s.e*(m-s.w)-right(s.ex*(m-s.w),s.x)+self.spoke@ce;po=self.spoke@co
        return dict(P=P,O=O,ce=ce,co=co,m=m,mx=mx,pe=pe,po=po,
              even_theta=float(-pe[0]),odd_theta=float(-po[0]),analytic_odd_functional=float(self.ell@co),
              even_angle_row=float(self.ell@ce-target_even),odd_angle_row=float(self.ell@co-theta))

    def even_direction(self,z):
        s=self.s;_,_,dm,dmx=self.mean(z,True)
        weight=np.trapz(s.ex[:,None]*dm,s.x,axis=0)/self.ell[self.pe]
        D=self.cols[:,:,self.pe,None]*weight
        D[0]+=np.repeat(dmx[self.ids],len(self.phi),axis=0)
        D[1]+=np.repeat(dm[self.ids],len(self.phi),axis=0)
        X=s.e[:,None]*dm-right(s.ex[:,None]*dm,s.x)+self.spoke[:,self.pe,None]*weight
        return np.concatenate((self.dP,D),axis=2),np.column_stack((self.Xe,X))

    def frozen(self,z,theta,max_tail):
        state=self.state(z,theta);s=self.s;hi=world.extended(s,max_tail);n=hi.n
        vE=hi.raw(state["ce"]);vO=hi.raw(state["co"])
        vE[:,:,n%2==1]=0.;vO[:,:,n%2==0]=0.
        def four(v):
            return collect(v,hi,n)[:3]
        a,b,y=four(vE+vO)
        ah=np.column_stack((state["mx"]-s.wx,a));bh=np.column_stack((state["m"]-s.w,b))
        yh=np.column_stack((0*s.w,y))
        field=object.__new__(world.Frozen);field.s=s;field.z=z.copy();field.op=state
        field.n=np.arange(max_tail+1);field.max_tail=max_tail
        field.aspl=CubicSpline(s.x,ah,axis=0)
        field.bspl=CubicHermiteSpline(s.x,bh,ah+s.e[:,None]*yh*field.n,axis=0)
        field.yspl=CubicHermiteSpline(s.x,yh,-s.e[:,None]*ah*field.n-yh,axis=0)
        even_raw=s.raw(state["ce"]);odd_raw=s.raw(state["co"])
        for data,parity in ((even_raw,0),(odd_raw,1)):data[:,:,s.n%2!=parity]=0.
        moments=np.trapz(s.kernel*(even_raw[0]+odd_raw[0]),s.x,axis=0)
        field.spoke_statistics=dict(even_lift_angle=state["even_theta"],odd_lift_angle=state["odd_theta"],
            exact_potential_angle_rows=[state["even_angle_row"],state["odd_angle_row"]],
            maximum_rim_moment=float(np.max(abs(moments))),
            even_potential_tail=s.tail_enclosure(state["ce"]),odd_potential_tail=s.tail_enclosure(state["co"]))
        return field
