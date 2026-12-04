"""Read threshold fluxes of the polar disk from two previously saved complete hard-rim frames."""
from pathlib import Path
import hashlib
import json
import sys
import time

import numpy as np

TAU = 2 * np.pi


def dot(x, y):
    return np.sum(x * y, axis=-1)


def spectral_derivative(x):
    k = np.arange(len(x) // 2 + 1, dtype=float)
    if len(x) % 2 == 0:
        k[-1] = 0
    return np.fft.irfft(np.fft.rfft(x, axis=0) * (1j * k)[:, None], n=len(x), axis=0)


def certificate_data(z):
    X, e, T, N, omega = (z[key] for key in ("X", "e", "T", "N", "omega"))
    P, v = (float(z[key]) for key in ("P", "v"))
    j = z["j"]
    Nu = np.cross(omega, N)
    eu = np.cross(omega, e)
    ell, m = dot(Nu, e) / P, dot(Nu, T) / P
    Xu = P * e
    normal_foot = np.column_stack((e[:, 1], -e[:, 0]))
    normal_foot /= np.linalg.norm(normal_foot, axis=1)[:, None]
    cap = np.concatenate((np.arctan2(normal_foot[:, 1], normal_foot[:, 0]),
                          [np.arctan2(normal_foot[0, 1], normal_foot[0, 0])]))
    angular_det = e[:, 0] * eu[:, 1] - e[:, 1] * eu[:, 0]
    record = dict(minimum_footprint_tangent_turn=float(angular_det.min()),
                  footprint_winding=float((np.unwrap(cap)[-1] - np.unwrap(cap)[0]) / TAU),
                  minimum_rim_height=float(X[:, 2].min()), maximum_normal_z=float(N[:, 2].max()),
                  minimum_ell=float(ell.min()), min_material_density=float(j.min()),
                  maximum_connection_error=float(np.max(np.abs(dot(omega, N) + v))),
                  maximum_target_Xu_error=float(np.max(np.linalg.norm(spectral_derivative(X) / j[:, None] - Xu, axis=1))))
    return dict(X=X, e=e, T=T, N=N, j=j, P=P, ell=ell, m=m,
                Xu=Xu, Xuu=P*eu, Xus=v*e-(P*m)[:, None]*N, Nu=Nu,
                foot=normal_foot, record=record)


def quotient_fields(F, O, tilt):
    X, N, T, Xu = F["X"], F["N"], F["T"], F["Xu"]
    a = np.array([*tilt, 1.])
    a /= np.linalg.norm(a)
    b1 = np.array([1., 0., 0.]) - a[0]*a
    b1 /= np.linalg.norm(b1)
    b2 = np.cross(a, b1)
    axes = np.array([b1, b2])
    Y = X - O
    V, h = Y @ a, dot(N, Y)
    rad = min(float(h.min()), float((Y[:, :2] * F["foot"]).sum(axis=1).min()),
              float(Y[:, 2].min()), float(V.min()))
    info = dict(origin=O.tolist(), axis=a.tolist(), tilt=tilt,
                permissible_ball_radius=rad,
                min_cross_axis_normal=float(np.linalg.norm(np.cross(N, a), axis=1).min()))
    if rad <= .002 or info["min_cross_axis_normal"] < .01:
        return None, info
    w = np.column_stack((dot(Y, Xu), Y @ axes.T)) / V[:, None]
    wu = (np.column_stack((dot(Xu, Xu) + dot(Y, F["Xuu"]), Xu @ axes.T))
          - w*(Xu @ a)[:, None]) / V[:, None]
    ws = (np.column_stack((dot(T, Xu) + dot(Y, F["Xus"]), T @ axes.T))
          - w*(T @ a)[:, None]) / V[:, None]
    charge = ((V/h)**2 * F["j"])[:, None] * (
        F["m"][:, None]*wu - (F["P"]*F["ell"])[:, None]*ws)
    # Check the same physical conormal in projective coordinates.  The first
    # two nonconstant coordinate fields are xi_1 and xi_2.
    xi_u, xi_s = wu[:, 1:], ws[:, 1:]
    area = xi_u[:, 0]*xi_s[:, 1] - xi_u[:, 1]*xi_s[:, 0]
    h_u = dot(Y, F["Nu"])
    dq = (((F["Nu"] @ axes.T)*h[:, None] - (N @ axes.T)*h_u[:, None])
          / h[:, None]**2) * F["j"][:, None]
    grad1 = (wu*xi_s[:, 1:2] - ws*xi_u[:, 1:2])/area[:, None]
    grad2 = (-wu*xi_s[:, :1] + ws*xi_u[:, :1])/area[:, None]
    check = grad1*dq[:, 1:2] - grad2*dq[:, :1]
    integ = TAU/len(X)
    gram = w.T @ charge * integ
    info.update(minimum_projected_jacobian=float(area.min()),
                independent_density_difference=float(np.max(np.abs(check-charge))),
                integrated_difference=float(integ*np.max(np.sum(abs(check-charge), axis=0))),
                total_flux=(integ*np.sum(charge, axis=0)).tolist(),
                energy_matrix=gram.tolist(),
                minimum_symmetric_energy=float(np.linalg.eigvalsh((gram+gram.T)/2)[0]),
                skew_energy=float(np.max(np.abs(gram-gram.T))))
    return (w, charge), info



def threshold_profile(values, charges):
    """Integrate every superlevel of two piecewise affine periodic traces."""
    n = len(values)
    nxt = np.roll(values, -1)
    qnext = np.roll(charges, -1)
    reverse = values > nxt
    lo, hi = np.minimum(values, nxt), np.maximum(values, nxt)
    lowq = np.where(reverse, qnext, charges)
    highq = np.where(reverse, charges, qnext)
    knots, ilo = np.unique(lo, return_inverse=True)
    levels = np.unique(np.concatenate((knots, hi)))
    if len(levels) < 2:
        return dict(minimum=0., threshold=float(levels[0]), total=float(TAU*np.mean(charges)))
    mid = levels[:-1] + .5*np.diff(levels)
    # For an interval spanning rounded-identical mid and endpoint values
    # direct evaluation still observes both one-sided endpoint limits.
    ts = np.empty(2*len(levels)-1)
    ts[::2], ts[1::2] = levels, mid
    ilo = np.searchsorted(levels, lo)*2
    ihi = np.searchsorted(levels, hi)*2
    area = .5*(charges+qnext)
    whole = np.bincount(ilo, weights=area, minlength=len(ts))
    base = np.concatenate((np.cumsum(whole[:0:-1])[::-1], [0.]))
    widths = ihi-ilo
    # Distribute crossing segments individually in local coordinates instead
    # of accumulating reciprocal powers of nearly equal threshold levels.
    blocks = []
    stop = np.cumsum(widths)
    left = 0
    while left < n:
        offset = 0 if left == 0 else stop[left-1]
        right = min(n, max(left+1, np.searchsorted(stop, offset+1200000, side="right")))
        blocks.append((left, right))
        left = right
    for left, right in blocks:
        lens = widths[left:right]
        if not np.any(lens):
            continue
        ids = np.repeat(np.arange(left, right), lens)
        starts = np.repeat(np.cumsum(lens)-lens, lens)
        kk = ilo[ids]+np.arange(len(ids))-starts
        rem = (hi[ids]-ts[kk])/(hi[ids]-lo[ids])
        add = rem*(highq[ids] + .5*rem*(lowq[ids]-highq[ids]))
        base += np.bincount(kk, weights=add, minlength=len(ts))
    base *= TAU/n
    flat = widths == 0
    atoms = TAU/n * np.bincount(ilo[flat]//2, weights=area[flat], minlength=len(levels))
    y0, ym, y1 = base[::2][:-1], base[1::2], base[2::2]+atoms[1:]
    quadratic = 2*(y0 + y1 - 2*ym)
    linear = y1-y0-quadratic
    loc = np.zeros_like(ym)
    take = (quadratic > 0) & (linear < 0) & (linear > -2*quadratic)
    loc[take] = -linear[take]/(2*quadratic[take])
    inner = np.where(take, y0+loc*(linear+loc*quadratic), np.inf)
    alternatives = [base, (base[::2]+atoms), inner]
    lo_idx = int(np.argmin([v.min() for v in alternatives]))
    idx = int(np.argmin(alternatives[lo_idx]))
    tau = [lambda: ts[idx], lambda: levels[idx], lambda: levels[idx]+loc[idx]*np.diff(levels)[idx]][lo_idx]()
    # Independently integrate just the selected section directly on the circle.
    frac = np.zeros(n)
    frac[lo > tau] = 1
    crossing = (hi > tau) & (lo <= tau)
    frac[crossing] = (hi[crossing]-tau)/(hi[crossing]-lo[crossing])
    if lo_idx == 1:
        frac[(hi == tau) & (lo == tau)] = 1
    direct = TAU/n * np.sum(frac*(highq+.5*frac*(lowq-highq)))
    total = TAU*np.mean(charges)
    return dict(minimum=float(alternatives[lo_idx][idx]), direct=float(direct),
                threshold=float(tau), side="left_limit" if lo_idx == 1 else "open",
                fraction=float(np.mean(frac)), total=float(total), events=len(ts),
                minimum_centered_upper_flux=float(np.min(base[::2]-total)))


def directions(number):
    ds = [[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]]
    for i in range(number):
        z = (i+.5)/number
        a = np.pi*(3-np.sqrt(5))*i
        q = np.sqrt(1-z*z)
        ds.append([z, q*np.cos(a), q*np.sin(a)])
    return np.asarray(ds)


def approximate_min(w, flux, direction):
    a = w @ direction
    q = flux @ direction
    order = np.argsort(a)[::-1]
    cumul = TAU/len(a)*np.cumsum(q[order])
    # Positive and negative coefficients both qualify, and can differ on a
    # finite inconsistent state if its full flux is nonzero.
    low = min(0., float(cumul.min()))
    low_opposite = min(0., float(cumul.min()-cumul[-1]))
    return (low, direction) if low <= low_opposite else (low_opposite, -direction)


def checksum(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()



def exposed_directions(w, flux, angle_der, nsites, bound):
    # At a given material tag impose (w0-c.xi)'=0.  Among support planes
    # verified on the comparison cloud choose the least outward conormal.
    out = []
    for i in np.unique(np.linspace(0, len(w)-1, nsites, dtype=int)):
        du = angle_der[i, 1:]
        den = du @ du
        if den <= 1e-12:
            continue
        c0 = angle_der[i, 0]*du/den
        normal = np.array([-du[1], du[0]])/np.sqrt(den)
        d = w[:, 1:]-w[i, 1:]
        x = d @ normal
        y = w[:, 0]-w[i, 0]-d @ c0
        high = x > 1e-12
        low = x < -1e-12
        if np.any(y[~(high|low)] > 1e-8):
            continue
        lower = max(-bound, np.max(y[high]/x[high], initial=-np.inf))
        upper = min(bound, np.min(y[low]/x[low], initial=np.inf))
        if lower > upper + 1e-8:
            continue
        for v in (lower, upper):
            c = c0 + v*normal
            d3 = np.array([1., -c[0], -c[1]])
            d3 /= np.linalg.norm(d3)
            out.append((float(flux[i] @ d3), d3))
    return sorted(out, key=lambda x: x[0])[:8]


def run(cfg, tmp, out):
    start=time.perf_counter_ns()
    doc=dict(status="started", old_PDE=0, old_phase_flux_tests=0, old_cap_scans=0, geometries=[], levels=[])
    def save():
        doc["elapsed_ns"]=time.perf_counter_ns()-start
        p=out/"summary.tmp"
        p.write_text(json.dumps(doc, allow_nan=False)+"\n")
        p.replace(out/"summary.json")
    save()
    try:
        fields=[]
        for item in cfg["frames"]:
            p=tmp/"frames"/item["name"]
            if p.stat().st_size!=item["bytes"] or checksum(p)!=item["sha256"]:
                raise ValueError("Changed frozen hard-circle data")
            with np.load(p,allow_pickle=False) as z:
                fields.append(certificate_data(z))
        dirs=directions(cfg["trial_directions"])
        best=[]
        for gi,O in enumerate(cfg["origins"]):
            for ti,tilt in enumerate(cfg["tilts"]):
                F=fields[0]
                z,info=quotient_fields(F,np.array(O),tilt)
                info.update(i=gi,j=ti)
                doc["geometries"].append(info)
                if z is None:
                    continue
                w,charge=z
                stride=max(1,len(w)//cfg["search_angles"])
                ws,cs=w[::stride],charge[::stride]
                # Use a centered periodic secant only for proposing exposed
                # directions.  Every published integral below uses the full jets.
                angles=np.roll(ws,-1,axis=0)-np.roll(ws,1,axis=0)
                exposed=exposed_directions(ws,cs,angles,cfg["exposed_sites"],cfg["affine_bound"])
                proposals=list(dirs)+[d for unused,d in exposed]
                trials=[]
                for d in proposals:
                    q,dd=approximate_min(ws,cs,d)
                    dd=dd.tolist()
                    actual=ws @ d
                    ids=np.argsort(actual)[::-1]
                    prefix=np.cumsum((cs @ d)[ids])*TAU/len(ws)
                    interior=float(np.min(prefix[len(ws)//20:-len(ws)//20]))
                    trials.append((q,interior,dd))
                trials.sort(key=lambda v:(v[0],v[1]))
                best += [(q,i0,gi,ti,dd) for q,i0,dd in trials[:3]]
                if exposed:
                    best += [(0.,exposed[0][0],gi,ti,dd.tolist()) for ev,dd in exposed[:1]]
                info.update(number_shape_directions=len(proposals),
                            minimum_exposed_outflux=exposed[0][0] if exposed else None,
                            best_nodal=trials[0][0],best_interior=min(t[1] for t in trials))
        if not best:
            raise ValueError("No ball/hemisphere pair passed even the finite entrance checks")
        candidates=sorted(best,key=lambda row:(row[0],row[1]))[:cfg["final_directions"]]
        candidates += sorted(best,key=lambda row:row[1])[:3]
        candidates += [(0.,0.,0,0,[1.,0.,0.]),(0.,0.,0,0,[0.,1.,0.]),(0.,0.,0,0,[0.,0.,1.])]
        used=set()
        unique=[]
        for candidate in candidates:
            key=(candidate[2], candidate[3], *np.round(candidate[4],12))
            if key not in used:
                used.add(key)
                unique.append(candidate)
        candidates=unique
        doc["distinct_final_directions"]=len(candidates)
        for F in fields:
            n=len(F["X"])
            rows=[]
            bank={}
            for _,_,gi,ti,raw in candidates:
                if (gi,ti) not in bank:
                    bank[gi,ti]=quotient_fields(F,np.array(cfg["origins"][gi]),cfg["tilts"][ti])[0]
                if bank[gi,ti] is None:
                    continue
                w,charge=bank[gi,ti]
                d=np.array(raw);a=w @ d;q=charge @ d
                ans=threshold_profile(a,q)
                # Resolve a nonempty proper range even when the global minimum
                # is the empty superlevel.  Riemann values are diagnostics.
                thresh=np.quantile(a,np.array([.05,.1,.25,.5,.75,.9,.95]))
                foc=[float(TAU*np.mean(np.where(a>v,q,0.))) for v in thresh]
                ans.update(geometry=[gi,ti],direction=raw,min_5_to_95_percentile=float(min(foc)),
                           quantile_fluxes=foc)
                rows.append(ans)
            worst=min(rows,key=lambda rr:rr["minimum"])
            gi,ti=worst["geometry"];w,charge=bank[gi,ti];direction=np.array(worst["direction"])
            dst=out/("projected-threshold-traces-"+str(n)+".npz")
            np.savez_compressed(dst,angle=np.arange(n)*TAU/n,
                                values=w,outer_fluxes=charge,direction=direction,
                                origin=cfg["origins"][gi],normal_axis_tilt=cfg["tilts"][ti])
            rec=dict(angles=n,physical=F["record"],rows=rows,worst=worst,
                     max_reintegration_error=float(max(abs(x["minimum"]-x["direct"]) for x in rows)),
                     field=dict(name=dst.name,bytes=dst.stat().st_size,sha256=checksum(dst)))
            doc["levels"].append(rec);save()
        doc["status"]="complete"
        doc["scope"]="Threshold minima are for piecewise affine finite boundary traces, on the recorded directions and hemisphere centers. The numerical hard-circle hypotheses and the approximate PDE source do not certify the original exact shoulder."
    finally:
        save()
        print("PROJECTED_RIM_THRESHOLD_RESULT",json.dumps(dict(status=doc["status"],levels=[dict(angles=a["angles"],worst=a["worst"],physical=a["physical"],max_reintegration_error=a["max_reintegration_error"]) for a in doc["levels"]],contained_science_ns=doc["elapsed_ns"]),allow_nan=False),flush=True)


if __name__=="__main__":
    cfgpath,tmp,out=map(Path,sys.argv[1:4]);out.mkdir(exist_ok=True)
    run(json.loads(cfgpath.read_bytes()),tmp,out)
