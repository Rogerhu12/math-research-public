"""Decompose the published mode-355 cap certificate without solving another trial."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss,legvander

from r607_south_physical_dtn import CollarBank,digest
from r607_south_conormal_witness import (antiderivative,bounds,coordinate,correction,
    even_fourier_tables,polynomial_radii)
from r607_south_angular_pressure import evaluate
from r607_north_conormal import NorthBank,north_bounds,north_correction


HASHES={
 'south':('8b892c00a9c1d9e84870433b017eb93d7f2f61fbe4cedf3fbc758e3b32a21fa4',
          'b847d1696daa128e5336f78f0c9d083d629773d1baee61d9bf9445db5be040b7'),
 'north':('9d612a24170f229be8cfedf2c07f3968536b84f0562939ee120a957e3a9493e9',
          '7efb24ad2c478dd5340c64128bd85887c976e1ea1c2a80ba03a82d60576e50dd')}
NAMES=('published','removeValue','onlyValue','referenceIn','referenceOut','referenceAll',
       'onlyRadial','onlyAngular','onlyRadialTheta','onlyAngularTheta','geometry','padOnly',
       'expanded283to427Exterior','scoresOutsideFirst5','scoresOutsideFirst15')


def run(root,trial,certificate,end,out):
    if (digest(trial),digest(certificate))!=HASHES[end]:
        raise ValueError('unexpected physical data')
    north=end=='north'
    with np.load(trial,allow_pickle=False) as f:
        nodes,local,modes=f['nodes'],f['local'],f['modes']
        assert f['launches'][8]==355 and np.array_equal(modes,np.arange(319,392))
        fields=f['trial'][:,:,:,8:9]
        manifest=json.loads(str(f['bank']))
    with np.load(certificate,allow_pickle=False) as p:
        prices,slabs,cuts=p['prices'][:,:,8],p['slabs'],p['cuts']
        saved=p['allResidual'][:,8]
        pressure,knots=p['trialPressure355'][:,:,:,None],p['knots']
        kink=np.linalg.norm(p['pressure'][:,8])*(1.+1e-10)+1e-105
        assert np.array_equal(nodes,p['nodes'])
    bank=(NorthBank if north else CollarBank)(root,nodes[0],nodes[-1])
    assert bank.files==manifest and len(manifest)==24
    x,w=leggauss(9)
    basis=legvander(x,7).T*(w/2)*(2*np.arange(8)+1)[:,None]
    prim=antiderivative(x,7)
    freq=3*np.arange(1100); mass=np.where(freq==0,1.,2.)
    sq=np.zeros((len(NAMES),len(cuts)));linear=np.zeros_like(sq)
    rawparts=[];last=-1;pm=0.
    dmin,lf,mu,pad=(.0185,3.043,.00277,3.5e-12) if north else (.0215,1.276,.00275,4e-13)
    masks=[(freq>=3*319)&(freq<=3*391),(freq<3*319)|(freq>3*391),
           np.ones(len(freq),bool),(freq<3*283)|(freq>3*427),
           abs(freq-3*355)>15,abs(freq-3*355)>45]
    for line,([left,right],original) in enumerate(zip(slabs[:,:2],prices)):
        i=np.searchsorted(nodes,left,side='right')-1
        if last!=i:
            hc=polynomial_radii(fields[i],local,nodes[i+1]-nodes[i])[0]
            pc=polynomial_radii(pressure[i],knots,nodes[i+1]-nodes[i])[0]
            last=i
        mid=(left+right)/2
        row=bank.starts.searchsorted(mid,side='right')-1
        head=bank.rows[row][0];lo,hi=head[:2];cc=bank.coeff(row)
        assert lo<=left and right<=hi
        xx=(coordinate(left,right,*nodes[i:i+2],x)+1)/2
        h,ht=evaluate(hc,xx,nodes[i+1]-nodes[i])
        h=h[:,:,0]/np.sqrt(2.);ht=ht[:,:,0]/np.sqrt(2.)
        pp,pt=evaluate(pc,xx,nodes[i+1]-nodes[i]);pp=pp[:,:,0];pt=pt[:,:,0]
        tau=coordinate(left,right,lo,hi,x)
        powers=np.stack((np.ones_like(tau),tau,tau**2,tau**3),axis=1)
        radial=np.zeros_like(pp);source=np.zeros_like(pp)
        indices=np.arange(len(freq))
        for power in range(4):
            d,st,sr,g,v=even_fourier_tables(cc[:,power],indices,modes)
            radial+=powers[:,power,None]*(ht@d.T+h@st.T)
            source+=powers[:,power,None]*(h@v.T+(ht@sr.T+h@g.T)*freq)
        htime=right-left;sp=basis@source[:,0]
        pp[:,0]=pm+htime/2*(prim@sp);pm+=htime*sp[0]
        rp=radial-pp;rs=pt-source;rs[:,0]=0.
        delta,dd=(north_correction if north else correction)(head[2:6])
        cb=north_bounds if north else bounds
        d0,ca,ell,dmax,dc=cb(cc,head,coordinate(left,right,lo,hi,-1.)-2e-14,
          coordinate(left,right,lo,hi,1.)+2e-14,delta,dd,(nodes[-1],left,right))
        r2=htime/2*(w@(rp*rp))*mass
        s2=htime/2*(w@(rs*rs))*mass
        pieces=[]
        for mask in masks:
            use=mask&(freq>0)
            pieces.append(np.array([np.sqrt(np.sum(r2[mask])),
                np.sqrt(np.sum(s2[use]/freq[use]**2)),np.sqrt(np.sum(r2[mask]*freq[mask]**2)),
                np.sqrt(np.sum(s2[mask])),0.]))
        value=np.zeros(5);value[4]=original[4]
        vectors=[original,original-value,value,*pieces[:3],
                 *(original*(np.arange(5)==k) for k in range(4)),
                 np.maximum(0,original-pieces[2]),np.zeros(5),*pieces[3:]]
        rawparts.append(np.array(vectors))
        far=right<=nodes[-1]-cuts
        for j,(p,q,dp,dq,v) in enumerate(vectors):
            sq[j]+=p*p/d0*(1+1e-10)
            if np.any(far):
                assert ell>0
                sq[j,far]+=((q+ca*p)**2/ell+(v+lf*p)**2/(mu*d0))*(1+1e-10)
            linear[j,~far]+=np.sqrt((nodes[-1]-left+pad)/dmin)*np.sqrt(htime)*(1+1e-12)*(dq+ca*dp+dc*p+v+lf*p)*(1+1e-10)
    flow=np.full(len(cuts),1.06)
    if north:
        for j,cut in enumerate(cuts):
            early=nodes[-1]-cut-pad-1e-12
            integ=np.sum(np.maximum(0.,slabs[:,1]-np.maximum(slabs[:,0],early))*slabs[:,3])
            flow[j]=np.exp(((integ+pad*2e4)*(1+1e-9)+1e-10)/2+lf*(cut+pad))*(1+1e-8)
    ep=2.37 if north else 5.46; cp=5.97 if north else 5.12
    p=ep*1065+kink
    tv=2e4*p+40*1065**2+1e6*1065+cp*(freq[-1]*kink+1e5*1065+ep*1065**2)
    for j in (0,1,11):
        sq[j]+=pad*p*p/dmin
        linear[j]+=pad*np.sqrt(pad/dmin)*(tv+300+lf*p)
    score=(np.sqrt(sq)+linear*flow)*(1+1e-8)
    if np.max(abs(score[0]-saved))>1e-7:
        raise ValueError(('published reconstruction mismatch',score[0],saved))
    best=int(np.argmin(saved))
    result=dict(terminal=end,scope='allocation of the published upper certificate; floating subchannel diagnostics',
        hashes=HASHES[end],thresholds=cuts.tolist(),optimum=int(best),
        atPublishedThreshold=dict(zip(NAMES,score[:,best].tolist())),
        separateOptima=dict(zip(NAMES,np.min(score,axis=1).tolist())),
        original=saved.tolist(),maxReconstructionDifference=float(np.max(abs(score[0]-saved))))
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/f'{end}-355-residual-breakdown.npz',slabs=slabs,order=NAMES,
                        prices=rawparts,scores=score,thresholds=cuts)
    (out/f'{end}-355-residual-breakdown.json').write_text(json.dumps(result,sort_keys=True))
    print('ACTUAL355_RESIDUAL_BUDGET',json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('bank','trial','certificate','output'):
        p.add_argument(k,type=Path)
    p.add_argument('--end',choices=tuple(HASHES),required=True)
    a=p.parse_args();run(a.bank,a.trial,a.certificate,a.end,a.output)
