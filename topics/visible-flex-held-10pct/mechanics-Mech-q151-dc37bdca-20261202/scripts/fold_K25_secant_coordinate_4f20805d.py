"""Stream the original native phase enrichment, ring and rigid gauge without forming a dense Hessian."""
from pathlib import Path
import json
import mmap
from types import SimpleNamespace

import numpy as np


def grid_arrays(args):
    from q151_geometry import Q151Geometry
    from q151_ritz import L, R, DC, HALF, D, W, cap_speed, cap_slope, partitions, components
    from scipy.integrate import quad
    key = (args.grid / 'native_grid_metadata.npz')
    if key.exists():
        with np.load(key) as z:
            g = SimpleNamespace(**{k:z[k] for k in z.files}, nt=128, ss=2)
        for k in ('y0','yr','samples'):
            setattr(g,k,np.load(args.grid/(k+'.npy'),mmap_mode='r'))
        return g
    geom = Q151Geometry.from_cache(args.cache)
    u = np.arange(128)*2*np.pi/128
    ug = np.arange(256)*2*np.pi/256
    pieces = []
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            if chart == 'shoulder':
                q,w = partitions(0,L,64,[L+DC-v for v in (.1*D,.1*D+.05*D)])
                d,dq,dqq = HALF-q,-np.ones_like(q),np.zeros_like(q)
            else:
                q,w = partitions(0,R,11,[])
                d = np.array([quad(cap_speed,0,x,epsabs=1e-14)[0] for x in q])
                dq = cap_speed(q)
                t = q/R
                dqq = cap_slope(q)*W*(30-60*t**2+30*t**4)/(16*R*dq)
            fac = side*np.pi/(2*HALF)
            pieces.append((side,chart,q,w,d,np.full_like(q,side),np.pi/2+fac*(d-HALF),fac*dq,fac*dqq))
    n = sum(len(row[2]) for row in pieces)
    g = SimpleNamespace(u=u, nt=len(u), ss=2)
    for k,idx in [('q',2),('w',3),('d',4),('side',5),('polar',6),('polq',7),('polqq',8)]:
        setattr(g,k,np.concatenate([row[idx] for row in pieces]))
    names = ('y0','yr','samples')
    for k in names:
        arr = np.lib.format.open_memmap(args.grid/(k+'.npy'),mode='w+',dtype='float64',
                                        shape=(6,n,256 if k=='samples' else 128,3))
        setattr(g,k,arr)
    start = 0
    for side,chart,q,*unused in pieces:
        for k in range(0,len(q),8):
            qq = q[k:k+8]
            sl = slice(start+k,start+k+len(qq))
            src = np.asarray(geom.jets(chart,qq,ug,side=side))*150/geom.height
            g.y0[:,sl] = src[:,:,::2,:]
            g.samples[:,sl] = components(src,ug)
            g.yr[:,sl] = np.asarray(geom.jets(chart,qq,u,side=side,reference='revolution'))*150/geom.height
        start += len(q)
    for k in names:
        getattr(g,k).flush()
        setattr(g,k,np.load(args.grid/(k+'.npy'),mmap_mode='r'))
    np.savez(key,**{k:getattr(g,k) for k in ('q','u','w','d','side','polar','polq','polqq')})
    return g


def drop_pages(a):
    mapping = getattr(a, '_mmap', None)
    if mapping is not None and hasattr(mapping, 'madvise'):
        mapping.madvise(mmap.MADV_DONTNEED)


def enrichment(args,g,weights,centroid):
    from q151_ritz import Grid
    labels = []
    transforms = {}
    checkpoint = args.grid / 'enrichment_progress.json'
    if checkpoint.exists():
        previous = json.loads(checkpoint.read_bytes())
        labels = previous['labels']
        transforms = {k:np.asarray(v) for k,v in previous['coeff'].items()}
    weight = weights/weights.sum()
    def inner(a,b):
        return sum(np.einsum('ruc,ruc,ru->',v,z,weight) for v,z in zip(a,b))
    for label in (['rigid_rotation_'+str(j) for j in range(3)]+['revolution_minus_natural']+
                  ['phase_'+str(j) for j in range(15,180,15)]):
        if label in transforms:
            continue
        buf = np.empty(g.y0.shape)
        for start in range(0,len(g.q),8):
            sl = slice(start,start+8)
            natural = g.y0[:,sl]
            if label.startswith('rigid_rotation'):
                unit = np.eye(3)[int(label[-1])]
                buf[:,sl] = np.cross(unit,natural)
                buf[0,sl] = np.cross(unit,natural[0]-centroid)
            elif label == 'revolution_minus_natural':
                buf[:,sl] = g.yr[:,sl]-natural
            else:
                piece = SimpleNamespace(samples=g.samples[:,sl],y0=natural,q=g.q[sl],u=g.u,ss=g.ss,nt=g.nt)
                shifted,_ = Grid.phase(piece,np.deg2rad(float(label.split('_')[-1])))
                buf[:,sl] = shifted-natural
        for array in (g.y0,g.yr,g.samples):
            drop_pages(array)
        initial = np.sqrt(inner(buf,buf))
        coeff = np.zeros(len(labels))
        # Preserve both full-grid Gram--Schmidt passes and the original summation order.
        for _ in range(2):
            for j,other in enumerate(labels):
                prev = np.load(args.grid/(other+'.npy'),mmap_mode='r')
                a = inner(buf,prev)
                coeff[j] += a
                for jet in range(6):
                    buf[jet] -= a*prev[jet]
                del prev
        norm = np.sqrt(inner(buf,buf))
        if norm > 1.e-11*max(1.,initial):
            labels.append(label)
            np.save(args.grid/(label+'.npy'),buf/norm)
            coeff = np.r_[coeff,norm]
        transforms[label] = coeff
        tmp = checkpoint.with_suffix('.part')
        tmp.write_text(json.dumps(dict(labels=labels,coeff={k:v.tolist() for k,v in transforms.items()})))
        tmp.replace(checkpoint)
        del buf
    return labels,transforms


def coordinate(args,h,fields,replay,identities,energy,save,sha):
    from q151_ritz import Basis, E, NU, HALF, Ritz, forms
    # A changed source or reconstruction script receives a fresh resumable native grid.
    stamp = sha(args.plan.read_bytes() + Path(__file__).read_bytes())
    args.grid = args.grid / stamp[:16]
    args.grid.mkdir(parents=True,exist_ok=True)
    g = grid_arrays(args)
    _,_,_,jac = forms(g.y0)
    area = jac*g.w[:,None]*(2*np.pi/g.nt)
    centroid = (g.y0[0]*area[...,None]).sum(axis=(0,1))/area.sum()
    for x in (g.y0,g.yr,g.samples):
        drop_pages(x)
    labels,coeff = enrichment(args,g,area,centroid)
    assert 825+len(labels) == len(fields[0]) == len(fields[1])
    _,_,_,jac_rev = forms(g.yr)
    reg_w = jac_rev*g.w[:,None]*2*np.pi/g.nt
    reg_w /= reg_w.sum()
    reg_y = g.yr[0]-(reg_w[...,None]*g.yr[0]).sum(axis=(0,1))
    rings = np.argsort(abs(g.d-HALF))[:2]
    assert set(g.side[rings]) == {-1,1}
    er = np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1)
    ring = np.array([er*2*trig(2*g.u)[:,None]/(len(g.u)*len(rings)) for trig in (np.cos,np.sin)])
    angle = np.pi
    rotate = np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
    def jet(x,sl):
        sub = SimpleNamespace(u=g.u, **{k:getattr(g,k)[sl] for k in ('q','polar','polq','polqq')})
        on = np.ones_like(sub.q); zero = np.zeros_like(sub.q)
        basis = Basis(sub,(on,zero,zero),25,5)
        out = basis.apply(x[:825])
        for w,label in zip(x[825:],labels):
            extra = np.load(args.grid/(label+'.npy'),mmap_mode='r')
            out += w*extra[:,sl]
            del extra
        return out
    disp = [jet(x,rings)[0] for x in fields]
    def harmonic(y):
        return rotate@np.einsum('kuc,ruc->k',ring,y)
    cs = np.array([harmonic(g.y0[0,rings]+d) for d in disp])
    expected_cs = np.array([a['material_C_S_mm'] for a in replay['native']])
    if np.max(abs(cs-expected_cs)) > 1.e-8:
        raise ArithmeticError(f'Native ring replay error {cs-expected_cs}')
    delta = float(cs[1,0]-cs[0,0]); v=(fields[1]-fields[0])/delta
    dcs = harmonic(jet(v,rings)[0])
    gauge = np.zeros(6);dense=np.zeros((2,2));analytic=np.zeros(2)
    finite = {a: np.zeros(2) for a in (1e-3,1e-4)}
    for i in range(0,len(g.q),16):
        sl=slice(i,i+16); y=g.y0[:,sl]; dv=jet(v,sl); ww=g.w[sl,None]*2*np.pi/g.nt
        gauge[:3]+=np.sum(reg_w[sl,:,None]*dv[0],axis=(0,1))
        gauge[3:]+=np.sum(reg_w[sl,:,None]*np.cross(reg_y[sl],dv[0]),axis=(0,1))
        a,b,_,j=forms(y);inv=1/j**2
        prop=SimpleNamespace(ai=(a[2]*inv,-a[1]*inv,a[0]*inv),detai=inv,weights=j*ww)
        def strain_energy(deformed):
            ax,bx,_,_=forms(deformed)
            return np.array([Ritz.invariant(prop,[(a1-b1)*factor for a1,b1 in zip(after,before)],C)[0].sum()/1000
                    for after,before,factor,C in ((ax,a,.5,E*h/(2*(1-NU**2))),(bx,b,1,E*h**3/(24*(1-NU**2))))])
        for dest,x in zip(dense,fields):
            dest+=strain_energy(y+jet(x,sl))
        analytic+=np.array([a.sum() for a in energy(y,dv,h,ww)])
        for step,vec in finite.items():
            vec+=(strain_energy(y+step*dv)+strain_energy(y-step*dv))/(2*step**2)
    expected=np.array([[r['membrane_J'],r['bending_J']] for r in replay['native']])
    errs=(dense-expected)/abs(expected)
    if np.max(abs(errs))>1e-7 or max(abs(dcs-[1,0]))>1e-9 or np.max(abs(gauge))>1e-9:
        raise ArithmeticError(f'Native replay/constraint failure {errs} {dcs} {gauge}')
    finite_error={str(k):((z-analytic)/abs(analytic)).tolist() for k,z in finite.items()}
    if max(abs(i) for i in finite_error[str(1e-4)])>2e-5:
        raise ArithmeticError(f'Natural quadratic finite difference {finite_error}')
    path=args.work/'coordinate.npz'
    np.savez(path,v=v,centroid=centroid,**{'coeff_'+l:coeff[l] for l in labels})
    save(args.work/'coordinate.json',dict(h_mm=h,inputs=identities,material_CS_mm=cs.tolist(),
         delta_C_mm=delta,Cprime_Sprime=dcs.tolist(),gauge=gauge.tolist(),
         gauge_units=['mm/mm']*3+['mm^2/mm']*3,nat_quadratic_J_per_mm2=analytic.tolist(),
         symmetric_natural_perturbation_relative_error=finite_error, original_energy_relative_replay=errs.tolist(),
         enrichment=labels,secant_raw_sha256=sha(v.tobytes()),coordinate_archive_sha256=sha(path.read_bytes())))
