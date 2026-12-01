"""Full Cartesian and independent-time corrections of a literal compatible rich parent."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import numpy as np


def module(name):
    spec = importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install(R,reference,parent,overlay):
    Compatible = module('3f95_strong_waist_rich_revolution_family')
    Triangle = module('3f95_root_material_triangle_witness')
    physical = Compatible.Family(parent,reference,overlay)
    reference_id,parent_id,overlay_id = map(digest,(reference,parent,overlay))
    instances = []
    class Space(R.Space):
        def __init__(self,reference_arg,parent_arg,spans,modes,time_degree):
            if Path(reference_arg).resolve()!=reference.resolve() or Path(parent_arg).resolve()!=parent.resolve():
                raise ValueError('foreign fixed physical operands')
            R.B.Space.__init__(self,spans,modes,time_degree)
            if not np.array_equal(self.m.bs,physical.m.bs):
                raise ValueError('different material meridian roots')
            self.reference,self.parent = physical.original,physical
            self.groups = ((0,0.,np.arange(6)*np.pi/3),
                           (1,1.,np.arange(3)*2*np.pi/3),
                           (4,0.,np.arange(3)*2*np.pi/3))
            self.weights = np.r_[np.full(6,49/300),np.full(6,1/300)]
            self.weights /= self.weights.sum()
            self.time_endpoint = R.END
            self.material_witness = dict(kind='literal-outer-equator-triangle',
                                         source=digest(Triangle.__file__))
            instances.append(self)
        def material_angular_basis(self,u):
            return R.B.angular(u,self.modes)
        def optimization_material(self,c,gradient=False):
            return Triangle.witness(self,c,gradient)
        def identity(self):
            return dict(parent_kind='complete-compatible-rich-Cartesian-time',
                parent_archive=parent_id,parent_coefficients=physical.original.field_id,
                compatible_parent=physical.physical,
                compatible_overlay_archive=overlay_id,
                compatible_overlay_coefficients=physical.identity['correction'],
                compatible_source=physical.identity['source'],
                metric=physical.original.metric_id,metric_archive=reference_id)
    R.Space = Space
    return physical,instances


def point_observations(R,s,c):
    """Numerical oriented-form diagnostics, never a continuous-domain certificate."""
    out=[]
    for j in (1,4):
        radius=np.asarray(s.reference._data(j,np.array([0.,1.]))[0])
        target=1.05
        if not min(radius)<=target<=max(radius):
            continue
        lo,hi=0.,1.
        increasing=bool(radius[-1]>radius[0])
        for _ in range(52):
            mid=(lo+hi)/2
            value=float(s.reference._data(j,np.array([mid]))[0][0])
            if (value<target)==increasing:lo=mid
            else:hi=mid
        x=np.array([(lo+hi)/2]);u=np.array([2*np.pi/27])
        radial=s.factors(j,x)
        angular=[R.B.angular(u,s.modes,k) for k in range(3)]
        metric,_,kg=s.reference.geometry(j,x,u)
        values=[]
        for h in np.linspace(0,R.END,9):
            time=s.time(np.array([h]))[0]
            y=np.asarray(s.parent.six(j,x,u,float(h))).copy()
            for k,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                y[k]+=np.einsum('t,xr,ua,trad->xud',time,radial[a],angular[b],c,optimize=True)
            _,v,w,a,b,d=y[:,0,0]
            normal=np.cross(v,w)
            ll,mm,nn=[float(normal@q) for q in (a,b,d)]
            values.append(dict(h=float(h),L_num=ll,M_num=mm,N_num=nn,
                               det_II_num=ll*nn-mm*mm,normal_length=float(np.linalg.norm(normal))))
        out.append(dict(chart=j,x=float(x[0]),u=float(u[0]),reference_K=float(kg[0,0]),
                        phases=values))
    return out


def main():
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for name in ('reference','parent','overlay'):
        p.add_argument('--'+name,type=Path,required=True)
    o,rest=p.parse_known_args()
    sys.argv=[sys.argv[0],'--shoulder',str(o.reference),'--parent',str(o.parent),*rest]
    C=module('3f95_root_complete_spacetime_curvature_contacts')
    R=C.R
    physical,instances=install(R,o.reference,o.parent,o.overlay)
    output=Path(rest[rest.index('--out')+1])
    original_emit=R.emit
    def emit(stage,**kw):
        original_emit(stage.replace('rolled-spacetime','compatible-rich-spacetime'),**kw)
        if instances and (stage=='loaded-literal-rolled-spacetime-problem' or
                          stage=='accepted-complete-rolled-spacetime-step'):
            path=output/('field-%d.npz'%kw.get('step',0))
            with np.load(path,allow_pickle=False) as z:
                c=z['c'].copy()
            original_emit('actual-compatible-parent-oriented-points',
                field=R.sha(c),physical=physical.physical,metric=physical.original.metric_id,
                observations=point_observations(R,instances[-1],c),
                both_complete_shoulders_free=True,directed=False,whole_continuous_proof=False)
    R.emit=emit
    if '--inspect' not in rest:
        if '--observe' in rest:
            R.B.Grid=module('3f95_root_rolled_streamed_observer').TimeSliceGrid
        else:
            Blocks=module('3f95_root_complete_spacetime_block_preconditioner')
            Sliced=module('3f95_root_complete_spacetime_time_sliced_grid')
            R.B.Grid=Sliced.Grid
            C.S.mapped=Blocks.S.mapped=Sliced.existing_cache_or_map
            C.S.solve_direction=Blocks.solve_direction
            original_scores=C.scores
            C.scores=lambda g,c:g.contact_scores(c,original_scores)
            R.C.solve_direction=C.solve_direction
    R.emit('literal-compatible-rich-complete-source',
        driver_source=digest(__file__),**physical.identity,
        complete_parent=physical.physical,metric_claims_borrowed=False,
        all_six_charts_free=True,independent_time_coefficients=True)
    R.main()


if __name__=='__main__':
    main()
