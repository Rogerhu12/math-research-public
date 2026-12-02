"""Independently perturb the saved physical input jets in complex arithmetic on all spans beyond the corrected first span."""
import argparse
import json
from math import comb
from pathlib import Path
import numpy as np
from cartesian_axis_columns import L, read, sha, Annulus, fl, field_data, install_background, fixed_basis, SUPPORT, EDGES


def frac(v):
    return L(v.numerator)/L(v.denominator)


def bern(n, t):
    return np.column_stack([comb(n,k)*(1-t)**(n-k)*t**k for k in range(n+1)])


def backgrounds(r, R, cells, controls):
    K = frac(fl.K)
    base = K*r*(1-2*(r/R)**2/3+(r/R)**4/5)
    t = np.log(r/frac(fl.RO))+cells[-1][1]
    log = t<cells[-1][1]
    if log.any():
        ends = [p[1] for p in cells]
        index = np.searchsorted(ends,t[log])
        for j in np.unique(index):
            choice = np.flatnonzero(log)[index==j]
            l,u,c = cells[j]
            arg = (t[choice]-l)/(u-l)
            base[choice] = r[choice]*(bern(5,arg)@c)
    directions = np.zeros((len(r),45),dtype=L)
    for k,(kind,l,u) in enumerate(SUPPORT):
        l,u = frac(l),frac(u)
        s = np.clip((r-l)/(u-l),0,1)
        B = 64*s**3*(1-s)**3
        directions[:,k] = B*(-base if kind=='relative' else 1)
    return base+directions[:,:13]@controls,directions


def complex_nodes(sign,z,md,original,r,Y,V):
    unit = L('1e-20')*1j
    eta,ep = fixed_basis(original,z['x'])
    eta,ep = [np.column_stack((v,np.zeros((len(r),32)))) for v in (eta,ep)]
    _,w,A = md.background(z['x'])
    wc = w.astype(L)[:,None]+unit*eta
    wpc = (A.astype(L)*w/r)[:,None]+unit*ep
    yv, vv = z['y'].T.astype(L),z['dy'].T.astype(L)
    def measure(y,direction,indices):
        return (y[:,indices]@sign)[:,None]+unit*np.einsum('nmk,m->nk',direction[:,indices],sign,dtype=L)
    U = measure(yv,Y,slice(0,32))
    P = measure(yv,Y,slice(33,None))
    Pt = measure(vv,V,slice(33,None))
    M = yv[:,32,None]+unit*Y[:,32]
    Mt = vv[:,32,None]+unit*V[:,32]
    return [r[:,None]*wc*U,wc*P,wc/r[:,None]*Pt+wpc*P,wc*M,wc/r[:,None]*Mt+wpc*M],unit


def integral(order,r,nodal,unit,sign,source_cells,controls,first):
    g,weights = [p.astype(L)/2 for p in np.polynomial.legendre.leggauss(order)]
    g += L('.5')
    cells = [(frac(l),frac(u),np.array([frac(c) for c in cc])) for l,u,cc in source_cells]
    edges = sorted(set([frac(edge) for edge in EDGES]+[frac(fl.RO)*np.exp(u-cells[-1][1]) for _,u,_ in cells]))
    result = np.zeros((2,45),dtype=L)
    for i in range(1,len(r)-1):
        a,b = r[i:i+2];h = b-a
        bounds = [a]+[edge for edge in edges if a<edge<b]+[b]
        l,z = [[j[k] for j in nodal] for k in (i,i+1)]
        y,d,dd,m,mp = l
        v,e,ee,t,tp = z
        # Adjacent degree-five Bernstein height controls differentiated before evaluation.
        hpoly = np.stack([y,y+h*d/5,y+2*h*d/5+h*h*dd/20,
                          v-2*h*e/5+h*h*ee/20,v-h*e/5,v])
        dpoly = 5*np.diff(hpoly,axis=0)/h
        mpoly = np.stack([m,m+h*mp/3,t-h*tp/3,t])
        for lo,hi in zip(bounds[:-1],bounds[1:],strict=True):
            x = lo+(hi-lo)*g
            local = (x-a)/h
            vp = bern(4,local)@dpoly + bern(3,local)@mpoly
            w, dw = backgrounds(x,r[-1],cells,controls)
            wc = w[:,None]+unit*dw
            speed = np.sqrt(1+wc*wc-(wc+vp)**2)
            result[int(i>=first)] += (hi-lo)*(weights@speed.imag)/unit.imag
    return np.asarray(result,float)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for k in ('cloud','packet','out'):
        p.add_argument('--'+k,required=True,type=Path)
    a = p.parse_args()
    pk = read(a.packet); hashes=pk['sources']
    base = a.cloud/'spectral-strong-return'; field=base/'field-001.npz';geom=base/'geometry-001.json'
    tpath=a.cloud/'strong-columns/all-node-tangents.npz'
    assert sha(field)==hashes['field'] and sha(geom)==hashes['geometry'] and sha(tpath)==hashes['node_tangents']
    z,cells,controls,r,jets,means,hsha = field_data(field,geom)
    assert hsha==pk['actual_height_jets'];r=r.astype(L)
    first=np.flatnonzero(r>=L('0.00001'))[0]
    assert r[1]==pk['inner_splice_radius'] and r[first]==pk['regular_annulus_starts_at']
    model=Annulus(fl.numerical(cells),z['Hphysical'],np.zeros(32),65);original=install_background(model,z['coefficients'])
    with np.load(tpath) as raw: Y,V = raw['y_tangent'],raw['dy_tangent']
    reports=[]; rows=[]
    for axis in range(2):
        sign=np.ones(32,dtype=L) if axis==0 else (-L(1))**np.arange(1,33)
        nodes,unit=complex_nodes(sign,z,model,original,r,Y,V)
        ab,cd=[integral(k,r,nodes,unit,sign,cells,z['coefficients'],first) for k in (8,16)]
        err=np.max(abs(ab-cd),axis=1)
        check=np.max(abs(cd[1]-pk['cap_regular_rows'][axis]))
        assert np.all(abs(cd[0])<=pk['micro_annulus_derivative_bound'][axis]) and check<2e-11 and max(err)<2e-11
        row=cd.sum(axis=0)-pk['shoulder_rows'][axis]
        rows.append(row.tolist())
        reports.append(dict(max_micro_derivative=float(max(abs(cd[0]))),micro_rows=cd[0].tolist(),regular_independent_difference=float(check),
                            independent_quadrature_change_8_16=err.tolist()))
    payload=dict(angles=pk['angles'],sign=pk['sign'],center=pk['center'],center_intervals=pk['center_intervals'],
        column_order=pk['column_order'],rows=rows,source=sha(Path(__file__)),initial_rows_sha256=sha(a.packet),
        field=hashes['field'],metric=pk['metric'],true_cut=pk['true_cut'],native_root=pk['native_root'],
        node_tangents=hashes['node_tangents'],shoulder_tangents=hashes['shoulder_tangents'],readback=reports,
        inner_splice_value_error_upper=pk['inner_splice_value_error_upper'],inner_splice_radius=pk['inner_splice_radius'],
        scope='Two real-input physical response rows for the material half-chord from the first corrected outer node r1 through the actual shoulder. Complex-step applied before products, second jets and Bernstein interpolation, integrated on all piecewise smooth cells. The deep and corrected first interval contributes a separately bounded value remainder. For any candidate with relative metric error epsilon, its unknown cap radius at r1 is at most r1*sqrt((1+epsilon)*(1+max_background_slope_squared)); the sum with r1 bounds its discrepancy from the surrogate initial radius.')
    a.out.write_text(json.dumps(payload,indent=2,allow_nan=False)+'\n')
    for report in reports: print({k:v for k,v in report.items() if k!='micro_rows'},flush=True)


if __name__=='__main__':
    main()
