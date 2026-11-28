"""Periodic physical controls and independent physical meshes of the R775 annulus."""
import numpy as np

import r775_true_annulus_data as native


H = native.HC
F = native.FREE
FORCED = native.old.early.FORCED_END


def bump(z):
    live = (z > 0.) & (z < 1.)
    u = np.where(live, z, 0.)
    v = u*(1.-u)
    return 64*v**3, 192*v*v*(1.-2*u), (384*v*(1.-2*u)**2-384*v*v)*live


def product(a, b):
    return (a[0]*b[0], a[1]*b[0]+a[0]*b[1],
            a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])


def radial_tags(degree):
    basic = [('log', H, .002), ('log', H, F), ('log', .00012, .108),
             ('ell', .040, .240), ('ell', .060, .480), ('ell', .185, .625),
             ('ell', .395, .748), ('ell', .558, F), ('ell', H, F)]
    return basic + ([('ell', .050069, .142), ('ell', .096, .304), ('ell', .275, .526),
                      ('ell', .470, .652), ('ell', .630, .733), ('ell', .699, F)] if degree == 5 else [])


def angular_tags(degree, half):
    basic = [('fourier', n, trig) for n, trig in ((0, 'cos'), (1, 'cos'), (1, 'sin'),
                                                   (2, 'cos'), (2, 'sin'))]
    basic += [('arc', 1.+sg*(c+.05), .095) for sg in (-1., 1.) for c in (.206, .847)]
    basic += [('arc', 2.+(half-2.)*f, (half-2.)*.32) for f in (.28, .50, .72)]
    if degree == 5:
        basic += [('fourier', n, t) for n in (3, 4) for t in ('cos', 'sin')]
        basic += [('arc', 1.+sg*(c+edge), w)
                  for sg in (-1., 1.) for c in (.206, .847)
                  for edge in (.00015, .09985) for w in (.002, .034)]
        basic += [('arc', 2.+(half-2.)*f, (half-2.)*.16) for f in (.115, .385, .615, .885)]
    return basic


def scalar_tags(degree, half):
    if degree not in (3, 5):
        raise ValueError('unsupported R775 refinement')
    oldr, olda = radial_tags(3), angular_tags(3, half)
    base = [(r, a) for r in oldr for a in olda]
    if degree == 3:
        return base
    return base+[(r, a) for r in radial_tags(5) for a in angular_tags(5, half)
                 if r not in oldr or a not in olda]


def controls_count(degree):
    return 2*len(scalar_tags(degree, 2.63))


def radial(ell, tag):
    kind, lo, hi = tag
    if kind == 'log':
        den = np.log((hi+H)/(lo+H))
        z = np.log((ell+H)/(lo+H))/den
        d = 1./((ell+H)*den)
        dd = -d/(ell+H)
    else:
        z = (ell-lo)/(hi-lo)
        d = 1./(hi-lo)
        dd = 0.
    v, vz, vzz = bump(z)
    return v, vz*d, vzz*d*d+vz*dd


def angular(s, half, tag):
    kind, n, t = tag
    if kind == 'fourier':
        rate = 2.*np.pi*n/half
        v = np.cos(rate*s) if t == 'cos' else np.sin(rate*s)
        d = -np.sin(rate*s) if t == 'cos' else np.cos(rate*s)
        return v, rate*d, -rate*rate*v
    # A wrapped interval avoids any discontinuity at the half-period seam.
    pos = np.mod(s-n+half/2., half)-half/2.
    v, d, dd = bump((pos+t)/(2*t))
    return v, d/(2*t), dd/(4*t*t)


def separable(grid, degree):
    ell, sigma = grid['ell'], grid['sigma']
    half = grid['perimeter']/2
    labels = scalar_tags(degree, half)
    r = {t:radial(ell,t) for t in radial_tags(degree)}
    a = {t:angular(sigma,half,t) for t in angular_tags(degree,half)}
    # Displacements vanish to two jets on both real open radial boundaries.
    # At the forced sleeve the explicitly zero x field is also fixed pointwise.
    g, gl, gll = native.scaled_step(ell, FORCED, FORCED+.035)
    w, ws, wss = (grid[name][None, :] for name in ('sleeve_weight','sleeve_weight_s','sleeve_weight_ss'))
    mask = w+(1.-w)*g[:, None]
    masks = (mask, (1-w)*gl[:,None], (1-g[:,None])*ws, (1-w)*gll[:,None],
             -gl[:,None]*ws, (1-g[:,None])*wss)
    return labels, r, a, masks


def scalar_bundle(grid, degree, q, second=True):
    """True field and five partials. Either a scalar q or simultaneous variation columns."""
    labels, rs, ans, m = separable(grid, degree)
    q = np.asarray(q)
    packed = q.ndim == 2
    if not packed:
        q = q[:,None]
    raw = [np.zeros((len(grid['ell']),len(grid['sigma']),q.shape[1]),dtype=q.dtype)
           for _ in range(6 if second else 3)]
    byrad = {}
    for i, (r, a) in enumerate(labels):
        if np.any(q[i] != 0):
            byrad.setdefault(r,[]).append((a,q[i]))
    for tag, entries in byrad.items():
        ar = []
        for der in range(3 if second else 2):
            ar.append(sum(ans[a][der][:,None]*co for a,co in entries))
        for i, (ld,sd) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))[:len(raw)]):
            raw[i] += rs[tag][ld][:,None,None]*ar[sd][None,:,:]
    def mul(i,j):
        return m[i][...,None]*raw[j]
    out = [mul(0,0),mul(0,1)+mul(1,0),mul(0,2)+mul(2,0)]
    if second:
        out += [mul(0,3)+2*mul(1,1)+mul(3,0),mul(0,4)+mul(1,2)+mul(2,1)+mul(4,0),
                mul(0,5)+2*mul(2,2)+mul(5,0)]
    return out if packed else [v[...,0] for v in out]


def actual_cuts(build, degree):
    half = build.ring.length/2.
    ell = [0., H, 2*H,3*H,4*H,.000002,.00002,.0002,.002,.014,.032,.035,.045,.052,.598,
           FORCED,FORCED+.035,native.FREE,native.ANCHOR]
    ell.extend(build.integration_ell_breaks)
    for tag in radial_tags(degree):
        ell.extend(tag[1:])
    angle = [0.,2.,half]
    v = {0.,1.}
    for c,w in ((.205,.102),(.206,.100),(.846,.102),(.847,.100)):
        v.update(c+w*t for t in (0.,.0005,.001,.0015,.5,.9985,.999,.9995,1.))
    for c in (.206,.847):
        v.update((c-.0005,c-.0003,c+.1003,c+.1005))
    angle.extend(1.+sg*p for p in v for sg in (-1.,1.))
    angle.extend(2.+(half-2.)*z for z in (.0005,.0015,.01,.25,.5,.75,.99,.9985,.9995))
    for a in angular_tags(degree,half):
        if a[0]=='arc':
            angle.extend(np.mod(a[1]+a[2]*np.array([-1.,0.,1.]),half))
    return (np.unique([t for t in ell if 0.<=t<=native.ANCHOR]),
            np.unique([t for t in angle if 0.<=t<=half]))


def split_grid(cuts, width, shift):
    result=[cuts]
    for l,r in zip(cuts,cuts[1:]):
        n=max(1,int(np.ceil((r-l)/width)))
        if shift is None:
            if n>1:
                result.append(l+(r-l)*np.arange(1,n)/n)
        else:
            result.append(l+(r-l)*(np.arange(n)+shift)/n)
    allx=np.sort(np.concatenate(result))
    # Do not identify distinct angular shoulders or the 1e-8 physical collar.
    # Algebraically identical source cuts can differ by a few roundoff units.
    keep=np.r_[True,np.diff(allx)>32*np.finfo(float).eps*np.maximum(1.,abs(allx[1:]))]
    return np.r_[allx[keep][:-1],cuts[-1]]


def meshes(build, degree, level, purpose):
    r,s=actual_cuts(build,degree)
    half=build.ring.length/2.
    if purpose=='representative':
        nr=split_grid(r,.022/level,None)
        ns=split_grid(s,.030/level,None)
    else:
        off={'train':.5,'validation':.319,'qualification':.173}[purpose]
        nr=split_grid(r,.035/level,off)
        ns=split_grid(s,.043/level,off)
    # Nominate original material endpoints in any roundoff-equivalent group.
    for key in (0., H, 2*H, 3*H, 4*H, FORCED, native.FREE, native.ANCHOR):
        nr[abs(nr-key)<32*np.finfo(float).eps]=key
    ns[abs(ns-half)<32*np.finfo(float).eps]=half
    return np.unique(nr),np.unique(ns)
