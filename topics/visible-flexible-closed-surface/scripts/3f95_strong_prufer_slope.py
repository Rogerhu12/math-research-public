"""Outward phase bounds for the D3 tail's exact log clock and meridian turning."""
import json
import math
from mpmath import iv


def upper(x):
    return math.nextafter(float(x.b),math.inf)


def lower(x):
    return math.nextafter(float(x.a),-math.inf)


def slope_enclosure(panels=256,depth=24):
    iv.dps=42
    I=iv.mpf;k=iv.sqrt(72);q=I(3)/2;d0=I('0.018');w0=I('0.000055');root17=iv.sqrt(17)
    total=I(0);records=[]
    for n in range(depth):
        d=d0/q**n;mu=w0*q**(-3*n)*d
        tables=[];ramp_lengths=[]
        for side,(p0,p1) in enumerate(((q**3*d,1/d),(1/d,d))):
            s0,c0=((4/root17,1/root17) if side==0 else (1/root17,4/root17))
            sl=(s0-d)**2;cl=(c0-d)**2;su=(s0+d)**2;cu=(c0+d)**2
            logratio=iv.log(p1/p0)
            p=[p0*iv.exp(logratio*(t**3*(10+t*(-15+6*t)))) for t in [I(j)/panels for j in range(panels+1)]]
            vals=[];length=I(0)
            for j in range(panels):
                a,b=I(j)/panels,I(j+1)/panels
                low,high=(p[j],p[j+1]) if side==0 else (p[j+1],p[j])
                t=I(.5) if 2*j<=panels<=2*(j+1) else (b if 2*j<panels else a)
                lp=abs(logratio)*30*(t*(1-t))**2/(2*d)
                vals.append((17*mu/low+k*mu*lp*(su+cu/low**2)))
                length+=2*d/panels/(low*sl+cl/high)
            tables.append(vals);ramp_lengths.append(length)
        # For any point of a phase part, bound the remaining distance to its exit.
        td=iv.sin(d)/iv.cos(d)
        tan_diff=lambda v:(v-td)/(1+v*td)
        tan_sum=lambda v:(v+td)/(1-v*td)
        arctan=lambda v:iv.atan2(v,I(1))
        first=arctan(q**3*d*tan_diff(I(4)));last=arctan(d*tan_diff(I('.25')))
        mid=arctan(d/tan_sum(I('.25')))+arctan(d/tan_sum(I(4)))
        lengths=[first,ramp_lengths[0],mid,ramp_lengths[1],last]
        turn=[17*mu/(q**3*d),max(upper(x) for x in tables[0]),17*mu*d,max(upper(x) for x in tables[1]),17*mu/d]
        maxima=[]
        for j in range(5):
            Rmin=iv.exp(-(total+sum(lengths[j:]))/k)
            maxima.append(upper(I(turn[j])/Rmin**18))
        records.append(max(maxima));total+=sum(lengths)
    # All more distant layers use the R325 full-length bound, independent of this truncation.
    d=d0/q**depth;Rmin=iv.exp(-I('27.6')*I('.054')/k)
    deep=(17*w0*q**(-3*depth)+k*w0*q**(-3*depth)*(1+1/d**2)*iv.log(1/d**2)*I('1.875')/2)/Rmin**18
    return dict(panels=panels,depth=depth,finite_max=max(records),layer_bounds=records,deep_bound=upper(deep),
                radius_lower=lower(iv.exp(-(total+I('27.6')*d*q/(q-1))/k)))


if __name__=='__main__':
    print(json.dumps(slope_enclosure(),indent=2))
