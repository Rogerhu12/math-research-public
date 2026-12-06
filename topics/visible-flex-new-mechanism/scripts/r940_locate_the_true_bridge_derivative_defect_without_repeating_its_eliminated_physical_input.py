"""Diagnose the failed derivative on retained six jets, without replaying the eliminated geometry."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

def main(cfg,out):
    out.mkdir(parents=True,exist_ok=True)
    spec=importlib.util.spec_from_file_location("retained_bridge",cfg["model_source"])
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    old=json.loads(Path(cfg["model_configuration"]).read_text())
    data=np.load(cfg["retained_field"]);x=data["radial"];u=data["angle"]
    arrays=[data[k] for k in ("world","dx","du","dxx","dxu","duu")]
    mod.hard_radius=lambda:(float(data["hard_rim_radius"]),float(data["unit_quarter_height"]))
    mod.minimal=lambda x,u,*args:[np.zeros((len(x),len(u),3)) for _ in range(6)]
    weights=np.diff(np.r_[0,(x[1:]+x[:-1])/2,1])
    class Restored(mod.Model):
        def __init__(self):
            super().__init__(old,"inner",x,u,weights)
            self.zero=np.r_[np.zeros(3*self.nc),float(data["phase"])]
            self.initial_plane=mod.Model.fields(self,self.zero)[0]
        def fields(self,z):
            vals,phase=mod.Model.fields(self,z)
            return [v-p+ref for v,p,ref in zip(vals,self.initial_plane,arrays)],phase
    model=Restored();z=model.zero
    start=model.evaluate(z)["report"]
    print("RESTORED_SIX_JET_ONLY_INITIAL",json.dumps(start),flush=True)
    J=model.jac(z);rng=np.random.default_rng(940)
    mixed=rng.normal(size=len(z));mixed/=np.linalg.norm(mixed)
    spatial=mixed.copy();spatial[-1]=0;spatial/=np.linalg.norm(spatial)
    phase=np.zeros_like(z);phase[-1]=1
    rows=[];n=len(x)*len(u)
    labels=["E","mixed","G","negative_curvature","positive_curvature","area","regularization"]
    sections=[slice(k*n,(k+1)*n) for k in range(6)]+[slice(6*n,None)]
    for label,direction in (("mixed",mixed),("spatial",spatial),("phase",phase)):
        expected=J@direction
        for step in (2e-6,2e-7,2e-8):
            observed=(model.fun(z+step*direction)-model.fun(z-step*direction))/(2*step)
            parts=[]
            for name,ix in zip(labels,sections):
                aa=expected[ix];bb=observed[ix];err=aa-bb
                rec=dict(component=name,norm_expected=float(np.linalg.norm(aa)),
                         norm_observed=float(np.linalg.norm(bb)),absolute_norm_error=float(np.linalg.norm(err)),
                         max_absolute_error=float(np.max(abs(err))) if len(err) else 0.)
                if len(err) and name!="regularization":
                    k=int(np.argmax(abs(err)))
                    rec.update(radial=float(x[k//len(u)]),angle=float(u[k%len(u)]),
                               analytic=float(aa[k]),difference=float(bb[k]))
                parts.append(rec)
            row=dict(direction=label,step=step,components=parts)
            rows.append(row);print("RETAINED_FIELD_DERIVATIVE_COMPONENTS",json.dumps(row),flush=True)
    output=dict(initial=start,new_bare_geometry_points=0,old_fit_iterations=0,rows=rows)
    (out/"derivative-components.json").write_text(json.dumps(output,indent=2)+"\n")
    np.savez_compressed(out/"retained-derivative-directions.npz",x=x,u=u,mixed=mixed,spatial=spatial,phase=phase)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",required=True);p.add_argument("--out",required=True)
    a=p.parse_args();main(json.loads(Path(a.config).read_text()),Path(a.out))
