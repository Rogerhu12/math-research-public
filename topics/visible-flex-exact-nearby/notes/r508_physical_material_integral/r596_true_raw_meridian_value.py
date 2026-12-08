"""Measure the actual raw missing value coefficient for the signed low posterior."""
from pathlib import Path
import json
import sys

import numpy as np


def positive_moment_radii(root,prefix,columns):
    total=0.
    mass=np.full(columns,.5)
    if prefix=='packed':mass[0]=1.
    count=0
    for part in range(4):
        stem=root/f'{prefix}-{part}'
        rows=np.array(json.loads(stem.with_suffix('.json').read_text()))
        h=rows[:,1]-rows[:,0]
        if np.any(h<=0):raise ValueError('physical time cells')
        z=np.memmap(stem.with_suffix('.bin'),dtype='<f8',mode='r',shape=(len(h),columns,10))
        for offset in range(0,len(h),512):
            ix=slice(offset,offset+512)
            bound=np.sum(abs(z[ix,:,:9]),axis=2)+z[ix,:,9]
            total+=np.sum(h[ix,None]*bound**2/mass)*(1+3e-12)+1e-230
        count+=len(h)
    return count,total*(1+2e-10)+1e-220


def run(root):
    low=positive_moment_radii(root,'packed',25)
    mid=positive_moment_radii(root,'tail',22)
    high=np.hypot(np.sqrt(1+1062**2)*1.505905e-14,np.sqrt(10.438858742)*1.147808e-12)
    fn=np.sqrt(low[1]+mid[1]+high**2)*(1+2e-11)
    # Uniform on the three Bernstein inputs, including the explicit pulse.
    s=np.nextafter(2.171e-7,np.inf)
    t=np.sqrt(93.)*2.813187e-12
    h=t+s*(7/2048)**2*2.32
    gamma=(1.351391e-11/16)*1.235+s*(7/2048)**2
    density=fn*(3*h/.62+gamma*(1+6*5.05/.62))*(1+3e-12)
    print('TRUE_RAW_REFERENCE_VALUE',json.dumps(dict(lowCells=low[0],midCells=mid[0],densityL2=fn,
          trialSup=t*(1+2e-12),missingL2=density)),flush=True)


if __name__=='__main__':
    run(Path(sys.argv[1]))
