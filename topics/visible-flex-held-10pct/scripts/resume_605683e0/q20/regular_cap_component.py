"""Develop a recovered joint polar disk at two resolutions with its exact corresponding physical prefix bindings."""
import argparse,json
from pathlib import Path
import numpy as np
from regular_cap_darboux import METRIC,R,digest,write
from regular_cap_develop import cartesian

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--joint',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    j=a.joint;out=a.out;out.mkdir(exist_ok=True,parents=True)
    meta=json.loads((j/'summary.json').read_text());response=json.loads((j/'response.json').read_text());field=j/'cap-field.npz'
    assert digest(j/'state.npz')==meta['raw_sha256'] and digest(j/'physical.npz')==meta['quintic_sha256']
    assert digest(field)==response['cap_field_sha256'] and digest(j/'response.json')==meta['cap_response_sha256']
    with np.load(field) as z:
        assert z['metric'].item()==METRIC and z['cut'].item()==meta['quintic_sha256'] and z['scale'].item()==1.
        b=z['b'];H=z['H']
    previous=None;rows=[]
    for nr in [513,1025]:
        row,ring,xyz=cartesian(b,H,nr,768);rows.append(row)
        if previous is not None:row['maximum_position_refinement_difference']=float(np.linalg.norm(xyz[::2]-previous,axis=2).max())
        previous=xyz
    dest=out/'disk-cartesian.npz';np.savez_compressed(dest,r=np.linspace(0.,R,1025),theta=ring['theta'],X=xyz)
    result=dict(metric_sha256=METRIC,prefix_sha256=meta['raw_sha256'],physical_prefix_sha256=meta['quintic_sha256'],
        cap_field_sha256=digest(field),cartesian_sha256=digest(dest),samplings=rows)
    write(out/'actual-cartesian-disk.json',result);print(json.dumps(result))
if __name__=='__main__':main()
