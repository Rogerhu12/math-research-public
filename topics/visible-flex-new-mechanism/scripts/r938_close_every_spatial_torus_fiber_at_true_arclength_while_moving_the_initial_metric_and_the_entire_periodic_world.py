"""Two-period spatial torus reconstruction with a movable initial metric and closed, equal-length fibers."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull, cKDTree, distance

from r938_move_the_actual_fibers_of_the_helix_torus_with_periodic_world_bending_fields_and_a_prescribed_macro_chord import frame, trig

PI = np.pi
TAU = 2 * PI


def dot(a, b):
    return np.sum(a*b, axis=-1)


def norm(a):
    return np.linalg.norm(a, axis=-1)


def atlas_terms():
    # (center/section, q trigonometric index, angle trigonometric index, local Cartesian component)
    initial = [(0, q, 0, j) for q in (0, 3, 4) for j in (1, 2)]
    initial += [(1, q, a, j) for q in (0, 3) for a in (3, 4, 5, 6) for j in range(3)]
    terminal = [(0, q, 0, j) for q in range(7) for j in range(3)]
    terminal += [(1, q, a, j) for q in (0, 1, 2, 3, 4) for a in (1, 2, 3, 4) for j in range(3)]
    terminal += [(1, 0, a, j) for a in (5, 6, 7, 8) for j in range(3)]
    middle = [(0, q, 0, j) for q in range(5) for j in range(3)]
    middle += [(1, q, a, j) for q in (0, 3) for a in (1, 2, 3, 4) for j in range(3)]
    return (initial, terminal, middle)


class Family:
    def __init__(self, cfg):
        self.rho = cfg["rho"]
        self.seed = cfg["initial_threefold"]
        self.terms = atlas_terms()
        self.stops = np.cumsum([0]+[len(x) for x in self.terms])

    def controls(self, coeff, t):
        center = np.zeros((7, 3))
        section = np.zeros((7, 9, 3))
        # Angle alpha=0 is the original outer diameter. A true noncentral
        # threefold shape starts the run, and its coefficients remain free.
        section[0, 1, 1] = -1
        section[0, 2, 2] = -1
        section[0, 3, 1] = -self.seed
        section[0, 4, 2] = self.seed
        for terms, lo, hi, w in zip(self.terms, self.stops, self.stops[1:], (1., t, 4*t*(1-t))):
            for (kind, q, a, j), val in zip(terms, coeff[lo:hi]):
                if kind:
                    section[q, a, j] += w*val
                else:
                    center[q, j] += w*val
        return center, section


class Layout:
    def __init__(self, family, nq, na, nv, shift):
        self.family = family
        self.nq, self.na, self.nv = nq, na, nv
        self.q = np.r_[TAU*(np.arange(nq)+shift)/nq, 0., PI]
        self.alpha = TAU*np.arange(na)/na
        self.v = TAU*(np.arange(nv)+shift*.61)/nv
        self.Q = [trig(self.q, 3, i) for i in range(3)]
        self.A = [trig(self.alpha, 4, i) for i in range(3)]
        C, T, N, B, W, Wq, K, Kq, spin, spinq = frame(self.q)
        self.C = C
        self.Cq = W[:, None]*T
        self.Cqq = Wq[:, None]*T + (W*K)[:, None]*N
        self.frame = np.stack([T, N, B], axis=2)
        self.omega = np.stack((spin, 0*spin, K), axis=1)
        self.omegaq = np.stack((spinq, 0*spin, Kq), axis=1)
        self.freq = np.arange(na//2+1)
        self.ra = family.rho

    def physical(self, x):
        return np.einsum("qij,qvj->qvi", self.frame, x, optimize=False)

    def primitive(self, z):
        # Periodic primitive, mean zero subtracted analytically, anchored at zero.
        c = np.fft.rfft(z, axis=1)
        c[:, 0] = 0.
        if self.na % 2 == 0:
            c[:, -1] = 0.  # its real cosine primitive vanishes at every node
        c[:, 1:] /= 1j*self.freq[None, 1:]
        ans = np.fft.irfft(c, n=self.na, axis=1)
        return ans-ans[:, :1]

    def base(self, coeff, t):
        cc, ss = self.family.controls(coeff, t)
        def S(i, j):
            return np.einsum("qi,iaj,va->qvj", self.Q[i], ss, self.A[j], optimize=True)
        s, sq, sqq = [S(i, 0) for i in range(3)]
        sa, saq, saqq = [S(i, 1) for i in range(3)]
        saa = S(0, 2)
        speed = np.maximum(norm(sa), 1.e-9)
        speedq = dot(sa, saq)/speed
        speedqq = (dot(saq, saq)+dot(sa, saqq)-speedq**2)/speed
        ell = np.mean(speed, axis=1, keepdims=True)
        ellq = np.mean(speedq, axis=1, keepdims=True)
        ellqq = np.mean(speedqq, axis=1, keepdims=True)
        va = speed/ell
        vq = self.primitive((speedq-va*ellq)/ell)
        u = self.alpha[None, :]+self.primitive(va)
        scale = self.ra/ell[:, :, None]
        logq = (ellq/ell)[:, :, None]
        x = (self.Q[0]@cc)[:, None, :] + scale*s
        xq = (self.Q[1]@cc)[:, None, :] + scale*(sq-logq*s)
        xqq = (self.Q[2]@cc)[:, None, :] + scale*(sqq-2*logq*sq+
                    (2*logq**2-(ellqq/ell)[:, :, None])*s)
        xa = scale*sa
        xaq = scale*(saq-logq*sa)
        xaa = scale*saa
        om, omq = self.omega[:, None, :], self.omegaq[:, None, :]
        y = self.C[:, None, :]+self.physical(x)
        yq = self.Cq[:, None, :]+self.physical(xq+np.cross(om,x))
        yqq = self.Cqq[:, None, :]+self.physical(xqq+2*np.cross(om,xq)+
                      np.cross(omq,x)+np.cross(om,np.cross(om,x)))
        ya = self.physical(xa)
        yqa = self.physical(xaq+np.cross(om,xa))
        yaa = self.physical(xaa)
        return (y,yq,ya,yqq,yqa,yaa,u,vq,va,speed)

    def align(self, row, u):
        # Four neighboring angular knots, on their actual lifted material angles.
        idx = np.array([np.searchsorted(x, self.v, side="right")-1 for x in u])
        ids = idx[:, :, None]+np.arange(-1,3)[None,None,:]
        cycle, wrapped = np.divmod(ids, self.na)
        qi = np.arange(self.nq)[:, None, None]
        ang = u[qi,wrapped] + TAU*cycle
        values = row[qi,wrapped]
        result = np.zeros((self.nq,self.nv))
        for j in range(4):
            weight = np.ones_like(result)
            for k in range(4):
                if k != j:
                    denom = ang[:,:,j]-ang[:,:,k]
                    denom = np.where(abs(denom)>1.e-12,denom,1.e-12)
                    weight *= (self.v[None,:]-ang[:,:,k])/denom
            result += weight*values[:,:,j]
        return result

    def state(self, coeff, t, stroke, init_half=None):
        y,yq,ya,yqq,yqa,yaa,u,vq,va,speed = self.base(coeff,t)
        delta = y[-2,0]-y[-1,0]
        half = .5*norm(delta)
        required = half if init_half is None else init_half-t*stroke
        shift = .5*(required/max(half,1.e-9)-1)*delta
        qc,qs = np.cos(self.q)[:,None,None],np.sin(self.q)[:,None,None]
        y += qc*shift
        yq -= qs*shift
        yqq -= qc*shift
        # Everything below is evaluated in this frame's *physical* raw angle;
        # the two metric components are then sent to the same material angle.
        tangent = ya/(self.ra*va[:,:,None])
        fixed = yq-(vq/va)[:,:,None]*ya
        shear = dot(fixed,tangent)
        orth = norm(fixed-shear[:,:,None]*tangent)
        area_vector = np.cross(yq,ya)
        area = np.maximum(norm(area_vector),1.e-10)
        normal = area_vector/area[:,:,None]
        E, F, G = dot(yq,yq),dot(yq,ya),dot(ya,ya)
        A,B,C = dot(normal,yqq),dot(normal,yqa),dot(normal,yaa)
        trace = (A*G+C*E-2*B*F)/area**2
        d = np.sqrt(np.maximum(0,trace**2-4*(A*C-B**2)/area**2))
        curv = .5*(abs(trace)+d)
        short = slice(0,self.nq)
        flat = lambda a:a[short]
        min_arc = np.min(np.diff(np.c_[u[:self.nq],np.full(self.nq,TAU)],axis=1),axis=1)
        return dict(X=flat(y), N=flat(normal), K=flat(curv), L=self.align(flat(orth),flat(u)),
                    F=self.align(flat(shear),flat(u)), min_speed=float(speed.min()),
                    min_jac=float(area.min()), min_arc=min_arc, material_map=flat(u), initial_half=float(half),
                    corrected_half=float(norm(y[-2,0]-y[-1,0])/2), shift=shift, fix_min=float(required))

    def reference_and_states(self, coeff, times, stroke):
        base = self.state(coeff,0.,stroke)
        return base,[self.state(coeff,t,stroke,base["initial_half"]) for t in times]


def ball(s, r, stride=1):
    X = s["X"][:,::stride].reshape(-1,3)
    N = s["N"][:,::stride].reshape(-1,3)
    tree = cKDTree(X)
    results = []
    for sign in (-1,1):
        dist, ids = tree.query(X+sign*r*N,k=2)
        nearest = np.where(ids[:,0]==np.arange(len(X)),dist[:,1],dist[:,0])
        results.append((r-nearest)/r)
    return results


def relative(base, s):
    denominator=np.maximum(abs(base["L"]),1.e-7)
    scale=s["L"]/denominator
    shear=(s["F"]-base["F"])/denominator
    E=scale**2+shear**2-1
    residual=.5*(abs(E)+np.sqrt(E**2+4*shear**2))
    return scale,shear,residual


def objective(layout, coeff, stroke, times, cfg):
    base, states = layout.reference_and_states(coeff,times,stroke)
    # The working radius uses a fixed declared estimate. Reporting separately
    # tests one tenth of the actual initial sampled diameter on each layout.
    r=cfg["working_radius"]
    items=[]
    def add(a, weight):
        a=np.asarray(a)
        items.append(weight*a.ravel()/np.sqrt(a.size))
    for s in [base]+states:
        add(np.maximum(0,s["K"][:,::2]*r-.985),cfg["curvature_weight"])
        for b in ball(s,r,2):
            add(np.maximum(b,0),cfg["ball_weight"])
        add(np.maximum(.18-s["min_arc"]*layout.na/TAU,0),3.)
        add(np.maximum(.17-s["L"],0),1.)
    for s in states:
        scale,shear,_=relative(base,s)
        add(np.log(np.maximum(scale,.02)),1.)
        add(shear,1.)
    # Discourage gratuitous changes of the selected first frame, while allowing
    # it to move so that the entire resulting family shares its actual metric.
    a,b,c=layout.family.stops[1:]
    add(coeff[:a],cfg["initial_penalty"])
    add(coeff[a:b],.05)
    add(coeff[b:c],.07)
    return np.concatenate(items)

def diameter(X):
    points=X.reshape(-1,3)
    hull=points[ConvexHull(points).vertices]
    return float(distance.pdist(hull).max())


def origin_diameter_envelope(family, coeff):
    # For the unshifted initial frame, |gamma|<=1.25.  The two original
    # first modes give |S_original|=1 and mean(Sa . original_unit_tangent)=1.
    c,s=family.controls(coeff,0.)
    residual=s.copy()
    residual[0,1,1]+=1
    residual[0,2,2]+=1
    ell_min=1-.5*np.sum(abs(residual[:,1,1]+residual[:,2,2]))
    max_section=1+np.sum(norm(residual))
    return float(2*(1.25+np.sum(norm(c))+family.rho*max_section/max(ell_min,1.e-12)))


def full_check(family, coeff, cfg, spec, stroke):
    layout=Layout(family,*spec)
    times=cfg["held_times"]
    base,states=layout.reference_and_states(coeff,times,stroke)
    Dlo=diameter(base["X"])
    Dup=origin_diameter_envelope(family,coeff)
    report=[]
    for t,s in zip([0.]+times,[base]+states):
        scale, shear, em=relative(base,s)
        r0=.10*Dlo
        b0=ball(s,r0)
        bu=ball(s,.10*Dup)
        actual_material=np.stack([layout.align(s["X"][:,:,j],s["material_map"]) for j in range(3)],axis=2)
        assert layout.nv%2==0
        opposite_centers=.5*(actual_material+np.roll(actual_material,layout.nv//2,axis=1))
        asymmetry=norm(opposite_centers-np.mean(opposite_centers,axis=1,keepdims=True)).max()
        report.append(dict(t=t,initial_sample_diameter=Dlo,initial_origin_diameter_envelope=Dup,
            sampled_diameter=diameter(s["X"]),true_formula_half_chord_change=abs(s["corrected_half"]-base["corrected_half"]),
            max_registered_opposite_center_fluctuation=float(asymmetry),gram_peak=float(np.max(em)),gram_rms=float(np.sqrt(np.mean(em**2))),
            min_angular_step=float(s["min_arc"].min()),min_section_speed=s["min_speed"],min_material_height=float(np.min(s["L"])),
            min_integration_chart_area=s["min_jac"],max_abs_curvature=float(s["K"].max()),
            r_lower_times_curvature=float(r0*s["K"].max()),min_arc_normal_ratio=float(scale.min()),
            signed_ball_penetrations_at_diameter_lower=[r0*float(x.max()) for x in b0],
            signed_ball_penetrations_at_diameter_envelope=[.1*Dup*float(x.max()) for x in bu],
            angular_coefficient_relative_error_exact=0))
    return dict(layout=spec,frames=report)


def report_summary(steps):
    return [dict(t_max=max(k["t"] for k in c["frames"]),
        max_g=max(k["gram_peak"] for k in c["frames"]),max_curvature=max(k["max_abs_curvature"] for k in c["frames"]),
        initial_curvature=c["frames"][0]["max_abs_curvature"],initial_Dlo=c["frames"][0]["initial_sample_diameter"],
        initial_D_envelope=c["frames"][0]["initial_origin_diameter_envelope"],
        final_macro=c["frames"][-1]["true_formula_half_chord_change"],
        worst_ball_at_Dlo=max(max(k["signed_ball_penetrations_at_diameter_lower"]) for k in c["frames"]),
        min_section_speed=min(k["min_section_speed"] for k in c["frames"])) for c in steps]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    output=Path(sys.argv[2]);start=time.perf_counter_ns()
    report=dict(stages=[],repeated_science_evaluations=0,
                initial_metric="pullback of the selected nonsymmetric first frame on its own arclength labels")
    def save():
        report["elapsed_ns"]=time.perf_counter_ns()-start
        (output/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
    fam=Family(cfg);layout=Layout(fam,*cfg["work_grid"])
    count=int(fam.stops[-1]);coeff=np.zeros(count)
    limits=np.repeat(np.asarray(cfg["coefficient_limits"]),np.diff(fam.stops))
    report.update(controls=count,control_counts=np.diff(fam.stops).tolist(),rho=fam.rho,
                  seed_threefold=fam.seed)
    for j,(stroke,nfev) in enumerate(cfg["stages"]):
        calls=[0]
        def fun(x):
            calls[0]+=1
            return objective(layout,x,stroke,cfg["training_times"],cfg)
        before=float(norm(fun(coeff)))
        ans=least_squares(fun,coeff,bounds=(-limits,limits),jac="2-point",
            max_nfev=nfev,method="trf",diff_step=2.e-5,x_scale="jac",
            ftol=1.e-6,xtol=1.e-6,gtol=1.e-7)
        coeff=ans.x
        file="closed-unit-fiber-stage-%d.npz"%j
        np.savez_compressed(output/file,coeff=coeff,rho=fam.rho,seed_threefold=fam.seed,
                           stroke=stroke,term_counts=np.diff(fam.stops))
        checks=[full_check(fam,coeff,cfg,spec,stroke) for spec in cfg["held_grids"]]
        stat=dict(stroke=stroke,file=file,start_norm=before,end_norm=float(norm(ans.fun)),calls=calls[0],
            true_nfev=int(ans.nfev),jacobians=int(ans.njev or 0),status=int(ans.status),message=str(ans.message),
            optimality=float(ans.optimality),active_bounds=int(np.sum(ans.active_mask!=0)),checks=checks)
        report["stages"].append(stat);save()
        print("CLOSED_ARCLENGTH_TORUS_STAGE",j,stroke,calls[0],before,stat["end_norm"],json.dumps(report_summary(checks)),flush=True)
    print("CLOSED_ARCLENGTH_TORUS_FINAL",json.dumps([report_summary(s["checks"]) for s in report["stages"]]),flush=True)


if __name__=="__main__":
    main()
