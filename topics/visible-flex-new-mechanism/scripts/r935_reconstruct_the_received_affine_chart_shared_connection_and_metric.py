"""Continue a received affine connection in the determinant-preserving sphere chart.

The four historical summaries and the selected affine summary are addressed
individually. The input fields must occur in exactly one actual affine row.
Each field checkpoint belongs to the same candidate material and time degree.
"""
import argparse
import hashlib
import json
from pathlib import Path
from time import monotonic_ns
import traceback

import numpy as np

import r935_global_rational_Gauss_chart_and_full_time_Codazzi_operator as chart
from r935_positive_common_metric_recovery_by_one_global_elliptic_operator import solve_common_elliptic
from r935_longdouble_refined_meridian_and_rotation_fields import _json_numbers
from r935_true_levi_civita_curvature_on_each_recovered_inverse_metric import result as levi_civita_read


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def main(args):
    cfg=json.loads(args.config.read_text())
    opt=cfg["search"]["affine_Codazzi"]
    data={}
    addresses={}
    for key in ("static","ring","previous","hopf","affine"):
        path=getattr(args,key)
        expected=cfg["artifacts"][key]["summary_sha256"]
        raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=expected:
            raise ValueError("received summary differs for "+key)
        data[key]=json.loads(raw)
        addresses[key]=expected
    hit=digest(args.fields)
    found=[r for r in data["affine"]["levels"] if r.get("field_checkpoint",{}).get("sha256")==hit]
    if len(found)!=1 or found[0]["level"]!=opt["received_affine_level"]:
        raise ValueError("the selected affine field is absent or belongs to another load or grid")
    args.out.mkdir(parents=True,exist_ok=True)
    record=dict(identity=cfg["identity"],source_sha256=digest(Path(__file__)),summary_addresses=addresses,
                affine_field_sha256=hit,affine_level=found[0]["level"],degrees=[],status="started",
                elliptic_degrees_are_distinct_material_candidates=True,polar_extension_certified=False,whole_sphere_Gram_certified=False,
                scope="Nodal spatial diagnostics and continuous-time Bernstein bounds on the archived cylinder. "
                      "The XYZ checks use the received affine sphere. The elliptic candidate has its own metric.")
    clock=monotonic_ns()
    excluded=0

    def save(event,extra=None):
        nonlocal excluded
        start=monotonic_ns()
        record["exclusive_science_ns"]=start-clock-excluded
        temp=args.out/"summary.tmp"
        raw=(json.dumps(_json_numbers(record),allow_nan=False,separators=(",",":"))+"\n").encode()
        temp.write_bytes(raw)
        temp.replace(args.out/"summary.json")
        print("AFFINE_CODAZZI",event,json.dumps(_json_numbers(extra or {}),allow_nan=False,separators=(",",":")),flush=True)
        excluded+=monotonic_ns()-start

    def checkpoint(name,**arrays):
        nonlocal excluded
        start=monotonic_ns()
        dest=args.out/(name+".npz")
        temp=dest.with_suffix(".tmp")
        with temp.open("wb") as stream:
            np.savez_compressed(stream,affine_field_sha256=np.array(hit),**arrays)
        temp.replace(dest)
        stamp=dict(name=dest.name,sha256=digest(dest),bytes=dest.stat().st_size)
        excluded+=monotonic_ns()-start
        return stamp

    try:
        U,d,ref,x,p,wx,wp,origin=chart.actual_source(data["static"],cfg,data["ring"],data["previous"],
                                                   data["hopf"],data["affine"],args.fields)
        record["origin"]=origin
        record["reference"]=checkpoint("actual-affine-reference",x=x,phi=p,A=ref.A,Q=ref.Q,normal=ref.n,
                                        initial_position=np.einsum("ij,...j->...i",ref.A,d["Z"]),
                                        Xs=ref.X[0],Xphi=ref.X[1],frames=ref.frames,B=ref.B,dB=ref.dB)
        save("reference",origin)
        degrees=opt.get("time_degrees",[3])
        if not degrees or len(set(degrees))!=len(degrees):
            raise ValueError("at least one distinct time degree is required")
        spatial=opt.get("elliptic_degrees",[4,8])
        instants=opt.get("position_times",[.5,1.])
        if not spatial or len(set(spatial))!=len(spatial) or not instants or any(not 0<t<=1 for t in instants):
            raise ValueError("supply distinct spatial levels and actual positive position loads in (0,1]")
        for degree in degrees:
            row=dict(time_degree=degree,positions=[],elliptic_levels=[],status="started")
            record["degrees"].append(row)
            try:
                tag="t"+str(degree)
                seed=chart.bernstein_seed(ref,wx,wp,degree)
                row["seed"]=checkpoint(tag+"-seed",M=seed["M"],dM=seed["dM"],basis=seed["basis"])
                save("seed",dict(degree=degree,checkpoint=row["seed"]))
                try:
                    from r935_freeze_and_restore_the_single_global_material_chart import snapshot
                    # U here is the original UniformRing returned by actual_source.
                    # ref.A and the Bernstein seed are exactly the ones in this row.
                    # This material chart archive is shared by this row's candidate metrics.
                    arrays=snapshot(U,ref,seed,x,p)
                    row["global_chart_snapshot"]=checkpoint(tag+"-material-chart",
                        time_seed_sha256=np.array(row["seed"]["sha256"]),
                        reference_sha256=np.array(record["reference"]["sha256"]),
                        static_summary_sha256=np.array(addresses["static"]),
                        ring_summary_sha256=np.array(addresses["ring"]),
                        previous_summary_sha256=np.array(addresses["previous"]),**arrays)
                    del arrays
                    save("global_chart_snapshot",dict(degree=degree,checkpoint=row["global_chart_snapshot"]))
                except Exception as exc:
                    row["global_chart_snapshot_error"]=repr(exc)
                    save("global_chart_snapshot_partial",dict(degree=degree,error=repr(exc),
                         traceback=traceback.format_exc()))
                fields={}
                opts={**opt,"common_connection":True,"recover_elliptic":False,"retain_time_polynomials":True}
                row["chart"]=chart.complete_read(ref,seed,opts,state_out=fields)
                row["connection"]=checkpoint(tag+"-connection",**fields)
                save("connection",dict(degree=degree,original=row["chart"]["nodal_continuous_time_round_Codazzi"],
                     shared=row["chart"]["shared_torsion_free_projection"]["fitted_nodal_all_time_Codazzi"],
                     D=row["chart"]["denominator_Bernstein_floor"],checkpoint=row["connection"]))
                fam=chart.Position(U,d,ref,x,p,seed["M"],seed["dM"])
                for t in instants:
                    position=dict(time=t)
                    row["positions"].append(position)
                    try:
                        position["affine_reference_XYZ"]=chart.hp.position(fam,None,float(t),1.,int(opt.get("position_degree",38)))
                    except Exception as exc:
                        position.update(error=repr(exc),traceback=traceback.format_exc())
                    save("position",dict(degree=degree,**position))

                def store_metric(level,coeff,state):
                    j=level["degree"]
                    output=checkpoint(tag+"-metric-"+str(j),coefficients=coeff,**state)
                    entry={**level,"checkpoint":output,
                           "global_chart_snapshot_sha256":row.get("global_chart_snapshot",{}).get("sha256")}
                    row["elliptic_levels"].append(entry)
                    save("metric",dict(degree=degree,J=j,all_nodes=level["all_archived_material_nodes"],checkpoint=output))
                    try:
                        report,physical=levi_civita_read(ref,p,j,coeff,fields,state,
                            int(opt.get("time_subdivisions",3)),max(1,int(opt.get("latitude_tile",4))))
                        entry["same_G_connections"]=report
                        if physical:
                            entry["same_G_curvature_state"]=checkpoint(tag+"-true-LC-"+str(j),**physical)
                    except Exception as exc:
                        entry["same_G_connections"]=dict(status="partial",error=repr(exc),traceback=traceback.format_exc())
                    save("same_metric_connections",dict(degree=degree,J=j,report=entry["same_G_connections"]))

                solve_common_elliptic(ref,fields["Gamma"],fields["P"],opts,on_level=store_metric)
                positions_ok=all("error" not in v for v in row["positions"])
                metrics_ok=all(v["same_G_connections"]["status"]!="partial" for v in row["elliptic_levels"])
                row["status"]="complete" if positions_ok and metrics_ok and "global_chart_snapshot" in row else "partial"
            except Exception as exc:
                row.update(status="partial",error=repr(exc),traceback=traceback.format_exc())
            save("degree",dict(degree=degree,status=row["status"],error=row.get("error"),traceback=row.get("traceback")))
        record["status"]="complete" if all(r["status"]=="complete" for r in record["degrees"]) else "partial"
    except Exception as exc:
        record.update(status="partial",error=repr(exc),traceback=traceback.format_exc())
    save("return",dict(status=record["status"],error=record.get("error"),traceback=record.get("traceback")))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    for key in ("config","static","ring","previous","hopf","affine","fields","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    main(parser.parse_args())
