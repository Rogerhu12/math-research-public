"""Price the new frozen world's actual cap area against its fixed complete g.

Only new physical quadrature is performed. Every world and target parameter is
restored by its recorded identity. Quadrature convergence is a finite diagnostic;
the target-area interval alone is rigorous, inherited from the actual density
integral proof and the exact cylindrical collar primitive.
"""
import hashlib,json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from regular_disk_caps import CardinalDiskField,ClosedDiskCarrier
from actual_local_world import ExactPrimitiveGamma
from actual_radial_tensor import RadialTensor
from actual_area_metric import AreaDensity
def sha(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**x):print(tag,json.dumps(x,allow_nan=False),flush=True)
def safe_float_interval(lo,hi):
    return [float(np.nextafter(float(lo),-np.inf)),float(np.nextafter(float(hi),np.inf))]
def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_bytes());out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter()
    for k in ("world","target","primitive"):
        if sha(root/cfg[k+"_member"])!=cfg[k+"_sha256"]:raise ArithmeticError("A frozen actual input changed")
    with np.load(root/cfg["world_member"],allow_pickle=False) as p:
        C=np.asarray(p["coefficients"]);cells=int(p["cells"]);h=float(p["h"]);e=float(p["extension"]);tr=float(p["transition"])
        D=float(p["diameter_bound"])
    with np.load(root/cfg["primitive_member"],allow_pickle=False) as p:R=float(np.mean(p["R"]))
    with np.load(root/cfg["target_member"],allow_pickle=False) as p:ac=np.asarray(p["density_coefficients"])
    density=AreaDensity(RadialTensor(len(ac),R,e,tr),ac);density.prepare_primitive()
    pi_lo=Fraction("3.14159265358979323846264338327950288419716939937510")
    pi_hi=pi_lo+Fraction(1,10**50)
    Aflo=Fraction("75.81400120117065");Afhi=Fraction("75.81400226138679")
    Rlo=Fraction("3.005012752411618");Rhi=Fraction("3.005012752413619");ee=Fraction.from_float(e)
    Aglo=Aflo+2*pi_lo*Rlo*ee;Aghi=Afhi+2*pi_hi*Rhi*ee
    target_interval=safe_float_interval(Aglo,Aghi)
    if not Aglo<=Fraction.from_float(density.Astar)<=Aghi:raise ArithmeticError("The target changed its paid area density")
    curve=ExactPrimitiveGamma(root/cfg["primitive_member"])
    carrier=ClosedDiskCarrier(curve,curve.period,h,e,tr,CardinalDiskField(cells,C))
    rows=[];saved=[]
    for nr,na in cfg["quadrature_grids"]:
        if nr%2:raise ArithmeticError("Composite radial Simpson needs an even count")
        began=time.perf_counter();area=gauss=0.;minimum_density=float("inf");maximum_curvature=0.
        weights=np.where(np.arange(1,nr+1)%2,4.,2.);weights[-1]=1.
        n=nr*na
        for begin in range(0,n,cfg["point_batch"]):
            k=np.arange(begin,min(n,begin+cfg["point_batch"]));ir=k//na+1;ia=k%na
            radius=ir/nr;z=radius*np.exp(2j*np.pi*ia/na)
            w=weights[ir-1]*radius/(3*nr)*2*np.pi/na
            W=carrier.evaluate(z);T=W[:,1:3];normal=np.cross(T[:,0],T[:,1]);rho=np.linalg.norm(normal,axis=1)
            if np.min(rho)<=0:raise ArithmeticError("Actual new world lost immersion on a new quadrature point")
            N=normal/rho[:,None];II=np.einsum("nic,nc->ni",W[:,3:],N)
            K=(II[:,0]*II[:,2]-II[:,1]**2)/rho**2
            area+=float(w@rho);gauss+=float(w@(rho*K));minimum_density=min(minimum_density,float(np.min(rho)))
            G=T@T.swapaxes(1,2);B=np.empty_like(G);B[:,0,0]=II[:,0];B[:,0,1]=B[:,1,0]=II[:,1];B[:,1,1]=II[:,2]
            S=np.linalg.solve(G,B);trace=np.trace(S,axis1=1,axis2=2);det=np.linalg.det(S)
            disc=np.sqrt(np.maximum(0,trace*trace-4*det));kap=.5*np.maximum(abs(trace+disc),abs(trace-disc))
            maximum_curvature=max(maximum_curvature,float(np.max(kap)))
            if cfg["retain_worst_geometry_points"]:
                select=np.argsort(kap)[-min(16,len(kap)):]
                saved.append((z[select],kap[select]))
        row=dict(radial_intervals=nr,angular_points=na,actual_points=n,
            true_physical_cap_area_quadrature=area,gauss_mass_quadrature=gauss,
            gauss_mass_error_vs_two_pi=gauss-2*np.pi,minimum_area_density=minimum_density,
            sampled_maximum_curvature=maximum_curvature,
            numerical_cap_area_relative_mismatch=abs(area/density.Astar-1),
            numerical_whole_bare_area_relative_mismatch=abs((2*area+2*h*curve.period)/(2*density.Astar+2*h*curve.period)-1),
            seconds=time.perf_counter()-began)
        rows.append(row);emit("ACTUAL_NEW_WORLD_AREA_QUADRATURE",**row)
        (out/"area-quadrature-history.json").write_text(json.dumps(rows,indent=2)+"\n")
    if saved:
        zz=np.concatenate([a for a,b in saved]);kk=np.concatenate([b for a,b in saved])
        take=np.argsort(kk)[-4096:]
        np.savez_compressed(out/"new-independent-area-quadrature-focal-feet.npz",material_points=zz[take],actual_curvature=kk[take])
    result=dict(status="completed",actual_world_sha256=cfg["world_sha256"],fixed_complete_target_sha256=cfg["target_sha256"],
        rigorous_target_cap_area_interval=target_interval,
        rigorous_target_cap_area_lower_numerator=str(Aglo.numerator),rigorous_target_cap_area_lower_denominator=str(Aglo.denominator),
        rigorous_target_cap_area_upper_numerator=str(Aghi.numerator),rigorous_target_cap_area_upper_denominator=str(Aghi.denominator),
        target_area_identity="Astar=Af+2*pi*R*e; the same formal true density and flat-collar integral",
        target_area_proof_native_run=48140806819,numerical_target_Astar=density.Astar,
        quadrature=rows,finest_area_difference=abs(rows[-1]["true_physical_cap_area_quadrature"]-rows[-2]["true_physical_cap_area_quadrature"]),
        physical_area_is_only_numerical_not_a_continuous_exclusion=True,
        actual_world_and_material_parameters_unchanged=True,no_earlier_optimizer_repeated=True,
        common_metric_or_completion_claimed=False,seconds=time.perf_counter()-start)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    emit("ACTUAL_NEW_WORLD_FIXED_TARGET_AREA_RESULT",**result)
if __name__=="__main__":main()
