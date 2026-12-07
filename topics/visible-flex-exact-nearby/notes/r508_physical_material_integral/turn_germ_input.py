"""Holomorphic coefficient bounds on the actual two turning germs."""
import argparse
import json
import math
import struct
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar
from root_density_derivatives import traced, derivs, polynomial
from turn_wave_coefficient import q160,decimal_box
from turn_curvature_strip import exp_up,upper

def real(h):
    return Ball(struct.unpack('>d',bytes.fromhex(h))[0])

def metric_third(data,side,tau,tr,tjoin,R):
    """Real centers and complex disk bounds. Only the south secant has a step."""
    eps=1-2*side
    kap=-eps*q160(tr['kTaylor1Through6Q160'][0])
    t=tau-tjoin
    if side:
        # In the middle of each weak-left seam the entire open disk uses the
        # cubic immediately to its left, including when t straddles the knot.
        for j in (data,data['amplitude']['plus'],data['amplitude']['minus']):
            n=j['seam'];knots=[[real(c) for c in row] for row in j['knots']]
            center=knots[n][0].c;r=R.c*1.00001
            if (not j['weakLeft'] or t.c+t.r+r>=center+.2*knots[n][3].c or
                t.c-t.r-r<=knots[n-1][0].c+knots[n-1][3].c or
                t.c+t.r+r>=real(j['bump'][0]).c):raise ValueError('north germ')
        if t.c-R.c<=1/16 or t.c+R.c>=2 or tau.c-R.c<=5.482363676240343+.717374442700289:raise ValueError('north controls')
        return kap,upper(2*q160(tr['kTaylor1Through6Q160'][1]))
    rr=Ball(.002)
    x=Ball(t.c,t.r+rr.c)
    def local(j):
        pp=[[real(c) for c in row] for row in j['knots']]
        p,q=pp[0:2]
        if (x.c-x.r<=p[0].c+p[3].c or x.c+x.r>=q[0].c-q[3].c or
            x.c-x.r<=.02832 or x.c+x.r>=real(j['bump'][0]).c):raise ValueError("metric piece")
        H=q[0]-p[0];bb=p[2]*H;ee=-2*(q[1]-p[1])+bb+q[2]*H
        cc=3*(q[1]-p[1])-2*bb-q[2]*H
        if p[0].c!=0:raise ValueError("southern polynomial is not based at zero")
        return [p[1],p[2],cc/(H*H),ee/(H*H*H)]
    pp,pl,mi=[local(j) for j in (data,data['amplitude']['plus'],data['amplitude']['minus'])]
    d=[a-b for a,b in zip(pl,mi)]
    # x is the disk center plus radius. Inputs of the base/secant cubics start at T=0.
    if tau.c+rr.c>=5.482363676240343-.717374442700289:raise ValueError("south log control")
    rel=(x-1/64)/(Ball(1/16)-Ball(1/64))
    E=rel.recip()-(1-rel).recip()
    if E.mag()>=1:raise ValueError("step exponential disk too wide")
    # Re(1+exp E)>=1 on this disk (|Im E|<1<pi/2).
    G=Ball(4.06140e-6)*16384*Ball(polynomial(d,x).mag())
    # On |t|<=R use Cauchy's formula for three derivatives of the bounded correction.
    return kap,upper(6*Ball(pp[3].mag())+6*G/((rr-R)*(rr-R)*(rr-R)))

def gather(Z,root,side):
    V,P=traced(Z,root,side)
    idx=int(np.searchsorted(Z.times,root.c))-1
    _,_,h,raw=Z.data(idx);frac=(root-Z.times[idx])/h
    q=[]
    for i in range(len(raw)):
        q.append(polynomial(raw,frac))
        raw=[p*(j+1)/(h*(i+1)) for j,p in enumerate(raw[1:])]
    return [V,P]+[z/((j+1)*(j+2)) for j,z in enumerate(q)]

def binomial_row(terms,k,l):
    fac=math.factorial(k)
    return [derivs(v*(fac*math.comb(j,k)),l)[l] for j,v in enumerate(terms) if j>=k]

def input_field(Z,turn,means,data,side,R0,d0):
    R,d=Ball(R0),Ball(d0)
    # A complex displacement in the normalized material x produces at most
    # (1-a^2)/(1-a exp(d))^2 times its size in the rational y-coordinate.
    a=Ball(.43)
    dy=d*(1-a*a)/((1-a*exp_up(d))*(1-a*exp_up(d)))
    root=q160([turn['lowerQ160'],turn['upperQ160']])
    join=q160(data['southJoin'])
    k0,k3=metric_third(data['metric'],side,root,turn,join,R)
    dk0=R*k3/2
    u=q160(turn['uIntervalQ160'])
    w=decimal_box(means['physicalW'])
    uFee=(k0+dk0)*R*R/2
    wrel=exp_up(R*(Ball(u.mag())+uFee))-1
    wdelta=w*wrel
    wmin=w-wdelta
    dw2=w*w*wrel*(2+wrel)
    w2=w*w
    q0=q160(means['q0Integer'])*decimal_box((1-4e-8,1+4e-8))
    terms=gather(Z,root,side)
    expo={}
    def dataRow(k,l):
        seq=binomial_row(terms,k,l)
        j=Ball(np.arange(len(seq[0].c),dtype=float))
        if len(j.c) not in expo:expo[len(j.c)]=exp_up(j*dy)
        weight=expo[len(j.c)]
        A=(Ball(seq[0].mag())*j*weight).sum()*dy
        rt=Ball(0.)
        for f in seq[:0:-1]:rt=(rt+(Ball(f.mag())*weight).sum())*R
        total=(Ball(seq[0].mag())*weight).sum()+rt
        return A+rt,rt,total
    inp={(k,l):dataRow(k,l) for k,l in [(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(1,2),(2,0)]}
    Qlo,Qhi=([.70530943,2.21892697],[.74163025,1.11468657])[side]
    Cmax=Ball(Qhi)*Ball(4.42425).sqrt()/w
    Mlo=(derivs(terms[1],1)[1]-derivs(terms[0],1)[1]*u)/(w*w)
    Mmax=Ball(min(1.142,upper(Ball(Mlo.mag()).sum())))
    Wlo=Ball(.631575929);Wmax=Ball(4.42425)
    def bundle(it,real):
        dV,dA,dAA,dP,dPA=[inp[z][it] for z in [(0,0),(0,1),(0,2),(1,0),(1,1)]]
        dW=2*dV+(dP*(2*real['p']+dP)+dA*(2*real['a']+dA))/(wmin*wmin)
        dW+=(real['p']*real['p']+real['a']*real['a'])*dw2/(w2*wmin*wmin)
        dC=(dAA+Ball(u.mag())*dP+uFee*(real['p']+dP))/(wmin*wmin)
        dC+=(real['c']+1)*dw2/(wmin*wmin)
        dM=(dPA+Ball(u.mag())*dA+uFee*(real['a']+dA))/(wmin*wmin)
        dM+=real['m']*dw2/(wmin*wmin)
        return dW,dC,dM
    real={'a':w*.512,'p':w*1.511,'c':Cmax,'m':Mmax}
    dW,dC,dM=bundle(0,real)
    wm=Wlo-dW
    cm=Ball(Qlo)*Wlo.sqrt()/w-dC
    mm=Mmax+dM
    dq=wdelta*(Cmax+dC)/wm.sqrt()+w*(dC/ wm.sqrt()+Cmax*dW/((wm.sqrt()+Wlo.sqrt())*wm.sqrt()*Wlo.sqrt()))
    qm=Ball(Qlo)-dq
    if min(wm.hull()[0],cm.hull()[0],qm.hull()[0])<=0:raise ValueError("lost optical sign")
    # Direct spatial derivatives are per original physical theta, divided by 3 below.
    w2m=wmin*wmin
    tot=lambda k,l:inp[k,l][2]
    Wx=2*tot(0,1)+2*(tot(1,0)*tot(1,1)+tot(0,1)*tot(0,2))/w2m
    Cx=(tot(0,3)+(Ball(u.mag())+uFee)*tot(1,1))/w2m
    Mx=(tot(1,2)+(Ball(u.mag())+uFee)*tot(0,2))/w2m
    qx=(w+wdelta)*(Cx+(Cmax+dC)*Wx/(2*wm))/(wm.sqrt()*3)
    CSpeed=3*mm/cm;CSpac=Mx/cm+mm*Cx/(cm*cm)
    BSpeed=3*(k0+dk0).sqrt()/qm
    BSpac=BSpeed*qx/qm
    # Pure time difference relative to the same complex x.
    center={'a':tot(0,1),'p':tot(1,0),'c':Cmax+dC,'m':mm}
    dwt,dct,_=bundle(1,center)
    qt=wdelta*(Cmax+dC)/wm.sqrt()+w*(dct/wm.sqrt()+(Cmax+dC)*dwt/(2*wm*wm.sqrt()))
    brt=(dk0/(k0.sqrt()+(k0-dk0).sqrt())/qm+(k0+dk0).sqrt()*qt/(qm*qm))
    # Compare an inverse map to its material start in value and Jacobian.
    displacement=R*(CSpeed+R.sqrt()*BSpeed)
    jac=exp_up(R*(CSpac+R.sqrt()*BSpac))-1
    phi1=(Ball(Qhi)+dq)/q0;phi2=qx/q0
    zd=phi2*displacement+phi1*jac
    c0=k0.sqrt()/q0
    deltaY=brt*phi1+BSpeed*zd/3
    # Exact flux identity for either foot. The product Q times its forward
    # Jacobian has logarithmic derivative u*ss/C-w*F*p/(Q*W^1.5).
    Kmax=R*(k0+dk0)/(wmin*wmin)
    ss=1+(tot(2,0)+(Ball(u.mag())+uFee)*tot(1,0))/(wmin*wmin)
    fmax=ss*(Cmax+dC)+mm*mm+Kmax*(Wmax+dW)
    mass=(Ball(u.mag())+uFee)*ss/cm+(w+wdelta)*fmax*tot(1,0)/(qm*wm*wm.sqrt())
    massErr=exp_up(R*mass)-1
    dyDensity=dk0/(q0*(k0.sqrt()+(k0-dk0).sqrt()))+(k0+dk0).sqrt()*massErr/q0
    # z_bar,t in normalized material x uses Q z'_bar/Q with the same density.
    phiMove=3*R*exp_up(R*mass)/q0*((w+wdelta)*mm/wm.sqrt()+R.sqrt()*(k0+dk0).sqrt())
    return dict(mass=upper(mass),deltaYFlux=upper(dyDensity),materialPhaseMove=upper(phiMove),
                sourceUpper=upper((w+wdelta)*(w+wdelta)*(2*Kmax*(Wmax+dW)+3*fmax)/(wm*wm*wm.sqrt())),
                radius=R0,materialStrip=d0,deltaY=upper(deltaY),Y0=c0.hull(),
                displacement=upper(displacement),dJ=upper(jac),phi1=upper(phi1),phi2=upper(phi2),
                qmin=qm.hull()[0],Wmin=wm.hull()[0],Cmin=cm.hull()[0],qmax=upper(Ball(Qhi)+dq),
                dW=upper(dW),drift=upper(CSpeed),wave=upper(BSpeed),kappa0=k0.hull(),k3=k3,
                secondDensity=upper(zd),curvatureTraceLower=(Ball(Qlo)/q0).hull()[0],wmin=wmin.hull()[0],
                wmax=upper(w+wdelta),Wmax=upper(Wmax+dW),potentialNumerator=upper(tot(2,0)))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('turns',type=Path);p.add_argument('means',type=Path);p.add_argument('metric',type=Path)
    p.add_argument('--radius',type=float,default=.0004);p.add_argument('--strip',type=float,default=.008)
    z=p.parse_args();Z=Scalar(z.directory/'meta.json',z.directory/'jets.bin')
    turns=json.loads(z.turns.read_text());means=json.loads(z.means.read_text())['result']['bounds']
    data=dict(metric=json.loads(z.metric.read_text()),southJoin=turns['southJoinQ160'])
    print(json.dumps([input_field(Z,turns['roots'][i],means[i],data,i,z.radius,z.strip) for i in range(2)],indent=2))
