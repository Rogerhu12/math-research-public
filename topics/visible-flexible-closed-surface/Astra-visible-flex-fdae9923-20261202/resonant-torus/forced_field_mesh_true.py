"""Run the existing three-frame material mesh generator with the analytic-integral evaluator."""
import argparse
import json
from pathlib import Path
from meridian_piecewise_evaluator import activate
activate()
from forced_field_mesh import generate
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('source','optimizer','archive','output'):p.add_argument(k,type=Path)
    p.add_argument('--ny',default=28,type=int);p.add_argument('--nu',default=96,type=int)
    a=p.parse_args();generate(a.source.resolve(),a.optimizer.resolve(),a.archive,a.output,a.ny,a.nu)
    path=a.output/'mesh-manifest.json'
    m=json.loads(path.read_text())
    m['historical_GL64_fixed_metric_sample_error']=m.pop('fixed_metric_sample_error')
    m['meridian_evaluator']='composite GL32 per interval of length 1/32; same original integral geometry'
    path.write_text(json.dumps(m,indent=2)+'\n')
