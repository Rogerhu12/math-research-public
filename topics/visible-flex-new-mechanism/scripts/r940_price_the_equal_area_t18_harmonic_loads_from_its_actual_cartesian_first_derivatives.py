"""Evaluate normalized harmonic area loads with the Cartesian jets of the actual T18."""
import ast
import json
from math import comb

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

import r940_recover_the_canonical_round_directions_of_the_true_eighteenth_degree_spheres_by_two_harmonic_functions as circles
import r940_change_nine_physical_fields_on_the_degree_eighteen_sphere_by_the_mixed_harmonic_area_moment_jacobian as adjoints


def physical_jets(cfg, raw, root, nr, na, radial_offsets, second=False):
    """Return (X,d_v X,d_phi X) on the upper quarter-sphere at real quadrature sites."""
    names = {'spline', 'C0', 'waist', 'oval_points', 'waist_angles', 'drift',
             'dot', 'cross', 'gram', 'pencil', 'Nodes', 'Image', 'Joint', 'interpolation'}
    source = (root/'joint-time-position-source.py').read_text()
    definitions = [q for q in ast.parse(source).body
                   if isinstance(q, (ast.ClassDef, ast.FunctionDef)) and q.name in names]
    if len(definitions) != len(names):
        raise ValueError('physical jet evaluator changed')
    env = dict(np=np, sp=sparse, BSpline=BSpline, comb=comb)
    exec(compile(ast.Module(body=definitions, type_ignores=[]), '<pinned T18 jets>', 'exec'), env)
    stage = dict(sites=np.linspace(0, 1, nr+1), off=radial_offsets, az=2*na, shift=.5)
    rows = raw['rows'].copy()
    rows[18] = rows[9]
    joint = env['Joint'](cfg, stage, rows, float(raw['K']))
    first = []
    for model, packed in zip(joint.ims, joint.unpack(raw['x'])):
        pairs = joint.N.pairs if second else joint.N.pairs[:3]
        data = model.map(packed)[:len(pairs)].transpose(0, 2, 3, 1).copy()
        angular_scale = (joint.N.C*(1-joint.N.v))[:, None, None]
        for index, (i, j) in enumerate(pairs):
            data[index] *= joint.N.L**i * angular_scale**j
        first.append(data)
    first = first[1:]+first[:1]
    reflected = []
    for data in first[-2::-1]:
        other = data[:, :, ::-1, :][:, :, :, [1, 0, 2]].copy()
        other[2] *= -1
        if second:
            other[4] *= -1  # the mixed derivative also reverses under the angular reflection
        reflected.append(other)
    return np.stack(first+reflected), env['interpolation']


def material_integration(nr, na, radial_nodes, radial_weights):
    points, _, bd, bands = circles.round_reference(nr, na)
    north = np.vstack((bands[:nr][::-1], np.zeros(na+1, dtype=int)))
    south = np.vstack((bands[nr-1:], np.full(na+1, len(points)-1, dtype=int)))
    def cells(ids):
        return np.stack((ids[:-1, :-1], ids[:-1, 1:], ids[1:, :-1], ids[1:, 1:]), axis=-1)
    indices = np.stack((cells(north), cells(south)))
    area = np.pi/(2*nr*na)
    angular_nodes = (0., .5, 1.)
    angular_weights = (1/6, 2/3, 1/6)
    weights, basis, deriv, jet_index = [], [], [], []
    rv, av = np.meshgrid(np.arange(nr), np.arange(na), indexing='ij')
    for j, (r, wr) in enumerate(zip(radial_nodes, radial_weights)):
        for q, (a, wa) in enumerate(zip(angular_nodes, angular_weights)):
            val = np.broadcast_to([(1-r)*(1-a), (1-r)*a, r*(1-a), r*a], (nr, na, 4)).copy()
            gr = nr*np.array([-(1-a), -a, 1-a, a])
            ga = (2*na/np.pi)*np.array([-(1-r), 1-r, -r, r])
            grad = np.broadcast_to(np.column_stack((gr, ga)), (nr, na, 4, 2)).copy()
            # Both last vertices at the pole are the same node. Merge before
            # contraction so its tangential derivative is identically zero.
            val[-1, :, 2] += val[-1, :, 3]; val[-1, :, 3] = 0
            grad[-1, :, 2] += grad[-1, :, 3]; grad[-1, :, 3] = 0
            weights.append(area*wr*wa)
            basis.append(val); deriv.append(grad)
            jet_index.append((rv*len(radial_nodes)+j, 2*av+q))
    return dict(size=len(points), indices=indices, boundary=bd, basis=np.stack(basis),
                grads=np.stack(deriv), weights=np.array(weights), jet_index=jet_index)


def full_hemisphere_positions(jet, material):
    samples = np.stack([jet[:, r, a, :] for r, a in material['jet_index']])
    # Reflection in z is an exact isometry, including both first derivatives.
    return np.stack((samples, samples*np.array([1., 1., -1.])), axis=1)


def evaluate(jet, material, modes, coefficients, derivatives, capture_capacity=False):
    upper = full_hemisphere_positions(jet, material)
    pos = upper[:, :, 0]
    raw = upper[:, :, 1:3].transpose(0, 1, 3, 4, 2, 5)
    coeff = np.asarray(coefficients).reshape(3, 3)
    k = np.arange(1, 4)
    diag = 1 + np.sum(k*coeff*np.cos(pos[..., None]*k), axis=-1)
    tang = raw*diag[..., None, :]
    gram = tang@tang.swapaxes(-2, -1)
    inverse = np.linalg.inv(gram)
    measure = np.sqrt(np.linalg.det(gram))*material['weights'][:, None, None, None]
    if not np.all(measure > 0):
        raise ValueError('non-positive true Cartesian quadrature metric')
    shape = material['basis'][:, None]
    grad = material['grads'][:, None]
    local = ((grad@inverse)@grad.swapaxes(-2, -1))*measure[..., None, None]
    ids = material['indices']
    rows = np.broadcast_to(ids[..., :, None], local.shape[1:])
    cols = np.broadcast_to(ids[..., None, :], local.shape[1:])
    size = material['size']
    matrix = sparse.coo_matrix((local.sum(axis=0).ravel(), (rows.ravel(), cols.ravel())),
                               shape=(size, size)).tocsc()
    uv, solvers = adjoints.potentials(matrix, material['boundary'])
    value = np.einsum('qhrac,hraci->qhrai', shape, uv[ids], optimize=True)
    phi, dphi = adjoints.mode_values(value.reshape(-1, 2), modes)
    area = float(4*measure.sum())
    moments = 4*(measure.ravel()@phi)
    capacities = (uv*(matrix@uv)).sum(axis=0)
    if capture_capacity:
        if len(jet)!=6 or np.any(coeff):
            raise ValueError('the capacity uses the two jets of the raw physical film')
        normal = np.cross(tang[..., 1, :], tang[..., 0, :])
        normal /= np.linalg.norm(normal, axis=-1)[..., None]
        normal[:, 1] *= -1
        b = -np.einsum('qhcrai,qhrai->qhrac', upper[:, :, 3:], normal)
        H = (inverse[..., 0, 0]*b[..., 0]+2*inverse[..., 0, 1]*b[..., 1]
             +inverse[..., 1, 1]*b[..., 2])/2
        K = (b[..., 0]*b[..., 2]-b[..., 1]**2)/np.linalg.det(gram)
        if capture_capacity=='green':
            gu=np.einsum('qhracb,hraci->qhrabi',grad,uv[ids],optimize=True)
            signed_det=np.linalg.det(gu)*np.array([-1.,1.])[None,:,None,None]
            square_weight=signed_det*material['weights'][:,None,None,None]
            density=np.sqrt(np.linalg.det(gram))
            nonzero=abs(signed_det)>0
            log_area=np.zeros_like(density)
            log_area[nonzero]=.5*np.log(density[nonzero]/abs(signed_det[nonzero]))
            return dict(uv=value.reshape(-1,2),mass=(measure*K).ravel(),
                        physical=4*measure.ravel()/area,area=area,
                        square=square_weight.ravel(),log_area=log_area.ravel(),
                        inverted_area=float(-np.minimum(square_weight,0).sum()),
                        dirichlet=np.asarray(capacities))
        if capture_capacity!='fixed':
            result = (moments/area, area, capacities, 4*measure.ravel()/area, H.ravel(), K.ravel(), phi)
            return (*result,value.reshape(-1,2)) if capture_capacity=='local' else result
    if not derivatives:
        return moments/area, area, capacities
    m = len(modes)
    rhs_local = 4*np.einsum('qhra,qhrac,qhraim->hracim', measure, shape,
                            dphi.reshape(*measure.shape, 2, m), optimize=True)
    rhs = np.zeros((size, 2, m))
    np.add.at(rhs, ids.ravel(), rhs_local.reshape(-1, 2, m))
    adj = np.zeros_like(rhs)
    for i, (free, factor) in enumerate(solvers):
        adj[free, i] = factor.solve(rhs[free, i])
    gu = np.einsum('qhracb,hraci->qhrabi', grad, uv[ids], optimize=True)
    gp = np.einsum('qhracb,hracim->qhrabim', grad, adj[ids], optimize=True)
    dual_u = inverse@gu
    dual_p = np.einsum('qhrabc,qhracim->qhrabim', inverse, gp, optimize=True)
    contraction = np.einsum('qhrabi,qhrabim->qhram', dual_u, gp, optimize=True)
    phi = phi.reshape(*measure.shape, m)
    if capture_capacity=='fixed':
        # C is the derivative against dG for each normalized canonical charge.
        centered=phi-moments/area
        cov=.5*inverse[...,None]*(centered-contraction/4)[...,None,None,:]
        cross=np.einsum('...ai,...bim->...abm',dual_u,dual_p,optimize=True)
        cov+=(cross+cross.swapaxes(-3,-2))/8
        bb=b[...,[0,1,1,2]].reshape(*measure.shape,2,2)
        response=2*np.einsum('...abm,...ab->...m',cov,bb,optimize=True)
        return dict(obs=moments/area,area=area,energy=capacities,weights=4*measure.ravel()/area,
                    H=H.ravel(),K=K.ravel(),N=normal.reshape(-1,3),pos=pos.reshape(-1,3),
                    tangent=tang.reshape(-1,2,3),charge=centered.reshape(-1,m),
                    response=response.reshape(-1,m),cov=cov.reshape(-1,2,2,m))
    jac = []
    for axis in range(3):
        for freq in range(1, 4):
            v = raw[..., axis]*(freq*np.cos(freq*pos[..., axis]))[..., None]
            v0 = tang[..., axis]
            gdot = v[..., None]*v0[..., None, :]+v0[..., None]*v[..., None, :]
            trace = np.einsum('...ij,...ji->...', inverse, gdot)/2
            second = np.einsum('qhrabi,qhrabc,qhracim->qhram', dual_u, gdot, dual_p, optimize=True)
            deriv = np.einsum('qhra,qhram->m', measure,
                              (4*phi-contraction)*trace[..., None]+second, optimize=True)
            area_deriv = float(4*np.sum(measure*trace))
            jac.append((deriv-moments*(area_deriv/area))/area)
    # The trial energy excess has a nonnegative defect integrand. The local
    # orientation in (v,phi) reverses on the reflected half.
    orth = np.linalg.solve(np.linalg.cholesky(gram), gu)
    orient = np.array([-1., 1.])[None, :, None, None]
    sr = orth[..., 0, 1]+orient*orth[..., 1, 0]
    si = orth[..., 1, 1]-orient*orth[..., 0, 0]
    excess = float(np.sum(measure*(sr*sr+si*si)))
    if abs(excess-(capacities.sum()-2))>2.e-8:
        raise ValueError('square orientation, boundary integral, or assembly mismatch')
    return moments/area, area, capacities, np.stack(jac, axis=1), excess


def round_check():
    nr, na, order = 6, 8, 4
    off, w = np.polynomial.legendre.leggauss(order)
    off, w = (off+1)/2, w/2
    v = ((np.arange(nr)[:, None]+off)/nr).ravel()*np.pi/2
    phi = np.linspace(0, np.pi/2, 2*na+1)
    cv, sv = np.cos(v)[:, None], np.sin(v)[:, None]
    cp, sp = np.cos(phi), np.sin(phi)
    jet = np.zeros((3, len(v), len(phi), 3))
    jet[0, ..., 0], jet[0, ..., 1], jet[0, ..., 2] = cv*cp, cv*sp, sv
    jet[1, ..., 0], jet[1, ..., 1], jet[1, ..., 2] = -sv*cp, -sv*sp, cv
    jet[1] *= np.pi/2
    jet[2, ..., 0], jet[2, ..., 1] = -cv*sp, cv*cp
    mat = material_integration(nr, na, off, w)
    obs, area, cap, jac, defect = evaluate(jet, mat, [(0,0),(1,0),(1,1)], np.zeros(9), True)
    if abs(area-4*np.pi)>2.e-10 or abs(obs[0]-1)>2.e-12 or np.max(abs(jac[0]))>1.e-12:
        raise ValueError('unit round area or normalized constant derivative failed')
    print('TRUE CARTESIAN ROUND AUDIT',area,cap.tolist(),defect,flush=True)


def run(options, root, out, cfg, raw):
    round_check()
    s = options['joint_time_sections']['true_cartesian_area_loads']
    if s.get('direct_green_worlds'):
        return match_direct_green_fields(s,root,out,cfg,raw)
    if s.get('fixed_normal_degrees'):
        return fixed_normal_worlds(s,root,out,cfg,raw)
    if s.get('local_density_levels'):
        return local_density_price(s,root,out,cfg,raw)
    if s.get('signed_capacity_radius'):
        return signed_capacity(s, root, out, cfg, raw)
    modes = [(n, m) for n in range(s['degree']+1) for m in range(n+1)]
    def negative_sobolev_weight(n, m):
        if n==0 and m==0:
            return 0.
        multiplicity = 1 if n==m else 2
        gamma = (2 if n else 1)*(2 if m else 1)
        return np.sqrt(multiplicity*gamma)/(2*np.pi*np.hypot(n, m))
    weights = np.array([negative_sobolev_weight(n, m) for n, m in modes])
    if s['derivative_budget']>1.e-4 or s['clocks'][0]!=0 or s['clocks'][-1]!=36:
        raise ValueError('endpoint or ambient budget not specified')
    tables = []
    coarse = None
    for nr, na, order in s['meshes']:
        off, w = np.polynomial.legendre.leggauss(order)
        off, w = (off+1)/2, w/2
        physical, interpolation = physical_jets(cfg, raw, root, nr, na, off)
        mat = material_integration(nr, na, off, w)
        records, coefficients = [], []
        for index, clock in enumerate(s['clocks']):
            time = (1-np.cos(np.pi*clock/36))/2
            jet = np.einsum('j,jirak->irak', interpolation(19, time)[0], physical)
            zero = np.zeros(9)
            obs, area, energies, jac, excess = evaluate(jet, mat, modes, zero, True)
            if index==0:
                initial = obs.copy()
            resid = obs-initial
            before = float(np.linalg.norm(weights*resid))
            chosen, changes, new_area, best = zero, obs, area, before
            if clock not in (0,36):
                step = np.linalg.lstsq(weights[:, None]*jac, -weights*resid, rcond=1.e-8)[0]
                step *= min(1, s['derivative_budget']/max(1.e-100, adjoints.budget(step)))
                for fraction in (1., .5, .25, .125):
                    trial = fraction*step
                    test, test_area, _ = evaluate(jet, mat, modes, trial, False)
                    value = float(np.linalg.norm(weights*(test-initial)))
                    if value < best:
                        chosen, changes, new_area, best = trial, test, test_area, value
            transport = None
            if coarse is not None:
                obs_c, _, _ = evaluate(jet, mat, modes, coarse[index], False)
                transport = float(np.linalg.norm(weights*(obs_c-initial)))
            audit = None
            if clock==s['audit_clock']:
                d = np.cos(np.arange(1., 10.))
                step = 3.e-6
                plus = evaluate(jet, mat, modes, step*d, False)[0]
                minus = evaluate(jet, mat, modes, -step*d, False)[0]
                audit = float(np.max(abs((plus-minus)/(2*step)-jac@d)))
                if audit>5.e-6:
                    raise AssertionError(f'normalized physical adjoint error {audit}')
            coefficients.append(chosen)
            records.append(dict(clock=clock, area=area, changed_area=new_area, capacity=energies.tolist(),
                                before=before, after=best, transferred=transport, audit=audit, cauchy_riemann_quadrature=excess,
                                controls=chosen.tolist(), moments=obs.tolist(), changed=changes.tolist()))
        tables.append(dict(radial=nr, angular=na, radial_gauss=order, records=records))
        (out/'true-cartesian-equal-area-harmonic-controls.json').write_text(
            json.dumps(dict(modes=modes, levels=tables), indent=2)+'\n')
        print('TRUE CARTESIAN EQUAL AREA T18 HARMONIC CONTROL',nr,na,order,
              json.dumps([{k:row[k] for k in ('clock','area','before','after','transferred','audit')}
                          for row in records]), flush=True)
        coarse = coefficients


def signed_capacity(settings, root, out, cfg, raw):
    """Price the first-order physical normal change with area and total mean curvature fixed."""
    degrees = settings['capacity_degrees']
    top = max(degrees)
    modes = [(n,m) for n in range(top+1) for m in range(n+1)]
    c = 1/float(settings['signed_capacity_radius'])
    tables = []
    for nr, na, order in settings['meshes']:
        off, wr = np.polynomial.legendre.leggauss(order)
        off, wr = (off+1)/2, wr/2
        positions, interpolation = physical_jets(cfg, raw, root, nr, na, off, second=True)
        mat = material_integration(nr, na, off, wr)
        records = []
        for clock in settings['clocks']:
            t = (1-np.cos(np.pi*clock/36))/2
            jet = np.einsum('j,jirak->irak', interpolation(19,t)[0], positions)
            obs, area, energies, w, H, K, modes_at_nodes = evaluate(
                jet, mat, modes, np.zeros(9), False, capture_capacity=True)
            if clock==0:
                initial = obs.copy()
            P = (1+K/c**2)/2
            Q = H/c
            plus = (P+Q)/2
            minus = (P-Q)/2
            if min(plus.min(),minus.min())<=0:
                raise ValueError('true-node principal-radius check or orientation failed')
            mplus, mminus = w@plus, w@minus
            V = modes_at_nodes[:,1:]
            mean_plus = (w*plus)@V/mplus
            mean_minus = (w*minus)@V/mminus
            Vp, Vm = V-mean_plus, V-mean_minus
            gram = (Vp.T*((w*plus)))@Vp + (Vm.T*((w*minus)))@Vm
            mask_energy = np.sum(w*(P-Q*Q/P))
            denominator = w@P - (w@Q)**2/(w@P)
            curvature_area = float(area*(w@K))
            if abs(curvature_area-4*np.pi)>.12 or abs(area*(w@H)-18.107)>.08:
                raise ValueError('integrated Gaussian or mean curvature disagrees with the true closed body')
            row = dict(clock=clock,area=area,mean=float(area*(w@H)),gauss=curvature_area,
                       willmore=float(area*(w@(H*H))),corner_mass=[mplus,mminus],
                       mixing=mask_energy,angle_factor=mask_energy/denominator,
                       min_node=float(P.min()),capacities=energies.tolist(),fits=[])
            for last in degrees:
                count = (last+1)*(last+2)//2-1
                target = (initial-obs)[1:count+1]
                block = gram[:count,:count]
                eig = np.linalg.eigvalsh(block)
                if eig[0]<=0:
                    raise ValueError('normalized moment block is singular on this grid')
                coef = np.linalg.solve(block,target)
                fp = Vp[:,:count]@coef/(2*c)
                fm = -(Vm[:,:count]@coef)/(2*c)
                computed = 2*c*(V[:,:count].T@(w*(plus*fp-minus*fm)))
                residual = np.max(abs(computed-target))
                row['fits'].append(dict(degree=last,smallest=float(eig[0]),largest=float(eig[-1]),
                    load_distance=float(np.linalg.norm(target)),rms_normal_speed=float(np.sqrt(w@(plus*fp**2+minus*fm**2))),
                    maximum_tested_speed=float(max(np.max(abs(fp)),np.max(abs(fm)))),
                    residual=float(residual),area_row=float(w@(plus*fp-minus*fm)),mean_row=float(w@(plus*fp+minus*fm))))
            records.append(row)
        tables.append(dict(radial=nr,angular=na,order=order,records=records))
        print('SIGNED CURVATURE CAPACITY ON THE TRUE T18',nr,na,order,json.dumps(records),flush=True)
        (out/'signed-curvature-capacity-on-t18.json').write_text(
            json.dumps(dict(c=c, degrees=degrees, levels=tables),indent=2)+'\n')


def canonical_hat_masses(uv, fields, n):
    """Distribute material quadrature weights to four adjacent harmonic-square nodes."""
    scaled = np.clip(uv,0,1)*n
    cell = np.minimum(np.floor(scaled).astype(int),n-1)
    local = scaled-cell
    count = (n+1)**2
    masses = np.zeros((len(fields),count))
    for i in (0,1):
        wr = local[:,0] if i else 1-local[:,0]
        for j in (0,1):
            wa = local[:,1] if j else 1-local[:,1]
            ids = (cell[:,0]+i)*(n+1)+cell[:,1]+j
            for k,field in enumerate(fields):
                masses[k] += np.bincount(ids,weights=wr*wa*field,minlength=count)
    if not np.allclose(masses.sum(axis=1),fields.sum(axis=1),rtol=2e-13,atol=2e-13):
        raise ArithmeticError('hat masses failed to sum')
    return masses


def optimize_common_density(masses, c, transferred):
    """Minimize the worst local price over mixtures of actual canonical time densities."""
    from scipy.optimize import minimize
    area,P,Q = masses.transpose(1,0,2)
    if np.any(P<=0):
        return dict(empty=int(np.count_nonzero(P<=0))),None
    ratio = Q/P
    J = P.sum(axis=1)-np.sum(ratio*Q,axis=1)
    if np.min(J)<=0:
        raise ArithmeticError('nonpositive local mixing')
    count = len(area)
    basis = area-area[0]
    initial = np.zeros(count)
    initial[0] = 1.
    def value_gradient(weights):
        d = area[0]-area+weights@basis
        cross = np.sum(d*ratio,axis=1)
        cost = np.sum(d*d/P,axis=1)+cross**2/J
        gradient = 2*(d/P+ratio*(cross/J)[:,None])@basis.T
        return cost,gradient
    unit = max(max(value_gradient(initial)[0]),1e-19)
    def constraints(v):
        return v[-1]-value_gradient(v[:-1])[0]/unit
    def jac(v):
        return np.column_stack((-value_gradient(v[:-1])[1]/unit,np.ones(count)))
    eq = dict(type='eq',fun=lambda v: np.sum(v[:-1])-1,jac=lambda v: np.r_[np.ones(count),0.])
    ine = dict(type='ineq',fun=constraints,jac=jac)
    equal = np.full(count,1./count)
    first = equal if transferred is None else transferred.copy()
    start = np.r_[first,max(value_gradient(first)[0])/unit]
    opt = minimize(lambda v:v[-1],start,jac=lambda v:np.r_[np.zeros(count),1.],
                   method='SLSQP',bounds=[(0.,1.)]*count+[(0.,None)],constraints=(eq,ine),
                   options=dict(maxiter=400,ftol=2e-12))
    chosen = first
    if np.all(np.isfinite(opt.x)) and np.sum(np.maximum(opt.x[:-1],0))>0:
        trial = np.clip(opt.x[:-1],0,1)
        trial /= np.sum(trial)
        if max(value_gradient(trial)[0]) < max(value_gradient(first)[0]):
            chosen = trial
    def normal_cost(w):
        return (np.sqrt(np.maximum(0,value_gradient(w)[0]))/(2*c)).tolist()
    report = dict(minimum_mixing=float(np.min(J)),initial_costs=normal_cost(initial),
                  uniform_mixture_costs=normal_cost(equal),selected_costs=normal_cost(chosen),
                  mixture_weights=chosen.tolist(),optimizer_success=bool(opt.success),
                  optimizer_message=str(opt.message))
    if transferred is not None:
        report['transferred_costs'] = normal_cost(transferred)
    return report,chosen


def local_density_price(settings, root, out, cfg, raw):
    levels = settings['local_density_levels']
    c = 1/float(settings['signed_capacity_radius'])
    transferred,tables = {},[]
    for nr,na,order in settings['meshes']:
        off,wr = np.polynomial.legendre.leggauss(order)
        off,wr = (off+1)/2,wr/2
        positions,interpolate = physical_jets(cfg,raw,root,nr,na,off,second=True)
        mat = material_integration(nr,na,off,wr)
        sampled = {n:[] for n in levels}
        verification = []
        for j in settings['clocks']:
            t = (1-np.cos(np.pi*j/36))/2
            jet = np.einsum('j,jirak->irak',interpolate(19,t)[0],positions)
            _,area,capacity,w,H,K,_,uv = evaluate(jet,mat,[(0,0)],np.zeros(9),False,capture_capacity='local')
            P,Q = (1+K/c**2)/2,H/c
            gauss,mean = area*(w@K),area*(w@H)
            if not (np.all(np.isfinite(P)) and np.min(P-abs(Q))>0
                    and abs(gauss-4*np.pi)<.12 and abs(mean-18.107)<.08):
                raise ArithmeticError(f'true signed mass audit at {nr,na,j}: {gauss}, {mean}')
            fields = np.array([w,w*P,w*Q])
            for n in levels:
                sampled[n].append(canonical_hat_masses(uv,fields,n))
            verification.append(dict(clock=j,area=area,gauss=float(gauss),mean=float(mean),
                                     willmore=float(area*(w@(H*H))),energy=capacity.tolist(),
                                     chart_clipping=float(max(0,np.max(np.maximum(-uv,uv-1))))))
        fits,arrays = {},{}
        for n in levels:
            arrays[f'local_masses_{n}'] = np.stack(sampled[n])
            fits[n],weights = optimize_common_density(arrays[f'local_masses_{n}'],c,transferred.get(n))
            if weights is not None:
                transferred[n] = weights
        np.savez_compressed(out/f't18-local-canonical-area-masses-{nr}-{na}.npz',
                            clocks=np.asarray(settings['clocks']),**arrays)
        tables.append(dict(grid=(nr,na,order),verification=verification,fits=fits))
        (out/'t18-local-density-prices.json').write_text(json.dumps(tables,indent=2)+'\n')
        print('TRUE T18 CANONICAL LOCAL DENSITY PRICES',nr,na,order,json.dumps(fits),flush=True)


def mirror_wave_bank(total_frequency):
    """Each scalar component is odd in its own coordinate and even in the others."""
    modes=[]
    for wave in np.ndindex((total_frequency+1,)*3):
        if not 1<=sum(wave)<=total_frequency:
            continue
        for axis in range(3):
            if wave[axis]:
                modes.append((axis,wave))
    return modes


def wave_value_gradient(pos, axis, wave):
    a=np.asarray(wave)*pos
    factors=np.cos(a)
    deriv=-np.asarray(wave)*np.sin(a)
    factors[...,axis]=np.sin(a[...,axis])
    deriv[...,axis]=wave[axis]*np.cos(a[...,axis])
    value=np.prod(factors,axis=-1)
    grad=np.stack([deriv[...,k]*factors[...,(k+1)%3]*factors[...,(k+2)%3]
                   for k in range(3)],axis=-1)
    return value,grad


def apply_mirror_waves(jet, bank, coeff, second=False):
    updated=jet[:6 if second else 3].copy()
    for (axis,wave),a in zip(bank,coeff):
        if a==0:
            continue
        value,grad=wave_value_gradient(jet[0],axis,wave)
        updated[0,...,axis]+=a*value
        updated[1:3,...,axis]+=a*np.einsum('vrak,rak->vra',jet[1:3],grad)
        if second:
            angles=jet[0]*wave
            factors=np.cos(angles)
            first=-np.asarray(wave)*np.sin(angles)
            factors[...,axis]=np.sin(angles[...,axis])
            first[...,axis]=wave[axis]*np.cos(angles[...,axis])
            hess=np.empty((*value.shape,3,3))
            for u in range(3):
                for v in range(3):
                    if u==v:
                        hess[...,u,v]=-wave[u]**2*value
                    else:
                        hess[...,u,v]=first[...,u]*first[...,v]*factors[...,3-u-v]
            for l,(u,v) in enumerate(((1,1),(1,2),(2,2)),3):
                updated[l,...,axis]+=a*(np.einsum('...i,...i->...',jet[l],grad)+
                    np.einsum('...i,...ij,...j->...',jet[u],hess,jet[v],optimize=True))
    return updated


def parallel_jets(jet, shift):
    """Exact first spatial jets of the parallel of the raw upper quarter-sphere."""
    tangent=np.moveaxis(jet[1:3],0,-2)
    normal=np.cross(tangent[...,1,:],tangent[...,0,:])
    normal/=np.linalg.norm(normal,axis=-1)[...,None]
    gram=tangent@tangent.swapaxes(-2,-1)
    second=-np.einsum('krai,rai->rak',jet[3:],normal)[...,[0,1,1,2]].reshape(*gram.shape)
    derivative=second@np.linalg.solve(gram,tangent)
    return np.concatenate([(jet[0]+shift*normal)[None],np.moveaxis(tangent+shift*derivative,-2,0)])


def fixed_normal_worlds(settings,root,out,cfg,raw):
    from scipy.linalg import eigvalsh
    from scipy.optimize import linprog
    degrees=settings['fixed_normal_degrees']
    top=max(degrees)
    modes=[(n,m) for n in range(top+1) for m in range(n+1)]
    weights=np.asarray([np.sqrt((1 if n==m else 2)*(1+(n>0))*(1+(m>0)))/
                        (2*np.pi*np.hypot(n,m)) if n else 0. for n,m in modes])
    bank=mirror_wave_bank(settings['world_order'])
    radi=.30075
    norm=np.array([np.linalg.norm(wave) for axis,wave in bank])
    limits=np.maximum(norm,radi*norm**2)
    budget=float(settings['derivative_budget'])
    if not (0<budget<=.001 and settings['clocks'][0]==0 and settings['clocks'][-1]==36):
        raise ValueError('the complete-film geometric budget or endpoint changed')
    zero=np.zeros(9)
    inherited=None
    levels=[]
    for nr,na,order in settings['meshes']:
        rr,ww=np.polynomial.legendre.leggauss(order)
        off,wr=(rr+1)/2,ww/2
        controls,interpolate=physical_jets(cfg,raw,root,nr,na,off,second=True)
        mat=material_integration(nr,na,off,wr)
        records,world_controls=[],[]
        green_raw,green_changed=[],[]
        for index,j in enumerate(settings['clocks']):
            time=(1-np.cos(np.pi*j/36))/2
            jet=np.einsum('j,jirak->irak',interpolate(19,time)[0],controls)
            z=evaluate(jet,mat,modes,zero,True,capture_capacity='fixed')
            w,N=z['weights'],z['N']
            H,K,R=z['H'],z['K'],z['response']
            constraints=np.stack([2*H,K],axis=1)
            Q=np.linalg.lstsq(np.sqrt(w[:,None])*constraints,np.sqrt(w[:,None])*R,rcond=1.e-11)[0]
            projected=R-constraints@Q
            singular={}
            for n in degrees:
                m=(n+1)*(n+2)//2
                vals=z['charge'][:,1:m]
                load=projected[:,1:m]
                variance=vals.T@(w[:,None]*vals)
                output=load.T@(w[:,None]*load)
                spec=eigvalsh(output,variance)
                if spec[0]<0:
                    raise ArithmeticError('negative constrained response Gram')
                singular[n]=[float(np.sqrt(spec[0])),float(np.sqrt(spec[-1]))]
            true_columns=[]
            shape_columns=[]
            moments=[]
            T=z['tangent']
            for axis,wave in bank:
                value,grad=wave_value_gradient(z['pos'],axis,wave)
                f=value*N[:,axis]
                shape_columns.append((w*f)@R)
                moments.append((w*f)@constraints)
                dd=np.einsum('rai,ri->ra',T,grad)
                dg=dd[:,:,None]*T[:,None,:,axis]+T[:,:,None,axis]*dd[:,None,:]
                true_columns.append(np.einsum('r,rab,rabm->m',w,dg,z['cov'],optimize=True))
            J=np.stack(true_columns,axis=1)
            Jshape=np.stack(shape_columns,axis=1)
            moment_cols=np.stack(moments,axis=1)
            if index==0:
                target=z['obs'].copy()
            residual=weights*(z['obs']-target)
            before=float(np.linalg.norm(residual))
            chosen=np.zeros(len(bank))
            best=before
            transport=None
            def measured(coeff):
                changed=apply_mirror_waves(jet,bank,coeff)
                obs,_,_=evaluate(changed,mat,modes,zero,False)
                return float(np.linalg.norm(weights*(obs-target)))
            if inherited is not None:
                transport=measured(inherited[index])
            axes=settings.get('release_terminal_axes',False)
            available=budget if j!=36 else min(budget,1.e-4)
            if j!=0 and (j!=36 or axes):
                # Frank-Wolfe on the fixed first-order area and mean-curvature
                # constraints, with a certified global ambient derivative bound.
                operator=weights[:,None]*J*(available/limits)
                Aeq=moment_cols/limits
                if axes:
                    pairs=sorted({(axis,wave[axis]) for axis,wave in bank})
                    axis_rows=np.array([[float((axis,wave[axis])==pair)
                                         for axis,wave in bank] for pair in pairs])
                    Aeq=np.vstack([Aeq,axis_rows/limits])
                Aeq=Aeq/np.maximum(np.linalg.norm(Aeq,axis=1)[:,None],1.e-20)
                x=np.zeros(len(bank))
                for _ in range(15):
                    grad=operator.T@(residual+operator@x)
                    obj=np.r_[grad,-grad]
                    if np.max(abs(obj))<1.e-30:
                        break
                    result=linprog(obj/np.max(abs(obj)),A_ub=np.ones((1,len(obj))),b_ub=[1],
                                   A_eq=np.c_[Aeq,-Aeq],b_eq=np.zeros(len(Aeq)),bounds=(0,None),method='highs')
                    if not result.success:
                        raise RuntimeError(result.message)
                    direction=result.x[:len(x)]-result.x[len(x):]-x
                    velocity=operator@direction
                    scale=np.clip(-np.dot(residual+operator@x,velocity)/max(1.e-40,velocity@velocity),0,1)
                    x+=scale*direction
                    if scale<1.e-10:
                        break
                trial=available*x/limits
                if axes:
                    # Enforce the constraints in the returned coefficients as well.
                    for axis,k in pairs:
                        ids=[j for j,(i,wv) in enumerate(bank) if (i,wv[i])==(axis,k)]
                        trial[ids[0]]=-sum(trial[j] for j in ids[1:])
                trial/=max(1.,float(np.abs(trial)@limits/available))
                if axes:
                    trial*=1.-1.e-9
                for gain in (1.,.5,.25,.125):
                    price=measured(gain*trial)
                    if price<best:
                        chosen=gain*trial
                        best=price
            if settings.get('neumann_degrees'):
                g=evaluate(jet,mat,[(0,0)],zero,False,capture_capacity='green')
                green_raw.append(neumann_measurements(g,settings['neumann_degrees']))
                if np.any(chosen):
                    changed=apply_mirror_waves(jet,bank,chosen,second=True)
                    g=evaluate(changed,mat,[(0,0)],zero,False,capture_capacity='green')
                green_changed.append(neumann_measurements(g,settings['neumann_degrees']))
            audit={}
            if j==settings['audit_clock']:
                h=2.e-6
                pp=evaluate(parallel_jets(jet,h),mat,modes,zero,False)[0]
                pm=evaluate(parallel_jets(jet,-h),mat,modes,zero,False)[0]
                audit['normal_parallel']=float(max(abs((pp-pm)/(2*h)-w@R)))
                d=np.cos(np.arange(1.,len(bank)+1));d/=limits@abs(d)
                pp=evaluate(apply_mirror_waves(jet,bank,h*d),mat,modes,zero,False)[0]
                pm=evaluate(apply_mirror_waves(jet,bank,-h*d),mat,modes,zero,False)[0]
                audit['world']=float(max(abs((pp-pm)/(2*h)-J@d)))
                if max(audit.values())>3.e-6:
                    raise ArithmeticError(f'fixed physical derivative mismatch {audit}')
            world_controls.append(chosen)
            records.append(dict(clock=j,area=z['area'],gauss=float(z['area']*(w@K)),
                                mean=float(z['area']*(w@H)),singular=singular,before=before,after=best,
                                transferred=transport,coefficients=chosen.tolist(),
                                physical_budget=float(abs(chosen)@limits),
                                integrated_first_variations=(moment_cols@chosen).tolist(),
                                normal_vs_world_columns=float(np.max(abs(J-Jshape))),audit=audit))
            print('FIXED T18 CANONICAL NORMAL AND WORLD',nr,na,order,j,singular,before,best,transport,audit,flush=True)
        inherited=world_controls
        green={}
        if green_raw:
            for label,values in (('raw',green_raw),('changed',green_changed)):
                green[label]=compare_neumann_movies(values,settings['neumann_degrees'])
                for grid,alpha in settings.get('green_cutoffs',[]):
                    green[label][f'direct_green_{grid}_{alpha}']=cutoff_neumann_movie(values,grid,alpha)
                np.savez_compressed(out/f't18-neumann-{label}-{nr}-{na}.npz',
                    clocks=np.asarray(settings['clocks']),
                    curvature=np.stack([item['curvature'] for item in values]),
                    direct_log_area=np.stack([item['direct'] for item in values]),
                    square_mass=np.stack([item['constant'] for item in values]))
            print('TRUE NEUMANN CURVATURE AND DIRECT LOG AREA',nr,na,order,json.dumps(green),flush=True)
        levels.append(dict(mesh=(nr,na,order),records=records,neumann=green))
        (out/'t18-fixed-world-normal-response-and-feasible-harmonic-loads.json').write_text(
            json.dumps(dict(modes=modes,world=bank,levels=levels,
                exact_axis_convention=('For each (axis, own frequency), replace the first coefficient '
                    'by the exact negative sum of the other stored coefficients.'
                    if settings.get('release_terminal_axes',False) else None)),indent=2)+'\n')


def neumann_measurements(data,degrees):
    n=np.arange(max(degrees)+1)
    u,v=data['uv'].T
    cu=np.cos(np.pi*u[:,None]*n)
    cv=np.cos(np.pi*v[:,None]*n)
    multiplicity=np.where(n,2,1)
    gamma=multiplicity[:,None]*multiplicity[None,:]
    def moments(weights):
        return gamma*(cu.T@(weights[:,None]*cv))
    return dict(curvature=moments(data['mass']),
                direct=moments(data['square']*data['log_area']),
                constant=moments(data['square']),
                uv=data['uv'],physical=data['physical'],area=data['area'],
                absolute_curvature=float(np.abs(data['mass']).sum()),
                signed_weights=data['mass'],dirichlet=data['dirichlet'],
                inverted_area=data['inverted_area'])


def cycle_price(fields):
    values=fields.reshape(len(fields),-1)
    n=len(values)
    edges=np.array([[max(a-b) for b in values] for a in values])
    lengths=[np.zeros(n)]
    for _ in range(n):
        lengths.append((edges+lengths[-1][None,:]).max(axis=1))
    slopes=np.stack([(lengths[-1]-lengths[k])/(n-k) for k in range(n)])
    width=float(max(0.,slopes.min(axis=0).max()))
    prices=np.zeros(n)
    for _ in range(n-1):
        prices=np.maximum(prices,(edges-width+prices[None,:]).max(axis=1))
    prices-=prices[0]
    actual=float(np.max(np.ptp(values-prices[:,None],axis=0)))
    if abs(width-actual)>5.e-10:
        raise ArithmeticError('the free similarity cycle price failed its primal comparison')
    return dict(width=width,metric=float(np.tanh(width/2)),log_shifts=prices.tolist())


def compare_neumann_movies(values,degrees):
    first=values[0]
    results={}
    for d in degrees:
        n=np.arange(d+1)
        lap=np.pi**2*(n[:,None]**2+n[None,:]**2)
        tau=.5/d**2
        heat=np.exp(-tau*lap)
        inverse=np.zeros_like(lap)
        inverse[lap>0]=1/lap[lap>0]
        sites=np.linspace(0,1,6*d+1)
        cs=np.cos(np.pi*sites[:,None]*n)
        cu=np.cos(np.pi*first['uv'][:,0,None]*n)
        cv=np.cos(np.pi*first['uv'][:,1,None]*n)
        fields,raw_errors=[],[]
        for v in values:
            curv=(v['curvature']-first['curvature'])[:d+1,:d+1]*inverse
            direct=(v['direct']-first['direct'])[:d+1,:d+1]
            direct[0,0]=0
            smoothed=curv*heat
            predicted=cs@smoothed@cs.T
            measured=cs@(direct*heat)@cs.T
            log_ratio=2*np.einsum('pi,ij,pj->p',cu,smoothed,cv,optimize=True)
            logmass=np.log(first['physical']@np.exp(log_ratio))
            fields.append(2*predicted-logmass)
            raw_errors.append(float(np.max(abs(predicted-measured))))
        fields=np.stack(fields)
        width=float(np.max(np.ptp(fields,axis=0)))
        results[str(d)]=dict(heat=tau,equal_area_metric=float(np.tanh(width/2)),
                             cycle=cycle_price(fields),direct_max_error=raw_errors,
                             sampled_grid=6*d+1)
    result=dict(degrees=results,quarter_gauss=[float(v['curvature'][0,0]) for v in values],
                signed_square_area=[float(v['constant'][0,0]) for v in values],
                inverted_area=[v['inverted_area'] for v in values])
    return result


from functools import lru_cache


@lru_cache(maxsize=4)
def cutoff_green_grid(grid,alpha):
    from scipy.special import exp1

    z=2*np.fft.fftfreq(grid)
    xx,yy=np.meshgrid(z,z,indexing='ij')
    kernel=np.full((grid,grid),-.25)
    for i in range(-6,7):
        for j in range(-6,7):
            r2=(xx-2*i)**2+(yy-2*j)**2
            if i or j:
                kernel+=exp1(r2/4)/(4*np.pi)
            else:
                good=r2>0
                kernel[good]+=exp1(r2[good]/4)/(4*np.pi)
                inner=good&(r2<alpha**2)
                kernel[inner]-=np.log(alpha/np.sqrt(r2[inner]))/(2*np.pi)
                kernel[0,0]+=(np.log(4.)-np.euler_gamma-2*np.log(alpha))/(4*np.pi)
    for i in range(-3,4):
        for j in range(-3,4):
            lam=np.pi**2*(i*i+j*j)
            if lam:
                kernel+=np.exp(-lam)*np.cos(np.pi*(i*xx+j*yy))/(4*lam)
    transform=np.fft.rfft2(kernel)

    return xx,yy,transform


def cutoff_neumann_movie(values, grid, alpha, return_fields=False):
    """Period-two reflected heat kernel with its logarithmic singularity capped."""
    if grid%2 or not 0<alpha<=.5:
        raise ValueError('expected an even reflected grid and 0<alpha<=1/2')
    xx,yy,transform=cutoff_green_grid(grid,alpha)

    def splat(uv,weights):
        cloud=np.zeros((grid,grid))
        for su in (-1.,1.):
            for sv in (-1.,1.):
                pos=(uv*np.array([su,sv]))*(grid/2)
                ix=np.floor(pos).astype(np.int64)
                frac=pos-ix
                for i in range(2):
                    for j in range(2):
                        w=(frac[:,0] if i else 1-frac[:,0])*(frac[:,1] if j else 1-frac[:,1])
                        np.add.at(cloud,((ix[:,0]+i)%grid,(ix[:,1]+j)%grid),w*weights)
        return cloud

    def sample(field,uv):
        pos=uv*(grid/2)
        ix=np.floor(pos).astype(np.int64)
        frac=pos-ix
        ans=np.zeros(len(uv))
        for i in range(2):
            for j in range(2):
                w=(frac[:,0] if i else 1-frac[:,0])*(frac[:,1] if j else 1-frac[:,1])
                ans+=w*field[(ix[:,0]+i)%grid,(ix[:,1]+j)%grid]
        return ans

    # An upper bound for the area assigned by the sampled trial cloud to
    # any disk: bilinear transfer and nearest query node cost two diagonals.
    # These finite masses can be bracketed separately in physical quadrature.
    radii=(.035,.05,.075,.1,.15)
    extra=2*np.sqrt(2.)*(2/grid)
    disk_masks={} if return_fields else {h:np.fft.rfft2((xx**2+yy**2<=(h+extra)**2).astype(float))
                for h in radii}
    raw0=np.clip(values[0]['uv'],0,1)
    fields=[]
    diagnostics=[]
    for q,v in enumerate(values):
        mapped=np.clip(v['uv'],0,1)
        cloud=splat(mapped,v['signed_weights'])
        if abs(cloud.sum()-4*v['signed_weights'].sum())>1.e-9:
            raise ArithmeticError('the four reflected signed mass totals changed')
        potential=np.fft.irfft2(transform*np.fft.rfft2(cloud),s=(grid,grid))
        if q==0:
            reference=potential.copy()
        diff=2*(potential-reference)
        log_norm=float(np.log(values[0]['physical']@np.exp(sample(diff,raw0))))
        fields.append(diff[:grid//2+1,:grid//2+1]-log_norm)
        if return_fields:
            continue
        area_cloud=splat(mapped,v['physical']*v['area']/4)
        area_fft=np.fft.rfft2(area_cloud)
        caps={str(h):float(np.max(np.fft.irfft2(area_fft*mask,s=(grid,grid))))
              for h,mask in disk_masks.items()}
        diagnostics.append(dict(trial_cap_area_upper_samples=caps,inverted_area=v['inverted_area'],
                                clipped=float(np.max(abs(mapped-v['uv']))),
                                square_energy=v['dirichlet'].tolist(),
                                absolute_quarter_curvature=v['absolute_curvature']))
    fields=np.asarray(fields)
    if return_fields:
        return fields
    width=float(np.max(np.ptp(fields,axis=0)))
    return dict(grid=grid,alpha=alpha,
                discrete_equal_area_metric=float(np.tanh(width/2)),
                discrete_free_similarity=cycle_price(fields),
                reference_relative_extrema=[[float(f.min()),float(f.max())] for f in fields],
                charts=diagnostics)


def match_direct_green_fields(settings,root,out,cfg,raw):
    """Fit every pair's sampled equal-area field, then recompute the actual physical motion."""
    from scipy.optimize import linprog
    clocks=settings['clocks']
    if sorted(set(clocks))!=clocks or clocks[0]!=0 or clocks[-1]!=36:
        raise ValueError('missing an endpoint or nonmonotone actual clock')
    degree=settings['world_order']
    bank=mirror_wave_bank(degree)
    cost=np.array([max(np.linalg.norm(w),.30075*np.dot(w,w)) for _,w in bank])
    budget=settings['derivative_budget']
    if not 0<budget<=1.e-4:
        raise ValueError('unpaid ambient perturbation')
    pairs=sorted(set((axis,wave[axis]) for axis,wave in bank))
    groups=[[i for i,(a,w) in enumerate(bank) if (a,w[a])==pair] for pair in pairs]
    # The differences vanish pointwise on each of the three physical axes.
    directions=[]
    for level in range(1,max(map(len,groups))):
        for ids in groups:
            if len(ids)<=level:
                continue
            d=np.zeros(len(bank))
            d[ids[level]]=budget*(1-1.e-9)/(cost[ids[0]]+cost[ids[level]])
            d[ids[0]]=-d[ids[level]]
            directions.append(d)
    directions=np.asarray(directions[:settings['green_directions']])
    if len(directions)<3:
        raise ValueError('insufficient axis-preserving physical directions')
    K=len(directions);T=len(clocks);l1=np.zeros((T-1,2*(T-1)*K+1))
    for j in range(T-1):
        l1[j,2*j*K:2*(j+1)*K]=1
    def physical(coeff):
        v=coeff@directions
        for ids in groups:
            v[ids[0]]=-sum(v[k] for k in ids[1:])
        if cost@abs(v)>budget:
            raise ArithmeticError('physical derivative constraint')
        return v
    zero=np.zeros(len(bank));levels=[];inherited=None
    parameters=settings['direct_green_worlds']
    grid,alpha=parameters['grid'],parameters['alpha']
    for nr,na,nq in settings['meshes']:
        roots,weights=np.polynomial.legendre.leggauss(nq)
        off=(1+roots)/2;mat=material_integration(nr,na,off,weights/2)
        controls,interpolate=physical_jets(cfg,raw,root,nr,na,off,second=True)
        jets=[np.einsum('j,jirak->irak',interpolate(19,(1-np.cos(np.pi*clock/36))/2)[0],controls) for clock in clocks]
        def measure(j,v):
            jet=apply_mirror_waves(jets[j],bank,v,second=True) if np.any(v) else jets[j]
            result=evaluate(jet,mat,[(0,0)],np.zeros(9),False,capture_capacity='green')
            return neumann_measurements(result,[1])
        reference=measure(0,zero)
        def field(d):
            return cutoff_neumann_movie([reference,d],grid,alpha,return_fields=True)[1].ravel()
        raw_data=[reference]+[measure(j,zero) for j in range(1,T)]
        baseline=np.stack([field(d) for d in raw_data])
        initial=float(np.ptp(baseline,axis=0).max())
        response=np.zeros((T,K,baseline.shape[1]))
        for j in range(1,T):
            for k,v in enumerate(directions):
                plus=field(measure(j,v*.5))
                minus=field(measure(j,-v*.5))
                response[j,k]=plus-minus
        rows=list(l1);rhs=[1.]*(T-1);used=set();coeff=np.zeros((T,K))
        objective=np.zeros(2*(T-1)*K+1);objective[-1]=1.
        for _ in range(35):
            predicted=baseline+np.einsum('tk,tkp->tp',coeff,response)
            extra=0
            for i in range(T):
                for j in range(T):
                    if i==j:continue
                    diff=predicted[i]-predicted[j]
                    for idx in np.argpartition(diff,-3)[-3:]:
                        key=(i,j,int(idx))
                        if key in used:continue
                        used.add(key);extra+=1
                        row=np.zeros_like(objective);row[-1]=-1
                        for t,sign in ((i,1),(j,-1)):
                            if t:
                                k=2*(t-1)*K
                                row[k:k+K]=sign*response[t,:,idx]
                                row[k+K:k+2*K]=-sign*response[t,:,idx]
                        rows.append(row);rhs.append(baseline[j,idx]-baseline[i,idx])
            if not extra:break
            result=linprog(objective,A_ub=np.stack(rows),b_ub=rhs,bounds=(0,None),method='highs',
                           options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
            if not result.success:raise RuntimeError(result.message)
            separated=result.x[:-1].reshape(T-1,2,K)
            coeff[1:]=separated[:,0]-separated[:,1]
            coeff[1:]/=np.maximum(1.,np.abs(coeff[1:]).sum(axis=1))[:,None]
        proposed=np.stack([physical(v) for v in coeff])
        best=initial;best_world=np.zeros_like(proposed);best_data=raw_data
        prices={}
        candidates=[('recomputed-'+str(g),g*proposed) for g in (1.,.5,.25,.125)]
        if inherited is not None:candidates.insert(0,('transferred',inherited))
        for tag,world in candidates:
            ds=[reference]+[measure(j,world[j]) for j in range(1,T)]
            ar=np.stack([field(d) for d in ds]);val=float(np.ptp(ar,axis=0).max())
            prices[tag]=float(np.tanh(val/2))
            if val<best:
                best=val;best_world=world.copy();best_data=ds
        inherited=best_world
        monitors={}
        for g,a in settings.get('green_cutoffs',[]):
            for label,ds in [('raw',raw_data),('changed',best_data)]:
                vv=cutoff_neumann_movie(ds,g,a)
                monitors[f'{label}-{g}-{a}']=[vv['discrete_equal_area_metric'],vv['discrete_free_similarity']['metric']]
        row=dict(mesh=[nr,na,nq],grid=grid,alpha=alpha,raw=float(np.tanh(initial/2)),accepted=float(np.tanh(best/2)),
                 candidates=prices,controls=best_world.tolist(),budgets=(np.abs(best_world)@cost).tolist(),monitor=monitors,
                 maximum_inverted_area=float(max(d['inverted_area'] for d in best_data)))
        levels.append(row)
        (out/'direct-physical-waves-matched-to-the-sampled-curvature-green-fields.json').write_text(
            json.dumps(dict(bank=bank,directions=directions.tolist(),clocks=clocks,levels=levels),indent=2)+'\n')
        print('DIRECT CHANGED-WORLD GREEN FIELD TEST',nr,na,nq,json.dumps({k:v for k,v in row.items() if k!='controls'}),flush=True)
