"""Measure one backwards physical secant of the fresh 45-dir slope derivative and, optionally, a candidate's aligned component."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

import numpy as np


def digest(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source,'sha256').hexdigest()


def effective(rows):
    frequencies=2*np.arange(1,len(rows))
    t=np.linspace(0,np.pi/2,4097)[:,None]
    return dict(max_abs_coefficient=float(np.max(abs(rows))),
                slope_4097=float(np.max(abs(rows[0]+np.cos(t*frequencies)@rows[1:]))),
                mixed_4097=float(np.max(abs(np.sin(t*frequencies)@(frequencies*rows[1:])))))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('columns','trust-receipt','old-field','old-shoulder','out'):
        ap.add_argument('--'+name,required=True,type=Path)
    ap.add_argument('--target',type=Path)
    args=ap.parse_args()
    receipt=json.loads((args.columns/'receipt.json').read_text());trust=json.loads(args.trust_receipt.read_text())
    mc=args.columns/'macro-columns.npz';old=json.loads((args.old_shoulder/'summary.json').read_text())
    assert digest(mc)==receipt['guard_and_column_packet']==trust.get('source_columns',trust.get('packet'))
    assert digest(args.old_field)=='bce4e536628f2ff41c58597ec440ff1f3730e57ab071a7ae18ff3cb602604f1a'
    assert digest(args.old_shoulder/'state.npz')==old['raw_sha256']=='a17cef96631f95b67a8820847f0e5a667522838d0f5f339a5832d459184da20c'
    assert digest(args.old_shoulder/'physical.npz')==old['quintic_sha256']=='d63dbc011d4b601009eb6177a62ab2cd3ae2d09068bac721212abed61eebf38f'
    with np.load(mc) as p, np.load(args.old_field) as base:
        assert receipt['field']==p['field'].item() and p['metric'].item()==receipt['metric'] and base['geometry'].item()==old['annular_metric']
        assert np.array_equal(base['Hphysical'],old['imposed_height']) and p['inner_boundary'].item()==receipt['true_cut']
        upper,lower=p['actual_shoulder_values'],p['value'];ju,jl=p['actual_shoulder_jacobian'],p['Jphysical']
        m=len(p['physical_H']);rows=[2*m,*range(m)]
        def rat(a):return [F(v) for v in a]
        b=[F(upper[i])-F(lower[i]) for i in rows]; bbefore=[v-F(w) for v,w in zip(rat(old['physical_slope']),base['slope'],strict=True)]
        A=[[-F(v) for v in p['columns'][i]]+[F(u)-F(l) for u,l in zip(ju[i],jl[i],strict=True)] for i in rows]
        z=rat(np.r_[p['coefficient_origin'],p['physical_H']]); zold=rat(np.r_[base['coefficients'],base['Hphysical']])
    delta=[v-w for v,w in zip(z,zold,strict=True)]
    exact_multiply=lambda x: [sum(v*w for v,w in zip(r,x,strict=True)) for r in A]
    ds=exact_multiply(delta); rem=[p-q+s for p,q,s in zip(bbefore,b,ds,strict=True)]
    npvec=lambda x:np.asarray(x,float)
    b,bb,rem=map(npvec,(b,bbefore,rem)); scales=[F(float.fromhex(z)) for z in trust['control_scales_hex']]
    scaled=npvec([v/w for v,w in zip(delta,scales,strict=True)])
    report=dict(center=receipt['field'],old_field=digest(args.old_field),old_shoulder=old['raw_sha256'],packet=digest(mc),
                backward_change=effective(bb-b),fresh_gradient_error_on_backward_secant=effective(rem))
    report.update(actual_old=effective(bb),actual_center=effective(b),known_backward_scaled_inf=float(np.max(abs(scaled))))
    if args.target:
        target=json.loads(args.target.read_text())
        zp=[F(float.fromhex(v)) for v in target['coefficients_hex']+target['target_height_hex']]
        dx=[v-w for v,w in zip(zp,z,strict=True)]
        sx=npvec([v/w for v,w in zip(dx,scales,strict=True)])
        alpha=float((sx@scaled)/(scaled@scaled));orth=sx-alpha*scaled
        linear=b+npvec(exact_multiply(dx));modeled=linear+alpha**2*rem
        report.update(target=digest(args.target),aligned_coefficient=alpha,
                       orthogonal_fraction=float(np.linalg.norm(orth)/np.linalg.norm(sx)),
                       linear_forecast=effective(linear),reference_one_direction_quadratic_forecast=effective(modeled))
    report['scope']='The backward secant uses actual nonlinear slopes at both endpoints. The quadratic term models only the aligned direction in the given trust units; it does not bound any forward nonlinear remainder.'
    args.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps(report))


if __name__=='__main__':
    main()
