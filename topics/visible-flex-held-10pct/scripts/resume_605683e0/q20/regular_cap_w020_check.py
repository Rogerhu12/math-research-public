"""Exercise the new W=.20 metric from zero at two resolutions and check its bound operator in Cartesian coordinates."""
import argparse
import json
from pathlib import Path
import numpy as np
from regular_cap_darboux import digest,write
from regular_cap_factory import FIXED_W020
from regular_cap_map import RegularCapDN

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path,required=True)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True);metric=FIXED_W020
    h=np.zeros(24);h[0]=-.001
    old=RegularCapDN(24,16,24);new=metric.solver(24,16,24)
    oldr=old(np.zeros(24));z=new(np.zeros(24))
    physical_D=metric.linear_slopes()
    assert oldr["metric_sha256"]!=z["metric_sha256"]==metric.sha256
    assert oldr["mean_total_outward_slope"]==old.slope and z["mean_total_outward_slope"]==metric.slope
    slopes=np.asarray(z["slope_jacobian"]);assert slopes.shape==(24,24)
    out=[]
    for M,n in ((24,16),(32,24)):
        solver=metric.solver(M,n,24);reply=solver(h)
        f=args.out/("field-"+str(M)+".npz");np.savez_compressed(f,b=solver.b,H=solver.H,metric=metric.sha256)
        check=metric.solver(M,n,24);check.initialize(f)
        v=np.cos(np.arange(24)*1.113);v/=np.linalg.norm(v);eps=1.e-7
        yp=check(h+eps*v,False);check.initialize(f);ym=check(h-eps*v,False)
        approx=(np.asarray(yp["slope"])-np.asarray(ym["slope"]))/(2*eps)
        exact=np.asarray(reply["slope_jacobian"])@v
        diff=float(np.max(abs(approx-exact))/np.max(abs(exact)))
        assert diff<5e-6
        summary,ring,X=metric.cartesian(solver.b,solver.H,257,384)
        assert summary["metric_samples_max"]<1e-6
        sf=args.out/("ring-"+str(M)+".npz");np.savez_compressed(sf,**ring)
        write(args.out/("response-"+str(M)+".json"),reply)
        row=dict(modes=M,radial=n,H=h.tolist(),field_sha256=digest(f),ring_sha256=digest(sf),
                 projected=reply["projected_residual"],full=reply["full_darboux_grid_max"],minA=reply["minimum_A"],
                 minD=reply["min_horizontal_discriminant"],slope=reply["slope"][:2],Jv_relative=diff,cartesian=summary)
        out.append(row);print(json.dumps(row),flush=True)
    ret=dict(metric_sha256=metric.sha256,old_zero_slope=oldr["mean_total_outward_slope"],
             new_zero_slope=z["mean_total_outward_slope"],Jacobi_D=physical_D,zero_discrete_diagonal=np.diag(slopes).tolist(),
             zero_cross_max=float(abs(slopes-np.diag(np.diag(slopes))).max()),
             trial=out,scope="New W=.20, pure physical H2=-.001 diagnostic, independent of any shoulder.")
    write(args.out/"return.json",ret)
if __name__=="__main__":main()
