"""Verify equality of every datum used by the nonlinear equatorial-jet enclosure before carrying it to a new shoulder."""
import argparse,json
from pathlib import Path
import numpy as np
from cartesian_band_domain import sha
from tensor_interval_center import CoreLiftIntervals
from analytic_center_metric import AnalyticCenter
import inspect

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('old','old-certificate','new','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();old=json.loads(a.old_certificate.read_bytes());assert old['sources']['tensor']==sha(a.old)
    a0=Path(inspect.getsourcefile(AnalyticCenter))
    assert old['sources']['original_center']==sha(a0)
    # The constructor consumes only these six arrays and the single first Cartesian two-jet.
    with np.load(a.old) as x,np.load(a.new) as y:
        for key in ('core_coefficients','core_frequencies','odd','even','chart_E0','chart_Epp','chart_warp','lift_width'):
            assert x[key].dtype==y[key].dtype and x[key].tobytes()==y[key].tobytes(),key
        assert np.array_equal(x['jets'][:,:,0],y['jets'][:,:,0]) and x['knots'][0]==y['knots'][0]==0
    assert old['center']['quarter_boxes']==old['center']['validated_inverse_brackets']==512
    report=dict(sources=dict(tensor=sha(a.new),original_center=sha(a0),center_constructor=sha(Path(inspect.getsourcefile(CoreLiftIntervals)))),
                old=sha(a.old),old_certificate=sha(a.old_certificate),source=sha(Path(__file__)),center=old['center'],
                equality='All source inputs to CoreLiftIntervals.__init__ are equal, including the full Cartesian boundary array and arclength warp. The center lift width also agrees.')
    a.out.write_text(json.dumps(report,indent=2)+'\n');print(sha(a.out))
if __name__=='__main__':main()
