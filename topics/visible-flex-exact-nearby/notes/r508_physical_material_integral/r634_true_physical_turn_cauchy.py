"""Read the true canonical Cauchy traces at the two R607 turns from the midpoint trials."""
import argparse
import gzip
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from r607_negative_wave_trials import NORTH, SOUTH
from r607_south_physical_dtn import CollarBank, digest
from r623_actual_body_transfer import compression
from r634_physical_midpoint_seeds import BANK_SHA, FULL, MID, certified_geometry, select
from r634_whole_midpoint_weights_and_physical_arms import ranges

UP=1.000001
TINY=1e-76
RANKS=(0,1,2,4,8,12,16,24,32,64,128,256)
CUTOFFS=np.array([.00005,.0001,.0002,.0005,.001,.002,.005,.01,.02,.05,.1,.2,.4,.8,np.inf])


def real_derivative(err,complex_bound,strip):
    # Apply the three-lines lemma to a scalar on the two half-strips and
    # Cauchy at radius strip / max(1,log(M/E)); value at the real axis <= E.
    e=np.maximum(err,TINY)
    return UP*math.e/strip*e*np.maximum(1.,np.log(np.maximum(1.,complex_bound/e)))+TINY


def t_masses(lo,hi,turn,side,sigma,half_sqrt_a):
    # Positive inward distance; the actual root lies in the stated interval.
    width=UP*float(hi-lo)+TINY
    root_left,root_right=map(F,turn)
    if side==0:
        near=max(0.,float(lo-root_right)-3e-14)
        far=max(0.,float(hi-root_left)+3e-14)
    else:
        near=max(0.,float(root_left-hi)-3e-14)
        far=max(0.,float(root_right-lo)+3e-14)
    # The original .0008 root cores have q >= mu*t; outside .00002, 1/z <152.
    # For a mixed cell max the relevant positive density, and integrate the
    # singular subcell only over its own duration (overlap is safe).
    singular=2*width/(math.sqrt(near+width)+math.sqrt(near))/math.sqrt((20.35,2.1964)[side])*UP+TINY
    if far<=.0008:
        invz=singular
    elif near>=.00002:
        invz=width*152.*UP
    else:
        invz=singular+width*152.*UP
    if sigma>0.:
        # sigma = certified z-floor / (2 * original upper bound on sqrt(a)/2),
        # and already rounded downward by the producer's UP.
        invz=min(invz,UP*width/(2.*half_sqrt_a*sigma)+TINY)
    chi=np.ones(len(CUTOFFS));der=np.zeros(len(CUTOFFS))
    for q,hd in enumerate(CUTOFFS[:-1]):
        # chi(t)=min(1, (2-2*t/hd)_+).  Both true turning intervals retained.
        chi[q]=max(0.,min(1.,(2.-2.*near/hd)*UP+2e-12))
        if far>=hd*.5-3e-14 and near<=hd+3e-14:
            der[q]=UP*2./hd+TINY
    return width,invz,chi,der


def make_weights(archive,geomfile,out):
    with gzip.open(geomfile,'rt') as f:raw=json.load(f)
    nodes,delta,geom=certified_geometry(geomfile,out/'uniform-root-cauchy.gz')
    # The R607 whole negative strip at physical width .005 gives Re W>.612,
    # |M|<1.476, and |delta C|<.000053.  The R497 degree-98 original C
    # has sup <=7.526*exp(98*.045) at this width (normalized X=3 theta).
    # The actual moment signs C J and -M J have these absolute bounds.
    upper=np.array([1400.,3.1])
    bank=CollarBank(archive,SOUTH[1],NORTH[0])
    if len(bank.rows)!=3930 or bank.files!={f'material-eight-shard-{i}-47927124421':s for i,s in enumerate(BANK_SHA)}:
        raise ValueError('different signed midpoint bank')
    dm=np.array([max(float(x['G']['iw']),float(x['B']['iw']))**2/
                 (float(x['G']['amin'])*max(.612,float(x['G']['W']))**2) for x in raw['rows']])*UP+TINY
    if min(dm)<=0 or not np.isfinite(dm).all():raise ValueError('missing strong root weight')
    tables={}
    f=np.arange(709,dtype=float);strength=3*f
    for i,(hdr,_,_) in enumerate(bank.rows):
        a,b=map(F,hdr[:2]);a=max(a,F(SOUTH[1]));b=min(b,F(NORTH[0]))
        if b<=a:continue
        sel=select(nodes,a,b)
        # Extend the full signed cubic on the whole native parent; the maximum
        # of the absolute power coefficients suffices also on its subinterval.
        c=abs(bank.coeff(i)[:2,:,:709]).sum(axis=1);c[:,1:]*=2.
        rem=UP*(np.max(delta[sel],axis=0)+compression(hdr)[0])+TINY
        dr=[]
        for strip in (.0009,.0018,.005):
            M=UP*(upper+np.sum(c*np.exp(strip*strength),axis=1))+TINY
            dr.append(real_derivative(rem[:2],M,strip))
        dth=UP*(c@strength+np.min(dr,axis=0))+TINY
        ge=np.max(geom[sel],axis=0)
        astar=min(25.,ge[3]);cstar=min(3.,ge[4])
        ath=min(21000.,dth[0]*astar*astar*UP)
        cth=min(1275.,(dth[1]+cstar*dth[0])*astar*UP)
        dstar=float(np.max(dm[sel]))
        tables[i]=(a,b,rem,ge,np.array([astar,cstar,ath,cth,dstar])*UP+TINY)
    return nodes,geom,dm,tables


def read_packet(path,d,tab,nodes,geom,dm,raw):
    side=('south','north').index(d['side'])
    turn=(SOUTH,NORTH)[side];be=(6.092,1.926)[side];n=len(d['slots'])
    levels=np.array([3.*k for k in RANKS]+[1.])
    # The last norm is tested jointly against all ||g||H1<=1, not a cutoff.
    charges=np.zeros((len(levels),len(CUTOFFS),n))
    count=0;last=MID;I=None;state=None
    def add(a,b,sigma,ge,props,eta,here):
        actual_half=float(np.max(geom[select(nodes,a,b),1]))
        dt,iz,chi,chit=t_masses(a,b,turn,side,sigma,actual_half)
        ap,cp,da,dc,dmax=props
        # Minkowski in three strong slots. For the ramp derivative we pay
        # only the part of the real closed cell meeting its true support.
        strong=(np.sqrt(dmax)*(da+ap*levels)+2*math.sqrt(ap))[:,None]*dt*chi
        strong+=math.sqrt(ap)*iz*((dc+cp*levels[:,None])*chi+chit)
        charges[:]+=UP*(be*strong[:,:,None]*here[None,None,:]+dt*chi[None,:,None]*eta[None,None,:])+TINY
    for rec in d['blocks']:
        fp=path/rec['name']
        if digest(fp)!=rec['sha256']:raise ValueError('changed signed physical seeds')
        with np.load(fp,allow_pickle=False) as v:
            nat=v['native'];rm=v['rms'];prefix=v['prefix'];sg=v['sigma'];interval=v['interval'];state=v['values'][-1]
            for t,i0 in enumerate(nat):
                i=int(i0);a,b,rem,ge,props=tab[i]
                a=max(a,MID) if side else a;b=b if side else min(b,MID)
                old,new=(b,a) if not side else (a,b)
                if old!=last or tuple(interval[t])!=(float(a),float(b)):
                    raise ValueError('broken true root chronology')
                ng,nr,y,yt,ya=rm[t]
                eta=UP*ge[3]*(ng+rem[0]*yt+rem[1]*ya)+TINY
                I=prefix[t]
                add(a,b,float(sg[t]),ge,props,eta,I)
                last=new;count+=1
    if count!=d['cells'] or last!=F(turn[1-side]):raise ValueError('turn endpoint mismatch')
    a,b=map(F,turn);sel=select(nodes,a,b);ge=np.max(geom[sel],axis=0)
    # Preexisting complex-pad bounds on |a|, |c|, |a_theta|, |c_theta|;
    # the physical state is held constant only as the named trial.
    H,P=state.transpose(2,0,1)
    eta=UP*ge[3]*(np.linalg.norm(P,axis=0)+ge[5]*np.linalg.norm((3*np.arange(257))[:,None]*H,axis=0))+TINY
    end=np.array(d['fullScaledRowError'])*UP/(be*math.sqrt(1.23))+TINY
    add(a,b,0.,ge,np.array([25.,3.,21000.,1275.,np.max(dm[sel])])*UP,eta,end)
    # For the root pressure, exact dual data (h,0) start with finite strong
    # energy, and its p/sqrt(q) slot tends to zero at the physical turn.
    pressure=be*end[None,:]*np.sqrt(np.max(dm[sel])*levels[:,None]**2+4*max(float(x['G']['Amax']) for x in raw[sel]))*UP+TINY
    height=UP*np.min(charges,axis=1)+TINY
    return state,height,pressure,np.argmin(charges,axis=1)


def run(archive,geomfile,seedfolder,summary,out):
    out.mkdir(parents=True,exist_ok=True)
    with gzip.open(geomfile,'rt') as f:raw=json.load(f)['rows']
    nodes,geom,dm,table=make_weights(archive,geomfile,out)
    old=json.loads(next(summary.rglob('signed-material-input-and-transpose.json')).read_text())
    paths={}
    for f in seedfolder.rglob('packet.json'):
        d=json.loads(f.read_text());p=d['packet'];e=('south','north').index(d['side'])
        if (e,p) in paths or digest(f)!=old['packets'][p]['packetDigests'][e] or d['geometry']!=FULL:
            raise ValueError('different registered root trials')
        paths[e,p]=(f.parent,d)
    if len(paths)!=16:raise ValueError('incomplete root dual pairing')
    report=[];files=[]
    for e in range(2):
        groups=[]
        for parity in range(2):
            p=[read_packet(*paths[e,t],table,nodes,geom,dm,raw) for t in range(4*parity,4*parity+4)]
            y=np.concatenate([x[0] for x in p],axis=1)
            eh=np.concatenate([x[1] for x in p],axis=1);ep=np.concatenate([x[2] for x in p],axis=1)
            chosen=np.concatenate([x[3] for x in p],axis=1)
            dest=out/f'physical-true-root-{e}-{parity}.npz'
            np.savez_compressed(dest,endpointTrial=y,heightError=eh,pressureError=ep,cutoffIndices=chosen,ranks=RANKS)
            files.append((dest.name,digest(dest)));groups.append((y,eh,ep))
        for r in RANKS[:9]:
            ix=RANKS.index(r)
            for outer,inner in ((0,0),(0,1),(1,0),(1,1)):
                cols=[];parts=[]
                for par,(data,eh,ep) in enumerate(groups):
                    count=r+1-par
                    if count<=0:continue
                    cols.extend((ep if outer else eh)[ix,inner:2*count:2])
                    parts.append(data[par:par+count,inner:2*count:2,outer])
                size=2*r+1;A=np.zeros((size,size));k=len(parts[0])
                A[:k,:k]=parts[0]
                if r:A[k:,k:]=parts[1]
                price=UP*np.linalg.norm(cols)+TINY
                report.append(dict(half=e,rank=r,test='pressure' if outer else 'height',seed='pressure' if inner else 'height',
                                  meanValue=float(A[0,0]),**ranges(A,price)))
    result=dict(files=dict(files),ranks=RANKS,wholeOutputNorm='Hminus1',reports=report)
    (out/'true-root-cauchy-rows.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('R634_TRUE_ROOT_CAUCHY',json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('archive','geomfile','seeds','summary','out'):p.add_argument(key,type=Path)
    run(*vars(p.parse_args()).values())
