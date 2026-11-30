"""Read an accepted microscopic shooting field and enforce its fixed physical provenance."""
import gzip
import json

import numpy as np

def read_physical_packet(path, design, connector_sha):
    record=json.loads(gzip.decompress(path.read_bytes()))
    source=record["source"]
    expected={
        "fixed_connector":connector_sha,"template_config":design["source_old_G_config"],
        "template_port":design["source_old_G_port"],"h":design["h"],
        "gamma":design["vertical_over_h_squared"],"new_micro_radius":design["r_inner"],
        "new_cut_w":design["scaled_template_cut_w"],"source_true_regular_field":design["actual_regular_field"],
    }
    if any(source.get(k)!=v for k,v in expected.items()):
        raise ValueError("The native packet belongs to a different physical geometry")
    resp=record["response"];cp=resp.get("checkpoint",{});req=record["request"]
    H=np.asarray(req["height"],dtype=float);field=np.asarray(cp.get("states",[]),dtype=float)
    J=np.asarray(resp.get("heightJetJacobian",[]),dtype=float)
    domain=[resp.get("minA",0),resp.get("minD",0)]
    audit=resp.get("audit") or {}
    par=cp.get("parameters",{})
    tol=min(1e-9,record["config"]["solveTolerance"]);blocks=resp.get("blocks") or {}
    depth=par.get("physicalDepth");M=par.get("modes")
    if M==32 and (depth!=8 or source.get("active_physical_graph")!="79e40df16a89d984ab29383f1e6efd64cbc172f83fc86ef62279c0400589a6a2"):
        raise ValueError("Different fixed 32-mode physical graph")
    if depth==10 and not (source.get("physical_cell_count")==10 and source.get("active_physical_graph")=="19c2d0d771b39fa4d244a3442d7abf8ba7856ac1678caf30add02cbf4c6d1c26"):
        raise ValueError("Unrecognized longer physical graph")
    if depth not in (8,10) or par.get("shootingParts")!=16 or M not in (24,32):raise ValueError("Different fixed threefold grid")
    if not (resp.get("converged") is True and H.shape==(M,) and np.isfinite(H).all()
            and list(H)==source["input_H"]==cp.get("cutHeight")
            and field.shape==(144*depth+1,2*M) and np.isfinite(field).all() and J.shape==(M*(3*M+2),) and np.isfinite(J).all()
            and cp.get("rawNode")==list(range(0,144*depth+1,144)) and set(blocks)=={"cut","shooting","far"}
            and max(blocks.values())<tol and 0<=resp["residual"]<tol and min(domain)>0
            and audit.get("minD",0)>0 and audit.get("minLeading",0)>0
            and par.get("horizontalScale")==design["h"] and par.get("verticalOverHorizontalSquared")==design["vertical_over_h_squared"]
            and par.get("constructor")=="threefold_microtail_scaled_physical_v1" and par.get("sourceMetric")==design["source_old_G_config"]):
        raise ValueError("A full original positive-branch physical DN and audit are required")
    return record
