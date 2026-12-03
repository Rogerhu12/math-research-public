"""Increase the Fourier order of a free shell while retaining every meridian patch and registered material field."""
from copy import copy

import numpy as np
from scipy.special import gammaln, lpmv

import amplitude_local_meridian_basis_4f20805d as mer
from amplitude_radial_equilibrium_4f20805d import digest
from free_shell_4f20805d import FreeShell
from q151_ritz import Basis, HALF, L, ORD, R


require = mer.require


def material_rows(shell):
    u = shell.grid.u
    er = np.column_stack((np.cos(u), np.sin(u), np.zeros_like(u)))
    rows = []
    for trig in (np.cos, np.sin):
        f = np.zeros_like(shell.grid.y0[0])
        f[shell.rings] = er*(2*trig(2*u)/(len(u)*len(shell.rings)))[:,None]
        rows.append(shell.position_adjoint(f))
    return np.asarray(rows)


def build(old, M=7):
    """Return a distinct angularly enriched hierarchy. parent always denotes the meridian parent."""
    require(isinstance(M, int) and M>old.M>=2, 'Expected a higher angular order with regular pole jets')
    levels = []
    base = old
    while isinstance(base, mer.LocalShell):
        levels.append(base)
        base = base.parent
    require(type(base) is FreeShell and base.s.held=='free' and
            all(np.all(v==float(i==0)) for i,v in enumerate(base.s.mask)),
            'This helper preserves a free material chart with the standard snapshot family')
    parent = None
    records = []
    for original in [base, *reversed(levels)]:
        require(original.grid is old.grid and original.M==old.M and original.K==old.K and
                original.enrichment_coeff is old.enrichment_coeff and np.all(original.s.xrest==0),
                'The source hierarchy changes material, free reference or angular dictionary')
        target = copy(original)
        target.M = M
        target.s = copy(original.s)
        target.s.M = M
        if parent is None:
            target.basis = Basis(original.grid, original.s.mask, original.K, M)
            target.basis.extra = list(original.basis.extra)
        else:
            target.parent = parent
            target.basis = mer.augmented_basis(parent.basis, target.grid, original.local_functions)
        target.size = target.basis.size+len(target.basis.extra)
        target.s.basis, target.s.size = target.basis, target.size+2
        target.s.xrest = np.zeros(target.s.size)
        target.s._last = target._reference = None
        target.gauge = target.pose_rows(target.registration_weights, target.grid.yr[0])
        target.observables = material_rows(target)
        ids = np.arange(target.basis.size).reshape(target.basis.shape)
        extra = np.arange(target.basis.size,target.size)
        modes = original.basis.shape[0]
        retained = np.r_[ids[:modes,:,:].ravel(),extra]
        target.angular_parent_indices = retained
        if parent is not None:
            target.parent_indices = np.r_[ids[:,:parent.basis.shape[1],:].ravel(),extra]
            require(len(target.parent_indices)==parent.size, 'Invalid same-order meridian-parent map')
        require(len(retained)==original.size and target.basis.shape==(2*M+1,original.basis.shape[1],3) and
                np.array_equal(original.basis.m,target.basis.m[:modes]) and
                all(np.array_equal(a,b[:,:modes,:]) for a,b in zip(original.basis.B,target.basis.B,strict=True)) and
                all(np.array_equal(a,b[:,:modes]) for a,b in zip(original.basis.H,target.basis.H,strict=True)) and
                all(a is b for a,b in zip(original.basis.extra,target.basis.extra,strict=True)) and
                np.allclose(target.gauge[:,retained],original.gauge,atol=2e-13,rtol=2e-12) and
                np.allclose(target.observables[:,retained],original.observables,atol=2e-13,rtol=2e-12),
                'A retained registered field, meridian coordinate, harmonic, gauge or two-ring control changed')
        records.append(dict(old_size=original.size,new_size=target.size,
            meridian_columns=target.basis.shape[1],retained_coordinate_sha256=digest(retained)))
        parent = target
    return target, dict(old_M=old.M,new_M=M,K=old.K,old_size=old.size,new_size=target.size,
        new_cartesian_coordinates=target.size-old.size,unchanged_extra_fields=len(target.basis.extra),
        material_rings=target.grid.q[target.rings].tolist(),levels=records,
        new_natural_metric_rank_checked=False)


def chart_witnesses(model):
    edges = np.unique(abs(np.asarray(getattr(model,'local_edges',[]),dtype=float)))
    mid = (edges[:-1]+edges[1:])/2
    q = np.unique(np.r_[0.,model.grid.q[model.rings],edges,mid,L*np.array([.0033,.089,.477,.812,.983])])
    # Independent angular positions include phases between native nodes. Native all-angle
    # comparisons are done separately. Keep each sampled chart small for snapshot FFT memory.
    u = (np.arange(19)+.317)*2*np.pi/19
    for side in (1,-1):
        for label,axis in [('shoulder',q),('cap',R*np.array([.0013,.037,.36,.71,.984]))]:
            for first in range(0,len(axis),12):
                yield label,axis[first:first+12],u,side


def embed(old,target,x,degree):
    """Check the actual signed parent, both affine controls, gauge and Cartesian primal/adjoint maps."""
    indices = target.angular_parent_indices
    require(target.basis.shape[1]==old.basis.shape[1] and x.shape==(old.size,) and
            np.isfinite(x).all() and indices.size==old.size, 'Wrong source for angular transfer')
    y = np.zeros(target.size)
    y[indices] = x
    require(np.array_equal(y[indices],x) and np.count_nonzero(np.delete(y,indices))==0,
            'Angular transfer changed an existing or a new coordinate')
    err,scale = np.zeros(6),np.ones(6)
    def compare(a,b):
        err[:] = np.maximum(err,np.max(abs(a-b),axis=(1,2,3)))
        scale[:] = np.maximum(scale,np.max(abs(a),axis=(1,2,3)))
    compare(old.jets(x),target.jets(y))
    rng = np.random.default_rng(82051)
    adj = 0.
    sampled = 0
    for chart,q,u,side in chart_witnesses(target):
        v,w = old.sample(chart,q,u,side),target.sample(chart,q,u,side)
        compare(v.jets(x),w.jets(y))
        trial = rng.normal(size=target.size)
        z = w.basis.apply(trial)
        f = rng.normal(size=z.shape)
        left,right = float(f.ravel()@z.ravel()),float(w.jet_adjoint(f)@trial)
        adj = max(adj,abs(left-right)/max(1.,abs(left),abs(right)))
        sampled += len(q)*len(u)
    offset,A = old.projected_equator(np.deg2rad(degree))
    new_offset,B = target.projected_equator(np.deg2rad(degree))
    delta = float(np.max(abs((offset+A@x)-(new_offset+B@y))))
    pose = float(np.max(abs(old.gauge@x-target.gauge@y)))
    require(max(err/scale)<=1e-9 and adj<=1e-8 and delta<=1e-9 and pose<=1e-8,
            'Physical six-jet, affine or adjoint angular transfer failed')
    return y,dict(old_x_sha256=digest(x),embedded_x_sha256=digest(y),retained_indices_sha256=digest(indices),
        new_zero_coordinates=target.size-old.size,independent_points=sampled,native_six_jets_also_checked=True,
        six_jet_relative=(err/scale).tolist(),six_jet_absolute=err.tolist(),adjoint_relative=adj,
        control_change_mm=delta,body_gauge_change=pose,registered_C_S_mm=(new_offset+B@y).tolist())


def spherical_jet(g,m,K):
    """Normalized associated Legendre values and independent derivatives in physical q."""
    ell = np.arange(m,m+K)[None,:]
    t = np.asarray(g.polar)[:,None]
    sn,cs = np.sin(t),np.cos(t)
    norm = np.exp(.5*(np.log((2*ell+1)/(4*np.pi))+gammaln(ell-m+1)-gammaln(ell+m+1)))
    f = norm*lpmv(m,ell,cs)
    more = norm*lpmv(m+1,ell,cs)
    # P_l^(m+1) is identically zero for l=m; setting this explicitly supports
    # SciPy versions that return NaN outside the triangular degree/order domain.
    more[:,0] = 0.
    interior = abs(sn[:,0])>1e-13
    fp,fpp = np.zeros_like(f),np.zeros_like(f)
    st,ct = sn[interior],cs[interior]
    fp[interior] = m*(ct/st)*f[interior]+more[interior]
    fpp[interior] = -(ct/st)*fp[interior]-(ell*(ell+1)-(m/st)**2)*f[interior]
    # All new orders are >=3. Their value and both angle derivatives vanish at either pole.
    f[~interior] = 0.
    return np.stack((f,fp*g.polq[:,None],
        fpp*g.polq[:,None]**2+fp*g.polqq[:,None]))


def spline_jets(g,functions):
    """Truncated-power divided differences, evaluated from the nearer end of each compact support."""
    s = np.asarray(g.side*(HALF-g.d),dtype=np.longdouble)
    sq,sqq = -g.side*g.dq,-g.side*g.dqq
    result = np.zeros((3,len(s),len(functions)))
    for i,fun in enumerate(functions):
        t = np.asarray(fun.t[fun.k:-fun.k],dtype=np.longdouble)
        require(fun.k==3 and len(t)==5 and np.all(np.diff(t)>0),'Expected distinct cubic material knots')
        keep = (s>t[0])&(s<t[-1])
        if not np.any(keep):
            continue
        v = s[keep]
        near_left = v <= (t[0]+t[-1])/2
        vals = np.zeros((3,len(v)),dtype=np.longdouble)
        for j,node in enumerate(t):
            w = (t[-1]-t[0])/np.prod(node-np.delete(t,j))
            r = np.maximum(np.where(near_left,v-node,node-v),0.)
            vals[0] += w*r**3
            vals[1] += w*np.where(near_left,3.,-3.)*r**2
            vals[2] += w*6*r
        result[:,keep,i] = np.asarray([vals[0],vals[1]*sq[keep],vals[2]*sq[keep]**2+vals[1]*sqq[keep]],float)
    return result


def audit_new_jets(target,old_M=5):
    """Independently check each new sine/cosine and every original and local meridian factor."""
    require(2<=old_M<target.M,'New harmonics must have regular second-order pole limits')
    layers = []
    base = target
    while isinstance(base,mer.LocalShell):
        layers.append(base.local_functions)
        base = base.parent
    functions = [f for layer in reversed(layers) for f in layer]
    require(target.basis.shape[1]==target.K+len(functions), 'Missing a meridian layer')
    first = 2*old_M+1
    count = target.basis.shape[0]-first
    width = target.basis.shape[1]
    difference = np.zeros((6,count,width))
    norms = np.zeros_like(difference)
    sites = 0
    def verify(basis,g):
        nonlocal sites
        sites += len(g.q)*len(g.u)
        compact = spline_jets(g,functions)
        for m in range(old_M+1,target.M+1):
            radial = np.concatenate((spherical_jet(g,m,target.K),compact),axis=2)
            a = m*np.asarray(g.u)
            waves = ((np.cos(a),-m*np.sin(a),-m*m*np.cos(a)),
                     (np.sin(a),m*np.cos(a),-m*m*np.sin(a)))
            for parity,derivatives in enumerate(waves):
                column = 2*m-1+parity
                j = column-first
                for k,(dr,du) in enumerate(ORD):
                    actual = basis.B[dr][:,column,:]
                    want = radial[dr]
                    mode = basis.H[du][:,column]
                    ref = derivatives[du]
                    # This upper bound controls the error of the product at every q,u.
                    d = np.max(abs(actual-want),axis=0)*np.max(abs(mode))
                    d += np.max(abs(want),axis=0)*np.max(abs(mode-ref))
                    mag = np.max(abs(want),axis=0)*np.max(abs(ref))
                    difference[k,j] = np.maximum(difference[k,j],d)
                    norms[k,j] = np.maximum(norms[k,j],mag)
    verify(target.basis,target.grid)
    for chart,q,u,side in chart_witnesses(target):
        view=target.sample(chart,q,u,side)
        verify(view.basis,view.grid)
    scaled=difference/np.maximum(1.,norms)
    require(np.isfinite(scaled).all() and np.max(scaled)<=1e-7,
            'Independent six-jet check failed on an added Fourier or meridian column')
    return dict(old_M=old_M,new_M=target.M,first_global_mode_row=first,
        worst_column_index_format='added-mode row starting at first_global_mode_row, then meridian column (zero-based)',
        scalar_columns=count*width,cartesian_coordinates=3*count*width,
        spherical_columns=count*target.K,local_columns=count*len(functions),
        source_native_and_independent_material_points=sites,
        maximum_relative_bound_by_jet=scaled.max(axis=(1,2)).tolist(),
        maximum_absolute_bound_by_jet=difference.max(axis=(1,2)).tolist(),
        worst_column_by_jet=[list(map(int,np.unravel_index(np.argmax(z),z.shape))) for z in scaled],
        method='Normalized associated Legendre functions and polar ODE, independent truncated powers, explicit azimuthal sine/cosine derivatives on every Cartesian column.',
        tolerance=1e-7,passed=True)
