"""Directed wide strips for the two curvature angles at the actual lock."""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar
from root_density_derivatives import traced, derivs
from turn_wave_coefficient import decimal_box, q160

def upper(x):
    return float(np.nextafter(float(x.mag()),np.inf))

def exp_up(x):
    p=(1-x/1024).recip()
    for _ in range(10):p=p*p
    return p

def power_cost(f,dy):
    j=Ball(np.arange(len(f.c),dtype=float))
    return (Ball(f.mag())*j*exp_up(j*dy)).sum()*dy

def side(Z,tr,me,idx):
    root=q160([tr['lowerQ160'],tr['upperQ160']])
    w=decimal_box(me['physicalW'])
    u=q160(tr['uIntervalQ160'])
    q0=q160(me['q0Integer'])*decimal_box((1-4e-8,1+4e-8))
    V,P=traced(Z,root,idx)
    v,va,vaa=derivs(V,2)
    Qlo,Qhi=([.70530943,2.21892697],[.74163025,1.11468657])[idx]
    dm=(.000245,.0018)[idx]
    dy=Ball(2.517)*Ball(dm)
    dv,dva,dvaa,dp=[power_cost(f,dy) for f in (v,va,vaa,P)]
    # The real directional gradient bounds from the final field are measured
    # in units of w. The constant lock has zero first derivative.
    dw=2*dv+dp/w*(2*1.511+dp/w)+dva/w*(2*.512+dva/w)
    realw=Ball(.631575929)
    cw=realw-dw
    cabs=Ball(Qhi)*Ball(4.42425).sqrt()/w
    dc=(dvaa+Ball(u.mag())*dp)/(w*w)
    # The principal square root has real part at least sqrt(realw-dw).
    drt=dw/(cw.sqrt()+realw.sqrt())
    dq=w*(dc/cw.sqrt()+cabs*drt/(cw.sqrt()*realw.sqrt()))
    dprime=upper(dq/q0)
    low=float(np.nextafter((Ball(Qlo)/q0-Ball(dprime)).hull()[0],-np.inf))
    strip=float(np.nextafter((Ball(low)*dm).hull()[0],-np.inf))
    if low<=0:raise ArithmeticError('lost the inverse strip')
    material=(1.028688*2.886991*2.516368,1.028688*1.137465)[idx]
    norm=upper(Ball(material*(1+1e-14))/Ball(low))
    return dict(materialWidth=dm,deltaW=upper(dw),deltaQ=upper(dq),deltaPhiPrime=dprime,
                realPartPhiPrime=low,curvatureWidth=strip,curvatureLabelDerivative=norm)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('directory',type=Path);a.add_argument('turns',type=Path);a.add_argument('means',type=Path);p=a.parse_args()
    z=Scalar(p.directory/'meta.json',p.directory/'jets.bin')
    turns=json.loads(p.turns.read_text())['roots'];means=json.loads(p.means.read_text())['result']['bounds']
    print(json.dumps(dict(state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
          normalizedAngle='3 theta / 3 z',bounds=[side(z,turns[i],means[i],i) for i in range(2)]),indent=2))
