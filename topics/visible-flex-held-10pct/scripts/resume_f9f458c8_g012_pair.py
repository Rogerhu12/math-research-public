"""Continue the slow36 physical radial profile above G=.012 from two strictly accepted M24 fields."""
import math
from pathlib import Path

import numpy as np

from resume_f9f458c8_gauge.accepted import accepted_gauge, digest


def accepted_pair(folder, profile, native_port, repo, work):
    from material_design_continue import original_finite_checks
    import json
    def read(path):
        return json.loads(path.read_bytes())
    paid=(
        ("lower",.001,"d8f7cffef348c2104560358b6d5ea5062ea193402055f331e69ab098d8f4ae26",
         "3499e8f302b9bd0d485b27da7ab6d193a72d4540b801109224dd8b2d476aee0b"),
        ("upper",.012,"97697332b97095f68b677fab9642b4fd12b9f6f8291618e35829470ce5317d1f",
         "f3e660801e9ed03ace14929ebe7256dda8d81e31307e4182a19c3700edf37af0"),
    )
    fields=[]
    scientific=[]
    chart=Path(folder)/"upper/resonant-reference-chart.json"
    port_hash=digest(native_port)
    chart_hash=digest(chart)
    for label,gauge,run_hash,raw_hash in paid:
        root=Path(folder)/label
        run=root/"run.json"
        if digest(run)!=run_hash:
            raise ValueError("Different original accepted run for "+label)
        rec=read(run)
        raw=rec["raw_return"]
        audit=rec["prefix_audit"]
        physical=root/"physical.npz"
        field=root/raw["file"]
        command=rec["command"]
        original=lambda key: command[command.index("--"+key)+1]
        if (not original_finite_checks(rec)["solver_and_boundary_pass"] or
                rec["gates"]["tol"]!=2e-7 or not 0<=audit["metric_l1"]<=1e-6 or
                rec["gauge_q"]!=.012 or rec["warp_reference"]!=.012 or rec["modes"]!=24 or
                rec["angular"]!=768 or audit["samples_psi"]<1168 or
                rec["core_settings"]["gauge_design"]!=gauge or rec["core_settings"]["homotopy"]!=0 or
                rec["inputs"][original("port")]!=port_hash or rec["inputs"][original("chart")]!=chart_hash or
                rec["physical_profile"]!=profile or rec["angular_chart"]!=read(chart) or
                rec["actual_tail_requested"] is not False or rec["fixed_metric_refinement"] is not False or
                raw["sha256"]!=raw_hash or digest(field)!=raw_hash or digest(physical)!=rec["physical_sha256"]):
            raise ValueError("Original accepted full field, physical coordinates or gates changed")
        if label=="upper":
            # The original portable input used this exact temporary path for
            # its private copy of the three scalar gauge settings.
            saved_config=work/"returned/core-config.json"
            if Path(original("core-config"))!=saved_config:
                raise ValueError("Unexpected original core path in the paid G=.012 return")
            saved_config.parent.mkdir(exist_ok=True)
            saved_config.write_text(json.dumps(read(root/"core.json"),indent=2,allow_nan=False)+"\n")
            accepted_gauge(run,repo,gauge)
        with np.load(field,allow_pickle=False) as source:
            data={k:source[k].copy() for k in ("x","y","p","pscale","cubic_x","cubic_c","rms")}
        x,y,p,scale=(data[k] for k in ("x","y","p","pscale"))
        coefficients=raw["core_summary"]["coefficients"]
        with np.load(physical,allow_pickle=False) as src:
            if src["c"].shape!=(6,len(x)-1,73) or not np.array_equal(p,src["p"]):
                raise ValueError("The true physical quintic or design controls changed")
        if (len(x)!=raw["nodes"] or y.shape!=(73,len(x)) or p.shape!=(24,) or scale.shape!=(23,) or
                not np.array_equal(data["cubic_x"],x) or data["cubic_c"].shape!=(4,len(x)-1,73) or
                data["rms"].shape!=(len(x)-1,) or np.max(data["rms"])!=raw["rms"] or
                not np.array_equal(raw["parameters"],p) or not np.array_equal(rec["parameter_scales"],scale) or
                not np.array_equal(coefficients[1:],p[1:]*scale) or
                abs(math.fsum(coefficients[::2])-gauge)>8*math.ulp(gauge)):
            raise ValueError("The complete original collocation spline or physical controls changed")
        fields.append((gauge,run,data))
        scientific.append(dict(gauge=gauge,nodes=len(x),run_sha256=run_hash,raw_sha256=raw_hash,
                               physical_sha256=rec["physical_sha256"],metric=audit["metric_l1"],
                               rms=raw["rms"],physical_bc=audit["physical_bc_max"]))
    if not np.array_equal(fields[0][2]["pscale"],fields[1][2]["pscale"]):
        raise ValueError("The two accepted fields use different physical M24 scales")
    return fields,chart,scientific
