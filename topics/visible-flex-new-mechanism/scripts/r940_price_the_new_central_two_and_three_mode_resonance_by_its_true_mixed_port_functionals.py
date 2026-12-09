"""Price the new 2/3 central Hu resonance by its actual first-order world jets.

This is only the untruncated central oscillator. Its radii tend to zero and
infinity; it is not Hu's matched pair of finite flat collars or a closed
surface. Report actual truncated functionals and boundary defects separately.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.special import pbdv,gamma
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss

A=7/5
a=math.sqrt(18/5)
alpha=8/5
def radius(X):
    X=np.asarray(X,float);D,DP=pbdv(-alpha,-np.sqrt(2.)*X)
    factor=gamma(alpha)*np.exp(a*X)
    r=factor*D;v=factor*(a*D-np.sqrt(2.)*DP)
    vv=2*a*v+(X*X-A)*r
    if np.min(r)<=0 or np.min(v)<=0 or not(np.all(np.isfinite(r)) and np.all(np.isfinite(v))):
        raise ArithmeticError("The explicit positive increasing radius was not resolved")
    return r,v,vv
def height(X,j):
    if j==2:
        f=np.exp(a*X-X*X);fx=(a-2*X)*f;fxx=((a-2*X)**2-2)*f
    elif j==3:
        e=np.exp(a*X-1.5*X*X);q=a-3*X
        f=X*e;fx=(1+X*q)*e;fxx=(2*q+X*(q*q-3))*e
    else:raise ValueError(j)
    return f,fx,fxx
def quantities(X,lam):
    X=np.asarray(X,float);r,v,vv=radius(X);Pweight=np.exp(-2*a*X)
    w=lam*Pweight*v;wr=lam*Pweight*(X*X-A)*r/v
    states={};audit=[]
    for j in (2,3):
        f,fx,fxx=height(X,j);fr=fx/v;frr=(fxx*v-fx*vv)/(v*v*v)
        b=(r*w*fr-j*j*w*f)/(j*j-1)
        br_direct=(w*fr+r*wr*fr+r*w*frr-j*j*wr*f-j*j*w*fr)/(j*j-1)
        br=-w*fr
        audit.append(np.abs(br_direct-br)/(1+np.abs(br)))
        ode=(wr*fr+w*frr)-j*j*wr*f/r
        audit.append(np.abs(ode)/(1+np.abs(wr*fr)+np.abs(w*frr)+np.abs(j*j*wr*f/r)))
        h=np.stack((-(j-1/j)*b/r,-j*f/r),axis=-1)
        hr=np.stack((-(j-1/j)*(br/r-b/(r*r)),-j*(fr/r-f/(r*r))),axis=-1)
        d=np.stack((-w*fr,fr),axis=-1)
        states[j]=dict(f=f,fr=fr,b=b,br=br,h=h,hr=hr,d=d)
    z2,z3=states[2],states[3]
    P=-.5*z2["fr"]*z3["fr"]*(1+7*w*w/6)
    Q=-.25*(np.sum(z2["d"]*z3["h"],axis=-1)-np.sum(z3["d"]*z2["h"],axis=-1))
    T=-.5*np.sum(z2["h"]*z3["h"],axis=-1)
    Tr=-.5*np.sum(z2["hr"]*z3["h"]+z2["h"]*z3["hr"],axis=-1)
    S=P+2*Q-r*Tr
    return dict(r=r,rX=v,w=w,P=P,Q=Q,T=T,Tr=Tr,S=S,states=states,
        relative_linear_equation_audit=float(max(np.max(x) for x in audit)))
def independent_angular_price(X,lam):
    q=quantities(np.array([X]),lam);theta=2*np.pi*np.arange(32)/32
    jets={}
    for j,z in q["states"].items():
        br=float(z["br"][0]);fr=float(z["fr"][0]);h=z["h"][0]
        U=np.stack((br*np.cos(j*theta),-br/j*np.sin(j*theta),fr*np.cos(j*theta)),axis=-1)
        V=np.stack((h[0]*np.sin(j*theta),np.zeros_like(theta),h[1]*np.sin(j*theta)),axis=-1)
        jets[j]=np.stack((U,V),axis=1)
    C=np.einsum("nai,nbi->nab",jets[2],jets[3]);E=-(C+C.swapaxes(1,2))/2
    direct=np.array([2*np.mean(E[:,0,0]*np.cos(theta)),2*np.mean(E[:,0,1]*np.sin(theta)),2*np.mean(E[:,1,1]*np.cos(theta))])
    formula=np.array([q["P"][0],q["Q"][0],q["T"][0]])
    return float(np.max(np.abs(direct-formula)/(1+np.abs(formula))))
def integration(cfg):
    cutmax=max(cfg["central_cutoffs"])
    def rhs(X,u):
        r,v,vv=radius(np.array([X]))
        return [float(np.exp(-2*a*X)*v[0]*v[0])]
    sol=solve_ivp(rhs,(-cutmax,cutmax),[0.],rtol=3e-13,atol=1e-14,
        max_step=.025,dense_output=True,method="DOP853")
    if not sol.success:raise ArithmeticError(sol.message)
    results=[]
    for cutoff in cfg["central_cutoffs"]:
        for order in cfg["new_quadrature_orders"]:
            nodes,weights=leggauss(order);edges=np.linspace(-cutoff,cutoff,int(2*cutoff*cfg["cells_per_unit"])+1)
            X=((edges[:-1,None]+edges[1:,None])/2+(edges[1:,None]-edges[:-1,None])/2*nodes).ravel()
            W=((edges[1:,None]-edges[:-1,None])/2*weights).ravel()
            ubase=sol.sol(X)[0]-float(sol.sol(-cutoff)[0])
            for lam in cfg["positive_height_scales"]:
                q=quantities(X,lam);phi=q["S"]*q["rX"]/(q["r"]*q["w"])
                tilt=-float(np.dot(W,phi))
                shift=float(np.dot(W,(2*q["Q"]+q["T"])*q["rX"]-lam*ubase*phi))
                boundary=quantities(np.array([-cutoff,cutoff]),lam)
                row=dict(cutoff=cutoff,order=order,lambda_value=lam,truncated_tilt_functional=tilt,
                    truncated_shift_functional=shift,linear_ODE_relative_residual=q["relative_linear_equation_audit"],
                    boundary_radii=boundary["r"].tolist(),boundary_slopes=boundary["w"].tolist(),
                    boundary_PQT=np.stack((boundary["P"],boundary["Q"],boundary["T"]),axis=1).tolist(),
                    boundary_height_modes=[[float(boundary["states"][j]["f"][i]) for j in (2,3)] for i in (0,1)],
                    no_finite_flat_end_or_nonlinear_donor_claimed=True)
                results.append(row)
                print("ACTUAL_NEW_CENTRAL_DOUBLE_RESONANCE_FUNCTIONAL",json.dumps(row,allow_nan=False),flush=True)
    return results
def main():
    config,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);start=time.perf_counter()
    cfg=json.loads(config.read_text())
    audits=[dict(X=X,lam=lam,error=independent_angular_price(X,lam)) for X in (-2.,-.5,0.,.5,2.) for lam in (.25,1.,4.)]
    if max(x["error"] for x in audits)>1e-11:raise ArithmeticError(("Independent frequency-one extraction failed",audits))
    rows=integration(cfg)
    linear=[x["linear_ODE_relative_residual"] for x in rows]
    if max(linear)>1e-10:raise ArithmeticError(("The actual first variations do not solve the central equations",max(linear)))
    scaling=[]
    for L in cfg["central_cutoffs"]:
        for order in cfg["new_quadrature_orders"]:
            rr=[x for x in rows if x["cutoff"]==L and x["order"]==order]
            lam=np.array([x["lambda_value"] for x in rr])
            tilt=np.array([x["truncated_tilt_functional"] for x in rr])
            shift=np.array([x["truncated_shift_functional"] for x in rr])
            c=np.linalg.lstsq(np.stack((1/lam,lam),axis=1),tilt,rcond=None)[0]
            d=np.linalg.lstsq(np.stack((np.ones_like(lam),lam*lam),axis=1),shift,rcond=None)[0]
            scaling.append(dict(cutoff=L,order=order,tilt_coefficients=c.tolist(),shift_coefficients=d.tolist(),
                tilt_scaling_residual=float(np.max(abs(tilt-(c[0]/lam+c[1]*lam)))),
                shift_scaling_residual=float(np.max(abs(shift-(d[0]+d[1]*lam*lam))))))
    summary=dict(actual_central_oscillator=dict(A="7/5",a_squared="18/5",alpha="8/5"),
        direct_world_derivative_and_harmonic_extraction_audit=max(x["error"] for x in audits),
        linear_ODE_relative_audit=max(linear),functionals=rows,scale_separation=scaling,
        no_actual_matched_flat_ports_or_closed_surface_or_complete_nonlinear_branch=True,
        new_input_has_two_target_angular_kernels_and_an_unremoved_frequency_18_kernel=True,
        unresolved="Actual tail matching, lifting mode18, all-frequency inverse, nonlinear two-parameter existence, true port pose, finite macro and entire tube.",
        config_sha256=hashlib.sha256(config.read_bytes()).hexdigest(),wall_seconds=time.perf_counter()-start)
    path=out/"actual-central-double-resonance-functionals.json";path.write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_NEW_CENTRAL_DOUBLE_RESONANCE_SUMMARY",json.dumps({k:v for k,v in summary.items() if k!="functionals"},allow_nan=False),flush=True)
    print("ACTUAL_NEW_CENTRAL_DOUBLE_RESONANCE_OUTPUT_SHA256",hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":main()
