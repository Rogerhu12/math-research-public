#!/usr/bin/env python3
"""Record residuals already passed to the complete QR in the original Newton iteration."""
import json
from pathlib import Path
import time

import resume_f9f458c8_bounded as bounded


def main():
    original = bounded.CompactQR.solve
    def recorded(self,rhs):
        start=time.monotonic()
        step=original(self,rhs)
        split=(self.m-1)*self.n
        row=dict(solve_call=self.stats["solve_calls"],seconds=time.monotonic()-start,
                 collocation_inf=float(bounded.np.max(abs(rhs[:split]))),
                 weighted_bc_inf=float(bounded.np.max(abs(rhs[split:]))),
                 squared_direction_norm=float(step@step),
                 full_direction_inf=float(bounded.np.max(abs(step))),
                 componentwise_backward_error_running_max=self.stats["maximum_componentwise_backward_error"],
                 normwise_backward_error_running_max=self.stats["maximum_normwise_backward_error"])
        with (Path(self.directory).parent/"linear-solves.jsonl").open("a") as stream:
            stream.write(json.dumps(row,allow_nan=False)+"\n")
        return step
    bounded.CompactQR.solve=recorded
    try:
        bounded.main()
    finally:
        bounded.CompactQR.solve=original


if __name__=="__main__":
    main()
