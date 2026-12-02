"""Locate the membrane principal-strain peak on an archived q151 coefficient field."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_free_spline import FreeShell, _coordinates, _gauss, _meridians
from amplitude_native_quadrature import NativeQuadrature
from koiter import eig_generalized
from q151_geometry import Q151Geometry
from q151_ritz import D
from run_amplitude import sha, write


def metric(p,u):
    values=np.empty((len(p),2,2))
    values[:,0,0]=np.einsum("ij,ij->i",p,p)
    values[:,1,1]=np.einsum("ij,ij->i",u,u)
    values[:,0,1]=values[:,1,0]=np.einsum("ij,ij->i",p,u)
    return values


def principal_pct(view,x,chart,side,q,u):
    natural,mats=FreeShell.evaluation_design(view,chart,side,q,u)
    natural=natural.reshape(-1,6,3)
    p0,u0=natural[:,1],natural[:,2]
    p=p0+(mats[1]@x).reshape(-1,3)
    v=u0+(mats[2]@x).reshape(-1,3)
    a0=metric(p0,u0)
    ep=100*eig_generalized(.5*(metric(p,v)-a0),a0)
    return ep.reshape(len(q),len(u),2)


def scan(view,x,sets,top,chunk_points):
    cells={}
    axes={}
    for kind,chart,side,qs,us in sets:
        axes[(kind,chart,side)]=(qs,us)
        nu=len(us)
        batch=max(1,chunk_points//nu)
        t_all=_coordinates(chart,side,qs)[0]
        u_cell=np.minimum((us*view.n_angular/(2*np.pi)).astype(int),view.n_angular-1)
        t_cell=np.clip(((1.+t_all)*(.5*view.n_meridian)).astype(int),0,view.n_meridian-1)
        for start in range(0,len(qs),batch):
            stop=min(len(qs),start+batch)
            ep=principal_pct(view,x,chart,side,qs[start:stop],us)
            peak=np.max(np.abs(ep),axis=2)
            if not np.isfinite(peak).all():
                raise ArithmeticError(f"Non-finite strain at {kind}/{chart}/{side}, row {start}")
            for j in np.unique(t_cell[start:stop]):
                iq=np.flatnonzero(t_cell[start:stop]==j)
                for k in np.unique(u_cell):
                    iu=np.flatnonzero(u_cell==k)
                    subset=peak[np.ix_(iq,iu)]
                    idx=np.argmax(subset)
                    bi,ai=np.unravel_index(idx,subset.shape)
                    val=float(subset[bi,ai])
                    key=(kind,chart,side,int(j),int(k))
                    if key in cells and val<=cells[key]["abs_peak_pct"]:
                        continue
                    b,a=int(iq[bi]),int(iu[ai])
                    vals=ep[b,a]
                    cells[key]=dict(grid=kind,chart=chart,side=side,meridian_cell=int(j),angle_cell=int(k),
                        q_index=start+b,u_index=a,q=float(qs[start+b]),u_rad=float(us[a]),
                        u_deg=float(np.rad2deg(us[a])),normalized_meridian=float(t_all[start+b]),
                        principal_pct=vals.tolist(),abs_peak_pct=val,
                        signed_peak_pct=float(vals[np.argmax(np.abs(vals))]))
    ordered=sorted(cells.values(),key=lambda r:-r["abs_peak_pct"])
    best_per_pass={}
    for r in ordered:
        best_per_pass.setdefault(r["grid"],r)
    retained=ordered[:top]
    # Record each grid's winner even when a slightly larger mirror-related peak
    # in a different pass occupies the requested list of top cells.
    neighborhoods=[]
    for r in best_per_pass.values():
        qs,us=axes[(r["grid"],r["chart"],r["side"])]
        j,k=r["q_index"],r["u_index"]
        iq=np.unique(np.clip([j-1,j,j+1],0,len(qs)-1))
        iu=np.array([(k-1)%len(us),k,(k+1)%len(us)])
        value=principal_pct(view,x,r["chart"],r["side"],qs[iq],us[iu])
        neighborhoods.append(dict(grid=r["grid"],chart=r["chart"],side=r["side"],
            q=qs[iq].tolist(),u_deg=np.rad2deg(us[iu]).tolist(),
            abs_peak_pct=np.max(np.abs(value),axis=2).tolist()))
    return dict(maximum=ordered[0],per_pass=best_per_pass,top_cells=retained,
                winning_sample_neighbors=neighborhoods,cell_indices="zero based, normalized t in [-1,1] and material u in [0,2pi)")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("receipt","states","cache","out"):
        parser.add_argument("--"+key,required=True,type=Path)
    parser.add_argument("--index",required=True,type=int)
    parser.add_argument("--state",choices=("current","compact"),default="current")
    parser.add_argument("--grid",choices=("compact","native","both"),default="compact")
    parser.add_argument("--expected-compact-peak-pct",type=float)
    parser.add_argument("--cap-witness",type=Path,help="Small archived-coordinate certificate; all axis hashes must agree")
    parser.add_argument("--top",type=int,default=12)
    parser.add_argument("--chunk-points",type=int,default=2048)
    a=parser.parse_args()
    doc=json.loads(a.receipt.read_text())
    if not 0<=a.index<len(doc["records"]) or a.top<1 or a.chunk_points<1:
        raise ValueError("Invalid row, cell count, or batch size")
    row=doc["records"][a.index]
    mesh=doc["mesh"]
    if mesh["family_order"]!=24 or mesh["frame"]!="polar_caps":
        raise ValueError("This replay expects a polar F24 saved space")
    for name,expected in doc["input_sha256"].items():
        if sha(a.cache/name)!=expected:
            raise ValueError("Source geometry hash mismatch: "+name)
    entry=row["state"]
    if a.state=="compact" and row.get("native_readback"):
        entry=row.get("original_compact_state") or row["solver_state_before_native_polish"]
    path=a.states/entry["file"]
    if path.name!=entry["file"] or sha(path)!=entry["sha256"]:
        raise ValueError("Coefficient filename or hash mismatch")
    x=np.load(path,allow_pickle=False)
    nm,nu=mesh["n_meridian"],mesh["n_angular"]
    expected_n=3*(6+(nm-1)*nu)+28
    if x.shape!=(entry["coefficients"],) or len(x)!=expected_n or not np.isfinite(x).all():
        raise ValueError("Wrong coefficient count, order, or finiteness")
    geom=Q151Geometry.from_cache(a.cache)
    scale=150./(geom.height if doc["size"]=="H150" else D)
    view=SimpleNamespace(geometry=geom,length=scale,n_meridian=nm,n_angular=nu,family_order=24)
    src=Path(__file__).resolve().parent
    out=dict(source_sha256={n:sha(src/n) for n in (Path(__file__).name,"amplitude_free_spline.py",
             "q151_geometry.py","q151_ritz.py","koiter.py","amplitude_native_quadrature.py")},
             parent_receipt=a.receipt.name,parent_receipt_sha256=sha(a.receipt),
             parent_source_commit=doc["source_commit"],parent_run_id=doc["run_id"],state=entry,
             case=doc["case_id"],mesh=mesh,alpha_deg=row["alpha_deg"],fraction=row["fraction"],
             input_sha256=doc["input_sha256"],physical_quantity="absolute extreme of both mid-surface principal strains, percent",
             source_coordinate="shoulder q=generator coordinate; cap q=radius, in unscaled geometry units",
             equilibrium_solves=0,grids={})
    if a.grid in ("compact","both"):
        order=mesh["quad"]
        u,_=_gauss(np.linspace(0.,2*np.pi,nu+1),order)
        meridians=_meridians(nm,order,geom,mesh.get("split_source",False),
                             mesh.get("radial_refine",1),mesh.get("source_stride",0))
        sets=[("compact",chart,side,q,u) for side,chart,q,*_ in meridians]
        out["grids"]["compact"]=scan(view,x,sets,a.top,a.chunk_points)
        expected=a.expected_compact_peak_pct
        if expected is None and not row.get("native_readback"):
            expected=row["mid_peak_pct"]
        if expected is not None:
            actual=out["grids"]["compact"]["maximum"]["abs_peak_pct"]
            out["compact_replay_check"]=dict(expected_pct=expected,observed_pct=actual,
                difference_percentage_points=actual-expected,pass_at_1e_minus_8_pct=abs(actual-expected)<1e-8)
            if not out["compact_replay_check"]["pass_at_1e_minus_8_pct"]:
                write(a.out,out)
                raise ValueError("Compact peak does not reproduce the saved scalar")
    if a.grid in ("native","both"):
        cfg=doc["parameters"]
        plan=NativeQuadrature(geom,cfg["readback_gauss"],cfg["readback_n_angle"],cfg["native_quadrature"])
        rb=row.get("native_readback",{})
        if rb.get("state_sha256")==entry["sha256"] and rb.get("native_peak_search_performed"):
            from amplitude_restore_cap_axes_c813950b import restore
            witness=json.loads(a.cap_witness.read_text())["packed_cap_axes"] if a.cap_witness else None
            out["independent_machine_quadrature"]=plan.metadata()
            plan,proof=restore(plan,rb["native_quadrature"],witness)
            out["recovered_axis_evidence"]=proof
            out["coordinate_reader_sha256"]=sha(src/"amplitude_restore_cap_axes_c813950b.py")
        sets=[]
        for side in (1,-1):
            for chart in ("shoulder","cap"):
                q,_,u,_=plan.integration(chart,side)
                sets.append(("integration",chart,side,q,u))
                q,u=plan.peak_search(chart,side)
                sets.append(("extrema",chart,side,q,u))
        out["native_quadrature"]=plan.metadata()
        out["grids"]["native"]=scan(view,x,sets,a.top,a.chunk_points)
        rb=row.get("native_readback",{})
        if rb.get("state_sha256")==entry["sha256"] and rb.get("native_peak_search_performed"):
            if (rb["native_quadrature_identity"]!=plan.metadata()["integration_sha256"] or
                    rb["native_peak_grid_identity"]!=plan.metadata()["peak_rule_sha256"]):
                raise ValueError("The archived native scope differs")
            delta=out["grids"]["native"]["maximum"]["abs_peak_pct"]-rb["mid_peak_pct"]
            out["native_replay_difference_percentage_points"]=delta
            if abs(delta)>1e-8:
                write(a.out,out)
                raise ValueError("Native peak does not reproduce the saved scalar")
    write(a.out,out)
    print(json.dumps({k:v["maximum"] for k,v in out["grids"].items()}))


if __name__=="__main__":
    main()
