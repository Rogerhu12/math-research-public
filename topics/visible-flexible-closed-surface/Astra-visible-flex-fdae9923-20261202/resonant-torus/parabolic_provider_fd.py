"""Independent differences of true-integral physical positions and their derivatives."""
import sys
from pathlib import Path
import numpy as np
from meridian_piecewise_evaluator import activate
activate()
from released_field_provider import ReleasedField
from parabolic_field_provider import ParabolicField
root=Path(__file__).resolve().parents[1];src=root/'exact-geometry-work';sys.path.insert(0,str(root/'resonant-nonlinear-work'))
from window_fixed_fit import WindowField
f=ParabolicField(ReleasedField(WindowField(src),np.load(root/'resonant-nonlinear-work/window-fixed01-4.npz'),'n:.88/.966/.015'),src/'parabolic-ring-fields-01.json')
y=np.array([.05371,.19331,.31563,.48337,.50023,.74762,.783137,.821,.93783,.966117,.98883])
u=np.array([.11293,.41366,.83942,1.04441,1.48747,1.83333,2.03013])
def world(y,u):
    out=[]
    for a in f.jets(y,u):
        s=np.cos(u);t=np.sin(u);x=a[:,:,0];v=a[:,:,1]
        out.append(np.stack((s*x-t*v,t*x+s*v,a[:,:,2]),axis=-1))
    return out
h=2e-7;x=world(y,u);yp=world(y+h,u);ym=world(y-h,u);up=world(y,u+h);um=world(y,u-h)
for name,p,m,z in [('y',yp[0],ym[0],x[1]),('u',up[0],um[0],x[2]),('yy',yp[1],ym[1],x[3]),('yu',yp[2],ym[2],x[4]),('uu',up[2],um[2],x[5])]:
    print(name,np.max(abs((p-m)/(2*h)-z)),flush=True)
