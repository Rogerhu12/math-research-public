#!/usr/bin/env python3
"""Use the R327 real collar and a rigidly translated R329 full filled disk."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT/filename)
    obj = importlib.util.module_from_spec(spec)
    sys.modules[name] = obj
    spec.loader.exec_module(obj)
    return obj


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--port-height", required=True)
    args, rest = parser.parse_known_args()
    height = float(args.port_height)
    if not .65 <= height <= 1.6:
        raise ValueError("Outside the studied physical end-height window")
    solver = module("r327_bridge_formula","3f95_short_curvature_bridge.py")
    import numpy as np
    material = module("r327_belt","2ecf-r262-material-curvature-k617-cut.py")

    class ActualPorts(solver.Endpoints):
        def __init__(self, state, port):
            self.state_sha = hashlib.sha256(Path(state).read_bytes()).hexdigest()
            field_source = ROOT/"2ecf-r262-material-curvature-k617-cut.py"
            with np.load(state, allow_pickle=False) as z:
                if str(z["materialSHA"]) != hashlib.sha256(field_source.read_bytes()).hexdigest():
                    raise ValueError("Missing actual R327 material curve")
                self.core = solver.upper.Collar(material.NormalCurve(), z["mesh"].copy(),z["deltaSpectrum"].copy())
            self.cs = [self.core.coefficients([solver.upper.L],j)[0] for j in range(3)]
            self.port = json.loads(Path(port).read_text())
            if self.port["fundamental"] != 3 or self.port["physicalRadius"] != .675:
                raise ValueError("Require R329 D3 physical mouth")
            coeff = np.array(self.port["cylindricalRadialPVA"],dtype=float)
            coeff[0,2,0] += height-self.port["correctedAxisHeight"]
            self.rm = [(i,3*j) for i in range(3) for j in range(coeff.shape[-1]) if i!=1 or j]
            self.rc = np.stack([coeff[:,i,k//3] for i,k in self.rm],axis=1)
            self.cache = {}
            physical_id = hashlib.sha256(Path(port).read_bytes()).hexdigest()
            formula_id = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
            self.port_sha = hashlib.sha256(f"{physical_id}/{height.hex()}/{formula_id}".encode()).hexdigest()
            print(json.dumps(dict(R327CollarSHA=self.state_sha, R329PortSHA=physical_id,
                                  height=height, effectiveMouthSHA=self.port_sha)),flush=True)

    solver.Endpoints = ActualPorts
    sys.argv = [sys.argv[0], *rest]
    solver.main()


if __name__ == "__main__":
    main()
