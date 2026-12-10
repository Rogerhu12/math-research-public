"""Reuse the actual near-turn Gram weights to bound the nonzero trace on both caps."""
import json
from pathlib import Path

import numpy as np

import r634_additional_physical_cap_columns as columns
import r634_resolved_cap_pressure_heads as head

forms = head.forms


def first_distance(face, sign, edges, gate):
    # Every nonempty old integration interval has an outer endpoint in this set.
    # Include both bank ends, also at the physical face, to allow extra subdivisions.
    distances = sign * (np.asarray(edges, dtype=float) - face)
    candidates = distances[(distances > 0) & (distances <= gate * 1.001)]
    assert candidates.size
    return max(0., float(np.min(candidates)) - 1e-14)


def trace_data(base, work, side, bank_rows, report, end):
    positive = side == 'north'
    sign = 1 if positive else -1
    pad = 4e-12 if positive else 4e-13
    field, nominal, physical = forms.FILES[side]
    f = forms.get(base, side, '-turn-trials-00.npz', field)
    tag = side[0]
    n = forms.get(base, tag + '_nom', '-model-residual-gram-00.npz', nominal)
    p = forms.get(base, tag + '_weak', '-grams.npz' if positive else '-and-polar.npz', physical)
    nodes = f['nodes']
    face = float(nodes[0] if positive else nodes[-1])
    from r623_remote_positive_trials import FACE
    assert FACE[side] == face
    assert np.array_equal(n['launches'], np.arange(16))
    raw = [v for row, _ in bank_rows for v in row[:2]]
    # These are exactly the P4/model break generators in loop_rows. A superset is safe.
    common = list(nodes) + raw + [face + sign*x for x in (.005997, .06249)]
    common += [7.11 if positive else 4.29]
    dist_m = first_distance(face, sign, common + [face + sign*1e-6], 1e-6)
    clock = base/'candidate.zip'
    if positive:
        dist_g = first_distance(face, sign, common + [face + sign*1e-5], 1e-5)
    elif clock.exists() or (work/'geo').exists():
        if clock.exists():
            with forms.get(base, 'candidate', 'candidate-slot-comparison.npz',
                           '6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6') as original:
                candidate = list(original['nodes'])
        else:
            # The source of candidate-slot-comparison.npz copied nodes.npy verbatim.
            import gzip, hashlib, io
            from r633_new_meridian_native_actions import FULL
            path = head.read(work/'geo','full-material-coefficient-budgets.json.gz',FULL)
            with gzip.open(path,'rt') as src:
                nodes_from_json = np.asarray(json.load(src)['nodes'],dtype='<f8')
            restored = io.BytesIO()
            np.save(restored,nodes_from_json,allow_pickle=False)
            assert hashlib.sha256(restored.getvalue()).hexdigest() == '83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
            candidate = list(nodes_from_json)
        group_path = Path(forms.__file__).resolve().parents[1] / '2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'
        group = json.loads(group_path.read_text())
        assert group['keys'][7:9] == ['wmax','invWmax']
        extra = candidate + list(map(float, group['groups'])) + [4.54, 4.647, face-.02, face-.04]
        dist_g = first_distance(face, sign, common + extra + [face-1e-5], 1e-5)
    else:
        # Missing the old optional southern split list leaves the old southern geometry bound.
        dist_g = 0.
    m2 = n['signedCenterGrams'][1]
    n2 = n['errorGramsOnAbsoluteCoefficients'][1]
    g2 = p['rootAngular'] + p['rootRadius'] if positive else p['slots'][3] + p['radii'][3]
    def diag(table):
        value = np.diag(table)[:16]
        assert np.all(value >= -1e-87)
        return columns.upper(np.sqrt(1.00002*np.maximum(value, 0.) + 1e-90))
    M = diag(m2) + diag(n2)
    G = diag(g2)
    # Derive the new trace price directly, keeping all non-Gram pieces of the
    # native formula. The zero-height energy arm is unchanged.
    j = np.arange(16)
    zeta, fp, mean, trace, delta = ((3.043,.2326,.000004099099,1.235e-9,8.88e-8) if positive
                                     else (1.276,.402,.000035918234,8.147e-8,6.85e-8))
    k = 3*j
    pressure = diag(n['endPressureSquare']) + columns.upper(n['endPressureError'][:16])
    pd = pressure + .451*k
    pdt = 3*771*pressure + 3e5*k + .451*k*k
    thin = 1.2*pad*(3e5*k + 3*k*k + 10*pdt + 2e4*pd + 66 + zeta*pd)
    polar = 1.2/fp*((mean+trace+delta)*abs(p['cutMean'][:16])
                     + (trace+delta)*diag(p['cutOsc']+p['cutOscRadius']))
    m = M*np.sqrt(.05/(pad+dist_m))
    g = G*np.sqrt(.05/(pad+dist_g))
    # Retrieve the separately priced primitive rounding of exactly the literal pressure used.
    free = json.loads(head.read(work/'free','cap-and-wave.json').read_text())[side]
    prior = json.loads(head.read(work/'extra','additional-turn-pressures.json').read_text())[side]
    with np.load(head.read(work/'extra', prior['file'], prior['sha256']), allow_pickle=False) as add:
        assert np.array_equal(add['orders'],j[5:])
        _, b0 = columns.zero_and_trace_costs(side,n,p,j[5:])
        # add['massDual'] was upper(b0 + rnd); this guarded difference bounds rnd.
        remainder = add['massDual'] - b0*(1-1e-10) + 1e-14
        assert np.all(remainder > 0)
    rounding = np.r_[free['primitiveRound'], remainder]
    total = columns.upper(m+g+thin+polar+rounding)
    ids = report['physicalOrders'][end]
    used = [min(old, float(total[a])) if a<16 else old for old,a in zip(report['sourceCosts'][end][1],ids)]
    native_energy = forms.zero_radii(side,n,p,16)
    bulk = diag(np.sum(p['slots'][:3]+p['radii'][:3],axis=0))
    weak = np.max(p['weak'][:,:16],axis=0)
    details = dict(rawEnergy=native_energy.tolist(),bulkEnergy=bulk.tolist(),weakGaussEnergy=weak.tolist(),modelDistance=dist_m,geometryDistance=dist_g,model=m.tolist(),
                   physical=g.tolist(),modelBefore=(M*np.sqrt(.05/pad)).tolist(),
                   physicalBefore=(G*np.sqrt(.05/pad)).tolist(),thin=thin.tolist(),polar=polar.tolist(),
                   rounding=rounding.tolist(),wholeMass=total.tolist(),orders=ids,used=used)
    for data in f,n,p:
        data.close()
    return details


def energy_axes(work, side, end, measured, trace):
    # H is the positive-wing energy bound Lambda+R*I on boundary values.
    # Its diagonals satisfy x_j^2 <= P_jj+R+r_j*x_j+b_j for x_j=sqrt(H_jj).
    def indexes(folder, name):
        return json.loads(head.read(work/folder,name).read_text())[side]
    first = indexes('free','cap-and-wave.json')
    more = indexes('extra','additional-turn-pressures.json')
    last = indexes('last','complete-turn-pressures-16-63.json')
    with np.load(head.read(work/'free',side+'-cap-trial-and-all-primitive.npz')) as five:
        A = five['rootModelFreePressure']
    with np.load(head.read(work/'extra',more['file'],more['sha256'])) as data:
        assert np.array_equal(data['orders'],np.arange(5,16))
        B = data['meanAndCosinePressure']
        er = data['energyDual']
    with np.load(head.read(work/'last',last['file'],last['sha256'])) as data:
        assert np.array_equal(data['orders'],np.arange(16,64))
        C = data['pressure']
        top = max(a.shape[0] for a in (A,B,C))
        full = np.column_stack([np.pad(a,((0,top-len(a)),(0,0))) for a in (A,B,C)])
        P = full[:64]
        r = np.r_[first['energy'],er,data['energyDual']]
        b = np.r_[trace['wholeMass'],data['massDual']]
    # The energy inequality for H uses the whole free pressure. The literal
    # propagated launch, however, uses precisely indices 0 through 128.
    tails = columns.upper(np.linalg.norm(full[129:],axis=0))
    report = json.loads(head.read(work/'fifteen','fifteen-physical-entries.json',
        '469fd7b391f6451b5a442085af665fcc802d95ed5d27d9eaeee09e04ead06c05').read_text())
    ids = report['physicalOrders'][end]
    assert ids == trace['orders']
    orig = report['sourceCosts'][end][1]
    corrected = columns.upper(np.asarray(trace['wholeMass'])+tails[:16])
    trace['literalTail'] = tails[:16].tolist()
    trace['used'] = [min(old,float(corrected[j])) if j<16 else old for j,old in zip(ids,orig)]
    print('LITERAL_PRESSURE_TAIL',side,json.dumps([tails[:16].tolist(),trace['used']]),flush=True)
    assert P.shape == (64,64) and r.shape == b.shape == (64,) and np.all(r>0) and np.all(b>0)
    R = float(head.critical.R[end])
    diag = np.diag(P) + R
    # A positive outward buffer also covers cancellation against R at the mean.
    discr = r*r + 4*(diag+b) + 1e-10*(1+abs(diag)+np.abs(np.diag(P)))
    assert np.min(discr)>0
    x = columns.upper((r+np.sqrt(discr))/2)
    M = np.abs(P) + np.outer(x,r) + b[None,:]
    M = columns.upper(np.minimum(M,M.T))
    gram = np.asarray(measured['form'])
    err = np.asarray(measured['radius'])
    assert gram.shape == err.shape == (16,16)
    M[:16,:16] = np.minimum(M[:16,:16],columns.upper(abs(gram)+err))
    np.fill_diagonal(M,columns.upper(x*x))
    M[range(16),range(16)] = np.minimum(np.diag(M)[:16],columns.upper(R+np.diag(gram)+np.diag(err)+1e-10))
    assert np.all(np.diag(M)>0)
    axes = []
    for k in (16,64):
        for weight in (np.ones(k),(1+3*np.arange(k))**(-.5)):
            # Weighted 2uv <= t*u^2+v^2/t applied to each symmetric cross.
            upper_diag = columns.upper((np.maximum(M[:k,:k],M[:k,:k].T) @ weight)/weight)
            axes.append([float(np.max(upper_diag[i:j+1])) for i,j in zip(head.critical.FREQ,head.critical.ENDS) if j<k])
    print('TRUE_CAP_ENERGY_MAJORANTS',side,json.dumps(dict(diagonal=np.diag(M).tolist(),blocks=axes),separators=(',',':')),flush=True)
    spans = [(a,b+1) for a,b in zip(head.critical.FREQ,head.critical.ENDS) if b<64]
    blocks = np.empty((len(spans),len(spans)))
    for i,(a,end_row) in enumerate(spans):
        for k,(c,d) in enumerate(spans):
            block = M[a:end_row,c:d]
            blocks[i,k] = min(np.linalg.norm(block),np.sqrt(block.sum(0).max()*block.sum(1).max()))
    upper_ends = list(zip(head.critical.FREQ[len(spans):],head.critical.ENDS[len(spans):]))
    cross = np.zeros((len(spans),len(upper_ends)))
    for i,(a,b1) in enumerate(spans):
        for k,(c,d) in enumerate(upper_ends):
            cut = abs(full[c:d+1,a:b1])
            if cut.size:
                cross[i,k] = min(np.linalg.norm(cut),np.sqrt(cut.sum(0).max()*cut.sum(1).max()))
    rlo = columns.upper([np.linalg.norm(r[a:b1]) for a,b1 in spans])
    blo = columns.upper([np.linalg.norm(b[a:b1]) for a,b1 in spans])
    return axes, columns.upper(np.maximum(blocks,blocks.T)), (columns.upper(cross),rlo,blo)


def energy_options(end, r, b, axes):
    tents = np.asarray([float(head.critical.tent(end,j)) for j in head.critical.ENDS])
    opts = []
    for low in axes:
        for tau in (.1,.25,.5,1.,2.,4.,8.,16.):
            E = np.r_[(1+tau)*np.asarray(low),(1+1/tau)*tents[len(low):]]
            for eta in (.1,.25,.5,1.,2.,4.,8.,16.):
                opts.append(np.sqrt((1+eta)*r*r*E + (1+1/eta)*b*b))
    return columns.upper(opts)


def main(base, work, out, reuse_trace=False):
    report_path = head.read(work/'fifteen','fifteen-physical-entries.json',
                           '469fd7b391f6451b5a442085af665fcc802d95ed5d27d9eaeee09e04ead06c05')
    report = json.loads(report_path.read_text())
    previous = json.loads(head.read(work/'local','resolved-cap-pressure-heads.json').read_text())
    assert previous['physicalOrders'] == report['physicalOrders']
    if reuse_trace:
        details = previous['nearTraceBreakdown']
        assert len(details)==2 and all(len(row['used'])==15 for row in details)
    else:
        bounds = {}
        for s in head.critical.SIDES:
            with forms.get(base,s,'-turn-trials-00.npz',forms.FILES[s][0]) as field:
                bounds[s] = (field['nodes'][0], field['nodes'][-1])
        rows, _ = forms.bank_bounds(base,bounds)
        details = [trace_data(base,work,s,rows[s],report,e) for e,s in enumerate(head.critical.SIDES)]
    for side, observed in zip(head.critical.SIDES,details):
        print('NEAR_TRACE_PRESSURE',side,json.dumps(observed,separators=(',',':')),flush=True)
    axes = [energy_axes(work,s,e,previous['head'][e],details[e]) for e,s in enumerate(head.critical.SIDES)]
    off = [v[2] for v in axes]
    tensors = [v[1] for v in axes]
    axes = [v[0] for v in axes]
    tents = [np.array([float(head.critical.tent(e,k)) for k in head.critical.ENDS]) for e in range(2)]
    prev_support = head.supports
    prev_min_pressure = head.price.min_pressure
    support_info = {}
    def supports(end, _, order, measured):
        slot = report['physicalOrders'][end].index(order)
        r = report['sourceCosts'][end][0][slot]
        b = details[end]['used'][slot]
        old = prev_support(end,head.price.groups(end,r,b),order,measured)
        fresh = prev_support(end,energy_options(end,r,b,axes[end]),order,measured)
        table = np.concatenate((old,fresh))
        support_info[id(table)] = (end,r,b)
        return table
    def both_arms(x, options):
        end,r,b = support_info[id(options)]
        H = tensors[end]
        k = len(H)
        head_energy = np.sqrt(x[:k] @ H @ x[:k])
        tail_energy = np.sqrt(np.dot(tents[end][k:],x[k:]**2))
        C,rlo,blo = off[end]
        # Use the retained physical primitive itself on the disjoint high test.
        # The R*I shift has zero off-block action, and every column's complete
        # uncertain boundary contribution still pays its own r and b.
        mix = (x[:k] @ C @ x[k:] + (x[:k] @ rlo)*tail_energy +
               (x[:k] @ blo)*np.linalg.norm(x[k:]))
        energy = np.sqrt(head_energy**2 + tail_energy**2 + 2*min(head_energy*tail_energy,mix))
        direct = columns.upper(r*energy + b*np.linalg.norm(x))
        return min(prev_min_pressure(x,options),direct)
    head.price.min_pressure = both_arms
    head.supports = supports
    head.low_bounds = lambda *_: previous['head']
    head.main(base,work,out)
    path = out/'resolved-cap-pressure-heads.json'
    data = json.loads(path.read_text())
    data['originalSourceCosts'] = data['sourceCosts']
    data['sourceCosts'] = [[report['sourceCosts'][e][0], details[e]['used']] for e in range(2)]
    data['nearTraceBreakdown'] = details
    data['trueEnergyMajorants'] = axes
    data['trueEnergyBlocks'] = [H.tolist() for H in tensors]
    path.write_text(json.dumps(data,sort_keys=True)+'\n')
    for key in ('farPressureVolume','middlePressureVolume','doublePressure'):
        i = ('farPressureVolume','middlePressureVolume','doublePressure').index(key)
        print('NEAR_TRACE_PRICE',key,json.dumps(data['updated'][i],separators=(',',':')),flush=True)

if __name__ == '__main__':
    import sys
    main(*map(Path,sys.argv[1:]))
