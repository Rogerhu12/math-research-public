"""The R607 compact-control row on eight recovered P6 material fields, in the original Gauss orientation."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from r623_negative_material_loads import original_shapes,MASS
from r623_two_material_responses import NAMES
from r623_wave_parameter_actions import (original,coefficients,physical_differences,local_coord,power,
                                         digest,only,gauss,FC,LO,HI,U,TINY)


def observe(model,profile,tape,fields,out):
    B,_=original(model)
    geo_path=only(tape,'negative-gauss-time-budgets.npz')
    if digest(geo_path)!=FC:raise ValueError('incorrect original R607 geometry')
    with np.load(geo_path,allow_pickle=False) as g:
        geo={k:g[k] for k in ('left','right','terms')}
    cf=only(profile,'control-clock.npz');shell=np.load(cf,allow_pickle=False)
    all_edges=shell['edges'];ix=shell['shell']
    left,right=all_edges[ix],all_edges[ix+1]
    d,dt,ed,edt=[shell[k] for k in ('d','dt','ed','edt')]
    if left[0]!=LO or right[-1]!=HI or not np.array_equal(left[1:],right[:-1]):
        raise ValueError('incomplete compact-control support')
    report=json.loads(only(fields,'part.json').read_text())
    if report['names']!=NAMES or report['side']!='north':raise ValueError('unexpected field recovery')
    def field(k):
        p=only(fields,k)
        if digest(p)!=report['files'][k]:raise ValueError('changed '+k)
        return np.load(p,allow_pickle=False,mmap_mode='r')
    nodes=field('nodes.npy');values=field('values.npy');inner=field('interiors.npy')
    # The original north file carries its local physical clock.
    lo,hi=report['first'],report['end']
    if len(nodes)!=hi-lo+1 or nodes[0]>=LO or nodes[-1]<=HI:raise ValueError('remaining compact support missing')
    if (inner.shape!=(hi-lo,5,355,8) or values.shape!=(hi-lo+1,355,8)
        or np.any(np.diff(nodes)<=0)):raise ValueError('incomplete P6 response')
    E=np.unique(np.r_[left,right[-1],nodes[(nodes>LO)&(nodes<HI)]])
    center=np.zeros(8);fees=np.zeros((4,3,8));abs_center=np.zeros(8)
    x,w=gauss(8);nf=3*np.arange(355);gamma=1/np.cosh(2*.0054*np.arange(355))
    mu=np.sqrt(MASS)[:,None];wphi=2/np.arange(3,12,2)
    previous_b=previous_e=-1;count=0
    for a,b in zip(E[:-1],E[1:]):
        l,r=Fraction(a),Fraction(b);span=float(r-l)
        s=np.searchsorted(left,a,'right')-1
        i=np.searchsorted(nodes,a,'right')-1
        k=np.searchsorted(B.starts,a,'right')-1
        gi=np.searchsorted(geo['left'],a,'right')-1
        c=B.rows[k][0]
        if not (left[s]<=a<b<=min(right[s],nodes[i+1],c[1],geo['right'][gi]) and
                max(nodes[i],c[0],geo['left'][gi])<=a):raise ValueError('mixed original clock')
        if previous_b!=k:
            shape=coefficients(B,k)[1];nm=np.linalg.norm(np.sum(abs(shape),axis=0),axis=1);previous_b=k
        if previous_e!=i:
            h=float(Fraction(nodes[i+1])-Fraction(nodes[i]))
            v=np.concatenate((values[i:i+1],values[i+1:i+2],inner[i]),axis=0)*mu[None,:,:]
            vmax=np.maximum(abs(v[0]),abs(v[1]))+np.einsum('a,ajc->jc',wphi,abs(v[2:]))
            dmax=(abs(v[0])+abs(v[1])+2*abs(v[2:]).sum(axis=0))/h
            env=np.stack((dmax,nf[:,None]*vmax,vmax))*U+TINY;previous_e=i
        z=local_coord(Fraction(c[0]),Fraction(c[1]),l,r,x)
        mat=np.einsum('qt,tsj->sqj',power(z,4),shape,optimize=True)
        zn=local_coord(Fraction(nodes[i]),Fraction(nodes[i+1]),l,r,x)
        ph,df=original_shapes(zn,h)
        hh=np.einsum('qa,ajc->qjc',ph,v,optimize=True);ht=np.einsum('qa,ajc->qjc',df,v,optimize=True)
        obs=np.stack((ht,hh*nf[None,:,None],hh))
        sq=np.einsum('q,sqjc,sqjc->sjc',w,obs,obs,optimize=True)
        def norm(weight):
            return (np.sqrt(np.einsum('sjc,j->sc',sq,weight))+
                    4e-10*np.sqrt(np.einsum('sjc,j->sc',env*env,weight)))*U+TINY
        local=norm(np.ones(355));strip=norm(gamma)
        y=local_coord(Fraction(left[s]),Fraction(right[s]),l,r,x)
        dd=power(y,6)@d[:,s];pd=power(y,5)@dt[:,s]
        vup=U*(sum(abs(d[:,s]))+ed[s])+TINY
        tup=U*(sum(abs(dt[:,s]))+edt[s])+TINY
        rr=pd[None,:,None]*mat[:3]+dd[None,:,None]*mat[3:]
        center+=span*np.einsum('q,sqj,sqjc->c',w,rr,obs,optimize=True)
        abs_center+=span*np.einsum('q,sqj,sqjc->c',w,abs(rr),abs(obs),optimize=True)
        # All model uncertainty is in coefficient/norm units before it is paired.
        e4,e5,e6=c[6:9]
        er=edt[s]*nm[:3]+ed[s]*nm[3:]
        er+=tup*np.array([e4+2.44*c[2],2.44*c[3],e6])
        er+=vup*np.array([.86*c[3],.86*c[4],e5+2.44*c[5]])
        fees[0]+=span*er[:,None]*local
        D,S,G,V,d4,d5,d6,n0,n1=physical_differences(geo,gi,True)
        ferr=np.array([(d4+2.44*D)*tup+.86*S*vup,2.44*S*tup+.86*G*vup,
                       (d6+n1)*tup+(d5+n0+2.44*V)*vup])
        fees[1]+=span*ferr[:,None]*strip
        fees[2]+=span*5e-10*(tup*nm[:3]+vup*nm[3:])[:,None]*np.linalg.norm(env,axis=1)
        count+=1
    fees[3,2]=6e-10*abs_center+TINY
    if not np.isfinite(fees).all() or not np.isfinite(center).all():raise ValueError('invalid measured action')
    error=U*fees.sum(axis=(0,1))+TINY
    out.mkdir(parents=True,exist_ok=True);report=dict(names=NAMES,center=center.tolist(),radius=error.tolist(),
          feeGroups=fees.tolist(),slotOrder=['radial','angular','value'],cells=count,originalField=report['files'],
          controlClock=digest(cf),physicalGauss=FC,
          normalization='Original positive Gauss weak column. All 17 supporting elements. No independent outer or gauge forcing.')
    p=out/'original-compact-control-on-eight.json';p.write_text(json.dumps(report,sort_keys=True)+'\n')
    print('EIGHT_TRUE_COMPACT_CONTROL_ACTIONS',json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('model','profile','tape','fields','out'):p.add_argument(name,type=Path)
    observe(**vars(p.parse_args()))
