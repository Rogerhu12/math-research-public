"""March and independently price a labelled threefold Cauchy family on the fixed 53d waist."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np

REFERENCES = {
    "53d": ("53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d",
            "275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5"),
    "e72": ("e72fdcf59f8ea586e27b8cbed8cbf57cc0aea26836d5ce28712d2248724f1dd6",
            "1bcb5c105dd2bca8376c30afb22f0f194cb9bd9685f2298555cfe05f7fd7a554"),
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dot(a, b):
    return np.sum(a * b, axis=-1)


def reference_table(family, chart, p):
    count = 2 * len(family.reference[0].ks) + 5
    u = 2 * np.pi * np.arange(count) / count
    sign = 1 if chart == 0 else -1
    rows = []
    for block in np.array_split(p, max(1, (len(p) + 23) // 24)):
        x = block if chart == 0 else 1 - block
        jets = family._jets(chart, x, u, 0., family.reference, False)
        _, V, U, D, M, H = np.moveaxis(jets, -2, 0)
        E, G = dot(V, V).mean(axis=1), dot(U, U).mean(axis=1)
        Ep = 2 * sign * dot(V, D).mean(axis=1)
        Gp = 2 * sign * dot(U, M).mean(axis=1)
        Gpp = 2 * (dot(M, M) - dot(D, H)).mean(axis=1)
        if np.max(abs(dot(V, U).mean(axis=1) / np.sqrt(E * G))) > 2e-12:
            raise ValueError("incorrect angular mean")
        f, sp = np.sqrt(G), np.sqrt(E)
        fs = Gp / (2 * f * sp)
        K = (Ep * Gp / E + Gp**2 / G - 2 * Gpp) / (4 * E * G)
        rows.append(np.column_stack((f, sp, fs, K, Ep / (2 * sp))))
    return np.vstack(rows)


def initial(u, A, B, C, f, fs, sign):
    def theta(v):
        return v + A * np.sin(3*v) + B * np.sin(6*v) + C * np.cos(6*v)

    speed = 1 + 3*A*np.cos(3*u) + 6*B*np.cos(6*u) - 6*C*np.sin(6*u)
    derivative = -9*A*np.sin(3*u) - 36*B*np.sin(6*u) - 36*C*np.cos(6*u)
    if 1 - 3*abs(A) - 6*np.hypot(B, C) <= abs(fs):
        raise ValueError("Frenet data fail the analytic transversality bound")
    phase = 2*np.pi/3
    g, w = np.polynomial.legendre.leggauss(64)
    # (exp(i*phase)-1) P(u) is the integral of the physical tangent over one sector.
    z = 1j*f*phase/2 * (np.exp(1j*theta(u[:,None] + phase*(1+g)/2)) @ w) / (np.exp(1j*phase)-1)
    def vector(z):
        return np.column_stack((z.real, z.imag, np.zeros(len(z))))
    X = vector(z)
    T, nu = vector(1j*np.exp(1j*theta(u))), vector(-np.exp(1j*theta(u)))
    axis = np.array([0., 0., 1.])
    al = -fs / speed
    co = np.sqrt(1-al**2)
    # Outward p increases in opposite directions on the two halves. The chosen
    # normal has positive angular form and agrees across their signed join.
    V = al[:,None]*nu + sign*co[:,None]*axis
    normal = co[:,None]*nu - sign*al[:,None]*axis
    b = fs*derivative / (f*speed**2*co)
    h = speed*co/f
    return np.column_stack((X, V, T, normal, b, h)), f*speed[:,None]*nu


def angular(values, count, order, shift):
    m = len(values)
    k = np.arange(m//2+1)
    coeff = np.fft.rfft(values, axis=0)/m
    if m % 2 == 0:
        coeff[-1] *= .5
    phase = (1j*k)**order * np.exp(2j*np.pi*shift*k/count)
    return count*np.fft.irfft(coeff*phase[:,None], n=count, axis=0)


def audit(family, chart, pp, data, count, offset, prefixes):
    cuts = (.071, .293, .513, .732, .922)
    qs = np.array([l + (r-l)*t for l, r in zip(pp, pp[1:]) for t in cuts])
    metric = iter(reference_table(family, chart, qs))
    gram = kappa = gauss = 0.
    site = None
    prefix = {}
    for i, (l, r) in enumerate(zip(pp, pp[1:])):
        span = r-l
        x, v, b = data[i]
        y, w, c = data[i+1]
        p0, p1, p2 = x, span*v, span**2*b/2
        q0, q1, q2 = y-p0-p1-p2, span*w-p1-2*p2, span**2*c-2*p2
        poly = (p0,p1,p2,10*q0-4*q1+q2/2,-15*q0+7*q1-q2,6*q0-3*q1+q2/2)
        for t in cuts:
            f, sp, _, K, _ = next(metric)
            y = sum(v*t**k for k,v in enumerate(poly))
            v = sum(k*v*t**(k-1) for k,v in enumerate(poly) if k) / span
            b = sum(k*(k-1)*v*t**(k-2) for k,v in enumerate(poly) if k>=2) / span**2
            V = angular(v,count,0,offset)
            U = angular(y,count,1,offset)
            D = angular(b,count,0,offset)
            M = angular(v,count,1,offset)
            H = angular(y,count,2,offset)
            E, G, mixed = dot(V,V), dot(U,U), dot(V,U)
            area = E*G-mixed**2
            if area.min() <= 0 or not np.isfinite(area).all():
                raise ValueError(("singular Cartesian position", chart, l, t))
            e, g, m = E/sp**2-1, G/f**2-1, mixed/(sp*f)
            error = (abs(e+g)+np.hypot(e-g,2*m))/2
            if float(error.max()) > gram:
                gram = float(error.max())
                site = (float(l+t*span), int(np.argmax(error)))
            nn = np.cross(V,U)/np.sqrt(area)[:,None]
            L, B, N = dot(nn,D), dot(nn,M), dot(nn,H)
            Kx = (L*N-B**2)/area
            twice_mean = (G*L+E*N-2*mixed*B)/area
            shape = (abs(twice_mean)+np.sqrt(np.maximum(twice_mean**2-4*Kx,0)))/2
            kappa = max(kappa,float(shape.max()))
            gauss = max(gauss,float(np.max(abs(Kx-K))))
        for end in prefixes:
            if abs(r-end)<1e-12:
                prefix[str(end)] = dict(gram=gram,shape=kappa,gauss=gauss,held_radii=(i+1)*len(cuts))
    return dict(gram=gram,shape=kappa,gauss=gauss,worst_site=site,common_prefix=prefix,
                held_angles=count,held_radii=len(qs),angular_offset=offset)


def march(table, chart, A, args, u):
    sign = 1 if chart == 0 else -1
    f, sp, fs, K, spp = table[0]
    Y, Duu = initial(u,A,args.s6,args.c6,f,fs,sign)
    wave = np.fft.fftfreq(args.angular)*args.angular
    mask = abs(wave) < args.degree+.1
    def project(z, order):
        return np.fft.ifft(np.fft.fft(z)*mask*(1j*wave)**order).real
    def rhs(y, mt):
        f, sp, fs, K, _ = mt
        v, t, n, b, h = y[:,3:6], y[:,6:9], y[:,9:12], y[:,12], y[:,13]
        if h.min() < 1e-5 or not np.isfinite(y).all():
            raise ArithmeticError("positive angular curvature lost")
        L = (K+b*b)/h
        db = (project(L,1)-2*fs*project(b,0))/f
        dh = (project(b,1)+fs*project(L-h,0))/f
        return sp*np.column_stack((v,L[:,None]*n,b[:,None]*n,-L[:,None]*v-b[:,None]*t,db,dh))
    samples, radii = [], []
    stop = None
    seam = None
    dp = args.extent/args.steps
    for k in range(args.steps+1):
        f, sp, fs, K, spp = table[2*k]
        v, t, n, b, h = Y[:,3:6],Y[:,6:9],Y[:,9:12],Y[:,12],Y[:,13]
        if h.min() < 1e-5 or not np.isfinite(Y).all():
            stop = "positive angular curvature lost"
            break
        L = (K+b*b)/h
        shape = np.max((abs(L+h)+np.hypot(L-h,2*b))/2)
        if shape > args.shape_stop:
            stop = "shape cutoff"
            break
        if k % args.save == 0 or k == args.steps:
            samples.append(np.stack((Y[:,:3],sp*v,(sp**2*L)[:,None]*n+spp*v)))
            radii.append(k*dp)
        if k == 0:
            seam = np.stack((Y[:,:3],sign*v,f*t,L[:,None]*n,
                             sign*(fs*t+(f*b)[:,None]*n),Duu))
        if k == args.steps:
            break
        try:
            k1 = rhs(Y,table[2*k]); k2 = rhs(Y+dp*k1/2,table[2*k+1])
            k3 = rhs(Y+dp*k2/2,table[2*k+1]); k4 = rhs(Y+dp*k3,table[2*k+2])
        except ArithmeticError as error:
            stop = str(error)
            break
        Y += dp*(k1+2*k2+2*k3+k4)/6
    if len(samples) < 2:
        raise ValueError(("no physical radial cell",chart,A,stop))
    return np.array(radii), np.stack(samples), seam, stop


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("reference",type=Path); p.add_argument("out",type=Path)
    p.add_argument("--extent",type=float,default=.9); p.add_argument("--steps",type=int,default=640)
    p.add_argument("--angular",type=int,default=192); p.add_argument("--degree",type=int,default=12)
    p.add_argument("--save",type=int,default=4); p.add_argument("--held",type=int,default=421)
    p.add_argument("--offset",type=float,default=.3917); p.add_argument("--shape-stop",type=float,default=45.)
    p.add_argument("--A",type=float,nargs="+",default=[.15,-.16])
    p.add_argument("--s6",type=float,default=0.); p.add_argument("--c6",type=float,default=0.)
    p.add_argument("--prefix", type=float, nargs="*", default=[.18,.36,.54,.72])
    p.add_argument("--target", choices=REFERENCES, default="53d")
    a = p.parse_args()
    metric, archive = REFERENCES[a.target]
    if (a.angular%6 or a.angular<3*a.degree or a.degree<3 or a.held<=a.angular
            or not 0<a.extent<=1 or a.steps<2 or a.save<1):
        raise ValueError("invalid physical or audit mesh")
    family = importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    if family.metric_id!=metric or sha(a.reference)!=archive:
        raise ValueError("wrong frozen reference")
    a.out.mkdir(parents=True,exist_ok=True)
    u = 2*np.pi*np.arange(a.angular)/a.angular
    full = np.linspace(0,a.extent,2*a.steps+1)
    info = dict(target=a.target,metric=metric,reference_archive=archive,source=sha(Path(__file__)),rows=[],parameters={
        k:str(v) if isinstance(v,Path) else v for k,v in vars(a).items()})
    seams = {}
    def checkpoint():
        tmp = a.out/"receipt.tmp"
        tmp.write_text(json.dumps(info,allow_nan=False)+"\n")
        tmp.replace(a.out/"receipt.json")
    for chart in (0,5):
        table = reference_table(family,chart,full)
        for i,A in enumerate(a.A):
            pp, data, seams[chart,i], stop = march(table,chart,A,a,u)
            dest = a.out/f"chart-{chart}-case-{i}.npz"
            tmp = dest.with_suffix(".tmp.npz")
            np.savez_compressed(tmp,p=pp,cartesian_jets=data)
            tmp.replace(dest)
            result = audit(family,chart,pp,data,a.held,a.offset,a.prefix)
            row = dict(chart=chart,A=A,extent=float(pp[-1]),stop=stop,physical_archive=sha(dest),**result)
            info["rows"].append(row)
            print(json.dumps(row,allow_nan=False),flush=True)
            checkpoint()
    gap = [[float(np.max(abs(q))) for q in seams[0,i]-seams[5,i]] for i in range(len(a.A))]
    info["signed_seam_P_Ps_Pu_Pss_Psu_Puu"] = gap
    print(json.dumps(dict(signed_seam=gap)),flush=True)
    checkpoint()


if __name__ == "__main__":
    main()
