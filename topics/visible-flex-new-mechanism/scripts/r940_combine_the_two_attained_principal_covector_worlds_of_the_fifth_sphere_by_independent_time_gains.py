"""Combine two attained coefficient matrices on their restored Cartesian sphere."""

import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack

import r940_rebuild_each_fifth_sphere_inside_its_own_hull_while_solving_for_one_actual_initial_metric_across_all_times as hull


def run(orig, grid, contact, radius, folder, archive, design, modes, knots, times, labels, basis, change):
    names = ('centers', 'widths', 'material_axes', 'material_powers')
    member = 'fifth-sphere-principal-covector-controls-on-the-returned-cubic-center.json'
    source, = archive.rglob(member)
    saved = json.loads(source.read_text())
    for key, expected in zip((*names, 'world_direction_index', 'knots'), (*design, modes, knots)):
        if not np.array_equal(np.asarray(saved[key]), expected):
            raise ValueError(('different restored physical basis', key))
    weights = [np.asarray(saved[key]) for key in ('controls', 'actual_centers_after_exchange')]
    if any(weight.shape != (len(knots), len(design[0])) or np.any(weight[0]) or
           not np.all(np.isfinite(weight)) for weight in weights):
        raise ValueError('incompatible signed world coefficients')
    previous_rows = saved['independent']
    plain, = [row for row in previous_rows if row['gain'] == .25]
    center, = [row for row in previous_rows if row.get('coefficients') == 'actual_centers_after_exchange']
    expected = [[.5630245382295798,1.062028461114525,1.044984066964907,1.002594196903437],
                [.5629229092175199,1.0649559624896723,1.049212575161808,1.0022519545336728]]
    for row, old in zip((plain,center),expected):
        peaks = [max(x[k] for x in row['rows']) for k in hull.keys[:4]]
        if not np.allclose(peaks, old, rtol=0., atol=1.e-11):
            raise ValueError(('incorrect archived physical branch', peaks))
        for rec in row['rows']:
            labels.extend(hull.old.labels(rec))
    clocks = np.unique(np.r_[np.linspace(0.,1.,6), [max(row['rows'], key=lambda x: x[k])['t']
                       for row in (plain, center) for k in hull.keys[:4]]])
    def interpolation(t):
        return np.array([np.interp(t,clocks,eye) for eye in np.eye(len(clocks))])
    def physical(t, q, coef):
        z = orig(t,q)
        if t == 0:
            return z
        a,b = interpolation(t) @ coef
        return z + change(t,basis(q,design),a*weights[0]+b*weights[1])
    rim = np.c_[np.zeros(377),np.arange(377)/377]
    scale = np.array([.0004,.012,.010,.0012])
    proposal = np.zeros((len(clocks),2))
    banks, previous = [], []
    doc = {'parent_archive':16647776343,'source_member':member,'blend_knots':clocks.tolist(),
           'weight_columns':['controls','actual_centers_after_exchange'],'training':[]}
    path = Path(folder)/'fifth-sphere-time-dependent-combination-of-two-attained-principal-worlds.json'
    for turn in range(2):
        q = hull.sec.canonical(grid(18+5*turn,39+12*turn,.317+.241*turn,labels))
        ref = orig(0.,q)
        W = basis(q,design)
        initial_maximum = np.full(4,-np.inf)
        batch = []
        for t in np.unique(np.r_[times,clocks]):
            root = orig(t,q)
            hard = hull.mid.perimeter(orig(t,rim))
            row, aux = hull.old.measured(root,ref,q,t,orig,contact,radius,hard)
            initial_maximum=np.maximum(initial_maximum,[row[k] for k in hull.keys[:4]])
            clock=interpolation(t)
            columns=np.stack([change(t,W,c) for c in weights],axis=1)
            z=root+np.einsum('pkja,k->pja',columns,clock@proposal)
            if turn:
                evaluate=lambda tt,qq:physical(tt,qq,proposal)
                row,aux=hull.old.measured(z,ref,q,t,evaluate,contact,radius,hard)
            labels.extend(hull.old.labels(row))
            A,values,tags=hull.section_rows(z,ref,None,None,None,aux,hard,radius,
                clock,t,separate_feet=True,physical_columns=lambda i:columns[i])
            batch.append((A,values-A@proposal.ravel(),tags))
        for A,intercept,tags in batch:
            banks.append(hstack([A,csr_matrix(scale[tags,None])],format='csr'))
            previous.append(initial_maximum[tags]-intercept)
        cost=np.r_[np.zeros(2*len(clocks)),-1.]
        bounds=[(-.15,.7),(-.15,.7)]*len(clocks)+[(None,None)]
        sol=linprog(cost,A_ub=vstack(banks,format='csr'),b_ub=np.concatenate(previous),
                    bounds=bounds,method='highs')
        if not sol.success:
            raise RuntimeError(sol.message)
        proposal=sol.x[:-1].reshape(-1,2)
        doc['training'].append(dict(parent=initial_maximum.tolist(),margin=sol.x[-1],
                                    coefficients=proposal.tolist()))
        hull.fields.loc.save(path,doc)
        print('TWO RESTORED COEFFICIENT COLUMNS',turn,initial_maximum,sol.x[-1],flush=True)
    del W
    q=hull.sec.canonical(grid(33,71,.843,labels))
    ref=orig(0.,q)
    W=basis(q,design)
    cases=[('parent',np.zeros_like(proposal)),('constant',np.tile([.25,.15],(len(clocks),1))),
           ('half',.5*proposal),('full',proposal)]
    rows=[dict(name=name,blend=c.tolist(),rows=[]) for name,c in cases]
    doc['independent']=rows
    fine_times=np.unique(np.r_[times,clocks,.29*times[:-1]+.71*times[1:],.73*times[:-1]+.27*times[1:]])
    for t in fine_times:
        hard=hull.mid.perimeter(orig(t,rim))
        z=orig(t,q)
        delta=np.stack([change(t,W,c) for c in weights],axis=1)
        for index,(_,c) in enumerate(cases):
            evaluate=lambda tt,qq:physical(tt,qq,c)
            y=z+np.einsum('pkja,k->pja',delta,interpolation(t)@c)
            row,_=hull.old.measured(y,ref,q,t,evaluate,contact,radius,hard)
            rows[index]['rows'].append(row)
        hull.fields.loc.save(path,doc)
    for result in rows:
        print('WHOLE FIFTH SPHERE WITH TWO INDEPENDENT TIME GAINS',result['name'],
              [max(row[k] for row in result['rows']) for k in hull.keys],flush=True)
    return doc
