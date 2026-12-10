"""Price the retained solution across the seventeen members of the true held support."""
import argparse
import gzip
import json
from pathlib import Path

import numpy as np

from material_terminal_all_radial_recovery import held_jets
from r633_full_critical_source import GEOMETRY, verified
from r633_height_kernel_observations import seven_height_data
from r633_original_material_moment_data import LD, SM, UP, known, one, radial_weights
from r633_projected_primitive_cells import price as energy_price
from r633_saved_height_covariances import seven_originals
from r633_wiener_radial_products import bank_prices, polynomial_data, price, supplemental_data

ETA = LD('6.844603e-14')
XI = {True: LD('1.879753e-8'), False: LD('1.729374e-8')}
SUPPORT = tuple(range(3142,3159))


def metric_force(row, gamma, first, second):
    """Nonnegative radial and value sources before multiplication by w^-2."""
    g,b = row['G'],row['B']
    w,iw,J,K = [LD(g[k])*UP for k in ('w','iw','J','K')]
    W = LD(g['W'])/UP
    X = LD(b['X'])*UP+LD('.010301')
    C = LD(b['C'])*UP+LD('.00001001')
    M = LD(b['M'])*UP+LD('.00001801')
    radial = second/np.sqrt(W)+first*J*w*(LD('1.54')*X+LD('.72')*M)
    value = first*J*w*(LD('1.54')*C+LD('.72')*M)+2*gamma*w*w*J*(X+C+2*K*LD('2.23'))
    rel = gamma*(1+6*LD('2.23')/W)
    rel += int(g['chi'])*(2*gamma*(1+1/LD('.242'))+first*iw*LD('1.54')/LD('.242'))
    return radial+value+w*w*J*rel*(LD(row['F'][1])*UP)


def scalar_source_envelope(row, xi):
    """Majorize the sum of both true metric sources for the unheld scalar equation."""
    g = row['G']
    if not (g['shell'] and g['active'] and g['chi']):
        raise ValueError('wrong original compact support')
    lam = LD(7)/2048
    gamma = ETA*LD(g['g'])*UP
    first = ETA*LD('24.2')
    second = ETA*2502*(LD(g['w'])*UP)**2
    pulse = (xi*lam**2,xi*lam,xi)
    physical = metric_force(row,gamma+pulse[0],first+pulse[1],second+pulse[2])*UP+SM
    extra = metric_force(row,*pulse)*UP+SM
    # The registered kernels depend on the three input rates only through their
    # sum metric_force. Increase its zeroth-order coefficient, leaving every
    # material multiplier and every original observation unchanged. The resulting
    # comparison data are never used for the actual bank, graph or physical jets.
    gain = ETA*metric_force(row,LD(1),LD(0),LD(0))/UP-SM
    if gain <= 0: raise ArithmeticError('no positive metric majorant')
    scale = (LD(g['g'])+(extra+8*(UP-1)*physical+SM)/gain)*UP+SM
    data = dict(row,G=dict(g,g=scale,shell=False))
    charged = metric_force(data,ETA*scale*UP,first,second)/UP-SM
    if not charged >= physical: raise ArithmeticError('unpaid metric source')
    return data,[float(physical),float(charged)]


def run(root,graphs,out,source_fields=known):
    geo = json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    if tuple(i for i,r in enumerate(geo['rows']) if r['G']['shell']) != SUPPORT:
        raise ValueError('different compact shell')
    with np.load(one(root,'closed-material-low-flux-profile.npz')) as f:
        nodes=f['nodes']
        old,change,high=[f[k].astype(LD)*UP for k in ('heldOriginal','lowChange','closedHigh')]
    if not np.array_equal(nodes,geo['nodes']): raise ValueError('different physical nodes')
    ws,rw = [np.asarray(v,dtype=LD) for v in radial_weights()]
    shape=polynomial_data()
    rows=[]
    for i in SUPPORT:
        interval=nodes[i:i+2]
        row=geo['rows'][i]
        g,b=row['G'],row['B']
        gd=dict(g,iw=max(g['iw'],b['iw']),u=max(g['u'],b['u']),w=max(g['w'],b['w']))
        unit=np.asarray(held_jets(0.,gd,1.),dtype=LD)*UP+SM
        measured=(old[i]+change[i]+high[i])*UP+SM
        bank=bank_prices(root,interval,g)
        def fields(cell,ends,weights):
            return source_fields(root,cell,ends,weights)
        m,_,_=seven_originals(graphs/f'graph--1-{i}.npz',graphs/f'graph-1-{i}.npz',i,ws,rw,fields)
        if not np.array_equal(m['nodes'],interval): raise ValueError('unmatched compact geometry')
        data,sh=seven_height_data(m,shape)
        kernel=price
        try: data['pulse'],data['multipliers']=supplemental_data(root,i,interval,g)
        except ValueError as exc:
            if str(exc)!='incomplete Wiener inverse for an original radial coefficient': raise
            kernel=energy_price
        checks=[]
        for full in (True,False):
            xi=XI[full]
            envelope,checked=scalar_source_envelope(row,xi)
            # The observed B4 scalar is unheld. The old suprema include the
            # physical held field. The full previous unheld bound therefore adds
            # xi_total*unit once, and the change prior adds xi_change*unit once.
            increment=(change[i]+xi*unit)*UP+SM
            explicit=(high[i]+xi*unit)*UP+SM
            bound,_=kernel(data,envelope,old[i],increment,explicit,bank,sh,full)
            measured=np.minimum(measured,bound)
            checks.append(checked)
        values=(measured.astype(float)*(1+1e-11)).tolist()
        if len(values)!=8 or any(not np.isfinite(x) or x<=0 for x in values):
            raise ValueError('invalid compact jet')
        rows.append(dict(cell=i,physical=values,passed=max(values)<.001,metricForceChecks=checks,
                         inverse='Wiener' if kernel is price else 'angular energy'))
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_text(json.dumps(rows,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
    print('COMPACT_MATERIAL_CELLS',len(rows),sum(r['passed'] for r in rows),
          [(r['cell'],max(r['physical'])) for r in rows],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('input','graphs','out'): p.add_argument(key,type=Path)
    args=p.parse_args()
    run(args.input,args.graphs,args.out)
