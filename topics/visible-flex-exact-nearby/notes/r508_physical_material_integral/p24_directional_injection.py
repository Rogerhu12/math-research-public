"""R580 regularized directional injection on the two true turning circles."""
import json,sys
from pathlib import Path
from r508_material_scalar import Ball,Scalar
from r508_material_inner import J
from nonlinear_directional_body_root import observe

def correction(side):
    """R580 posterior meridional jets in the two material root panels."""
    w=1.724
    v=3.266e-10
    p=(8.029e-9,4.557e-9)[side]*w
    a=(1.400e-9,8.8970e-10)[side]*w
    q=(1.37955e-6,2.84563e-7)[side]*w*w+.40*p
    aa=(7.3185e-8,3.0521e-8)[side]*w*w+.40*p
    pa=(3.4063e-7,1.23115e-7)[side]*w*w+.40*a
    qt=(.016955,.041017)[side]
    sizes=[[v,a,aa,72*aa],[p,pa,72*pa,72**2*pa],
           [q,72*q,72**2*q,72**3*q],[qt,72*qt,72**2*qt,72**3*qt]]
    def change(jets):
        return [tuple(f+J(Ball(0.,sizes[k][l]*1.0000001),
                          Ball(0.,sizes[k+1][l]*1.0000001),0.)
                      for k,f in enumerate(row)) for l,row in enumerate(jets)]
    return change

if __name__=='__main__':
    data=Path(sys.argv[1])
    rows=json.loads(Path(sys.argv[2]).read_text())
    z=Scalar(data/'meta.json',data/'jets.bin')
    print(json.dumps([observe(z,rows,side,8192,correction) for side in (0,1)]))
