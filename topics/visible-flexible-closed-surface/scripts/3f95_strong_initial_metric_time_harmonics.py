"""Clamped Cartesian time harmonics for a bridge with its measured initial full metric.

Angles v=u-eta and h=eta-eta0 are material coordinates after removing the ambient
rotation.  The fixed initial target is I_X(t,v+h), including its mixed term.
All proposed positions vanish at h=0 and have zero spatial two-jets at the cuffs.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve_triangular
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, lsmr


HERE = Path(__file__).resolve().parent
ETA0 = 1.035
HOT = (.005016632016632016, .005741772151898734, .026041666666666664,
       .08817671517671517, .10229690721649483, .1033203125, .1167682014388489,
       .354289, .35636798336798337, .359375, .9821476091476091)


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def emit(stage, **values):
    print(json.dumps(dict(stage=stage, **values), allow_nan=False), flush=True)


def sha(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def identifier(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def dot(a, b):
    return np.einsum("...c,...c->...", a, b)


def turn(a):
    return np.stack((-a[..., 1], a[..., 0], np.zeros_like(a[..., 0])), axis=-1)


def rotate(a, angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.stack((c*a[..., 0]-s*a[..., 1], s*a[..., 0]+c*a[..., 1], a[..., 2]), axis=-1)


def basis(n, t, derivative=0):
    knots = np.r_[np.zeros(6), np.arange(1, n)/n, np.ones(6)]
    controls = np.eye(n+5)[:, 3:-3]
    return BSpline(knots, controls, 5)(t, nu=derivative)


class Shapes:
    def __init__(self, n, m, t, angles, length):
        self.n, self.m, self.t, self.u, self.L = n, m, np.asarray(t), np.asarray(angles), length
        self.nu = len(angles)
        if self.nu <= 6*m or not np.allclose(self.u, angles[0]+2*np.pi*np.arange(self.nu)/self.nu, atol=2e-14, rtol=0):
            raise ValueError("Uniform full-circle angular quadrature must resolve both Fourier parities")
        self.phase = np.exp(1j*3*np.arange(1, m+1)*angles[0])
        self.freq = 3*np.arange(1, m+1)
        self.shape = (n-1, 1+2*m, 3)
        self.B = tuple(csr_matrix(basis(n, t, j)/length**j) for j in range(2))

    def synth(self, a):
        spec = np.zeros((len(a), self.nu//2+1, 3), dtype=complex)
        spec[:, 0] = self.nu*a[:, 0]
        spec[:, self.freq] = .5*self.nu*(a[:, 1::2]-1j*a[:, 2::2])*self.phase[None, :, None]
        return np.fft.irfft(spec, n=self.nu, axis=1)

    def analyze(self, a):
        ft = np.fft.rfft(a, axis=1)
        q = ft[:, self.freq]*self.phase.conj()[None, :, None]
        out = np.empty((len(a), 1+2*self.m, 3))
        out[:, 0], out[:, 1::2], out[:, 2::2] = ft[:, 0].real, q.real, -q.imag
        return out

    def angle_derivative(self, a):
        out = turn(a)
        out[:, 1::2] += self.freq[None, :, None]*a[:, 2::2]
        out[:, 2::2] -= self.freq[None, :, None]*a[:, 1::2]
        return out

    def radial(self, coeff, order):
        return (self.B[order] @ coeff.reshape(self.n-1, -1)).reshape(len(self.t), -1, 3)

    def jets(self, coeff):
        return self.synth(self.radial(coeff, 1)), self.synth(self.angle_derivative(self.radial(coeff, 0)))

    def adjoint(self, a, b):
        p, q = self.analyze(a), -self.angle_derivative(self.analyze(b))
        return (self.B[1].T @ p.reshape(len(p), -1) + self.B[0].T @ q.reshape(len(q), -1)).reshape(self.shape)


class Riesz:
    def __init__(self, n, m, length):
        x, w = np.polynomial.legendre.leggauss(6)
        t = ((np.arange(n)[:, None]+(1+x)*.5)/n).ravel()
        weight = np.tile(w/(2*n), n)
        mats = [basis(n, t, j)/length**j for j in range(3)]
        b, d, dd = [a.T @ (a*weight[:, None]) for a in mats]
        self.factors = []
        for k in 3*np.arange(m+1):
            p = 1+k*k
            self.factors.append(np.linalg.cholesky(d+p*b+.00008*(dd+2*p*d+p*p*b)))

    def apply(self, value, adjoint=False):
        out = np.empty_like(value)
        for j, L in enumerate(self.factors):
            sel = slice(0, 1) if j == 0 else slice(2*j-1, 2*j+1)
            q = value[:, sel].reshape(len(L), -1)
            r = solve_triangular(L, q, lower=True, trans=0 if adjoint else 1, check_finite=False)
            out[:, sel] = r.reshape(out[:, sel].shape)
        return out


class MetricOperator:
    def __init__(self, field, v, u):
        self.field = field
        self.e = np.mean(dot(v, v), axis=1)[:, None]
        self.g = np.mean(dot(u, u), axis=1)[:, None]
        self.cross = np.sqrt(2/(self.e*self.g))
        self.v, self.u = v, u
        self.riesz = Riesz(field.n, field.m, field.L)
        self.operator = LinearOperator((v.size, int(np.prod(field.shape))), matvec=self.mv, rmatvec=self.rmv, dtype=float)

    def target(self):
        return np.stack((dot(self.v, self.v)/self.e-1, self.cross*dot(self.v, self.u), dot(self.u, self.u)/self.g-1), axis=-1)

    def linear(self, a, b):
        return np.stack((2*dot(self.v, a)/self.e, self.cross*(dot(self.v, b)+dot(self.u, a)), 2*dot(self.u, b)/self.g), axis=-1)

    def mv(self, y):
        q = self.riesz.apply(y.reshape(self.field.shape))
        return self.linear(*self.field.jets(q)).ravel()

    def rmv(self, z):
        x, y, g = np.moveaxis(z.reshape(self.v.shape), -1, 0)
        a = (2*x/self.e)[..., None]*self.v+(y*self.cross)[..., None]*self.u
        b = (y*self.cross)[..., None]*self.v+(2*g/self.g)[..., None]*self.u
        return self.riesz.apply(self.field.adjoint(a, b), True).ravel()


def spectrum(x, y, z):
    m = (x+z)*.5
    return abs(m)+np.hypot((x-z)*.5, y)


def metrics(v, u, tv, tu, a, b, scale):
    tE, tF, tG = dot(tv, tv), dot(tv, tu), dot(tu, tu)
    e = np.sqrt(tE)[..., None]
    ratio = (tF/tE)[..., None]
    g = np.sqrt(tG-tF*tF/tE)[..., None]
    c, d, p, q = v/e, (u-ratio*v)/g, scale*a/e, scale*(b-ratio*a)/g
    ex, fx, gx = dot(c, c)-1, dot(c, d), dot(d, d)-1
    l = (ex+2*dot(c, p), fx+dot(c, q)+dot(p, d), gx+2*dot(d, q))
    quadratic = (dot(p, p), dot(p, q), dot(q, q))
    obs = tuple(i+j for i, j in zip(l, quadratic))
    direct = (dot(c+p, c+p)-1, dot(c+p, d+q), dot(d+q, d+q)-1)
    identity = max(float(np.max(abs(i-j))) for i, j in zip(obs, direct))
    err = spectrum(*direct)
    ij = np.unravel_index(np.argmax(err), err.shape)
    return (float(err[ij]), float(np.sum(err**2)), float(np.max(spectrum(*l))),
            float(np.max(spectrum(*quadratic))), identity, tuple(int(i) for i in ij))


def select_modes(op, modes):
    data = np.fft.rfft(op.target(), axis=1)/op.field.nu
    power = np.mean(np.sum(abs(data)**2, axis=-1), axis=0)
    order = np.argsort(-power[1:])+1
    kept = [int(k) for k in order if k < op.field.nu//2 and k % 3 == 0][:modes]
    z = max(float(power[1:].sum()), 1.e-45)
    return data, kept, [(int(k), float(power[k]/z)) for k in order[:12]], float(sum(power[k] for k in kept)/z)


def fit(op, count, iterations, damp):
    data, kept, top, captured = select_modes(op, count)
    emit("initial-full-metric-angular-spectrum", kept=kept, leading_fraction=top, kept_nonconstant_power=captured)
    controls = {}
    t0 = op.field.u[0]
    for k in kept:
        raw = 2*data[:, k]*np.exp(-1j*k*t0)
        harmonic = raw[:, None, :]*np.exp(1j*k*op.field.u)[None, :, None]
        for parity, rhs in (("cos", harmonic.real), ("sin", -harmonic.imag)):
            result = lsmr(op.operator, rhs.ravel(), damp=damp, maxiter=iterations, atol=2e-9, btol=2e-9)
            response = op.riesz.apply(result[0].reshape(op.field.shape))
            controls[k, parity] = response
            emit("whole-position-harmonic-solve", frequency=k, parity=parity, iterations=int(result[2]),
                 relative_training_residual=float(np.linalg.norm(op.mv(result[0])-rhs.ravel())/max(np.linalg.norm(rhs),1e-30)),
                 position_controls_sha256=hashlib.sha256(response.astype("<f8").tobytes()).hexdigest())
    return controls

class Actual:
    def __init__(self, manifest, prefix):
        A = load("3f95_strong_ascending_vertical_positions")
        self.A = A
        if prefix:
            doc = json.loads(prefix.read_text())
            files = {k: Path(v["path"]) for k, v in doc.items()}
            if set(files) != {"collar", "port", "frozen", "seed", "native_grid", "native_coeff", "native_certificate"} or any(sha(p) != doc[k]["sha256"] for k, p in files.items()):
                raise ValueError("The complete independently prepared seven-file input changed")
            seq = [files[k] for k in ("collar", "port", "frozen", "seed")]
            A.R.B.original_prefix = lambda o: (seq, files["native_grid"], files["native_coeff"])
            self.identity = {k:v["sha256"] for k,v in doc.items()}
        else:
            doc = json.loads(manifest.read_text())
            checked = A.S.module("3f95_strong_99958_whole_manifest").checked(doc)
            self.identity = {k:sha(v) for k,v in checked.items()}
            ancestor = doc.get("exact_nest_parent")
            self.identity["exact_nest_parent"] = sha(ancestor) if ancestor else None
            self.identity["mounted_parent_family"] = doc.get("complete_family")
            self.identity["mounted_parent_metric"] = doc.get("complete_metric")
        self.F = A.initial(NS(manifest=manifest, work=None, legacy_source=None))
        self.L = self.F.L
        self.identity.update(definition="induced full Gram at eta0 of the literal clamped parent and fixed canonical chart",
                             reference_phase=ETA0.hex(), material="s=L*t, u fixed, v=u-eta")
        self.identity["bridge_initial_metric_sha256"] = identifier(self.identity)
        self.first = A.module("3f95_strong_material_warp").pair_jets

    def tensor(self, t, angles):
        F = self.F
        if F.mark_identical:
            # Replay evaluates the entire native collar trace in the given angular tensor grid.
            q = F.rp.Replay(F.br, F.real_ends, angles)
            result = [[], []]
            for start in range(0, len(t), 7):
                tt = t[start:start+7]
                v, w = q.jets(F.seed, tt, ((1, 0), (0, 1)))
                for win, m, coeff in F.records:
                    sel = (tt >= win[0]) & (tt <= win[1])
                    if not np.any(sel):
                        continue
                    loc = (tt[sel]-win[0])/(win[1]-win[0])
                    for value, a, b in ((v, 1, 0), (w, 0, 1)):
                        radial = F.br.radial(loc, len(coeff)+1, a) @ coeff/(F.L*(win[1]-win[0]))**a
                        value[sel] += np.einsum("ij,ucj->iuc", radial, F.br.angular(self.A.R.desc(m), angles, b), optimize=True)
                result[0].append(v)
                result[1].append(w)
            return tuple(np.concatenate(v) for v in result)
        output = [[], []]
        for start in range(0, len(t), 2):
            tr = t[start:start+2]
            tt, uu = np.repeat(tr, len(angles)), np.tile(angles, len(tr))
            y, theta, J = F.clock.coords(tt, uu)
            y = np.clip(y, 0, 1)
            v, w = self.first(F.br, F.real_ends, F.seed, y, theta)
            for rec in F.records:
                a, b = self.A.S.full.paired(F.br, rec, y, theta, ((1,0),(0,1)), F.L)
                v += a
                w += b
            p, q, r, z = J.T
            canonical = (p[:, None]*v+q[:, None]*w, r[:, None]*v+z[:, None]*w)
            for dst, raw in zip(output, canonical):
                dst.append(rotate(raw, theta-uu).reshape(len(tr), -1, 3))
        return tuple(np.concatenate(v) for v in output)


class Synthetic:
    L = 1.23
    n = 16
    amp = .0002

    def tensor(self, t, u):
        t, u = np.asarray(t), np.asarray(u)
        b, d = basis(self.n, t)[:,4,None], basis(self.n,t,1)[:,4,None]/self.L
        z = np.ones((len(t),len(u)))
        v = np.stack((0*z,0*z,z+self.amp*d*np.cos(3*u)),axis=-1)
        w = np.stack((0*z,z,-3*self.amp*b*np.sin(3*u)),axis=-1)
        return v,w


def rhs_steps(controls, field, h):
    a = np.zeros(field.shape)
    for (k, parity), value in controls.items():
        angle = k*h
        a += (-2*np.sin(angle*.5)**2 if parity == "cos" else np.sin(angle))*value
    return a


def verify(data, controls, n, m, t, u, factors, label, phase_stride):
    field = Shapes(n,m,t,u,data.L)
    v,w = data.tensor(t,u)
    step = 2*np.pi/len(u)
    indices = np.unique(np.r_[np.arange(0, int(np.floor(ETA0/step))+1, phase_stride),
                              int(np.floor(ETA0/step))]).astype(int)
    phases = [(-j*step,j) for j in indices]
    phases.append((-ETA0,None))
    values = {a:dict(peak=-1., squared=0., linear=0., beta_squared=0., identity=0., count=0) for a in factors}
    for h,j in phases:
        if j is None:
            tv,tw = data.tensor(t,u+h)
        else:
            tv,tw = np.roll(v,j,axis=1),np.roll(w,j,axis=1)
        av,au = field.jets(rhs_steps(controls,field,h))
        for scale,row in values.items():
            peak,squared,linear,quad,check,ij = metrics(v,w,tv,tw,av,au,scale)
            if peak>row["peak"]:
                row.update(peak=peak,at=[float(t[ij[0]]),float(u[ij[1]]),float(ETA0+h)])
            row["squared"]+=squared
            row["count"]+=len(t)*len(u)
            row["linear"]=max(row["linear"],linear)
            row["beta_squared"]=max(row["beta_squared"],quad)
            row["identity"]=max(row["identity"],check)
    for scale,row in values.items():
        if row["identity"]>6e-13 or row["peak"]>row["linear"]+row["beta_squared"]+6e-13:
            raise ArithmeticError("Whitened full initial Gram does not match the exact linear and quadratic evaluation")
        row["rms"] = float(np.sqrt(row.pop("squared")/row.pop("count")))
        row["scale"] = scale
    emit("physical-full-initial-Gram", grid=label, radial=len(t), angles=len(u), phases=len(phases), values=list(values.values()))
    return values


def fixture():
    data = Synthetic()
    rng = np.random.default_rng(17013)
    t = np.unique(np.r_[np.linspace(0,1,41),HOT])
    u = .017+2*np.pi*np.arange(60)/60
    field = Shapes(data.n,4,t,u,data.L)
    v,w = data.tensor(t,u)
    op = MetricOperator(field,v,w)
    y,z = rng.normal(size=op.operator.shape[1]),rng.normal(size=op.operator.shape[0])
    lhs,rhs = op.mv(y)@z, y@op.rmv(z)
    adj = abs(lhs-rhs)/max(abs(lhs),abs(rhs),1)
    cs,ss = np.zeros(field.shape),np.zeros(field.shape)
    cs[4,1,2],ss[4,2,2] = data.amp,-data.amp
    coeff = {(3,"cos"):cs,(3,"sin"):ss}
    result = verify(data,coeff,data.n,4,t,u,[0.,1.],"exact-clamped-moving-ripple",1)
    k=3
    spectrum0=np.fft.rfft(op.target(),axis=1)/len(u)
    raw=2*spectrum0[:,k]*np.exp(-1j*k*u[0])
    harmonic=raw[:,None,:]*np.exp(1j*k*u)[None,:,None]
    h=-.3285
    shift=data.tensor(t,u+h)
    shifted=np.stack((dot(shift[0],shift[0])/op.e-1,op.cross*dot(*shift),dot(shift[1],shift[1])/op.g-1),axis=-1)
    ft=np.fft.rfft(shifted-op.target(),axis=1)/len(u)
    line=(np.cos(k*h)-1)*harmonic.real-np.sin(k*h)*harmonic.imag
    shift_error=float(abs(ft[:,k]-np.fft.rfft(line,axis=1)[:,k]/len(u)).max())
    seam=max(float(abs(basis(data.n,[0.,1.],j)).max()) for j in range(3))
    if adj>1.5e-12 or result[1.]["peak"]>4e-15 or result[0.]["peak"]<1e-4 or shift_error>2e-15 or seam!=0.:
        raise ArithmeticError(("Moving-ripple physical test failed",adj,result,shift_error,seam))
    emit("time-harmonic-physical-fixture", adjoint=adj, exact_position_gram=result[1.]["peak"],
         unchanged_rotating_family=result[0.]["peak"], shifted_signal_error=shift_error, two_jets_at_both_cuffs=seam)


def main(o):
    if bool(o.manifest)==bool(o.prefix):
        raise ValueError("Supply exactly one actual bound manifest or authenticated seven-file prefix")
    data=Actual(o.manifest,o.prefix)
    emit("actual-initial-full-metric",inputs=data.identity)
    t=np.unique(np.r_[np.linspace(0,1,o.radial),HOT, np.linspace(0,.16,31)])
    u=2*np.pi*np.arange(o.angles)/o.angles
    field=Shapes(o.spans,o.spatial,t,u,data.L)
    v,w=data.tensor(t,u)
    model=MetricOperator(field,v,w)
    controls=fit(model,o.temporal,o.iterations,o.damp)
    scales=(0.,.125,.25,.5,.75,1.)
    train=verify(data,controls,o.spans,o.spatial,t,u,scales,"design",2)
    independent_t=np.unique(np.r_[0.,1.,HOT,(np.arange(o.radial+11)+.39)/(o.radial+12),np.linspace(.00002,.16,35)])
    independent_u=2*np.pi*(np.arange(o.angles+30)+.37)/(o.angles+30)
    checks=verify(data,controls,o.spans,o.spatial,independent_t,independent_u,scales,"independent-shifted-entire-circle",1)
    feasible=[s for s in scales if s>0 and train[s]["peak"]<train[0.]["peak"] and checks[s]["peak"]<checks[0.]["peak"]]
    selected=min(feasible,key=lambda s:max(train[s]["peak"],checks[s]["peak"])) if feasible else 0.
    stored={f"{k}_{parity}":selected*c for (k,parity),c in controls.items()}
    np.savez(o.output,**stored)
    emit("time-harmonic-physical-pilot-result",selected_scale=selected,shape_sha256=sha(o.output),
         problem=data.identity["bridge_initial_metric_sha256"], before=[train[0.]["peak"],checks[0.]["peak"]],
         after=[train[selected]["peak"],checks[selected]["peak"]],
         scope="two sampled full-coordinate bridge grids and measured time phases; no global geometry or tolerance certificate")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fixture",action="store_true")
    ap.add_argument("--manifest",type=Path)
    ap.add_argument("--prefix",type=Path)
    ap.add_argument("--output",type=Path,default=Path("harmonic-response.npz"))
    ap.add_argument("--spans",type=int,default=32)
    ap.add_argument("--spatial",type=int,default=12)
    ap.add_argument("--temporal",type=int,default=3)
    ap.add_argument("--radial",type=int,default=85)
    ap.add_argument("--angles",type=int,default=144)
    ap.add_argument("--iterations",type=int,default=90)
    ap.add_argument("--damp",type=float,default=.018)
    args=ap.parse_args()
    if args.fixture:
        fixture()
    else:
        main(args)
