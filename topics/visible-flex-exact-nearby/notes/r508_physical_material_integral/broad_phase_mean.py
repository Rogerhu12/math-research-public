"""Directed full-angle first variation of the R515 mean along the broad R528 column."""
import argparse
import decimal
import json
from pathlib import Path

import numpy as np

from r508_material_scalar import AngleField, Ball, Scalar, digest

H=1/256
A=1/256
L=7/32
E=1/1024
CSTAR=8.95940e-11
JUMPS=(1,-2,2,-1)
STARTS=np.array([A,A+L,A+3*L,A+4*L])
EPS=2**-48

def poly(cs,x):
    ans=cs[-1]
    for z in cs[-2::-1]:
        ans=ans*x+z
    return ans

def estimate_metric(row,lr):
    length=Ball(row['r'])-Ball(row['l'])
    zz=(lr*2-Ball(row['l'])-Ball(row['r']))/length
    ans=[]
    for key,rem in zip(('u','k','kp','lw'),row['remainder']):
        cs=[Ball.endpoints(*q) for q in row[key]]
        val=poly(cs,zz)+Ball(0.,float(rem))
        ans.append(val)
    l,h=ans[-1].hull()
    ctx=decimal.Context(prec=64)
    left=ctx.exp(decimal.Decimal.from_float(float(np.nextafter(l,-np.inf))))
    right=ctx.exp(decimal.Decimal.from_float(float(np.nextafter(h,np.inf))))
    ans[-1]=Ball.endpoints(np.nextafter(float(ctx.next_minus(left)),-np.inf),
                           np.nextafter(float(ctx.next_plus(right)),np.inf))
    return ans

def scalar_fields(AF,i,lr):
    # All panels in this calculation are beyond the compact balancing bubble.
    Z=AF.Z
    dt=lr-Ball(Z.times[i])
    x=dt/(Ball(Z.times[i+1])-Ball(Z.times[i]))
    W=Ball(6.)-Ball(5.05)
    m1=W/140
    m2=W*W/280+(lr-Ball(6.))*m1
    m3=-W*W/2520
    vv=[];pp=[];qq=[]
    for f,z in enumerate(AF.base(i)):
        co=[z.at(j+2) for j in range(6)]
        q=poly(co,x);p=dt*poly([c/(j+1) for j,c in enumerate(co)],x)+z.at(1)
        v=(dt*poly([c/((j+1)*(j+2)) for j,c in enumerate(co)],x)+z.at(1))*dt+z.at(0)
        aa,bb=AF.bubbles[f].at(0),AF.bubbles[f].at(1)
        vv.append(v+aa*m2+bb*m3);pp.append(p+aa*m1);qq.append(q)
    vv[0]=vv[0]+Ball(0.,CSTAR)
    return vv,pp,qq

def field_price(AF,i,row,lr):
    (v,va,vaa),(p,pa,_),(pp,_,_)=scalar_fields(AF,i,lr)
    u,k,kp,w=estimate_metric(row,lr)
    w2=w*w;W=v*2-(p*p+va*va)/w2;rt=W.sqrt()
    C=(vaa+u*p)/w2-1
    M=(pa-u*va)/w2
    S=(pp-u*p)/w2-1
    det=S*C-M*M
    Q=-w*C/rt
    g=-u+2*p*det/(W*C)
    ell=-2*(p*M+va*C)/W
    q=-k;sq=q.sqrt()
    ca=Q/32;cb=-Q*g/8
    cc=Q*g*g/8-3*w*w2*det/(2*W*rt)
    cd=-w/(2*rt)-ell*ell/(8*Q)
    b_q=(-2.5*ca*kp*kp/q-1.5*cb*kp)/(q*q*sq)-.5*cc/(q*sq)+.5*cd/sq
    b_kp=2*ca*kp/(q*q*sq)+cb/(q*sq)
    mean=lambda F:(F/AF.jac).sum()/AF.N
    def other(e,et):
        du=-et
        dC=-2*e*(C+1)+p*du/w2
        dS=-2*e*(S+1)-p*du/w2
        dM=-2*e*M-va*du/w2
        dd=dS*C+S*dC-2*M*dM
        dW=2*e*(p*p+va*va)/w2
        dQ=Q*(e+dC/C-.5*dW/W)
        dG=-du+2*p*dd/(W*C)-(g+u)*(dW/W+dC/C)
        dEll=-2*(p*dM+va*dC)/W-ell*dW/W
        dca=dQ/32
        dcb=-(dQ*g+Q*dG)/8
        dcc=(dQ*g*g+2*Q*g*dG)/8-3*w*w2/(2*W*rt)*(dd+det*(3*e-1.5*dW/W))
        dcd=-(w/(2*rt))*(e-.5*dW/W)-ell*dEll/(4*Q)+ell*ell*dQ/(8*Q*Q)
        return mean(dca*kp*kp/(q*q*sq)+dcb*kp/(q*sq)+dcc/sq+dcd*sq)
    return mean(b_q),mean(b_kp),other(1,0),other(0,1)

def derivative_range(lo,hi,sl,sr):
    # phi'' is the probability-convolution of the un-smoothed piecewise jumps.
    aa=0;bb=0
    for x,j in zip(STARTS,JUMPS):
        if lo>=x+sr: aa+=j;bb+=j
        elif hi>=x+sl: aa+=min(0,j);bb+=max(0,j)
    return Ball.endpoints(max(-1.,aa),min(1.,bb))

def main():
    po=argparse.ArgumentParser()
    po.add_argument('physical',type=Path);po.add_argument('optical',type=Path)
    po.add_argument('--angles',type=int,default=512)
    po.add_argument('--shifts',type=int,default=32)
    po.add_argument('--ratio',type=float,default=.009)
    arg=po.parse_args()
    if digest(arg.optical/'metric.ndjson')!='ae8823bc76ff19d9a6b483fbdc94400c6a004cf5779ce0cf24422e81c9635ab2':raise ValueError('different signed metric')
    if digest(arg.optical/'roots.json')!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418':raise ValueError('different turning circles')
    root=Ball.endpoints(*json.loads((arg.optical/'roots.json').read_text())[1]['root'])
    rr=float(root.c)
    Z=Scalar(arg.physical/'meta.json',arg.physical/'jets.bin')
    AF=AngleField(Z,arg.angles,arcs=True)
    # The slight extensions enclose every allowed exact endpoint.
    stages=[(rr-H*(p+E)-2.e-14,rr-H*p+2.e-14) for p in STARTS]
    left=stages[-1][0];right=stages[0][1]
    sl=np.arange(arg.shifts)*E/arg.shifts
    sr=np.arange(1,arg.shifts+1)*E/arg.shifts
    rad=[x for pair in stages for x in pair]
    for x in STARTS:
        for yv in np.r_[sl,E]:
            boundary=rr-H*(x+yv)
            rad.extend([boundary-2e-14,boundary+2e-14])
    tt=H*A
    while rr-tt>left:
        rad.append(rr-tt);tt*=1+arg.ratio
    regh=[Ball(0.) for _ in sl];rege=Ball(0.);regp=Ball(0.)
    dmin=np.full((len(sl),4),np.inf);dmax=-dmin.copy();nc=0;end=left
    with (arg.optical/'metric.ndjson').open() as f:
        for line in f:
            row=json.loads(line)
            l=max(left,row['l']);r=min(right,row['r'])
            if l>=r:continue
            if l!=end:raise ArithmeticError('material gap')
            end=r
            cuts=sorted(set([l,r]+[a for a in rad if l<a<r]+[a for a in Z.times if l<a<r]))
            for a,b in zip(cuts[:-1],cuts[1:]):
                ii=int(np.searchsorted(Z.times,(a+b)/2)-1)
                if not Z.times[ii]<=a<=b<=Z.times[ii+1]:raise ArithmeticError('scalar boundary')
                ab=Ball.endpoints(a,b);y=(root-ab)/H
                Dq,Dkp,Dgamma,Det=field_price(AF,ii,row,ab)
                sz=Ball(b)-Ball(a)
                yl,yr=y.hull()
                yl=np.nextafter(yl,-np.inf);yr=np.nextafter(yr,np.inf)
                for kk,(xl,xr) in enumerate(zip(sl,sr)):
                    regh[kk]=regh[kk]+Dq*derivative_range(yl,yr,xl,xr)*sz
                # phi,phi' have magnitude <=1. Both scale inequalities hold on this support.
                rege=rege+Ball(0.,float(Dgamma.mag()))*(H*H)*sz
                regp=regp+Ball(0.,float(Det.mag()))*H*sz
                for j,st in enumerate(STARTS):
                    use = ((rr-H*(st+sr)-2e-14)<b) & ((rr-H*(st+sl)+2e-14)>a)
                    if np.any(use):
                        dlo,dhi=Dkp.hull()
                        dmin[use,j]=np.minimum(dmin[use,j],np.nextafter(dlo,-np.inf))
                        dmax[use,j]=np.maximum(dmax[use,j],np.nextafter(dhi,np.inf))
                nc+=1
    if end!=right or not np.all(np.isfinite(dmin+dmax)):raise ArithmeticError('incomplete integration')
    edges=[sum((Ball.endpoints(l,r)*j for l,r,j in zip(lv,rv,JUMPS)),Ball(0.)) for lv,rv in zip(dmin,dmax)]
    def hull(v):
        return Ball.endpoints(min(x.hull()[0] for x in v),max(x.hull()[1] for x in v))
    PI=Ball.endpoints(3.141592653589792,3.141592653589795)
    row=hull([(ed+qm+rege+regp)/(3*PI) for ed,qm in zip(edges,regh)])
    def pr(a):
        l,h=a.hull();return [float(np.nextafter(l,-np.inf)),float(np.nextafter(h,np.inf))]
    print(json.dumps({'state':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203','absScalarShift':CSTAR,'angles':arg.angles,'materialCells':nc,'commonProbabilityShiftCells':arg.shifts,'relativePartition':arg.ratio,'h':H,'a':A,'l':L,'smoothingWidth':E,'integralQprimeDerivative':pr(hull(edges)),'integralQDerivative':pr(hull(regh)),'slopeAndRadiusAssumptions':'common nonnegative smooth probability convolution; abs phi and abs phi-prime at most one','integralLogRadius':pr(rege),'integralInwardSlope':pr(regp),'signedDirectMeanDerivative':pr(row)},indent=2))
if __name__=='__main__':
    main()
