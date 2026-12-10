"""Weak Codazzi support for the actual positive-width R1586 hemisphere.
Each candidate dual is stored literally. A finite quadrature sign requires a
separate interval verification before it can exclude a genuine immersion.
"""
from pathlib import Path
import json
import os

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize

from cap import mother

J = .9355635038850075129
SCALES = {"lower":1.65, "matched":1.7358020980321047, "upper":1.8}


def profile(k):
    state, pieces = mother(.42, .006, J, 600)
    r0, ry, aa, ap, hh, hp = state
    xe = -ry/(r0*np.sqrt(J))
    H = 1/(k*np.sqrt(J)*(1-xe*xe))
    R = r0/np.sqrt(1-xe*xe)
    center = (.105+.426)/k-H*xe
    blocks = []
    cuts = []
    offset = 0.
    for y, r, ry, aa, ap, hh, hp, Q in pieces[1:]:
        speed = np.hypot(1., k*ry)
        tau = cumulative_simpson(speed/(k*r), x=y, initial=0.)+offset
        p = k*ry/speed
        mer = -k*k*Q*r/speed**3
        para = 1/(r*speed)
        blocks.append((tau,r,p,mer*para,mer,para))
        offset = tau[-1]
        cuts.append(offset)
    w = np.linspace(np.arctanh(xe), 11., 6000)
    x = np.tanh(w)
    sech = 1/np.cosh(w)
    speed = np.hypot(x, (H/R)*sech)
    tau = cumulative_simpson(speed, x=w, initial=0.)+offset
    r = R*sech
    mer, para = H/(R**2*speed**3), H/(R**2*speed)
    blocks.append((tau,r,-x/speed,mer*para,mer,para))
    a = np.concatenate([np.array(v)[:,(slice(1,None) if i else slice(None))]
                        for i,v in enumerate(blocks)], axis=1)
    pos = np.clip(center*H/(R*R-H*H), xe, 1.)
    diameter = 2*np.hypot(R*np.sqrt(1-pos*pos), center+H*pos)
    return PchipInterpolator(a[0], a[1:].T, axis=0),cuts,diameter


def reference_moments(harmonics, blend):
    normal = np.linspace(0.,2*np.pi,32769)
    delta = .05
    root = np.sqrt(delta**2+np.cos(normal)**2)
    lam = (2/3)/np.trapezoid(root,normal)*(2*np.pi)
    radius = 1-blend+blend*(1/3+lam*delta**2*(1+delta**2)/root**3)
    angle = cumulative_simpson(radius, x=normal, initial=0.)
    return np.trapezoid(np.cos(angle[:,None]*harmonics),normal,axis=0)/(2*np.pi)


class WeakSupport:
    def __init__(self, model, cuts, C, level, blend, angular=None, gauss=None):
        fine = level == "fine"
        self.j = j = 2*np.arange(1+(9 if fine else 5))
        self.mom = reference_moments(j,blend)
        nside = 7 if fine else 4
        u,v,w = cuts
        nodes = np.unique(np.r_[np.linspace(0,u,3),np.linspace(u,v,nside+1),
                                np.linspace(v,w,3),w+np.geomspace(.015,6,15 if fine else 9)])
        self.nodes=nodes
        dx = np.diff(nodes)
        s,weights = leggauss(gauss or (5 if fine else 4))
        f = (s+1)/2
        self.f = f[None,:,None]
        self.dx=dx[:,None,None]
        t = nodes[:-1,None]+dx[:,None]*f
        r,p,K,l,n = np.moveaxis(model(t),-1,0)
        self.p=p[:,:,None]
        self.sqrtK=np.sqrt(np.maximum(K,0))[:,:,None]
        self.neg=K[:,:,None]<=0
        self.A=((C+K/C)/2)[:,:,None]
        self.B=((C-K/C)/2)[:,:,None]
        if np.any(self.A<=0) or np.any(self.B<0):
            raise ValueError("absolute Gaussian curvature exceeds budget")
        nq = angular or (100 if fine else 60)
        q = 2*np.pi*(np.arange(nq)+.371)/nq
        self.co=np.cos(j[:,None]*q)
        self.si=np.sin(j[:,None]*q)
        self.weight=(dx[:,None]*weights[None,:]*r**2/2/nq)[:,:,None]
        self.l,self.n = l[:,:,None],n[:,:,None]
        self.shape=(len(nodes)-1,len(j))

    def matrices(self, vector):
        ph,ps = vector.reshape(2,*self.shape).copy()
        ph[0,0]=1-np.dot(ph[0,1:],self.mom[1:])
        ps[:,0]=0
        ph=np.vstack((ph,np.zeros(len(self.j))))
        ps=np.vstack((ps,np.zeros(len(self.j))))
        return ph,ps

    def value(self,vector,eps=1e-7,with_gradient=True):
        ph,ps=self.matrices(vector)
        f,d=self.f,self.dx
        u=(1-f)*ph[:-1,None,:]+f*ph[1:,None,:]
        v=(1-f)*ps[:-1,None,:]+f*ps[1:,None,:]
        pt=((ph[1:]-ph[:-1])[:,None,:]/d)@self.co
        st=((ps[1:]-ps[:-1])[:,None,:]/d)@self.si
        pq=(-self.j*u)@self.si
        sq=(self.j*v)@self.co
        phi=u@self.co
        a=sq-pt-2*self.p*phi
        b=sq+pt
        c=pq-st
        length=np.sqrt(b*b+c*c+eps**2)
        absolute=np.sqrt(a*a+eps**2)
        outer=(~self.neg)&((-a)*self.B>length*self.A)
        discriminant=np.sqrt(np.maximum(a*a-length*length,eps**2))
        H=np.where(self.neg,self.A*a/absolute,
                   np.where(outer,-a*self.sqrtK/discriminant,self.A))
        mu=np.where(outer,self.sqrtK*length/discriminant,self.B)
        y1,y2=mu*b/length,mu*c/length
        support=np.where(self.neg,self.A*absolute+self.B*length,
                         np.where(outer,-self.sqrtK*discriminant,
                                  self.A*a+self.B*length))
        objective=float(np.sum(self.weight*support))
        if not with_gradient:
            exact_axis=float(np.sum(self.weight*((self.l+self.n)*a/2+
                                                 (self.l-self.n)*b/2)))
            return objective,exact_axis
        wt=self.weight
        dtphi=(wt*(-H+y1))@self.co.T
        dtpsi=(-wt*y2)@self.si.T
        dphi=(-2*self.p*wt*H)@self.co.T-((wt*y2)@self.si.T)*self.j
        dpsi=((wt*(H+y1))@self.co.T)*self.j
        gp,gs=np.zeros_like(ph),np.zeros_like(ps)
        for out,dt,val in ((gp,dtphi,dphi),(gs,dtpsi,dpsi)):
            out[:-1]+=np.sum((1-f)*val-dt/d,axis=1)
            out[1:]+=np.sum(f*val+dt/d,axis=1)
        gp[0,1:]-=gp[0,0]*self.mom[1:]
        gp[0,0]=0
        gs[:,0]=0
        return objective,np.concatenate((gp[:-1].ravel(),gs[:-1].ravel()))


def solve(model,cuts,D,k,level,blend):
    C=10/D
    solver=WeakSupport(model,cuts,C,level,blend)
    a=np.zeros((2,*solver.shape))
    a[0,:,0]=np.exp(-solver.nodes[:-1])
    x=a.ravel()
    stages=[]
    for eps,budget in ((.012,260),(.001,500),(.00007,800)):
        res=minimize(lambda u:solver.value(u,eps),x,jac=True,method="L-BFGS-B",
                     bounds=[(-12.,12.)]*len(x),
                     options=dict(maxiter=budget,ftol=1e-12,gtol=1e-7,maxcor=18))
        x=res.x
        stages.append([eps,res.nit,res.fun,str(res.message)])
    check=WeakSupport(model,cuts,C,level,blend,angular=253,gauss=16)
    val,control=check.value(x,1e-9,False)
    phi,psi=solver.matrices(x)
    # On the actual axisymmetric second form the same weak functional equals
    # phi_{0,0}. The unit target is the noncircular boundary value after
    # normalization, and the two differ whenever higher target modes enter.
    return dict(k=k,diameter=D,curvature_budget=C,blend=blend,level=level,
                normalized_target=1.,dual_integral_fine=val,
                possible_violation=1-val,axis_control_error=control-phi[0,0],
                max_coeff=float(np.max(abs(x))),stages=stages,
                nodes=solver.nodes.tolist(),harmonics=solver.j.tolist(),
                phi=phi.tolist(),psi=psi.tolist(),
                boundary_moments=solver.mom.tolist())


def main():
    tag=os.environ["SCIENCE_INPUT"]
    k=SCALES[tag]
    model,cuts,D=profile(k)
    data=dict(scale=tag,heading="finite weak support diagnostic",rows=[])
    for blend,level in ((0.,"base"),(1.,"base"),(1.,"fine")):
        try:
            row=solve(model,cuts,D,k,level,blend)
            print("WEAK_CODAZZI",tag,blend,level,D,10/D,
                  row["dual_integral_fine"],row["possible_violation"],
                  row["axis_control_error"],row["stages"],flush=True)
        except (ValueError,RuntimeError,ArithmeticError,np.linalg.LinAlgError) as exc:
            row=dict(blend=blend,level=level,guard=repr(exc))
            print("WEAK_GUARD",tag,blend,level,repr(exc),flush=True)
        data["rows"].append(row)
        Path("weak.json").write_text(json.dumps(data,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
