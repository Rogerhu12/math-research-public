"""Whole-time metric, displacement and reach bounds for an exact flexible disk."""
import json
import math
from mpmath import iv


def enclosure(x):
    return [math.nextafter(float(x.a),-math.inf),math.nextafter(float(x.b),math.inf)]


def verify(n=1024):
    iv.dps=45
    I=iv.mpf
    radius,chord,width,angle=I('1.04'),I('.523'),I('.2'),I('1.42')
    rho=I(1)/16
    qstar=I('.104')
    def smooth(t):
        return t**4*(35+t*(-84+t*(70-20*t)))
    def integrate(q,fn,increasing):
        stop=min(q,width)
        total=I(0)
        for j in range(n):
            left=fn(angle*smooth(stop*j/(width*n)))
            right=fn(angle*smooth(stop*(j+1)/(width*n)))
            lo,hi=(left,right) if increasing else (right,left)
            total+=stop*I([lo.a,hi.b])/n
        return total+max(I(0),q-width)*fn(angle)
    sag=integrate(radius-chord,iv.sin,True)
    curved=integrate(qstar,iv.cos,False)
    rt=chord+integrate(radius-chord,iv.cos,False)
    def gap(q,c):
        return (iv.sqrt(3)*(chord+c)-iv.sqrt(radius**2-(chord+q)**2))/2
    sep=gap(qstar,curved)+gap(I(0),I(0))
    k=35*angle/(16*width)
    single=iv.cos(angle/2)
    shallow=iv.cos(angle*smooth(qstar/width))
    assert gap(I(0),I(0))>0 and sep>2*rho
    assert 2*rho/min(single,shallow)<iv.pi/k and k*rho<1
    assert 2*chord>radius and angle<iv.pi/2
    assert chord+rt/2>sag
    assert sag/(2*radius)>I('.2038') and sag/(4*radius)>I('.1019')
    return dict(parameters=['1.04','.523','.200','1.42'],panels=n,
                sag=enclosure(sag),heldRatioLower=enclosure(sag/(2*radius))[0],
                euclideanRatioLower=enclosure(sag/(4*radius))[0],
                diameter=enclosure(2*radius),curvature=enclosure(k),reach=enclosure(rho),
                reachRatioLower=enclosure(rho/(2*radius))[0],
                distinctSectorSeparation=enclosure(sep),shallowCosine=enclosure(shallow),
                singleCosine=enclosure(single),tipHorizontalRadius=enclosure(rt))


if __name__=='__main__':print(json.dumps(verify(),indent=2))
