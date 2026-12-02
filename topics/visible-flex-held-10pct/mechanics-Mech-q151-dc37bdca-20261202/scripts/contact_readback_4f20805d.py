"""Read numerical energies and material strains from fixed q151 contact coefficients.

Run with --cycle DIR --states FILE --cache DIR --out readback.json. The native
FreeShell defines the coefficient basis; new samples do not renormalize it.
Use --summary-only --cycle cycle.json --out trace.csv to export the saved trace.
"""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
from types import ModuleType

import numpy as np
import free_shell_4f20805d as current_shell
from phase_enrichment_4f20805d import phase_angles, sampler_audit
from q151_ritz import NU, L, R, forms


FACES = ('middle','exterior','interior')


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


DEFAULT_SHELL_SHA = sha(Path(current_shell.__file__))


def model_class(cycle, scriptdir, frozen=None):
    """Load the recorded numerical source version when a frozen module is given."""
    shell_name = 'free_shell_4f20805d.py'
    recorded = cycle.get('model_source_sha256',{})
    hashes = {name:sha(scriptdir/name) for name in ('q151_ritz.py','q151_geometry.py','ritz_tangent.py')}
    hashes[shell_name] = DEFAULT_SHELL_SHA
    cls = current_shell.FreeShell
    if frozen is not None:
        source = Path(frozen).read_bytes()
        actual = hashlib.sha256(source).hexdigest()
        if actual != recorded.get(shell_name):
            raise ValueError('Frozen FreeShell differs from the coefficient producer')
        module = ModuleType('q151_frozen_free_shell_'+actual[:16])
        module.__file__ = str(frozen)
        exec(compile(source,str(frozen),'exec'),module.__dict__)
        cls,hashes[shell_name] = module.FreeShell,actual
    for name,value in hashes.items():
        if (frozen is not None or name in recorded) and recorded.get(name)!=value:
            raise ValueError('Native coefficient basis source mismatch: '+name)
    return cls,hashes


def trace_csv(data, path):
    rows = []
    for group in ('states','releases'):
        for i, state in enumerate(data[group]):
            row = dict(group=group,index_in_group=i)
            row.update({k:v for k,v in state.items() if isinstance(v,(int,float,str,bool)) or v is None})
            for j, finger in enumerate(state.get('fingers',[])):
                label = 'plus_' if j==0 else 'minus_'
                row.update({label+k:v for k,v in finger.items() if isinstance(v,(float,int))})
                row.update({label+'peak_'+k:v for k,v in finger.get('peak_material',{}).items()})
            rows.append(row)
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='') as file:
        writer = csv.DictWriter(file,fieldnames=list(dict.fromkeys(k for row in rows for k in row)))
        writer.writeheader()
        writer.writerows(rows)


def selected(spec, n):
    if spec is None or spec=='all':
        return list(range(n))
    if spec=='none':
        return []
    items = list(dict.fromkeys(int(x) for x in spec.split(',')))
    if any(i<0 or i>=n for i in items):
        raise ValueError('Requested index is outside the saved group')
    return items


def inputs(path, cycle, which, release_which):
    states = []
    with np.load(path,allow_pickle=False) as z:
        if 'metadata' in z:
            meta = json.loads(z['metadata'].item())
            if meta['parameters']!=cycle['parameters'] or meta['states']!=cycle['states'] or meta['releases']!=cycle['releases']:
                raise ValueError('Cycle JSON and coefficient checkpoint describe different states')
        n = len(cycle['states'])
        size = cycle['n_shell_dofs']
        if z['x'].shape!=(n,size) or z['d'].shape!=(n,2):
            raise ValueError('Loaded coefficient dimensions disagree with cycle')
        if not np.allclose(z['theta_deg'],[r['theta_deg'] for r in cycle['states']],atol=1e-9,rtol=0):
            raise ValueError('Loaded coefficient angles disagree with cycle')
        arrays = [('loaded',cycle['states'],z['x'],z['d'],which)]
        nrel = len(cycle['releases'])
        have = 'release_x' in z
        if have:
            rr = cycle['releases']
            if (z['release_x'].shape!=(nrel,size) or z['release_d'].shape!=(nrel,2)
                    or z['release_hand'].tolist()!=[r['release'] for r in rr]
                    or z['release_from_index'].tolist()!=[r['from_index'] for r in rr]):
                raise ValueError('Release coefficients do not match their saved source states')
            arrays.append(('release',rr,z['release_x'],z['release_d'],release_which))
        elif release_which not in (None,'none') and nrel:
            raise ValueError('The legacy checkpoint contains no release coefficients')
        for kind, rows, x, d, spec in arrays:
            for i in selected(spec,len(rows)):
                if not np.isfinite(x[i]).all() or not np.isfinite(d[i]).all():
                    raise ValueError('Nonfinite stored coefficients')
                states.append((kind,i,rows[i],x[i],d[i]))
    if not states:
        raise ValueError('No saved states were selected')
    return states, nrel if not have else 0


def quadrature(extent,n,order,knots=None):
    edges = np.linspace(0,extent,n+1)
    if knots is not None:
        edges = np.unique(np.r_[edges, np.clip(knots,0,extent)])
    t,w = np.polynomial.legendre.leggauss(order)
    width = np.diff(edges)[:,None]
    return ((edges[:-1,None]+width*(1+t)/2).ravel(),(width*w/2).ravel(),len(edges)-1)


class Sample:
    """Natural metric and physical-face sign on one material chart block."""
    def __init__(self,shell,chart,side,q,u,compressed=False):
        self.chart,self.side,self.q,self.u = chart,side,q,u
        if compressed:
            from stored_field_4f20805d import StoredChart
            self.field = StoredChart(shell,chart,q,u,side)
            natural = self.field.reference
        else:
            self.field = shell.sample(chart,q,u,side)
            natural = self.field.grid.y0
        self.a,self.b,_,self.jac = forms(natural)
        a,c,b = self.a
        # A^{-1}=T T^t. T^t e T is symmetric and has the physical principal strains.
        self.t11 = np.sqrt(b)/self.jac
        self.t21 = -c/(np.sqrt(b)*self.jac)
        self.t22 = 1/np.sqrt(b)
        self.offset = (-side if chart=='shoulder' else side)*shell.h/2

    def components(self,delta):
        p,s,t = delta
        return (self.t11**2*p+2*self.t11*self.t21*s+self.t21**2*t,
                self.t22*(self.t11*s+self.t21*t),self.t22**2*t)

    def evaluate(self,shell,x,output,label,area=None):
        a,b,_,_ = forms(self.field.jets(x))
        e = np.asarray(self.components([(a1-a0)/2 for a1,a0 in zip(a,self.a)]))
        k = np.asarray(self.components([b1-b0 for b1,b0 in zip(b,self.b)]))
        if area is not None:
            for tensor,mod,key in ((e,shell.Cm,'membrane_J'),(k,shell.Cb,'bending_J')):
                p,s,t = tensor
                square = (1-NU)*(p*p+2*s*s+t*t)+NU*(p+t)**2
                output[key] += float(np.sum(area*mod*square)/1000)
        for face,tensor in zip(FACES,(e,e-self.offset*k,e+self.offset*k)):
            p,s,t = tensor
            middle = (p+t)/2
            radius = np.hypot((p-t)/2,s)
            for key,values,fn in (('min',middle-radius,np.argmin),('max',middle+radius,np.argmax)):
                i,j = np.unravel_index(fn(values),values.shape)
                value = float(values[i,j])
                field = face+'_'+key
                if label not in ('quadrature',) and not label.startswith('hotspot zoom'):
                    region = output['regional_strains'].setdefault(label,{})
                    old = region.get(field)
                    if old is None or (value<old if key=='min' else value>old):
                        region[field] = value
                prev = output['extrema'].get(field)
                if prev is None or (value<prev['strain'] if key=='min' else value>prev['strain']):
                    output['extrema'][field] = dict(strain=value,chart=self.chart,side=self.side,
                        q=float(self.q[i]),u_rad=float(self.u[j]%(2*np.pi)),sample=label)


def audit_level(shell,states,nr,nt,order,source_knots,polish,multiplier,stored_fields=None):
    result = [dict(membrane_J=0.,bending_J=0.,extrema={},regional_strains={}) for _ in states]
    compressed = stored_fields is not None
    values = stored_fields if compressed else [s[3] for s in states]
    if len(values)!=len(states):
        raise ValueError('Number of stored coefficients differs from the requested states')
    geom = shell._geom
    u = np.arange(nt)*2*np.pi/nt
    info = dict(nr=nr,nt=nt,gauss_order=order,area_mm2=0.,charts={},hotspot_rounds=polish)
    for chart,extent in (('shoulder',L),('cap',R)):
        panels = nr if chart=='shoulder' else max(2,round(nr*R/L))
        q,w,n = quadrature(extent,panels,order,geom.data['knots'] if source_knots and chart=='shoulder' else None)
        info['charts'][chart] = dict(panels=n,gauss_stations=len(q),sum_radial_weights=float(w.sum()),
                                     min_positive_quadrature_q=float(q.min()))
        # Boundary bands have zero quadrature weight. At the pole the angular chart is singular.
        offsets = np.linspace(0.,.02*extent,4*multiplier+1)
        boundary = [(chart+' side of seam',extent-offsets[::-1])]
        if chart=='shoulder':
            boundary.append(('equator',offsets))
        else:
            boundary.append(('near pole',np.linspace(1.e-4*extent,.02*extent,4*multiplier+1)))
        for side in (1,-1):
            for start in range(0,len(q),8):
                sl = slice(start,start+8)
                sample = Sample(shell,chart,side,q[sl],u,compressed)
                area = sample.jac*w[sl,None]*(2*np.pi/nt)
                info['area_mm2'] += float(np.sum(area))
                for j,x in enumerate(values):
                    sample.evaluate(shell,x,result[j],'quadrature',area)
            for label,band in boundary:
                sample = Sample(shell,chart,side,band,u,compressed)
                for j,x in enumerate(values):
                    sample.evaluate(shell,x,result[j],label)
    for j,(_,_,row,_,_) in enumerate(states):
        x = values[j]
        # Recheck both sides near a contact footprint that approaches the equator.
        for number,finger in enumerate(row.get('fingers',[])):
            hit = finger.get('peak_material')
            if hit is None:
                continue
            chart = hit['chart']
            extent = L if chart=='shoulder' else R
            span_q = .075
            qq = np.unique(np.clip(hit['q']+np.linspace(-span_q,span_q,8*multiplier+1),0,extent))
            if chart=='cap':
                qq = qq[qq>0]
            uu = hit['u']+np.deg2rad(np.linspace(-5,5,12*multiplier+1))
            sides = (1,-1) if chart=='shoulder' and hit['q']<span_q else (hit['side'],)
            for side in sides:
                region = ('plus','minus')[number]+' contact neighborhood'
                Sample(shell,chart,side,qq,uu,compressed).evaluate(shell,x,result[j],region)
        for step in range(polish):
            hits = {(h['chart'],h['side'],h['q'],h['u_rad']) for h in result[j]['extrema'].values()}
            for chart,side,q0,u0 in sorted(hits):
                extent = L if chart=='shoulder' else R
                gap = L/nr/(4**step)
                qq = np.unique(np.clip(q0+np.linspace(-gap,gap,9),0,extent))
                if chart=='cap':
                    qq = qq[qq>0]
                uu = u0+np.linspace(-2*np.pi/nt,2*np.pi/nt,9)/(4**step)
                Sample(shell,chart,side,qq,uu,compressed).evaluate(shell,x,result[j],'hotspot zoom '+str(step+1))
        result[j]['shell_J'] = result[j]['membrane_J']+result[j]['bending_J']
    return info,result


def compare(a,b):
    tests = {}
    for key in ['membrane_J','bending_J','shell_J',*a['extrema']]:
        left,right = ((a[key],b[key]) if key.endswith('_J') else
                      (a['extrema'][key]['strain'],b['extrema'][key]['strain']))
        scale = max(abs(left),abs(right))
        floor = 1.e-6 if key.endswith('_J') else 2.e-5
        diff = abs(left-right)
        tests[key] = dict(coarse=left,fine=right,absolute_difference=diff,
            relative_difference=diff/scale if scale>floor else None,quiet_floor=floor,
            passes=bool(diff<= (floor if scale<=floor else .02*scale)))
    return tests


def regions(a,b):
    tests = {}
    for label, values in a['regional_strains'].items():
        fine = b['regional_strains'][label]
        comparisons = {}
        for name, left in values.items():
            right = fine[name]
            scale = max(abs(left),abs(right))
            diff = abs(left-right)
            comparisons[name] = {'absolute_difference':diff,'relative_difference':diff/scale if scale>2.e-5 else None,
                                 'passes':bool(diff<=(.02*scale if scale>2.e-5 else 2.e-5))}
        tests[label] = comparisons
    return tests


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cycle',type=Path,required=True)
    p.add_argument('--states',type=Path)
    p.add_argument('--cache',type=Path)
    p.add_argument('--grid-dir',type=Path)
    p.add_argument('--frozen-free-shell',type=Path,help='original source module, verified against the saved cycle')
    p.add_argument('--compressed-fields',action='store_true',help='compare each fixed field to the original sampler before using the faster chart evaluator')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--summary-only',action='store_true')
    p.add_argument('--readback-csv',type=Path,help='compact fine-level energies, extrema and coordinates per state')
    p.add_argument('--nr',type=int,default=16,help='coarse shoulder panel count; fine doubles')
    p.add_argument('--nt',type=int,default=64,help='coarse angular count; fine doubles')
    p.add_argument('--order',type=int,default=4)
    p.add_argument('--source-knots',action='store_true',help='also split at each original shoulder spline knot')
    p.add_argument('--hotspot-rounds',type=int,default=1,help='bounded local material-coordinate zooms per peak and level')
    p.add_argument('--indices',help='loaded indices separated by commas, all, or none')
    p.add_argument('--release-indices',help='release indices separated by commas, all, or none')
    args = p.parse_args()
    cycle_path = args.cycle/'cycle.json' if args.cycle.is_dir() else args.cycle
    cycle = json.loads(cycle_path.read_text())
    if args.summary_only:
        trace_csv(cycle,args.out)
        return
    if args.cache is None or min(args.nr,args.nt,args.order)<1 or args.hotspot_rounds<0:
        p.error('Dense readback requires --cache and positive quadrature counts')
    archive = args.states or cycle_path.with_name('states.npz')
    states,missing = inputs(archive,cycle,args.indices,args.release_indices)
    par = cycle['parameters']
    scriptdir = Path(__file__).resolve().parent
    shell_class,sources = model_class(cycle,scriptdir,args.frozen_free_shell)
    for name in (Path(__file__).name,'phase_enrichment_4f20805d.py'):
        sources[name] = sha(scriptdir/name)
    family_step=float(par.get('family_step_deg',15.))
    shell = shell_class(args.cache,par['nr'],par['nt'],par['K'],par['M'],par['h'],
                      angles=phase_angles(family_step),grid_dir=args.grid_dir)
    phase_map=sampler_audit(shell)
    if 'raw_angles_deg' in cycle and list(shell.angles)!=cycle['raw_angles_deg']:
        raise ValueError('Saved family enrichment list differs')
    # Initialize the exact source geometry once; no equilibrium solver is called.
    shell.sample('shoulder',np.array([0.]),np.array([0.]),1)
    if shell.size!=cycle['n_shell_dofs']:
        raise ValueError('Native coefficient count disagrees with cycle')
    stored,checks = None,None
    if args.compressed_fields:
        from stored_field_4f20805d import prepare_fields
        sources['stored_field_4f20805d.py'] = sha(scriptdir/'stored_field_4f20805d.py')
        stored,checks = prepare_fields(shell,[s[3] for s in states])
    levels = []
    for mul in (1,2):
        levels.append(audit_level(shell,states,mul*args.nr,mul*args.nt,args.order,args.source_knots,args.hotspot_rounds,mul,stored))
    records = []
    for j,(kind,index,row,x,d) in enumerate(states):
        a,b = levels[0][1][j],levels[1][1][j]
        metrics = compare(a,b)
        regional = regions(a,b)
        records.append(dict(group=kind,index=index,release=row.get('release'),from_index=row.get('from_index'),
              fixed_field_transfer=checks[j] if checks is not None else None,
              theta_deg=row['theta_deg'],coefficient_raw_sha256=hashlib.sha256(x.tobytes()).hexdigest(),
              finger_travel_mm=d.tolist(),native_membrane_J=row['membrane_J'],native_bending_J=row['bending_J'],
              coarse=a,fine=b,comparison=metrics,regional_comparison=regional,
              passes_global_discrete_2pct=all(t['passes'] for t in metrics.values()),
              passes_discrete_2pct=all(t['passes'] for t in metrics.values()) and
                   all(t['passes'] for block in regional.values() for t in block.values())))
    payload = dict(compressed_fields_requested=args.compressed_fields,independent_phase_basis=phase_map,raw_angles_deg=list(shell.angles),cycle_sha256=sha(cycle_path),state_archive_sha256=sha(archive),scripts_sha256=sources,
        geometry_inputs_sha256={key:sha(args.cache/key) for key in
            ('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')},
        native_grid={k:par[k] for k in ('nr','nt','K','M','h')},source_knots=args.source_knots,
        quadrature='Gauss-Legendre meridian × equal-weight periodic material angle; natural midsurface jacobian',
        regional_search=dict(contact_halfwidth_q=.075,contact_halfwidth_u_deg=5.,boundary_width_chart_fraction=.02,
                             min_near_pole_ring_fraction=.0001),
        area_units='mm^2',energy_units='J',strain_units='dimensionless',pole_endpoint_excluded=True,
        unavailable_legacy_release_states=missing,levels=[lev[0] for lev in levels],records=records)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    tmp = args.out.with_suffix(args.out.suffix+'.tmp')
    content = (json.dumps(payload,indent=2,allow_nan=False)+'\n').encode()
    tmp.write_bytes(gzip.compress(content,mtime=0) if args.out.suffix=='.gz' else content)
    tmp.replace(args.out)
    if args.readback_csv:
        flat = []
        for rec in records:
            row = {k:rec[k] for k in ('group','index','release','from_index','theta_deg','passes_discrete_2pct')}
            row.update({k:rec['fine'][k] for k in ('membrane_J','bending_J','shell_J')})
            for key,hit in rec['fine']['extrema'].items():
                row.update({key+'_'+k:v for k,v in hit.items()})
            flat.append(row)
        args.readback_csv.parent.mkdir(parents=True,exist_ok=True)
        with args.readback_csv.open('w',newline='') as stream:
            writer = csv.DictWriter(stream,fieldnames=list(flat[0]))
            writer.writeheader()
            writer.writerows(flat)


if __name__=='__main__':
    main()
