"""Two material halfwaves in the true equidensity angle, with the conormal shift for F."""
from pathlib import Path
import json
import math
import numpy as np


def run():
    rows=json.loads(Path('metric.json').read_text())
    t=np.load('tube-0.03.npy');v=np.load('variation-0.03.npy')
    c=json.loads(Path('clipped-curvature.json').read_text())
    if t.shape!=(2952,7) or v.shape!=(2952,13) or c['totalXi']!='.00010022':
        raise ValueError('wrong signed tube')
    lower={x['index']:float(x['minusK'][0]) for x in c['rows']}
    south,north,mid=4.671418214845624,6.230920331077978,5.45176731631273
    qtop=1.5; F=.00061; P=1.515; B=.515
    results=[]
    for side in range(2):
        root=(south,north)[side]; sign=(1,-1)[side];mu=(20.,2.19)[side]
        gain=(6.088852,1.923982)[side]
        bf=drift=total=regular=0.; top_z=top_k=0.
        # Price the envelope at a missing endpoint fragment explicitly.
        for i,row in enumerate(rows):
            rr=sorted([sign*(row['l']-root),sign*(row['r']-root)])
            l=max(-4.e-12,rr[0]);r=min(abs(mid-root),rr[1])
            if l>=r:continue
            width=(r-l)+1e-14;total+=width
            flo=max(0.,l-4.e-12);fhi=r+4.e-12
            # If a cell meets the edge .000145, charge both one-sided pieces.
            rootW=max(0.,min(fhi,.000145)-flo)
            regW=max(0.,fhi-max(flo,.000145))
            I=2*math.sqrt(rootW/mu) if rootW else 0.
            if regW:
                if i not in lower or lower[i]<=0:raise ValueError('missing positive curvature bound')
                I+=regW/math.sqrt(lower[i]*(1-1e-10))
            wlo=max(1/1.112,row['w'][0]*(1-1e-8));w=min(1.726,row['w'][1]*(1+1e-8))
            u=min(.401,max(map(abs,row['u']))+2e-8);W=max(.627,t[i,6]-1e-9);C=max(.385,t[i,5]-1e-9)
            q=min(qtop,t[i,4]+1e-9);iq=v[i,7]+1e-9;z=v[i,11]+1e-9
            H=v[i,8]+1e-9
            f=min(H,w*P*F/(C*W)); fs=q*iq*math.e*f*max(1.,math.log(max(1.,H/max(f,1e-90))))/.0037
            # Cauchy interpolation uses the complete complex .030 input, and the real cofactor bound.
            SS=min(8.154,(1.142**2+z*z*4.426/wlo**2+F)/C)
            sw=P*P*SS+2*P*B*1.142+B*B*7.526
            # Split |m0+f^2| <= d0 + z^2*d2 + z*|z'|*d1.
            d0=3*w*w*F/(C*W)+.5*u*H+(u/2+f)*(u/2+w*P*F/(C*W))+f*f
            d2=(2+SS+7.526+2)/C+.5+2.5*u*P/(wlo*C)+2*sw/(C*W)+(u/2+f)*P/(wlo*C)
            d1=2*P/(wlo*C)
            regular+=.5*q*(d0*I+width*z*d2)+width*fs/2
            top_k=max(top_k,.5*q*d1);top_z=max(top_z,z)
            bf+=width*f;drift+=2*width*H
        if abs(total-abs(mid-root))>5.1e-8:raise ValueError('half clock gap')
        # Near a possible omitted endpoint fragment, real global boxes give
        # d0<2.1,d2<300,d1<9, q<=1.5, and the germ slope is <=21.
        # No omitted interior face is allowed.
        if any(rows[i]['r']<rows[i+1]['l']-1e-13 for i in range(len(rows)-1)):
            raise ValueError('interior material gap')
        tv=.3951+top_z*(2*math.log(gain)+1e-9)
        mass=regular+top_k*tv+.1
        refl=.5*math.log(.3951/math.sqrt(mu*.00014))+math.log(gain)+1e-7
        bounds=[x*(1+1e-8)+1e-7 for x in (drift+1e-5,bf+1e-6,mass,refl)]
        results.append(bounds)
    return results

if __name__=='__main__':
    print(json.dumps(run(),separators=(',',':')))
