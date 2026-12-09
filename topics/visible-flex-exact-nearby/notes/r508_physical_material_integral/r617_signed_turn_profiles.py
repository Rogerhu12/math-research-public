"""Signed root coefficients on each actual characteristic label at the R607 lock."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from nonlinear_optical_exterior_mass import field_rows
from p24_wave_exterior import Angular
from r508_material_scalar import Ball, Scalar, root_table
from r607_counter_regular_wave import coefficient
from r607_incoming_body_transfer import geometry
from r617_material_first_insertion import FAR, NAMES
from r617_material_label_rectangles import FLOOR, CEILING, LENGTH, NORM_PI, lower, upper


def one(folder, name, sha=None):
    matches = list(folder.rglob(name))
    if sha is not None:
        matches = [f for f in matches if hashlib.sha256(f.read_bytes()).hexdigest() == sha]
    if len(matches) != 1:
        raise ValueError((name, len(matches)))
    return matches[0]


def pair_bounds(x):
    left, right = np.broadcast_arrays(lower(x), upper(x))
    return np.stack((np.nextafter(left, -np.inf), np.nextafter(right, np.inf)), axis=-1)


def cube_root(x):
    left = np.cbrt(lower(x)) * (1 - 1e-11)
    right = np.cbrt(upper(x)) * (1 + 1e-11)
    if np.any(left <= 0):
        raise ValueError("cube root requires a strictly positive input")
    a, b = Ball(left), Ball(right)
    if np.any(upper(a*a*a) > lower(x)) or np.any(lower(b*b*b) < upper(x)):
        raise ArithmeticError("cube root endpoint verification")
    return Ball.endpoints(left, right)


def clip(x, l, r):
    a = np.maximum(lower(x), l)
    b = np.minimum(upper(x), r)
    if np.any(a > b):
        raise ArithmeticError("inconsistent independent enclosures")
    return Ball.endpoints(a, b)


def folded_overlap(u, period, targets):
    # Each bin is a closed arc of radius pi/N, centered at a root of unity.
    # Test the three lifts around the nearest design integer, including
    # possible ties. The products with 2*pi use directed balls.
    n = len(targets.c)
    m = np.rint((u.c[:, None] - targets.c[None, :]) / period.c).astype(int)
    diff = u.at((slice(None), None)) - targets
    mask = np.zeros((len(u.c), n), dtype=bool)
    for k in (m - 1, m, m + 1):
        d = diff - period*k
        mask |= (lower(d) <= upper(period)/(2*n)*(1+1e-12)) & (
            upper(d) >= -upper(period)/(2*n)*(1+1e-12))
    return mask


def projections(x, n=1024):
    # Candidate FFT on the midranges. Verify the chosen finite polynomial
    # by direct interval summation at every bin, including the arc remainder.
    cs, sn = root_table(n)
    k = np.arange(n)
    if x.shape != (n, 2):
        raise ValueError("Fourier target bin dimensions")
    centers = np.mean(x, axis=1)
    candidate = np.fft.rfft(centers)/n
    best = None
    for degree in (0, 8, 16, 32, 64, 96, 128):
        z = candidate[:degree+1].copy()
        if degree:
            z *= 1-np.arange(degree+1)/(degree+1)
        y = Ball(np.full(n, z[0].real))
        derivative = Ball(0.)
        for j in range(1, degree+1):
            ij = (j*k) % n
            re, im = Ball(float(z[j].real)), Ball(float(z[j].imag))
            y += 2*(re*cs.at(ij)-im*sn.at(ij))
            derivative += 2*j*(Ball(abs(float(z[j].real)))+Ball(abs(float(z[j].imag))))
        delta = (Ball.endpoints(x[:,0], x[:,1])-y).mag() + upper(derivative*NORM_PI/n)
        fee = float(np.max(delta))*(1+1e-12)+1e-100
        if best is None or fee < best[0]:
            best = fee, z
    return best


def perturbation(tape, a, b):
    nodes, regular, sleeve, sl, sr, grid, low = tape
    center = (a+b)/2
    i = int(np.searchsorted(nodes, center, side="right") - 1)
    j = int(np.searchsorted(grid, center, side="right") - 1)
    if i < 0 or j < 0 or a < nodes[i] or b > nodes[i+1] or a < grid[j] or b > grid[j+1]:
        raise ValueError("unaligned perturbation interval")
    err = regular[i] + low[j]
    if a < sl[i]:
        err = err + sleeve[i,0]
    if b > sr[i]:
        err = err + sleeve[i,1]
    return err*(1+1e-10)+1e-124


def endpoint_fields(point, side, scalar, tape, angles):
    root, kap, u, w = geometry([point], side)
    a, b = float(lower(root)), float(upper(root))
    i = int(np.searchsorted(scalar.times, a, side="right")-1)
    if b > scalar.times[i+1]:
        raise ValueError("straddled scalar interval at a true turn")
    err = perturbation(tape, a, b)
    metric = {k:pair_bounds(v).tolist() for k,v in dict(
        q=Ball(0.), qt=(1-2*side)*kap[0], q2=2*kap[1],
        q3=6*(1-2*side)*kap[2], w=w, u=u).items()}
    metric.update(on=False, edge=False)
    fields = []
    H, B, *_ = coefficient(field_rows(angles, i, a, b), err, metric,
                            material=lambda *v: fields.extend(v))
    limit_B = (45.056664, 3.855954)[side]
    limit_H = (.044862, .036794)[side]
    limit_DH = (5.962383, 1.829173)[side]
    Q = clip(fields[0], .16, 17.)
    B0 = clip(B.a[0], -limit_B, limit_B)
    h = (1-2*side)*clip(H.a[0], -limit_H, limit_H)
    # D_in(epsilon H)=D_material H at the turn, where z=0.
    dh = clip(H.a[1].at(0), -limit_DH, limit_DH)
    L = kap[1]/kap[0]
    radial = (L*L*9)/35
    zc = B0 + radial
    exact = zc - (kap[2]/kap[0]*3)/7 - (h*L*6)/35 - (h*h*11)/140 - dh/14
    return root, kap[0], Q, B0, B.a[1].at(1), zc, exact


def seed_geometry(waves, tape, scalar, ang, root, side):
    # Material angle y is the permanent, uniform Moebius grid of Angular.
    # Integrate bounds on dy/dtau and log r along either true foot. Use the
    # old core bounds on the tiny root-fuzzy portion not on the wave clock.
    a, b = sorted((float(lower(root) if side == 0 else upper(root)), FAR[side]))
    cuts = np.unique(np.concatenate((tape[0], tape[3], tape[4], tape[5])))
    cursor = a
    dy = Ball(0.); drift = Ball(0.)
    def gap(h):
        # A padding gap is permitted only at the moving root. Throughout
        # the first .0003, |H|<.045, |M/C|<3, Q>.16, sqrt(q)<.081.
        return Ball(float(h))*(1+1e-10)+1e-16
    def root_gap(l,r):
        lo, hi = float(lower(root)), float(upper(root))
        if min(abs(l-lo),abs(l-hi),abs(r-lo),abs(r-hi)) > 4e-11 or r-l > 8e-11:
            raise ValueError(("uncovered root advection", l, r))
        return gap(r-l)
    for m in waves:
        l, r = max(a,m["l"]), min(b,m["r"])
        if r <= l: continue
        if l > cursor:
            h = root_gap(cursor,l); dy += h*28; drift += h*.045
        if l < cursor:
            raise ValueError("overlapping wave clock")
        i = m["i"]
        if l < scalar.times[i] or r > scalar.times[i+1]:
            raise ValueError("unmatched physical scalar clock")
        pts=np.r_[l,cuts[(cuts>l)&(cuts<r)],r]
        for left,right in zip(pts,pts[1:]):
            err=perturbation(tape,left,right)
            values=[]
            coefficient(field_rows(ang,i,left,right),err,m,material=lambda *v:values.extend(v))
            Q,H=values[:2]; c0=values[9]
            speed=float(np.max(c0.mag())) + np.sqrt(max(0.,m["q"][1]))/float(np.min(lower(Q)))
            dt=Ball(float(right))-float(left)
            dy += dt*(7.527*speed*(1+1e-10)+1e-14)
            drift += dt*float(np.max(H.mag()))
        cursor=r
    if cursor < b:
        h=root_gap(cursor,b); dy+=h*28; drift+=h*.045
    return float(upper(dy))*(1+1e-10)+1e-14, float(upper(drift))*(1+1e-10)+1e-14

def rebin(fields, first, dy, log_r, side, target_count):
    root, mu, Q, b0, b_theta, zc, exact = fields
    n = len(b0.c)
    seed_count = first.shape[1]
    period = 2*NORM_PI
    targets = period*(np.arange(target_count)/target_count)
    shift = 6*LENGTH if side else Ball(0.)
    # The two angles differ by 6S at the northern turn. The two seed traces
    # need not come from the same inward characteristic after time FAR.
    source = [Ball.endpoints(first[k,:,0],first[k,:,1]) for k in (8,9)]
    density = [Ball.endpoints(first[k,:,0],first[k,:,1]) for k in (10,11)]
    if not 0 <= log_r < .25: raise ArithmeticError("foot density tube too wide")
    dr = Ball.endpoints(1-log_r-2e-14, 1/(1-log_r)+2e-14)
    qlo,qhi=[(1.0070042414,1.0070042440),(.9195273948,.9195273975)][side]
    plo,phi=[(.8103879867,1.529222600),(.9015611125,1.139416560)][side]
    rlo=max(FLOOR,(1-1e-10)/(qhi*phi))
    rhi=min(CEILING,(1+1e-10)/(qlo*plo))
    density = [clip(x*dr,rlo,rhi) for x in density]
    root_cells = np.arange(n)
    seed_cells = np.arange(seed_count)
    # Include the halfwidths of both closed grids and the full ray travel.
    distances = abs((root_cells[:,None]/n-seed_cells[None,:]/seed_count+.5)%1-.5)
    near = distances <= (dy/float(lower(period)) + .5/n + .5/seed_count + 5e-13)
    output=[]; physical=[]; log_slope=(11.363128/.8103879867,3.363889/.9015611125)[side]
    log_slope = float(log_slope)*(1+1e-10)+1e-12
    for direction in range(2):
        masks = [folded_overlap(source[branch]+(branch-direction)*shift, period, targets)
                 for branch in range(2)]
        enclosures=np.empty((target_count,5,2))
        enclosures[:,:,0]=np.inf; enclosures[:,:,1]=-np.inf
        slope=0.; valid=0
        for j in range(n):
            available=near[j]
            bounds=[]
            for branch in range(2):
                select=masks[branch][available]
                lo=np.min(np.where(select,lower(density[branch])[available,None],np.inf),axis=0)
                hi=np.max(np.where(select,upper(density[branch])[available,None],-np.inf),axis=0)
                bounds.append((lo,hi))
            lo=np.maximum(bounds[0][0],bounds[1][0]); hi=np.minimum(bounds[0][1],bounds[1][1])
            support=lo<=hi
            if not np.any(support):
                raise ArithmeticError(("physical root cell disappeared", side,direction,j))
            r0=Ball.endpoints(lo[support],hi[support])
            u=r0*mu.sqrt()
            scale=cube_root(Ball(1.5))*2/(u*cube_root(u)*3)
            density_c=scale*zc.at(j)
            density_exact=scale*exact.at(j)
            slope_local=scale.mag()*(b_theta.at(j).mag()/(3*lower(Q.at(j))*lower(r0))+
                                      (4/3)*zc.at(j).mag()*log_slope)
            slope=max(slope,float(np.max(slope_local))*(1+1e-10)+1e-12)
            vals=(r0,b0.at(j),zc.at(j),density_c,density_exact)
            for k,v in enumerate(vals):
                enclosures[support,k,0]=np.minimum(enclosures[support,k,0],lower(v))
                enclosures[support,k,1]=np.maximum(enclosures[support,k,1],upper(v))
            valid+=int(np.sum(support))
        if not np.isfinite(enclosures).all() or np.any(enclosures[:,:,0]>enclosures[:,:,1]):
            raise ValueError("target label bins not covered")
        ef,z=projections(enclosures[:,3],target_count)
        ex,zz=projections(enclosures[:,4],target_count)
        output.append(dict(root=side,foot=direction,targets=target_count,incidences=valid,
                           range=[float(np.min(enclosures[:,3,0])),float(np.max(enclosures[:,3,1]))],
                           exactRange=[float(np.min(enclosures[:,4,0])),float(np.max(enclosures[:,4,1]))],
                           materialBtheta=float(np.max(b_theta.mag()))*(1+1e-10),
                           derivative=slope,degree=len(z)-1,supError=ef,
                           exactDegree=len(zz)-1,exactSupError=ex))
        physical.append((enclosures,z,zz))
    return output,physical



def signed_beta_gate(report):
    # Compress to both spatial signs on one actual fixed foot.  The spectral
    # projection commutes with the signed angular derivative.  The Bessel
    # resolvents use the same positive beta random variable on the two signs.
    c,C=report["range"]
    if c > 0:
        sign=1
    elif C < 0:
        c,C,sign=-C,-c,-1
    else:
        return {}
    side=report["root"]; L=report["derivative"]
    t=Ball(.0003,2e-17); mu=Ball.endpoints(*[(20.4671086334,20.4671086336),
                                              (2.2447636438,2.2447636440)][side])
    v0=Ball(.7369748,1e-16)*(2/3)*mu.sqrt()*t*t.sqrt()
    g=Ball(.386,1e-15)*Ball(4.59,1e-14)/3
    record={}
    for J in (355,512,1024,4096,16384,65536,170000,1048576):
        # It suffices to evaluate the optimizing grid point and its neighbors.
        scale=np.sqrt(432*upper(v0)*J/5)
        testset=set([1,1023]+[int(np.clip(np.rint(v*1024)+d,1,1023))
                             for v in (scale,.25,.4,.5) for d in (-2,-1,0,1,2)])
        best=None
        for k in sorted(testset):
            th=Ball(k/1024); p=(1-th)*(1-th)*10/77
            rate=p*min(J,float(lower(5*th*th/(v0*432))))
            coefficient=Ball(c)-Ball(L)/rate
            if lower(coefficient)<=0: continue
            floor=1.5*p*min(float(lower(cube_root(v0*J))),float(lower(cube_root(th*5/216))))
            # Holder on the D^0 and D^1 compression suffices with its larger
            # endpoint C+L/J for interpolation to exponent 1/6.
            err=3*cube_root(v0)*g/cube_root(Ball(float(J))*J)*(2+g/J)*(Ball(C)+Ball(L)/J)
            net=float(lower(coefficient*floor-err))
            if best is None or net>best[0]:
                best=[net,k,sign]
        if best is not None and best[0]>0:
            record[str(J)]=dict(weightedLower=best[0],thetaNumerator=best[1],
                                denominator=1024,densitySign=best[2])
    return record

def main(root, notes, out):
    cert=json.loads(one(notes,"2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json").read_text())
    summary=json.loads(one(root,"summary.json").read_text())
    if summary["materialNames"]!=list(NAMES) or tuple(summary["interior"])!=FAR:
        raise ValueError("signed observation axes do not match the complete tape")
    z=Scalar(one(root,"meta.json","ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b"),
             one(root,"jets.bin","55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5"))
    with np.load(one(root,"actual-r607-bivariate-jets.npz",cert["fieldSHA256"])) as jf:
        tape=[jf[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    waves=sorted(json.loads(one(root,"r607-wave-clock.json",cert["metricSHA256"]).read_text()),
                 key=lambda v:v["l"])
    point=json.loads(one(root,"turn-metric.json").read_text())
    ang=Angular(z,1024); coarse=Angular(z,256); report=[]; parts={}
    for side,part in enumerate((0,15)):
        with np.load(one(root,f"r607-signed-material-{part:02d}.npz",summary["tapes"][part])) as jf:
            ix=0 if not side else -1
            if jf["rows"][ix,side]!=FAR[side]:
                raise ValueError("interior seed is not the paid face")
            first=jf["physical"][ix].astype(float)
        fields=endpoint_fields(point[side][0],side,z,tape,ang)
        dy,logr=seed_geometry(waves,tape,z,coarse,fields[0],side)
        both, tables=rebin(fields, first,dy,logr,side,1024)
        for branch,(entry,(bins,model,exact_model)) in enumerate(zip(both,tables)):
            entry.update(maxMaterialTravel=dy,maxLogDensityChange=logr)
            entry["signedEndpointBetaGate"]=signed_beta_gate(entry)
            report.append(entry)
            parts[f"bins_{side}_{branch}"]=bins
            parts[f"density_{side}_{branch}"]=model
            parts[f"full_limit_{side}_{branch}"]=exact_model
        print("TRUE_R607_SIGNED_ROOT",json.dumps(both),flush=True)
    out.mkdir(parents=True,exist_ok=True)
    file=out/"signed-turn-profiles.npz"
    np.savez_compressed(file,**parts)
    key=dict(rows=report,columns=["r0","B","B+9L2/35","density","fullLeadingDensity"],
             prefixFactor=3,angles="u_+,u_-; e^(iju) coefficient, closed centered bins",
             inputs=dict(physical=cert["fieldSHA256"],metric=cert["metricSHA256"],
                         sector=[summary["tapes"][0],summary["tapes"][15]]),
             npzSHA256=hashlib.sha256(file.read_bytes()).hexdigest())
    (out/"signed-turn-profiles.json").write_text(json.dumps(key)+"\n")
    print("SIGNED_TURN_PROFILE_RECEIPT",json.dumps(key),flush=True)


if __name__=="__main__":
    main(*(Path(v) for v in sys.argv[1:4]))
