#!/usr/bin/env python3
"""Run the original complete design solver and label its odd-support gauge explicitly."""
import hashlib
from pathlib import Path
import sys

import resume_f9f458c8_trace as trace


def main():
    scripts=Path(__file__).resolve().parent
    design=scripts/"resume_20261128/design"
    sys.path.insert(0,str(design))
    import prefix_resource_driver_v5 as driver
    import numpy as np

    source_hash=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    previous=driver.previous.load_module
    def load(name,path):
        portable=previous(name,path)
        if Path(path).name!="portable_prefix_continue.py":
            return portable
        original_dump=portable.dump
        original_solve=portable.solve_bvp
        def gauge_fields(summary):
            return dict(q_scale=summary["q_scale"],gauge_argument=summary["gauge_argument"],
                        signed_odd_support_sum=summary["physical_odd_coefficient_sum"],
                        target_signed_odd_support_sum=summary["gauge_current"],
                        physical_a1=summary["coefficients"][0],
                        physical_normal_support_coefficients=summary["coefficients"])
        def output(file,record):
            if Path(file).name=="run.json" and "raw_return" in record:
                raw=record["raw_return"]
                summary=raw["core_summary"]
                fields=gauge_fields(summary)
                record=dict(record,odd_support_coordinates=fields,
                            actual_primary_amplitude=fields["physical_a1"])
                record["source_hashes"]={**record.get("source_hashes",{}),str(Path(__file__).resolve()):source_hash}
                if "prefix_audit" in record:
                    audit=dict(record["prefix_audit"])
                    audit.update(support_amplitude=fields["physical_a1"],
                                 actual_primary_amplitude=fields["physical_a1"],
                                 gauge_argument=fields["gauge_argument"],
                                 signed_odd_support_sum=fields["signed_odd_support_sum"])
                    record["prefix_audit"]=audit
            return original_dump(file,record)
        def solve(fun,bc,x,y,p,**kwargs):
            # The original portable entry has just evaluated its full initial RHS.
            # Record the same endpoint function, including all state and control rows.
            value=bc(y[:,0],y[:,-1],p)
            obj=bc.__self__
            if len(value)!=y.shape[0]+len(p):
                raise ValueError("Incomplete endpoint return")
            summary=obj._core.summary()
            fields=gauge_fields(summary)
            scales=np.asarray(obj.pscale)
            readback=float(np.max(abs(np.asarray(fields["physical_normal_support_coefficients"])[1:]-p[1:]*scales)))
            target=Path(sys.argv[sys.argv.index("--outdir")+1])
            report=dict(**fields,nodes=len(x),physical_higher_control_readback_error=readback,
                        inlet_inf=float(abs(value[:y.shape[0]]).max()),
                        weighted_terminal_inf=float(abs(value[y.shape[0]:]).max()),
                        physical_terminal_inf=float(abs(value[y.shape[0]:]*obj.bcweights).max()),
                        native_complete_initial_rhs_returned=True,accepted_bvp=False)
            original_dump(target/"gauge-first-boundary.json",report)
            return original_solve(fun,bc,x,y,p,**kwargs)
        portable.dump=output
        portable.solve_bvp=solve
        return portable
    driver.previous.load_module=load
    try:
        trace.main()
    finally:
        driver.previous.load_module=previous


if __name__=="__main__":
    main()
