"""Interval-check full curvature-radius reach and strong displacement of a flat cap."""
import json
import math
from mpmath import iv


def enc(x):
    return [math.nextafter(float(x.a),-math.inf),math.nextafter(float(x.b),math.inf)]


def verify():
    iv.dps=45
    I=iv.mpf
    R,b,d,e,a=I('1.04'),I('.523'),I('.245'),I('.012'),I('1.48')
    K=a/(d-e);rho=1/K;step=I(1)/2000;n=1034
    def primitive(x):return x**4*(I(5)/2-3*x+x**2)
    def angle(j):
        q=j*step
        if j<=24:return K*e*primitive(q/e)
        if j<=466:return K*(q-e/2)
        if j<=490:return a-K*e*primitive((d-q)/e)
        return a
    gap=[];loss=[]
    C=I(0);h=I(0)
    for j in range(n):
        q=j*step
        gap.append((iv.sqrt(3)*(b+C)-iv.sqrt(R**2-(b+q)**2))/2)
        th=I([angle(j).a,angle(j+1).b])
        C+=step*iv.cos(th)
        h+=step*iv.sin(th)
        loss.append(((j+1)*step-C).b)
    j=n-1;dist=I(0)
    for i in range(n):
        while j>=0 and gap[i]+gap[j]>2*rho:j-=1
        if j<0:break
        dist=max(dist,(loss[i]+loss[j]).b)
    worst=2*rho+dist
    assert worst<iv.pi/K and 2*rho/iv.cos(a/2)<iv.pi/K
    assert abs(n*step-(R-b))<I('1e-43') and 2*b>R and a<iv.pi/2
    assert b+(b+C)/2>h and h/(2*R)>I('.2018') and h/(4*R)>I('.1009')
    assert rho>I('.15743') and rho/(2*R)>I('.0756')
    return dict(sag=enc(h),diameter='2.08',heldRatioLower=enc(h/(2*R))[0],
                euclideanRatioLower=enc(h/(4*R))[0],K=enc(K),uniformReach=enc(rho),
                reachRatio=enc(rho/(2*R)),largestPossibleCombinedShortChordHorizontalLoss=enc(dist),
                maximumDistinctSectorPathLength=enc(worst),shortGeodesicLimit=enc(iv.pi/K),depthCells=n)


if __name__=='__main__':print(json.dumps(verify(),indent=2))

