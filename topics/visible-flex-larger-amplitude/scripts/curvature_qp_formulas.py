"""Exact shared QP formulas, with dependencies bound at the original call."""


def point_key(np, point):
    return (int(point[0]), min(1.,max(0.,round(float(point[1]),12))),
            min(float(np.pi/2),max(0.,round(float(point[2]),12))))


def arbitraryfield_init(load, self, dense_source, observed, data):
    dense = load(dense_source)
    self.weights = observed.hermite_weights
    self.o = dense.ClosedGram(data['mesh'], data['a_stages'],
        float(data['radius']), data['fixed_core_first3'],
        M=(data['qjets'].shape[-1]-2)//3, N=2, width=float(data['width']))
    self.o.N = 1


def arbitraryfield_fields(np, self, point):
    cell, u, phi = int(point[0]), float(point[1]), float(point[2])
    o = self.o
    if not (0 <= cell < o.J-1 and 0 <= u <= 1 and 0 <= phi <= np.pi/2):
        raise ValueError('Arbitrary witness outside the actual cell/quarter domain')
    h = o.mesh[cell+1]-o.mesh[cell]
    s = o.mesh[cell]+h*u
    y, v, acc = self.weights(h, u)@self.jets[cell:cell+2].reshape(6, o.n)
    o.cos = np.r_[1., np.cos(phi*o.freq)][None]
    o.sin = np.sin(phi*o.freq)[None]
    rho = 1.+o.cos[:, 1:]@(o.qfreq*self.core)
    rho_phi = -o.sin@(o.freq*o.qfreq*self.core)
    delta = o.sin@((o.qfreq/o.freq)*self.core)
    er = np.array([[np.cos(delta[0]), np.sin(delta[0]), 0.]])
    et = np.array([[-np.sin(delta[0]), np.cos(delta[0]), 0.]])
    chi, cp, cpp, f, fp, fpp = o._lift_scalar(float(s))
    F = o.synth(y)+f*er
    Fs = o.synth(v)+fp*er
    Fss = o.synth(acc)+fpp*er
    F[:, 2] += chi*self.height
    Fs[:, 2] += cp*self.height
    Fss[:, 2] += cpp*self.height
    Fphi = o.angular(y)+f*rho[:, None]*et
    Fsphi = o.angular(v)+fp*rho[:, None]*et
    Fphiphi = o.angular(y, order=2)+f*(rho_phi[:, None]*et-rho[:, None]**2*er)
    return {name:value[0] for name,value in dict(F=F, Fs=Fs,
        Fphi=Fphi, Fss=Fss, Fsphi=Fsphi, Fphiphi=Fphiphi).items()}


def arbitraryfield_read(np, self, point):
    z = self.fields(point)
    V, d = z['Fs'], z['Fphi']
    cross = np.cross(V, d)
    area = float(np.linalg.norm(cross))
    if not np.isfinite(area) or area <= 0:
        return dict(point=list(point), complete=False, area=area,
                    maximum_absolute_principal_curvature=float('inf'),
                    diameter_point_lower=float('inf'))
    n = cross/area
    E, F, G = V@V, V@d, d@d
    e, f, g = n@z['Fss'], n@z['Fsphi'], n@z['Fphiphi']
    trace = (e*G+g*E-2*f*F)/(area*area)
    gauss = (e*g-f*f)/(area*area)
    gap = np.sqrt(max(0., trace*trace-4*gauss))
    kappas = np.array([(trace-gap)/2, (trace+gap)/2])
    cell, u, phi = int(point[0]), float(point[1]), float(point[2])
    return dict(point=[cell,u,phi], complete=bool(np.isfinite(kappas).all()),
        s=float(self.o.mesh[cell]+np.diff(self.o.mesh)[cell]*u),
        principal_curvatures=kappas.tolist(),
        maximum_absolute_principal_curvature=float(np.max(np.abs(kappas))),
        diameter_point_lower=float(2*np.linalg.norm(z['F'])), area=area)


def arbitrarycoarsegeometry_row(np, self, point, cotangent):
    b, field = self.b, self.field
    cell, u, phi = int(point[0]), float(point[1]), float(point[2])
    o = field.o
    hcell = o.mesh[cell+1]-o.mesh[cell]
    radial = field.weights(hcell, u)@b.node_jets[:, cell:cell+2, :].reshape(b.nb,6).T
    radial[:, b.height_radial] += np.asarray(
        o._lift_scalar(float(o.mesh[cell]+hcell*u))[:3])
    h, dh, d2h = (np.zeros((b.nc,3)) for _ in range(3))
    for j, (kind, m, _) in enumerate(b.channels):
        nu = 2*m
        co, si = np.cos(nu*phi), np.sin(nu*phi)
        if kind == 'R':
            h[j] = (co, 0, 0)
            dh[j] = (-nu*si, co, 0)
            d2h[j] = (-(nu*nu+1)*co, -2*nu*si, 0)
        elif kind == 'T':
            h[j] = (0, si, 0)
            dh[j] = (-si, nu*co, 0)
            d2h[j] = (-2*nu*co, -(nu*nu+1)*si, 0)
        else:
            h[j] = (0, 0, co)
            dh[j] = (0, 0, -nu*si)
            d2h[j] = (0, 0, -nu*nu*co)
    ri, cj = b.pairs.T
    aa = h@cotangent['Fss']
    uu = h@cotangent['Fs']+dh@cotangent['Fsphi']
    yy = h@cotangent['F']+dh@cotangent['Fphi']+d2h@cotangent['Fphiphi']
    return radial[2,ri]*aa[cj]+radial[1,ri]*uu[cj]+radial[0,ri]*yy[cj]


def localmemory_put(point_key, self, which, point):
    target = getattr(self, which)
    capacity = getattr(self, which+'_capacity')
    key = point_key(point)
    # Replace only a very nearby witness of the same basin. Both branches
    # are still evaluated afresh; no curvature values are remembered.
    for old in list(target):
        if old[0] == key[0] and abs(old[1]-key[1]) < .002 and abs(old[2]-key[2]) < .002:
            del target[old]
    target[key] = None
    while len(target) > capacity:
        target.popitem(last=False)


def localmemory_observe(self, report):
    for item in reversed(report.get('curvature_witnesses', [])):
        self.put('curvature', item['point'])
    for item in reversed(report.get('radius_witnesses', [])):
        self.put('radius', item['point'])


def general_direction(cho_factor, cho_solve, minimize, np, normal, gradient, Q, bounds, damping, repair_iterations):
    """Approximate convex QP then general A-orthogonal halfspace repair.

    Unlike contraction to zero, this repair never assumes b >= 0.
    Every repair projection is z <- z - A^-1 r_i * violation/(r_i A^-1 r_i).
    A successful numerical repair is checked in the original unscaled rows.
    The nonlinear acceptance is independent and stricter.
    """
    scale = np.sqrt(np.maximum(np.diag(normal),np.max(np.diag(normal))*1.e-28))
    C = normal/scale[:,None]/scale[None,:]+damping*np.eye(len(scale))
    factor = cho_factor(C,lower=True,check_finite=False)
    z0 = cho_solve(factor,-gradient/scale,check_finite=False)
    rawrows = Q/scale[None,:]
    rownorm = np.linalg.norm(rawrows,axis=1)
    if np.any((rownorm <= 1.e-30)&(bounds < -1.e-12)):
        return None,dict(feasible=False,reason='infeasible_constant_row',damping=damping)
    keep = rownorm > 1.e-30
    rows, rhs = rawrows[keep]/rownorm[keep,None], bounds[keep]/rownorm[keep]
    inverse_rows = cho_solve(factor,rows.T,check_finite=False)
    G = rows@inverse_rows
    G = (G+G.T)/2
    d = rhs-rows@z0
    def objective(lam):
        v=G@lam
        return float(.5*lam@v+d@lam),v+d
    result=minimize(objective,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',
        bounds=[(0.,None)]*len(rhs),
        options=dict(maxiter=1800,ftol=1.e-14,gtol=1.e-10,maxls=50))
    lam=result.x.copy()
    z=z0-inverse_rows@lam
    violation=rows@z-rhs
    before=float(np.max(violation)) if len(rhs) else 0.
    # An explicit tiny inward margin allows a final unscaled check.
    margin=2.e-10
    repairs=0
    for repairs in range(repair_iterations):
        i=int(np.argmax(violation))
        if violation[i] <= -margin:
            break
        if not np.isfinite(G[i,i]) or G[i,i] <= 0:
            break
        delta=(violation[i]+2*margin)/G[i,i]
        lam[i]+=delta
        violation-=delta*G[:,i]
    z=z0-inverse_rows@lam
    direction=z/scale
    true_violation=float(np.max(Q@direction-bounds))
    feasible=bool(np.isfinite(direction).all() and true_violation <= 2.e-8)
    return direction,dict(feasible=feasible,dual_success=bool(result.success),
        dual_message=str(result.message),dual_iterations=int(result.nit),
        constraints=len(bounds),negative_bounds=int(np.sum(bounds<0)),
        nonzero_dual=int(np.sum(lam>1.e-9)),
        scaled_max_violation_before_repair=before,projection_repairs=repairs,
        maximum_primal_violation=true_violation,
        original_gradient_dot_direction=float(gradient@direction),
        step_norm=float(np.linalg.norm(direction)),damping=damping,
        repair='A-orthogonal halfspace projections; no feasible-zero assumption')


def arbitrary_probe(np, base, field, geometry, basis, x, point):
    field.set_state(x)
    z=field.fields(point)
    branch=int(np.argmax(np.abs([base.analytic_kappa(z,k) for k in (0,1)])))
    k,cot,meta=base.curvature_cotangent(z,branch)
    if meta['principal_gap'] <= 1.e-8:
        raise ValueError('Arbitrary-point probe needs a simple branch')
    rng=np.random.default_rng(20261120)
    coefficients=rng.normal(size=basis.dimension)
    free=basis.free_direction(coefficients)
    predicted=geometry.row(point,cot)@coefficients
    step=1.e-25
    field.set_state(x.astype(complex)+1j*step*free)
    zc=field.fields(point)
    cs=base.analytic_kappa(zc,branch).imag/step
    kerr=abs(cs-predicted)/max(1.,abs(cs),abs(predicted))
    cotD={name:np.zeros(3) for name in z}
    cotD['F']=2*z['F']/np.linalg.norm(z['F'])
    predD=geometry.row(point,cotD)@coefficients
    csD=(2*np.sqrt(zc['F']@zc['F'])).imag/step
    derr=abs(csD-predD)/max(1.,abs(csD),abs(predD))
    field.set_state(x)
    value=dict(point=list(point),branch=branch,kappa=float(k),
        complex_step=step,coarse_kappa_relative_error=float(kerr),
        coarse_diameter_relative_error=float(derr),**meta)
    if max(kerr,derr)>2.e-9:
        raise ValueError('Arbitrary geometry derivative mismatch: '+repr(value))
    return value


def update_damping(damping, accepted, alpha, ratio):
    if not accepted:
        return damping*10,'rejected_x10'
    if alpha < .25:
        return damping*4,'small_accepted_step_x4'
    if ratio is None or ratio < .25:
        return damping*4,'poor_model_ratio_x4'
    if alpha == 1. and ratio > .75:
        return max(damping/2,1.e-8),'good_full_step_half'
    return damping,'intermediate_step_hold'


def all_constraints(np, point_key, stage_point, base, grid_geometry, local_geometry, o, x, cpoints, rpoints, local_memory, reach_ratio, linear_safety):
    b, field = local_geometry.b, local_geometry.field
    p = o.prepare(x)
    field.set_state(x)
    curves, diameters = [], []
    grid_c = set()
    for stage, angle, branch in cpoints:
        z = base.single_fields(o,p,stage,angle)
        k, cot, meta = base.curvature_cotangent(z,branch)
        curves.append((k,grid_geometry.row(stage,angle,cot),dict(kind='grid',stage=stage,angle=angle,branch=branch),meta))
        grid_c.add((point_key(stage_point(o,stage,angle)),branch))
    for point in dict.fromkeys(list(local_memory.protected)+list(local_memory.curvature)):
        z = field.fields(point)
        for branch in (0,1):
            if (point_key(point),branch) in grid_c:
                continue
            k,cot,meta = base.curvature_cotangent(z,branch)
            curves.append((k,local_geometry.row(point,cot),dict(kind='arbitrary',point=point,branch=branch),meta))
    grid_r = set()
    for stage,angle in rpoints:
        z = base.single_fields(o,p,stage,angle)
        radius = float(np.linalg.norm(z['F']))
        cot = {name:np.zeros(3) for name in z}
        cot['F'] = 2*z['F']/radius
        diameters.append((2*radius,grid_geometry.row(stage,angle,cot),dict(kind='grid',stage=stage,angle=angle)))
        grid_r.add(point_key(stage_point(o,stage,angle)))
    for point in local_memory.radius:
        if point_key(point) in grid_r:
            continue
        z = field.fields(point)
        radius = float(np.linalg.norm(z['F']))
        cot = {name:np.zeros(3) for name in z}
        cot['F'] = 2*z['F']/radius
        diameters.append((2*radius,local_geometry.row(point,cot),dict(kind='arbitrary',point=point)))
    diameters.append((2.,np.zeros(b.dimension),dict(kind='fixed_core')))
    height_row = np.zeros(b.dimension); height_row[-1]=2*np.sign(float(p.height))
    diameters.append((2*abs(float(p.height)),height_row,dict(kind='cap_height')))
    rows, bounds, metadata = [], [], []
    for k,dk,loc,meta in curves:
        for D,dD,dloc in diameters:
            rows.append(reach_ratio*(D*np.sign(k)*dk+abs(k)*dD))
            bounds.append(linear_safety-reach_ratio*D*abs(k))
            metadata.append(dict(curvature_point=loc,diameter_point=dloc,curvature=k,diameter_lower=D,**meta))
    return np.asarray(rows), np.asarray(bounds), metadata


def physical_norm(load, np, solve_triangular, operator, basis, args):
    norm_module=load(args.norm_source)
    coordinate_module=load(args.coordinate_source)
    scale_module=load(args.scale_source)
    height_module=load(args.height_source)
    scale=scale_module.make_scale(operator)
    nc0=operator.M-operator.K;na0=2*operator.M+1
    nai=(operator.J-2)*operator.n;ne=(operator.J-1)*operator.n
    at=nc0+na0+nai+ne
    scale[at:at+ne].reshape(operator.J-1,operator.n)[:]*=np.diff(operator.mesh)[:,None]
    scale[-1]=height_module.height_scale(operator.S)
    coordinates=coordinate_module.DoubleIntegrated(operator,scale=scale)
    height_map=height_module.PhysicalHeight(coordinates,basis)
    d,L,metadata=norm_module.coarse_norm(basis,coordinates,height_map)
    R=solve_triangular(L.T,np.eye(basis.dimension),lower=False,check_finite=False)/d[:,None]
    metadata.update(coordinate_map=height_map.metadata(),
        coefficient_space_whitener='p=R z; R^T G R=I',
        penalty_convention='mean-data normal plus mu^2 I in whitened coordinates',
        exact_bending_energy_claimed=False)
    return R,metadata


def localmemory_init(OrderedDict, self, curvature_capacity, radius_capacity):
    self.curvature_capacity, self.radius_capacity = curvature_capacity, radius_capacity
    self.curvature, self.radius = OrderedDict(), OrderedDict()
    self.protected = OrderedDict()
    self.fixed_curvature, self.fixed_radius = OrderedDict(), OrderedDict()


def localmemory_restore(Path, json, point_key, self, path):
    value = json.loads(Path(path).read_text())
    for key in ('curvature','radius'):
        for point in value.get('fixed_'+key+'_points', []):
            getattr(self,'fixed_'+key)[point_key(point)]=None
    for point in value.get('protected_curvature_points', []):
        self.protect(point)
    for key in ('curvature','radius'):
        for point in value.get(key+'_points', []):
            self.put(key, point)


def localmemory_state(self):
    return dict(schema='arbitrary-physical-witness-memory-v1',
        curvature_capacity=self.curvature_capacity, radius_capacity=self.radius_capacity,
        curvature_points=list(self.curvature), radius_points=list(self.radius),
        protected_curvature_points=list(self.protected),
        fixed_curvature_points=list(self.fixed_curvature),fixed_radius_points=list(self.fixed_radius),
        scope='Geometry-only locations; both current principal branches are always reread')


def scan_local(minimize, np, point_key, stage_point, field, o, x, grid, curvatures, radii, memory, refine, reach_ratio, pinned_curvature, pinned_radius):
    field.set_state(x)
    cpoints = list(memory.fixed_curvature)+list(memory.protected)+list(memory.curvature)+list(pinned_curvature)+[stage_point(o,*v[:2]) for v in curvatures[:12]]
    rpoints = list(memory.fixed_radius)+list(memory.radius)+list(pinned_radius)+[stage_point(o,*v) for v in radii[:2]]
    cpoints = list(dict.fromkeys(point_key(v) for v in cpoints))
    rpoints = list(dict.fromkeys(point_key(v) for v in rpoints))
    creads = [field.read(point) for point in cpoints]
    rreads = [field.read(point) for point in rpoints]
    evaluations = []
    if not all(v['complete'] for v in creads+rreads):
        return dict(complete=False, necessary_reach_product=float('inf'),
                    curvature_witnesses=creads, radius_witnesses=rreads)
    starts = sorted(creads, key=lambda v:v['maximum_absolute_principal_curvature'], reverse=True)
    selected = [list(p) for p in memory.protected] if refine > 0 else []
    if refine > 0 and len(selected) > refine:
        raise ValueError('local-refine must include every protected basin')
    for item in starts:
        if len(selected) >= refine:
            break
        p = item['point']
        if any(p[0] == q[0] and abs(p[1]-q[1]) < .10 and abs(p[2]-q[2]) < .10 for q in selected):
            continue
        selected.append(p)
        if len(selected) >= refine:
            break
    if refine <= 0:
        selected = []
    for point in selected:
        cell = point[0]
        objective = lambda uv: -field.read((cell,uv[0],uv[1]))['maximum_absolute_principal_curvature']
        result = minimize(objective, point[1:], method='Nelder-Mead',
            bounds=((0.,1.),(0.,np.pi/2)),
            options=dict(xatol=2.e-9, fatol=2.e-9, maxiter=180))
        final = field.read((cell,*result.x))
        creads.append(final)
        evaluations.append(dict(kind='curvature', start=point, final=final,
            success=bool(result.success), iterations=int(result.nit), evaluations=int(result.nfev)))
    if refine > 0 and rreads:
        seed = max(rreads, key=lambda v:v['diameter_point_lower'])['point']
        cell = seed[0]
        result = minimize(lambda uv:-field.read((cell,uv[0],uv[1]))['diameter_point_lower'],
            seed[1:], method='Nelder-Mead', bounds=((0.,1.),(0.,np.pi/2)),
            options=dict(xatol=2.e-9, fatol=2.e-9, maxiter=180))
        final = field.read((cell,*result.x))
        rreads.append(final)
        evaluations.append(dict(kind='diameter', start=seed, final=final,
            success=bool(result.success), iterations=int(result.nit), evaluations=int(result.nfev)))
    def selected_witnesses(reads, key, limit):
        selected = []
        for item in sorted(reads,key=lambda v:v[key],reverse=True):
            p = item['point']
            if any(p[0] == old['point'][0] and abs(p[1]-old['point'][1]) < .002
                   and abs(p[2]-old['point'][2]) < .002 for old in selected):
                continue
            selected.append(item)
            if len(selected) == limit:
                break
        return selected
    best_c = max(creads,key=lambda v:v['maximum_absolute_principal_curvature'])
    best_r = max(creads+rreads,key=lambda v:v['diameter_point_lower'])
    K = max(grid['maximum_absolute_principal_curvature'], best_c['maximum_absolute_principal_curvature'])
    D = max(grid['diameter_point_lower'], best_r['diameter_point_lower'])
    return dict(complete=all(v['complete'] for v in creads+rreads),
        maximum_absolute_principal_curvature=K, diameter_point_lower=D,
        necessary_reach_product=reach_ratio*K*D,
        best_arbitrary_curvature=best_c, best_arbitrary_diameter=best_r,
        curvature_witnesses=selected_witnesses(creads,'maximum_absolute_principal_curvature',min(6,memory.curvature_capacity)),
        radius_witnesses=selected_witnesses(creads+rreads,'diameter_point_lower',memory.radius_capacity),
        local_searches=evaluations, tested_fixed_points=len(cpoints)+len(rpoints),
        continuous_geometry_certified=False, local_optimizer_is_global_bound=False)


def spectral_stats(np, o, x, stage_weights, spectral, parameters):
    raw = o.raw_residual(x)
    value = spectral.statistics(raw,stage_weights,o.multiplicity,parameters)
    e,f,g = raw[...,0],raw[...,1],raw[...,2]
    costs = (e*e+2*f*f+g*g)@o.multiplicity
    norm = (np.abs(e+g)+np.sqrt((e-g)**2+4*f*f))/2
    value.update(weighted_sse=value['original_weighted_sse'],
        weighted_mean_sse=value['original_weighted_mean_sse'],
        all_raw_sse=float(np.sum(costs)),
        legacy_raw_sse=float(np.sum(costs[:o.legacy_P])),
        legacy_max_gram=float(np.max(norm[:o.legacy_P])),
        added_max_gram=float(np.max(norm[o.legacy_P:])),
        min_determinant=float(np.min((1+e)*(1+g)-f*f)))
    return value


def localmemory_observe_2(point_key, self, report):
    for item in reversed(report.get('curvature_witnesses', [])):
        self.fixed_curvature[point_key(item['point'])] = None
        self.put('curvature', item['point'])
    for item in reversed(report.get('radius_witnesses', [])):
        self.fixed_radius[point_key(item['point'])] = None
        self.put('radius', item['point'])


def general_direction_2(cho_factor, cho_solve, minimize, np, normal, gradient, Q, bounds, damping, norm_right, normalization, repair_iterations, relative_damping):
    """Approximate convex QP then general A-orthogonal halfspace repair.

    Unlike contraction to zero, this repair never assumes b >= 0.
    Every repair projection is z <- z - A^-1 r_i * violation/(r_i A^-1 r_i).
    A successful numerical repair is checked in the original unscaled rows.
    The nonlinear acceptance is independent and stricter.
    """
    R=norm_right
    data_normal=(R.T@normal@R)/normalization
    mean_eigenvalue=float(np.trace(data_normal))/len(gradient)
    if damping is None:
        if not np.isfinite(mean_eigenvalue) or mean_eigenvalue<=0 or relative_damping<=0:
            raise ValueError('Need positive finite data trace and relative damping')
        damping=float(np.sqrt(relative_damping*mean_eigenvalue))
    C=data_normal+damping*damping*np.eye(len(gradient))
    C=(C+C.T)/2
    factor=cho_factor(C,lower=True,check_finite=False)
    z0=cho_solve(factor,-(R.T@gradient)/normalization,check_finite=False)
    rawrows=Q@R
    rownorm = np.linalg.norm(rawrows,axis=1)
    if np.any((rownorm <= 1.e-30)&(bounds < -1.e-12)):
        return None,dict(feasible=False,reason='infeasible_constant_row',damping=damping)
    keep = rownorm > 1.e-30
    rows, rhs = rawrows[keep]/rownorm[keep,None], bounds[keep]/rownorm[keep]
    inverse_rows = cho_solve(factor,rows.T,check_finite=False)
    G = rows@inverse_rows
    G = (G+G.T)/2
    d = rhs-rows@z0
    def objective(lam):
        v=G@lam
        return float(.5*lam@v+d@lam),v+d
    result=minimize(objective,np.zeros(len(rhs)),jac=True,method='L-BFGS-B',
        bounds=[(0.,None)]*len(rhs),
        options=dict(maxiter=1800,ftol=1.e-14,gtol=1.e-10,maxls=50))
    lam=result.x.copy()
    z=z0-inverse_rows@lam
    violation=rows@z-rhs
    before=float(np.max(violation)) if len(rhs) else 0.
    # An explicit tiny inward margin allows a final unscaled check.
    margin=2.e-10
    repairs=0
    for repairs in range(repair_iterations):
        i=int(np.argmax(violation))
        if violation[i] <= -margin:
            break
        if not np.isfinite(G[i,i]) or G[i,i] <= 0:
            break
        delta=(violation[i]+2*margin)/G[i,i]
        lam[i]+=delta
        violation-=delta*G[:,i]
    z=z0-inverse_rows@lam
    direction=R@z
    true_violation=float(np.max(Q@direction-bounds))
    feasible=bool(np.isfinite(direction).all() and true_violation <= 2.e-8)
    return direction,dict(feasible=feasible,dual_success=bool(result.success),
        dual_message=str(result.message),dual_iterations=int(result.nit),
        constraints=len(bounds),negative_bounds=int(np.sum(bounds<0)),
        nonzero_dual=int(np.sum(lam>1.e-9)),
        scaled_max_violation_before_repair=before,projection_repairs=repairs,
        maximum_primal_violation=true_violation,
        original_gradient_dot_direction=float(gradient@direction),
        step_norm=float(np.linalg.norm(direction)),physical_coordinate_norm=float(np.linalg.norm(z)),
        damping=damping,mean_normalization=normalization,
        data_mean_eigenvalue=mean_eigenvalue,
        damping_squared_over_data_mean_eigenvalue=damping*damping/mean_eigenvalue,
        unnormalized_step_penalty_coefficient=normalization*damping*damping,
        repair='A-orthogonal halfspace projections; no feasible-zero assumption')
