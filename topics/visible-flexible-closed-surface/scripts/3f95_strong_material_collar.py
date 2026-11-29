#!/usr/bin/env python3
"""Compute actual R327 quartic collars on fixed independent material grids."""
import argparse
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import sys

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def measure(source, collar, angles, radii):
    peak = curvature = max_norm = 0.
    worst = None
    collar_end = None
    for start in range(0, len(radii), 6):
        x = radii[start:start+6]
        pos, X, U, XX, XU, UU = collar.jets(x, angles).transpose(1,0,2,3)
        f = source.metric(x)[0][:, None]
        E = np.sum(X*X, axis=-1)
        F = np.sum(X*U, axis=-1)
        G = np.sum(U*U, axis=-1)
        e = E-1
        g = G/f**2-1
        error = abs(e+g)/2+np.hypot((e-g)/2,F/f)
        ix, iu = np.unravel_index(error.argmax(), error.shape)
        if error[ix,iu] > peak:
            peak = float(error[ix,iu])
            worst = [float(x[ix]),float(angles[iu])]
        cross = np.cross(X,U)
        det = np.sum(cross*cross,axis=-1)
        normal = cross/np.sqrt(det)[...,None]
        l, m, n = [np.sum(B*normal,axis=-1) for B in (XX,XU,UU)]
        trace = (G*l-2*F*m+E*n)/det
        gauss = (l*n-m*m)/det
        curvature = max(curvature, float((abs(trace)/2+np.sqrt(np.maximum(0, trace**2/4-gauss))).max()))
        max_norm = max(max_norm, float(np.linalg.norm(pos,axis=-1).max()))
        if x[-1] == source.L:
            collar_end = [float(pos[-1,:,2].min()),float(pos[-1,:,2].max())]
    return dict(relativeMetricPeak=peak, worstMaterialXU=worst, absolutePrincipalCurvature=curvature,
                maximumNorm=max_norm, terminalHeight=collar_end)


def main(args):
    field_path = args.sources/"2ecf-r328-w040-exact-collar-position-source.py"
    material_path = args.sources/"2ecf-r262-material-curvature-k617-cut.py"
    if digest(material_path) != "bc1836eb40110bb5fd9abfeeb8819ecf22b95ef334140109f6652dfcafb35917":
        raise ValueError("Different R327 curve")
    source = load("collar_field",field_path)
    flow_path = args.sources/"3f95_short_collar.py" if args.angular_primitive else field_path
    flow = load("collar_angular_frames",flow_path).reconstructed_flow if args.angular_primitive else source.collar_flow
    material = load("material_k617",material_path)
    curve = material.NormalCurve()
    # All levels use both mirrored joins of all three physical material windows.
    local = np.linspace(material.PLATEAU,material.JOINS[1],81)
    angles = np.unique(np.r_[(np.arange(1253)+.371)*2*np.pi/1253,
                   np.concatenate([(j*material.PERIOD+s*local-source.ANCHOR)%(2*np.pi)
                                   for j in range(3) for s in (-1,1)])])
    radii = np.r_[0.,(np.arange(181)+.419)*source.L/181,source.L]
    rows = []
    for N in args.levels:
        if N<96 or N%24:
            raise ValueError("Angular counts must be multiples of 24 and at least 96")
        nr = N//24
        mesh, coefficients = flow(curve,N,nr,args.substeps)
        collar = source.Collar(curve,mesh,coefficients)
        row = measure(source,collar,angles,radii)
        row.update(materialAngles=N,quinticSpans=nr,radialRK4Steps=nr*args.substeps)
        rows.append(row)
        print(json.dumps(row),flush=True)
    state = args.out.with_suffix(".npz")
    with state.open("xb") as f:
        np.savez_compressed(f, mesh=mesh, deltaSpectrum=coefficients, materialSHA=digest(material_path),
                            solverSHA=digest(field_path),positionFlowSHA=digest(flow_path),entrySHA=digest(Path(__file__)))
    report = dict(scope="Fixed exact quartic collar on R327 true physical curve. Sampled errors only.",
                  phase=[0,material.PHASE], L=source.L, c=source.C, levels=rows,
                  angularTestCount=len(angles),radialTestCount=len(radii),
                  sourceSHA=digest(material_path),solverSHA=digest(field_path),positionFlowSHA=digest(flow_path),entrySHA=digest(Path(__file__)),
                  stateSHA=digest(state))
    with args.out.open("x") as f:
        json.dump(report,f,indent=2)
        f.write("\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources",type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument("--levels",type=int,nargs="+",default=[384,768,1536,3072])
    parser.add_argument("--angular-primitive",action="store_true")
    parser.add_argument("--substeps",type=int,default=8)
    parser.add_argument("--out",type=Path,required=True)
    main(parser.parse_args())
