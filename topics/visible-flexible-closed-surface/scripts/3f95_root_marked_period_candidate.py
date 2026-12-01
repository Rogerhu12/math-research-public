"""Produce a literal physical period-gradient candidate; this is not acceptance."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace

import numpy as np


def module(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def digest(a):
    return hashlib.sha256(np.ascontiguousarray(a, dtype='<f8').tobytes()).hexdigest()


def layouts(f):
    s, B = f.space, f.basis
    layouts = []
    for nr, nu, nt, off in ((7, 67, 3, .5), (12, 80, 5, .231),
                            (18, 92, 7, .137), (24, 98, 9, .137)):
        marks = np.concatenate([a+np.array([-.003,-.0015,0,.0015,.003])
                                for a in 2*np.pi*np.arange(3)/3])
        u = np.unique(np.mod(np.r_[2*np.pi*(np.arange(nu)+off)/nu,
            marks, getattr(s.parent, 'material_angular_nodes', ())], 2*np.pi))
        h = (np.linspace(0, s.time_endpoint, nt) if off == .5 else
             np.unique(np.r_[0., s.time_endpoint,
                 s.time_endpoint*(np.arange(nt-1)+off)/(nt-1)]))
        native = getattr(s.parent, 'material_radial_nodes', {})
        blocks = [(j, np.unique(np.r_[B.radial_points(s.m,j,nr,off),
                    native.get(j,())])) for j in range(6)]
        labels = [(j, float(x)) for j, xx in blocks for x in xx]
        layouts.append(SimpleNamespace(h=h,u=u,blocks=blocks,labels=labels))
    return layouts


def retained_minimum(f, grids, rays):
    caches = []
    for grid in grids:
        caches.append(np.concatenate([f.six(j, x, grid.u, 0.)
                                     for j, x in grid.blocks], axis=1))
    margins = []
    for ig, ih, ix, iu, sign, p, q, floor in rays:
        assert ih == 0
        six = caches[int(ig)][:, int(ix), int(iu), :]
        _, V, U, A, M, D = six
        normal = -np.cross(V,U)
        normal /= np.linalg.norm(normal)
        tangent = p*V+q*U
        second = p*p*A+2*p*q*M+q*q*D
        margins.append(sign*np.dot(normal,second)/np.dot(tangent,tangent)-floor)
    return float(min(margins))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--base',type=Path,required=True)
    p.add_argument('--adjoint',type=Path,required=True)
    p.add_argument('--adjoint-report',type=Path,required=True)
    p.add_argument('--retained',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--source-dir',type=Path,required=True)
    p.add_argument('--native-factory',type=Path,required=True)
    p.add_argument('--native',type=Path,required=True)
    p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--fraction',type=float,default=1.)
    o=p.parse_args()
    adj=module(Path(__file__).with_name('3f95_root_marked_period_shape_adjoint.py'))
    period=module(o.source_dir/'3f95_r262_conformal_period_energies.py')
    factory=module(o.source_dir/'3f95_r262_frozen_discovery_family.py')
    mean=module(o.source_dir/'3f95_r262_positive_branch_mean.py')
    with np.load(o.base,allow_pickle=False) as z: original={k:z[k].copy() for k in z.files}
    with np.load(o.adjoint,allow_pickle=False) as z:
        gradient=z['gradient'].copy();assert str(z['coefficients'])==digest(original['c'])
    report=json.loads(o.adjoint_report.read_text().splitlines()[-1])
    assert report['coefficients']==digest(original['c']) and not report['determinant_normalized']
    value=report['period_discrepancy']
    direction=-value/float(np.vdot(gradient,gradient))*gradient
    controls=original['c']+o.fraction*direction
    o.out.mkdir(parents=True,exist_ok=True)
    child=o.out/'candidate.npz'
    with child.with_suffix('.partial').open('wb') as out:
        np.savez_compressed(out,**{**original,'c':controls,
            'period_trial_parent':digest(original['c']),
            'period_trial_direction':digest(direction),'period_trial_fraction':o.fraction,
            'period_trial_status':'candidate, full physical checks required'})
    child.with_suffix('.partial').replace(child)
    with np.load(o.retained,allow_pickle=False) as z:
        rays=z['retained'].copy();grid_sha=str(z['grid_sha'])
    with tempfile.TemporaryDirectory(prefix='period-candidate-') as tmp:
        argv=sys.argv;sys.argv=[*argv,'--out',tmp]
        try:
            f=factory.load_family(o.native_factory,child,o.reference,o.native,
                                  o.native,o.reference)
        finally:sys.argv=argv
        grids=layouts(f);assert mean.grid_signature(grids)==grid_sha
        margin=retained_minimum(f,grids,rays)
        rule=period.Rule(report['radial'],report['angles'],report['degree'],report['quadrature'])
        _,Hs,residuals=adj.solve_pair(period,f,report['phases'],report['shifts'],rule)
        new_value=adj.discrepancy(*Hs)[0]
    np.savez(o.out/'direction.npz',base=digest(original['c']),direction=direction.ravel(),
        direction_sha=digest(direction),retained=rays,grid_sha=grid_sha,
        old=np.array([.7288326478769545,1.0297841175773078e-6]),radius=0.,exchange=-1,
        direction_kind='actual marked period gradient, not a Green LP direction')
    result=dict(stage='actual-period-gradient-physical-candidate',parent=digest(original['c']),
        field=digest(controls),archive=hashlib.sha256(child.read_bytes()).hexdigest(),
        direction=digest(direction),fraction=o.fraction,old_period=value,new_period=new_value,
        direction_norm=float(np.linalg.norm(direction)),retained=len(rays),
        retained_grid=grid_sha,retained_minimum=margin,sparse_residuals=residuals,
        full_physical_acceptance=False,continuous_enclosure=False)
    (o.out/'candidate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':main()
