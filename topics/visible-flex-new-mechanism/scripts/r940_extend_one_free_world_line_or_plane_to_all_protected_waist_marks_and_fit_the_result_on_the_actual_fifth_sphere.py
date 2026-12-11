"""Extend one unknown line or plane coordinate to the whole protected rim.

The finite tests use ordinary positions. They allow independent displacements
at each interior point before a globally integrable physical fit is attempted.
"""
from fractions import Fraction

import numpy as np
from scipy.optimize import lsq_linear
from scipy.sparse import csr_matrix, hstack, vstack
from scipy.sparse.csgraph import dijkstra


def star_dual(offset, squared_budget, axis, plane, iterations=75):
    """Enclose the least maximum squared ball excess by primal and dual values."""
    along = (offset @ axis)[:, None] * axis
    free = offset if plane == 2 else (offset - along if plane else along)
    raw = np.sum(offset * offset, axis=1) - squared_budget
    weights = np.zeros(len(raw))
    weights[np.argmax(raw - np.sum(free * free, axis=1))] = 1.
    for _ in range(iterations):
        shift = weights @ free
        objective = raw - 2. * (free @ shift)
        enter = np.argmax(objective)
        leave = np.argmin(np.where(weights > 0., objective, np.inf))
        improvement = objective[enter] - objective[leave]
        if improvement <= 5.e-13 or enter == leave:
            break
        delta = free[enter] - free[leave]
        limit = weights[leave]
        square = delta @ delta
        step = min(limit, improvement / (2. * square)) if square else limit
        weights[leave] -= step
        weights[enter] += step
    shift = weights @ free
    primal = np.max(raw - 2. * (free @ shift)) + shift @ shift
    dual = weights @ raw - shift @ shift
    return dual, primal, weights, shift


def positive_form(center, anchors, squared_budget, weights, plane):
    """Return the quadratic upper-window form on a common unit axis."""
    weights = weights / weights.sum()
    offsets = anchors - center
    mean = weights @ offsets
    free_budget = weights @ (squared_budget - np.sum(offsets * offsets, axis=1))
    if plane == 2:
        return (free_budget + mean @ mean) * np.eye(3)
    if plane:
        return (free_budget + mean @ mean) * np.eye(3) - np.outer(mean, mean)
    return free_budget * np.eye(3) + np.outer(mean, mean)


def paths_to_center(predecessors, anchor, center):
    path = [int(center)]
    while path[-1] != anchor:
        parent = int(predecessors[anchor, path[-1]])
        if parent < 0 or parent in path:
            raise ArithmeticError('incomplete initial material path')
        path.append(parent)
    return path


def certify_star_combination(material, initial, later, paths, selected, outer, R, plane):
    """Test a finite positive combination for whole coordinate boxes."""
    from flint import arb, ctx
    from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import ar, hull
    ctx.prec = max(168, ctx.prec)
    support = []
    nodes = set()
    for (site, weight), multiplier in zip(selected, outer):
        use = np.flatnonzero(weight > 0.)
        items = []
        for anchor in use:
            chain = paths_to_center(paths, int(anchor), site)
            nodes.update(chain)
            items.append((chain, float(weight[anchor])))
        support.append((site, items, float(multiplier)))
    nodes = sorted(nodes)
    def succeeds(exponent, epsilon):
        rad = ar(0 if exponent is None else Fraction(1, 1 << exponent))
        def boxes(x):
            return {i: [hull(ar(float(z)) - rad, ar(float(z)) + rad) for z in x[i]] for i in nodes}
        p0, pt = boxes(initial), boxes(later)
        r = ar(R)
        k2 = ar((1 + epsilon) / (1 - epsilon))
        matrix = [[arb(0) for j in range(3)] for i in range(3)]
        edges = {}
        for site, items, multiplier in support:
            mean = [arb(0) for _ in range(3)]
            budget = arb(0)
            total = sum((ar(w) for chain, w in items), arb(0))
            for chain, w in items:
                length = arb(0)
                for i, j in zip(chain, chain[1:]):
                    edge = min(i,j), max(i,j)
                    if edge not in edges:
                        chord = sum(((a-b)**2 for a,b in zip(p0[i],p0[j])),arb(0)).sqrt()
                        if not chord < 2*r:
                            return False
                        edges[edge] = 2*r*(chord/(2*r)).asin()
                    length += edges[edge]
                d = [a-b for a,b in zip(pt[chain[-1]],pt[site])]
                scale = ar(w)/total
                budget += scale*(k2*length**2 - sum((v*v for v in d),arb(0)))
                for i in range(3):
                    mean[i] += scale*d[i]
            if plane:
                budget += sum((v*v for v in mean),arb(0))
            for i in range(3):
                for j in range(3):
                    matrix[i][j] += ar(multiplier)*(budget*(i==j) + (0 if plane == 2 else -1 if plane else 1)*mean[i]*mean[j])
        a,b,c = matrix[0]
        _,d,e = matrix[1]
        f = matrix[2][2]
        return bool(a < 0 and a*d-b*b > 0 and a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b < 0)
    ppm = Fraction(1,10**6)
    if not succeeds(None, ppm):
        return None
    exponent = next((i for i in range(10,63) if succeeds(i,ppm)),None)
    a,b = 0, 1<<22
    for _ in range(22):
        m = (a+b)//2
        if succeeds(None,Fraction(m,1<<22)):
            a=m
        else:
            b=m
    return dict(material=material[nodes].tolist(), initial_world=initial[nodes].tolist(),
                later_world=later[nodes].tolist(), original_node_indices=nodes, weighted_paths=support,
                absolute_coordinate_tolerance_exponent=exponent, epsilon_lower=[a,22],
                conditional_on_true_reach_and_both_position_boxes=True)


def evaluate(parent, current, field, coef, limits, times, clocks, axes, radius, common, dual_rows):
    """Use the same attained sphere and its actual upper paths in all tests."""
    count = 31
    angle = (np.arange(count)+.174)/count
    depth = np.array([0.,.024,.052,.102,.186,.31,.47,.67,.84,.955,.99])
    yy, vv = np.meshgrid(depth,angle,indexing='ij')
    material = np.c_[yy.ravel(),vv.ravel()]
    def points(w,t,ids):
        q = material[ids]
        return common(w,float(t),q[:,0],q[:,1])[0]
    ids = np.arange(len(material))
    x0 = points(current,0.,ids)[:,0]
    length = np.linalg.norm(x0[:,None,:]-x0[None,:,:],axis=2)
    link = (length>0) & (length<1.85*radius)
    length[link] = 2*radius*np.arcsin(length[link]/(2*radius))
    length[~link] = 0
    dist, paths = dijkstra(csr_matrix(length),indices=np.arange(count),return_predecessors=True,directed=False)
    interior = np.flatnonzero(np.all(np.isfinite(dist),axis=0)&(ids>=count))
    if not len(interior):
        return dict(unresolved='no interior site with true paths to the full protected rim'), None
    k2 = 1000001/999999
    limits_sq = k2*dist**2
    directions = np.vstack((np.eye(3),np.array([[np.sqrt(1-z*z)*np.cos(i*2.399963),np.sqrt(1-z*z)*np.sin(i*2.399963),z]
                                                for i,z in enumerate((np.arange(41)+.5)/41)])))
    records, fitting, targets, evidence = [], [], [], []
    coeffs = coef.shape[1]
    for j,(t,clock) in enumerate(zip(times[1:],clocks[1:])):
        actual = points(current,t,ids)[:,0]
        anchors = actual[:count]
        row = dict(time=float(t))
        fits = []
        for plane, name in enumerate(('line','plane','arbitrary_center')):
            axis = axes[min(plane,1)][j]
            all_forms, all_weights = [], []
            candidates = []
            max_gap = 0.
            max_primal = -np.inf
            for site in interior:
                offset = anchors-actual[site]
                allowed = limits_sq[:,site]
                dual,primal,w,shift = star_dual(offset,allowed,axis,plane)
                max_gap = max(max_gap,float(primal-dual))
                max_primal = max(max_primal,float(primal))
                if plane < 2 and primal > 0 and np.linalg.norm(shift) > 1.e-8:
                    candidates.append((float(primal),int(site),shift))
                if dual > (-2.e-3 if plane < 2 else 1.e-8):
                    all_forms.append(positive_form(actual[site],anchors,allowed,w,plane))
                    all_weights.append((int(site),w))
            row[name+'_primal_dual_max_gap']=max_gap
            row[name+'_max_upper_excess']=max_primal
            fits += [(max(v,1.e-8),site,shift,name) for v,site,shift in sorted(candidates,key=lambda a:-a[0])[:5]]
            if all_forms:
                if plane < 2:
                    dual=dual_rows(np.stack(all_forms),directions)
                else:
                    values=np.array([m[0,0] for m in all_forms]); index=np.argmin(values)
                    w=np.zeros(len(values)); w[index]=1.
                    dual=values[index],w
                if dual is not None and dual[0]<-1.e-7:
                    use=np.flatnonzero(dual[1]>1.e-9)
                    cert=certify_star_combination(material,x0,actual,paths,[all_weights[i] for i in use],dual[1][use],radius,plane)
                    if cert:
                        cert['quantity']=('one free world coordinate','two free world coordinates','all three free world coordinates')[plane]
                        row[name+'_all_axes_certificate']=cert
                        evidence.append(cert)
        if fits:
            sites=np.array([s for _,s,_,_ in fits])
            delta=field.columns(points(parent,t,sites))[:,0]
            w=np.sqrt(np.array([v for v,_,_,_ in fits])/max(v for v,_,_,_ in fits))
            a=csr_matrix((delta*w[:,None,None]).reshape(-1,coeffs))
            fitting.append(hstack([v*a for v in clock[1:]],format='csr'))
            targets.append((np.array([v for _,_,v,_ in fits])*w[:,None]).ravel())
        records.append(row)
        current.cache.clear()
        parent.cache.clear()
    proposal=None
    if fitting:
        design=vstack(fitting,format='csr')
        rhs=np.concatenate(targets)
        lo=np.maximum((limits[0]-coef)[1:].ravel(),-.06)
        hi=np.minimum((limits[1]-coef)[1:].ravel(),.06)
        use=hi-lo>1.e-13
        if np.any(use):
            sol=lsq_linear(design[:,use],rhs,bounds=(lo[use],hi[use]),lsq_solver='lsmr',tol=2.e-5,lsmr_tol=2.e-5,lsmr_maxiter=100,max_iter=25)
            d=np.zeros_like(coef)
            d[1:].reshape(-1)[use]=sol.x
            if np.linalg.norm(design@d[1:].ravel()-rhs)<np.linalg.norm(rhs)-1.e-10:
                proposal=coef+d
    return dict(whole_waist_anchors=count,connected_interior_sites=len(interior),phases=records,
                initial_enclosure_requests=evidence,full_upper_windows_only=True),proposal
