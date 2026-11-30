"""Install a fixed physical planar pole in the actual q120 Cartesian polynomial and enclose its complete local geometry."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
from mpmath import iv

from regular_cap_darboux import R,W,METRIC,digest,write
from regular_tensor_cap import polynomials
from regular_tensor_certificate import hi,lo

DEFAULT=dict(radius=R,slope=W,metric_sha=METRIC)

def I(v):
    v=Q(v)
    return iv.mpf(v.numerator)/v.denominator

def estimates(poly,radius,slope,ri,ro):
    R=Q(radius);W=Q(slope);ratio=ro/R
    hh=[[Q(0)]*3 for _ in range(2)];zz=[Q(0)]*3
    slopes=[poly[k,1][1]/R for k in (0,1)]
    orient=[1 if v>0 else -1 for v in slopes]
    assert orient[0]*orient[1]==1
    lin=max(abs(v-o) for v,o in zip(slopes,orient))
    for (ax,m),row in poly.items():
        for p,v in enumerate(row):
            if not v or (ax==2 and p==0) or (ax in (0,1) and p==1):continue
            power=1 if ax<2 else 2
            assert p>=power and p>=m and (p-m)%2==0
            val=abs(v)*ratio**(p-power)/R**power
            h=max(p*(p-1),abs(p-m*m))+(p-1)*m
            if p==2:h=2
            arr=hh[ax] if ax<2 else zz
            for j,f in enumerate((1,p,h)):arr[j]+=f*val
    e0,e1,e2=[I(sum(z[j] for z in hh)+(lin if j<2 else 0)) for j in range(3)]
    z0,z1,z2=map(I,zz);L=iv.ln(I(ro/ri))
    # max S5'=15/8; max |S5''|=10*sqrt(3)/3 <6.
    a=I(Q(15,8))/L;b=a+6/(L*L)
    u1=e1+a*e0;u2=e2+2*a*e1+b*e0
    v1=z1+a*z0;v2=z2+2*a*z1+b*z0
    assert hi(u1)<.01
    rw=I(ro);ref=I(15*W/(8*R))*(1+a/2)
    intrinsic=rw**2*(v1**2+ref**2)
    metric=2*u1+u1**2+intrinsic
    vh=v2+v1*u2/(1-u1)
    curvature=vh/(1-u1)**2
    horizontal=rw*(1+e0);axis=I(poly[2,0][0])
    zmin=axis-rw**2*z0;zmax=axis+rw**2*z0
    norm_z=1/iv.sqrt(1+(v1*rw/(1-u1))**2)
    support=zmin*norm_z-horizontal*iv.sqrt(1-norm_z**2)
    return dict(cutoff=dict(inner_radius=str(ri),outer_radius=str(ro),window="S5(log(r/ri)/log(ro/ri))"),orientation=orient,
        horizontal_linear_slopes=[str(v) for v in slopes],axis_height=str(poly[2,0][0]),
        central_vertical_quadratics={str(m):str(poly.get((2,m),[0,0,0])[2]/R**2) for m in (0,2)},
        linear_horizontal_mismatch=hi(I(lin)),higher_horizontal_gradient=hi(e1-I(lin)),
        z_over_r_squared=hi(z0),z_gradient_over_r=hi(z1),z_ordinary_hessian=hi(z2),
        horizontal_gradient_perturbation=hi(u1),r_times_horizontal_hessian=hi(u2),
        new_vertical_gradient_over_r=hi(v1),new_vertical_hessian=hi(v2),
        full_local_metric=hi(metric),local_metric_quadratic_contribution=hi(intrinsic),
        full_local_curvature=hi(curvature),local_support=lo(support),local_radius=hi(iv.sqrt(zmax**2+horizontal**2)),
        original_to_modified_position=hi(rw*e0+rw**2*z0),physical_cuff=min(float(ri),float(ro)),self_consistent_rotation=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("tensor","field","basis","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--config",type=Path)
    a=p.parse_args();phys=DEFAULT
    if a.config:
        from regular_cap_factory import RegularDiskMetric
        d=RegularDiskMetric.read(a.config,digest(a.config));phys=dict(radius=d.radius,slope=d.slope,metric_sha=d.sha256)
    poly,original=polynomials(a.tensor,a.field,a.basis,**phys)
    ret=estimates(poly,phys["radius"],phys["slope"],Q(1,10**9),Q(1,10**5))
    ret.update(tensor_sha=digest(a.tensor),field_sha=digest(a.field),basis_sha=digest(a.basis),old_cap_metric=phys["metric_sha"],
        old_rim_twojet=original["exact_common_cartesian_twojet"],
        physical_definition="On each cap replace the rotating background primitive h0(r)-h0(0) by chi(r)*(h0(r)-h0(0)). The new radial metric has coefficient 1+((chi*(h0-h0(0)))')^2. Outside the fixed aperture use the original prescribed meridian.",
        coverage="The whole fixed log-transition and exactly planar disk of this finite Cartesian representative. The modified physical metric is fixed independently of a new frequency or mesh; no refinement convergence follows just from this cutoff.")
    write(a.out,ret);print(json.dumps(ret),flush=True)

if __name__=="__main__":main()
