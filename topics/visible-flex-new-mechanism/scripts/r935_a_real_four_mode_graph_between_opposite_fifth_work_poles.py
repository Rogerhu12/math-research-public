"""Select a numerical fifth-work zero on a real four-mode profile slice."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r935_spectral_half_line_and_consistent_polar_work import SpectralGrid
from r935_two_secondary_pole_balanced_fifth_work import SpectralFifth


def run(old,received,cfg,out,group):
    begin=monotonic_ns()
    excluded=0
    doc=dict(identity=cfg["identity"],group=group,static=cfg["static"],
             received=cfg["received"],attempts=[],
             status="continuing",certification="floating actual-parameter continuation only")

    def io(fn):
        nonlocal excluded
        started=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-started
    def emit(label,value):
        io(lambda:print("R935_FIFTH_GRAPH",group,label,
                        json.dumps(value,separators=(",",":"),allow_nan=False),flush=True))
    def save():
        doc["exclusive_science_ns"]=monotonic_ns()-begin-excluded
        def write():
            out.mkdir(parents=True,exist_ok=True)
            p=out/"summary.tmp"
            p.write_text(json.dumps(doc,separators=(",",":"),allow_nan=False)+"\n")
            p.replace(out/"summary.json")
        io(write)

    sigma=Fraction(old["sigma"])
    source=next(r for r in received["states"] if r["rank"]==cfg["rank"])
    modes,indices=source["modes"],source["indices"]
    extra=modes[2:]
    c0=np.array(source["levels"][-1]["coefficients"])
    opts=cfg["search"]
    n,length=opts["fit_grid"]
    grid=SpectralGrid(old,cfg,n,length)
    grid.set(c0)
    original,A=grid.equations(modes,indices)
    U,sing,Vh=np.linalg.svd(A,full_matrices=False)
    if sing[-1]<=1.e-10*sing[0]:
        raise ArithmeticError("the received four spectral differentials lost rank")
    B=Vh.T@np.diag(1/sing)@U.T
    doc.update(sigma=str(sigma),modes=modes,indices=indices,
               source_coefficients=c0.tolist(),affine_slice=B.tolist(),
               spectral_singular_values=sing.tolist(),original_spectral_residual=original.tolist())
    sign=-1 if group==0 else 1
    anchor=min((r for r in source["levels"][-1]["response"]["roots"] if sign*r["x"]>.01),
               key=lambda r:abs(abs(r["x"])-.12))["x"]
    closest=None

    def fit(target,guess):
        v=guess.copy()
        for iteration in range(opts["iterations"]):
            c=c0+B@v
            grid.set(c)
            values,J=grid.equations(modes,indices)
            residual=values-target
            norm=float(np.linalg.norm(residual))
            if norm<opts["tolerance"]:
                return v,c,dict(norm=norm,iterations=iteration,normalized=values.tolist())
            dv=np.linalg.solve(J@B,-residual)
            dc=B@dv
            dv*=min(1.,opts["step"]/(1.e-30+np.linalg.norm(dc)))
            accepted=False
            for step in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                vv=v+step*dv
                cc=c0+B@vv
                if np.max(np.abs(cc))>opts["bound"]:
                    continue
                try:
                    grid.set(cc)
                    ff,_=grid.equations(modes,indices)
                except ArithmeticError:
                    continue
                if np.linalg.norm(ff-target)<norm*(1-1.e-4*step):
                    v=vv
                    accepted=True
                    break
            if not accepted:
                break
        c=c0+B@v
        grid.set(c)
        values,_=grid.equations(modes,indices)
        return v,c,dict(norm=float(np.linalg.norm(values-target)),iterations=iteration+1,
                        normalized=values.tolist())

    def evaluate(parameter,epsilon,guess):
        k,l=extra
        target=np.array([0.,0.,epsilon*parameter/(k*k-1),
                         -epsilon*(1-parameter)/(l*l-1)])
        v,c,fitrec=fit(target,guess)
        if fitrec["norm"]>opts["response_tolerance"]:
            raise ArithmeticError("actual four-spectral fit failed: "+str(fitrec["norm"]))
        work=SpectralFifth(grid,opts["angles"],modes,indices,sigma)
        data=work.data(extra)
        rays=[r for r in data["roots"] if sign*r["x"]>.01]
        if not rays:
            raise ArithmeticError("the selected physical quartic branch disappeared")
        ray=min(rays,key=lambda r:abs(r["x"]-anchor))
        value=work.value(ray["x"],np.sqrt(ray["s"]),extra)
        gaps={}
        for j in range(2,44):
            if j in modes:
                continue
            index=grid.closest(j)
            gaps[str(j)]=dict(index=index,eigenvalue=grid.mode(j,index)[0])
        rec=dict(parameter=parameter,epsilon=epsilon,coordinates=v.tolist(),
                 coefficients=c.tolist(),fit=fitrec,ray=ray,
                 reciprocity=data["quartic_reciprocity"],work=value,
                 sampled_other_mode_gaps=gaps)
        emit("point",dict(parameter=parameter,epsilon=epsilon,fit=fitrec,
             x=ray["x"],canonical_x=ray["spectral_equatorial_ratio"],q_squared=ray["s"],
             H=value["product_objective"],full=value["restored_full_work"],
             regular=value["regular"],residues=value["residues"],
             projections=value["projections"],metric=value["low_order_metric"],
             min_other_gap=min(abs(x["eigenvalue"]) for x in gaps.values()),
             axis_geometry=value["axis_geometry"]))
        return rec

    try:
        for epsilon in opts["epsilons"]:
            attempt=dict(epsilon=epsilon,points=[])
            doc["attempts"].append(attempt)
            try:
                left=evaluate(0.,epsilon,np.array([0.,0.,0.,-epsilon/(extra[1]**2-1)])-original)
                attempt["points"].append(left);save()
                right=evaluate(1.,epsilon,np.array(left["coordinates"]))
                attempt["points"].append(right);save()
                fl=left["work"]["product_objective"]
                fr=right["work"]["product_objective"]
                if fl*fr>=0:
                    attempt["status"]="no opposite actual endpoint signs";save();continue
                scale=max(abs(fl),abs(fr))
                best=min((left,right),key=lambda r:abs(r["work"]["product_objective"]))
                for it in range(opts["bisections"]):
                    middle=(left["parameter"]+right["parameter"])/2
                    guess=(np.array(left["coordinates"])+np.array(right["coordinates"]))/2
                    rec=evaluate(middle,epsilon,guess)
                    attempt["points"].append(rec);save()
                    fm=rec["work"]["product_objective"]
                    if abs(fm)<abs(best["work"]["product_objective"]):
                        best=rec
                    if abs(fm)<=opts["relative_work_tolerance"]*scale:
                        break
                    if fm*fl>0:
                        left,fl=rec,fm
                    else:
                        right,fr=rec,fm
                attempt["bracket"]=[left["parameter"],right["parameter"]]
                attempt["best"]=best
                attempt["status"]="opposite numerical faces and selected numerical interior work"
                doc["selected"]=dict(coefficients=best["coefficients"],coordinates=best["coordinates"],
                    x=best["ray"]["x"],q=float(np.sqrt(best["ray"]["s"])),
                    parameter=best["parameter"],epsilon=epsilon,
                    product_objective=best["work"]["product_objective"],
                    relative_product_objective=abs(best["work"]["product_objective"])/scale)
                fixed=[]
                doc["fixed_selected_metric"]=fixed
                for nn,LL,angles in opts["fixed_refinements"]:
                    gg=SpectralGrid(old,cfg,nn,LL)
                    gg.set(np.array(best["coefficients"]))
                    ww=SpectralFifth(gg,angles,modes,indices,sigma)
                    vv=ww.value(doc["selected"]["x"],doc["selected"]["q"],extra)
                    rr=dict(count=nn,length=LL,angles=angles,work=vv,
                            linear=ww.linear_diagnostic(),
                            primary_eigenvalues=[gg.mode(j,i)[0] for j,i in zip(modes,indices)])
                    fixed.append(rr)
                    emit("frozen_metric",rr);save()
                doc["status"]="selected floating interior fifth work; strict graph proof and large family still open"
                break
            except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as error:
                attempt["error"]=repr(error);emit("attempt_error",repr(error));save()
        if "selected" not in doc:
            doc["status"]="all requested actual graph attempts returned without a selected interior"
    finally:
        save();emit("exclusive_science_ns",doc["exclusive_science_ns"])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("static","received","config","out"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--group",type=int,required=True)
    a=p.parse_args()
    run(json.loads(a.static.read_text()),json.loads(a.received.read_text()),
        json.loads(a.config.read_text()),a.out,a.group)
