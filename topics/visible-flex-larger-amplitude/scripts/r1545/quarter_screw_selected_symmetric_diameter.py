"""Directly certify the selected half-turn averaged physical word, including floating averages."""
import json
import numpy as np
from quarter_screw_finite_seed_diameter import reference,cover,exact,A
from quarter_screw_initial_support_seed import slab,Centers,R
ref,eref=reference()
u,Z,J=slab(.024,49)
nq=8192;eta=1.2e-7
C=Centers(Z,u,nq,eta)
displacement,radius,sha=cover(C,ref,eref,nq)
logsum=A(C.N+1).log()+max(A(0),exact(float(C.logw.max())))
excess=exact(eta)*logsum+abs(exact(R)-A(197,1000))
cc=A(1817894746640,10**12)+2*displacement+2*excess
hc=A(1665418530224,10**12)+displacement+excess
hh=A(1571533238172,10**12)
base=max(cc,hc,hh).upper()
# A uniform bound valid for every added convex generator inside B(0,.6).
addCloud=(A(3,5)+radius+A(197,1000)+excess).upper()
addHard=A(883995,10**6)+A(3,5)
addPair=A(6,5)
whole=max(base,addCloud,addHard,addPair).upper()
print(json.dumps(dict(input="half-turn-averaged-1507fe6f",h0="3/16",eps=".001",end=".024",
    nu=49,nq=nq,eta=eta,seedSHA256=sha,centers=C.N,
    nearestTrueEdgeUpper=str(displacement),centerRadiusUpper=str(radius),
    maxLogWeight=float(C.logw.max()),supportExcessUpper=str(excess.upper()),
    centerCenterUpper=str(cc.upper()),hardCenterUpper=str(hc.upper()),
    baseDiameterUpper=str(base),addedRadius=".6",addedToCloudUpper=str(addCloud),
    augmentedDiameterUpper=str(whole),unusedDiameterAllowance=str((A(188,100)-whole).lower()),
    remainingHausdorffAllowance=str(((A(188,100)-whole)/2).lower()),
    sameFixedInputOnly=True,continuousCKSlabCertified=False,
    relativeSeamSaddleGraftAndCommonMetricRemain=True)),flush=True)
assert whole<A(188,100)
