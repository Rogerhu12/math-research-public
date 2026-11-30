"""Independent finite-difference and closed-form comparisons for the six-chart waist API."""
import importlib.util
from pathlib import Path
import numpy as np

s=importlib.util.spec_from_file_location('waist',Path(__file__).with_name('3f95_short_waist_complete_metric_jets.py'))
j=importlib.util.module_from_spec(s);s.loader.exec_module(j)
w=j.Waist();mx=np.zeros(3);eps=2e-6
for k in range(6):
    for x,u in ((np.array([.17,.47,.83]),np.array([.2,1.2,2.1])),
                (np.array([11/12+.0007,1/12+.0007]),np.array([.0006,2*np.pi/3-.001]))):
        h=.34
        P=w.jets(k,x,u,h);cen=w.m.chart(k,x,u,h)
        mx[0]=max(mx[0],np.max(abs(P[...,0,:]-cen)))
        lx=w.jets(k,x-eps,u,h);rx=w.jets(k,x+eps,u,h);lu=w.jets(k,x,u-eps,h);ru=w.jets(k,x,u+eps,h)
        for v,d,lo,hi in ((0,1,lx,rx),(0,2,lu,ru),(1,3,lx,rx),(2,4,lx,rx),(2,5,lu,ru)):
            mx[1]=max(mx[1],np.max(abs((hi[...,v,:]-lo[...,v,:])/(2*eps)-P[...,d,:])))
        g,Ga,K=w.geometry(k,x,u)
        for t in range(2):
            l,r=(w.geometry(k,x-eps,u),w.geometry(k,x+eps,u)) if t==0 else (w.geometry(k,x,u-eps),w.geometry(k,x,u+eps))
            dg=(r[0]-l[0])/(2*eps)
            dg0=Ga[...,t:t+2,:]@g
            mx[2]=max(mx[2],np.max(abs(dg-dg0-np.swapaxes(dg0,-1,-2))))
        if not np.isfinite(K).all():raise ArithmeticError('nonfinite fixed curvature')
print('all six charts [position, spatial jets, metric compatibility]',mx,flush=True)
if not np.all(mx<[3e-13,5e-5,2e-5]):raise ArithmeticError(mx)
