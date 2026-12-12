"""Physical, three-mirror T18 changes using the adjoints of two real harmonic charts."""
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_recover_the_canonical_round_directions_of_the_true_eighteenth_degree_spheres_by_two_harmonic_functions as circles


def system(positions, triangles):
    vertices = positions[triangles]
    edges = vertices[:,1:]-vertices[:,:1]
    gram = edges@edges.transpose(0,2,1)
    inverse = np.linalg.inv(gram)
    area = np.sqrt(np.linalg.det(gram))/2
    if area.min()<=0:
        raise ValueError('degenerate material triangle')
    d = np.array([[-1.,-1.],[1.,0.],[0.,1.]])
    local = (d@inverse@d.T)*area[:,None,None]
    rows = np.repeat(triangles,3,axis=1)
    cols = np.tile(triangles,(1,3))
    matrix = sparse.coo_matrix((local.ravel(),(rows.ravel(),cols.ravel())),
                               shape=(len(positions),len(positions))).tocsc()
    return matrix,edges,inverse,area


def potentials(matrix,boundaries):
    y = []
    solves = []
    for zeros,ones in boundaries:
        free = np.setdiff1d(np.arange(matrix.shape[0]),np.r_[zeros,ones])
        decomp = splu(matrix[free][:,free].tocsc())
        value = np.zeros(matrix.shape[0]); value[ones]=1
        value[free] = decomp.solve(-(matrix@value)[free])
        y.append(value)
        solves.append((free,decomp))
    return np.column_stack(y),solves


def mode_values(uv,modes):
    u,v = uv.T
    outputs = []
    derivatives = []
    for n,m in modes:
        a,b = np.pi*n,np.pi*m
        sign = (-1.)**(n+m)
        ua,ub,va,vb = np.cos(a*u),np.cos(b*u),np.cos(a*v),np.cos(b*v)
        outputs.append((ua*vb+sign*ub*va)/2.)
        du = (-a*np.sin(a*u)*vb-sign*b*np.sin(b*u)*va)/2.
        dv = (-b*ua*np.sin(b*v)-sign*a*ub*np.sin(a*v))/2.
        derivatives.append(np.stack((du,dv),axis=1))
    return np.stack(outputs,axis=1),np.stack(derivatives,axis=2)


def trial_fields(points):
    # Nine global odd coordinate changes commute with all three physical mirrors.
    waves = []
    for axis in range(3):
        for frequency in range(1,4):
            value = np.zeros_like(points)
            value[:,axis] = np.sin(frequency*points[:,axis])
            waves.append(value)
    return np.stack(waves)


def calculate(points,tri,bd,modes,with_derivatives=False):
    matrix,edges,inverse,area = system(points,tri)
    uv,solves = potentials(matrix,bd)
    phi,gradient = mode_values(uv[tri].mean(axis=1),modes)
    moments = 4*(area@phi)
    energies = (uv*(matrix@uv)).sum(axis=0)
    if not with_derivatives:
        return moments,energies
    gradient = 4*area[:,None,None]*gradient/3
    adj = np.zeros((len(points),2,len(modes)))
    for coord,(free,decomp) in enumerate(solves):
        rhs = np.zeros((len(points),len(modes)))
        for vertex in range(3):
            np.add.at(rhs,tri[:,vertex],gradient[:,coord,:])
        adj[free,coord] = decomp.solve(rhs[free])
    ugrad = inverse@(uv[tri[:,1:]]-uv[tri[:,:1]])
    adjdiff = adj[tri[:,1:]]-adj[tri[:,:1]]
    pgrad = np.einsum('tij,tjkv->tikv',inverse,adjdiff)
    jac = []
    for field in trial_fields(points):
        de = field[tri[:,1:]]-field[tri[:,:1]]
        metric = edges@de.transpose(0,2,1)+de@edges.transpose(0,2,1)
        trace = np.einsum('tij,tji->t',inverse,metric)/2
        # The square-coordinate adjoints include the factor four for the whole sphere.
        second = np.einsum('tik,tij,tjkv->tv',ugrad,metric,pgrad,optimize=True)
        first = np.einsum('tik,tikv->tv',ugrad,adjdiff,optimize=True)
        jac.append(area@(4*trace[:,None]*phi-trace[:,None]*first+second))
    return moments,energies,np.stack(jac,axis=1)


def budget(coef):
    a = abs(coef).reshape(3,3)
    k = np.arange(1.,4.)
    first = np.max(a@k)
    second = np.max(a@(k*k))
    return max(first,.29902*second)


def report_level(rings,heights,interpolation,nr,na,settings,modes,transported):
    data = []
    reference = None
    coefficients = []
    for ix,i in enumerate(settings['clock_indices']):
        t = (1-np.cos(np.pi*i/36))/2
        h = interpolation(19,t)[0]
        p,tri,bd,bands = circles.lune(np.einsum('j,jrak->rak',h,rings),h@heights)
        obs,capacity,jac = calculate(p,tri,bd,modes,True)
        if reference is None:
            reference = obs.copy()
        resid = (obs-reference)/reference[0]
        jac /= reference[0]
        modes_weight = (1+np.array([n*n+m*m for n,m in modes]))**(-.25)
        delta = np.zeros(9)
        before = float(np.linalg.norm(modes_weight*resid))
        best = before
        candidate = obs.copy()
        fields = trial_fields(p)
        if i not in (0,36):
            step = np.linalg.lstsq(modes_weight[:,None]*jac,-modes_weight*resid,rcond=1.e-8)[0]
            step *= min(1.,settings['derivative_budget']/max(budget(step),1.e-100))
            for factor in (1.,.5,.25,.125):
                c = factor*step
                current,_ = calculate(p+np.einsum('j,jpk->pk',c,fields),tri,bd,modes)
                price = float(np.linalg.norm(modes_weight*(current-reference)/reference[0]))
                if price<best:
                    delta,best,candidate = c,price,current
        if transported is None:
            cross = None
        else:
            c = transported[ix]
            changed,_ = calculate(p+np.einsum('j,jpk->pk',c,fields),tri,bd,modes)
            cross = float(np.linalg.norm(modes_weight*(changed-reference)/reference[0]))
        audit = None
        if i==settings['audit_clock']:
            direction = np.sin(np.arange(1,10,dtype=float))
            field = np.einsum('j,jpk->pk',direction,fields)
            eps = 3.e-6
            plus,_ = calculate(p+eps*field,tri,bd,modes)
            minus,_ = calculate(p-eps*field,tri,bd,modes)
            derivative = (plus-minus)/(2*eps*reference[0])
            audit = float(np.max(abs(derivative-jac@direction)))
            if audit>5.e-6:
                raise ValueError(f'genuine mixed-coordinate finite difference error {audit}')
        coefficients.append(delta)
        record = dict(index=i,physical_time=t,before=before,after=best,coarse_controls_on_this_grid=cross,
                      own_budget=float(budget(delta)),adjoint_fd_error=audit,
                      capacity=capacity.tolist(),coefficients=delta.tolist(),
                      original_moments=obs.tolist(),changed_moments=candidate.tolist())
        data.append(record)
    return data,coefficients


def run(options,root,out,cfg,raw):
    settings = options['joint_time_sections']['canonical_area_shape']
    if settings['clock_indices'][0]!=0 or settings['clock_indices'][-1]!=36 or settings['derivative_budget']>1.e-4:
        raise ValueError('unbound actual motion, endpoint or tube budget')
    modes = [(n,m) for n in range(settings['degree']+1) for m in range(n+1)]
    levels = []
    previous = None
    for nr,na in settings['meshes']:
        rings,height,interpolate = circles.material_positions(cfg,raw,root,nr,na)
        results,previous = report_level(rings,height,interpolate,nr,na,settings,modes,previous)
        levels.append(dict(radial=nr,angular=na,records=results))
        (out/'actual-three-mirror-area-adjoint-shapes.json').write_text(json.dumps(dict(modes=modes,levels=levels),indent=2)+'\n')
        print('ACTUAL T18 NINE ODD WORLD FIELDS AND FULL CANONICAL AREA LOADS',nr,na,
              json.dumps([{k:row[k] for k in ('index','before','after','coarse_controls_on_this_grid','own_budget','adjoint_fd_error')}
                          for row in results]),flush=True)
