"""Transfer the strong thin metric source through the two R528/R529 field finite parts."""
import json,math,sys
from pathlib import Path
from r508_material_scalar import Ball,Scalar,AngleField,digest
from broad_root_field import observe,mag
import numpy as np
d=2.**-24;h=a=1/256;ell=7/32
base=Path(sys.argv[1]);files=Path(sys.argv[2])
if digest(files/'roots.json')!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418':raise ValueError('root data')
z=Scalar(base/'meta.json',base/'jets.bin');af=AngleField(z,512,arcs=True)
r=json.loads((files/'roots.json').read_text())[1]
i=int(np.searchsorted(z.times,Ball.endpoints(*r['root']).c)-1)
b,_=observe(af,i,1,r,d,2*d)
f2,f1,f0=b[10:13];y0=d**4.5;y1=16*d**3.5;y2=416*d**2.5;y3=18000*d**1.5
src=(f2[0]*y2+f1[0]*y1+f0[0]*y0)*(1+1e-12)
der=(f2[0]*y3+(f2[1]+f1[0])*y2+(f1[1]+f0[0])*y1+f0[1]*y0)*(1+1e-12)
weak=1.415*d*src*(1+1e-12)
wideRate=max(y0/(h*h*ell*ell),y1/(h*ell),y2)
thirdRate=2*.415*18000*d*d*math.sqrt(h*a)
out=[]
for m,Ewide,rr,inv,cap in [(3,.000781874,1.538362e-7,4690.576,[2109,2130]),(7,.000615376,1.795445e-7,3091.614,[4053,5165])]:
    en=inv*weak;corr=min(Ewide,inv*rr);diff=max(en/Ewide,en/corr)*(1+1e-12);inside=max(diff,wideRate,thirdRate)*(1+1e-12)
    out.append({'m':m,'fieldH1Upper':en*(1+1e-12),'globalDiffuseRatio':diff,'northRatio':inside,'twoRootFieldMeanUpper':(cap[0]*diff+cap[1]*inside)*(1+1e-12)})
print(json.dumps({'state':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203','shell':d,'strongFrozenGaussSource':src,'firstMaterialDerivative':der,'H1DualUpper':weak,'profiles':out},indent=2))
