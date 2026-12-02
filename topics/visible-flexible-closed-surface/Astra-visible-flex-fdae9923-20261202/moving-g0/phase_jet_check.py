"""Finite differential check of the full spatial two-jet in the initial material chart."""
import argparse
from pathlib import Path
import numpy as np
from phase_kinematics import FrozenShell,spin

def run(a):
    f=FrozenShell(a.source,a.parent,a.order)
    u=np.array([.119,.733,1.426,2.271,3.0]);h=np.pi/5;d=2e-5
    for s in (.237,.573,.821):
        def jets(y,v):
            j,_=f.material_jets(y,v,h,f.ring(y))
            return [spin(z,v-h) for z in j]
        v=jets(s,u);up=jets(s,u+d);um=jets(s,u-d);yp=jets(s+d,u);ym=jets(s-d,u)
        Fd=[(yp[0]-ym[0])/(2*d),(up[0]-um[0])/(2*d),(yp[1]-ym[1])/(2*d),
            (up[1]-um[1])/(2*d),(up[2]-um[2])/(2*d)]
        print('y',s,'analytic five derivatives maximum absolute errors',[float(np.max(abs(q-z))) for q,z in zip(v[1:],Fd)],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);p.add_argument('--order',type=int,default=768)
    run(p.parse_args())
