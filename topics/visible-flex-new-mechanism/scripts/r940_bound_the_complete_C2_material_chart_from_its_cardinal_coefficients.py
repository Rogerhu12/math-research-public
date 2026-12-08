"""Enclose the entire true C2 disk chart from its actual spline coefficients.

This is a continuous-domain sufficient certificate for Q alone. It does
not certify the physical Gram, the spatial normal tube or the whole movie.
Every coefficient and finite output bound is enclosed as an exact binary
rational. The radial scale enclosure contains both the binary runtime
constant and the mathematical 2*pi/period. No sampled Jacobian is used.
"""
from pathlib import Path
import argparse
import hashlib
import json
import math
import time
import numpy as np
from flint import arb,ctx


def binary(value):
    value=float(value)
    if not math.isfinite(value):raise ArithmeticError("A nonfinite chart parameter")
    p,q=value.as_integer_ratio()
    return arb(p)/arb(q)


def float_above(value):
    if value==0:return 0.
    candidate=math.nextafter(float(value.upper()),math.inf)
    for _ in range(24):
        if math.isfinite(candidate) and binary(candidate)>value:return candidate
        candidate=math.nextafter(candidate,math.inf)
    raise ArithmeticError("No verified outward upper floating endpoint")


def float_below(value):
    if value==0:return 0.
    candidate=math.nextafter(float(value.lower()),-math.inf)
    for _ in range(24):
        if math.isfinite(candidate) and binary(candidate)<value:return candidate
        candidate=math.nextafter(candidate,-math.inf)
    raise ArithmeticError("No verified outward lower floating endpoint")


def max_square_norm(vectors):
    bound=0.
    for v in vectors:
        value=sum((x*x for x in v),arb(0))
        bound=max(bound,float_above(value))
    return binary(bound)


def cutoff_cell_bounds(rmin,rmax,sigma,extension,transition):
    core=(-sigma*(extension+transition)).exp()
    outer=(-sigma*extension).exp()
    if rmin>outer:
        return arb(0),arb(0),"exact identity collar"
    if rmax<core:
        return arb(1),arb(0),"exact full interior weight"
    # u is clamped to [0,1]. These directed endpoints contain every
    # radius in this square and every sigma in its explicit interval.
    lo=(-rmax.log()/sigma-extension)/transition if rmax>0 else arb(1)
    hi=(-rmin.log()/sigma-extension)/transition if rmin>0 else arb(1)
    ulo=max(0.,min(1.,float_below(lo)))
    uhi=max(0.,min(1.,float_above(hi)))
    if ulo>uhi:raise ArithmeticError("The true cutoff interval was inverted")
    u=binary(uhi);hmax=u**3*(10-15*u+6*u*u)
    p=.5 if ulo<=.5<=uhi else (uhi if uhi<.5 else ulo)
    v=binary(p)
    hp=30*v*v*(1-v)**2/transition
    # The cutoff derivative vanishes below the exact core radius.
    # Hence |grad chi| <= hp/(sigma*core), also on a square containing 0.
    gradient=hp/(sigma*core)
    return hmax,gradient,"true transition enclosure"


def certificate(parameter_path,output_path,precision=192):
    began=time.perf_counter();parameter_path=Path(parameter_path)
    old_precision=ctx.prec;ctx.prec=max(old_precision,int(precision))
    try:
        with np.load(parameter_path) as data:
            if "material_chart_coefficients" not in data.files:
                raise ArithmeticError("This actual parent has no retained material chart")
            cells=int(data["material_chart_cells"]);side=cells+3
            array=np.asarray(data["material_chart_coefficients"],float)
            period=float(data["period"]);extension=float(data["extension"]);transition=float(data["transition"])
        if cells<=0 or array.shape!=(side*side,2):raise ArithmeticError("Wrong actual chart shape")
        if not(period>0 and extension>0 and transition>0):raise ArithmeticError("A positive open collar is required")
        coefficients=[[[binary(x) for x in value] for value in row]
            for row in array.reshape(side,side,2)]
        exact_sigma=2*arb.pi()/binary(period);runtime_sigma=float(2*np.pi/period)
        low=min(float_below(exact_sigma),math.nextafter(runtime_sigma,-math.inf))
        high=max(float_above(exact_sigma),math.nextafter(runtime_sigma,math.inf))
        if not (binary(low)<exact_sigma and binary(high)>exact_sigma
            and low<runtime_sigma<high):raise ArithmeticError("The radial scale was not enclosed")
        sigma=arb((binary(low)+binary(high))/2,(binary(high)-binary(low))/2)
        ext=binary(extension);transition_ball=binary(transition)
        scale=arb(cells)/2
        cells_used=0;collar=0;core=0;transition_count=0;bounds=[]
        for i in range(cells):
            x0=arb(-1)+arb(2*i)/cells;x1=arb(-1)+arb(2*(i+1))/cells
            xmin=arb(0) if 2*i<=cells<=2*(i+1) else min(abs(x0),abs(x1))
            xmax=max(abs(x0),abs(x1))
            for j in range(cells):
                y0=arb(-1)+arb(2*j)/cells;y1=arb(-1)+arb(2*(j+1))/cells
                ymin=arb(0) if 2*j<=cells<=2*(j+1) else min(abs(y0),abs(y1))
                ymax=max(abs(y0),abs(y1))
                smin=xmin*xmin+ymin*ymin;smax=xmax*xmax+ymax*ymax
                if smin>=1:continue
                cells_used+=1
                h,grad,kind=cutoff_cell_bounds(smin.sqrt(),smax.sqrt(),sigma,ext,transition_ball)
                if kind=="exact identity collar":
                    collar+=1;bound=arb(0)
                else:
                    if kind=="exact full interior weight":core+=1
                    else:transition_count+=1
                    patch=[coefficients[a][b] for a in range(i,i+4) for b in range(j,j+4)]
                    dx=[[coefficients[a+1][b][k]-coefficients[a][b][k] for k in range(2)]
                        for a in range(i,i+3) for b in range(j,j+4)]
                    dy=[[coefficients[a][b+1][k]-coefficients[a][b][k] for k in range(2)]
                        for a in range(i,i+4) for b in range(j,j+3)]
                    value=max_square_norm(patch).sqrt()
                    derivative=scale*(max_square_norm(dx)+max_square_norm(dy)).sqrt()
                    bound=h*derivative+grad*value
                upper=float_above(bound)
                bounds.append((upper,i,j,kind))
        bounds.sort(reverse=True);beta=bounds[0][0] if bounds else 0.
        good=binary(beta)<1
        result=dict(parameter_member=parameter_path.name,
            parameter_sha256=hashlib.sha256(parameter_path.read_bytes()).hexdigest(),
            chart_cells=cells,full_disk_cells_enclosed=cells_used,
            exact_identity_collar_cells=collar,full_interior_cells=core,transition_cells=transition_count,
            maximum_continuous_operator_norm_DQ_minus_identity_upper=beta,
            full_disk_C2_diffeomorphism_certified=bool(good),
            both_binary_runtime_and_exact_2pi_over_period_scales_enclosed=True,
            radial_scale_interval=[low,high],precision_bits=ctx.prec,
            maximum_twenty_cell_bounds=[dict(bound=x,cell=[i,j],region=k) for x,i,j,k in bounds[:20]],
            original_physical_geometry_or_common_metric_certified=False,
            no_old_shape_step_or_PDE_repeated=True,seconds=time.perf_counter()-began,
            completion_claimed=False)
        if good:
            lower=1-binary(beta)
            result.update(minimum_global_singular_value_lower=float_below(lower),
                minimum_global_jacobian_determinant_lower=float_below(lower*lower),
                global_inverse_Lipschitz_constant_upper=float_above(1/lower),
                inverse_fixed_point_contraction_factor_upper=beta,
                exact_identity_on_the_whole_open_cylindrical_collar=True)
        Path(output_path).write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        print("ACTUAL_C2_DISK_CONTINUOUS_MATERIAL_CHART",json.dumps(result,allow_nan=False),flush=True)
        return result
    finally:ctx.prec=old_precision


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("parameters")
    parser.add_argument("output")
    parser.add_argument("--precision",type=int,default=192)
    args=parser.parse_args()
    certificate(args.parameters,args.output,args.precision)
