"""Select finite linear trials from all original analytic raw shape columns."""
import argparse
import hashlib
import json
from pathlib import Path

from joint_full_shape_axis_model import build, fit, read


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cap',type=Path)
    p.add_argument('shoulder',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    c,s=read(a.cap),read(a.shoulder)
    expected=[kind+str(m) for kind in ['z','p'] for m in range(2,73,2)]
    assert s['endpoint']['columns']==expected
    assert c['response']['shape_derivative_method']=='complete original analytic Cauchy directions and original linearized cap solve'
    assert s['endpoint']['derivative_method']=='analytic-original-port'
    groups,units=build(c,s)
    out=dict(cap_sha256=hashlib.sha256(a.cap.read_bytes()).hexdigest(),
             shoulder_sha256=hashlib.sha256(a.shoulder.read_bytes()).hexdigest(),
             raw=s['binding']['raw'],units=units.tolist(),mode_order=expected,
             polar_units=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8],
             derivative_method='all 72 cap and shoulder shape columns analytic; six original polar columns',
             candidates=[fit(groups,{},radius) for radius in [16,64,256]])
    a.out.write_text(json.dumps(out,indent=2)+'\n')
    for index,v in enumerate(out['candidates']):
        print(json.dumps(dict(index=index,radius=v['radius'],norm=v['norm'],
                              groups=v['groups'])))


if __name__=='__main__':
    main()
