"""Run153: the complete original Run152 science with one explicit material mesh factory."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r1193_sparse_cartesian_world as world
import r1193_sparse_physical_inverse as inverse
import r1193_cartesian_measurements as measurements
import r1193_run152_whole_fixed_metric as original
import r1193_roundoff_material_mesh as sampling

OriginalRows=inverse.Rows

class CollisionEvidenceRows(OriginalRows):
    """Keep both original collision tests; add the actual offending material pair."""
    def __init__(self,j,mesh,inv,initial_volume,phase,cfg,initial_surface,baseline_positions):
        try:
            super().__init__(j,mesh,inv,initial_volume,phase,cfg,initial_surface,baseline_positions)
        except ArithmeticError as error:
            if str(error)!="distinct training vertices collided":raise
            distances,indices=cKDTree(j[:,0]).query(j[:,0],k=2)
            i=int(np.argmin(distances[:,1]))
            q=int(indices[i][indices[i]!=i][0])
            evidence=dict(phase=float(phase),distance=float(np.linalg.norm(j[q,0]-j[i,0])),
                          first=mesh.address(i),second=mesh.address(q))
            raise ArithmeticError(str(error)+"; actual nearest pair "+json.dumps(evidence,sort_keys=True)) from error

def run(family,parameters,folder):
    sampling.AUDIT_PATH=folder/"actual-material-mesh-constructions.json"
    # All consumers use precisely the same factory. No field, target, residual,
    # linear solver, geometry oracle, phase or terminal function is replaced.
    world.Mesh=sampling.Mesh
    inverse.Mesh=sampling.Mesh
    measurements.Mesh=sampling.Mesh
    original.Mesh=sampling.Mesh
    inverse.Rows=CollisionEvidenceRows
    original.run(family,parameters,folder)

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--family",required=True,choices=world.FAMILIES)
    cli.add_argument("--parameters",required=True,type=Path)
    cli.add_argument("--out",required=True,type=Path)
    args=cli.parse_args()
    run(args.family,json.loads(args.parameters.read_text()),args.out)
