"""Cellwise bubble lift for the R581 signed meridional operator."""
from decimal import Decimal, getcontext
import hashlib
import json
import math
import sys
from pathlib import Path
import numpy as np

area = Path(sys.argv[1])
grid = np.asarray(json.loads((area/'directional-head.json').read_text())['grid'])
clock = np.asarray(json.loads((area/'ritz-clock.json').read_text()))
if len(grid) != 19602 or len(clock) != 11906:
    raise ValueError('R581 clock')
path = area/'ritz-coefficients.bin'
model = np.memmap(path, mode='r', dtype='<f8', shape=(len(clock),8,97,4))
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        while chunk:=f.read(2**20): h.update(chunk)
    return h.hexdigest()
if digest(area/'directional-head.json')!='afd5df505d668fcee82cd8b8f4f10b5874665de8eedec74068b58250d54a2c3e' or digest(path)!='5c5eed1ba6ffd4f89631dc4c887fec1b4eda06c6b4abc256cfad3ef4f84f5f29' or digest(area/'ritz-clock.json')!='f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d':
    raise ValueError('coefficient identity')
N=512
getcontext().prec=70
c=Decimal(0)
for unused in range(7): c=((1+c)/2).sqrt()
s=(1-c*c).sqrt()
re,im=Decimal(1),Decimal(0)
trig=[]
for k in range(N):
    trig.append((float(re),float(im)))
    re,im=re*c-im*s,im*c+re*s
assert abs(re-1)+abs(im)<Decimal('1e-60')
j=np.arange(93);ang=np.arange(N)
cos=np.asarray(trig)[((j[:,None]*ang)%N),0]
sin=np.asarray(trig)[((j[:,None]*ang)%N),1]
weights=np.where(j,2.,1.)
factors=j.astype(float)**2*weights
r=math.pi**2/(2*N*N)*(1+1e-12)
spectral=138.
edges=np.unique(np.r_[grid,clock[:,0],clock[:,1]])
a,b=edges[:-1],edges[1:]
ix=np.searchsorted(grid,a,'right')-1;k=np.searchsorted(clock[:,0],a,'right')-1
assert np.all(b<=grid[ix+1]) and np.all(b<=clock[k,1])
def raw(c,when):
    d=clock[c,1]-clock[c,0]
    return 2*(when-clock[c,0])/d-1
def polynomial(z,x):
    return (z[:,:,:,2]*x[:,None,None]+z[:,:,:,1])*x[:,None,None]+z[:,:,:,0]
ng=len(grid)-1
mid=grid[:-1]+np.diff(grid)/2
mk=np.searchsorted(clock[:,0],mid,'right')-1
anchor=np.empty((ng,2,93));dmin=np.empty(ng);sbase=np.empty(ng)
def extrema(co,tab,which):
    val=(co*weights)@tab
    fee=np.abs(co)@factors*r+2e-12*(1+np.abs(co)@weights)
    return (val.min(1)-fee) if which=='min' else (np.abs(val).max(1)+fee)
for i in range(0,ng,128):
    sl=slice(i,i+128);kk=mk[sl]
    zm=model[clock[kk,2].astype(int),:2,:93]
    ctr=polynomial(zm,raw(kk,mid[sl]));anchor[sl]=ctr
    dmin[sl]=extrema(-ctr[:,0],cos,'min')
    sbase[sl]=extrema(ctr[:,1],sin,'max')
osc=np.zeros((ng,2));amps=np.zeros((ng,3))
for i in range(0,len(ix),128):
    sl=slice(i,i+128);kk=k[sl];nn=ix[sl]
    zm=model[clock[kk,2].astype(int),:4,:93]
    t0=raw(kk,a[sl]);t1=raw(kk,b[sl])
    center=(t0+t1)/2;rr=(t1-t0)/2+2e-13
    ctr=polynomial(zm,center)
    rad=zm[:,:,:,3]+rr[:,None,None]*(np.abs(zm[:,:,:,1])+2.000001*np.abs(zm[:,:,:,2]))+2e-13*(np.sum(np.abs(zm),axis=-1)+1e-17)
    er=(rad@weights)*(1+1e-12)
    dif=np.abs(ctr[:,:2]-anchor[nn])@weights
    np.maximum.at(osc,nn,(dif+er[:,:2])*(1+1e-12)+1e-13)
    for l,tab in enumerate((sin,cos,cos)):
        bound=extrema(ctr[:,l+1],tab,'max')+er[:,l+1]
        np.maximum.at(amps[:,l],nn,bound*(1+1e-12)+1e-13)
h=np.diff(grid)*(1+4e-15)/3.14159265358979
# A fixed trigonometric representative of each compressed multiplication row
# suffices: every test product has material angular index at most 92.
if np.any(dmin<=0):
    raise ValueError(('nonpositive frozen derivative',np.min(dmin)))
rates=np.sqrt((osc[:,0]+h*spectral*(amps[:,0]+sbase))**2+
              (osc[:,1]+h*spectral*amps[:,1])**2+(h*amps[:,2])**2)/dmin
rates=rates*(1+3e-11)+1e-13
if np.max(rates)>=.139959 or np.min(dmin)<=.10068480: raise ValueError('47-mode lift rate')
weighted=[]
diffD=np.zeros(ng);diffS=np.zeros(ng)
for i in range(0,ng,128):
    sl=slice(i,i+128)
    diffD[sl]=extrema(anchor[sl,0]*(3*j),sin,'max')
    diffS[sl]=extrema(anchor[sl,1]*(3*j),cos,'max')
for p in (0,1,3,7,15,24,46):
    freq=np.minimum(spectral,(3*p+diffD/dmin)*(1+2e-12)+1e-13)
    rate=np.sqrt((osc[:,0]+h*((amps[:,0]+sbase)*freq+diffS))**2+
                 (osc[:,1]+h*freq*amps[:,1])**2+(h*amps[:,2])**2)/dmin
    weighted.append(np.minimum(rates,rate*(1+3e-11)+1e-13))
print('MODAL_BUBBLE_LIFT',[(p,round(float(max(x)),9),round(float(np.mean(x)),9)) for p,x in zip((0,1,3,7,15,24,46),weighted)],flush=True)
report=dict(e=47,cells=ng,mother=len(clock),maxRate=float(max(rates)),
    at=int(np.argmax(rates)),tau=grid[np.argmax(rates):np.argmax(rates)+2].tolist(),
    minimumD=float(min(dmin)),coeff=digest(path),clock=digest(area/'ritz-clock.json'))
print('MATERIAL47_BUBBLE_LIFT',json.dumps(report,separators=(',',':')))
if len(sys.argv)>2:
    table = np.column_stack([1.000001/dmin,*weighted]) if '--modal' in sys.argv[3:] else np.column_stack((rates,1.000001/dmin))
    np.save(sys.argv[2],table)
