"""A whole-disk C2 inverse certificate using the actual Jacobian sign.

The identity collar makes the zero-extended displacement compactly
supported. A positive Jacobian everywhere therefore gives degree one
and a global C2 inverse, without requiring DQ to stay close to identity.
All polynomial ranges use exact Bernstein controls and subdivisions.
"""
from pathlib import Path
import argparse,hashlib,json,math,time
import numpy as np
from flint import arb,ctx
from bernstein_control_tools import (
    binary,float_above,float_below,bernstein_patch,split_axis,
    rectangle_radial_bounds)

def interval_from_endpoints(lo,hi):
    lo=float(lo);hi=float(hi)
    if not(math.isfinite(lo) and math.isfinite(hi) and lo<=hi):
        raise ArithmeticError(("Invalid outward interval",lo,hi))
    a,b=binary(lo),binary(hi)
    return arb((a+b)/2,(b-a)/2)

def hull(values):
    values=list(values)
    if not values:raise ArithmeticError("Empty Bernstein control hull")
    return interval_from_endpoints(
        min(float_below(v) for v in values),max(float_above(v) for v in values))

def quintic(u):
    return u**3*(10-15*u+6*u*u)

def quintic_first(u):
    return 30*u*u*(1-u)**2

def cutoff_ranges(box,sigma,extension,transition):
    rmin,rmax=rectangle_radial_bounds(*box)
    core=(-sigma*(extension+transition)).exp()
    outer=(-sigma*extension).exp()
    if rmin>outer:return arb(0),arb(0),"identity collar"
    if rmax<core:return arb(1),arb(0),"full interior weight"
    low=(-rmax.log()/sigma-extension)/transition if rmax>0 else arb(1)
    high=(-rmin.log()/sigma-extension)/transition if rmin>0 else arb(1)
    ulo=max(0.,min(1.,float_below(low)))
    uhi=max(0.,min(1.,float_above(high)))
    if ulo>uhi:raise ArithmeticError("Inverted actual cutoff range")
    a,b=binary(ulo),binary(uhi)
    H=interval_from_endpoints(
        max(0.,float_below(quintic(a))),min(1.,float_above(quintic(b))))
    hp_a=quintic_first(a);hp_b=quintic_first(b)
    hp_low=max(0.,min(float_below(hp_a),float_below(hp_b)))
    hp_values=[hp_a,hp_b]
    if ulo<=.5<=uhi:hp_values.append(quintic_first(binary(.5)))
    hp_high=max(0.,*(float_above(v) for v in hp_values))
    # The cutoff derivative vanishes below core, including at the pole.
    # On its nonzero support r >= max(rmin,core), with directed endpoints.
    radius_low=max(0.,float_below(rmin),float_below(core))
    radius_high=float_above(rmax)
    if not(0<radius_low<=radius_high):
        raise ArithmeticError("The true cutoff derivative support lost its positive radius")
    radius=interval_from_endpoints(radius_low,radius_high)
    hp=interval_from_endpoints(hp_low,hp_high)
    # grad chi = g(r) (x,y), with g <= 0.
    g=-hp/(sigma*transition*radius*radius)
    return H,g,"true transition"

def jacobian_rectangle(P,box,sigma,extension,transition):
    H,g,region=cutoff_ranges(box,sigma,extension,transition)
    if region=="identity collar":
        return arb(1),arb(2),region
    x0,x1,y0,y1=box
    X=interval_from_endpoints(x0,x1);Y=interval_from_endpoints(y0,y1)
    dx=(P[1:,:,:]-P[:-1,:,:])*(arb(3)/binary(x1-x0))
    dy=(P[:,1:,:]-P[:,:-1,:])*(arb(3)/binary(y1-y0))
    p=[hull(P[:,:,k].ravel()) for k in range(2)]
    px=[hull(dx[:,:,k].ravel()) for k in range(2)]
    py=[hull(dy[:,:,k].ravel()) for k in range(2)]
    # Row i differentiates with respect to material coordinate i.
    J=[[1+H*px[0]+g*X*p[0],H*px[1]+g*X*p[1]],
       [H*py[0]+g*Y*p[0],1+H*py[1]+g*Y*p[1]]]
    determinant=J[0][0]*J[1][1]-J[0][1]*J[1][0]
    norm_squared=arb(0)
    for row in J:
        for value in row:
            bound=max(abs(float_below(value)),abs(float_above(value)))
            norm_squared+=binary(bound)**2
    return determinant,norm_squared,region

def certificate(parameter_path,output_path,precision=192):
    began=time.perf_counter();parameter_path=Path(parameter_path);output_path=Path(output_path)
    previous=ctx.prec;ctx.prec=max(previous,int(precision))
    try:
        with np.load(parameter_path) as data:
            cells=int(data["material_chart_cells"]);side=cells+3
            array=np.asarray(data["material_chart_coefficients"],float)
            period=float(data["period"]);extension=float(data["extension"]);transition=float(data["transition"])
        if cells<=0 or cells&(cells-1) or array.shape!=(side*side,2):
            raise ArithmeticError("The actual chart must use its declared dyadic cardinal grid")
        if not(period>0 and extension>0 and transition>0):
            raise ArithmeticError("A true open identity collar is required")
        coefficients=np.asarray([binary(x) for x in array.ravel()],dtype=object).reshape(side,side,2)
        exact_sigma=2*arb.pi()/binary(period);runtime_sigma=float(2*np.pi/period)
        lo=min(float_below(exact_sigma),math.nextafter(runtime_sigma,-math.inf))
        hi=max(float_above(exact_sigma),math.nextafter(runtime_sigma,math.inf))
        if not(binary(lo)<exact_sigma and binary(hi)>exact_sigma and lo<runtime_sigma<hi):
            raise ArithmeticError("Both actual radial conventions must be enclosed")
        sigma=interval_from_endpoints(lo,hi);ext=binary(extension);trans=binary(transition)
        stack=[];initial_cells=0
        for i in range(cells):
            for j in range(cells):
                box=(-1.+2*i/cells,-1.+2*(i+1)/cells,
                     -1.+2*j/cells,-1.+2*(j+1)/cells)
                if rectangle_radial_bounds(*box)[0]>=1:continue
                stack.append((bernstein_patch(coefficients,i,j),box,0,(i,j)))
                initial_cells+=1
        leaves=[];unresolved=[];splits=0;attempts=0
        while stack:
            P,box,depth,original=stack.pop()
            det,norm2,region=jacobian_rectangle(P,box,sigma,ext,trans)
            attempts+=1
            exhausted=depth>=10 or attempts>=500000 or time.perf_counter()-began>900.
            if det>0 or exhausted:
                lower=float_below(det);norm_upper=float_above(norm2.sqrt())
                singular=float_below(binary(lower)/binary(norm_upper)) if lower>0 else lower
                leaves.append((lower,singular,norm_upper,depth,original,box,region))
                if not det>0:unresolved.append((original,box,depth,lower))
                continue
            left,right=split_axis(P,0)
            p00,p01=split_axis(left,1);p10,p11=split_axis(right,1)
            x0,x1,y0,y1=box;xm=(x0+x1)/2;ym=(y0+y1)/2
            for child,sub in ((p00,(x0,xm,y0,ym)),(p01,(x0,xm,ym,y1)),
                              (p10,(xm,x1,y0,ym)),(p11,(xm,x1,ym,y1))):
                stack.append((child,sub,depth+1,original))
            splits+=1
        leaves.sort(key=lambda v:v[0])
        determinant_lower=min(1.,min((v[0] for v in leaves),default=1.))
        singular_lower=min(1.,min((v[1] for v in leaves),default=1.))
        good=not unresolved and determinant_lower>0 and singular_lower>0
        if unresolved:
            np.savez_compressed(output_path.with_suffix(".unresolved.npz"),
                original_cells=np.asarray([q[0] for q in unresolved],dtype=np.int64),
                rectangles=np.asarray([q[1] for q in unresolved],float),
                depth=np.asarray([q[2] for q in unresolved],dtype=np.int64),
                determinant_lower=np.asarray([q[3] for q in unresolved],float))
        result=dict(parameter_member=parameter_path.name,
            parameter_sha256=hashlib.sha256(parameter_path.read_bytes()).hexdigest(),
            chart_cells=cells,initial_disk_cells=initial_cells,
            complete_rectangle_leaves=len(leaves),directed_rectangle_evaluations=attempts,
            exact_de_Casteljau_splits=splits,
            maximum_depth=max((v[3] for v in leaves),default=0),
            unresolved_leaves=len(unresolved),
            full_disk_C2_diffeomorphism_certified=bool(good),
            minimum_global_jacobian_determinant_lower=determinant_lower,
            minimum_global_singular_value_lower=singular_lower,
            degree_one_with_positive_jacobian_certified=bool(good),
            inverse_does_not_require_a_small_DQ_minus_identity_bound=True,
            exact_identity_on_the_whole_open_cylindrical_collar=True,
            both_binary_runtime_and_exact_2pi_over_period_scales_enclosed=True,
            radial_scale_interval=[lo,hi],precision_bits=ctx.prec,
            maximum_twenty_leaf_bounds=[dict(determinant_lower=d,singular_value_lower=s,
                jacobian_Frobenius_upper=n,depth=h,cell=c,rectangle=b,region=k)
                for d,s,n,h,c,b,k in leaves[:20]],
            original_physical_geometry_or_common_metric_certified=False,
            seconds=time.perf_counter()-began,completion_claimed=False)
        if good:
            result["global_inverse_Lipschitz_constant_upper"]=float_above(1/binary(singular_lower))
        output_path.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        print("ACTUAL_C2_DISK_POSITIVE_JACOBIAN_CERTIFICATE",json.dumps(result,allow_nan=False),flush=True)
        return result
    finally:ctx.prec=previous

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("parameters");parser.add_argument("output")
    parser.add_argument("--precision",type=int,default=192);args=parser.parse_args()
    certificate(args.parameters,args.output,args.precision)
