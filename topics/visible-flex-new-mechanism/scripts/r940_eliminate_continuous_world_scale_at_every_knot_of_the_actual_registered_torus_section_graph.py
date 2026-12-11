"""Continuous scalar normalization on genuine Euclidean chords between registered torus sections."""
import numpy as np
from scipy.spatial.transform import Rotation

from positive_area_edge_scale import squared_limits

DENOMINATOR = 2**35


def values(first, second, nodes):
    delta = second - first
    return np.asarray([squared_limits(first + u*delta) for u in nodes])


def necessary(spectra):
    smallest, largest = spectra.T
    if np.min(smallest) <= 0:
        return 1.
    endpoints = [0, -1]
    return float(max(0., np.max(1.-smallest[endpoints]), np.max(largest[endpoints]-1.),
                     np.max((largest-smallest)/(largest+smallest))))


def normalize(A, B, contact, divisions, threshold):
    """Price a piecewise-affine denominator and retain every exact dyadic coefficient.

    A,B are whitened tangent rows. F,G are the actual registered physical two-jets.
    The sections on the right have already been rotated into the relative pose.
    """
    nodes = np.arange(divisions+1, dtype=float)/divisions
    spectra = values(A, B, nodes)
    smallest, largest = spectra.T
    speed_squared = squared_limits(B-A)[1]
    loss = speed_squared/(4*divisions**2)
    required = necessary(spectra)
    if required >= 1. or loss >= np.min(smallest):
        return dict(lower=required, accepted=False, reason='the lower window needs a finer time mesh')
    if required >= threshold-2.e-7:
        return dict(lower=required, accepted=False, reason='sampled scalar-independent spectral floor')
    contacts = np.asarray([contact(float(s)) for s in nodes])
    if not np.all(np.isfinite(contacts)):
        return dict(lower=required, accepted=False, reason='singular sampled physical section')
    worst = np.max(contacts, axis=1)
    if np.max(worst[[0,-1]]) >= 1.:
        return dict(lower=required, accepted=False, reason='one fixed endpoint fails the geometric margin',
                    endpoint_contacts=worst[[0,-1]].tolist())
    required = max(required, float(np.max(largest*worst**2-1.)))
    # Retain a small numerical margin under the measured geometry, and pay the whole
    # lower-spectrum interpolation loss. Only the prespecified end denominators equal one.
    m = smallest-loss
    guard = 1.+2.e-7
    trial = max(required, float(np.max((largest-m)/(largest+m))),
                float(np.max(guard*largest*worst**2-1.))) + 1.e-8
    if not trial < 1.:
        return dict(lower=required, accepted=False, reason='no subunit trial at this mesh')
    ticks = np.ceil(DENOMINATOR*largest/(1.+trial)).astype(np.int64)
    ticks[[0,-1]] = DENOMINATOR
    q = ticks.astype(float)/DENOMINATOR
    upper = float(np.max(largest/q)-1.)
    lower = float(1.-np.min(m/q))
    actual_sides = [float(1.-np.min(smallest/q)), upper]
    peak = max(lower, upper)
    shapes = contacts*np.sqrt(q)[:,None]
    for j in range(divisions):
        s = (j+.5)/divisions
        h = contact(s)*np.sqrt((q[j]+q[j+1])/2)
        shapes[j] = np.maximum(shapes[j], h)
    geometry_sides = np.max(shapes, axis=0)
    return dict(lower=required, accepted=bool(np.all(geometry_sides < 1.) and np.isfinite(peak)),
                sampled_sides=actual_sides, all_time_site_upper=peak,
                finite_geometry=geometry_sides.tolist(), mesh=divisions, q_ticks=ticks.tolist())


def shortest(incoming, first, last, r, known, failed):
    cost = np.full(len(incoming), np.inf)
    count = np.full(len(incoming), 2**27, dtype=int)
    prev = np.full(len(incoming), -1, dtype=int)
    cost[first] = 0.
    count[first] = 0
    for j in range(first+1, last+1):
        for k, i, floor in incoming[j]:
            if (k,r) in failed:
                continue
            if (k,r) in known:
                floor = max(floor, known[k,r]['lower'])
            test = max(cost[i], floor)
            if (test,count[i]+1) < (cost[j],count[j]):
                prev[j],cost[j],count[j] = k,test,count[i]+1
    if not np.isfinite(cost[last]):
        return None
    path = []
    j = last
    while j != first:
        k = int(prev[j])
        path.append(k)
        j = next(i for idx,i,_ in incoming[j] if idx == k)
    return float(cost[last]),path[::-1]


def search(white, jets, gi, sample, edges, proofs, geometry, fun, threshold, save):
    """Branch over the actual endpoint modes and retain viable closed material movies.

    Floors from station values are numerical diagnostics. Unresolved paths removed
    from this finite search are recorded separately from witnessed exclusions.
    """
    from flint import arb
    incoming = [[] for _ in jets]
    unique = {}
    states = []
    rows = np.asarray(sample)
    for e in edges:
        i,j = e['i'],e['j']
        key = (i,j,tuple(e['q']))
        if key in unique:
            continue
        k = len(states)
        unique[key] = k
        rot = Rotation.from_quat(e['q']).as_matrix()
        floor = necessary(values(white[i][rows], white[j][rows]@rot, (0.,.25,.5,.75,1.)))
        states.append((i,j,e['q']))
        incoming[j].append((k,i,floor))
    radii = {ends:float(np.nextafter(float((arb(p['initial_physical_diameter'])/10).upper()),np.inf))
             for ends,p in proofs.items()}
    known,failed = {},set()
    history = dict(rotation_edges=len(states),selected=False,rounds=[],denominator=DENOMINATOR)
    for _ in range(15):
        options = []
        for ends,radius in radii.items():
            path = shortest(incoming,*ends,radius,known,failed)
            if path is not None:
                options.append((path[0],len(path[1]),*ends,radius,path[1]))
        if not options:
            break
        floor,_,start,end,r,path = min(options, key=lambda x:x[:4])
        record = dict(endpoint_vertices=[start,end],numeric_floor=floor,edges=path)
        history['rounds'].append(record)
        if floor >= threshold-2.e-7:
            save(history)
            break
        for k in path:
            if (k,r) in known:
                continue
            i,j,ticks = states[k]
            R = Rotation.from_quat(ticks).as_matrix()
            F,G=jets[i][gi],jets[j][gi]@R
            contact_cache={}
            def contact(t):
                if t not in contact_cache:
                    contact_cache[t]=geometry((1.-t)*F+t*G,r,fun)
                return contact_cache[t]
            args = (white[i],white[j]@R,contact)
            result = normalize(*args,16,threshold)
            # Refine the time envelope when its remainder obscures a genuine candidate.
            if (result['lower'] < threshold-2.e-7 and
                (not result['accepted'] or result['all_time_site_upper'] >= threshold-2.e-7)):
                result = normalize(*args,32,threshold)
            known[k,r] = result
            if not result['accepted'] or result['lower'] >= threshold-2.e-7:
                break
        bad = [k for k in path if (k,r) in known and not known[k,r]['accepted']]
        if bad:
            k = bad[0]
            failed.add((k,r))
            record['untaken_edge'] = [k,known[k,r]]
            save(history)
            continue
        costly = [k for k in path if (k,r) in known and known[k,r]['lower'] >= threshold-2.e-7]
        if costly:
            record['full_site_floor'] = max(known[k,r]['lower'] for k in costly)
            save(history)
            continue
        upper = max(known[k,r]['all_time_site_upper'] for k in path)
        if upper >= threshold-2.e-7:
            k = max(path, key=lambda a:known[a,r]['all_time_site_upper'])
            failed.add((k,r))
            record['unresolved_edge'] = [k,known[k,r]['lower'],upper]
            save(history)
            continue
        shape = [dict(source_vertex=states[k][0],target_vertex=states[k][1],
                      relative_quaternion=states[k][2],**known[k,r]) for k in path]
        history.update(selected=True,endpoint_vertices=[start,end],all_time_site_upper=upper,
                       geometric_max=np.max([x['finite_geometry'] for x in shape],axis=0).tolist(),
                       relative_poses_and_clock_denominators=shape)
        save(history)
        threshold = upper
        if upper-floor < 2.e-6:
            break
    return history
