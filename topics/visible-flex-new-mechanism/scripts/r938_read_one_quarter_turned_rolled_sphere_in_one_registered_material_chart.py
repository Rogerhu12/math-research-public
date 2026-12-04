"""One registered finite model of both rolled disks and the quarter-turned bridge.

Every derivative supplied to metric, curvature and chord readouts differentiates
the same finite position.  Tensor splines describe the free field only.  The
actual disk collar uses its Cartesian generating curve all the way to the pole.
"""
import hashlib
import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly, CubicSpline, make_interp_spline
from scipy.optimize import root
from scipy.special import comb, expit

PI = np.pi
HALF = PI / 2
R = .46
H = 1.035
TURN = .32
BALL = 1.555
GX, GW = leggauss(24)


# C² piecewise quintic realization of the prescribed smooth Q, sharing a
# single antiderivative between roll, ramp and clock. Reflection is imposed.
def smooth_table():
    x=np.linspace(0,.5,257)
    q=np.zeros_like(x); d=q.copy(); dd=q.copy()
    y=x[1:]
    q[1:]=expit(1/(1-y)-1/y)
    m=(1/y**2+1/(1-y)**2)
    d[1:]=q[1:]*(1-q[1:])*m
    dd[1:]=d[1:]*(1-2*q[1:])*m+q[1:]*(1-q[1:])*(2/(1-y)**3-2/y**3)
    return BPoly.from_derivatives(np.r_[x,1-x[-2::-1]],
                                 np.stack([np.r_[q,1-q[-2::-1]],np.r_[d,d[-2::-1]],np.r_[dd,-dd[-2::-1]]],1))


QTABLE=smooth_table()
QINT=QTABLE.antiderivative()


def step(x):
    return QTABLE(np.clip(x,0,1))


def step_derivatives(x):
    y=np.clip(x,0,1)
    return [QTABLE(y,nu=i) for i in range(3)]


def int_step(x):
    return QINT(np.clip(x,0,1))-QINT(0.)+np.maximum(x-1,0.)


def window(x, a, b, scale):
    return step((x-a)/scale)*step((b-x)/scale)


def cutoff(x, a, b):
    v, d, dd = step_derivatives((x-a)/(b-a))
    return np.array([1-v, -d/(b-a), -dd/(b-a)**2])


def integrate(fun, a, b):
    a, b = np.broadcast_arrays(a, b)
    x = (a[..., None]+b[..., None]+(b-a)[..., None]*GX)/2
    return (b-a)*np.sum(fun(x)*GW, axis=-1)/2


def plain(x):
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)):
        return [plain(v) for v in x]
    if isinstance(x, np.ndarray):
        return plain(x.tolist())
    if isinstance(x, np.generic):
        return plain(x.item())
    if isinstance(x, float) and not math.isfinite(x):
        return None
    return x


def write_json(path, data):
    path.write_text(json.dumps(plain(data), allow_nan=False, separators=(',', ':')))


class Disk:
    def __init__(self):
        def angle(v):
            return .004/R*int_step((v-.004)/.004)
        t = np.linspace(.004, .008, 33)
        ang = angle(t)
        speed = step((t-.004)/.004)/R
        self.rolls = []
        self.primitive = []
        for f, fp, initial in ((np.cos, lambda x: -np.sin(x), .004),
                              (np.sin, np.cos, 0.)):
            y = np.r_[initial, initial+np.cumsum(integrate(lambda v: f(angle(v)), t[:-1], t[1:]))]
            self.rolls.append(BPoly.from_derivatives(t, np.stack([y, f(ang), fp(ang)*speed], 1)))
            self.primitive.append(y[-1])

    def curve(self, a):
        v = np.abs(a)
        theta = (v-.006)/R
        end = .002/R
        triples = []
        for i, poly in enumerate(self.rolls):
            if i == 0:
                high = [self.primitive[i]+R*(np.sin(theta)-np.sin(end)),
                        np.cos(theta), -np.sin(theta)/R]
                low = [v, np.ones_like(v), np.zeros_like(v)]
            else:
                high = [self.primitive[i]+R*(np.cos(end)-np.cos(theta)),
                        np.sin(theta), np.cos(theta)/R]
                low = [np.zeros_like(v)]*3
            ans = []
            for n in range(3):
                val = np.where(v<=.004, low[n], np.where(v>=.008, high[n],
                               poly(np.clip(v, .004, .008), nu=n)))
                if (i == 0) == (n % 2 == 0):
                    val = val*np.sign(a)
                ans.append(val)
            triples.append(ans)
        return triples

    def surface(self, s, u, north, edge=0):
        # s is physical bridge arclength. Inside either disk r is Cartesian polar radius.
        rr = (1+s if north else 1+edge-s)[:, None]
        d = 1 if north else -1
        cu, su = np.cos(u)[None, :], np.sin(u)[None, :]
        if not north:
            cu, su = su, cu
        a = rr*cu
        b = rr*su
        au, bu = ((-b, a) if north else (b, -a))
        au_s, bu_s = ((-d*su, d*cu) if north else (d*su, -d*cu))
        (c, ca, caa), (z, za, zaa) = self.curve(a)
        aa = d*cu
        zeros = np.zeros_like(a)
        sc = np.ones_like(a)
        def vec(x,y,v):
            return np.stack(np.broadcast_arrays(x,y,v), -1)
        if north:
            F, G, F1, F2 = vec(c,b,H-z),vec(0*sc,sc,0*sc),vec(ca,zeros,-za),vec(caa,zeros,-zaa)
        else:
            F, G, F1, F2 = vec(b,c,-H+z),vec(sc,0*sc,0*sc),vec(zeros,ca,za),vec(zeros,caa,zaa)
        return np.array([F, F1*aa[...,None]+G*(d*su)[...,None],
                         F1*au[...,None]+G*bu[...,None],
                         F2*(aa**2)[...,None], F2*(aa*au)[...,None]+F1*au_s[...,None]+G*bu_s[...,None],
                         F2*(au**2)[...,None]-F1*a[...,None]-G*b[...,None]])

    def axis(self, s, edge, north, i):
        # (u jet, s jet, radial row, xyz). Axis donor jets to two more radial orders.
        rr = 1+s if north else 1+edge-s
        k = 1 if north else -1
        rolled = (north and i == 0) or (not north and i == 1)
        a = (rr-.006)/R
        signz = 1 if north else -1
        def triple(x, dx, dd):
            return np.stack(np.broadcast_arrays(x, k*dx, dd))
        zero = np.zeros((3,len(s)))
        rj = triple(rr, 1., 0.)
        if rolled:
            (c,ca,caa),(z,za,zaa) = self.curve(rr)
            xr = triple(c,ca,caa)
            zh = signz*triple(H-z,-za,-zaa)
            xuu = triple(-rr*np.cos(a), -np.cos(a)+rr*np.sin(a)/R,
                         2*np.sin(a)/R+rr*np.cos(a)/R**2)
            zuu = signz*triple(rr*np.sin(a), np.sin(a)+rr*np.cos(a)/R,
                               2*np.cos(a)/R-rr*np.sin(a)/R**2)
        else:
            xr, zh, xuu, zuu = rj, triple(signz*H*np.ones_like(rr),0.,0.), -rj, zero
        if i == 0:
            return np.array([np.stack([xr,zero,zh],-1),np.stack([zero,rj,zero],-1),
                             np.stack([xuu,zero,zuu],-1)])
        return np.array([np.stack([zero,xr,zh],-1),np.stack([-rj,zero,zero],-1),
                         np.stack([zero,xuu,zuu],-1)])

    def rim_height(self, phi):
        # Strict azimuth monotonicity gives the true material angle at this spatial azimuth.
        lo, hi = np.zeros_like(phi), np.full_like(phi, HALF)
        for _ in range(50):
            u = (lo+hi)/2
            c = self.curve(np.cos(u))[0][0]
            left = np.sin(u)*np.cos(phi)<c*np.sin(phi)
            lo, hi = np.where(left,u,lo), np.where(left,hi,u)
        return H-self.curve(np.cos((lo+hi)/2))[1][0]

def jmul(a,b):
    return np.array([a[0]*b[0],a[1]*b[0]+a[0]*b[1],
                     a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]])


def jinv(a):
    return np.array([1/a[0],-a[1]/a[0]**2,2*a[1]**2/a[0]**3-a[2]/a[0]**2])


def jstep(s,ds):
    v,d,dd=step_derivatives(s)
    return np.array([v,d*ds,dd*ds**2])


def jwindow(s,a,b,w):
    return jmul(jstep((s-a)/w,1/w),jstep((b-s)/w,-1/w))


# P'_1, P'_2 are zero-integral turn-rate corrections.  Primitives expressed
# about the endpoint avoid catastrophic cancellation near the genuine join.
# At y=1 the first has (P,P',P'',P''')=(0,0,1,0), the second (0,0,0,1).
_POLYS=(np.polynomial.Polynomial([0,0,.5])*np.polynomial.Polynomial([1,1])**4*np.polynomial.Polynomial([1,-4]),
        np.polynomial.Polynomial([0,0,0,1/6])*np.polynomial.Polynomial([1,1])**4)
_DERIVS=[[q.deriv(k) for k in range(4)] for q in _POLYS]


class Meridian:
    def __init__(self, disk, cfg):
        self.disk = disk
        self.germ, self.ramp = cfg["true_axis_germ"], cfg["axis_ramp"]
        c, z = [row[0] for row in disk.curve(np.array(1.))]
        self.top = np.array([c, H-z])
        self.q = np.array([1.-c, 2*H-z])
        self.t0 = HALF-(1-.006)/R
        self.t1 = -HALF
        self.delta = self.t0-self.t1

        def residual(v):
            cuts, pars = self.pieces(*v)
            return np.array([np.sum(integrate(lambda s:f(self.heading(s, cuts, pars)[0]),
                                               cuts[:-1], cuts[1:])) for f in (np.sin,np.cos)])-self.q
        sol = root(residual, [1.52,.235], tol=1.e-12)
        if np.linalg.norm(residual(sol.x))>1e-11:
            raise ValueError(("axis displacement",sol.message,sol.x))
        self.j, self.dwell = sol.x
        self.cuts, self.pars = self.pieces(*sol.x)
        self.L = self.cuts[-1]
        self.disp = residual(sol.x)
        l = self.L
        extras = [.10,.12,.38,.40,l/2-.155,l/2-.145,l/2-.135,l/2+.135,l/2+.145,l/2+.155]
        cc = np.unique(np.r_[self.cuts,l-self.cuts,extras,l-np.array(extras)])
        cc = cc[(cc>=0)&(cc<=l)]
        cc = cc[np.r_[True,np.diff(cc)>1e-11]]
        cc[0],cc[-1] = 0.,l
        self.breaks = cc
        # Every ramp and original heading piece gets its own knots, including its reflection.
        nodes = np.unique(np.concatenate([np.linspace(x,y,max(9,1+int(np.ceil((y-x)/.004))))
                                          for x,y in zip(cc[:-1],cc[1:])]))
        self.nodes = nodes
        th, n = self.angle(nodes)
        pos = []
        for f in (np.sin,lambda t:-np.cos(t)):
            ds = integrate(lambda x:f(self.angle(x)[0]), nodes[:-1],nodes[1:])
            pos.append(np.r_[0,np.cumsum(ds)])
        pos = np.stack(pos,-1)+self.top
        t = np.stack([np.sin(th),-np.cos(th)],-1)
        normal = np.stack([np.cos(th),np.sin(th)],-1)
        self.axis = BPoly.from_derivatives(nodes,np.stack([pos,t,n[:,None]*normal],1))
        self.hnodes=np.unique(np.r_[nodes[nodes<l/2],l/2])
        a,b=self.hnodes[:-1],self.hnodes[1:]
        f16,w16=self.integral_parts(a,b,16)
        f24,w24=self.integral_parts(a,b,24)
        self.coefW=(1+f24.sum())/w24.sum()
        self.quad_diff=[float(np.sum(np.abs(f16-f24))),float(np.sum(np.abs(w16-w24)))]
        V=f24-self.coefW*w24
        moment=integrate(lambda q:q*self.density(q),a,b)
        self.cum0=np.r_[0.,np.cumsum(V)]
        self.cum1=np.r_[0.,np.cumsum(moment)]
        self.turn_bounds=[float(np.min(n)),float(np.max(n))]
        self.mid_v_unrounded=1+self.cum0[-1]

    def parts(self,s):
        l=self.L
        n=self.angle(s)[1];m=self.angle(l-s)[1]
        f=.65*(window(s,.1,.4,.02)+window(l-s,.1,.4,.02))
        f+=1e-6*step((np.abs(s-l/2)-.145)/.01)*n**2*m**2
        return f,window(s,l/2-.145,l/2+.145,.01)

    def integral_parts(self,a,b,order):
        nodes,weights=leggauss(order)
        x=(a[:,None]+b[:,None]+(b-a)[:,None]*nodes)/2
        return [np.sum(z*weights,axis=1)*(b-a)/2 for z in self.parts(x)]

    def density(self,s):
        f,w=self.parts(s)
        return f-self.coefW*w

    def pieces(self,j,m):
        d,h,t0,t1,D = self.germ,self.ramp,self.t0,self.t1,self.delta
        # Ramp of width h/midpoint-valued mean matches the lost angular duration.
        ta = (h/(TURN*D))/(1+np.sqrt(1+.4*h/(TURN*D)))
        loss = (h/(TURN*D))/(1.2+np.sqrt(1.44-.4*h/(TURN*D)))
        tb = 1-loss
        n0,n1 = [-1/(TURN*(1+.2*x)) for x in (ta,tb)]
        pre = t0-d/R+h*(-1/R+1/TURN)/2
        last_turn = j-D-t1
        seg = [(d,-1/R,-1/R),(h,-1/R,1/TURN),
               ((j-pre)*TURN-h/2,1/TURN,1/TURN),(h,1/TURN,0.),(m,0.,0.),
               (h,0.,n0),(TURN*D*((tb+.1*tb**2)-(ta+.1*ta**2)),ta,None),
               (h,n1,0.),(m,0.,0.),(h,0.,-1/TURN),
               (last_turn*TURN-h,-1/TURN,-1/TURN),(h,-1/TURN,0.),(d,0.,0.)]
        cuts=[0.]
        pars=[]
        a=t0
        for width,k0,k1 in seg:
            if width<=0: raise ValueError("nonpositive turn segment")
            pars.append((a,k0,k1,width))
            cuts.append(cuts[-1]+width)
            a += -D*(tb-ta) if k1 is None else width*(k0+k1)/2
        return np.array(cuts),pars

    def central_ramp(self,j,x,cuts,pars,orders):
        incoming=j==5
        direction=1 if incoming else -1
        width=pars[j][3]
        c=.4/(TURN*self.delta)
        vt=(1+.2*pars[6][1])**2+(0. if incoming else c*(cuts[7]-cuts[6]))
        d1=.5*c/(TURN*vt**1.5)
        d2=-.75*c*c/(TURN*vt**2.5)
        coeff=(direction*width*d1,width**2*d2)
        arg=(x/width-1) if incoming else (-x/width)
        # order 0: heading; orders 1..3: turn rate, and its first two derivatives.
        return [sum(coeff[m]*_DERIVS[m][k](arg) for m in range(2))
                *(direction*width)**(1-k) for k in orders]

    def heading(self,s,cuts,pars):
        ix = np.clip(np.searchsorted(cuts,s,side='right')-1,0,len(pars)-1)
        a,n = np.empty_like(s,dtype=float),np.empty_like(s,dtype=float)
        for j,(a0,k0,k1,h) in enumerate(pars):
            take=ix==j
            x=s[take]-cuts[j]
            if k1 is None:
                d=.4*x/(TURN*self.delta)
                P=1+.2*k0
                inc=(2*x/(TURN*self.delta))/(np.sqrt(P**2+d)+P)
                a[take]=a0-self.delta*inc
                n[take]=-1/(TURN*(P+.2*inc))
            else:
                a[take]=a0+k0*x+(k1-k0)*h*int_step(x/h)
                n[take]=k0+(k1-k0)*step(x/h)
                if j in (5,7) and len(x):
                    da,dn=self.central_ramp(j,x,cuts,pars,(0,1))
                    a[take]+=da
                    n[take]+=dn
        return a,n

    def angle(self,s):
        return self.heading(np.asarray(s),self.cuts,self.pars)

    def rate_jet(self,s):
        j=np.clip(np.searchsorted(self.cuts,s,side='right')-1,0,len(self.pars)-1)
        out=np.zeros((3,len(s)))
        for k,(_,k0,k1,h) in enumerate(self.pars):
            m=j==k;x=s[m]-self.cuts[k]
            if k1 is None:
                v=(1+.2*k0)**2+.4*x/(TURN*self.delta)
                c=.4/(TURN*self.delta)
                out[:,m]=[-1/TURN/np.sqrt(v),.5*c/TURN/v**1.5,-.75*c*c/TURN/v**2.5]
            else:
                out[:,m]=(k1-k0)*jstep(x/h,1/h)
                out[0,m]+=k0
                if k in (5,7) and len(x):
                    out[:,m]+=np.array(self.central_ramp(k,x,self.cuts,self.pars,(1,2,3)))
        return out

    def metric(self,s):
        s=np.asarray(s)
        x=np.minimum(s,self.L-s)
        idx=np.clip(np.searchsorted(self.hnodes,x,side='right')-1,0,len(self.hnodes)-2)
        a=self.hnodes[idx]
        xq=(a[...,None]+x[...,None]+(x-a)[...,None]*GX)/2
        weighted=self.density(xq)*GW*(x-a)[...,None]/2
        f=self.cum0[idx]+np.sum(weighted,axis=-1)
        moment=self.cum1[idx]+np.sum(weighted*xq,axis=-1)
        return (1+x+x*f-moment,np.sign(self.L/2-s)*(1+f),self.density(x))

    def target_components(self,s,i):
        p,v,acc=self.metric(s);l=self.L
        nj=self.rate_jet(s);mj=self.rate_jet(l-s);mj[1]*=-1
        outer=.65*(jwindow(s,.10,.40,.02)+jwindow(s,l-.40,l-.10,.02))
        W=jwindow(s,l/2-.145,l/2+.145,.01)
        chi=jstep((np.abs(s-l/2)-.145)/.01,np.sign(s-l/2)/.01)
        pi=np.array([p,v,acc])
        full=outer+1.e-6*jmul(chi,jmul(jmul(nj,nj),jmul(mj,mj)))-self.coefW*W
        vi=np.array([v,acc,full[1]])
        ni,no=(nj,mj) if i==0 else (mj,nj)
        numer=self.coefW*W-outer
        safe=ni.copy()
        tiny=np.abs(ni[0])<.01
        if np.any(np.abs(numer[:,tiny])>1.e-12): raise ValueError("angular curvature division support")
        safe[:,tiny]=np.array([[1.],[0.],[0.]])
        ell=jmul(jinv(pi),jmul(numer,jinv(safe))-1.e-6*jmul(chi,jmul(ni,jmul(no,no))))
        tt=self.angle(s if i==0 else l-s)[0]
        t1=ni[0]*(-1 if i else 1)
        t2=ni[1]*(-1 if i else 1)
        sn,cs=np.sin(tt),np.cos(tt)
        sj=np.array([sn,cs*t1,cs*t2-sn*t1**2])
        cj=np.array([cs,-sn*t1,-sn*t2-cs*t1**2])
        T=[sj if not i else -sj,-cj]
        N=[cj,sj if not i else -sj]
        return np.stack([-jmul(jmul(pi,vi),T[k])+jmul(jmul(jmul(pi,pi),ell),N[k])
                         for k in range(2)],axis=-1)

    def edges(self,s,i):
        p,v,acc=self.metric(s)
        target=self.target_components(s,i)
        vals=[]
        for d in range(3):
            x,z = (self.axis(s if i==0 else self.L-s,nu=d) * ((-1)**(i*d))).T
            z=z*((-1)**i)
            zero=np.zeros_like(x)
            a,b=target[d].T
            rad=(p,v,acc)[d]
            if i==0:
                rows=[[x,zero,z],[zero,rad,zero],[a,zero,b]]
            else:
                rows=[[zero,x,z],[-rad,zero,zero],[zero,a,b]]
            vals.append(np.stack([np.stack(row,-1) for row in rows]))
        return np.swapaxes(np.array(vals),0,1)


def strips(u,m,which):
    """Integral from zero to u of cos^(2m) or sin^(2m)."""
    base=comb(2*m,m)/4.**m
    z=base*u
    for k in range(1,m+1):
        z += ((-1)**(which*k))*comb(2*m,m-k)/4.**m*np.sin(2*k*u)/k
    return z, base


def reflected(x):
    return np.arctan2(np.abs(np.sin(x)),np.abs(np.cos(x)))


class World:
    def __init__(self,axis,cfg,model):
        self.axis,self.disk,self.L=axis,axis.disk,axis.L
        self.cfg,self.model=cfg,model
        self.rwidth=model["donor_transition"]
        self.angwidth=model["axis_width"]
        self.hcore=axis.germ/3
        phi_grid=np.linspace(0,HALF,cfg["spatial_quadrant_nodes"])
        self.uf=np.arange(cfg["seed_fourier_nodes"])*2*PI/cfg["seed_fourier_nodes"]
        q=reflected(self.uf)
        ips0,ci=strips(q,32,0)
        ips1,_=strips(q,32,1)
        e=axis.germ
        extra=np.linspace(0,e,33)
        arr=np.sort(np.r_[axis.nodes,extra,self.L-extra])
        base_nodes=arr[np.r_[True,np.diff(arr)>1e-12]]
        base_nodes[-1]=self.L
        x,z=axis.axis(base_nodes).T
        y,zz=axis.axis(self.L-base_nodes).T
        zz=-zz
        p=axis.metric(base_nodes)[0]
        k0,k1=p/x,p/y
        mid=(1-ci*(k0+k1))/(1-2*ci)
        if min(mid)<=0: raise ValueError("nonpositive angular clock")
        phi=k0[:,None]*ips0+k1[:,None]*ips1+mid[:,None]*(q-ips0-ips1)
        # Fixed-physical-azimuth donor radial velocity.  Each inverse uses
        # the positive signed polar Jacobian of the actual rolled section.
        def azdonor(rad,az):
            rr,ag=np.broadcast_arrays(rad[:,None],az[None,:])
            lo,hi=np.zeros_like(rr),np.full_like(rr,HALF)
            for _ in range(50):
                u=(lo+hi)/2
                aa=rr*np.cos(u);bb=rr*np.sin(u)
                c=self.disk.curve(aa)[0][0]
                small=bb*np.cos(ag)<c*np.sin(ag)
                lo,hi=np.where(small,u,lo),np.where(small,hi,u)
            u=(lo+hi)/2
            cu,su=np.cos(u),np.sin(u)
            aa,bb=rr*cu,rr*su
            (c,ca,_),(d,da,_)=self.disk.curve(aa)
            jac=c*aa+bb**2*ca
            if np.min(jac)<.01: raise ValueError("lost rolled donor azimuth")
            ur=-(c*su-bb*ca*cu)/jac
            return np.hypot(c,bb),H-d,-da*(cu-bb*ur)
        radius0,top,_=azdonor(np.ones(1),phi_grid)
        bottom=-top[:,::-1]
        delta=top-bottom
        a=np.cos(phi_grid)[None,:]**2
        b0=-axis.axis(base_nodes,nu=1)[:,1]/(z[0]-z[-1])
        b1=-axis.axis(self.L-base_nodes,nu=1)[:,1]/(zz[0]-zz[-1])
        baseline=a*b0[:,None]+(1-a)*b1[:,None]
        err=np.zeros_like(baseline)
        azdon=[]
        for north in (True,False):
            local=base_nodes if north else self.L-base_nodes
            take=local<=e+1e-10
            az=phi_grid if north else HALF-phi_grid
            rho,height,rate=azdonor(1+local[take],az)
            wh=cutoff(local[take],e*.16,e*.48)[0][:,None]
            err[take]+=wh*(-rate/delta-baseline[take])
            azdon.append((take,rho,height if north else -height,local))
            rr=1+local[take,None]
            ca=self.disk.curve(rr*(np.cos(q) if north else np.sin(q)))[0][0]
            angle=(np.arctan2(rr*np.sin(q),ca) if north else np.arctan2(ca,rr*np.cos(q)))
            wc=cutoff(local[take],e*.48,e*.90)[0][:,None]
            phi[take]=(1-wc)*phi[take]+wc*angle
        ec=CubicSpline(base_nodes,err,axis=0).antiderivative()
        primitive=ec(base_nodes)-ec(0.)
        dw=step((base_nodes-self.L/2+.03)/.06)
        dz0=(z[0]-z)/(z[0]-z[-1]);dz1=(zz[0]-zz)/(zz[0]-zz[-1])
        height=top-delta*(a*dz0[:,None]+(1-a)*dz1[:,None]+primitive-dw[:,None]*primitive[-1])
        ratio=a*(x/np.sqrt(BALL**2-z**2))[:,None]+(1-a)*(y/np.sqrt(BALL**2-zz**2))[:,None]
        for take,rh,zh,local in azdon:
            wr=cutoff(local[take],e*.52,e*.94)[0][:,None]
            ratio[take]=(1-wr)*ratio[take]+wr*rh/np.sqrt(BALL**2-zh**2)
        rho=ratio*np.sqrt(BALL**2-height**2)
        phi=np.clip(phi,0,HALF)
        def lookup(table):
            spline=CubicSpline(phi_grid,table,axis=1,bc_type='clamped')
            idx=np.clip(np.searchsorted(phi_grid,phi,side='right')-1,0,len(phi_grid)-2)
            u0=phi-phi_grid[idx]
            cols=np.arange(len(table))[:,None]
            return ((spline.c[0][idx,cols]*u0+spline.c[1][idx,cols])*u0+
                    spline.c[2][idx,cols])*u0+spline.c[3][idx,cols]
        rho,height=lookup(rho),lookup(height)
        xyz=np.stack([rho*np.cos(phi)*np.sign(np.cos(self.uf)),
                      rho*np.sin(phi)*np.sign(np.sin(self.uf)),height],-1)
        coeff=np.fft.rfft(xyz,axis=1)/len(q)
        coeff[:,1:-1]*=2
        self.field=make_interp_spline(base_nodes,coeff,k=3,axis=0)
        self.k=np.arange(coeff.shape[1])
        self.minclock=min(mid)
        self.seed_knots=base_nodes

    def fourier(self,s,u):
        E=np.exp(1j*self.k[:,None]*u[None,:])
        return np.array([[np.einsum('nkd,km->nmd',self.field(s,nu=i),(1j*self.k[:,None])**j*E,optimize=True).real
                          for i in range(3)] for j in range(3)])

    def polyfield(self,s,u):
        F=self.fourier(s,u)
        return np.array([F[0,0],F[0,1],F[1,0],F[0,2],F[1,1],F[2,0]])

    def weights(self,s):
        top=cutoff(s,self.hcore,self.rwidth)
        bot=cutoff(self.L-s,self.hcore,self.rwidth)
        bot[1]*=-1
        return top,bot

    def donor(self,s,u,north):
        # Outside the support its radial continuation need not be positive; clamp only
        # on the identically zero side, to avoid evaluating a remote radial argument.
        s1=np.minimum(s,self.rwidth+.001) if north else np.maximum(s,self.L-self.rwidth-.001)
        return self.disk.surface(s1,u,north,self.L)

    def axis_donor(self,s,i,north):
        s1=np.minimum(s,self.rwidth+.001) if north else np.maximum(s,self.L-self.rwidth-.001)
        return self.disk.axis(s1,self.L,north,i)

    @staticmethod
    def blend(F, donors, weights, ex):
        out=F.copy()
        for D,w in zip(donors,weights):
            d=D-F
            def ww(j):
                return w[j].reshape((len(w[j]),)+(1,)*ex)
            for row,(i,a) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                index={(0,0):0,(1,0):1,(0,1):2,(2,0):3,(1,1):4,(0,2):5}
                out[row]+=ww(0)*d[row]
                if i: out[row]+=i*ww(1)*d[index[(i-1,a)]]
                if i==2: out[row]+=ww(2)*d[0]
        return out

    def evaluate(self,s,u):
        s,u=np.atleast_1d(s),np.atleast_1d(u)
        # Fold to quadrant before differentiating and unfold the physical jets at the end.
        v=reflected(u)
        sx=np.where(np.cos(u)>=0,1.,-1.)
        sy=np.where(np.sin(u)>=0,1.,-1.)
        src=self.polyfield(s,v)
        w=self.weights(s)
        old=self.blend(src,[self.donor(s,v,True),self.donor(s,v,False)],w,2)
        for i in range(2):
            center=HALF*i
            h=v-center
            val,d,dd=step_derivatives((np.abs(h)/self.angwidth-.25)/.75)
            se=1/(.75*self.angwidth)
            W=[1-val,-d*se*np.sign(h),-dd*se**2]
            if not np.any(W[0]>0): continue
            srcj=self.fourier(s,np.array([center]))[:,:,:,0,:]
            data=self.axis.edges(s,i)
            D=[self.axis_donor(s,i,True),self.axis_donor(s,i,False)]
            for a in range(3):
                orig=srcj[a].copy()
                for j in range(2):
                    dz=D[j][a]-srcj[a]
                    for t in range(3):
                        for e in range(t+1):
                            orig[t]+=math.comb(t,e)*w[j][e,:,None]*dz[t-e]
                # On the short exact collar use the literal disk edge, including all jets.
                # Fused target outside it is the fitted 1-D jet. Both are differentiated.
                tar=data[a].copy()
                for j,x in enumerate((s,self.L-s)):
                    wc=cutoff(x,self.hcore,self.axis.germ*.90)
                    if j: wc[1]*=-1
                    delta=D[j][a]-data[a]
                    for t in range(3):
                        for e in range(t+1):
                            tar[t]+=math.comb(t,e)*wc[e,:,None]*delta[t-e]
                C=tar-orig
                P=[h**a/math.factorial(a),np.zeros_like(h),np.zeros_like(h)]
                if a: P[1]=h**(a-1)/math.factorial(a-1)
                if a==2: P[2]=np.ones_like(h)
                z=[sum(math.comb(t,e)*W[e]*P[t-e] for e in range(t+1)) for t in range(3)]
                for j,(t,k) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    old[j]+=C[t,:,None,:]*z[k][None,:,None]
        orient=sx*sy
        for i,uv in enumerate((0,0,1,0,1,2)):
            old[i]*=(orient**uv* np.array([sx,sy,np.ones_like(sx)])).T[None,:,:]
        # A C² strictly increasing physical radial map enforces the analytical ball
        # budget even in the free transition.  It is the identity below 1.551.
        X,Xs,Xu,Xss,Xsu,Xuu=old
        norm=np.linalg.norm(X,axis=-1)
        if np.min(norm)<1e-12: raise ValueError("radial map met the origin")
        t=np.maximum(norm-1.551,0.)
        d=BALL-1.551
        z=(t/d)**4
        A=1.551+t/(1+z)**.25
        Ad=(1+z)**(-1.25)
        Add=-5*(t/d)**3/d*(1+z)**(-2.25)
        h=np.where(t>0,A/norm,1.)
        h1=np.where(t>0,(Ad-h)/norm,0.)
        h2=np.where(t>0,(Add-2*h1)/norm,0.)
        def dot(a,b): return np.sum(a*b,axis=-1)
        rs,ru=dot(X,Xs)/norm,dot(X,Xu)/norm
        O=[h[...,None]*X]
        for V,r1 in ((Xs,rs),(Xu,ru)):
            O.append(h[...,None]*V+(h1*r1)[...,None]*X)
        for V,W,D2,rv,rw in ((Xs,Xs,Xss,rs,rs),(Xs,Xu,Xsu,rs,ru),(Xu,Xu,Xuu,ru,ru)):
            rvw=(dot(V,W)+dot(X,D2)-rv*rw)/norm
            O.append(h[...,None]*D2 + (h1*rw)[...,None]*V+(h1*rv)[...,None]*W+
                     (h2*rv*rw+h1*rvw)[...,None]*X)
        return np.array(O)

def physical(jets,p,t,u):
    X,T,U,TT,TU,UU=jets
    dot=lambda a,b:np.einsum('...i,...i->...',a,b)
    cross=np.cross(T,U)
    area=np.linalg.norm(cross,axis=-1)
    N=cross/np.maximum(area,1e-300)[...,None]
    a,b,g=dot(T,T),dot(T,U),dot(U,U)
    V=np.sqrt(a)
    M=b/np.maximum(V,1e-30)
    C=area/np.maximum(V,1e-30)
    ok=(area>1e-13)&(V>1e-13)
    v,c=(np.maximum(z,1e-30) for z in (V,C))
    ii=np.array([dot(N,TT),dot(N,TU),dot(N,UU)])
    k00=ii[0]/v**2
    k01=(ii[1]/v-M*k00)/c
    k11=(ii[2]-2*M*ii[1]/v+M**2*k00)/c**2
    mean=(k00+k11)/2
    dev=np.hypot((k00-k11)/2,k01)
    pair=np.array([mean-dev,mean+dev])
    curvature=np.where(ok,np.max(np.abs(pair),axis=0),np.nan)
    A,F,G=a,b/p[:,None],g/p[:,None]**2
    eig=(A+G)/2
    rad=np.hypot((A-G)/2,F)
    error=np.maximum(abs(eig-rad-1),abs(eig+rad-1))
    def at(field,op):
        if not np.any(np.isfinite(field)): return {"value":None}
        j,k=np.unravel_index(op(field),field.shape)
        return dict(value=field[j,k],s=t[j],u=u[k],xyz=X[j,k],normal=N[j,k],
                    first=[a[j,k],b[j,k],g[j,k]],principal=pair[:,j,k])
    return dict(first=np.array([a,b,g]),normal=N,curvature=curvature,principal=pair,
                II=ii,area=area,gram=error,
                report=dict(max_gram=at(error,np.nanargmax),max_curvature=at(curvature,np.nanargmax),
                            min_area=at(area,np.nanargmin),invalid_tangent_frames=int(np.sum(~ok)),
                            min_eigen_relative=at(eig-rad,np.nanargmin),
                            max_radius=at(np.linalg.norm(X,axis=-1),np.nanargmax),
                            min_oriented_support=at(dot(X,N),np.nanargmin)))


def angular_cost(G,u,t):
    # Generalized two-point relative bounds on each entire sampled phase circle.
    a,b,c=G
    best=(-1,None)
    for k in range(1,len(u)//4+1):
        d,e,f=[np.roll(x,-k,axis=1) for x in (a,b,c)]
        det=a*c-b*b
        good=(det>1e-20)&(d*f-e*e>1e-20)
        D=np.where(good,det,1.)
        tr=(a*f+c*d-2*b*e)/D
        rat=(d*f-e*e)/D
        high=(tr+np.sqrt(np.maximum(0.,tr**2-4*rat)))/2
        low=rat/np.maximum(high,1e-300)
        R=np.where(good,np.maximum(high,1/np.maximum(low,1e-300)),np.nan)
        if not np.any(np.isfinite(R)): continue
        i,j=np.unravel_index(np.nanargmax(R),R.shape)
        value=R[i,j]
        if value>best[0]:
            best=(value,dict(ratio=value, common_relative_lower=(value-1)/(value+1),
                             physical_s=t[i],u=u[j],material_shift=2*PI*k/len(u)))
    return best[1]


def make_stations(axis,n,shift):
    # Fresh probes in every smoothed turn or change of intrinsic curvature.
    cc=axis.breaks
    return np.unique(np.r_[0.,axis.L,(np.arange(n)+shift)*axis.L/n,
                          cc,*(a+(b-a)*np.array([.183+shift*.05,.49,.812-shift*.05])
                               for a,b in zip(cc,cc[1:])),
                          axis.germ*np.array([.23,.42,.72,.94]),
                          axis.L-axis.germ*np.array([.23,.42,.72,.94])])


def read_layout(world,s,u,out,key):
    axis=world.axis
    chunks=[]
    for t in np.array_split(s,max(1,int(np.ceil(len(s)/24)))):
        chunks.append(world.evaluate(t,u))
    jets=np.concatenate(chunks,axis=1)
    p,v,acc=axis.metric(s)
    val=physical(jets,p,s,u)
    np.savez_compressed(out/(key+'.npz'),s=s,u=u,p=p,dp=v,ddp=acc,jets=jets,
                        first=val["first"],second=val["II"],normal=val["normal"],
                        principal=val["principal"],gram=val["gram"])
    rep=val["report"]
    local_regions={
        "upper_splice":s<world.rwidth,"lower_splice":s>axis.L-world.rwidth,
        "positive_band":acc < -1.e-6,"free_center":(s>=world.rwidth)&(s<=axis.L-world.rwidth)}
    rep["by_region"]={}
    for name, ix in local_regions.items():
        if np.any(ix):
            rep["by_region"][name]=dict(max_gram=float(np.nanmax(val["gram"][ix])),
                                        max_curvature=float(np.nanmax(val["curvature"][ix])))
    rep["phase"]=angular_cost(val["first"],u,s)
    return rep


def seam_and_axes(world,cfg):
    axis=world.axis
    s=make_stations(axis,cfg["held_radial"],.618)
    u=np.array([0.,HALF])
    jets=world.evaluate(s,u)
    p,v,acc=axis.metric(s)
    vls=physical(jets,p,s,u)
    U=np.linspace(0,2*PI,257)[:-1]
    seam={}
    for north,ts in ((True,np.array([0.,world.hcore*.5])),
                     (False,axis.L-np.array([0.,world.hcore*.5]))):
        actual=world.evaluate(ts,U)
        donor=world.disk.surface(ts,U,north,axis.L)
        seam["upper" if north else "lower"]=np.max(np.linalg.norm(actual-donor,axis=-1),axis=(1,2))
    comp=world.evaluate(axis.L-s,HALF-u)
    flip=comp[..., [1,0,2]].copy()
    flip[...,2]*=-1
    flip[1:3]*=-1
    F0=world.evaluate(s,np.array([0.,2*PI]))
    axis_delta=[]
    for i in range(2):
        E=axis.edges(s,i)
        expected=np.array([E[0,0],E[0,1],E[1,0],E[0,2],E[1,1],E[2,0]])
        axis_delta.append(np.max(np.linalg.norm(jets[:,:,i]-expected,axis=-1),axis=1))
    return dict(order=["X","Xs","Xu","Xss","Xsu","Xuu"], true_donor_collar_six=seam,
                fixed_metric_end_jets=np.array(axis.metric(np.array([0.,axis.L]))).T,
                fixed_metric_flat_core_error=np.max(np.abs(axis.metric(np.linspace(0,axis.germ,101))[2])),
                physical_axis_Gauss_minus_target=np.max(np.abs(np.prod(vls["principal"],axis=0)+acc[:,None]/p[:,None]),axis=0),
                finite_axis_field_difference=axis_delta,
                mirror_max_gram=np.max(vls["gram"],axis=0),
                positive_band_signed_radial_curvature_range=[[np.min(vls["II"][0,acc<-.01,i]),
                                                              np.max(vls["II"][0,acc<-.01,i])] for i in range(2)],
                mirror_principal_ranges=[[np.min(vls["principal"][:,:,i]),np.max(vls["principal"][:,:,i])]
                                         for i in range(2)],
                swap_max=np.max(np.linalg.norm(flip-jets,axis=-1),axis=(1,2)),
                wrap_max=np.max(np.linalg.norm(F0[:,:,0]-F0[:,:,1],axis=-1),axis=1))


def ordered(world,cfg,out,index):
    m=cfg["pair_angles"]; u=2*PI*np.arange(m)/m
    sr=np.unique(np.r_[make_stations(world.axis,cfg["pair_radial"],.45),
                       np.linspace(0,world.rwidth,13),world.L-np.linspace(0,world.rwidth,13)])
    sr=sr[np.r_[True,np.diff(sr)>1e-10]]
    sets=[]
    def put(j,t,tag):
        cross=np.cross(j[1],j[2])
        mag=np.linalg.norm(cross,axis=-1)
        normals=cross/np.maximum(1e-300,mag)[...,None]
        tgrid,ugrid=np.broadcast_arrays(t[:,None],u[None,:])
        sets.append((j[0].reshape(-1,3),normals.reshape(-1,3),
                     np.stack((np.full_like(tgrid,tag),tgrid,ugrid),-1).reshape(-1,3)))
    for s in np.array_split(sr,max(1,int(np.ceil(len(sr)/24)))):
        put(world.evaluate(s,u),s,0)
    radii=np.arange(1,cfg["disk_radial"]+1)/(cfg["disk_radial"]+1)
    for N in (True,False):
        s=radii-1 if N else 1+world.L-radii
        put(world.disk.surface(s,u,N,world.L),s,1 if N else 2)
        sets.append((np.array([[0.,0.,H if N else -H]]),np.array([[0.,0.,1. if N else -1.]]),
                    np.array([[1 if N else 2,-1. if N else 1+world.L,0.]])))
    X,N,P=(np.concatenate([a[j] for a in sets]) for j in range(3))
    np.savez_compressed(out/("ordered-material-cloud-"+str(index)+".npz"),X=X,N=N,patch_s_u=P)
    records={}
    duplicate=0
    def change(k,val,i,j,comparison,**args):
        if k not in records or comparison(val,records[k]["value"]):
            records[k]=dict(value=val,material=[P[i],P[j]],xyz=[X[i],X[j]],**args)
    test_r=cfg["normal_radii"]
    for i in range(0,len(X),48):
        J=np.arange(i,min(i+48,len(X)))
        D=X[None,:,:]-X[J,None,:]
        D2=np.einsum("ijk,ijk->ij",D,D)
        normal=np.einsum("ijk,ik->ij",D,N[J])
        valid=(J[:,None]!=np.arange(len(X))[None,:])
        duplicate+=int(np.sum(valid & (D2<1e-24)))
        id1,id2=np.unravel_index(np.argmax(D2),D2.shape)
        change("diameter",np.sqrt(D2[id1,id2]),J[id1],id2,np.greater)
        for sign in (1,-1):
            active=valid & (sign*normal>1e-18)
            q=np.divide(D2,2*sign*normal,out=np.full_like(D2,np.inf),where=active)
            id1,id2=np.unravel_index(np.argmin(q),q.shape)
            change("ordered_radius_"+str(sign),q[id1,id2],J[id1],id2,np.less)
            for r in test_r:
                gap=np.where(valid,D2-2*r*sign*normal,np.inf)
                id1,id2=np.unravel_index(np.argmin(gap),gap.shape)
                change("ball_sq_"+str(r)+"_"+str(sign),gap[id1,id2],J[id1],id2,np.less)
    return dict(points=len(X),ordered_pairs=len(X)*(len(X)-1),records=records,
                different_labels_closer_than_1e_12=duplicate,
                labels=["bridge=0","upper=1","lower=2"],
                area_scope="All ordered distinct labels of this saved finite cloud, including both disk centers.")


def main():
    started=time.time_ns()
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    disk=Disk()
    mer=Meridian(disk,cfg)
    result=dict(science_start_ns=started,zero_old_pdes=0,zero_old_fits=0,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                J=mer.j, dwell=mer.dwell,L=mer.L,endpoint_displacement_residual=mer.disp,
                positive_band_coefficient=mer.coefW, target_ball_radius=BALL, integral_16_24_L1_differences=mer.quad_diff, raw_midpoint_slope=mer.mid_v_unrounded,
                field="One radial Fourier spline with true Cartesian donor collars and exact quadrant-edge lifts per model. Curvature uses Xs cross Xu.",
                approximation="Q is the shared tabulated C2 quintic realization of the smooth step; the registered axis uses one saved position spline. The fixed reference uses its factorized density on one half, reflection, and a common 24-point primitive. The two layouts use identical coefficients.",
                scope="All numbers are finite. The old aligned shell reach and the smaller convex-hull diameter have not been transferred.")
    s=mer.nodes
    np.savez_compressed(out/"frozen-clock-and-axis.npz",s=s,axis=mer.axis(s),
                        theta=mer.angle(s)[0],n=mer.angle(s)[1],p=mer.metric(s)[0],
                        dp=mer.metric(s)[1],p2=mer.metric(s)[2],half_knots=mer.hnodes,half_primitive=mer.cum0,half_moment=mer.cum1,
                        axis_knots=mer.axis.x,axis_coeff=mer.axis.c,breaks=mer.breaks,
                        j=mer.j,dwell=mer.dwell,delta=mer.delta)
    result["models"]=[]
    for index,model in enumerate(cfg["models"]):
        W=World(mer,cfg,model)
        rec=dict(index=index,params=model,min_clock_constant=W.minclock)
        result["models"].append(rec)
        np.savez_compressed(out/("free-field-"+str(index)+".npz"),radial_knots=W.field.t,
                            coefficients=W.field.c,angular_modes=W.k,
                            clock_coefficient=mer.coefW, heading_breaks=mer.cuts, primitive_nodes=mer.hnodes)
        for key,n,m,shift,off in (("coarse",cfg["coarse_radial"],cfg["coarse_angles"],.24,0.),
                                  ("held",cfg["held_radial"],cfg["held_angles"],.63,.41)):
            ss=make_stations(mer,n,shift)
            u=2*PI*(np.arange(m)+off)/m
            rec[key]=read_layout(W,ss,u,out,"model-"+str(index)+"-"+key)
            write_json(out/"progress.json",result)
        rec["seams"]=seam_and_axes(W,cfg)
        rec["normal_and_diameter"]=ordered(W,cfg,out,index)
        dil=rec["normal_and_diameter"]["records"]["diameter"]["value"]
        kappa=max(rec[k]["max_curvature"]["value"] for k in ("coarse","held"))
        rec["sampled_diameter_times_curvature"]=dil*kappa
        write_json(out/"progress.json",result)
    c,z=[row[0] for row in disk.curve(np.array(1.))]
    result["macro_quarter_turn_lower_from_donors"]=np.hypot(1-c,z)
    result["flat_pole_cartesian_metric"]=[[1,0],[0,1]]
    result["two_poles_principal"]=[0.,0.]
    result["elapsed_ns"]=time.time_ns()-started
    write_json(out/"summary.json",result)
    print("ROLLED_QUARTER_RETURN "+(out/"summary.json").read_text(),flush=True)
    for f in sorted(out.iterdir()):
        print("MEMBER",f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())


if __name__=="__main__":
    main()
