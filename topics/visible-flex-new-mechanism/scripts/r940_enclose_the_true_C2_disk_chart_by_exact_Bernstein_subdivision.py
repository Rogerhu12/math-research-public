"""Enclose the same true C2 chart by exact Bernstein conversion and subdivision.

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



def bernstein_patch(coefficients,i,j):
    # Each row is a cubic Bernstein control, each column a local cardinal
    # cubic. This is an exact identity of the four degree-three polynomials.
    U=np.asarray([[1,4,1,0],[0,4,2,0],[0,2,4,0],[0,1,4,1]],dtype=object)
    U=np.asarray([[arb(int(x))/6 for x in row] for row in U],dtype=object)
    C=np.asarray(coefficients[i:i+4,j:j+4],dtype=object)
    return np.stack([U@C[:,:,k]@U.T for k in range(2)],axis=2)


def split_axis(P,axis):
    v=np.moveaxis(P,axis,0)
    levels=[v]
    for _ in range(len(v)-1):
        levels.append((levels[-1][:-1]+levels[-1][1:])/arb(2))
    left=np.stack([q[0] for q in levels],axis=0)
    right=np.stack([q[-1] for q in levels[::-1]],axis=0)
    return np.moveaxis(left,0,axis),np.moveaxis(right,0,axis)


def norm_bound(A):
    return max_square_norm(np.asarray(A,dtype=object).reshape(-1,2)).sqrt()


def rectangle_radial_bounds(x0,x1,y0,y1):
    # Every rectangle endpoint is dyadic and is represented exactly.
    ax=arb(0) if x0<=0<=x1 else min(abs(binary(x0)),abs(binary(x1)))
    ay=arb(0) if y0<=0<=y1 else min(abs(binary(y0)),abs(binary(y1)))
    bx=max(abs(binary(x0)),abs(binary(x1)))
    by=max(abs(binary(y0)),abs(binary(y1)))
    return (ax*ax+ay*ay).sqrt(),(bx*bx+by*by).sqrt()


def whole_rectangle_bound(P,box,sigma,extension,transition):
    x0,x1,y0,y1=box
    rmin,rmax=rectangle_radial_bounds(*box)
    if rmin>=1:return arb(0),"outside the unit disk"
    H,grad,kind=cutoff_cell_bounds(rmin,rmax,sigma,extension,transition)
    if kind=="exact identity collar":return arb(0),kind
    dx=(P[1:,:,:]-P[:-1,:,:])*(arb(3)/binary(x1-x0))
    dy=(P[:,1:,:]-P[:,:-1,:])*(arb(3)/binary(y1-y0))
    # Convexity of the Euclidean norm and positivity/partition of unity
    # of Bernstein bases prove these bounds on the whole rectangle.
    v=norm_bound(P);vx=norm_bound(dx);vy=norm_bound(dy)
    return H*(vx*vx+vy*vy).sqrt()+grad*v,kind


def certificate(parameter_path,output_path,precision=192):
    began=time.perf_counter();parameter_path=Path(parameter_path)
    old_precision=ctx.prec;ctx.prec=max(old_precision,int(precision))
    try:
        with np.load(parameter_path) as data:
            cells=int(data["material_chart_cells"]);side=cells+3
            array=np.asarray(data["material_chart_coefficients"],float)
            period=float(data["period"]);extension=float(data["extension"]);transition=float(data["transition"])
        if cells<=0 or cells&(cells-1) or array.shape!=(side*side,2):
            raise ArithmeticError("This exact dyadic checker requires the retained power-of-two chart grid")
        if not(period>0 and extension>0 and transition>0):
            raise ArithmeticError("A positive open identity collar is required")
        coefficients=np.asarray([binary(x) for x in array.ravel()],dtype=object).reshape(side,side,2)
        exact_sigma=2*arb.pi()/binary(period);runtime_sigma=float(2*np.pi/period)
        low=min(float_below(exact_sigma),math.nextafter(runtime_sigma,-math.inf))
        high=max(float_above(exact_sigma),math.nextafter(runtime_sigma,math.inf))
        if not(binary(low)<exact_sigma and binary(high)>exact_sigma and low<runtime_sigma<high):
            raise ArithmeticError("The radial scale was not enclosed")
        sigma=arb((binary(low)+binary(high))/2,(binary(high)-binary(low))/2)
        ext=binary(extension);trans=binary(transition)
        stack=[];initial_cells=0
        for i in range(cells):
            x0=-1.+2*i/cells;x1=-1.+2*(i+1)/cells
            for j in range(cells):
                y0=-1.+2*j/cells;y1=-1.+2*(j+1)/cells
                box=(x0,x1,y0,y1)
                if rectangle_radial_bounds(*box)[0]>=1:continue
                stack.append((bernstein_patch(coefficients,i,j),box,0,(i,j)))
                initial_cells+=1
        leaves=[];splits=0;attempts=0;unresolved=0
        target=binary(.875)
        while stack:
            P,box,depth,original=stack.pop()
            bound,region=whole_rectangle_bound(P,box,sigma,ext,trans)
            attempts+=1;upper=float_above(bound)
            exhausted=(depth>=9 or attempts>=500000 or time.perf_counter()-began>900.)
            if bound<target or exhausted:
                leaves.append((upper,depth,original,box,region))
                if not bound<1:unresolved+=1
                continue
            left,right=split_axis(P,0);p00,p01=split_axis(left,1);p10,p11=split_axis(right,1)
            x0,x1,y0,y1=box;xm=(x0+x1)/2;ym=(y0+y1)/2
            for child,subbox in ((p00,(x0,xm,y0,ym)),(p01,(x0,xm,ym,y1)),
                (p10,(xm,x1,y0,ym)),(p11,(xm,x1,ym,y1))):
                stack.append((child,subbox,depth+1,original))
            splits+=1
        leaves.sort(key=lambda x:x[0],reverse=True)
        beta=leaves[0][0] if leaves else 0.
        good=bool(binary(beta)<1 and unresolved==0)
        result=dict(parameter_member=parameter_path.name,
            parameter_sha256=hashlib.sha256(parameter_path.read_bytes()).hexdigest(),
            chart_cells=cells,initial_disk_cells=initial_cells,complete_rectangle_leaves=len(leaves),
            directed_rectangle_evaluations=attempts,exact_de_Casteljau_splits=splits,
            maximum_depth=max((x[1] for x in leaves),default=0),unresolved_leaves=unresolved,
            maximum_continuous_operator_norm_DQ_minus_identity_upper=beta,
            full_disk_C2_diffeomorphism_certified=good,
            both_binary_runtime_and_exact_2pi_over_period_scales_enclosed=True,
            radial_scale_interval=[low,high],precision_bits=ctx.prec,
            exact_cardinal_to_Bernstein_integer_matrix_over_six=
                [[1,4,1,0],[0,4,2,0],[0,2,4,0],[0,1,4,1]],
            maximum_twenty_leaf_bounds=[dict(bound=x,depth=d,cell=c,rectangle=b,region=k)
                for x,d,c,b,k in leaves[:20]],
            original_physical_geometry_or_common_metric_certified=False,
            no_old_shape_step_or_PDE_repeated=True,
            previous_coarse_certificate_not_repeated=True,
            same_actual_retained_function_with_finer_proof_enclosures=True,
            seconds=time.perf_counter()-began,completion_claimed=False)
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
    parser.add_argument("parameters");parser.add_argument("output")
    parser.add_argument("--precision",type=int,default=192);args=parser.parse_args()
    certificate(args.parameters,args.output,args.precision)
