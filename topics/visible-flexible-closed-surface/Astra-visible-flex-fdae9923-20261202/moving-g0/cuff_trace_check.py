"""Check cutoff-independent means, projected angular derivatives and full-circle convexity budget."""
import argparse
from pathlib import Path
import numpy as np
from accurate_shell import AccurateShell
from accurate_meridian import positions
from cuff_velocity_traces import Trace
from reference_audit import rot

def run(a):
    s=AccurateShell(a.source,a.parent);c=s.field.original.sp(1.);r=positions(np.array([1.]))[0,0];q=.00045
    w=np.array([q*(c[0]+c[1])/2,q*(c[0]-c[1])/2,q*q*(c[3]+c[4])/2,q*q*(c[3]-c[4])/2])
    freq=np.array([4,-2,7,-5]);e1=sum(abs(freq*w));e2=sum(freq*freq*abs(w));e3=sum(abs(freq)**3*abs(w))
    print('outer',r,w.tolist(),e1,e2,e3,'reverse_triangle_determinant',r*r-r*(e1+e2)-e1*e2,flush=True)
    aa=Trace(s,1536);bb=Trace(s,3072);u=(np.arange(113)+.271)*2*np.pi/113;d=2e-6
    for side in (0,1):
        delta=bb.coefficients(side,u);pa=bb.coefficients(side,u+d);ma=bb.coefficients(side,u-d)
        d1=(pa-ma)/(2*d)+rot(delta);der=bb.eval(side,u,1)
        nd=lambda x:np.max(np.linalg.norm(x,axis=2),axis=0)
        print('side',side,'angular means diff',np.array(aa.av[side])-np.array(bb.av[side]),
              'jet values diff',nd(aa.coefficients(side,u)-delta),'derivative diff',nd(aa.eval(side,u,1)-der),
              'independent derivative relative',nd(d1-der)/np.maximum(nd(der),1.),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);run(p.parse_args())
