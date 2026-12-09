"""Test two complete physical source rows on exact dyadic directions in the measured material plane."""
import argparse
import json
import math
from pathlib import Path

import numpy as np

from r623_material_probe_scalar_sources import SOURCE, POT, VOLUME, read, sha
from r623_two_material_responses import NAMES, PRICE, INCIDENT, MESH_SHA
from r623_full_scalar_material_columns import TURN
from r623_negative_material_loads import MASS, original_shapes

# All coefficients are dyadics of absolute value at most two.
DIRECTIONS=np.array([(1.,0.),(0.,1.),(.375,1.),(.5,1.),(.515625,1.),(.625,1.),
                     (.75,1.),(1.,1.),(1.,-.375),(1.,-.625),(1.,-1.),(1.,-1.5)])
UP=1.0000003
SMALL=1.e-100
HZ=3*np.arange(355,dtype=float)
M=np.sqrt(MASS)

def rows(fields):
    info=json.loads((fields/'part.json').read_text())
    if info['names']!=NAMES:raise ValueError('different material probes')
    names=('nodes.npy','values.npy','interiors.npy')
    files=[read(fields,p,info['files'][p]) for p in names]
    return info,*(np.load(p,mmap_mode='r',allow_pickle=False) for p in files)

def mode_bounds(v,h):
    # v: seven shapes,355 cosines,n-variations. References use ordinary cosines.
    z=np.maximum(abs(v[0]),abs(v[1]))+np.einsum('s,sjk->jk',2/np.arange(3,12,2),abs(v[2:]))
    p=(abs(v[1]-v[0])+2*np.sum(abs(v[2:]),axis=0))/h
    return z,p

def energies(v,h):
    # Exact orthogonality including endpoint/bubble correlations in the physical value.
    c=np.zeros_like(v)
    c[0]=(v[0]+v[1])/2;c[1]=(v[1]-v[0])/2
    av=np.maximum(abs(v[0]),abs(v[1]))+np.sum(abs(v[2:]),axis=0)
    for j in range(2,7):
        y=v[j]/(2*j-1)
        c[j]+=y;c[j-2]-=y
    d=np.zeros_like(v[:6]);d[0]=v[1]-v[0];d[1:]=2*v[2:]
    c=abs(c)+4.e-15*av[None]+SMALL
    d=abs(d)+4.e-15*av[None]+SMALL
    wt=MASS[:,None];den=(1+2*np.arange(7))[:,None,None]
    value=np.sum(c*c/den,axis=0)*wt*h
    radial=np.sum(d*d/den[:6],axis=0)*wt/h
    return np.stack([radial.sum(axis=0),(HZ[:,None]**2*value).sum(axis=0),value.sum(axis=0)])*UP+SMALL

def measure(fields,loads,negative,out):
    doc,nod,ends,ins=rows(fields);lo,hi=doc['first'],doc['end'];out.mkdir(parents=True,exist_ok=True)
    nodes=np.load(read(loads,'nodes.npy',MESH_SHA),allow_pickle=False)
    if not np.array_equal(nodes[lo:hi+1],nod):raise ValueError('different material clock')
    body=np.load(read(loads,'two-body.npy',SOURCE),mmap_mode='r',allow_pickle=False)
    with np.load(read(negative,'two-negative-material-loads.npz',VOLUME),allow_pickle=False) as f:
        radius=f['coefficientMomentRadius'];vol=f['physicalCoefficientSquares'];pad=f['rootPadSquares']
        original=f['negativeResidual'];native=f['innerPressures'];port={d+s:f[d+'_'+s] for d in ('sn','ns') for s in ('s','n')}
    faces={int(np.searchsorted(nodes,b[0],'right')-1):j for j,b in enumerate(TURN)}
    n=len(DIRECTIONS);c=np.zeros((2,2,n));fees=np.zeros((2,2,7,n))
    negCenter=np.zeros_like(c);negFees=np.zeros((2,2,4,n))
    difference=np.zeros(n);errH=np.zeros((2,n));totalE=np.zeros((2,3,n));sup=np.zeros((2,n))
    parts=np.zeros((hi-lo,2,2,3,n));capParts=np.zeros((2,2,n))
    for i in range(hi-lo):
        e=i+lo;h=nodes[e+1]-nodes[e]
        raw=np.concatenate((ends[i:i+1],ends[i+1:i+2],ins[i]),axis=0)
        delta=(raw[:,:,:2]-raw[:,:,2:4])@DIRECTIONS.T
        de=6e-15*((abs(raw[:,:,:2])+abs(raw[:,:,2:4]))@abs(DIRECTIONS.T))+SMALL
        dv,dp=mode_bounds(de,h)
        dn=np.sqrt(energies(delta,h).sum(axis=0))+np.sqrt(h*np.sum(MASS[:,None]*(dp*dp+(1+HZ[:,None]**2)*dv*dv),axis=0))*UP
        difference+=dn*dn*UP
        for ori in range(2):
            mat=raw[:,:,2*ori:2*ori+2]
            v=mat@DIRECTIONS.T
            # The actual dyadic linear combination differs from the binary64
            # coefficients by at most the displayed coefficientwise allowance.
            loss=6e-16*(abs(mat)@abs(DIRECTIONS.T))+SMALL
            le,lp=mode_bounds(loss,h)
            errH[ori]+=h*np.sum(MASS[:,None]*(lp*lp+(1+HZ[:,None]**2)*le*le),axis=0)*UP
            E=energies(v,h);totalE[ori]+=E
            vmax,dmax=mode_bounds(v,h);vmax=vmax*M[:,None]*UP+SMALL;dmax=dmax*M[:,None]*UP+SMALL
            if nodes[e]<TURN[1][1] and nodes[e+1]>TURN[0][0]:
                sup[ori]=np.maximum(sup[ori],np.linalg.norm(vmax,axis=0)*UP)
            for j,di in enumerate(('sn','ns')):
                B=body[e,:,:,j]
                c[j,ori]+=np.einsum('sj,sjk->k',B,v)
                fees[j,ori,0]+=radius[e,:,j]@abs(v).sum(axis=1)
                negative=original[e,:,:,j]+native[e,:,:,j]
                magn=abs(original[e,:,:,j])+abs(native[e,:,:,j])
                negCenter[j,ori]+=np.einsum('sj,sjk->k',negative,v)
                negFees[j,ori,0]+=(np.einsum('sj,sjk->k',magn,loss+3e-9*abs(v))+
                                    radius[e,:,j]@(abs(v)+loss).sum(axis=1))*UP+SMALL
                nerr=np.sqrt(h)*np.stack([np.linalg.norm(lp*M[:,None],axis=0),
                                          np.linalg.norm(HZ[:,None]*le*M[:,None],axis=0),
                                          np.linalg.norm(le*M[:,None],axis=0)])*UP+SMALL
                negpiece=np.sqrt(vol[e,:,j,None])*(np.sqrt(E)+nerr)*UP
                negFees[j,ori,1]+=negpiece[0]+negpiece[1];negFees[j,ori,2]+=negpiece[2]
                piece=np.sqrt(vol[e,:,j,None]*E)*UP
                parts[i,j,ori]=piece
                fees[j,ori,1]+=piece[0]+piece[1];fees[j,ori,2]+=piece[2]
                fees[j,ori,6]+=3e-9*np.einsum('sj,sjk->k',abs(B),abs(v))+SMALL
                if e not in faces:continue
                k=faces[e];ll,rr=TURN[k];delta=(rr-ll+5.e-15)*UP;side=('south','north')[k]
                point=ll if k else rr;xx=((point-nodes[e])+(point-nodes[e+1]))/h
                obs=abs(np.einsum('s,sjk->jk',original_shapes([xx],h)[0][0],v))*M[:,None]
                obs+=delta*dmax+1.e-12*vmax+SMALL
                data=port[di+('n' if k else 's')];base=original[e,:2,:,j]
                encoded=np.sum(B[:2]-base,axis=0)/M
                er=1e-12*(1+np.sum((abs(B[:2])+abs(base))/M[None,:]))+SMALL
                pn=np.linalg.norm(encoded)*UP+er
                fees[j,ori,0]+=(4e-13*pn+6e-15*(np.max(abs(B))+np.max(abs(base))+pn))*np.sum(abs(v),axis=(0,1))
                lam=np.sqrt(1+HZ*HZ)
                if bool(k)==(di=='sn'):
                    ze=PRICE[side]*np.linalg.norm(obs*np.sqrt(lam/.501)[:,None],axis=0)
                else:
                    ze=(data[355,0]*INCIDENT[side]*np.linalg.norm(obs*lam[:,None]**(1/3),axis=0)
                       +1e-13*(1+pn)*np.linalg.norm(obs,axis=0))
                fees[j,ori,3]+=ze*UP;capParts[j,ori]+=ze*UP
                fees[j,ori,4]+=delta*(np.linalg.norm(encoded-(1 if k else -1)*data[:355,1])*UP+er)*np.linalg.norm(dmax,axis=0)
                rates=np.stack([np.linalg.norm(dmax,axis=0),np.linalg.norm(HZ[:,None]*vmax,axis=0),np.linalg.norm(vmax,axis=0)])
                extra=np.stack([np.linalg.norm(lp*M[:,None],axis=0),np.linalg.norm(HZ[:,None]*le*M[:,None],axis=0),
                                np.linalg.norm(le*M[:,None],axis=0)])
                negFees[j,ori,3]+=np.sum(np.sqrt(pad[e,:,j,None]*delta)*(rates+extra),axis=0)*UP
                fees[j,ori,5]+=np.sum(np.sqrt(pad[e,:,j,None]*delta)*rates,axis=0)*UP
    dest=out/(doc['side']+'-correlated-material-tests.npz')
    np.savez_compressed(dest,nodes=nodes,first=lo,end=hi,directions=DIRECTIONS,center=c,parts=fees*UP+SMALL,
                        sumEnergy=totalE*UP+SMALL,normalTransposeDifferenceSquared=difference*UP+SMALL,roundingH1Squared=errH*UP+SMALL,heightSup=sup,
                        negativeCenter=negCenter,negativeFees=negFees*UP+SMALL,perCellBankTransfer=parts*UP+SMALL,turnDual=capParts*UP+SMALL)
    print('CORRELATED_MATERIAL_TESTS',doc['side'],sha(dest),flush=True)

def path_native(inputs):
    return list(inputs.rglob('*-native-flux-tests.npz'))

def complete(inputs,old,out):
    from r623_material_probe_borders import (read as record,apply,hull,pm,point,plus,times,value,q)
    trials=[np.load(next(inputs.rglob(side+'-correlated-material-tests.npz')),allow_pickle=False)
            for side in ('south','north')]
    a,b=trials
    if a['first']!=0 or b['end']!=4119 or a['end']!=b['first'] or not np.array_equal(a['nodes'],b['nodes']):
        raise ValueError('incomplete physical direction')
    if any(not np.array_equal(t['directions'],DIRECTIONS) for t in trials):raise ValueError('different rays')
    cs=a['center']+b['center'];e=(a['parts']+b['parts'])*UP+SMALL
    e[:,:,2]=np.minimum(e[:,:,2],np.asarray(POT)[:,None,None]*np.maximum(a['heightSup'],b['heightSup'])[None])*UP+SMALL
    physical=[np.load(f,allow_pickle=False) for f in path_native(inputs)]
    if len(physical)!=2 or any(not np.array_equal(z['directions'],DIRECTIONS) for z in physical):
        raise ValueError('incomplete two-sided native-wave observations')
    physical.sort(key=lambda z:int(z['first']))
    if physical[0]['first']!=0 or physical[0]['end']!=physical[1]['first'] or physical[1]['end']!=4119:
        raise ValueError('native low grids do not meet')
    sums=(physical[0]['upper']+physical[1]['upper'])*UP+SMALL
    directFlux=(sums[:,:,0]+sums[:,:,1])*UP+SMALL
    e[:,:,1]=np.minimum(e[:,:,1],directFlux)*UP+SMALL
    e[:,:,2]=np.minimum(e[:,:,2],sums[:,:,2])*UP+SMALL
    norm=np.sqrt(a['sumEnergy'].sum(axis=1)+b['sumEnergy'].sum(axis=1))*UP
    roundH=np.sqrt(a['roundingH1Squared']+b['roundingH1Squared'])*UP+SMALL
    total=e.sum(axis=2)*UP+np.array([.221400,.142606])[:,None,None]*roundH[None]
    base=record(old,'complete-true-scalar-material-actions.json');aff=record(old,'physical-borders-on-two-material-trial-families.json')
    rows=[[hull(c,r) for c,r in zip(row,rads,strict=True)] for row,rads in zip(base['center'],base['radius'],strict=True)]
    params=[[point(n) for n in p] for p in base['parameters']]
    g=[[pm('.000336809'),pm('.000531610')],[(q('2.074366666826659e-18'),q('2.074366666826667e-18')),
                                               (q('-1.615302616341709e-18'),q('-1.615302616341706e-18'))]]
    pc=[[pm('.00008548550'),pm('.00006777758')],[pm('.00003268784'),pm('.00004013333')]]
    dg=aff['retainedPhysicalDiagonals']
    G=[tuple(map(q,dg[side]['genuineGalerkinDiagonal'])) for side in ('north','south')]
    cross=(q('.0000026802109'),q('.0000069692250'));result=[]
    for i,w in enumerate(DIRECTIONS):
        W=[point(float(k)) for k in w];u,v=W
        trueG=plus(plus(times(times(u,u),G[0]),times(times(v,v),G[1])),times(times(point(2),times(u,v)),cross))
        records=[]
        for j,(coef,dual,idx) in enumerate([(g,pc,4),(pc,g,6)]):
            gw=[apply(row,W) for row in coef];dw=[apply(row,W) for row in dual]
            current=apply([hull(cs[k,j,i],total[k,j,i]+2e-13*(abs(cs[k,j,i])+1e-20)) for k in range(2)],W)
            for k in range(2):
                t=apply([rows[n][idx+k] for n in range(2)],W)
                current=plus(current,times(t,gw[k]))
                z=plus(apply(params[k][2*j:2*j+2],W),apply(params[k][idx:idx+2],gw))
                current=plus(current,times(dw[k],z))
            norm2=q(float(w@w))
            diagnostic=times(plus(trueG,times(point(-1),current)),point(1/norm2))
            records.append(dict(normalTransposeDifferenceH1=float(np.sqrt(a['normalTransposeDifferenceSquared'][i]+b['normalTransposeDifferenceSquared'][i])*UP+SMALL),action=value(current),subtractedRayleigh=value(diagnostic),rawH1=float(norm[j,i]+roundH[j,i])))
        result.append(dict(ray=w.tolist(),highEnergy=value(trueG),normal=records[0],transpose=records[1]))
    out.mkdir(exist_ok=True,parents=True)
    dest=out/'two-correlated-material-directions.json';dest.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('COMPLETE_PHYSICAL_DIRECTIONAL_ACTIONS',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1]=='join':complete(*(Path(p) for p in sys.argv[2:]))
    else:
        p=argparse.ArgumentParser()
        for key in ('fields','loads','negative','out'):p.add_argument(key,type=Path)
        measure(**vars(p.parse_args()))
