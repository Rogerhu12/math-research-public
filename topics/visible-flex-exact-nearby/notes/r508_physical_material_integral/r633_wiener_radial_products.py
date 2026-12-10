"""Recover the full and original-subtracted scalar representatives on seven measured elements."""
import argparse
import gzip
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

from r607_south_physical_dtn import CollarBank
from r633_full_critical_source import GEOMETRY, lebesgue, verified
from r633_original_material_moment_data import LD, UP, SM, REAL_JET, FREQ, one, measurement, radial_weights
from r633_material_radial_source_observations import TARGETS
from r633_positive_kernel_radial_moments import GRID, kernels, value
from r633_radial_primitive_bernstein import verify

from functools import lru_cache
from material_terminal_complete_element_observations import SAMPLES
from r633_positive_kernel_radial_moments import mul,scale,integral
from r633_original_material_moment_data import TO_UNIFORM

@lru_cache(maxsize=1)
def pulse_weights():
    lag=[]
    for j,t in enumerate(SAMPLES):
        q=[Q(1)]
        for k,v in enumerate(SAMPLES):
            if k!=j:
                q=scale(mul(q,[-v,Q(1)]),1/(t-v))
        lag.append([Q(k)*q[k] for k in range(1,len(q))])
    rows=[]
    for _,_,dist in kernels():
        q=[Q(k*(k-1),2)*dist[k] for k in range(2,len(dist))]
        if integral(q)!=1:raise ValueError('P5 primitive normalization')
        rows.append([abs(integral(mul(q,x))) for x in lag])
    return np.asarray([[float(a) for a in r] for r in rows],dtype=LD)*UP+SM

def supplemental_data(root,i,nodes,g):
    with np.load(one(root/'16226792050','actual-seven-shape-trial.npz')) as f:
        if not np.array_equal(f['nodes'][i:i+2],nodes):raise ValueError('different physical calibration nodes')
        row=f['l2'][i].astype(LD)*UP
        table=np.minimum(f['sup'][i,:,0,:].astype(LD)*UP,np.min(row*TO_UNIFORM[None,:,None],axis=1)*UP)
    p=pulse_weights()
    pulse=[(p@q)*UP/LD('1.349704e-8')+SM for q in (row[:,0],table)]
    bank=CollarBank(root/'16212781065',float(nodes[0]),float(nodes[1]))
    changes=np.asarray([g['dA'],g['dE'],g['dD']],dtype=LD)
    metrics=[]
    for j,(header,*_) in enumerate(bank.rows):
        cc=bank.coeff(j)[:3,:,:709].astype(LD)
        zero=cc[:,0,0]
        err=(np.asarray(header[2:5],dtype=LD)+changes)*UP+SM
        def size(q):
            return (np.sum(abs(q[:,:,0]),axis=1)+2*np.sum(abs(q[:,:,1:]),axis=(1,2)))*UP+SM
        total=size(cc)
        nonconstant=-zero[0]/UP-np.sum(abs(cc[0,1:,0]))*UP-2*UP*np.sum(abs(cc[0,:,1:]))-REAL_JET[0]*err[0]-SM
        if nonconstant<=0:raise ValueError('incomplete Wiener inverse for an original radial coefficient')
        multiplier=(total+REAL_JET[0]*err)*UP/nonconstant
        ratio=(zero[1:]/zero[0]).astype(float).astype(LD)
        # The mixed symbol has odd parity. Only compare two even multipliers by subtraction.
        ratio[0]=0
        diff=cc[1:]-ratio[:,None,None]*cc[0]
        rounded=LD('3e-16')*(total[1:]+abs(ratio)*total[0])+SM
        leftover=(size(diff)+rounded+err[1:]+abs(ratio)*err[0])*UP+SM
        metrics.append((multiplier,abs(ratio)*UP+SM,leftover))
    data=tuple(np.max([r[j] for r in metrics],axis=0)*UP+SM for j in range(3))
    return pulse,data

TR=np.sqrt(np.array([1+2*sum((LD(3)*j)**(2*d-1) for j in range(1,355)) for d in range(3)]))*UP
BASE=LD("4.395e-17"); PULSE=LD("1.237e-5")


def bank_prices(root, nodes, g):
    bank=CollarBank(root/'16212781065',float(nodes[0]),float(nodes[1]))
    amin=LD(g['amin'])/UP
    amax,emax,dmax=[LD(g[k])*UP for k in ('Amax','E','D0')]
    change=np.array([g[k] for k in ('dA','dE','dD')],dtype=LD)
    lower=[]; upper=[]; spills=[]; deltas=[]
    for j,(header,*_) in enumerate(bank.rows):
        c=bank.coeff(j)[:3].astype(LD)
        if np.any(c[:,:,709:]!=0):raise ValueError('original coefficient support changed')
        c=c[:,:,:709]
        err=(change+np.asarray(header[2:5],dtype=LD))*UP+SM
        mean=c[:,0,0]
        rem=(np.sum(abs(c[:,1:,0]),axis=1)+2*np.sum(abs(c[:,:,1:]),axis=(1,2)))*UP+err
        if mean[0]>=0:raise ValueError('unregistered sign of the radial reference coefficient')
        lower.append(-mean[0]/UP-rem[0]*UP)
        upper.append((abs(mean)+rem)*UP+SM)
        a=np.sum(abs(c[0]),axis=0,dtype=LD)
        tail=np.r_[np.cumsum(a[::-1],dtype=LD)[::-1],LD(0)]
        spill=np.array([tail[355-k]+(tail[355+k] if 355+k<len(tail) else 0) for k in range(355)])
        spills.append(np.sqrt(spill[0]**2+2*np.sum(spill[1:]**2,dtype=LD))*UP+SM)
        deltas.append(err[0])
    amin=max(amin,min(lower)/UP)
    a,e,d=np.minimum([amax,emax,dmax],np.max(upper,axis=0))
    delta=max(deltas);inv=REAL_JET[0]/amin
    if amin>delta:
        inv=min(inv,(LD(float(lebesgue()))*UP+(max(spills)+REAL_JET[0]*delta)/amin)/(amin-delta))
    return amin,a,e,d,inv*UP


def polynomial_data():
    p=kernels();moments=np.asarray([[float(x) for x in m] for m,_,_ in p],dtype=LD)*UP+SM
    norm=np.asarray([float(v) for _,v,_ in p],dtype=LD)*UP
    distances=np.asarray([[float(value(d,Q(k,GRID))) for k in range(GRID+1)] for _,_,d in p],dtype=LD)
    return moments,norm,np.maximum(distances[:,:-1],distances[:,1:])*UP+SM


def price(m,row,old,change,high,bank,shape,full):
    g=row['G']; b=row['B']; h=LD(m['nodes'][1])-LD(m['nodes'][0])
    if g['shell'] or h<=0:raise ValueError('unregistered shell or material cell')
    amin,A,E,D,inv=bank;w,iw,u,K,J=[LD(g[k])*UP for k in ('w','iw','u','K','J')]
    W=LD(g['W'])/UP; peak=LD(row['F'][1])*UP; area=LD(row['F'][0])*UP
    # Both branches may use the triangle bound on original plus change.
    eta=LD("6.844603e-14");kappa=LD("1.209014e-14")
    xi=LD("1.879753e-8") if full else LD("1.729374e-8")
    calibration=(BASE if full else 0)+xi*PULSE
    extra=(BASE if full else 0)+max(LD(0),xi-LD("1.729374e-8"))*PULSE
    gp=eta*LD("24.2")*int(g['active']);gpp=eta*2502*w*w*int(g['active']);gam=eta*LD(g['g'])*UP
    X=LD(b['X'])*UP+LD(".010301");M=LD(b['M'])*UP+LD(".00001801");C=LD(b['C'])*UP+LD(".00001001")
    jl=J*(2*K+3*peak/W);xc=int(g['chi'])*J*peak/LD(".242")
    ft=gpp/np.sqrt(W)+gp*J*w*(LD("1.54")*X+LD(".72")*M)
    metric=gp*J*w*(LD("1.54")*C+LD(".72")*M)+2*gam*w*w*J*(X+C+2*K*LD("2.23"))
    rel=gam*(1+6*LD("2.23")/W)+int(g['chi'])*(2*gam*(1+1/LD(".242"))+gp*iw*LD("1.54")/LD(".242"))
    metric+=w*w*J*rel*peak+kappa*min(66,2*(LD(b['w'])*UP)**2*LD(b['J'])*UP)
    reg=w*w*(A*high[3]+2*E*high[4]+D*high[5]+jl*(LD("1.54")*high[1]+LD(".72")*high[2]+high[0]))
    pure=ft+metric+w*w*1062*xc*iw*high[2]
    # F_A enters both operators; only the direct original Gauss right-hand side disappears for the change.
    wf=w*w*J if full else LD(0)
    cf=w*w*iw**2*wf/amin*UP
    c0=(w*w*(D*iw**2*u+jl*LD("1.54")*iw)/amin+u)*UP
    c1=2*w*w*E*iw**2/amin*UP
    previous=change+old if full else change
    x=(w*w*previous[3]+u*w*previous[1]+cf*peak)*UP+SM
    mom,norm,ds=shape
    def average(name,loss):
        obs=np.asarray(m[name],dtype=LD)*UP
        return ((obs[0]+2*mom[:,1:]@obs[1:])/h+norm[:,None]*np.sqrt(1/h)*calibration*loss)*UP+SM
    def actual_average(name,loss,cs):
        obs=np.asarray(m[name],dtype=LD)*UP
        free=((BASE if full else 0)*norm[:,None]*loss/np.sqrt(h))*UP+SM
        paid=(obs[0]+2*mom[:,1:]@obs[1:])/h+free+xi*cs/h
        return np.minimum(average(name,loss),paid*UP+SM)
    ar=actual_average('momentL2',FREQ,m['pulse'][0]); ai=actual_average('momentUniform',REAL_JET,m['pulse'][1])
    B=h*ds
    fmass=np.minimum(area,B*peak)
    zforce=cf*min(LD(".00766")*h*h*peak,LD(".028")*h*area)
    v_orig=np.asarray(m['angularValue'],dtype=LD)*UP+2*FREQ*extra
    vi_orig=np.asarray(m['angularUniform'],dtype=LD)*UP+2*TR*extra
    # Projection of the arbitrary original comparison: retain its height and add its missing
    # zero-end primitive. For the true calibrated P6 trial the second term is merely slack.
    p6=np.asarray(m['p6'],dtype=LD)*UP+(2+np.sqrt(h*LD(".028")))*FREQ*extra
    p6i=np.asarray(m['p6Sup'],dtype=LD)*UP+(2*TR+np.sqrt(h*LD(".028"))*REAL_JET)*extra
    for iteration in range(96):
        z=(LD(".00766")*h*h*x+zforce)*UP+SM
        v=np.minimum(v_orig,p6+FREQ*z)*UP+SM;vi=np.minimum(vi_orig,p6i+REAL_JET*z)*UP+SM
        slopes=[];sup=[]
        for d in range(3):
            slopes.append(np.max(np.min(ar[:,None,d]+FREQ[d]*(B*x+cf*fmass),axis=0))*UP+SM)
            sup.append(np.max(np.min(ai[:,None,d]+REAL_JET[d]*B*x+cf*min(REAL_JET[d],FREQ[d]*inv*amin)*fmass,axis=0))*UP+SM)
        dt=np.array(slopes);di=np.minimum(sup,REAL_JET[0]*dt)*UP+SM
        common=jl*(LD(".72")*iw*v[1]+v[0])+iw**2*(pure+1062*xc*v[1])
        x0=w*w*(2*E*iw**2*u*v[1]+D*iw**2*v[2]+common+iw**2*reg)/amin
        y=(x0+c0*dt[0]+c1*dt[1])*UP+SM
        if y>=x:break
        x=y
    st=iw**2*(dt[1]+u*v[1]);tt=iw**2*(v[2]+u*dt[0])
    si=iw**2*(di[1]+u*vi[1]);ti=iw**2*(vi[2]+u*di[0])
    pot=jl*(LD("1.54")*iw*dt[0]+LD(".72")*iw*v[1]+v[0])
    poi=jl*(LD("1.54")*iw*di[0]+LD(".72")*iw*vi[1]+vi[0])
    mul,ratio,diff=m['multipliers']
    cross=2*min(E*min(REAL_JET[0]*st/amin,inv*si),
                ratio[0]*min(si,REAL_JET[0]*st)+diff[0]*min(REAL_JET[0]*st/amin,inv*si))
    ang=min(D*min(REAL_JET[0]*tt/amin,inv*ti),
            ratio[1]*min(ti,REAL_JET[0]*tt)+diff[1]*min(REAL_JET[0]*tt/amin,inv*ti))
    ss=cross+ang
    ss+=min(REAL_JET[0]*pot/amin,inv*poi)
    high_lower=jl*(LD("1.54")*high[1]+LD(".72")*high[2]+high[0])
    high_ss=min(inv*iw**2*reg,iw**2*w*w*(mul[0]*high[3]+2*mul[1]*high[4]+mul[2]*high[5]+inv*high_lower))
    ss+=REAL_JET[0]/amin*iw**2*(pure+1062*xc*v[1])+high_ss+inv*iw**2*wf*peak
    low=np.asarray([vi[0],iw*di[0],iw*vi[1],ss,min(si,REAL_JET[0]*st),
                    min(ti,REAL_JET[0]*tt),iw**2*di[0],iw**2*vi[1]])*UP+SM
    return (np.minimum(low,previous)+high+(0 if full else old))*UP+SM,dict(iterations=iteration+1,
            regularRadialHessian=float(x*UP+SM),remainingHeight=float(z*UP+SM))


