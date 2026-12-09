"""Certify the full north-wing coefficient and polar errors on the 355 P4 traces.

Each matrix below acts on launch coefficients, including the constant launch.
The signed reference weak defects and the true turn to FACE pad are separate.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_north_material_turn_basis import FACE, CUT, VALUES, SLOPES
from r623_remote_equilibrated_residuals import bound_coeff, TAIL
from r623_remote_positive_ports import CUT_ERROR, CUT_TRACE, real_geometry
from r623_two_physical_turn_trace_prices import (
    DOWN, EXTRA, LD, TURN, WEIGHTS, complement_trace, only, trace_kernel,
)

SIDE = 'north'
GATE = 1e-5
PAD = 4e-12
MASS = .00277
ZETA = 3.043
UP = 1.0000001
FLOOR = 1e-100
# Six Gauss nodes integrate the degree-eight dyadic P4 products exactly.
XI, WG = leg.leggauss(6)
# Positive per-product allowance for constructing nodes, weights, and shapes.
QUAD_PAD = 2e-11


def load_fields(base):
    receipt = json.loads(next((base/'receipt').rglob('north-material-turn-trials.json')).read_text())
    files = {}
    fields = []
    cuts = np.zeros((403,355))
    for b, row in enumerate(receipt['bands']):
        name = f'north-material-turn-trials-{b:02d}.npz'
        path = next((base/'fields').rglob(name))
        files[name] = digest(path)
        assert files[name] == row['sha256'] and row['block'] == b
        with np.load(path,allow_pickle=False) as data:
            nodes = data['nodes']
            modes = data['modes']
            indices = data['launches']
            C = data['coefficients']
            assert str(data['momentSHA']) == receipt['mother']['sha256']
            assert np.array_equal(data['legendreCoefficients'],VALUES)
            assert np.array_equal(indices,np.arange(16*b,min(355,16*b+16)))
            assert np.array_equal(modes,np.arange(max(0,indices[0]-48),indices[-1]+49))
            assert C.shape == (208,5,len(modes),len(indices)) and np.isfinite(C).all()
            assert np.array_equal(C[:-1,1],C[1:,0])
            assert np.array_equal(C[0,0],np.eye(len(modes))[:,indices-modes[0]])
            assert np.array_equal(C[-1,1],data['outerHeight'])
            if b:
                assert np.array_equal(mesh,nodes)
            else:
                mesh = nodes
            cuts[np.ix_(modes,indices)] = C[-1,1]
            fields.append((int(modes[0]),int(modes[-1])+1,indices,C))
    assert len(fields)==23 and mesh[0]==FACE[SIDE] and mesh[-1]==CUT[SIDE]
    return mesh,fields,cuts,files


def geometry(base):
    # Keep the proved native drift and coercivity floors. Increase the global
    # change in kJ and the raw Gauss contribution to V using the whole-domain
    # bound w<2.4. The two local R614/R623 collar enclosures are independent.
    folder = base/'geometry'
    prior = real_geometry(folder,SIDE)
    docs = [json.loads(p.read_text()) for p in folder.rglob('*.json')]
    doc, = [d for d in docs if isinstance(d,dict) and 'cases' in d and 'inputs' in d]
    rows = doc['cases']['actual']['summary'][2:]
    floor = 1.1245
    J = floor**(-1.5)*UP
    mx = lambda field: max(i[field] for i in rows)*UP+FLOOR
    relative = 1.501*mx('dW')/floor
    dk = 2.4**2*(2502*8.449e-13+1e-10)+31*1.235*8.449e-13
    prior[3] = max(prior[3],(2*J*dk+64*relative+3*2.4**2*J*mx('F')/floor)*UP)
    return prior


def add_moments(center,envelope,width,xcenter,xradius,cell_width,fees):
    # The second moment tensor uses absolute controls throughout. It covers
    # floating errors even at endpoint/bubble cancellation and signed zeros.
    x = xcenter + xradius*XI
    z = leg.legvander(x,4)
    forms = (z@VALUES.T, z@SLOPES.T/cell_width)
    for d,form in enumerate(forms):
        bound = 1.1 if d==0 else 3.5/cell_width
        moment = (.5*width)*(form.T@(WG[:,None]*form))
        absolute = (.5*width)*(abs(form).T@(WG[:,None]*abs(form)))
        budget = width*bound**2
        for family,p in np.argwhere(fees[:,:,d]>0):
            fee = fees[family,p,d]
            center[family,p] += fee*moment
            envelope[family,p] += fee*(absolute + budget)


def integrate(base,mesh):
    bank = CollarBank(base/'bank',mesh[0],mesh[-1])
    assert sorted(bank.files.values())==sorted(BANK_SHA) and len(bank.files)==24
    transfer = geometry(base)
    centers = np.zeros((208,2,3,5,5))
    envelopes = np.zeros_like(centers)
    face = mesh[0]
    breaks = sorted([face+GATE,face+.005997,face+.06249,7.11])
    count = 0
    last = -1
    highest = np.zeros(4)
    widths = np.array([.03,.06,.10,.15,.20,.25,.32,.40,.50,.65,.80,1.])
    cut_lower = np.full((len(widths),3),np.inf)
    for e,(lo,hi) in enumerate(zip(mesh,mesh[1:])):
        inside = [v for v in breaks if lo<v<hi]
        left = lo
        while left < hi:
            j = int(np.searchsorted(bank.starts,left,side='right')-1)
            header = bank.rows[j][0]
            right = min(hi,header[1],*(k for k in inside if k>left),hi)
            assert header[0] <= left < right <= header[1]
            if j != last:
                raw = bank.coeff(j)[:,:,:709]
                cm = 2*np.sum(abs(raw),axis=(1,2))*UP+FLOOR
                last = j
            tmax = right-face
            close = right <= face+.06249
            delta,d,c,ell,_,bank_error = bound_coeff(raw,header,left,right,close,SIDE,transfer)
            # Only this first 1/16 collar has the R623 linear C*deltaX
            # decomposition. The supported part is a fourth Gram below.
            if close:
                delta[3] = min(delta[3], (bank_error[3]+1.24e-7)*UP)
            assert np.all(delta>0) and d>=.05 and c>=0
            highest = np.maximum(highest,delta)
            dd,ss,gg,vv = delta
            fees = np.zeros((2,3,2))  # near-angle is a separate functional
            fees[0,0,1] = (2+3*ZETA**2/MASS)*dd**2/d
            fees[0,1,0] = (2+3*ZETA**2/MASS)*ss**2/d
            fees[0,0,0] = 3*vv**2/(MASS*d)
            A,S = ss+c*dd,gg+c*ss
            if right>mesh[-1]-widths[-1]:
                assert ell>0
                # Split half the angular reserve. For z=f u, divide the
                # ground form by f(cut)^2. Every Fourier component of u
                # then has radial/zero/angular lower coefficients T,V0,V2.
                lower = np.array([1/(1/d+2*c*c/ell),MASS*d,.5*ell])/UP
                select = right>mesh[-1]-widths-1e-14
                cut_lower[select] = np.minimum(cut_lower[select],lower)
            if left>=face+GATE:
                if ell<=0: raise ArithmeticError(('angular positivity',left,right,ell))
                fees[0,0,1] += 2*A**2/ell
                fees[0,1,0] += 2*S**2/ell
            else:
                assert right<=face+GATE
                der = 2.72*delta[:3]*np.log((2000+200*cm[:3])/delta[:3])/.00230*UP
                Lt,Ls = der[1]+c*der[0]+2e4*dd,der[2]+c*der[1]+2e4*ss
                w = 4*(GATE+1e-14)*1.2**2*(tmax+PAD+1e-14)/.05
                fees[1,0,1],fees[1,1,0] = w*Lt**2,w*Ls**2
                fees[1,1,1],fees[1,2,0] = w*A**2,w*S**2
            span = hi-lo
            center = ((left-lo)+(right-hi))/span
            rad = (right-left)/span
            add_moments(centers[e],envelopes[e],right-left,center,rad,span,fees*UP)
            count += 1
            left = right
    assert len(bank.rows)==4952 and count>=5159
    assert np.isfinite(cut_lower).all() and np.min(cut_lower)>0
    # Minimum energy on a finite segment with only its final value fixed is
    # sqrt(T V) tanh(width sqrt(V/T)). The quotient nu_m/sqrt(V_m)
    # is at most 1/sqrt(min(V0,V2)) uniformly, including m=0.
    tt,v0,v2 = cut_lower.T
    x = widths*np.sqrt(v0/tt)
    hyper_lower = x/(1+x)
    candidates = np.exp(2*ZETA*(widths+1e-14))/(np.sqrt(tt*np.minimum(v0,v2))*hyper_lower)*UP
    return centers,envelopes,dict(cutTrace=min(CUT_TRACE[SIDE]+8.108405,min(candidates))*UP,
           cutWindows=widths.tolist(),cutFloors=cut_lower.tolist(),cutPrices=candidates.tolist(),native=len(bank.rows),intersections=count,
           changes=transfer.tolist(),highest=highest.tolist(),bank=bank.files)


def angular_grams(centers,envelopes,fields,cuts,mesh,cut_trace):
    gram = np.zeros((4,355,355))
    magnitude = np.zeros_like(gram)
    values_max = np.zeros(355)
    shape_max = np.array([1,1,2/3,2/5,2/7])
    for e in range(len(mesh)-1):
        cell_max = np.zeros_like(cuts)
        for lo,hi,ix,whole in fields:
            v = whole[e]
            if mesh[e] < mesh[0]+.06249:
                cell_max[np.ix_(np.arange(lo,hi),ix)] = np.einsum('a,amj->mj',shape_max,abs(v))
        values_max = np.maximum(values_max,cell_max.T@cell_max.sum(axis=1))
        for b,(lo,hi,ix,whole) in enumerate(fields):
            n = (3*np.arange(lo,hi))**2
            v = whole[e]
            # Time integration has removed the native radial subdivision.
            # Fourier differentiation is diagonal before coefficient suprema.
            for f in range(2):
                if f==1 and not np.any(envelopes[e,f]): continue
                h = centers[e,f]
                ab = envelopes[e,f]
                y = np.zeros_like(v)
                yabs = np.zeros_like(v)
                for p in range(3):
                    if not np.any(ab[p]): continue
                    freq = np.asarray(n,dtype=float)**p
                    y += np.einsum('ad,dmj->amj',h[p],v)*freq[None,:,None]
                    yabs += np.einsum('ad,dmj->amj',ab[p],abs(v))*freq[None,:,None]
                for lo2,hi2,ix2,whole2 in fields[:b+1]:
                    a,z = max(lo,lo2),min(hi,hi2)
                    if a>=z: continue
                    x = whole2[e,:,a-lo2:z-lo2].reshape(-1,len(ix2))
                    yt = y[:,a-lo:z-lo].reshape(-1,len(ix))
                    ya = yabs[:,a-lo:z-lo].reshape(-1,len(ix))
                    con = x.T@yt
                    env = abs(x).T@ya
                    ij = np.ix_(ix2,ix)
                    gram[f][ij] += con
                    magnitude[f][ij] += env
                    if ix[0]!=ix2[0]:
                        ji = np.ix_(ix,ix2)
                        gram[f][ji] += con.T
                        magnitude[f][ji] += env.T
    # Physical outward cut: all 403 modes and the constant are retained.
    # The full north tensorial cap error, tested by any zero-turn field,
    # has squared norm at most CUT_ERROR^2*(CUT_TRACE+8.108405)*||cut||^2_{1/2}.
    q = np.sqrt(1+(3*np.arange(len(cuts),dtype=float))**2)
    cap = CUT_ERROR[SIDE]**2*cut_trace*UP
    gram[2] = cap*(cuts.T@(q[:,None]*cuts))
    magnitude[2] = cap*(abs(cuts).T@(q[:,None]*abs(cuts)))
    # PSD row-sum enclosure bounds the simultaneous supremum over the
    # supported collar at every time, including switching between elements.
    spike = .001028*240*1.873184e-13/(MASS*.05)*UP
    gram[3] = np.diag(values_max*spike)
    magnitude[3] = abs(gram[3])
    gram = (gram+gram.transpose(0,2,1))*.5
    magnitude = np.maximum(magnitude,magnitude.transpose(0,2,1))
    radius = QUAD_PAD*magnitude + FLOOR
    return gram,radius


def weights(base):
    with np.load(only(base/'weights','installed-weights.npz',WEIGHTS),allow_pickle=False) as f:
        ns = np.array(f['nodes'],dtype=LD)
        principal = np.array(f['principal'],dtype=LD)
    with np.load(only(base/'extra','extra-physical-principal-weights.npz',EXTRA),allow_pickle=False) as f:
        assert np.array_equal(ns,f['nodes'])
        keys = f['key'].tolist()
        extra = np.array(f['extra'],dtype=LD)
    root = np.asarray(TURN[1],dtype=LD)
    e = np.searchsorted(ns,root[0],side='right')-1
    a,b = complement_trace(ns,e,*root)
    cases = {'zeroRadial':a, 'zeroFullH1':b}
    for rho in (4.79154174e-10,2.43e-10):
        for ray in (4,9):
            w = (principal/(2*(1+1/LD('.90')))+rho)*DOWN
            key = '%g:%g:%d:%g:%g'%(rho,2.1e-6,ray,.90,.065)
            w[:,:2] += LD('.25')*extra[keys.index(key)]*DOWN
            cases[key] = trace_kernel(ns,w*DOWN,1,root)
    return {key:np.asarray(v,dtype=float)*UP+FLOOR for key,v in cases.items()}


def eigen_upper(gram,radius,k):
    d = np.sqrt(k)
    mat = (d[:,None]*gram)*d[None,:]
    err = (d[:,None]*radius)*d[None,:]
    # A posteriori verification of a real orthogonal change of basis.
    # No assumption on LAPACK accuracy or which eigenvalue comes last.
    _,v = np.linalg.eigh(mat)
    aux = v.T@mat@v
    scale = np.max(np.sum(abs(mat),axis=1))
    bnd = np.max(np.sum(abs(aux),axis=1))
    defect = np.max(np.sum(abs(v.T@v-np.eye(355)),axis=1)) + 2e-9
    assert defect<1e-5
    upper = (bnd+2e-8*scale)/(1-defect)+np.max(np.sum(err,axis=1))
    return math.sqrt(max(0,upper)*UP+FLOOR)


def run(base,out):
    mesh,fields,cuts,hashes = load_fields(base)
    cm,em,info = integrate(base,mesh)
    print('TRUE_NORTH_COEFFICIENT_DOMAIN',json.dumps(info,sort_keys=True),flush=True)
    gram,radius = angular_grams(cm,em,fields,cuts,mesh,info['cutTrace'])
    cases = weights(base)
    rows = {}
    for key,k in cases.items():
        assert k.shape==(355,) and np.all(np.isfinite(k)) and np.min(k)>0
        terms = [eigen_upper(g,r,k) for g,r in zip(gram,radius)]
        rows[key] = dict(bulk=terms[0],nearAngular=terms[1],cut=terms[2],
                         supportedPotential=terms[3],total=sum(terms)*UP)
    out.mkdir(parents=True,exist_ok=True)
    dest = out/'north-material-coefficient-and-cap-grams.npz'
    np.savez_compressed(dest,centers=gram,radii=radius,labels=list(cases),
                        kernels=np.stack(list(cases.values())))
    receipt = dict(sha256=digest(dest),inputs=hashes,domain=info,rows=rows,
                   scope='north FACE..true regular polar cut; zero-turn test energy; true minus signed 709 cubic and true polar minus model; excludes named-model residual and actual-turn-to-FACE pad')
    (out/'north-material-coefficient-and-cap-grams.json').write_text(
        json.dumps(receipt,sort_keys=True,allow_nan=False)+'\n')
    print('NORTH_TRUE_COEFFICIENT_AND_POLAR_GRAMS',receipt['sha256'],json.dumps(rows,sort_keys=True),flush=True)


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('base',type=Path)
    p.add_argument('out',type=Path)
    run(**vars(p.parse_args()))
