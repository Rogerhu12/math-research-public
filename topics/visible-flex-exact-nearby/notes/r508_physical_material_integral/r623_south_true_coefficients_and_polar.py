"""Full southern positive-wing coefficient and natural polar Gram on all 355 traces.

The named cubic weak residual and the constant extension to the moving root
belong to the independent zero-turn balance. This comparison applies to the
actual R607 field, including mean and every angular intermediate mode.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np

import r623_north_material_coefficient_grams as old
from r623_north_weak_gauss_and_polar import physical_data, weak_bounds
from r623_positive_native_material_source_prices import positive_rates
from r623_physical_correction_and_passive_differences import scalar_jets
from r623_remote_positive_ports import real_geometry

SIDE = "south"
CUT = old.CUT[SIDE]
FACE = old.FACE[SIDE]
GATE = 1e-5
PAD = 4e-13
MASS = .00275
ZETA = 1.276
UP = old.UP
FLOOR = old.FLOOR
SMALL = old.FLOOR


def load_fields(base):
    receipt = json.loads(next((base/'receipt').rglob('south-material-turn-trials.json')).read_text())
    files = {}
    fields = []
    cuts = np.zeros((403,355))
    for b, row in enumerate(receipt['bands']):
        name = f'south-material-turn-trials-{b:02d}.npz'
        path = next((base/'fields').rglob(name))
        files[name] = old.digest(path)
        assert files[name] == row['sha256'] and row['block'] == b
        with np.load(path,allow_pickle=False) as data:
            nodes = data['nodes']
            modes = data['modes']
            indices = data['launches']
            C = data['coefficients']
            assert str(data['momentSHA']) == receipt['mother']['sha256']
            assert np.array_equal(data['legendreCoefficients'],old.VALUES)
            assert np.array_equal(indices,np.arange(16*b,min(355,16*b+16)))
            assert np.array_equal(modes,np.arange(max(0,indices[0]-48),indices[-1]+49))
            assert C.shape == (208,5,len(modes),len(indices)) and np.isfinite(C).all()
            assert np.array_equal(C[:-1,1],C[1:,0])
            assert np.array_equal(C[-1,1],np.eye(len(modes))[:,indices-modes[0]])
            assert np.array_equal(C[0,0],data['outerHeight'])
            if b:
                assert np.array_equal(mesh,nodes)
            else:
                mesh = nodes
            cuts[np.ix_(modes,indices)] = C[0,0]
            fields.append((int(modes[0]),int(modes[-1])+1,indices,C))
    assert len(fields)==23 and mesh[0]==CUT and mesh[-1]==FACE
    return mesh,fields,cuts,files


def weights(base):
    with np.load(old.only(base/'weights','installed-weights.npz',old.WEIGHTS),allow_pickle=False) as f:
        ns = np.array(f['nodes'],dtype=old.LD)
        principal = np.array(f['principal'],dtype=old.LD)
    with np.load(old.only(base/'extra','extra-physical-principal-weights.npz',old.EXTRA),allow_pickle=False) as f:
        assert np.array_equal(ns,f['nodes'])
        keys = f['key'].tolist()
        extra = np.array(f['extra'],dtype=old.LD)
    root = np.asarray(old.TURN[0],dtype=old.LD)
    e = np.searchsorted(ns,root[0],side='right')-1
    a,b = old.complement_trace(ns,e,*root)
    cases = {'zeroRadial':a, 'zeroFullH1':b}
    for rho in (4.79154174e-10,2.43e-10):
        for ray in (4,9):
            w = (principal/(2*(1+1/old.LD('.90')))+rho)*old.DOWN
            key = '%g:%g:%d:%g:%g'%(rho,2.1e-6,ray,.90,.065)
            w[:,:2] += old.LD('.25')*extra[keys.index(key)]*old.DOWN
            cases[key] = old.trace_kernel(ns,w*old.DOWN,0,root)
    return {key:np.asarray(v,dtype=float)*UP+FLOOR for key,v in cases.items()}


def native_gram(cm,em,fields):
    # Simultaneously evaluate the retained signed overlaps for the three ordinary test-energy slots
    # and the near-turn integration by parts at the freshly measured weights.
    g=np.zeros((4,355,355)); a0=np.zeros_like(g)
    for e in range(len(cm)):
        for b,(lo,hi,ix,C) in enumerate(fields):
            freq=3*np.arange(lo,hi,dtype=float)
            v=C[e];vi=abs(v)
            y=np.zeros((4,*v.shape)); ya=np.zeros_like(y)
            for p in range(3):
                scales=freq**(2*p)
                y+=np.einsum('fad,dmj->famj',cm[e,:,p],v)*scales[None,None,:,None]
                ya+=np.einsum('fad,dmj->famj',em[e,:,p],vi)*scales[None,None,:,None]
            for lo2,hi2,ix2,C2 in fields[:b+1]:
                l,r=max(lo,lo2),min(hi,hi2)
                if not l<r:continue
                v2=C2[e,:,l-lo2:r-lo2].reshape(-1,len(ix2))
                yp=y[:,:,l-lo:r-lo].reshape(4,-1,len(ix))
                ap=ya[:,:,l-lo:r-lo].reshape(4,-1,len(ix))
                ab=v2.T@yp;ma=abs(v2).T@ap
                g[:,ix2[:,None],ix[None,:]]+=ab
                a0[:,ix2[:,None],ix[None,:]]+=ma
                if ix[0]!=ix2[0]:
                    g[:,ix[:,None],ix2[None,:]]+=ab.transpose(0,2,1)
                    a0[:,ix[:,None],ix2[None,:]]+=ma.transpose(0,2,1)
    return (g+g.transpose(0,2,1))*.5,(np.maximum(a0,a0.transpose(0,2,1))*old.QUAD_PAD+SMALL)


def coefficient_moments(base, mesh):
    native, ratios, smooth, area, allowances, groups, envelopes = physical_data(base)
    bank = old.CollarBank(base / "bank", mesh[0], mesh[-1])
    assert len(bank.files) == 24 and sorted(bank.files.values()) == sorted(old.BANK_SHA)
    transfer = real_geometry(base / "geometry", SIDE)
    geometry_docs = [json.loads(p.read_text()) for p in (base / "geometry").rglob("*.json")]
    actual, = [v for v in geometry_docs if isinstance(v, dict) and "cases" in v and "inputs" in v]
    southern = actual["cases"]["actual"]["summary"][:2]
    assert len(southern) == 2
    W = .6443
    J = W**(-1.5) * UP
    relative = 1.501 * max(row["dW"] for row in southern) * UP / W
    dk = 2.4**2 * (2502 * 8.449e-13 + 1e-10) + 31*1.235*8.449e-13
    transfer[3] = max(transfer[3], UP * (2*J*dk + 64*relative +
        3*2.4**2*J*max(row["F"] for row in southern)*UP/W))
    # The endpoint is the right end of the stored material mesh. Distances
    # below refer to the positive wing only. The moving turn is beyond FACE.
    inner, outer = .02, .04
    breaks = sorted(set([FACE - x for x in (GATE, .005997, .06249, inner, outer)]
                        + [4.29, 4.54, 4.647] + [float(x) for x in groups if CUT < x < FACE]))
    cnt = len(mesh)-1
    cm = np.zeros((cnt,4,3,5,5))
    em = np.zeros_like(cm)
    hm = np.zeros((cnt,3))
    maxima = np.zeros(7)
    overlaps = 0
    cut_integral = 0.
    previous = -1
    for e, (lo, hi) in enumerate(zip(mesh, mesh[1:])):
        left = lo
        points = [x for x in breaks if lo < x < hi] + [hi]
        while left < hi:
            i = int(np.searchsorted(native, left, side="right")-1)
            j = int(np.searchsorted(bank.starts, left, side="right")-1)
            hdr = bank.rows[j][0]
            right = min(hdr[1], native[i+1], *(x for x in points if x > left))
            assert native[i] <= left < right <= native[i+1] and hdr[0] <= left < right <= hdr[1]
            raw = bank.coeff(j)[:,:,:709]
            tmin = FACE - right
            tmax = FACE - left
            delta, d, c, ell, _, berr = old.bound_coeff(
                raw, hdr, left, right, left >= FACE-.06249, SIDE, transfer)
            assert d >= .05 and c >= 0
            if i != previous:
                jet = scalar_jets(native,i,allowances,ratios)
                smoothH = scalar_jets(native,i,allowances,smooth)[3]
                previous = i
            # For the degree-four test field on this actual intersection, the
            # squared interval inverse estimate is 25/h, replacing 49/h_native.
            h = right-left
            eq = old.LD(25)/49 * old.LD(native[i+1]-native[i])/old.LD(h) * area[i]*UP
            physical, _ = positive_rates(native,old.LD(left),old.LD(right),i,0,
                                          jet,smoothH,eq,groups,envelopes)
            physical = np.asarray(physical,dtype=float)
            physical[3:] += 2e-9
            dd, ss, gg = np.minimum(delta[:3], berr[:3]+physical[:3]*UP)
            chi_min = max(0., min(1., (tmin-inner)/(outer-inner))-1e-12)
            regular = berr[3] + physical[4]*UP
            vv = min(max(delta[3],regular)*UP, berr[3]+
                     (physical[4]+(1-chi_min)*max(0.,physical[3]-physical[4]))*UP)
            A = ss+c*dd
            B = gg+c*ss
            fees = np.zeros((4,3,2))
            fees[0,0,1] = 2*dd**2/d
            fees[0,1,0] = 2*ss**2/d
            fees[2,0,1] = 3*ZETA**2*dd**2/(MASS*d)
            fees[2,1,0] = 3*ZETA**2*ss**2/(MASS*d)
            fees[2,0,0] = 3*vv**2/(MASS*d)
            if right <= FACE-GATE:
                if ell <= 0: raise ValueError(("unresolved southern angular floor",left,right,ell))
                fees[1,0,1] = 2*A**2/ell
                fees[1,1,0] = 2*B**2/ell
                f_inv = min(1/.402, math.exp(ZETA*(right-CUT+1e-14)))
                cut_integral += h * f_inv**2 * (1/d+c*c/ell) * UP
            else:
                # This is wholly in chi_type=1. The near derivative estimates
                # use the independently valid uniform real differences and
                # the complete width .00230. No L2 coefficient is differentiated.
                assert left >= FACE-GATE and tmax <= GATE+1e-14
                mass = 2*np.sum(abs(raw[:3]),axis=(1,2))*UP + FLOOR
                der = 2.72*delta[:3]*np.log((2000+200*mass)/delta[:3])/.00230*UP
                at = der[1]+c*der[0]+2e4*delta[0]
                bt = der[2]+c*der[1]+2e4*delta[1]
                # Four terms after angular integration by parts. Cauchy in the
                # interval of length GATE; the original zero-turn trace costs
                # 1.2*sqrt((tmax+PAD)/.05) at this material time.
                unit = 4*(GATE+1e-14)*1.2**2*(tmax+PAD+1e-14)/.05
                fees[3,0,1] = unit*at**2
                fees[3,1,0] = unit*bt**2
                fees[3,1,1] = unit*(delta[1]+c*delta[0])**2
                fees[3,2,0] = unit*(delta[2]+c*delta[1])**2
            if left < FACE-inner:
                assert right <= FACE-inner and ell > 0
                z = 1/math.sqrt(MASS*d)
                za = 1/math.sqrt(ell)
                zt = 1/math.sqrt(d)+c*za+ZETA*z
                step = 1/(outer-inner)+1e-9 if left >= FACE-outer else 0.
                # W_theta=-2(pM+aC), W_tau=-2(pX+aM), both <60 in the two
                # full R607 positive wings. W>.6443 is the southern bound.
                mult = 3/W*np.array([(1+step+120/W)*z+za+zt, z, z])
                hm[e] = np.maximum(hm[e], mult*UP)
            span = hi-lo
            old.add_moments(cm[e],em[e],h,((left-lo)+(right-hi))/span,h/span,span,fees*UP)
            maxima = np.maximum(maxima,[dd,ss,gg,vv,physical[3],physical[4],delta[3]])
            overlaps += 1
            left = right
    # The zero-turn characteristic estimate starts on the true turn, at most
    # PAD beyond FACE. The residual of that extension is separately measured.
    first = 1.2*math.sqrt((GATE+PAD+1e-14)/.05)/.402
    cut = min(math.sqrt(old.CUT_TRACE[SIDE]), first+math.sqrt(cut_integral))*UP
    return cm, em, hm, dict(bank=bank.files, native=len(bank.rows), overlaps=overlaps,
        widths=[inner,outer,GATE,PAD], maxPrices=maxima.tolist(),
        trueCutL2=cut, traceIntegral=cut_integral)


def run(base,out):
    mesh,fields,cuts,hashes = load_fields(base)
    cases = weights(base)
    cm,em,hm,info = coefficient_moments(base,mesh)
    weak = weak_bounds(mesh,fields,hm)
    g,rad = native_gram(cm,em,fields)
    cut = info['trueCutL2']
    trace_osc = math.sqrt(8.108405)
    # T1 reference mean and its H^-1/2 error are independent of the full
    # actual transfer. The oscillatory block uses the complete southern price.
    mean, column_error, transfer = .000035918233789, 8.147e-8, 6.85e-8
    mean_price = (mean+column_error+transfer)*cut+(column_error+transfer)*trace_osc
    osc_price = (column_error+transfer)*cut + .00015*trace_osc
    freq_weight = np.sqrt(1+9*np.arange(1,len(cuts),dtype=float)**2)
    cc = cuts[1:]
    osc_g = cc.T@(freq_weight[:,None]*cc)
    osc_err = 2e-10*(abs(cc).T@(freq_weight[:,None]*abs(cc)))+FLOOR
    rows = {}
    for key,k in cases.items():
        assert k.shape==(355,) and np.all(np.isfinite(k)) and np.min(k)>0
        terms = [old.eigen_upper(a,b,k) for a,b in zip(g,rad)]
        bulk = old.eigen_upper(g[:3].sum(axis=0),rad[:3].sum(axis=0),k)
        gauss = max(np.linalg.norm(weak*np.sqrt(k)[None,:],axis=1))*UP
        mc = mean_price*np.linalg.norm(cuts[0]*np.sqrt(k))*UP
        oc = osc_price*old.eigen_upper(osc_g,osc_err,k)
        rows[key] = dict(radial=terms[0], angular=terms[1], value=terms[2],
            jointBulk=bulk, nearAngular=terms[3], gaussWeak=gauss,
            polarMean=mc, polarOsc=oc, total=(bulk+terms[3]+gauss+mc+oc)*UP)
    out.mkdir(parents=True,exist_ok=True)
    dest = out/'south-true-coefficients-weak-gauss-and-polar.npz'
    np.savez_compressed(dest,slots=g,radii=rad,weak=weak,cutMean=cuts[0],cutOsc=osc_g,
        cutOscRadius=osc_err,capConstants=[mean_price,osc_price],labels=list(cases),
        kernels=np.stack(list(cases.values())))
    info.update(memberSHA=old.digest(dest),rows=rows,fields=hashes,
                capConstants=[mean_price,osc_price],
                scope="R607 southern outer cut to positive FACE; all 355 input fields, full energy test and actual regular cap; native-model residual and moving-root pad separate")
    (out/'south-true-coefficients-weak-gauss-and-polar.json').write_text(
        json.dumps(info,sort_keys=True,allow_nan=False)+'\n')
    print('SOUTH_TRUE_355_GEOMETRY_POLAR',json.dumps({k:v for k,v in info.items()
          if k not in ('bank','fields')},sort_keys=True,allow_nan=False),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base',type=Path)
    parser.add_argument('out',type=Path)
    run(**vars(parser.parse_args()))
