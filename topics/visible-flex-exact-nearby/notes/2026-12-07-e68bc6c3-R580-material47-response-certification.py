"""Continuous meridional validation of two particular 47-mode responses."""
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np

notes=Path(__file__).resolve().parent
area=Path(sys.argv[1]).resolve()
kind=sys.argv[2]
if kind not in ('negative-newton','unit-shell'):raise ValueError(kind)
def module(name,key):
    path=notes/name
    spec=importlib.util.spec_from_file_location(key,path);obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj);return obj
data=module('2026-12-07-e68bc6c3-R580-material47-responses.py','sources47')
core=module('2026-12-06-e68bc6c3-R487-low-schur-ritz-residuals.py','ritz47')
b=core.b
source=(notes/'2026-12-07-e68bc6c3-R570-selected-split-residual.py').read_text().split('def install_split')[0]
scope={};exec(source.replace('self.count.max()>512','self.count.max()>4096').replace('1.000126','1.000461'),scope)
nodes=data.read('directional-head.json');grid=np.array(nodes['grid']);anchor=nodes['anchor'];n=47
j=np.arange(n);nu=np.where(j,.5,1.);omega=1+9*j*j
def upper_norm(v):return math.sqrt(math.fsum((v*v).ravel()))*(1+2e-12)+1e-245
blob=(area/(kind+'.bin')).read_bytes();raw=-np.frombuffer(blob,dtype='<f8')
if len(raw)!=len(grid)*n+2:raise ValueError('wrong trial shape')
y=raw[:-2].reshape(len(grid),n,1);eta,exterior=raw[-2]/16,raw[-1]
ds,dds=b.slopes(y,grid,anchor)
for field in (ds,dds):
    v=(field[anchor-1,1]+field[anchor,0])/2;field[anchor-1,1]=v;field[anchor,0]=v
clock=np.array(data.read('ritz-clock.json'))
if np.any(np.diff(clock[:,0])<=0):raise ValueError('operator clock order')
coeff=np.memmap(area/'ritz-coefficients.bin',mode='r',dtype='<f8',shape=(len(clock),8,97,4))
is_shell=kind=='unit-shell'
if is_shell:
    c=np.array(data.read('shell-clock.json'))
    fields=[(c,np.memmap(area/('shell-'+k+'.bin'),mode='r',dtype='<f8',shape=(len(c),n,10))) for k in ('value','flux')]
    ends=np.zeros((2,n));er=ends.copy()
else:
    fields=[data.streams(0),data.streams(25)]
    ends,er=data.polar()
z=np.unique(np.concatenate([grid,clock[:,0],*[p[:,0] for p,_ in fields]]));L,R=z[:-1],z[1:];N=len(L)
def locate(c):
    idx=np.searchsorted(c[:,0],L,side='right')-1
    if np.any(idx<0) or np.any(R>c[idx,1]):raise ValueError('field interval crossing')
    return idx
op=locate(clock);parent=locate(np.column_stack((grid[:-1],grid[1:])));field_ids=[locate(c) for c,_ in fields]
measure=scope['SplitResidual'](grid,j);energy=[];peaks=np.zeros(6)
for start in range(0,N,48):
    ix=slice(start,min(N,start+48));i=parent[ix];cl=clock[op[ix]]
    tt=b.extend(b.coordinates(L[ix],R[ix],cl[:,0],cl[:,1],False))
    tx=b.coordinates(L[ix],R[ix],grid[i],grid[i+1],True)
    yy,yp,ypp=b.hfield(y,ds,dds,grid,i,tx,second=True)
    block=coeff[cl[:,2].astype(int)]
    C=b.compose([b.plain(block[:,:,:,k]) for k in range(3)],tt,block[:,:,:,3])
    c1=b.compose([b.plain(cl[:,3+k,None,None]) for k in range(3)],tt,cl[:,6,None,None])
    gain=b.compose([b.plain(cl[:,7+k,None,None]) for k in range(3)],tt,cl[:,10,None,None])
    D,S,G,V=[core.moment_matrix(core.cball(C,k),n-1,k) for k in range(4)]
    rows=[core.nested(core.cball(C,k).pick((slice(None),slice(n)))) for k in range(4,8)]
    P=b.scale(b.plus(b.mm(D,yp),b.mm(S,yy)),-1)
    Q=b.scale(b.plus(b.mm(b.transpose(S),yp),b.mm(b.plus(G,V),yy)),-1)
    P=b.plus(P,b.scale(b.times(c1,rows[0]),eta))
    Q=b.plus(Q,b.plus(b.scale(b.plus(b.times(gain,rows[1]),b.times(c1,rows[2])),eta),b.scale(rows[3],exterior)))
    samples=[]
    for (fc,val),ids in zip(fields,field_ids):
        k=ids[ix];ft=b.extend(b.coordinates(L[ix],R[ix],fc[k,0],fc[k,1],False))
        t=val[k];samples.append(b.compose([b.plain(t[:,:,h,None]) for h in range(9)],ft,t[:,:,9,None]))
    if is_shell:
        Q=b.plus(Q,samples[0],-1);P=b.plus(P,samples[1],-1)
    else:
        a,d=samples
        if len(a.c)!=len(d.c):raise ValueError("signed force order differs between the two streams")
        f=b.Ball([np.concatenate((u,v),axis=1) for u,v in zip(a.c,d.c)],np.concatenate((a.e,d.e),axis=1))
        Q=b.plus(Q,f,-1)
    measure.add_piece(b,P,Q,L[ix],R[ix],i,tx)
    fv,fp,fpp=[a.norm()[:,:,0] for a in (yy,yp,ypp)]
    energy.extend((R[ix]-L[ix])*np.sum(nu*(fp*fp+omega*fv*fv),axis=1))
    fc=fields[0][0][field_ids[0][ix]];wi=fc[:,2];u=fc[:,3];iw=np.sqrt(wi)*(1+2e-12)
    dt=np.sum(fp,axis=1);th=fv@(3*j)
    jet=[np.sum(fv,axis=1),iw*dt,iw*th,wi*(np.sum(fpp,axis=1)+u*dt),wi*(fp@(3*j)+u*th),wi*(fv@(9*j*j)+u*dt)]
    peaks=np.maximum(peaks,np.max(jet,axis=1)*(1+2e-11)+1e-200)
sg=np.array([.225620999,.143429934])[:,None];bd=y[[0,-1],:,0]
bound=sg*(3*j*nu)*bd-ends
bound[:,0]-=np.array([.000035918233789,.000004099098897])*bd[:,0]
node,zero=measure.finish(*bound)
sd=np.sqrt(nu*np.sqrt(omega))
edge=1.000008*upper_norm(er/sd)
for side,(op_fee,mean_fee) in enumerate([(.000088312,8.147e-8),(.000016163,1.235e-9)]):
    edge+=1.000008*(op_fee*upper_norm(bd[side,1:]*sd[1:])+mean_fee*abs(bd[side,0]))
edge+=.000011165*abs(eta)+4.283e-8*abs(raw[-2])
g=(1-.43**2)*j*.43**np.maximum(0,j-1)
expected=np.zeros(2) if is_shell else np.array([150339791332564632726461/2**128,29756493648893159442542/2**128])
gr=abs(np.array([y[0,0,0]-y[-1,0,0],g@y[anchor,:,0]])-expected)+np.array([2e-14*(abs(bd[0,0])+abs(bd[1,0])),2e-13*(abs(g)@abs(y[anchor,:,0]))])+1e-30
rN=math.hypot(node+edge,upper_norm(gr))*(1+2e-11)
rZ=(zero+1.000461*4.283e-8*abs(raw[-2]))*(1+2e-11)
trial=math.sqrt(math.fsum(energy)+raw[-2:]@raw[-2:])*(1+2e-10)+1e-230
# R581 uses the actual endpoint primitive. Its weak row correction, applied
# to this particular trial, is external to the signed type-fixed residual.
split=1.80*(rN+.80*rZ)/.00000803507968 +1.001*rZ/.07678318
error=split+209199*1.60320e-7*trial
print('MATERIAL47_CERTIFICATE',json.dumps(dict(kind=kind,state=nodes['state'],sha=hashlib.sha256(blob).hexdigest(),
  cells=N,trial=trial,coordinates=(-raw[-2:]).tolist(),jets=peaks.tolist(),nodal=rN,zero=rZ,
  typeFixedError=split*(1+2e-11),bareResponse=(error+trial)*(1+2e-11)),separators=(',',':')))
