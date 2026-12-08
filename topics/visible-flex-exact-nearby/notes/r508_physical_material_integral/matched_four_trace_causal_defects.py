"""Price both physical differential defects of the four exact characteristic traces."""
import json
import math
from pathlib import Path
import numpy as np


def run():
    metric=json.loads(Path('metric.json').read_text())
    tube=np.load('tube-0.03.npy')
    v=np.load('variation-0.03.npy')
    if tube.shape!=(2952,7) or v.shape!=(2952,13):raise ValueError('wrong signed tube')
    roots=(4.671418214845624,6.230920331077978); mid=5.45176731631273
    span=roots[1]-roots[0]; step=4.e-10
    cuts=(roots[0]-step,mid,roots[1]+step)
    # Generic positive majorants for shape, its first/second derivatives.
    def shape(x,e,s):
        if e: return (x+s*x*x*(x-1),1+s*x*(3*x-2),s*(6*x-2))
        return (1-x+s*x*(1-x)**2,-1+s*(1-x)*(1-3*x),s*(6*x-4))
    out=[]
    for side in range(2):
        # log loss in the inward orientation is a positive summand of
        # twice either physical Perron exponent. Use the smaller.
        logloss=2*math.log((6.088852,1.923982)[side])+1.e-10
        result=[]
        for e,s in ((0,1),(1,1),(0,-1),(1,-1)):
            high=low=0.; largest=supz=0.; seen=0.
            for row,t,vr in zip(metric,tube,v):
                l=max(cuts[side],row['l']); r=min(cuts[side+1],row['r'])
                if l>=r:continue
                dt=r-l+1.e-14;seen+=dt
                x0=max(0,(l-roots[0])/span-1.e-9)
                x1=min(1,(r-roots[0])/span+1.e-9)
                # Whole interval: first derivative extrema are at 1/3 or
                # 2/3, second derivative affine, the shapes monotone.
                nodes=[q for q in (x0,x1,1/3,2/3) if x0<=q<=x1]
                if not nodes:raise ValueError('missing profile interval')
                triples=[shape(q,e,s) for q in nodes]
                a,a1,a2=[max(abs(z[i]) for z in triples)/1.559**i+2e-10 for i in range(3)]
                wlo=max(1/1.112,row['w'][0]*(1-1.e-8)); whi=min(1.726,row['w'][1]*(1+1.e-8))
                u=min(.4000001,max(abs(x) for x in row['u'])+2e-8)
                Wlo=max(.627,t[6]-1e-9);Clo=max(.385,t[5]-1e-9)
                H0=1/(wlo*Wlo)
                z=vr[11]+1e-9; mc=min(1.142/Clo,vr[10]+1e-9)
                f=.00061; V=2*z*z/Wlo**1.5+3*whi**2*f/Wlo**2.5
                beta=u*(7.526+8.154)/Wlo**1.5+1.515*V/wlo
                dw=2*whi*1.515*(z*z/wlo**2+f/Wlo)/Clo+2*z*(1.515*mc+.515)/math.sqrt(Wlo)
                # True y=H_N(g) with optional constant end phase shift.
                jhi=min(19.982,t[4]/.820988+1e-8)
                ijhi=min(1/.1211,vr[7]*1.358273+1e-8)
                A=7.526/Wlo**1.5
                low+=dt*math.sqrt(ijhi)*(A*a2+beta*a1+V*a)/3
                high+=dt*math.sqrt(jhi)*H0*z*(a*(u+dw)+2*a1)
                largest=max(largest,math.sqrt(jhi)*H0*a)
                supz=max(supz,z)
            if abs(seen-(cuts[side+1]-cuts[side]))>5.e-8:raise ValueError('incomplete half')
            # For positive weight b, against |z'| both signs are charged;
            # here only the unweighted TV bound is used.
            high+=largest*(.3951+supz*logloss)
            result.append([round(x*(1+1e-8)+1.e-8,10) for x in (low,high)])
        out.append(result)
    return out

if __name__=='__main__':
    print(json.dumps(run(),separators=(',',':')))
