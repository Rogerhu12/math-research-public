"""Add periodic, all-chart, non-corotating XYZ to a literal rich waist parent.

The active region uses the angular means of the separately supplied literal
reference. Every original stationary metric and marked disk uses its original
material coordinates. The complete correction has independent Legendre time
coefficients including the constant. Its two time endpoints can both move.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path
import sys

import numpy as np


def module(name):
    path = Path(__file__).with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def install(R, ref_path, parent_path):
    W = R.B.W
    family = W.Waist(parent_path, ref_path)
    reference_hash, parent_hash = file_hash(ref_path), file_hash(parent_path)

    class Parent:
        def six(self, j, x, u, h):
            return np.moveaxis(family.jets(j, x, u, h), -2, 0)

    class Space(R.Space):
        def __init__(self, reference, parent, spans, modes, time_degree):
            if Path(reference).resolve() != ref_path.resolve() or Path(parent).resolve() != parent_path.resolve():
                raise ValueError('foreign original operand')
            R.B.Space.__init__(self, spans, modes, time_degree)
            self.reference = family
            self.parent = Parent()
            self.groups = ((0, 0., np.arange(6)*np.pi/3),
                           (1, 1., np.arange(3)*2*np.pi/3),
                           (4, 0., np.arange(3)*2*np.pi/3))
            self.weights = np.r_[np.full(6, 49/300),np.full(6, 1/300)]
            self.weights /= self.weights.sum()

        def identity(self):
            return dict(parent_kind='complete-angular-mean-Cartesian-tensor',
                        parent_archive=parent_hash,parent_coefficients=family.field_id,
                        metric=family.metric_id,metric_archive=reference_hash)

    R.Space = Space
    base_emit = R.B.emit

    def emit(stage, **kw):
        if stage == 'prepared-complete-six-chart-grid':
            kw.update(metric=family.metric_id)
        base_emit(stage.replace('rolled-spacetime','rich-metric-spacetime'),**kw)

    R.B.emit = R.emit = emit
    return family


def diagnostic(R, actual):
    """Test the sign of the normal curvature on actual positive-K material samples."""
    out = []
    u = 2*np.pi*(np.arange(90)+.23)/90
    for j in range(6):
        x = np.unique(np.r_[np.linspace(0,1,91),np.linspace(.01,.99,63)])
        gg, _, intrinsic = actual.geometry(j,x,u)
        rows = []
        for h in (0.,R.END):
            _, v, w, a, b, d = np.moveaxis(actual.jets(j,x,u,h),-2,0)
            n = np.cross(v,w)
            n /= np.linalg.norm(n,axis=-1)[...,None]
            dots = [np.sum(n*z,axis=-1) for z in (a,b,d)]
            det = dots[0]*dots[2] - dots[1]**2
            rows.append((dots[0]/gg[...,0,0],dots[2]/gg[...,1,1],det/np.linalg.det(gg)))
        flip = ((intrinsic>1e-5)&(rows[0][2]>1e-5)&(rows[1][2]>1e-5)&(rows[0][0]*rows[1][0]<0))
        best = None
        if flip.any():
            i,k=np.unravel_index(np.argmax(np.where(flip,intrinsic,-np.inf)),flip.shape)
            best=dict(x=float(x[i]),u=float(u[k]),metric_K=float(intrinsic[i,k]),
                      ends=[[float(z[i,k]) for z in row] for row in rows])
        out.append(dict(chart=j,points=flip.size,positive_K_reversed_definite=int(flip.sum()),point=best))
    R.emit('actual-rich-metric-endpoint-diagnostic',parent=actual.field_id,metric=actual.metric_id,
           charts=out,directed=False)


def main():
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--endpoint-observation',action='store_true')
    p.add_argument('--time-sliced',action='store_true')
    o, rest = p.parse_known_args()
    sys.argv=[sys.argv[0],'--shoulder',str(o.reference),'--parent',str(o.parent),*rest]
    C=module('3f95_root_complete_spacetime_curvature_contacts')
    R=C.R
    actual=install(R,o.reference,o.parent)
    if o.endpoint_observation:
        diagnostic(R,actual)
        return
    if '--inspect' not in rest:
        if '--observe' in rest:
            R.B.Grid=module('3f95_root_rolled_streamed_observer').TimeSliceGrid
        else:
            Blocks=module('3f95_root_complete_spacetime_block_preconditioner')
            C.S.solve_direction=Blocks.solve_direction
            if o.time_sliced:
                Sliced=module('3f95_root_complete_spacetime_time_sliced_grid')
                R.B.Grid=Sliced.Grid
                C.S.mapped=Blocks.S.mapped=Sliced.existing_cache_or_map
                original_scores=C.scores
                C.scores=lambda g,c:g.contact_scores(c,original_scores)
            else:
                R.B.Grid=C.S.DiskGrid
            R.C.solve_direction=C.solve_direction
    R.main()


if __name__=='__main__':
    main()
