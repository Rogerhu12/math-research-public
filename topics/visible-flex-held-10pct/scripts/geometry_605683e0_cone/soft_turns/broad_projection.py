"""Evaluate the native material inlet projection and true control derivatives for the R=.52 seed."""
import argparse
import json
from functools import partial
from pathlib import Path
import numpy as np

import broad_protected as broad
import material_complement as previous
import turn_profile
from exact_protected_inlet import adapter
from physical_gap_protected import get_cell
from plateau_profile import PlateauTurns
from solve import digest,model,setup,write
from steep_joint import disk_port

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","packet","out"):p.add_argument("--"+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    raw=json.loads((a.packet/"summary.json").read_text())
    if not raw["solver_success"] or raw["protection_homotopy"]!=0 or raw["config_sha256"]!=broad.DISK.sha256 or raw["modes"]!=8:
        raise ValueError("Different unflattened true R=.52 W=.30 seed")
    if digest(a.packet/"state.npz")!=raw["raw_sha256"]:raise ValueError("Different full field")
    with np.load(a.packet/"state.npz",allow_pickle=False) as z:
        parent_p=z["p"];coeff=parent_p[1:]*z["pscale"]
    turn_profile.Turns=PlateauTurns
    _,cls=setup(a.source)
    port,_=disk_port(broad.DISK)
    settings=tuple(raw["turn_caps"]);q=raw["requested_q"]
    fields=[]
    def instance(lam,m,kind):
        obj=model(cls,port,q,m,False,raw["reference_peak"],settings)
        if kind=="broad":broad.install(lam,0.,settings)(obj)
        else:adapter(lam,0.,settings,previous.material_complement)(obj)
        pars=np.zeros(m);pars[0]=parent_p[0];pars[1:8]=coeff/obj.pscale[:7]
        y=obj.initial(pars)
        return obj,obj.flow(pars[0]),y,get_cell(obj.initial.__func__,"PlanarSupportCore")
    for m in (8,12,16,24):
        for lam in (.07,.4,1.):
            row=dict(modes=m,lam=lam)
            for label in ("original","broad"):
                obj,f,y,factory=instance(lam,m,label);N=4096
                A=f.angular(N);B=f.basis(N);g=f.geo([0.],N)
                pt=obj._core.evaluate(A[1])
                true=(pt["F"],pt["Ft"]*A[2][:,None],pt["Ftt"]*A[2][:,None]**2+pt["Ft"]*A[3][:,None])
                err=[]
                for key,b,target in zip(("pos","p1","p2"),B,true):
                    projected=g[key][0]+obj.q*f.values(y[:,None],b)[0]
                    err.append(float(np.linalg.norm(projected-target,axis=1).max()))
                row[label]=dict(physical_errors=err,control=float(obj._core.tent_control),gain=float(obj._core.tent_derivative))
                if label=="broad" and m==8 and lam==.4:
                    u=np.linspace(0,np.pi,97);c=obj._core;h=1e-6
                    Gp=c.parameter_derivatives(u)
                    errs=[]
                    for j in range(8):
                        v=np.r_[q,coeff];delta=np.eye(8)[j]*h
                        plus,minus=v+delta,v-delta
                        cp=factory(plus[0],plus[1:],2);cm=factory(minus[0],minus[1:],2)
                        finite=(cp.evaluate(u)["F"]-cm.evaluate(u)["F"])/(2*h)
                        errs.append(float(abs(finite-Gp[j]).max()))
                    cplus=instance(lam+h,m,label)[0]._core;cminus=instance(lam-h,m,label)[0]._core
                    dl=(cplus.tent_control-cminus.tent_control)/(2*h)
                    row["checked_derivatives"]=dict(raw_coordinate_errors=errs,implicit_lambda=c.tent_lambda_derivative,
                                                     central_lambda=dl,difference=abs(dl-c.tent_lambda_derivative))
                    if max(errs)>5e-5 or abs(dl-c.tent_lambda_derivative)>2e-6:raise ValueError("Actual material Jacobian discrepancy")
            row["second_ratio"]=row["original"]["physical_errors"][2]/row["broad"]["physical_errors"][2]
            print(json.dumps({"actual_seed_core_projection":row}),flush=True);fields.append(row)
    write(a.out/"seed-projection.json",dict(require_full_input=raw["raw_sha256"],preexisting_physical_high_coefficients=coeff.tolist(),
        physical_radius=broad.DISK.radius,physical_slope=broad.DISK.slope,results=fields,
        scope="Fixed input higher physical coefficients, material diagnostics only. Each comparison uses its own true arc and physical gap."))
if __name__=="__main__":main()
