"""Develop R433 meridian controls through Gauss pairs on each original radial piece."""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.sparse.linalg import LinearOperator, lsmr

spec = importlib.util.spec_from_file_location(
    "shooting", Path(__file__).with_name("3f95_short_waist_physical_meridian_shooting.py")
)
original = importlib.util.module_from_spec(spec)
spec.loader.exec_module(original)
F = original.F


def native_grid(start, panels, knots):
    nodes = np.sort(np.r_[np.linspace(0, start, panels + 1), knots])
    nodes = nodes[(nodes >= 0) & (nodes <= start)]
    nodes = nodes[np.r_[True, np.diff(nodes) > 1e-13]]
    nodes[0], nodes[-1] = 0., start
    return nodes[::-1]


class GaussShooting(original.Shooting):
    def __init__(self, body, front, forms, panels, angles, modes, spans, pose):
        if angles % 2 or angles <= 6 * modes:
            raise ValueError("an even physical circle must resolve the fitted harmonics")
        super().__init__(body, front, forms, panels, angles, modes, spans, pose)
        with np.load(forms, allow_pickle=False) as f:
            source, values, degree = f["x"], f["shape"], int(f["modes"])
        orders = 3 * np.arange(1, degree + 1)
        cos = np.column_stack((np.ones(angles), np.cos(np.outer(self.u, orders))))
        sin = np.sin(np.outer(self.u, orders))
        knots = np.r_[np.zeros(3), np.linspace(0, 1, spans + 1), np.ones(3)]
        splines = BSpline(knots, np.eye(len(knots) - 4), 3)
        def basis(q):
            return splines(np.asarray(q) / self.qn)[..., :-1]
        def boundary_weight(q):
            return np.clip(1 - (self.qn - q) / .025, 0, 1) ** 2
        p, v, u, acceleration, mixed = self.first
        normal = np.cross(v, u)
        normal /= np.linalg.norm(normal, axis=1)[:, None]
        a, f, *_ = F.H.metric(body, 5, [self.v0])
        target = np.stack(((acceleration*normal).sum(axis=1)/a[0]**2,
                           (mixed*normal).sum(axis=1)/(a[0]*f[0])), axis=-1)
        generator_fields, generator_basis, generator_h, observations = [], [], [], []
        b = (3 + 2*np.sqrt(3))/12
        weights = np.array([[b, .5-b], [.5-b, b]])
        self.axes = []
        for chart in (5, 4, 3):
            select = (source >= chart-3) & (source <= chart-2)
            native = source[select] - (chart-3)
            interpolate = CubicSpline(native, values[select])
            start = self.v0 if chart == 5 else 1.
            special = [.045, .955, 1/6, 5/6]
            if chart == 5:
                from scipy.optimize import brentq
                special.append(brentq(lambda t: self.arc.at(5, np.array([t]))[0] - self.qn + .025, 0, start))
            nodes = native_grid(start, panels, np.r_[native, special])
            def forms_at(t):
                coeff = interpolate(t)
                return np.stack((coeff[..., 2*degree+1:] @ cos.T,
                                 coeff[..., degree+1:2*degree+1] @ sin.T), axis=-1)
            if chart == 5:
                gap = target - forms_at(start)
            step = np.diff(nodes)
            grid = (nodes[:-1,None] + nodes[1:,None])/2 + step[:,None]*np.array([-1,1])*np.sqrt(3)/6
            flat = grid.ravel()
            q = self.arc.at(chart, flat).reshape(grid.shape)
            alpha = F.H.metric(body, chart, flat)[0].reshape(grid.shape)
            form = forms_at(flat).reshape((*grid.shape, angles, 2))
            form += boundary_weight(q)[...,None,None] * gap
            coefficient = weights[None,:,:] * alpha[:,None,:]
            effective_speed = coefficient.sum(axis=-1)
            if np.min(effective_speed) <= 0:
                raise ArithmeticError("Gauss pair needs subdivision")
            coefficient /= effective_speed[:,:,None]
            generator_fields.append(np.einsum("nij,njuc->niuc", coefficient, form).reshape(-1,angles,2))
            generator_basis.append(np.einsum("nij,njc->nic", coefficient,basis(q)).reshape(-1,self.nc))
            generator_h.append((effective_speed * step[:,None]).ravel())
            obs = nodes if chart == 5 else nodes[1:]
            self.axes.extend((chart, float(t)) for t in obs)
            oq = self.arc.at(chart, obs)
            ol = forms_at(obs)[:,:,0] + boundary_weight(oq)[:,None]*gap[:,0]
            observations.append((oq, F.H.metric(body,chart,obs)[1], ol))
        self.base = np.concatenate(generator_fields)
        self.B = np.concatenate(generator_basis)
        self.h = np.concatenate(generator_h)
        self.q, self.f, self.lnodes = [np.concatenate(row) for row in zip(*observations)]
        self.Bn = basis(self.q)
        self.dl = np.zeros((len(self.h),1,4,4));self.dm=self.dl.copy();self.dx=self.dl.copy()
        self.dl[:,:,2,0]=self.h[:,None];self.dl[:,:,0,2]=-self.h[:,None]
        self.dm[:,:,2,1]=self.h[:,None];self.dm[:,:,1,2]=-self.h[:,None]
        self.dx[:,:,0,3]=self.h[:,None]

    def fields(self, p):
        if getattr(self, "differentiate", False):
            e, left, right, states, target, derivative = super().fields(p)
            return e, left, right, states[::2], target, derivative
        x,n0 = self.params(p)
        l,m = self.controls(x)
        a = self.h[:,None]*(self.base[:,:,0]+l)
        b = self.h[:,None]*(self.base[:,:,1]+m)
        states = [self.start]
        last = self.start
        identity = np.eye(3)[None]
        for i, step in enumerate(self.h):
            omega = np.zeros((len(self.u),3,3))
            omega[:,2,0],omega[:,0,2] = a[i],-a[i]
            omega[:,2,1],omega[:,1,2] = b[i],-b[i]
            sq = omega@omega
            theta = np.hypot(a[i],b[i])
            t2 = theta*theta
            sinc = np.sinc(theta/np.pi)
            cosc = .5*np.sinc(theta/(2*np.pi))**2
            cubic = np.divide(1-sinc,t2,where=t2>1e-4,out=np.zeros_like(t2))
            tiny = t2<=1e-4
            cubic[tiny]=1/6+t2[tiny]*(-1/120+t2[tiny]*(1/5040-t2[tiny]/362880))
            local = np.zeros_like(self.start)
            local[:,:3,:3]=identity+sinc[:,None,None]*omega+cosc[:,None,None]*sq
            local[:,:3,3]=step*(identity[0,:,0]+cosc[:,None]*omega[:,:,0]+cubic[:,None]*sq[:,:,0])
            local[:,3,3]=1
            last=last@local
            if i%2: states.append(last)
        target, derivative=self.contact.initial(np.array([self.cn0+np.r_[0,n0]]))
        return None,None,None,np.asarray(states),target,derivative

    def direction(self, p, iters, ridge):
        self.differentiate=True
        try:
            G,end,info,data,_ = self.jets(p)
        finally:
            self.differentiate=False
        E,L,M,S,target,td,U,V = data
        size = np.linalg.norm(G, axis=-1)
        weight = np.sqrt(1 + 2*size / max(1e-12, size.max()))[:,:,None]
        endweight = np.array([.7,.7,.25,1.])*self.pose*np.sqrt(len(self.q))
        ny = G.size
        def mv(z):
            x, n0 = self.params(z)
            l,m = self.controls(x)
            last = np.zeros_like(self.start)
            rows = [last]
            for i, (a,b) in enumerate(zip(l,m)):
                last = last@E[i] + L[i]*a[:,None,None] + M[i]*b[:,None,None]
                if i % 2:
                    rows.append(last)
            rows = np.asarray(rows)
            dv = rows[:,:,:3,0]
            du = self.dif(rows[:,:,:3,3])/self.f[:,None,None]
            f = np.sqrt(2)*((dv*U).sum(axis=-1)+(V*du).sum(axis=-1))
            g = 2*(U*du).sum(axis=-1)
            dc = np.einsum("udij,d->uij",td,n0)
            return np.r_[(np.stack((f,g),axis=-1)*weight).ravel(),((last-dc)[:,:3,:]*endweight).ravel()]
        def rmv(z):
            y=z[:ny].reshape(G.shape)*weight
            f,g=y[:,:,0],y[:,:,1]
            obs=np.zeros_like(S)
            obs[:,:,:3,0]=np.sqrt(2)*f[:,:,None]*U
            obs[:,:,:3,3]=-self.dif((np.sqrt(2)*f[:,:,None]*V+2*g[:,:,None]*U)/self.f[:,None,None])
            ep=z[ny:].reshape(end.shape)*endweight
            obs[-1,:,:3]+=ep
            ni=-np.einsum("uij,udij->d",ep,td[:,:,:3])
            l=np.empty(self.base.shape[:2]);m=np.empty_like(l)
            last=obs[-1]
            for i in reversed(range(len(E))):
                l[i]=np.einsum("uij,uij->u",last,L[i]);m[i]=np.einsum("uij,uij->u",last,M[i])
                last=last@E[i].swapaxes(-1,-2)
                if i%2==0:
                    last+=obs[i//2]
            x=self.B.T@np.hstack((l@self.co,m@self.si))
            return np.r_[x.ravel(),ni]
        residual=np.r_[(G*weight).ravel(),(end*endweight).ravel()]
        if not hasattr(self,"checked"):
            rng=np.random.default_rng(13)
            d=rng.normal(size=self.size);z=rng.normal(size=residual.size);h=1e-7
            g,e,*_=self.jets(p+h*d);gg,ee,*_=self.jets(p-h*d)
            fd=np.r_[((g-gg)*weight).ravel(),((e-ee)*endweight).ravel()]/(2*h)
            actual=mv(d)
            errors=(np.linalg.norm(fd-actual)/np.linalg.norm(fd), abs(z@actual-d@rmv(z))/(1+abs(z@actual)))
            print("two-node differential and transpose",*errors,flush=True)
            if errors[0]>3e-6 or errors[1]>1e-10:raise ArithmeticError("physical derivative")
            self.checked=True
        op=LinearOperator((residual.size,self.size),matvec=mv,rmatvec=rmv)
        sol=lsmr(op,-residual,damp=ridge,maxiter=iters,atol=1e-7,btol=1e-7)
        print("lsmr",sol[1],sol[2],sol[3],flush=True)
        return sol[0]
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('parent','front','forms','out'):p.add_argument(name,type=Path)
    p.add_argument('--panels',type=int,default=17);p.add_argument('--angles',type=int,default=60)
    p.add_argument('--modes',type=int,default=6);p.add_argument('--spans',type=int,default=9)
    p.add_argument('--iterations',type=int,default=55);p.add_argument('--steps',type=int,default=5)
    p.add_argument('--ridge',type=float,default=.4);p.add_argument('--pose',type=float,default=1.5)
    p.add_argument('--expected',required=True);p.add_argument('--restart',type=Path)
    o=p.parse_args()
    with np.load(o.parent,allow_pickle=False) as a:
        co=a['c'].copy()
        if F.H.C.F.R.sha(co)!=o.expected:raise ValueError('wrong parent')
        body=F.H.C.F.Outer(int(a['spans']),co)
    s=GaussShooting(body,o.front,o.forms,o.panels,o.angles,o.modes,o.spans,o.pose)
    src=(F.digest(o.front),F.digest(o.forms),o.expected,o.modes,o.spans)
    x=np.zeros(s.size)
    if o.restart:
        with np.load(o.restart,allow_pickle=False) as f:
            if str(f['src'])!=str(src):raise ValueError('wrong physical controls')
            x=f['p'].copy()
    print('initial',s.score(x),flush=True)
    for step in range(o.steps):
        old,d0=s.score(x);d=s.direction(x,o.iterations,o.ridge);options=[]
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            y,diag=s.score(x+a*d)
            if y<old and diag['curvature']<max(d0['curvature']+.001,2.70):
                options.append((y,a,diag))
        if not options:print('no passing ray',flush=True);break
        y,a,diag=min(options,key=lambda row:row[0]);x+=a*d
        print('accepted',step+1,a,y,diag,flush=True);np.savez(o.out,p=x,src=str(src),panels=o.panels,angles=o.angles)

