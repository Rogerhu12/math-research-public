"""Global two-sided comparison of the actual frozen R447 discovery initial form.

The native proof runs the directed four-chart exterior consumer on the actual
finite archive, combines the two unchanged inner walls and the four R447
patches, and then uses the exact alternating Legendre endpoint controls.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
import json
from math import isqrt
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np


def module(path):
    path=Path(path)
    spec=spec_from_file_location(path.stem,path)
    value=module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def local(name):
    return module(Path(__file__).with_name(name+'.py'))


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def sqrt_bounds(x,bits=100):
    if x<0:raise ValueError('negative radicand')
    unit=1<<bits
    n=isqrt((x.numerator*unit*unit)//x.denominator)
    l=Q(n,unit)
    return l,(l if l*l==x else Q(n+1,unit))


def decimal(x,upper=False):
    n,d=x.numerator*10**16,x.denominator
    i=-((-n)//d) if upper else n//d
    sign='-' if i<0 else ''
    v=abs(i)
    return sign+str(v//10**16)+'.'+str(v%10**16).zfill(16)


def phase_zero(c):
    if c.ndim!=4 or c.shape[-1]!=3 or c.shape[2]%2!=1 or not np.isfinite(c).all():
        raise ValueError('expected the literal full Cartesian tensor')
    a=np.empty(c.shape[1:],dtype=object)
    for ix in np.ndindex(a.shape):
        a[ix]=sum(((-1)**l)*Q(float(c[(l,*ix)])) for l in range(c.shape[0]))
    return a


def tight_supremum(control,order,angles,M):
    """Bound every vector trigonometric polynomial indexed by a radial control."""
    n=(control.shape[1]-1)//2
    if not angles>4*n:raise ValueError('insufficient angular norming mesh')
    trigs=[(M.trig(angles,k,True),M.trig(angles,k,False)) for k in range(1,n+1)]
    def interval_column(a):
        vals=np.array([float(q) for q in a])[:,None]
        return M.I(np.nextafter(vals,-np.inf),np.nextafter(vals,np.inf))
    total=M.I(np.zeros((len(control),angles)))
    for d in range(3):
        value=interval_column(control[:,0,d]) if order==0 else M.I(0)
        for k,(co,si) in enumerate(trigs,1):
            x=interval_column(control[:,k,d])
            y=interval_column(control[:,n+k,d])
            value=(value+x*co+y*si if order==0 else value+k*(-x*si+y*co))
        total=total+value.square()
    max_square=Q(float(np.max(total.h)))
    factor=1-Q(1,2)*(Q(355,113)*n/angles)**2
    return sqrt_bounds(max_square)[1]/factor


def geometry_constants():
    # The minimum inner radius is 1-(5/8)(5/8)^(1/5). The outer
    # radius is >=1.12 since y^6<=y on the positive outer wall.
    r=Q(43,100);x=Q(911,1000)
    if x**5<=Q(5,8) or 1-Q(5,8)*x<=r:raise ArithmeticError('inner radius')
    d=Q(9,200)
    h=Q(5,4)*(1-d+2*d*d/7)
    if 4*h+2*Q(3,25)<=5:raise ArithmeticError('whole meridian arclength')
    mark=Q(999,1000)
    if 1-Q(1,10**7)*Q(200,81)<=mark:raise ArithmeticError('marked parallel metric')
    return r,mark,Q(5)


def strain_budget(c,angles,M):
    co=phase_zero(c);n=len(co)
    # Exact periodic quintic derivative controls, evaluated with the
    # convex partition of unity of the degree-four derivative basis.
    delta=np.roll(co,-1,axis=0)-co
    # Include both the mathematical uniform knots and the actual binary
    # knot-spacing denominator used by the numerical evaluator.
    knots=[Q(float(x)) for x in np.arange(-5,n+6,dtype=float)/n]
    multiplier=max([Q(n)]+[5/(knots[i+6]-knots[i+1]) for i in range(len(knots)-6)])
    r,mark,length=geometry_constants()
    radial=tight_supremum(delta,0,angles,M)*multiplier/length
    angular=tight_supremum(co,1,angles,M)
    norm=sqrt_bounds(radial**2+(angular/r)**2)[1]/mark
    return norm,dict(spans=n,modes=(co.shape[1]-1)//2,radial_unit_arclength=decimal(radial,True),
        angular_unit_radians=decimal(angular,True),old_metric_operator_upper=decimal(norm,True),
        complete_length_lower='5',radius_lower='0.43',marked_metric_singular_factor_lower='0.999')


def prove(factory,exterior,reference,candidate,rad,angles,arc,norm_angles):
    native=module(factory)
    old=native.load_family(exterior,reference)
    metric='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'
    if old.original.metric_id!=metric or type(old).__name__!='Family':
        raise ValueError('wrong complete marked native input')
    supplier=local('3f95_short_waist_cooriented_correlated')
    parent=supplier.run(exterior,rad,angles,arc)
    if (parent['target']!='R395-original-angular-mean' or parent['total_radial_width']!='4'
            or parent['archive']!=file_sha(exterior) or parent['field']!=old.identity['outer']):
        raise ValueError('different native exterior or incomplete four-chart cover')
    # The four replacement patches lie inside 1<r<1.02, where the f16
    # tensor and both spatial derivatives vanish. The two inner walls
    # retain their induced target, with exact equality. R447 bounds the
    # local patch distortion by 5.791136e-7 on the transition disks.
    e=max(Q(float(parent['upper'])),Q(58,10**8))
    if e>=1:raise ArithmeticError(('native comparison too broad; refine radial/angle/arc',float(e)))
    # The historical streamed-space module reads its cache root from --out
    # during import. No solver or cache is needed by this proof. Give that
    # reader an isolated directory for the duration of reconstruction.
    original_argv=sys.argv
    with TemporaryDirectory(prefix='r447-rank-') as scratch:
        try:
            if '--out' not in original_argv:
                sys.argv=[*original_argv,'--out',scratch]
            frozen=local('3f95_r262_frozen_discovery_family').load_family(
                factory,candidate,reference,exterior,exterior,reference)
        finally:
            sys.argv=original_argv
    norm,correction=strain_budget(frozen.controls,norm_angles,supplier.M)
    low=sqrt_bounds(1-e)[0]-norm
    high=sqrt_bounds(1+e)[1]+norm
    if low<=0:raise ArithmeticError(('global perturbation enclosure too broad',decimal(norm,True)))
    return dict(source=file_sha(__file__),reference_manifest=file_sha(reference),
        native_archive=file_sha(exterior),native_physical=old.physical,
        native_coefficient=parent['field'],discovery_archive=file_sha(candidate),
        physical=frozen.physical,frozen_metric=frozen.original.metric_id,
        phase_zero_expansion=frozen.original.definition['exact_phase_zero_expansion'],
        field=frozen.original.definition['full_c_sha256'],old_metric=metric,
        native_whole_error_upper=decimal(e,True),native_cover=parent,
        correction=correction,lower_factor=decimal(low**2),upper_factor=decimal(high**2,True),
        all_six_charts=True,all_material_angles=True,initial_form_positive=True,
        coverage='two unchanged inner walls, genuine four exterior charts, four replacement disks',
        numerical_angular_norming_nodes=norm_angles)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for key in ('factory','exterior','reference','candidate'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--rad',type=int,default=256)
    parser.add_argument('--angles',type=int,default=192)
    parser.add_argument('--arc',type=int,default=4096)
    parser.add_argument('--norm-angles',type=int,default=256)
    args=parser.parse_args()
    print(json.dumps(prove(**vars(args)),sort_keys=True,allow_nan=False),flush=True)
