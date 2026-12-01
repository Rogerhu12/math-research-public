"""Re-enter an accepted nonproportional 65-state annulus and solve the full fixed-peak physical shoulder at its exact height."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import shoulder_dirichlet as shoulder
from shoulder_rim import read_rim,measure

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'tail'),str(HERE.parent/'geometry')]
from q151_annulus import Annulus,R,W,fl,digest,SOURCES
from annulus_lobatto import assemble


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('source','seed','annulus','target','port','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--boundary',type=Path,help='The true, earlier U anchor for the affine near-pole law of this finite annulus.')
    parser.add_argument('--tol',type=float,default=2e-7)
    parser.add_argument('--stride',type=int,default=3)
    parser.add_argument('--max-nodes',type=int,default=3300)
    a=parser.parse_args();target=json.loads(a.target.read_text())
    H=np.array(list(map(float.fromhex,target['target_height_hex'])));alpha=np.array(list(map(float.fromhex,target['coefficients_hex'])))
    beta=float.fromhex(target['peak_hex']);windows=target['macro_windows'];m=len(H)
    if m!=32 or len(alpha)!=13 or len(windows)!=13 or target['H_sha256']!=hashlib.sha256(H.astype('<f8').tobytes()).hexdigest():
        raise ValueError('An exact signed 32-height and 13-window target is required')
    history=json.loads((a.annulus/'history.json').read_text())
    rows={r['field_sha256']:r for r in history if r.get('accepted')}
    found=[]
    for path in sorted(a.annulus.glob('field-*.npz')):
        sha=digest(path)
        if sha not in rows:continue
        with np.load(path) as z:
            if np.array_equal(z['Hphysical'],H) and np.array_equal(z['coefficients'],alpha):
                found.append((path,sha,rows[sha]))
    if not found:raise ValueError('No accepted nonlinear annulus reaches this complete exact macro and height target')
    field,sha,row=found[-1]
    geo_path=field.with_name(field.name.replace('field-','geometry-')).with_suffix('.json')
    geo=json.loads(geo_path.read_text());key=hashlib.sha256(json.dumps(geo,separators=(',',':'),sort_keys=True).encode()).hexdigest()
    with np.load(field) as z:
        x=z['x'];y=z['y'].T;v=z['dy'].T
        if not (z['geometry']==key and z['base_field']==target['base_field_sha256'] and z['R']==R and z['W']==W):
            raise ValueError('The complete physical radial metric or source differs')
        slope=z['slope'];second=z['second']
    if not (row.get('fixed_full_geometry',row.get('metric'))==key and tuple(row['source_sha256'])==SOURCES
            and geo['base_metric']==target['base_metric'] and y.shape==v.shape==(len(x),2*m+1)):
        raise ValueError('Failed to bind the finite state to its accepted complete geometry')
    expected=[[kind,str(Q(str(lo))),str(Q(str(hi))),str(Q(float(c)))] for (kind,lo,hi),c in zip(windows,alpha)]
    rule=geo['macro_affine']
    if not (rule['basis']=='64*s^3*(1-s)^3' and rule['relative_direction']=='minus_frozen_w_times_basis' and rule['windows']==expected
            and row['geometry_file_sha256']==digest(geo_path) and row['target_sha256']==digest(a.target)
            and row['coefficients_hex']==target['coefficients_hex'] and row['target_height_hex']==target['target_height_hex']):
        raise ValueError('The explicit rational radial controls or signed requested field differ')
    port=json.loads(a.port.read_text())
    if not(row['port_sha256']==digest(a.port) and port['graph_sha256']==digest(a.port.with_name('graph.json.gz'))):
        raise ValueError('Different deep zero-height source')
    fl.RO=Q(1,100000);cells=[(Q(l),Q(r),list(map(Q,c))) for l,r,c in geo['log_bernstein']]
    model=Annulus(fl.numerical(cells),H,np.asarray(port['D'][:m]),int(row['angles']))
    background=model.background
    def perturbed(t):
        r,w,A=background(t);wp=A*w/r;change=np.zeros_like(r);changeprime=np.zeros_like(r)
        for (kind,lo,hi),coefficient in zip(windows,alpha):
            if not 1e-5<lo<hi<R:raise ValueError('A macro touches the deep or shoulder collar')
            s=np.clip((r-lo)/(hi-lo),0.,1.)
            b=64*(s*(1-s))**3;bp=192*(s*(1-s))**2*(1-2*s)/(hi-lo)
            if kind=='relative':b,bp=-w*b,-wp*b-w*bp
            elif kind!='absolute':raise ValueError('Unknown physical macro control')
            change+=coefficient*b;changeprime+=coefficient*bp
        ww=w+change
        if np.min(ww)<=0:raise ValueError('The selected physical profile changes orientation')
        return r,ww,r*(wp+changeprime)/ww
    model.background=perturbed
    deep=None;fresh=False
    if a.boundary:
        receipt=json.loads(a.boundary.with_name('return.json').read_text())
        base_anchor=receipt['field']==row['anchor_field_sha256'] and row['native_boundary_sha256']==digest(a.boundary)
        fresh=receipt['field']==sha and receipt['metric']==key
        if not (receipt.get('verified_nonlinear_deep',receipt.get('verified',False)) and receipt['boundary_sha256']==digest(a.boundary)
                and (base_anchor or fresh)):
            raise ValueError('The physical inner affine anchor does not belong to the base field')
        with np.load(a.boundary) as z:
            if z['source_field']!=receipt['field'] or z['geometry']!=receipt['metric']:raise ValueError('The signed native array differs from its receipt')
            model.U0,model.P0,model.J0=z['U'],z['P'],z['J']
        if fresh and not np.array_equal(model.U0,y[0,:m]):raise ValueError('The new deep endpoint is at another microscopic height')
        deep=digest(a.boundary)
    elif row['native_boundary_sha256'] is not None:raise ValueError('A signed finite deep anchor must be provided for this annulus')
    residual,domain=assemble(model,x,np.c_[y,v],1.)
    maximum=float(np.max(abs(residual)))
    if not (maximum<3e-9 and domain>0):raise ArithmeticError('New annulus fails the original node, midpoint or full boundary equations')
    R1,w1,A1=model.background(x[-1:])
    if not (abs(R1[0]-R)<1e-13 and abs(w1[0]-W)<1e-13 and abs(A1[0])<1e-12
            and max(abs(slope-W*y[-1,m:]))<1e-13 and max(abs(second-W/R*(v[-1,m:]+A1[0]*y[-1,m:])))<1e-12):
        raise ArithmeticError('The physical radial boundary values differ from the original field')
    seed=json.loads((a.seed/'summary.json').read_text())
    if not (seed['solver_success'] and seed['fixed'] and seed['peak']==beta
            and (seed['raw_sha256']==target['source_shoulder'] or seed['specification_sha256']==sha)):
        raise ValueError('This step requires the true original shoulder or its same-height accepted refinement, on the fixed exterior metric')
    ann=dict(physical_H=H,metric=np.array(key),slope=slope,second=second,angles=2*np.arange(1,m+1))
    def accepted(f,g,h):
        if (f,g,h)!=(field,geo_path,a.annulus/'history.json'):raise ValueError('Unrecognized annulus source')
        return ann
    shoulder.read_design=accepted
    sys.argv=['shoulder_dirichlet.py','--source',str(a.source),'--packet',str(a.seed),'--design-field',str(field),
              '--design-geometry',str(geo_path),'--design-history',str(a.annulus/'history.json'),'--out',str(a.out),
              '--steps','1','--tol',str(a.tol),'--warm-stride',str(a.stride),'--max-nodes',str(a.max_nodes)]
    shoulder.main()
    packet=a.out/'dirichlet-001'
    if len(H)>24:shoulder.install(a.out/'regular-port-48.json')
    meta,rim=read_rim(a.source.resolve(),packet,ann,4096);result=measure(ann,rim)
    cs=np.asarray(meta['physical_slope'])-slope;c2=np.asarray(meta['physical_second'])-second
    result.update(original_annular_equation_max=maximum,annular_min_domain=float(domain),annular_field=sha,
                  complete_metric=key,annular_geometry_file=digest(geo_path),new_shoulder=meta['raw_sha256'],
                  new_physical=meta['quintic_sha256'],G=meta['axis_support_gap'],q=meta['actual_primary'],peak=meta['peak'],
                  original_shoulder_rms=meta['rms'],original_shoulder_bc=meta['normalized_bc'],
                  nonconstant_slope_max=float(max(abs(cs[1:]))),slope_gap_fourier=cs.tolist(),second_gap_fourier=c2.tolist(),
                  imposed_height_sha256=target['H_sha256'],base_deep_affine_anchor=deep,
                  new_deep_endpoint_evaluated=fresh,scope='Finite original annulus and shoulder roots at a common material height. The receipt records the deep endpoint identity and the actual remaining seam mismatch.')
    shoulder.write(a.out/'joint-readback.json',result)
    print(json.dumps({k:result[k] for k in ('G','q','nonconstant_slope_max','slope_gap','second_gap','original_annular_equation_max')}),flush=True)


if __name__=='__main__':
    main()
