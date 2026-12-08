"""Close the two R590 signed physical directional injections on the .00002 collar."""
import json
import sys
from pathlib import Path
from nonlinear_directional_body_root import observe
from p46_turning_variation import north, south
from r508_material_inner import J
from r508_material_scalar import Ball, Scalar


def correction(side):
    v,p,a,q,pa,aa=(south,north)[side]
    w,u,degree=1.724,.40,138
    p,a=w*p,w*a
    q,pa,aa=w*w*q+u*p,w*w*pa+u*a,w*w*aa+u*p
    qt=(.023984146,.057928054)[side]
    sizes=[[v,a,aa,degree*aa],[p,pa,degree*pa,degree**2*pa],
           [q*degree**j for j in range(4)],[qt*degree**j for j in range(4)]]
    def change(jets):
        return [tuple(f+J(Ball(0.,sizes[k][j]*1.0000001),
                          Ball(0.,sizes[k+1][j]*1.0000001),0.)
                      for k,f in enumerate(row)) for j,row in enumerate(jets)]
    return change


if __name__=='__main__':
    data=Path(sys.argv[1]);rows=json.loads(Path(sys.argv[2]).read_text())
    z=Scalar(data/'meta.json',data/'jets.bin')
    for side in (0,1):
        result=observe(z,rows,side,8192,correction)
        print(json.dumps(result,sort_keys=True),flush=True)
