"""Time-centered coupling of affine traces to all matched radial bubbles."""
import json
import math
from pathlib import Path
import sys

import numpy as np

from matched_compact_condensation import cells, load_zip


FEE=1.000000001
CUTS=(0,1,10,46,47,355,4096,20480)


def solve(directory,layout,output):
    rows=json.loads(layout.read_text())
    maxs=np.zeros((len(CUTS),4))
    widths=np.zeros(len(CUTS))
    hmax=0.
    for path in sorted(directory.glob('bank-*.zip')):
        for _,left,right,rads,blocks in cells(load_zip(path)):
            left,right=float(left),float(right)
            if right<=4.29 or left>=7.11:continue
            # Temporal derivatives of the two original signed cubics, with
            # both Fourier signs. The derivative is in the scaled [-1,1] clock.
            sums=[]
            for i in (0,1):
                value=0.
                for power in (1,2,3):
                    a=blocks[4*i+power]
                    if len(a):
                        value+=power*(abs(a[0])+2*float(np.sum(np.abs(a[1:]))))
                sums.append(value*FEE+1e-80)
            for row in rows:
                l,r,p,lo,hi,dr,ds,dg,dv,d,s,g,v=row
                leftmost=max(l,left); rightmost=min(r,right)
                if rightmost<=leftmost:continue
                h=min(2.**(-p),(rightmost-leftmost)*FEE)
                q=h/3.14159*FEE
                beta=61440*q
                dd,es,eg,ev=(np.array([dr,ds,dg,dv])+8.63*np.array(rads,dtype=float)+1e-15)*FEE
                zz=(dd+2*beta*es+eg*beta**2+ev*q*q)*FEE
                a=(lo-zz)/FEE
                if a<=0 or (hi+zz)*FEE>16*a:raise ValueError('spectral window')
                rho=2*.6**64*FEE
                k0=sums[0]*(h/(right-left))*FEE
                s0=sums[1]*(h/(right-left))*FEE
                osc_d=k0+dd
                osc_s=s0+es
                # The affine angular slope minus its temporal mean has
                # norm at most h*61440/sqrt(12) times the radial slope.
                mix=beta+61440*h/3.46410*FEE
                def norm3(t,y,z,j):
                    return min(math.hypot(t,y,z),math.hypot(t,y+z/math.sqrt(1+9*j*j)))*FEE+1e-80
                for i,j in enumerate(CUTS):
                    k=norm3(osc_d+mix*s,osc_s+beta*g,q*v,j)
                    kref=norm3(k0+mix*(s+es),s0+beta*(g+eg),q*(v+ev),j)
                    dk=norm3(dd+mix*es,es+beta*eg,q*ev,j)
                    grad=max(dd+es,eg+es)
                    de=min(max(grad,ev),grad+ev/(1+9*j*j))*FEE
                    err=(de+dk*(k/lo+kref/a)+k*kref*zz/(lo*a)+kref*kref*rho/a)*FEE
                    # Both restricted tests have frequency at least j. All
                    # intermediate bubble frequencies are still present.
                    lift=(1+math.sqrt(1+beta**2+q*q)*k/lo)*FEE
                    maxs[i]=np.maximum(maxs[i],(err,de,dk,lift))
                    widths[i]=max(widths[i],k/lo*FEE)
                hmax=max(hmax,h)
    if hmax<=0:raise ValueError('empty physical chain')
    result={str(j):[*map(float,maxs[i]),float(widths[i])] for i,j in enumerate(CUTS)}
    output.write_text(json.dumps(result)+'\n')
    print(json.dumps(result))
if __name__=='__main__':
    solve(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
