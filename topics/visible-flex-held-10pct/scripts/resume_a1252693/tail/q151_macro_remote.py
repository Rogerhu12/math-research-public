"""Joint physical exterior-height and metric tangents on a frozen q151 annulus.

The metric file uses the published log-radius Bernstein schema. Each of the
13 compact controls changes w affinely relative to this same background.
The right hand sides differentiate the original undivided equations at fixed
(U,P). Actual Jacobi fields are recovered and checked at nodes and midpoints.
All curvature/ellipticity guards here are samples for continuation design.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular

from q151_annulus import Annulus, R, W, Q, fl, SOURCES, digest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'geometry'))
from annulus_lobatto import assemble, physical, interpolated
import annulus_steer as steer

WINDOWS = [
    ('absolute', .05, .25), ('relative', .10, .28), ('absolute', .10, .28),
    ('absolute', .018, .10), ('absolute', .15, .285), ('absolute', .20, .285),
    ('absolute', .03, .16), ('absolute', .065, .22), ('absolute', .045, .12),
    ('absolute', .12, .20), ('absolute', .20, .25), ('absolute', .03, .07),
    ('absolute', .24, .285),
]


def bump(model, t):
    r, w, A = model.background(t)
    eta = np.zeros((len(r), len(WINDOWS)))
    eta_r = np.zeros_like(eta)
    for j, (kind, lo, hi) in enumerate(WINDOWS):
        s = np.clip((r-lo)/(hi-lo), 0, 1)
        v = s*(1-s)
        eta[:, j] = 64*v**3
        eta_r[:, j] = 192*v**2*(1-2*s)/(hi-lo)
        if kind == 'relative':
            eta_r[:, j] = -A*w/r*eta[:, j] - w*eta_r[:, j]
            eta[:, j] *= -w
    return eta, eta_r


def inputs(args):
    z = np.load(args.field)
    g = json.loads(args.geometry.read_text())
    if 'macro' in g or 'geometry' not in g:
        raise ValueError('This replay requires the published log-Bernstein base metric schema')
    field = digest(args.field)
    H = z['Hphysical']
    m = len(H)
    row = next(i for i in json.loads(args.history.read_text()) if i['accepted'] and i['field_sha256'] == field)
    cells = g['geometry']
    key = hashlib.sha256(json.dumps(cells, separators=(',', ':')).encode()).hexdigest()
    assert key == z['geometry'].item() and list(SOURCES) == row['source_sha256']
    if 'geometry_sha256' in row:
        assert key == row['geometry_sha256']
    cells = [(Q(l), Q(u), list(map(Q,c))) for l,u,c in cells]
    fl.RO = Q('.00001')
    t, y, v = z['x'], z['y'].T, z['dy'].T
    assert np.all(np.diff(t) > 0) and args.angles > 8*m
    model = Annulus(fl.numerical(cells), H, np.zeros(m), args.angles)
    cut = np.load(args.boundary)
    receipt = json.loads(args.boundary.with_name('return.json').read_text())
    assert receipt['verified'] and (receipt.get('verified_nonlinear_deep') or 'audit' in receipt)
    assert receipt['boundary_sha256'] == digest(args.boundary) and receipt['J_shape'] == [3*m+2, m]
    assert max(receipt['root_blocks'].values()) < 1e-9 and min(receipt['min_A'], receipt['min_D']) > 0
    assert receipt['metric'] == key == cut['geometry'].item() and receipt['field'] == field == cut['source_field'].item()
    assert np.array_equal(cut['U'], y[0, :m]) and y.shape == v.shape == (len(t), 2*m+1)
    model.U0, model.P0, model.J0 = cut['U'], cut['P'], cut['J']
    assert model.J0.shape == (m+1, m)
    res, domain = assemble(model, t, np.c_[y,v], 1.)
    error = float(np.max(abs(res)))
    assert error < 3e-9 and domain > 0

    def change(tt, unused_cells, unused_basis):
        eta, eta_r = bump(model, tt)
        da = eta/model.background(tt)[0][:,None]
        return da, eta_r-da

    steer.local_controls = change
    return model, z, t, y, v, cells, key, error, float(domain)


def joint(model, t, y, v, cells, observe):
    n, k = y.shape
    m = model.M
    nw = len(WINDOWS)
    q = nw+m
    h = np.diff(t)
    tm = (t[:-1]+t[1:])/2
    ym, vm = interpolated(y, v, h, .5)
    jl, jr = model.bc_jac(y[0], y[-1])
    assert not np.any(jl[:m]) and not np.any(jr[m:])
    frame = np.linalg.qr(jl[m:].T, mode='complete')[0][:,k-m:]
    backmap = np.empty((n,m,m))
    coef = np.empty((n,m,q))
    edge = [None,None]

    def sweep():
        space = frame.copy()
        part = np.zeros((k,q))
        for start in range(0,n-1,4):
            stop = min(n-1,start+4)
            nodes, spans = slice(start,stop+1), slice(start,stop)
            _,_,fy,gy = physical(model,t[nodes],y[nodes],v[nodes],True)
            fn = np.zeros((stop-start+1,k,q))
            fn[:,:,:nw] = steer.forcing(model,t[nodes],y[nodes],v[nodes],cells,WINDOWS)
            sol = np.linalg.solve(gy,np.concatenate([-fy,fn],axis=2))
            dv, v0 = sol[:,:,:k], sol[:,:,k:]
            if stop == n-1:
                edge[:] = [dv[-1],v0[-1]]
            _,_,fm,gm = physical(model,tm[spans],ym[spans],vm[spans],True)
            force = np.zeros((stop-start,k,q))
            force[:,:,:nw] = steer.forcing(model,tm[spans],ym[spans],vm[spans],cells,WINDOWS)
            d = h[spans,None,None]
            c, e = d*fm/8-gm/4, -d*fm/8-gm/4
            left = fm/2-1.5*gm/d+c@dv[:-1]
            right = fm/2+1.5*gm/d+e@dv[1:]
            rhs = force-c@v0[:-1]-e@v0[1:]
            for j in range(stop-start):
                qr, tr = np.linalg.qr(np.c_[left[j]@space,right[j]].T, mode='complete')
                kernel = qr[:,k:]
                base = qr[:,:k] @ solve_triangular(tr[:k].T,rhs[j]-left[j]@part,lower=True,check_finite=False)
                nxt, upper = np.linalg.qr(kernel[m:],mode='reduced')
                back = solve_triangular(upper.T,kernel[:m].T,lower=True,check_finite=False).T
                along = nxt.T@base[m:]
                pn = base[m:]-nxt@along
                source = base[:m]-back@along
                original = (dv[j],v0[j],fy[j],gy[j],fn[j],fm[j],gm[j],force[j],dv[j+1],v0[j+1])
                yield start+j,space,part,nxt,pn,back,source,original
                space, part = nxt, pn

    for i,_,_,end,p1,back,source,_ in sweep():
        backmap[i], coef[i] = back,source
    border = np.zeros((m,q))
    border[:,nw:] = np.eye(m)/(R*W)
    coef[-1] = np.linalg.solve(jr[:m]@end,border-jr[:m]@p1)
    for i in range(n-2,-1,-1):
        coef[i] += backmap[i]@coef[i+1]
    outer = end@coef[-1]+p1
    inner = frame@coef[0]
    bc = jl@inner+jr@outer
    bc[:m] -= border
    absolute = {'BC':0.,'node':0.,'midpoint':0.}
    relative = dict(absolute)
    def record(name, residue, magnitude):
        norm = float(np.max(abs(residue)))
        absolute[name] = max(absolute[name],norm)
        relative[name] = max(relative[name], norm/max(1.,float(magnitude)))
    record('BC',bc,np.linalg.norm(jl,np.inf)*np.max(abs(inner))+np.linalg.norm(jr,np.inf)*np.max(abs(outer))+np.max(abs(border)))
    for i,space,p,nxt,pn,_,_,original in sweep():
        dv,v0,fy,gy,fn,fm,gm,force,dvn,vn0 = original
        x, xn = space@coef[i]+p, nxt@coef[i+1]+pn
        vx, vn = dv@x+v0, dvn@xn+vn0
        record('node',fy@x+gy@vx-fn,np.linalg.norm(fy,np.inf)*np.max(abs(x))+np.linalg.norm(gy,np.inf)*np.max(abs(vx))+np.max(abs(fn)))
        xm = (x+xn)/2+h[i]*(vx-vn)/8
        vmid = 1.5*(xn-x)/h[i]-(vx+vn)/4
        record('midpoint',fm@xm+gm@vmid-force,np.linalg.norm(fm,np.inf)*np.max(abs(xm))+np.linalg.norm(gm,np.inf)*np.max(abs(vmid))+np.max(abs(force)))
        observe(i,x,vx)
    vx = edge[0]@outer+edge[1]
    _,_,fy,gy = physical(model,t[-1:],y[-1:],v[-1:],True)
    fn = np.zeros((k,q))
    fn[:,:nw] = steer.forcing(model,t[-1:],y[-1:],v[-1:],cells,WINDOWS)[0]
    record('node',fy[0]@outer+gy[0]@vx-fn,np.linalg.norm(fy[0],np.inf)*np.max(abs(outer))+np.linalg.norm(gy[0],np.inf)*np.max(abs(vx))+np.max(abs(fn)))
    observe(n-1,outer,vx)
    assert np.isfinite(outer).all() and max(relative.values()) < 1e-9, (absolute,relative)
    return outer,vx,dict(max_absolute_all_rows=max(absolute.values()),absolute_by_block=absolute,relative_by_block=relative)


def guard_observer(model,t,y,v):
    m=model.M;T=model.co;dt=model.dt;dtt=model.dtt;r,w,A=model.background(t)
    eta,ep=bump(model,t)
    eta=np.c_[eta,np.zeros((len(t),m))];ep=np.c_[ep,np.zeros((len(t),m))]
    forced=[];records=[];base_S=np.inf;base_K=0.
    def observe(i,x,dv):
        nonlocal base_S,base_K
        rr,ww,aa=r[i],w[i],A[i];a=ww/rr;E=1+ww*ww
        u=y[i,:m]@dt[1:];utt=y[i,:m]@dtt[1:];p=y[i,m:]@T
        b=y[i,m:]@dt-u;vp=v[i,m:]@T
        S=1+p+E*utt;D=1-ww*ww*((1+p)**2/E+u*u)
        X=a/E*(vp+aa*(1+p)/E)/np.sqrt(D);Y=a*b/np.sqrt(E*D);Z=a*((1+p)/E+utt)/np.sqrt(D)
        gap=np.hypot(X-Z,2*Y);sgn=np.where(X+Z>=0,1.,-1.)
        K=np.abs(X+Z+sgn*gap)/2;base_S=min(base_S,float(min(S)));base_K=max(base_K,float(max(K)))
        pick=np.flatnonzero((S<.58)|(K>2.95))
        if not len(pick):return
        # Axial/reflection partners have the same material cosine-branch response.
        pick=pick[pick<=T.shape[1]//4]
        if not len(pick):return
        # Differentiate the nonzero extremal eigenvalue; coincident eigenvalues
        # are saved with NaN curvature derivative since the spectral norm is nonsmooth.
        sel=pick;sc=1e-25j
        ac=a+sc*eta[i]/rr;wc=ww+sc*eta[i];ec=1+wc*wc
        ap=aa+sc*(rr*ep[i]/ww-aa*eta[i]/ww)
        uc=u[sel,None]+sc*dt[1:,sel].T@x[:m];utc=utt[sel,None]+sc*dtt[1:,sel].T@x[:m]
        pc=p[sel,None]+sc*T[:,sel].T@x[m:];vpc=vp[sel,None]+sc*T[:,sel].T@dv[m:]
        bc=b[sel,None]+sc*(dt[:,sel].T@x[m:]-dt[1:,sel].T@x[:m])
        dc=1-wc*wc*((1+pc)**2/ec+uc*uc);ss=1+pc+ec*utc
        xc=ac/ec*(vpc+ap*(1+pc)/ec)/np.sqrt(dc);yc=ac*bc/np.sqrt(ec*dc);zc=ac*((1+pc)/ec+utc)/np.sqrt(dc)
        eig=(xc+zc+sgn[sel,None]*np.sqrt((xc-zc)**2+4*yc*yc))/2
        dk=sgn[sel,None]*eig.imag/sc.imag
        scale=np.maximum(1.,abs(X[sel])+abs(Z[sel])+2*abs(Y[sel]))
        ties=(gap[sel]<=1e-12*scale)|(abs(X[sel]+Z[sel])<=1e-12*scale)
        dk[ties,:]=np.nan
        ds=ss.imag/sc.imag
        forced.append(np.c_[np.full(len(sel),i),sel,S[sel],K[sel]])
        records.append((ds,dk))
    def result():
        if not records:return {},base_S,base_K
        return dict(guard_samples=np.vstack(forced),guard_dS=np.vstack([a for a,_ in records]),guard_dK=np.vstack([b for _,b in records])),base_S,base_K
    return observe,result



def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ('field','history','geometry','boundary','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--reference-dn',type=Path)
    ap.add_argument('--angles',type=int,default=264)
    a = ap.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    md,z,t,y,v,cells,key,raw,d = inputs(a)
    m,nw = md.M,len(WINDOWS)
    H = z['Hphysical']
    guard, done = guard_observer(md,t,y,v)
    start = max(0,int(np.searchsorted(md.background(t)[0], min(lo for _,lo,_ in WINDOWS)))-1)
    saved = np.empty((len(t)-start,2,2*m+1,m))
    def observe(i,xx,vv):
        guard(i,xx,vv)
        if i >= start:
            saved[i-start] = np.stack((xx[:,nw:],vv[:,nw:]))
    x,vx,check = joint(md,t,y,v,cells,observe)
    g,minS,maxK = done()
    if not g:
        g['guard_samples'] = np.empty((0,4))
        g['guard_dS'] = g['guard_dK'] = np.empty((0,nw+m))
    ds_guard, dk_guard = g.pop('guard_dS'),g.pop('guard_dK')
    g.update(guard_dS=ds_guard[:,:nw],guard_dSH=ds_guard[:,nw:],guard_dK=dk_guard[:,:nw],guard_dKH=dk_guard[:,nw:])
    A = md.background(t[-1:])[2][0]
    ds = W*x[m:]
    dd = (W/R)*(vx[m:]+A*x[m:])
    jet = np.r_[ds[1:],dd[1:],ds[:1],dd[:1],np.c_[np.zeros((m,nw)),np.eye(m)]]
    assert np.isfinite(jet).all() and np.max(abs(x[:m,:nw])) < 1e-9
    assert np.max(abs(x[:m,nw:]-np.eye(m)/(R*W))) < 1e-8
    ref_error = None
    if a.reference_dn:
        zz = np.load(a.reference_dn)
        j = json.loads(a.reference_dn.with_suffix('.json').read_text())
        assert j['verified_nonlinear_deep'] and j['packet']==digest(a.reference_dn)
        assert zz['field'].item()==digest(a.field) and zz['inner_boundary'].item()==digest(a.boundary) and np.array_equal(zz['physical_H'],H)
        ref_error = float(np.max(abs(zz['J']-jet[:,nw:])))
        assert ref_error < 1e-6*max(1.,np.max(abs(zz['J']))),ref_error
    dest = a.out/'macro-columns.npz'
    np.savez_compressed(dest,physical_H=H,Jphysical=jet[:,nw:],macro_start=start,
                        macro_H_tangents=saved,**g,field=digest(a.field),metric=key,
                        columns=jet[:,:nw],slopes=ds[:,:nw],seconds=dd[:,:nw],
                        windows=json.dumps(WINDOWS),inner_boundary=digest(a.boundary),
                        nonlinear_deep=True,radius=R,background_slope=W)
    report = dict(packet=digest(dest),source=digest(Path(__file__)),field=digest(a.field),
                  history_sha256=digest(a.history),geometry_file=digest(a.geometry),
                  metric=key,native_source=digest(a.boundary),verified_nonlinear_deep=True,
                  original_annulus_residual=raw,minD=d,windows=WINDOWS,
                  m2_slopes=ds[1,:nw].tolist(),m4_slopes=ds[2,:nw].tolist(),
                  shape=list(jet[:,:nw].shape),global_minS=minS,global_maxK=maxK,
                  nodes=len(t),angles=a.angles,guard_sample_count=len(g['guard_samples']),
                  nondifferentiable_curvature_rows=int(np.sum(np.any(~np.isfinite(dk_guard),axis=1))),
                  guard_scope='Nodal fundamental quadrature samples; ties between absolute principal curvatures carry NaN sensitivities. Evaluate actual trial fields to establish acceptance.',
                  reference_dH_error=ref_error,**check)
    (a.out/'macro-columns.json').write_text(json.dumps(report,indent=2)+'\n')
    print(report,flush=True)

if __name__=='__main__':
    main()
