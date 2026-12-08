"""Evaluate the two complete pressure witnesses using the supported R614 potential difference."""
import argparse
import json
from pathlib import Path

import numpy as np
from r607_south_physical_dtn import CollarBank,digest
from r607_south_conormal_witness import bounds,coordinate,correction,polynomial_radii
from r607_north_conormal import NorthBank,north_bounds,north_correction
from r623_wide_physical_pressure import Padded

SPECS={
 'south':('55af2e3ec22cac68466d490499d84b08d91aa8bce391bc6392e104340f5d5542',
          '50ed031bb6b8da849c90f1f9675ff847a28e0bf8ad2eb1e7cf3ee2b3dcdbb061',.00749,4.16e-7,400.,5.737702e-15,.00751),
 'north':('a654ad3676d1959b9a854cfa47a22159d1f5bef00935e3c6b8653c443618ee02',
          '9d612a24170f229be8cfedf2c07f3968536b84f0562939ee120a957e3a9493e9',.001026,1.24e-7,240.,1.873184e-13,.001028),
}


def run(root,pressure,trial,side,destination):
    ps,ts,old,regular,C,mass,peak=SPECS[side]
    if digest(pressure)!=ps or digest(trial)!=ts:
        raise ValueError('the column does not match its saved full pressure')
    with np.load(trial) as f:
        nodes,local,fields,modes=f['nodes'],f['local'],f['trial'],f['modes']
        if side=='north':
            fields=fields[:,:,:,8:9]
        pinned=json.loads(str(f['bank']))
    with np.load(pressure) as f:
        assert str(f['trialSHA'])==ts and int(f['mode'])==355
        parts,rates,widths=f['slabs'],f['prices'],f['thresholds']
        oldR,trace,pold=f['allResidual'],f['freeTrace'],f['pressure']
    # Outward Bernstein coefficients reconstructed from the original P4 nodal values.
    # degree d power s^j has Bernstein coefficients choose(i,j)/choose(d,j).
    from math import comb
    d=len(local)-1
    mat=np.array([[comb(i,j)/comb(d,j) if j<=i else 0 for j in range(d+1)] for i in range(d+1)])
    hsup=1.
    for a,b,v in zip(nodes,nodes[1:],fields):
        coeff,rad,_=polynomial_radii(v,local,b-a)
        bc=(mat@coeff[:,:,0])
        er=rad[:,0]+1e-12*np.sum(abs(coeff[:,:,0]),axis=0)
        hsup=max(hsup,float(np.max(np.linalg.norm(np.abs(bc)+er[None,:],axis=1)))*(1+1e-10))
    north=side=='north'
    top=nodes[-1]
    pad,floor,mu,lf,port=(3.5e-12,.0185,.00277,3.043,11.866690) if north else (4e-13,.0215,.00275,1.276,20.98694)
    cb,deltafn=(north_bounds,north_correction) if north else (bounds,correction)
    bank=Padded((NorthBank if north else CollarBank)(root,nodes[0],top+pad+3e-15),modes)
    if bank.files!=pinned:raise ValueError('original signed model is incomplete')
    # Separate costs, including a reproduction of the old per-threshold calculation.
    cases=['published','supported','dropValue','pOnly','qOnly','regularValueOnly','padOnly']
    en=np.zeros((len(cases),len(widths)))
    zero=en.copy();free=zero.copy()
    for (l,r,dm,dc),rate in zip(parts,rates):
        j=bank.starts.searchsorted(l,side='right')-1
        hd=bank.rows[j][0]; a,b=hd[:2]
        if not a<=l<r<=b:raise ValueError('misaligned local price')
        delta,dd=deltafn(hd[2:6])
        d0,ca,ell,_,_=cb(bank.coeff(j),hd,coordinate(l,r,a,b,-1.)-2e-14,
                         coordinate(l,r,a,b,1.)+2e-14,delta,dd,(top,l,r))
        # Preserve the independent 11*model radius and both angular tails.
        # delta[3] is the recorded (compression+old geometric) upper price.
        # Subtract only the exact geometric input, with excess to cover floating evaluation.
        factor=(max(0.,float(delta[3])-old*(1-1e-12))+regular)*(1+2e-10)/delta[3]
        vals=rate.copy();vals[-1]*=factor*(1+2e-12)
        choices=[rate,vals,np.r_[rate[:4],0.],rate*[1,0,1,0,0],rate*[0,1,0,1,0],
                 vals*[0,0,0,0,1],np.zeros(5)]
        far=r<=top-widths
        for ii,(dp,dq,dpt,dqt,vv) in enumerate(choices):
            en[ii]+=dp**2/d0*(1+1e-10)
            if np.any(far):
                if ell<=0:raise ValueError('angular lower bound')
                en[ii,far]+=((dq+ca*dp)**2/ell+(vv+lf*dp)**2/(mu*d0))*(1+1e-10)
            rr=(dqt+ca*dpt+dc*dp+vv+lf*dp)*(1+1e-10)
            rt=np.sqrt(r-l)*(1+1e-12)
            zero[ii,~far]+=np.sqrt((top-l+pad)/floor)*rt*rr
            free[ii,~far]+=rt*rr
    # Certified terminal pad upper bounds copied from the two complete receipts.
    dp,dpt=(93.356035,99396.761) if north else (382.892323,407568.761)
    tv=2e4*dp+40*1065**2+1e6*1065+(5.97 if north else 5.12)*dpt
    for i,name in enumerate(cases):
        if name in ('published','supported','dropValue','padOnly'):
            en[i]+=pad*dp**2/floor
            zero[i]+=pad*np.sqrt(pad/floor)*(tv+300+lf*dp)
            free[i]+=pad*(tv+300+lf*dp)
    flow=np.full_like(widths,1.06)
    if north:
        for i,w in enumerate(widths):
            left=top-w-pad-1e-12
            integ=(sum(max(0.,r-max(l,left))*dc for l,r,dm,dc in parts)+pad*2e4)*(1+1e-9)+1e-10
            flow[i]=np.exp(integ/2+lf*(w+pad))*(1+1e-8)
    prices=(np.sqrt(en)+flow*zero)*(1+1.1e-8)+1e-100
    # The R614 smooth/actual F difference is C*dHss and carries only the supported
    # narrow joins in this collar. The original polar cut correction has disjoint support.
    extra=hsup*np.sqrt(peak*C*mass/(mu*floor))*(1+1e-8)
    rr=np.minimum(oldR,prices[1]+extra)
    # The old free trace budget remains valid since the supported excess is paid in energy.
    whole=np.min(port*rr+trace)*(1+1.1e-8)+1e-100
    err=float(np.max(abs(prices[0]-oldR)))
    if err>2e-7:raise ValueError(('old data were not reproduced',err))
    k=int(np.argmin(rr))
    result=dict(side=side,pressureSHA=ps,trialSHA=ts,panels=len(parts),heightUpper=hsup,
        extraSupportedEnergy=extra,allResidual=rr.tolist(),whole=float(whole),freeTrace=trace.tolist(),
        optimum=k,oldReproductionDifference=err,cutTerms={name:float(v[k]) for name,v in zip(cases,prices)},
        energyAtCut=float(np.sqrt(en[1,k])),remainingNearAtCut=float(flow[k]*zero[1,k]))
    destination.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('SUPPORTED_CAP_POTENTIAL',json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('side',choices=SPECS)
    for name in ('root','pressure','trial','destination'):p.add_argument(name,type=Path)
    a=p.parse_args();run(a.root,a.pressure,a.trial,a.side,a.destination)
