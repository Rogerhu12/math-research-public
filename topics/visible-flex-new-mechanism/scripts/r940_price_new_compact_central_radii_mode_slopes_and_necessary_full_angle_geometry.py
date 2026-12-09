"""New compact positive-radius central inputs, actual jets and necessary geometry.

This evaluates new inputs; no finite flat-ended donor or nonlinear family is
asserted. All reported sampling is explicitly finite, not a continuum proof.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss

A=7/5
a=math.sqrt(18/5)
qstar=a-math.sqrt(a*a-A)
def fields(x,r,v,U=0.0):
    P=np.exp(-2*a*x);f=np.exp(a*x-x*x);g=x*np.exp(a*x-1.5*x*x)
    fx=(a-2*x)*f;gx=(1+x*(a-3*x))*np.exp(a*x-1.5*x*x)
    fr=fx/v;gr=gx/v
    PP=-fr*gr/2;QQ=(3*fr*g-2*gr*f)/(4*r);TT=-3*f*g/(r*r)
    TTr=-3*(fr*g+f*gr)/(r*r)+6*f*g/(r*r*r)
    force=PP+2*QQ-r*TTr
    tau=-force/(r*P);base=(2*QQ+TT)*v
    return P*v*v,tau,base+U*tau
def horizontal_primitive(x,r,v):
    q=v/r
    return np.exp(-2.5*x*x)/r*(2/3-19*a*x/12+2.5*x*x+3*q*x)
def initial_radius(T,fraction):
    qmin=a-math.sqrt(a*a-A+T*T)
    qr=qmin+(qstar-qmin)*fraction
    def ode(x,y):return [y[1],2*a*y[1]+(x*x-A)*y[0]]
    backward=solve_ivp(ode,(T,-T),[1.,qr],method="DOP853",rtol=2e-13,atol=1e-14,dense_output=True,max_step=.025)
    assert backward.success
    return qmin,qr,backward.y[:,-1]
def integrate_new_core(T,fraction):
    qmin,qr,left=initial_radius(T,fraction)
    def ode(x,y):
        r,v,U,tau,c=y
        return [v,2*a*v+(x*x-A)*r,*fields(x,r,v,U)]
    sol=solve_ivp(ode,(-T,T),[*left,0.,0.,0.],method="DOP853",rtol=2e-12,atol=1e-13,dense_output=True,max_step=.0125)
    assert sol.success
    x=np.linspace(-T,T,2049)
    r,v,U,tau,c=sol.sol(x)
    assert np.min(r)>0 and np.min(v)>0
    assert abs(r[-1]-1)<5e-11 and abs(v[-1]-qr)<5e-11
    q=v/r;P=np.exp(-2*a*x);w0=P*v
    k2ends=[(a+2*T)/q[0],(a-2*T)/q[-1]]
    k3ends=[(a+3*T-1/T)/q[0],(a-3*T+1/T)/q[-1]]
    hh=[horizontal_primitive(-T,r[0],v[0]),horizontal_primitive(T,r[-1],v[-1])]
    row=dict(T=T,right_q_fraction=fraction,right_q=qr,left_q=float(q[0]),
        rigorous_invariant_strip=[qmin,qstar],radius_ratio=float(r[-1]/r[0]),
        radius_return_error=float(abs(r[-1]-1)),derivative_return_error=float(abs(v[-1]-qr)),
        left_radius=float(r[0]),right_radius=float(r[-1]),
        mode_log_radial_slopes=dict(two=k2ends,three=k3ends),
        vertical_central_transfer_tilt=float(tau[-1]),vertical_central_transfer_shift=float(c[-1]),
        horizontal_central_transfer_tilt=hh[0]-hh[1],
        horizontal_central_transfer_shift=-float(U[-1])*hh[1],
        endpoint_first_order_modes_are_not_flat=True,
        central_transfer_is_not_an_actual_rigid_port_coefficient=True)
    return row,x,r,v,U,w0

def geometry(row,x,r,v,U,w0,slopes):
    records=[]
    # Every angular two-foot quotient for a rotational annulus is a ratio of
    # affine functions of cos(theta). Its maximum is at cos(theta)=+/-1.
    idx=np.unique(np.rint(np.linspace(0,len(x)-1,321)).astype(int))
    rr=r[idx];vv=v[idx];uu=U[idx];xx=x[idx]
    for slope in slopes:
        lam=slope/w0[0];w=lam*w0;z=lam*U
        kr=lam*np.exp(-2*a*x)*(x*x-A)/(v/r)/(1+w*w)**1.5
        kt=w/(r*np.sqrt(1+w*w))
        diam_lower=max(2*r[-1],math.hypot(r[-1]+r[0],z[-1]-z[0]))
        diam_sample=float(np.sqrt((r+r[-1])**2+(z[-1]-z)**2).max())
        # A closed installation has D at least this diameter of the core.
        required_radius=diam_sample/10
        normal_max=0.;normal_witness=None
        wi=lam*np.exp(-2*a*xx)*vv;zi=lam*uu
        for cosine in [1.,-1.]:
            dz=zi[None,:]-zi[:,None]
            d2=rr[:,None]**2+rr[None,:]**2-2*rr[:,None]*rr[None,:]*cosine+dz*dz
            dot=(wi[:,None]*(rr[:,None]-rr[None,:]*cosine)+dz)/np.sqrt(1+wi[:,None]**2)
            valid=d2>1e-24
            ratios=np.zeros_like(d2);ratios[valid]=2*required_radius*np.abs(dot[valid])/d2[valid]
            k=np.unravel_index(np.argmax(ratios),ratios.shape)
            val=float(ratios[k])
            if val>normal_max:normal_max=val;normal_witness=[float(xx[k[0]]),float(xx[k[1]]),cosine]
        focal=required_radius*float(np.maximum(abs(kr),abs(kt)).max())
        records.append(dict(left_reference_slope=slope,lambda_scale=float(lam),
            reference_height=float(z[-1]),core_diameter_lower=float(diam_lower),
            sampled_core_diameter=diam_sample,sampled_required_radius=required_radius,
            sampled_core_focal_product=float(focal),sampled_core_two_foot_product=normal_max,
            sampled_core_two_foot_witness=normal_witness,
            meridian_curvature_range=[float(kr.min()),float(kr.max())],
            parallel_curvature_range=[float(kt.min()),float(kt.max())],
            whole_closed_diameter_or_reach_are_not_claimed=True))
    row["reference_geometry"]=records
    row["best_finite_core_geometry"]=min(records,key=lambda v:max(v["sampled_core_focal_product"],v["sampled_core_two_foot_product"]))
    return row

def main():
    config,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);cfg=json.loads(config.read_text())
    began=time.perf_counter();rows=[]
    for T in cfg["central_half_widths"]:
        for fraction in cfg["right_q_fractions"]:
            row,x,r,v,U,w0=integrate_new_core(T,fraction)
            row=geometry(row,x,r,v,U,w0,cfg["left_reference_slopes"])
            rows.append(row)
            print("ACTUAL_NEW_COMPACT_CENTRAL_INPUT",json.dumps(row,allow_nan=False),flush=True)
    result=dict(status="new_compact_central_radius_fields_and_their_necessary_geometry_evaluated",
        inputs=rows,input_count=len(rows),spatial_meridian_nodes=2049,
        two_foot_radial_nodes=321,all_relative_angles_reduced_exactly_to_two_endpoint_cosines=True,
        only_finite_radial_geometry_is_sampled=True,
        no_matched_flat_ends_or_nonlinear_family_or_macro_claimed=True,
        config_sha256=hashlib.sha256(config.read_bytes()).hexdigest(),
        runtime_seconds=time.perf_counter()-began)
    path=out/"new-compact-central-inputs.json";path.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_NEW_COMPACT_CENTRAL_SUMMARY",json.dumps(dict(input_count=len(rows),config_sha256=result["config_sha256"],
        output_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),runtime_seconds=result["runtime_seconds"],
        best_inputs=sorted([dict(T=v["T"],fraction=v["right_q_fraction"],radius_ratio=v["radius_ratio"],geometry=v["best_finite_core_geometry"]) for v in rows],
            key=lambda v:max(v["geometry"]["sampled_core_focal_product"],v["geometry"]["sampled_core_two_foot_product"]))[:4]),allow_nan=False),flush=True)
if __name__=="__main__":main()
