"""Resolve the remaining closed material rectangles on the same twelve-patch sphere."""
import json
import os
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import r940_cover_the_initial_axis_and_every_time_of_the_new_physical_quartic_pressure_field as base

# The first entry was the sole 74.7482-ppm box. The other seventeen were
# already certified at 74.73 ppm in run 49387526753.
CELLS = [(84,76),(85,76),(3,60),(30,50),(41,58),(93,60),(93,92),(95,55),
         (95,92),(96,55),(96,76),(96,92),(97,92),(99,60),(100,78),
         (101,78),(118,50),(118,60)]


def restrict_radial(data, half):
    result = []
    for start in range(0,len(data),6):
        layer = data[start:start+6]
        assert len(layer) == 6
        left = [layer[0]]
        right = [layer[-1]]
        while len(layer)>1:
            layer = [(a+b)*(base.one/2) for a,b in zip(layer,layer[1:])]
            left.append(layer[0])
            right.append(layer[-1])
        result.extend(left if half==0 else right[::-1])
    return result


def verify_angles(data, ppm):
    # The cubic angular enclosure includes the pointwise absolute Taylor
    # remainder on the transformed interval. Derivatives are formed before
    # subdivision; no subchart rescales the physical tangent vectors.
    m = base.m
    eps = m.c.native_data([m.A(str(ppm))/1000000])
    totals = Counter()

    def inspect(center,width,depth):
        buf=m.c.native_data(m.affine_angle(m.transform(data,center,width)))
        assert len(buf)==711*36*10
        counts=np.zeros(8,dtype=np.int64)
        status=m.tensor(buf.ctypes.data,eps.ctypes.data,min(7,2+depth),counts.ctypes.data)
        if status==0:
            totals['leaves']+=int(counts[7])
            totals['radial_checks']+=int(counts[0])
            totals['angular_depth']=max(totals['angular_depth'],depth)
            return True
        if depth==5:
            return False
        half=width/2
        return inspect(center-half,half,depth+1) and inspect(center+half,half,depth+1)
    return inspect(base.zero,base.one,0),dict(totals)


def main():
    base.initialize(sys.argv[4])
    base.sharpen()
    part=int(os.environ['PART'])
    groups = [[CELLS[0]],CELLS[1:7],CELLS[7:13],CELLS[13:]]
    rows=[]
    for j,k in groups[part]:
        base.cache.clear()
        first=base.quartics(base.full(j),j,k)
        second=base.quartics(base.full(239-j),239-j,k)
        data=list(base.m.derivs(first[0],k,False))
        for side,physical in enumerate((first,second)):
            for link in physical[2]:
                for control in link:
                    data.extend(base.m.derivs(control,k,side))
        assert len(data)==711*36
        halves=[restrict_radial(data,h) for h in (0,1)]
        trials=([74.73,74.715,74.70,74.68,74.65,74.60] if part==0
                else [74.71,74.68,74.65,74.60])
        known=74.7482 if part==0 else 74.73
        checks=[]
        for price in trials:
            tests=[]
            for h,subset in enumerate(halves):
                good,stats=verify_angles(subset,price)
                tests.append([good,stats])
                if not good:
                    break
            checks.append([price,tests])
            passed=len(tests)==2 and all(row[0] for row in tests)
            print('MATERIAL_PAIR',j,k,price,passed,tests,flush=True)
            if passed:
                known=price
            else:
                break
        rows.append([j,k,known,checks])
    Path('rechecked.json').write_text(json.dumps(rows,separators=(',',':')))
    print('VERIFIED_LEVELS',part,[(j,k,price) for j,k,price,_ in rows],flush=True)

if __name__=='__main__':
    main()
