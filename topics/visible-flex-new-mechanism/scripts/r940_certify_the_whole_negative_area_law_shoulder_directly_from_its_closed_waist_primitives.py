"""Validate the complete ideal negative shoulder from the already enclosed waist primitives."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from flint import arb, ctx


def binary(x):
    n, d = float(x).as_integer_ratio()
    return arb(n)/d


def enclosure(pair):
    lo, hi = map(binary,pair)
    return arb((lo+hi)/2,(hi-lo)/2)


def upper_norm(x,z):
    return (x.abs_upper()**2+z.abs_upper()**2).sqrt().upper()


def jet(coeff, error, h, order):
    value=arb(0)
    for j in range(len(coeff)-1,order-1,-1):
        multiplier=math.prod(range(j-order+1,j+1))
        value=value*h+coeff[j]*multiplier
    return value+arb(0,error[order])


def lower_float(x):
    return math.nextafter(float(x.lower()),-math.inf)


def certify(table,depth):
    dim=arb(89)/10
    radius=arb(952905)/1000000
    height=arb(1093)/1000
    lam=arb(12)/100
    ax,ay,az=(arb(v)/2**20 for v in (30545,148552,2966631))
    k_floor=arb(3332)/1000000
    M=arb(303)
    j2=1+lam**2*depth**4/6
    jl=lam**2*depth**3/3
    assert k_floor>jl and M**2*(k_floor**2-jl**2)>j2
    beta=lam**2*M*depth**3/3
    tau=lam*depth**2/2
    dx=lam**2*M*depth**4/12
    dn=tau+beta**2/2
    dy=beta+tau**2/2
    neg=1-radius*lam**2*M*depth**2
    assert neg>0
    out=[arb(20)]*5
    visits=0
    passes=0
    for ep, cf, rem in zip(table['endpoints'],table['coefficients'],table['remainder']):
        a,b=map(enclosure,ep)
        width=b-a
        cc=[[enclosure(pair) for pair in coord] for coord in cf]
        ee=[[binary(v) for v in rr] for rr in rem]
        pending=[(0,0)]
        while pending:
            level,index=pending.pop()
            visits+=1
            # Actual Taylor origin is the exact left endpoint. Cover the entire
            # true cell with t times its enclosed length, including its seam.
            t=arb(2*index+1,1)/(2**(level+1))
            h=t*width
            x,xt,xtt=(jet(cc[0],ee[0],h,j) for j in (0,1,2))
            z,zt,ztt=(jet(cc[1],ee[1],h,j) for j in (0,1,2))
            nx,nz=zt,-xt
            k=xt*ztt-zt*xtt
            s0=ax*nx*(x-radius*nx)+az*nz*(z-radius*nz)
            support=(s0-dn*upper_norm(ax*(x-2*radius*nx),az*(z-2*radius*nz))
                     -dx*upper_norm(ax*nx,az*nz)-az*dn*(dx+radius*dn)
                     -ay*dy*(height+depth+radius*dy))
            diameter=dim**2/4-(upper_norm(x,z)+dx)**2-(height+depth)**2
            gates=(k-k_floor,1-radius*k.abs_upper(),support,diameter,neg)
            if all(v>0 for v in gates):
                passes+=1
                out=[min(u,v.lower()) for u,v in zip(out,gates)]
                continue
            if level>=24 or visits>1500000:
                raise ArithmeticError(('unresolved exact primitive',level,index,[str(v) for v in gates]))
            pending.extend([(level+1,2*index+1),(level+1,2*index)])
    return dict(depth=str(depth),radius_lower=lower_float(radius),diameter_upper='8.9',
                directed_waist_curvature_floor_margin=lower_float(out[0]),
                positive_focal_margin=lower_float(out[1]),flow_support_lower=lower_float(out[2]),
                centered_squared_ball_reserve=lower_float(out[3]),negative_focal_margin=lower_float(out[4]),
                quarter_cell_count=len(table['endpoints']),visits=visits,positive_leaves=passes,unresolved=0)


def main():
    request=json.loads(Path(sys.argv[1]).read_text())
    inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    [path]=list(inp.rglob(request['parent_member']))
    with path.open('rb') as handle:
        assert hashlib.file_digest(handle,'sha256').hexdigest()==request['waist_primitive_sha256']
    ctx.prec=192
    with np.load(path,allow_pickle=False) as table:
        reports=[]
        for z in (arb(2)/100,arb(45)/100):
            result=certify(table,z);reports.append(result)
            print('DIRECTED_GEOMETRY_OF_THE_WHOLE_IDEAL_AREA_LAW_SHOULDER',json.dumps(result),flush=True)
    (out/'whole-ideal-negative-area-shoulder-from-the-certified-waist.json').write_text(json.dumps(reports)+'\n')


if __name__=='__main__':
    main()
