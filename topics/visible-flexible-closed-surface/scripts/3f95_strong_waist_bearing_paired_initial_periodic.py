"""Paired first forms of a complete six-chart position with a variable initial surface."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog


def load(name):
    path = Path(__file__).with_name(name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


J = load("3f95_strong_waist_bearing_joint_contact")
M = J.M


def forms(jets):
    _, V, U, A, B, D = jets
    normal = np.cross(V, U)
    area = np.linalg.norm(normal, axis=1)
    if np.min(area) <= 1e-9:
        raise ValueError("degenerate trial surface")
    normal = normal / area[:, None]
    return matrix(M.dot(V, V), M.dot(V, U), M.dot(U, U)), matrix(
        M.dot(A, normal), M.dot(B, normal), M.dot(D, normal)), normal, area


def matrix(a, b, d):
    return np.stack((a, b, b, d), axis=-1).reshape(-1, 2, 2)


def spectrum(A, g):
    w = np.linalg.inv(np.linalg.cholesky(g))
    v, q = np.linalg.eigh(w @ A @ w.swapaxes(1, 2))
    return v, w.swapaxes(1, 2) @ q


class Snapshot:
    """An actual complete predecessor, with global periodic unknowns on all six charts."""
    def __init__(self, original, arc, changed, coeff, response, level):
        from scipy.integrate import solve_ivp
        self.old=original
        self.original=original.original
        self.arc,self.changed,self.coeff,self.response,self.level=arc,changed,coeff,response,level
        self.edges=[0.]
        self.integrals=[]
        for j in range(6):
            def speed(t,y,chart=j):
                return np.hypot(*self.old.profile(chart,np.array([t]))[1,:,0])
            sol=solve_ivp(speed,(0.,1.),[0.],method="DOP853",dense_output=True,
                          rtol=3e-12,atol=2e-13,max_step=.02)
            if not sol.success:raise ValueError("meridian arclength integration failed")
            self.edges.append(self.edges[-1]+sol.y[0,-1]);self.integrals.append(sol.sol)
    def six(self,j,x,u,h):
        t=h/(np.pi/3);tw=np.polynomial.chebyshev.chebvander(1-2*t,self.level[2]).ravel()
        initial=self.old.six(j,x,u,h);mix=self.response.reshape(2,2)@tw[:2]
        base=initial+mix[0]*(self.arc.six(j,x,u,h)-initial)+mix[1]*(self.changed.six(j,x,u,h)-initial)
        R,Z=self.old.basis(j,x,u,self.level[0],self.level[1])
        c=np.tensordot(tw,self.coeff,axes=1)
        return base+np.stack([np.einsum("xi,uk,ikc->xuc",R[d],Z[k],c) for d,k in M.P.JETS])
    def basis(self,j,x,u,spans,modes):
        from scipy.interpolate import BSpline
        model=self.old.profile(j,x);speed=np.hypot(*model[1]);total=self.edges[-1]
        q=(self.edges[j]+self.integrals[j](x)[0])/total
        qd=speed/total;qdd=np.sum(model[1]*model[2],axis=0)/(speed*total)
        knots=np.arange(-5,spans+6)/spans
        spline=BSpline(knots,np.eye(spans)[(np.arange(spans+5)-5)%spans],5)
        b=[spline(q),spline(q,1)*qd[:,None],spline(q,2)*qd[:,None]**2+spline(q,1)*qdd[:,None]]
        return b,[M.P.fourier(u,modes,d) for d in range(3)]
    def alternates(self):
        class Tangent:
            def __init__(self,parent,other):self.parent,self.other=parent,other
            def six(self,j,x,u,h):
                return self.parent.six(j,x,u,h)+(self.other.six(j,x,u,h)-self.parent.old.six(j,x,u,h))
        return [Tangent(self,self.arc),Tangent(self,self.changed)]


class Material:
    def __init__(self,f,level):
        x=np.array([0.]);u=(2*np.arange(4)+1)*np.pi/4
        R,Z=f.basis(0,x,u,level[0],level[1]);self.basis=(R[0][0][None,:,None]*Z[0][:,None,:]).reshape(4,-1)
        self.base=[];self.ds=[];self.time=np.polynomial.chebyshev.chebvander([1.,-1.],level[2])
        for t in (0.,1.):
            h=t*np.pi/3;y=f.six(0,x,u,h)[0,0];self.base.append(y)
            self.ds.append(np.stack([a.six(0,x,u,h)[0,0]-y for a in f.alternates()]))
    def evaluate(self,c,a):
        radii=[]
        for i,tw in enumerate(self.time):
            cc=np.tensordot(tw,c,axes=1).reshape(-1,3)
            Y=self.base[i]+self.basis@cc+np.einsum("j,juc->uc",a.reshape(2,2)@tw[:2],self.ds[i])
            radii.append(float(np.linalg.norm((Y[0]-Y[1]+Y[2]-Y[3])/4)))
        return abs(radii[1]-radii[0])

class Paired(J.Observer):
    def calculate(self, c, a, count=0, normal_system=False):
        self.update(a)
        tw0 = self.g.time[0]
        initial = np.tensordot(tw0, c, axes=1).reshape(-1, 3)
        nt, ns = len(tw0), initial.size
        H = np.zeros((c.size, c.size)) if normal_system else None
        rhs = np.zeros(c.size) if normal_system else None
        rows = []
        report = dict(peak=-1., K=-1., max_signed_branch_debt=0., min_area=1e10,
                      initial_max_radius=0., retained_wings_sample_peak=0.)
        for gi, (j, x, u, B, unused_g, unused_wh, unused_kg, base) in enumerate(self.g.groups):
            y0 = base[0] + B @ initial
            g0, b0, normal0, area0 = forms(y0)
            k0, _ = spectrum(b0, g0)
            elliptic = k0[:, 0] * k0[:, 1] > 1.e-7
            branch = np.where(k0[:, 1] > 0., 1., -1.)
            fixed = np.repeat(((j == 0) & (x <= 1 - M.P.END + 1e-14)) |
                              ((j == 5) & (x >= M.P.END - 1e-14)), len(u))
            report["initial_max_radius"] = max(report["initial_max_radius"], float(np.linalg.norm(y0[0], axis=1).max()))
            for it, tw in enumerate(self.g.time):
                if it == 0:
                    y, I, II, n, area = y0, g0, b0, normal0, area0
                else:
                    y = base[it] + B @ np.tensordot(tw, c, axes=1).reshape(-1, 3)
                    I, II, n, area = forms(y)
                val, vec = spectrum(I-g0, g0)
                kap, kvec = spectrum(II, I)
                err = np.abs(val).max(axis=1)
                kmax = np.abs(kap).max(axis=1)
                def loc(site):
                    return [it, j, float(x[site // len(u)]), float(u[site % len(u)])]
                for key, vals in (("peak", err), ("K", kmax)):
                    idx = int(vals.argmax())
                    if vals[idx] > report[key]:
                        report[key] = float(vals[idx])
                        report[key+"_at"] = loc(idx)
                debt = np.where(elliptic, np.maximum(0., np.maximum(-branch*kap[:, 0], -branch*kap[:, 1])), 0.)
                if debt.max() > report["max_signed_branch_debt"]:
                    idx = int(debt.argmax())
                    report["max_signed_branch_debt"] = float(debt[idx])
                    report["debt_at"] = loc(idx)
                report["min_area"] = min(report["min_area"], float(area.min()))
                if fixed.any():
                    report["retained_wings_sample_peak"] = max(report["retained_wings_sample_peak"], float(err[fixed].max()))
                if normal_system and it:
                    scales = [g0[:, 0, 0], np.sqrt(g0[:, 0, 0]*g0[:, 1, 1]), g0[:, 1, 1]]
                    ht = np.zeros((ns, ns)); h0 = np.zeros_like(ht); cross = np.zeros_like(ht)
                    rt = np.zeros(ns); r0 = np.zeros(ns)
                    for (k, l), sc in zip(((0, 0), (0, 1), (1, 1)), scales):
                        weight = (np.sqrt(2.) if k != l else 1.) * np.maximum(.12, np.minimum(err+.003, 2.)**.65)/sc
                        def jac(q):
                            return (B[k+1, :, :, None]*q[l+1, :, None, :]
                                    +B[l+1, :, :, None]*q[k+1, :, None, :]).reshape(-1, ns)*weight[:, None]
                        dt, d0 = jac(y), jac(y0)
                        res = (I[:, k, l]-g0[:, k, l])*weight
                        ht += dt.T @ dt; h0 += d0.T @ d0; cross += dt.T @ d0
                        rt -= dt.T @ res; r0 += d0.T @ res
                    H += np.kron(np.outer(tw, tw), ht) + np.kron(np.outer(tw0, tw0), h0)
                    H -= np.kron(np.outer(tw, tw0), cross) + np.kron(np.outer(tw0, tw), cross.T)
                    rhs += np.kron(tw, rt) + np.kron(tw0, r0)
                if not count:
                    continue
                def physical(site, derivatives, phase):
                    weights = self.g.time[phase]
                    coeff = np.zeros((len(site), ns))
                    extra = np.zeros((len(site), len(a)//2))
                    for d, cov in derivatives:
                        coeff += (B[d, site, :, None]*cov[:, None, :]).reshape(len(site), ns)
                        extra += np.einsum("sc,scd->sd", cov, self.response[gi][phase][d, site])
                    return np.concatenate(((coeff[:, None, :]*weights[None, :, None]).reshape(len(site),-1),
                                           (extra[:, :, None]*weights[:2]).reshape(len(site),-1)), axis=1)
                def append(vals, site, grads, key):
                    rows.extend([(float(vals[i]), r, key) for i, r in zip(site, grads)])
                for sign, k in ((-1, 0), (1, 1)):
                    if it:
                        vals = sign*val[:, k]; ix = np.argsort(vals)[-count:]
                        uv = vec[ix, :, k]; v, w = uv[:, :1], uv[:, 1:]
                        def grad(q, s):
                            T = s*(v*q[1, ix]+w*q[2, ix])
                            return [(1, 2*v*T), (2, 2*w*T)]
                        # At a simple generalized eigenvalue the actual moving denominator
                        # contributes -(1+lambda) * v.T dI_0 v.
                        g = physical(ix, grad(y, sign), it)
                        g += physical(ix, grad(y0, -sign*(1+val[ix, k, None])), 0)
                        append(vals, ix, g, "metric")
                    vals = sign*kap[:, k]; ix = np.argsort(vals)[-count:]
                    uv = kvec[ix, :, k]; v, w = uv[:, :1], uv[:, 1:]
                    T = y[1, ix]*v + y[2, ix]*w
                    acc = y[3, ix]*v*v + 2*y[4, ix]*v*w + y[5, ix]*w*w
                    nn = n[ix]
                    tan = (acc-nn*M.dot(nn, acc)[:, None])/area[ix, None]
                    root = kap[ix, k, None]
                    q = [np.cross(y[2, ix], tan)-2*root*v*T, np.cross(tan, y[1, ix])-2*root*w*T,
                         v*v*nn, 2*v*w*nn, w*w*nn]
                    append(vals, ix, physical(ix, [(d, sign*f) for d,f in enumerate(q,1)], it), "curvature")
        if normal_system:
            diagonal = np.diag(H).copy()
            H.flat[::c.size+1] += .001 * (1+diagonal)
        return report, rows, H, rhs


def direction(rows, H, rhs, c, a, peak, curvature):
    vals = np.array([v for v,r,k in rows])
    metric = np.array([k=="metric" for v,r,k in rows])
    G = np.stack([r for v,r,k in rows])
    chosen = []
    for mask in (metric, ~metric):
        ids = np.flatnonzero(mask)
        units = []
        for i in ids[np.argsort(vals[ids])[::-1]]:
            row = G[i,:c.size]
            unit = row / max(np.linalg.norm(row), 1e-30)
            if any(abs(np.dot(unit,x))>.989 for x in units):
                continue
            chosen.append(i); units.append(unit)
            if len(units) == 35:
                break
    rays = cho_solve(cho_factor(H, overwrite_a=True), np.column_stack((rhs, G[chosen,:c.size].T)))
    R = np.zeros((c.size+a.size, rays.shape[1]+a.size))
    R[:c.size,:rays.shape[1]] = rays; R[c.size:,rays.shape[1]:] = np.eye(a.size)
    output = G@R
    scale = 1/np.maximum(1e-10, np.maximum(abs(output[metric]).max(axis=0), .2*abs(output[~metric]).max(axis=0)))
    scale = np.minimum(scale, .14/np.maximum(1e-12, abs(R[:c.size]).max(axis=0)))
    scale = np.minimum(scale, .75/np.maximum(1e-12, abs(R[c.size:]).max(axis=0)))
    R *= scale; output *= scale
    slope = np.where(metric, 1., max(.15,curvature-2.67)/max(peak, 1e-9))
    for improvement in (.06,.015,0.):
        bounds = np.where(metric,0.,curvature-slope*peak-improvement)-vals
        A = np.column_stack((output, -slope))
        box = np.column_stack((R[c.size:], np.zeros(a.size)))
        result = linprog(np.r_[np.zeros(R.shape[1]),1.],
                         A_ub=np.vstack((A,box,-box)), b_ub=np.r_[bounds,1.5-a,1.5+a],
                         bounds=[(-.6,.6)]*R.shape[1]+[(0,None)],method="highs")
        if result.success:
            yield R@result.x[:-1], float(result.fun)


def run(o):
    f = M.P.Family(o.parent); changed = M.P.Family(o.changed)
    arc = J.Arc.Family(o.parent,.56,3.5); out = Path(o.out)
    prev = sorted(out.glob("exchange-*.npz"),key=lambda x:int(x.stem.split("-")[-1]))
    if prev:
        source = prev[-1]
        with np.load(source) as z:
            c,a = z["c"].copy(),z["a"].copy()
            if str(z["field"])!=hashlib.sha256(c.tobytes()+a.tobytes()).hexdigest():
                raise ValueError("invalid joint field")
            binding=json.loads(str(z["identity"]))
            if [binding[k] for k in ("parent","arc","alternate")] != [f.physical,arc.physical,changed.physical]:
                raise ValueError("different joint full surface")
            level=tuple(z["level"])
    else:
        source = sorted(out.glob("physical-1-*.npz"))[-1]
        with np.load(source) as z:
            c=z["c"].copy();a=np.zeros(4);level=tuple(z["level"])
            if str(z["parent"])!=f.physical or str(z["field"])!=hashlib.sha256(c.tobytes()).hexdigest():
                raise ValueError("different return seed")
    identity=dict(parent=f.physical,arc=arc.physical,alternate=changed.physical,
                  previous_archive=hashlib.sha256(source.read_bytes()).hexdigest(),previous_fixed_target=f.original.metric_id,
                  mode="discover using each complete physical initial Gram",source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    background=Snapshot(f,arc,changed,c,a,level)
    identity.update(previous_field=hashlib.sha256(c.tobytes()+a.tobytes()).hexdigest(),
                    basis="periodic cardinal quintic on whole normalized meridian arclength")
    level=(o.spans,o.angular,o.temporal)
    c=np.zeros((level[2]+1,level[0],2*level[1]+1,3));a=np.zeros(4)
    label=Material(background,level)
    grids=[Paired(background,background.alternates(),level,(17,43,7),.269),
           Paired(background,background.alternates(),level,(21,49,9),.649)]
    # Use maxima on the real complete field to check metric and curvature rows.
    # Unequal shifts on the temporal slots force both endpoints to contribute.
    rng=np.random.default_rng(71496)
    trial_c=rng.normal(size=c.shape)*2e-5
    trial_a=np.array([.003,-.002,.002,.001])
    test_c=rng.normal(size=c.shape);test_c/=np.linalg.norm(test_c)
    test_a=np.array([.13,-.21,.06,.14]);test_direction=np.r_[test_c.ravel(),test_a]
    eps=2e-7
    value,sites,*_=grids[0].calculate(trial_c,trial_a,1)
    plus=grids[0].calculate(trial_c+eps*test_c,trial_a+eps*test_a)[0]
    minus=grids[0].calculate(trial_c-eps*test_c,trial_a-eps*test_a)[0]
    tests={}
    for name,key in (("metric","peak"),("curvature","K")):
        best=max((s for s in sites if s[2]==name),key=lambda s:s[0])
        if abs(best[0]-value[key])>1e-10:raise ArithmeticError("incompatible global maximum")
        fd=(plus[key]-minus[key])/(2*eps);ad=float(best[1]@test_direction)
        error=abs(fd-ad)/(1.+abs(ad))
        if error>1.5e-5:raise ArithmeticError((name,fd,ad,error))
        tests[name]=dict(center=value[key],fd=fd,actual_direction=ad,error=error)
    M.write(out,"pair-jacobian",dict(stage="actual whole-surface paired generalized eigenvalue fixture",tests=tests))
    records=[]
    for step in range(o.steps):
        left,lr,H,rhs=grids[0].calculate(c,a,3,True);right,rr,*_=grids[1].calculate(c,a,3)
        if step==0:
            M.write(out,"pair-initial",dict(stage="complete paired initial discovery",identity=identity,first=left,second=right,material=label.evaluate(c,a),unknowns=c.size+a.size))
        pm=max(left["peak"],right["peak"]);pk=max(left["K"],right["K"])
        radius=max(left["initial_max_radius"],right["initial_max_radius"])
        debt=max(left["max_signed_branch_debt"],right["max_signed_branch_debt"])
        margin=label.evaluate(c,a)-.1*radius
        won=False
        for d,lp in direction(lr+rr,H,rhs,c,a,pm,pk):
            for alpha in (1.,.65,.4,.25,.15,.08,.04,.02,.01):
                cc=c+alpha*d[:c.size].reshape(c.shape);aa=a+alpha*d[c.size:]
                first=grids[0].calculate(cc,aa)[0];second=grids[1].calculate(cc,aa)[0]
                if max(first["peak"],second["peak"])>=pm*(1-1e-6):continue
                if max(first["K"],second["K"])>max(2.67,pk)*1.00025:continue
                if max(first["initial_max_radius"],second["initial_max_radius"])>max(1.91,radius+1.e-5):continue
                if max(first["max_signed_branch_debt"],second["max_signed_branch_debt"])>max(.01,1.02*debt):continue
                if min(first["min_area"],second["min_area"])<=.004:continue
                radius1=max(first["initial_max_radius"],second["initial_max_radius"])
                mat=label.evaluate(cc,aa)
                if mat-.1*radius1<=min(.0004,margin-1e-8):continue
                c,a=cc,aa;won=True;sha=hashlib.sha256(c.tobytes()+a.tobytes()).hexdigest()
                dest=out/("discovery-"+str(step)+".npz")
                np.savez_compressed(dest,c=c,a=a,level=level,field=sha,identity=json.dumps(identity,sort_keys=True))
                M.write(out,"pair-step-"+str(step),dict(stage="accepted complete paired discovery",field=sha,
                        archive=hashlib.sha256(dest.read_bytes()).hexdigest(),first=first,second=second,lp=lp,scale=alpha,material=mat))
                records.append(sha);break
            if won:break
        if not won:break
    del grids
    check=Paired(background,background.alternates(),level,(29,67,15),.433)
    M.write(out,"pair-terminal",dict(stage="third complete paired observer",identity=identity,accepted=len(records),
            field=hashlib.sha256(c.tobytes()+a.tobytes()).hexdigest(),independent=check.calculate(c,a)[0],
            grid=[29,67,15],material=label.evaluate(c,a),fixed_new_metric=False))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("parent");parser.add_argument("changed");parser.add_argument("out")
    parser.add_argument("--steps",type=int,default=6)
    parser.add_argument("--spans",type=int,default=12);parser.add_argument("--angular",type=int,default=7)
    parser.add_argument("--temporal",type=int,default=3)
    run(parser.parse_args())
