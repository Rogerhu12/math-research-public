"""Prices for the genuine inhomogeneous radial corrections with both linearized phase conditions."""
import json
from decimal import Decimal as D,localcontext
with localcontext() as ctx:
    ctx.prec=50
    unit=D(1)
    d=unit/2**24
    def u(x):return x.next_plus()
    def a(*x):return u(sum(x))
    def p(x,y):return u(x*y)
    def div(x,y):return u(x/y)
    def lo(x):return x.next_minus()
    bMetrics=[D('.0098299358'),D('.0102072440')]
    out=[]
    for i,m in enumerate([3,7]):
        field=D(['1.4827e-8','1.01614e-8'][i]);eta=D(['8.489715e-10','5.624951e-10'][i])
        broad=D(['2.896101e-6','1.984776e-6'][i]); originalK=D(['2.700817e-6','1.815513e-6'][i])
        root=D(['.080912','.152759'][i])
        # The two inhomogeneous root-collar field bounds above include the actual signed body and its material derivative.
        zcost=D(['40209702','138170472'][i]);km=D('196');etaLoad=D('5158');bLoad=D('152')
        raw=D('1.4e-8');kw=a(field,D('5.020e-14'))
        bulk=div(a(p(zcost,field),p(etaLoad,eta),p(bLoad,broad),p(km,kw),p(D('1060913'),raw)),D('9.424777960769375'))
        residualB=a(root,bulk,p(D('5.169234e9'),eta),p(D('1112231397.644'),broad),D('.003'))
        pt=D(['4.348e-19','3.320e-19'][i]); inverseThin=D(['1.331520e-19','8.77621e-20'][i])
        wideEta=D(['4690.576','3091.614'][i])*D(['1.538362e-7','1.795445e-7'][i])/16
        correctedThin=lo(D('.000214869')-div(p(D('1.116e9'),pt),bMetrics[i]))
        zeta=div(residualB,correctedThin); corrB=div(p(pt,zeta),bMetrics[i])
        wideNorm=D(['.000781874','.000615376'][i])
        deltaNorm=a(p(inverseThin,zeta),p(wideNorm,corrB))
        deltaEta=a(div(p(inverseThin,zeta),D(16)),p(wideEta,corrB))
        etaFinal=a(eta,deltaEta);broadFinal=a(broad,corrB)
        kThin=p(p(D(416),d**2*d.sqrt()),zeta)
        # Physical sign on the thin support, and physical curvature change normalized by the original squared radius.
        relThin=div(a(kThin,p(D('5.210'),etaFinal)),D('2.2714')*d)
        newK=a(originalK,p(D('1833.045'),deltaEta),div(corrB,D('1.59065')**2),div(kThin,D('1.59275')**2))
        relBroad=div(a(broadFinal,p(p(D('1833.045'),D('1.723')**2),etaFinal)),D('.0000346'))
        assert correctedThin>D('.00021481') and relThin<D('.075') and relBroad<D('.22')
        out.append({k:str(v) for k,v in dict(m=m,root=root,fieldBulk=bulk,fullInputB=residualB,phaseConstrainedThin=correctedThin,thinAmplitude=zeta,extraBroad=corrB,extraProduct=deltaNorm,extraEta=deltaEta,totalEta=etaFinal,broadTotal=broadFinal,maxThinK=kThin,relativeToNegativeCurvatureThin=relThin,relativeToNegativeCurvatureBroad=relBroad,completeSecondMetricDerivativeOverOldRadiusSquared=newK).items()})
    print(json.dumps({'result':'Upper bounds for the complete particular linear correction; the two finite angular systems are independent.','systems':out},indent=2))
