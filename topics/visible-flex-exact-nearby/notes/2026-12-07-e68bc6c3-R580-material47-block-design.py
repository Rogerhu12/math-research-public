"""Unshifted meridional trial using all 47 modes and local block elimination.

Only block-boundary forward states are stored. The physical weak residual is
validated separately, including every true coefficient remainder and both caps.
"""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import lu_factor, lu_solve

here=Path(__file__).resolve().parent
area=Path(sys.argv[1])
high='--low-load-design' not in sys.argv[2:]
spec=importlib.util.spec_from_file_location('material_inputs',here/'2026-12-07-e68bc6c3-R580-material47-responses.py')
inputs=importlib.util.module_from_spec(spec)
# The shared input module reads the requested stage name while importing.
if len(sys.argv)<3:sys.argv.append('design')
spec.loader.exec_module(inputs)
header=inputs.read('directional-head.json')
grid=np.asarray(header['grid']);ng=len(grid);ne=ng-1;e=47
j=np.arange(e);jj=j[None,:];ij=j[:,None];dif=abs(ij-jj);sm=ij+jj
ck=np.asarray(inputs.read('ritz-clock.json'))
if header['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203' or ne!=19601:raise ValueError('baseline')
model=np.memmap(area/'ritz-coefficients.bin',dtype='<f8',mode='r',shape=(len(ck),8,97,4))
edges=np.unique(np.r_[grid,ck[:,0],ck[:,1]]);L,R=edges[:-1],edges[1:]
mothers=np.searchsorted(grid,L,'right')-1;src=np.searchsorted(ck[:,0],L,'right')-1
if np.any(R>grid[mothers+1]) or np.any(R>ck[src,1]):raise ValueError('clock crossing')
breaks=np.searchsorted(mothers,np.arange(ng))
force=np.zeros((ng,e,2))
def scatter(clock,model,destination,flux=False):
    # Global source files may visit both sides of the annulus in one shard.
    points,ws=np.polynomial.legendre.leggauss(5)
    for st in range(0,len(clock),192):
        stop=min(st+192,len(clock)); left,right=clock[st:stop,:2].T
        first=np.searchsorted(grid,left,'right')-1
        last=np.searchsorted(grid,right,'left')-1
        count=last-first+1
        if min(count)<1:raise ValueError('empty forcing cell')
        child=np.repeat(np.arange(stop-st),count)
        ff=np.repeat(first,count)+np.arange(len(child))-np.repeat(np.cumsum(count)-count,count)
        L=np.maximum(left[child],grid[ff]);R=np.minimum(right[child],grid[ff+1])
        w0=right[child]-left[child];h=grid[ff+1]-grid[ff]
        pol=model[st+child]
        for x,w in zip(points,ws):
            tt=(L+R+x*(R-L))/2;s=(2*tt-left[child]-right[child])/w0
            v=pol[:,:,8].copy()
            for k in range(7,-1,-1):v=v*s[:,None]+pol[:,:,k]
            v*=((R-L)*w/2)[:,None]
            if flux:lv=-v/h[:,None];rv=-lv
            else:
                z=((tt-grid[ff])/h)[:,None];lv=v*(1-z);rv=v*z
            np.add.at(destination,ff,lv);np.add.at(destination,ff+1,rv)
        model._mmap.madvise(4) # Linux MADV_DONTNEED, read-only mapping.
for first,last in ([(0,25),(25,47)] if high else [(0,25)]):
    tag='packed' if not first else 'tail'
    parent=[]
    for part in range(4):
        clock=np.asarray(inputs.read(f'{tag}-{part}.json'));parent.extend(clock[:,:2].tolist())
        data=np.memmap(area/f'{tag}-{part}.bin',mode='r',dtype='<f8',shape=(len(clock),last-first,10))
        scatter(clock,data,force[:,first:last,0]);del data
    ordered=np.asarray(sorted(parent))
    if ordered[0,0]!=grid[0] or ordered[-1,1]!=grid[-1] or np.any(ordered[1:,0]!=ordered[:-1,1]):
        raise ValueError('incomplete forcing clock')
clock=np.asarray(inputs.read('shell-clock.json'))
for name in ('value','flux'):
    data=np.memmap(area/('shell-'+name+'.bin'),dtype='<f8',mode='r',shape=(len(clock),e,10))
    scatter(clock,data,force[:,:,1],flux=name=='flux')
    del data
print('BLOCK_INPUT_READY',len(grid),flush=True)
cap,_=inputs.polar();force[0,:,0]+=cap[0];force[-1,:,0]+=cap[1]
ports=inputs.read('material47-polar-design.json')
if ports['state']!=header['state']:raise ValueError('polar design state')
port_block=[];port_eta=[]
for k,p in enumerate(ports['ports']):
    v,normal,jac=(np.asarray(p[x]) for x in ('v','p','J'))
    f=np.arange(len(v))[None,:];rad=np.asarray(p['radial']);mix=np.asarray(p['mixed'])
    D=(rad[abs(ij-f)]+rad[ij+f])/2;S=-1.5*f*(mix[ij+f]+np.sign(f-ij)*mix[abs(ij-f)])
    sign=1 if k else -1
    port_block.append(sign*(D@jac[:,:e]+S[:,:e]))
    port_eta.append(sign*(D@(2*p['mass']*(normal-jac@v)))/16)

# On the common time overlay the reference coefficients are quadratic.
# Three Gauss nodes integrate quadratic gradient fields against P1 exactly,
# and the two flux/volume columns have integrands of degree at most five.
nodes,weights=np.polynomial.legendre.leggauss(3)
def elements(a,b):
    count=b-a
    ll,rl,rr=np.zeros((3,count,e,e));pr,pl=np.zeros((2,count,e,2))
    for st0 in range(breaks[a],breaks[b],12):
      sl=slice(st0,min(st0+12,breaks[b]));ci=src[sl];ei=mothers[sl];ix=ei-a
      low=L[sl];high=R[sl];leng=high-low;g=np.diff(grid)[ei]
      loc=ck[ci];v=model[loc[:,2].astype(int)]
      for x,w in zip(nodes,weights):
        t=(low+high+x*leng)/2;u=(2*t-loc[:,0]-loc[:,1])/(loc[:,1]-loc[:,0])
        near=(t-grid[ei])/g;far=1-near;ww=(w/2)*leng
        z=(v[:,:,:,2]*u[:,None,None]+v[:,:,:,1])*u[:,None,None]+v[:,:,:,0]
        D=(z[:,0,sm]+z[:,0,dif])/2;S=-1.5*jj*(z[:,1,sm]+np.sign(jj-ij)*z[:,1,dif])
        H=4.5*ij*jj*(z[:,2,dif]-z[:,2,sm])+(z[:,3,dif]+z[:,3,sm])/2
        st=S.transpose(0,2,1)
        wt=ww[:,None,None];iv=1/g[:,None,None];l=far[:,None,None];r=near[:,None,None]
        np.add.at(ll,ix,wt*(-D*iv**2+(S+st)*l*iv-H*l*l))
        np.add.at(rl,ix,wt*(D*iv**2-S*l*iv+st*r*iv-H*r*l))
        np.add.at(rr,ix,wt*(-D*iv**2-(S+st)*r*iv-H*r*r))
        c=(loc[:,5]*u+loc[:,4])*u+loc[:,3];g0=(loc[:,9]*u+loc[:,8])*u+loc[:,7]
        flux=c[:,None]*z[:,4,:e]
        body=c[:,None]*z[:,6,:e]+g0[:,None]*z[:,5,:e]
        np.add.at(pl[:,:,0],ix,ww[:,None]*(far[:,None]*body-flux/g[:,None])/16)
        np.add.at(pr[:,:,0],ix,ww[:,None]*(near[:,None]*body+flux/g[:,None])/16)
        np.add.at(pl[:,:,1],ix,(ww*far)[:,None]*z[:,7,:e])
        np.add.at(pr[:,:,1],ix,(ww*near)[:,None]*z[:,7,:e])
    model._mmap.madvise(4)
    return ll,rl,rr,pl,pr

def sweep(a,b,carry,save):
    diag,border=carry
    ll,rl,rr,pl,pr=elements(a,b)
    tape=[]
    for k,i in enumerate(range(a,b)):
        mat=diag+ll[k]
        right=border.copy();right[:,:2]-=force[i];right[:,2:]+=pl[k]
        # A_i y_i + C_i^T y_{i+1} = right_i.
        sol=lu_solve(lu_factor(mat,check_finite=False),np.column_stack((right,rl[k].T)),check_finite=False)
        c,s=sol[:,:4],sol[:,4:]
        if save:tape.append((c,s))
        diag=rr[k]-rl[k]@s;border=-rl[k]@c;border[:,2:]+=pr[k]
    return (diag,border),tape

front=np.zeros((e,4));front[:,2]=port_eta[0]
carry=(port_block[0],front);saved=[];step=32
for a in range(0,ne,step):
    b=min(ne,a+step);saved.append((a,b,carry))
    carry,_=sweep(a,b,carry,False)
    if a%4096==0:print("BLOCK_FORWARD",a,flush=True)
diag,bt=carry;bt[:,:2]-=force[-1];bt[:,2]+=port_eta[1]
Y=np.empty((ng,e,4));Y[-1]=np.linalg.solve(diag+port_block[1],bt)
for a,b,carry in reversed(saved):
    _,tape=sweep(a,b,carry,True)
    for k in range(b-1,a-1,-1):
        c,s=tape[k-a];Y[k]=c-s@Y[k+1]
g=np.zeros(e);g[1:]=(1-.43**2)*j[1:]*.43**(j[1:]-1)
M=np.stack((Y[0,0]-Y[-1,0],g@Y[header['anchor']]))
target=np.zeros((2,2));target[:,0]=[-150339791332564632726461/2**128,-29756493648893159442542/2**128]
params=np.linalg.solve(M[:,2:],M[:,:2]-target)
for k,kind in enumerate(('negative-newton','unit-shell')):
    result=np.r_[(Y[:,:,k]-Y[:,:,2:]@params[:,k]).ravel(),params[:,k]].astype('<f8')
    if not np.all(np.isfinite(result)):raise ValueError('failed block pivot')
    result.tofile(area/(kind+'.bin'))
    print('BLOCK_MATERIAL_RESPONSE',kind,hashlib.sha256(result.tobytes()).hexdigest(),params[:,k].tolist(),flush=True)

