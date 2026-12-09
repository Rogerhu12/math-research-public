"""Independently difference every new sparse row type on measured world jets from the same torus."""
import ast
import importlib
import json
import sys
import types
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

import r940_assemble_all_material_coordinate_world_and_free_metric_columns_for_each_actual_log_focal_and_rolling_contact as local


def library():
    # Load the exact cardinal and design functions without importing their
    # unrelated old geometry/oracle dependencies. Both files are hash checked.
    source="r940_compute_three_true_material_derivatives_of_the_composed_parallel_torus_and_check_its_three_scalar_residuals"
    fit_name="r940_fit_a_single_smooth_periodic_common_metric_to_the_registered_torus_with_positive_coefficients_and_full_matrix_cuts"
    fit=types.ModuleType(fit_name)
    fit.np=np
    fit.SP=BSpline.basis_element(np.arange(7.),extrapolate=False)
    fit.orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]
    for name,target in ((source,"spline_all"),(fit_name,"design")):
        path=Path(__file__).with_name(name+".py")
        tree=ast.parse(path.read_text())
        func=next(f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name==target)
        exec(compile(ast.Module(body=[func],type_ignores=[]),str(path),"exec"),fit.__dict__)
    sys.modules[fit_name]=fit
    return importlib.import_module("r940_differentiate_the_full_log_tensor_of_physical_material_splines_in_the_proved_global_torus_chart_with_a_shared_free_metric")


def main():
    mat=library()
    data=np.load(next(Path(".").rglob("same-materials-all-real-times-physical-reference.npz")))
    idx=np.array([0,5,12,24,35,42,48])
    nodes=np.r_[0,1,np.linspace(2,len(data["labels"])-1,91,dtype=int)]
    w=data["world_six"][idx][:,nodes]
    T=w[:,:,1:3];H=(T@T.swapaxes(-1,-2)).mean(axis=0)
    m=mat.JetTensor(w,H,data["labels"][nodes],idx/48)
    kd=local.LocalRows(m);rng=np.random.default_rng(20181)
    smoke=local.verify(kd,.954)
    d=rng.normal(size=m.nvars);d/=np.max(abs(d))
    co,hh=m.parts(d);jet=m.spatial(co)
    scale=2.e-5/(1+np.linalg.norm(kd.gwhite@jet[:,:,1:3],axis=(-1,-2)).max())
    rows=[];base=[];descriptions=[]
    for t in range(len(w)):
        for p in range(len(nodes)):
            v,j=kd.log(t,p);rows.extend(j[i] for i in range(3));base.extend(v)
            descriptions.extend([("log",t,p,i) for i in range(3)])
            for s in (-1,1):
                v,j=kd.focal(t,p,s,.954);rows.extend(j[i] for i in range(3));base.extend(v)
                descriptions.extend([("focal",t,p,s,i) for i in range(3)])
            q=(p+1+int(rng.integers(0,len(nodes)-1)))%len(nodes)
            for s in (-1,1):
                v,j=kd.ball(t,p,q,s,.954);rows.append(j);base.append(v)
                descriptions.append(("ball",t,p,q,s))
            v,j=kd.distance(t,p,q);rows.append(j);base.append(v);descriptions.append(("distance",t,p,q))
    A=sparse.vstack(rows,format="csr");base=np.asarray(base)
    def prices(alpha):
        y,log=m.finite(d,alpha)
        tang=y[:,:,1:3];g=tang@tang.swapaxes(-1,-2)
        normal=np.cross(tang[:,:,0],tang[:,:,1]);normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
        ii=(np.einsum("tpac,tpc->tpa",y[:,:,3:],normal)[:,:,[0,1,1,2]]).reshape(*y.shape[:2],2,2)
        lcmp=np.einsum("cij,tpij->tpc",local.COMPONENTS,log)
        pc={s:np.einsum("cij,tpij->tpc",local.COMPONENTS,kd.gwhite@(g+s*.954*ii)@kd.gwhite.swapaxes(-1,-2)) for s in (-1,1)}
        values=[]
        for kind,t,p,*extra in descriptions:
            if kind=="log":
                values.append(lcmp[t,p,extra[0]])
            elif kind=="focal":
                s,i=extra;values.append(pc[s][t,p,i])
            else:
                q=extra[0];delta=y[t,q,0]-y[t,p,0]
                if kind=="distance":
                    values.append(np.linalg.norm(delta))
                else:
                    d0=w[t,q,0]-w[t,p,0];s=extra[1]
                    values.append((2*s*.954*(normal[t,p]@delta)-delta@delta)/(d0@d0))
        return np.asarray(values)
    zero=prices(0)
    predicted=A@d
    rel=lambda v,ref:float(np.max(abs(v)/(1+abs(ref))))
    equal=rel(zero-base,base)
    checks=[]
    for h in (scale,scale/3,scale/9):
        central=(prices(h)-prices(-h))/(2*h)
        checks.append({kind:rel((central-predicted)[[v[0]==kind for v in descriptions]],predicted[[v[0]==kind for v in descriptions]]) for kind in ("log","focal","ball","distance")})
    a=rng.normal(size=len(base))
    transpose=abs(float(a@(A@d))-float(d@(A.T@a)))/(1+np.linalg.norm(a)*np.linalg.norm(A@d))
    if equal>1.e-10 or max(min(val[k] for val in checks) for k in checks[0])>1.5e-5 or transpose>1.e-12:
        raise ArithmeticError(("full sparse measured physical differential",equal,checks,transpose))
    out=dict(actual_source_run=48179323042,world_coordinate_system="stored original raw chart",
        model="complete physical derivatives at genuine slices with a stationary mean local reference",
        phases=idx.tolist(),material_count=len(nodes),columns=int(m.nvars),world_columns=int(m.nd),
        complete_rows=A.shape[0],nonzeros=A.nnz,central_steps=[scale,scale/3,scale/9],checks=checks,
        zero_step_discrepancy=equal,transpose=transpose,direct_check=smoke)
    Path("full-sparse-torus-derivative-audit.json").write_text(json.dumps(out,indent=2))
    print("RESULT "+json.dumps(out,separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
