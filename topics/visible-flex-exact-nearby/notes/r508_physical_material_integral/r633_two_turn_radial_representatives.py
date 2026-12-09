"""Two genuine zero-node corrections, with both turning shoulders and the original 355 modes."""
import argparse
import bisect
import ctypes
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_native_reference_material_defects import MASS, MODE, WEIGHTS, bank_slice, gauss, ld, leg, only, packed_phi
from r633_closed_material_flux_frames import frames
from r633_signed_material_zero_nodes import Coefficients, product, stress

D = np.longdouble
TINY = D("1e-80")
UP = D("1.000001")
CELLS = (1216, 3159)
DEGREE = 11


def midpoint_solve(bank, a, b):
    t = (a + b) / 2
    j = next(bank_slice(bank, t, (t+b)/2))[0]
    l, r = map(Fraction, bank.rows[j][0][:2])
    x = float((2*t-l-r)/(r-l))
    coef = -np.polynomial.polynomial.polyval(x, bank.coeff(j)[0])
    js = np.arange(355)
    E = (coef[np.abs(js[:, None]-js)]+coef[js[:, None]+js])/(2*np.sqrt(MASS[:, None]*MASS))
    # Factorization only chooses the candidate. Its exact definition uses the
    # emitted binary Legendre coefficients and the exact cellwide projection.
    return cho_factor(np.asarray(E, dtype=float), lower=True, check_finite=True)


def legendre_projection(values, x, weights):
    basis = leg(2*x-1, DEGREE)
    return ((2*np.arange(DEGREE+1)+1)[:,None]*basis.T)@(weights[:,None]*values)


def prepare_cell(e, items, mesh, bank, gx):
    items.sort(key=lambda item: item[0])
    a, b = mesh[e:e+2]
    if not items or items[0][0] != a or items[-1][1] != b or any(x[1] != y[0] for x,y in zip(items, items[1:])):
        raise ValueError(('uncovered turn cell', e))
    if len(items) > 8192:
        raise ValueError('too many panels for the primitive arithmetic')
    x, w, anti = gx
    h = ld(b-a)
    total = np.zeros(355, dtype=D)
    factor = midpoint_solve(bank, a,b)
    common = np.zeros((6,355), dtype=D)
    bounds = []
    proposed = []
    gcoef = []
    qcoef = []
    scale = D(0)
    for l,r,j,g,q,cost,amp in items:
        dx = ld(r-l)
        _,_,global5 = packed_phi(a,b,l,r,x)
        phi = g-total[None]-dx*(anti@q)
        total += dx*(w@q)
        proposal = cho_solve(factor, np.asarray(phi/np.sqrt(MASS), dtype=float).T).T/np.sqrt(MASS)
        lit = legendre_projection(proposal, x,w).astype(float)
        proposed.append(lit)
        globalvals = leg(2*x-1,DEGREE)@lit.astype(D)
        common += ((2*np.arange(6)+1)*(dx/h))[:,None]*(global5.T@(w[:,None]*globalvals))
        gcoef.append(legendre_projection(g,x,w).astype(float))
        qcoef.append(legendre_projection(q,x,w).astype(float))
        bounds.append(np.stack((cost,amp)))
        scale = max(scale, np.sum(np.sqrt(MASS)*np.sum(abs(lit),axis=0)))
    # Arrays 'proposal' define the witness exactly, even if the proposal's
    # pressure solve or initial Gaussian step was inaccurate. 'common' is
    # only a numerical enclosure/diagnostic for the exact projection of
    # the emitted polynomials on original-cell P0,...,P5.
    return dict(cells=np.array(e), sites=np.asarray([[str(z[0]),str(z[1])] for z in items]),
                bankIndex=np.array([z[2] for z in items]), g=np.stack(gcoef), q=np.stack(qcoef),
                proposal=np.stack(proposed), common=common.astype(float), costs=np.asarray(bounds,dtype=float)*float(UP),
                witnessScale=float(scale*UP+TINY))


def process(direction,root,lib,out):
    with np.load(only(root/'mesh','installed-weights.npz',WEIGHTS)) as f:
        nodes=f['nodes']
    mesh=list(map(Fraction,nodes))
    if len(nodes)!=4120 or nodes[2032]!=5.244888502563817:
        raise ValueError('different original amplitude anchor')
    bank=CollarBank(root/'model',float(mesh[0]),float(mesh[-1]))
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('different native 24-shard cubic')
    fft=Synthesis(ctypes.CDLL(str(lib.resolve())),4096)
    gx=gauss();x=gx[0];native=Coefficients(bank,fft,x);info={}
    items={e:[] for e in CELLS}
    # Coefficient head 0..708 and test 0..354 require precisely 0..1062
    # of each high field for THIS native scalar action. The separate true
    # coefficient transfer in the price reader keeps the uncut high field.
    for left,right,parts in frames(root,direction,info):
        for e in CELLS:
            L=max(left,mesh[e]);R=min(right,mesh[e+1])
            if L>=R:
                continue
            sup=sum(c.sup for c in parts);err=sum(c.error for c in parts)
            for j,l,r in bank_slice(bank,L,R):
                coeff,amp=native.at(j,l,r)
                g,q=stress(fft,coeff,*sum(c.sample(fft,l,r,x) for c in parts))
                mag=product(amp,sup)
                # Normalized physical L2 bound for the complete vector of
                # inverse-mass moments. Parseval and folded 4096-point FFT
                # give the joint 3e-9 allowance of 36dd153c8, prior to
                # division by any W, H1 or derivative-only denominator.
                cost=(product(amp,err)+D('3e-9')*mag)*UP+TINY
                items[e].append((l,r,j,g,q,cost,mag*UP+TINY))
    out.mkdir(parents=True,exist_ok=True)
    members={}
    for e in CELLS:
        packet=prepare_cell(e,items[e],mesh,bank,gx)
        dest=out/f'{direction}-turn-{e}-radial-source.npz'
        np.savez_compressed(dest,nodes=nodes,**packet)
        members[str(e)]=dict(sha=digest(dest),panels=len(items[e]),bytes=dest.stat().st_size,
                             coefficientL1=packet['witnessScale'])
    rules=[json.loads(line) for p in sorted((root/'rules').glob('*.jsonl')) for line in p.read_text().splitlines()]
    if not rules: raise ValueError('missing pull')
    meta=dict(direction=direction, original=info, cells=members, rules=rules)
    (out/(direction+'-turn-radial-source.json')).write_text(json.dumps(meta,sort_keys=True)+'\n')
    print('ACTUAL_TURN_RADIAL_SOURCES',json.dumps(meta,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('direction',choices=('sn','ns'))
    for name in ('root','lib','out'):p.add_argument(name,type=Path)
    process(**vars(p.parse_args()))
