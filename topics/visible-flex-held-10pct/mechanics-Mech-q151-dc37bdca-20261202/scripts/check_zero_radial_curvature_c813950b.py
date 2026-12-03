"""Read the reduced two-component curvature at one archived C=0 elastic equilibrium.

Run under the archived exact-axis bridge with the recorded production material,
geometry, spline, and native tangent modules. Only the saved coefficients are read.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import time
import zipfile

import numpy as np

import amplitude_free_spline as core
import amplitude_native_quadrature as quadrature
import amplitude_native_tangent as tangent
import amplitude_stability as stability
import koiter
import q151_geometry


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def sparse_sha(matrix):
    mat = matrix.tocsc(copy=True)
    mat.sum_duplicates()
    mat.sort_indices()
    hashed = hashlib.sha256(np.asarray(mat.shape,dtype="<i8").tobytes())
    for values, dtype in ((mat.indptr,"<i8"),(mat.indices,"<i8"),(mat.data,"<f8")):
        hashed.update(np.ascontiguousarray(values,dtype=dtype).view("u1"))
    return hashed.hexdigest()


def linear_controls(geometry, receipt):
    mesh = receipt["mesh"]
    if (receipt["size"] != "H150" or mesh["frame"] != "polar_caps" or mesh["family_order"] != 24
            or mesh["gauge_n_angle"] != 1024 or mesh["control_n_angle"] != 1024):
        raise ValueError("need the original H150 polar-cap F24 basis and controls")
    model = core.FreeShell.__new__(core.FreeShell)
    model.geometry = geometry
    model.length = 150./geometry.height
    for key in ("n_meridian","n_angular","family_order","gauge_n_angle","control_n_angle","frame"):
        setattr(model,key,mesh[key])
    model.n_extra = model.family_order+4
    model.n = 3*((model.n_meridian-1)*model.n_angular+6)+model.n_extra
    model.h_mm = receipt["h_mm"]
    model.cm = core.E*model.h_mm/(2*(1-core.NU**2))
    model.cb = core.E*model.h_mm**3/(24*(1-core.NU**2))
    model._build_polar_frame()
    u = 2*np.pi*np.arange(model.control_n_angle)/model.control_n_angle
    natural, matrices = model.evaluation_design("shoulder",1,np.array([0.]),u)
    radial = np.c_[np.cos(u),np.sin(u),np.zeros_like(u)]
    harmonic = 2*np.array([np.cos(2*u),np.sin(2*u)])/len(u)
    read = (harmonic[:,:,None]*radial).reshape(2,-1)
    model.A = read@matrices[0]
    model.q0 = read@natural[:,:,0].ravel()
    return model


def unique_member(z, name, limit):
    items = [m for m in z.infolist() if not m.is_dir() and Path(m.filename).name == name]
    if len(items)!=1 or items[0].file_size>limit:
        raise ValueError("missing, duplicate or oversized archive member")
    return z.read(items[0])


def rays(g, curvature):
    # The exact controls at 45 and 90 degrees avoid spurious mixing of the
    # nonzero x reaction with a rounded cos(pi/2). Both stored forces remain free.
    directions = ((0,(1.,0.)),(30,(.5,np.sqrt(3.)/2)),(45,(0.,1.)),
                  (60,(-.5,np.sqrt(3.)/2)),(90,(-1.,0.)))
    return {str(a):{"F_N":float(np.dot(e,g)),"K_N_per_mm":float(e@curvature@e)} for a,e in directions}


def read(args):
    started = time.monotonic()
    p = json.loads(args.receipt.read_bytes())
    if sha(args.artifact.read_bytes())!=args.artifact_sha256 or sha(args.receipt.read_bytes())!=args.receipt_sha256:
        raise ValueError("archive or source table digest differs")
    if p["source_commit"]!=args.source_commit or str(p["run_id"])!="46932471762":
        raise ValueError("numerical source or producer run mismatch")
    candidates = [r for r in p["records"] if r.get("fraction")==0.]
    if len(candidates)!=1:
        raise ValueError("need one polar C=0 state")
    r = candidates[0]
    info = r["state"]
    if info["sha256"]!=args.state_sha256 or Path(info["file"]).name!=info["file"]:
        raise ValueError("unexpected stored zero-amplitude field")
    rb = r["native_readback"]
    polish = r["native_polish"]
    if (not polish["native_stationarity_pass"] or not r["frame_proper"]
            or rb["projected_gradient_dual_norm"]>p["parameters"]["stationarity_tolerance"]
            or rb["state_sha256"]!=info["sha256"] or polish["state_sha256"]!=info["sha256"]
            or polish["hessian_quadrature_identity"]!=rb["native_quadrature_identity"]):
        raise ValueError("expected an accepted same-state original-span equilibrium")
    with zipfile.ZipFile(args.artifact) as z:
        raw = unique_member(z,info["file"],200000)
        if sha(unique_member(z,args.receipt.name,3_000_000))!=args.receipt_sha256 or sha(raw)!=info["sha256"]:
            raise ValueError("coefficient or table differs from the source archive")
    x = np.load(io.BytesIO(raw),allow_pickle=False)
    if x.dtype!=np.float64 or x.shape!=(info["coefficients"],) or not np.all(np.isfinite(x)):
        raise ValueError("invalid coefficient vector")
    for module in (core,quadrature,tangent,stability,koiter,q151_geometry):
        path = Path(module.__file__)
        if sha(path.read_bytes())!=p["script_sha256"]["scripts/"+path.name]:
            raise ValueError("archived production source differs: "+path.name)
    for name,want in p["input_sha256"].items():
        if Path(name).is_absolute() or ".." in Path(name).parts or sha((args.cache/name).read_bytes())!=want:
            raise ValueError("geometric source differs")
    model = linear_controls(q151_geometry.Q151Geometry.from_cache(args.cache),p)
    q = model.q0+model.A@x
    g = model.G@x
    if (x.size!=model.n or max(abs(q))>1e-8 or max(abs(g))>1e-8 or not model.polar_frame_record(x)["frame_proper"]):
        raise ValueError("restored field violates the zero-amplitude or rigid gauge constraints")
    par = p["parameters"]
    order,na,cfg = par["readback_gauss"],par["readback_n_angle"],par["native_quadrature"]
    grid = quadrature.NativeQuadrature(model.geometry,order,na,cfg).metadata()
    if (grid["integration_sha256"]!=args.integration_sha256 or grid["peak_rule_sha256"]!=args.peak_sha256 or
            any(grid[k]!=rb["native_quadrature"][k] for k in ("positive_axis_sha256","peak_axis_sha256","integration_sha256","peak_rule_sha256"))):
        raise ValueError("the archived positive and peak axes must be bitwise reproduced")
    print("Original state, zeros, gauges and nine axes verified",info["sha256"],flush=True)
    H = tangent.native_hessian_many(model,[x],cache=args.cache,order=order,n_angle=na,quadrature_config=cfg)[0]
    diag = stability.section_diagnostics(H,model.G,model.A,45.,spectrum=False)
    inertia = diag["section_inertia"]
    if inertia["positive"] != model.n-8 or inertia["negative"] or inertia["near_zero"] or not inertia["full_inertia_checked"]:
        raise ValueError("the fixed section lacks a positive tangent")
    h2 = diag["d2U_dq2_N_per_mm"]
    return dict(scope="Native Hessian and Schur response of a saved C=0 field. No equilibrium was recomputed.",
                source_run=p["run_id"],source_commit=p["source_commit"],source_receipt=args.receipt.name,
                source_receipt_sha256=args.receipt_sha256,source_zip_sha256=args.artifact_sha256,
                state=info,size=p["size"],h_mm=p["h_mm"],source_alpha_deg=r["alpha_deg"],
                mesh=p["mesh"],q_xy_mm=q.tolist(),gauge_inf_mm=float(max(abs(g))),
                original_gradient_dual=rb["projected_gradient_dual_norm"],
                harmonic_gradient_N=[rb["dU_dqx_N"],rb["dU_dqy_N"]],U_J=rb["U_J"],
                positive_sha256=grid["integration_sha256"],peak_sha256=grid["peak_rule_sha256"],
                native_Hessian_sha256=sparse_sha(H),K45_N_per_mm=h2[1][1],
                ray_responses=rays([rb["dU_dqx_N"],rb["dU_dqy_N"]],np.asarray(h2)),**diag,
                readback_script_sha256=sha(Path(__file__).read_bytes()),elapsed_s=time.monotonic()-started)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cache","receipt","artifact","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    for name in ("receipt-sha256","artifact-sha256","state-sha256","source-commit","integration-sha256","peak-sha256"):
        parser.add_argument("--"+name,required=True)
    args = parser.parse_args()
    result = read(args)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps({k:result[k] for k in ("state","K45_N_per_mm","elapsed_s")}),flush=True)
