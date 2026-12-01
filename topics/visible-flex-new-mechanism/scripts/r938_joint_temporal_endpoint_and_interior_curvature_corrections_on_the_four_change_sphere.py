"""Five actual temporal controls move both endpoints and three interior regions of the returned compact-reference sphere."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack
from r938_marked_positive_angular_area_transport_on_the_actual_compact_sphere import AreaCharts
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_registered_coherent_spatial_jets_and_curvature_and_ordered_contacts import rows


class TimePulses(AreaCharts):
    def __init__(self, raw, parent, design, patches, nodes, pulses):
        super().__init__(raw, parent, design, patches, nodes)
        self.pulses = np.asarray(pulses, dtype=float)
        c, r = self.pulses.T
        if np.any(r <= 0) or np.any(c-r <= 0) or np.any(c+r >= 1):
            raise ValueError('interior C2 time functions must have compact interior support')

    def weights(self, t):
        c, r = self.pulses.T
        return np.r_[super().weights(t), np.maximum(0., 1.-((t-c)/r)**2)**4]


def patches_at_return(four, nodes, radii, limit):
    # Center each new ambient material support after the actually accepted
    # composition. The six-jet basis will subsequently be evaluated on that same chart.
    old = object.__new__(AreaCharts)
    old.nodes = nodes
    old.changes = four['material_changes']
    old.area_cache = {}
    records = four['observations']
    sources = []
    for t in (1., 0., .125, .68, .78):
        group = sorted(records, key=lambda r: abs(r['solver_geometric_time']-t))
        dt = abs(group[0]['solver_geometric_time']-t)
        per_time=[]
        for r in group:
            if abs(r['solver_geometric_time']-t) > dt + 1.e-12:
                break
            per_time.extend([(r['solver_geometric_time'], k) for k in
                             (r['curvature'][1], *r['balls'][1:3], r['gram_peak'][0], r['minimum'][0])])
        sources.append(per_time)
    selected=[e[k] for k in range(max(map(len,sources))) for e in sources if k<len(e)]
    result = []
    points = []
    for t, lab in selected:
        p = old.rechart(chart([tuple(lab)]), t)[0][0,0].copy()
        if any(np.linalg.norm((p-v)/radii) < .36 for v in points):
            continue
        points.append(p)
        result.append(dict(label=list(lab), center=p.tolist(), radii=list(radii),
                           source_geometric_time=t, source='physical curvature, ordered contact or metric peak after 26 material maps'))
        if len(result) >= limit:
            break
    return result


def curvature_product(Y):
    T = Y[:,1:3]
    cross = np.cross(T[:,0], T[:,1])
    area = np.linalg.norm(cross,axis=1)
    if np.any(area<=0.):
        raise ArithmeticError('singular source for the Gauss product')
    ii = np.einsum('nkd,nd->nk',Y[:,3:],cross/area[:,None])
    return (ii[:,0]*ii[:,2]-ii[:,1]**2)/area**2


def actual_product_report(net, packet):
    actual = np.prod(packet['k'],axis=1)
    reference = curvature_product(net.wide)
    def point(i):
        return dict(label=net.prior.labels[i], target_K=float(reference[i]), measured_K=float(actual[i]),
                    scaled_target=float(net.prior.tau**2*reference[i]), scaled_measured=float(net.prior.tau**2*actual[i]))
    return dict(target_abs_peak=point(int(np.argmax(np.abs(reference)))),
                measured_abs_peak=point(int(np.argmax(np.abs(actual)))),
                difference_peak=point(int(np.argmax(np.abs(actual-reference)))))


def solve_joint(nets, times, slots, scale, peaks, trust, nrows, target):
    # Give each selected phase its own three epigraphs, so that an already
    # smaller endpoint contact can still be corrected. Every row uses the
    # actual temporal basis; overlapping pulses also change adjacent phases.
    ns = nets[0].setup[3].shape[2]
    size = 3*ns*len(slots)
    blocks = []
    intercept = []
    families = []
    products = []
    observed = []
    for idx,t in enumerate(times):
        raw = []
        weight = nets[0].motion.weights(t)[slots]
        for net in nets:
            _,packet,tangent = net.observe(t, True)
            products.append(dict(time=t, grid=len(products)%len(nets), **actual_product_report(net,packet)))
            raw.extend(rows(net,t,packet,tangent,nrows))
        local = np.array([max((r[1] for r in raw if r[0]==k), default=0.) for k in range(3)])
        observed.append(local.tolist())
        denominator = np.maximum(local, .08*np.array(peaks))
        for k,val,_,_,J in raw:
            if val < max(.72*local[k],.02*peaks[k]):
                continue
            # Scale the endpoint displacement columns relative to the actual
            # compact diameter margin, while preserving all physical coordinates.
            g = csr_matrix((J/denominator[k]).reshape(1,-1))
            blocks.append(hstack([g*(wi*si) for wi,si in zip(weight,scale,strict=True)],format='csr'))
            intercept.append(val/denominator[k]);families.append(3*idx+k)
    if not blocks:
        return None,dict(reason='no supported rows',products=products)
    A=vstack(blocks,format='csr');A.eliminate_zeros()
    columns=np.unique(A.indices)
    if not len(columns):
        return None,dict(reason='all actual physical columns vanish',products=products)
    A=A[:,columns]
    epi=csr_matrix((-np.ones(len(blocks)),(np.arange(len(blocks)),families)),shape=(len(blocks),3*len(times)))
    matrix=hstack([A,-A,epi],format='csr')
    costs=np.array([2.4,.4,.4] if target==0 else [.5,1.,1.])
    weights=np.tile(costs,len(times))
    result=linprog(np.r_[np.full(2*len(columns),.003),weights],A_ub=matrix,b_ub=-np.array(intercept),
                   bounds=[(0.,trust)]*(2*len(columns))+[(0.,1.025)]*len(weights),method='highs')
    meta=dict(message=result.message,rows=len(blocks),active_columns=len(columns),phase_peaks=observed,
              selected_slots=[int(i) for i in slots],products=products)
    if not result.success:
        return None,meta
    u=np.zeros(size);n=len(columns);u[columns]=result.x[:n]-result.x[n:2*n]
    d=u.reshape(len(slots),ns,3)*np.asarray(scale)[:,None,None]
    meta.update(predicted_normalized=result.x[-len(weights):].tolist(),
                per_slot_max=np.max(np.abs(d),axis=(1,2)).tolist())
    return d,meta
