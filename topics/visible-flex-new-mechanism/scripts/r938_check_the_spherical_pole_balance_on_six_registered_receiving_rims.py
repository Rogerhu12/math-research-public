"""Read all six archived spherical interfaces and the balance on their existing prefixes."""
import hashlib
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from flint import acb, arb, ctx


def exact(x):
    n, d = float(x).as_integer_ratio()
    return arb(n) / arb(d)


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def read(saved, record):
    path = saved / record["name"]
    if path.stat().st_size != record["bytes"] or digest(path) != record["sha256"]:
        raise ValueError(f"Wrong archived field: {path.name}")
    with np.load(path, allow_pickle=False) as f:
        return {key: f[key] for key in f}


def projected_fft(z, count):
    # All functions use original u with full period 2*pi. A even, B odd, both pi-periodic.
    size = len(z)
    coef = np.fft.rfft(z, axis=0) / size
    coef[1:] *= 2
    if size % 2 == 0:
        coef[-1] *= .5
    coef[1::2] = 0
    coef[:, 0] = coef[:, 0].real
    coef[:, 1] = 1j * coef[:, 1].imag
    samples = np.arange(count) * (2*np.pi/count)
    return (np.exp(1j*samples[:, None]*np.arange(len(coef))) @ coef).real


def candidate(y, size, degree):
    ab = projected_fft(y[:, :2], size)
    l, m = 1/ab[:, 0], ab[:, 1]/ab[:, 0]
    fc = np.fft.rfft(l) / size
    fm = np.fft.rfft(m) / size
    i = np.arange(degree+1)*2
    ell = 2*fc[i].real
    ell[0] *= .5
    mix = -2*fm[i].imag
    mix[0] = 0.
    return ell, mix


def finite_ab(y):
    # Exact mathematical trigonometric interpolants of dyadic node values,
    # followed by mirror and half-turn averages. The full-circle Nyquist cosine is unsplit in samples.
    n = len(y)
    periods = n//2
    if n % 4:
        raise ValueError("quarter-turn labels required")
    a = [(exact(y[j, 0])+exact(y[j+periods, 0]))/2 for j in range(periods)]
    b = [(exact(y[j, 1])+exact(y[j+periods, 1]))/2 for j in range(periods)]
    cosine = [(2*j*arb.pi()/periods).cos() for j in range(periods)]
    sine = [(2*j*arb.pi()/periods).sin() for j in range(periods)]
    ca, sb = [], []
    for j in range(periods//2+1):
        w = arb(1 if j in (0, periods//2) else 2)/periods
        ca.append(w*sum(a[k]*cosine[k*j % periods] for k in range(periods)))
        sb.append(w*sum(b[k]*sine[k*j % periods] for k in range(periods)) if j not in (0, periods//2) else arb(0))
    return ca, sb


def laurent(coeff, is_sine):
    m = len(coeff)-1
    v = [acb(0) for _ in range(2*m+1)]
    v[m] = acb(0) if is_sine else acb(coeff[0])
    for k in range(1, m+1):
        x = acb(0, -coeff[k]/2) if is_sine else acb(coeff[k]/2)
        v[m+k], v[m-k] = x, x.conjugate()
    return v


def product(a, b):
    c = [acb(0) for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def summary_bound(x):
    return str(x)


def rigorous(y, p, v, saved_k, cfg):
    ac, bs = finite_ab(y)
    denom_lower = abs(ac[0])-sum(abs(x) for x in ac[1:])
    if not denom_lower > 0:
        return dict(status="inconclusive inverse bound", denominator=str(denom_lower))
    ell, mix = candidate(y, cfg["sample_angles"], cfg["approximation_degree"])
    lc = list(map(exact,ell))
    ms = list(map(exact,mix))
    aa = laurent(ac,False)
    bb = laurent(bs,True)
    ql = product(aa,laurent(lc,False))
    qm = product(aa,laurent(ms,True))
    mid = len(ql)//2
    ql[mid] -= 1
    for j,x in enumerate(bb):
        qm[mid-len(bb)//2+j] -= x
    el = sum(map(abs,ql))/denom_lower
    em = sum(map(abs,qm))/denom_lower
    pp, vv = exact(p), exact(v)
    l2 = lc[0]**2+sum(x**2/2 for x in lc[1:])
    d2 = sum((2*j*lc[j]+vv*ms[j])**2/(2*((2*j)**2-1)) for j in range(1,len(lc)))
    w = vv**2 + pp**2*(l2-d2)
    def price(dl,dm):
        dd = (2*dl+abs(vv)*dm)/arb(3).sqrt()
        return pp**2*(dl*(2*l2.sqrt()+dl)+dd*(2*d2.sqrt()+dd))
    sign = lambda x: 1 if x > 0 else (-1 if x < 0 else 0)
    err = price(el,em)
    # Every number in the radius constructor is an outward upper endpoint.
    gap = w-1+arb(0,err.upper())
    robust = None
    for b in range(0,54):
        delta = arb(1)/(2**b)
        if sign(w-1+arb(0,price(el+delta,em+delta).upper())) == sign(gap) and sign(gap):
            robust = dict(power_of_two=-b, value=float(2.**(-b)))
            break
    return dict(status="all-angle finite trace enclosed", min_abs_A=summary_bound(denom_lower),
                candidate_residual_uniform=[str(el),str(em)], W_spherical_minus_one=str(gap),
                sign=sign(gap),robust_extra_each_physical_trace_at_same_p_v=robust,
                exact_spherical_curvature_shift_from_saved=str((1-vv**2)/pp**2-exact(saved_k)),
                approximate_W=float(w), polynomial_degree_in_original_u=2*(len(lc)-1))


def station(y,p,v,K,cfg):
    lc,ms=candidate(y,cfg["feedback_angles"],cfg["feedback_degree"])
    k=2*np.arange(1,len(lc))
    L=p*lc[1:]; B=-p*p*ms[1:]
    H=(v/p)*B-k*L
    dwterms=(v*v+p*p*K-1)*(-H*B/(p*p*(k*k-1)))
    wterms=(L**2-H*H/(k*k-1))/2
    return [v*v+(p*lc[0])**2+wterms.sum()-1, dwterms.sum(), p*p*K+v*v-1],dwterms,wterms


def do_curve(out,prefix,case,cert_row,cfg,name):
    z=prefix['fields_A_B_X_Tsouth_e_N'];ss=prefix['s']
    sums=[]; bb=[]; ww=[]
    for args in zip(z,prefix['p'],prefix['slope_south'],prefix['K'],strict=True):
        a,b,w=station(*args,cfg)
        sums.append(a);bb.append(b);ww.append(w)
    a=np.array(sums); bb=np.array(bb);ww=np.array(ww)
    integ=np.sum((bb[1:]+bb[:-1])*np.diff(ss)[:,None]/2,axis=0)
    match=np.flatnonzero(ss==cert_row['s'][0])
    if len(match)!=1:raise ValueError('Original receiving station has no unique archived prefix row.')
    it=match[0]
    integrated=float(np.sum((a[1:it+1,1]+a[:it,1])*np.diff(ss[:it+1])/2))
    changes=np.flatnonzero(a[:-1,0]*a[1:,0]<0)
    path=out/(name+'-hypothetical-spherical-balance.npz')
    np.savez_compressed(path,s=ss,summary_W_minus_one_sDerivative_clock=a,modal_derivative=bb,modal_W=ww,
                        dominant_mode=np.argmax(abs(bb),axis=1)*2+2)
    return dict(data=dict(name=path.name,bytes=path.stat().st_size,sha256=digest(path)),
                signed_balance_first_and_last=a[[0,-1],0].tolist(), signed_balance_at_receiver=float(a[it,0]),
                first_to_receiver_integrated=integrated,
                actual_minus_trapezoid_change=float(a[it,0]-a[0,0]-integrated),
                sign_change_brackets=[[float(ss[i]),float(ss[i+1])] for i in changes],
                signed_extrema=[float(a[:,0].min()),float(a[:,0].max())],
                first_six_modal_integrals_over_attained_prefix=integ[:6].tolist(),
                peak_absolute_station_slope=float(abs(a[:,1]).max()),
                at_receiver_slope=float(a[it,1]),
                scope="Frozen saved field. These radial derivatives are not derivatives with respect to a changed clock.")


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    if digest(src/'summary.json')!=cfg['parent_summary_sha256']:raise ValueError('Wrong parent summary')
    parent=json.loads((src/'summary.json').read_bytes())
    ctx.prec=cfg['precision_bits']
    start=time.perf_counter_ns()
    rep=dict(status='partial',old_GC_steps=0,cap_solves=0,new_reads=[],precision_bits=ctx.prec,
             scope="Exact dyadic P,v and exact even/odd trigonometric A,B from each saved grid. The resulting physical traces are 1/A and B/A. No verified error to a continuous Cauchy solution is assumed.")
    def save():
        rep['elapsed_ns']=time.perf_counter_ns()-start
        (out/'summary.tmp').write_text(json.dumps(rep,allow_nan=False,indent=2)+'\n')
        (out/'summary.tmp').replace(out/'summary.json')
    save()
    for i,lev in enumerate(parent['levels']):
        for j,case in enumerate(lev['cases']):
            rim=read(src,case['registered_spherical_rim'])
            prefix=read(src,case['outer'])
            y=rim['fields_A_B_X_Tsouth_e_N'][0]
            n=len(y); u=np.arange(n)*(2*np.pi/n)
            if np.max(np.abs(rim['u']-u))>2e-14:raise ValueError('Unexpected material labels')
            z=y[:,:2]; pair=.5*(z+np.roll(z,n//2,axis=0))
            reflected=pair[(-np.arange(n))%n]*np.array([1.,-1.])
            sym=.5*(pair+reflected)
            args=[float(rim[k][0]) for k in ('p','slope_south','K')]
            rr=dict(level=lev['level'],length=case['length'],parent_rim=case['registered_spherical_rim'],
                    max_nodal_symmetry_projection=np.max(abs(z-sym),axis=0).tolist(),
                    p_v_K=args,certified=rigorous(y,*args,cfg))
            rep['new_reads'].append(rr);save()
            rr['prefix']=do_curve(out,prefix,case,rim,cfg,f'level-{i}-case-{j}')
            save()
            print('SPHERICAL_END_BALANCE',json.dumps(rr,allow_nan=False),flush=True)
    rep['status']='complete'
    save()
    print('ACTUAL_SPHERICAL_END_BALANCES',json.dumps(rep,allow_nan=False),flush=True)


if __name__=='__main__':
    main()
