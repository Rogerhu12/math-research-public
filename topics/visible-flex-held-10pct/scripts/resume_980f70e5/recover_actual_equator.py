"""Recover the exact existing R205/R222 equatorial support from the paid original core derivative packet."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from arc_port_jet import sha
from shoulder_only_dn import audit,install_recorded
from single_chart_mesh_inputs import check,read

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("source","paid","interior","controls","trial","out","checkpoint"):
        p.add_argument("--"+name,type=Path,required=name in ("trial","out"))
    a=p.parse_args()
    record=read(a.trial)
    if a.checkpoint:
        check(a.checkpoint,record["arrays"])
        with np.load(a.checkpoint) as z:
            cf=z["core_frequencies"];c0=z["core0"];final=c0+z["core_direction"]
        output(a,record,cf,c0,final,dict(checkpoint=sha(a.checkpoint)))
        return
    inc=read(a.controls)
    shoulder=a.paid/"shoulder/dirichlet-001"
    summary=read(shoulder/"summary.json")
    install_recorded(a.paid/"shoulder/regular-port-48.json",summary["port_file_sha256"])
    _,obj,flow,sol=audit.read_field(a.source.resolve(),shoulder)
    ii=read(a.interior/"interior-return.json")
    src=a.interior/"all-interior-directions.npz";check(src,ii["directions"])
    ids=np.arange(4,dtype=int)
    with np.load(src) as f:
        assert np.array_equal(sol.p,f["base_parameters"]) and np.array_equal(sol.x,f["physical_s"])
        D=f["parameters_dH"][:,ids]
    obj.initial(sol.p)
    cf=obj._core.frequencies;c0=obj._core.coefficients
    dc=np.r_[c0[0],obj.pscale][:,None]*D
    core=a.out.with_suffix(".original.npz")
    np.savez_compressed(core,frequencies=cf,coefficients=c0,coefficient_dH=dc,indices=ids)
    check(core,record["source_core"])
    beta=np.array([float.fromhex(v) for v in inc["amplitudes"][-len(ids):]])
    final=c0+dc@beta
    provenance=dict(state=sha(shoulder/"state.npz"),physical=sha(shoulder/"physical.npz"),interior=sha(src),controls=sha(a.controls))
    output(a,record,cf,c0,final,provenance)


def output(a,record,cf,c0,final,provenance):
    gap=2*sum((Q(float(v)) for k,v in zip(cf,final) if k%4==2),Q(0))
    assert gap==Q(194523508268561975042715104714863,649037107316853453566312041152512)
    data=dict(source=sha(Path(__file__)),source_core=record["source_core"],source_trial=record["arrays"],
        original_tensor=record["original_shoulder"],**provenance,
        frequencies=[int(v) for v in cf],original_coefficients=[float(v).hex() for v in c0],
        frozen_coefficients=[float(v).hex() for v in final],realized_axis_gap=str(gap))
    a.out.write_text(json.dumps(data,indent=2)+"\n")
    # Small signed input parameters for reproducing the equatorial analytic Cauchy data.
    print("EQUATOR_DEFINITION "+json.dumps(data,separators=(",",":")),flush=True)

if __name__=="__main__":
    main()
