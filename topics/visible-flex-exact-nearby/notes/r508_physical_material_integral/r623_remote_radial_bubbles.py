"""Enrich the two saved positive-wing fields without altering a single nodal trace."""
import argparse
import ctypes
import json
import math
from pathlib import Path
import numpy as np
from scipy.linalg import solve_banded
from r607_negative_wave_reference_residual import gauss
from r623_adaptive_reference_residual import Synthesis
from r623_remote_equilibrated_residuals import analyse,read_trial,FACE,TRIAL,UP,TINY
from r607_south_physical_dtn import digest

BAND=32

def loop_rows(bank,a,b,gates=()):
    cuts=bank.starts[(bank.starts>a)&(bank.starts<b)]
    extra=np.array(gates,dtype=float)
    edges=np.unique(np.r_[a,b,cuts,extra[(extra>a)&(extra<b)]])
    for l,r in zip(edges[:-1],edges[1:]):
        row=bank.starts.searchsorted(l,side='right')-1
        hdr=bank.rows[row][0]
        if not hdr[0]<=l<r<=hdr[1]:raise ValueError('trial leaves bank')
        yield l,r,row

def value(bank,row,l,r,x,fft):
    L,R=bank.rows[row][0][:2];dt=r-l
    y=((l-L)+(l-R)+2*dt*x)/(R-L)
    z=np.stack((np.ones_like(y),y,y*y,y**3),axis=1)
    raw=bank.coeff(row)[:,:,:709]
    c=raw.copy();c[:,:,1:]*=2.
    grid=fft.grid(c,[[0]*4,[1]*4,[0]*4,[0]*4])
    g=np.einsum('qi,cin->cqn',z,grid,optimize=True)
    return raw,z,g

def form_bubble(M,rhs):
    k=len(rhs);bw=min(BAND,k-1)
    band=np.zeros((2*bw+1,k))
    d,s,g=M
    for jmi in range(-bw,bw+1):
        i=np.arange(max(0,-jmi),min(k,k-jmi));j=i+jmi
        n=abs(jmi)
        off=d[n]+3*n*s[n]+9*i*j*g[n]
        high=i+j; keep=high<=BAND; z=high[keep]
        off[keep]+=d[z]+3*z*s[z]-9*i[keep]*j[keep]*g[z]
        off[i==0]/=math.sqrt(2);off[j==0]/=math.sqrt(2)
        band[bw-jmi,j]=off
    bubble=solve_banded((bw,bw),band,-rhs,check_finite=True)
    if not np.all(np.isfinite(bubble)):raise ValueError('invalid local field')
    return bubble

def improve(models,trial,geometry,library,old,out):
    side,nodes,starts,counts,field,root,cut,bank,_=read_trial(models,trial,geometry)
    expected={'south':'cf944a447b3636ef09db197c3dc90ab645e21ea37dd69d36d621d7994f26110c',
              'north':'cdf692c68ce2e03f5c5e880ef757b9bed90dae4ef37843e41adfc9f274d87462'}
    if digest(old)!=expected[side]:raise ValueError('wrong first complete residual diagnosis')
    with np.load(old) as p:
        if not np.array_equal(p['nodes'],nodes):raise ValueError('unmatched P1 mesh')
        prev=p['perCell'];stripes=p['byFrequency'];bands=p['frequencyCuts']
    old_leaders=np.argsort(prev[:,0])[::-1][:12]
    x,w=gauss(8);table={};allc=[];rhs_norm=[];energy_gain=[]
    lib=ctypes.CDLL(str(library.resolve()))
    for i,(a,b) in enumerate(zip(nodes[:-1],nodes[1:])):
        dt=b-a;k=max(counts[i],counts[i+1]);j=3*np.arange(k,dtype=float)
        fftlen=max(2048,1<<int(2*(k+709)+2).bit_length())
        if fftlen not in table:table[fftlen]=Synthesis(lib,fftlen)
        fft=table[fftlen]
        f=np.zeros((2,k));f[0,:counts[i]]=field[starts[i]:starts[i+1]]
        f[1,:counts[i+1]]=field[starts[i+1]:starts[i+2]]
        scale=np.full(k,np.sqrt(2.));scale[0]=1.
        ht=(f[1]-f[0])/dt
        D0=fft.grid(scale*np.stack((f[0],f[1],-j*f[0],-j*f[1],ht)),[0,0,1,1,0])
        rhs=np.zeros(k);M=np.zeros((3,BAND+1))
        for l,r,row in loop_rows(bank,a,b):
            raw,z,(D,S,G,V)=value(bank,row,l,r,x,fft)
            y=((l-a)+(r-l)*x)/dt
            B=4*y*(1-y);Bt=4*(1-2*y)/dt
            H=(1-y[:,None])*D0[0]+y[:,None]*D0[1];Ha=(1-y[:,None])*D0[2]+y[:,None]*D0[3]
            P=analyse(fft,-D*D0[4]-S*Ha,k,False)
            A=analyse(fft,-S*D0[4]-G*Ha,k,True)
            Vh=analyse(fft,-V*H,k,False)
            rhs+=(r-l)*((w*Bt)@P+(w*B)@(Vh-A*j))
            low=np.einsum('qi,cij->cqj',z,raw[:,:,:BAND+1],optimize=True)
            M[0]-=(r-l)*((w*Bt**2)@low[0]+(w*B**2)@low[3])
            M[1]+=(r-l)*((w*Bt*B)@low[1])
            M[2]-=(r-l)*((w*B**2)@low[2])
        v=form_bubble(M,rhs);allc.append(v);rhs_norm.append(np.linalg.norm(rhs))
        energy_gain.append(float(-v@rhs))
    out.mkdir(parents=True,exist_ok=True)
    dst=out/(side+'-local-radial-bubbles.npz')
    off=np.r_[0,np.cumsum(list(map(len,allc)))]
    np.savez_compressed(dst,nodes=nodes,offsets=off,bubbles=np.concatenate(allc),trialSHA=TRIAL[side])
    print('LOCAL_RADIAL_BUBBLE_TRIAL',json.dumps(dict(side=side,source=TRIAL[side],result=digest(dst),
          squaredReferenceFluxByBand=list(zip(bands.tolist(),stripes[:,0].tolist())),
          oldLeadCells=[[int(i),nodes[i],nodes[i+1],prev[i,0],prev[i,6],prev[i,7]] for i in old_leaders],
          localStationarityGain=sum(energy_gain),minimumSelectedCellGain=min(energy_gain),
          selectedBubbleNorm=max(np.linalg.norm(v) for v in allc))),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('models','trial','geometry','library','old','out'):p.add_argument(n,type=Path)
    improve(**vars(p.parse_args()))
