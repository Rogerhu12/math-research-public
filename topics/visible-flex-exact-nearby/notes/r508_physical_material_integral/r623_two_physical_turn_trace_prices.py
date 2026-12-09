"""Evaluate both genuine turning-port errors on the installed continuous material weights."""
import argparse
import json
from pathlib import Path

import numpy as np

from r623_native_reference_material_defects import EXTRA,MODE,NORMS,RAYS,WEIGHTS,digest,only
from r623_two_material_responses import BEFORE,INCIDENT,PORT,PRICE,TURN,VOLUME

LD=np.longdouble
UP=LD('1.000001')
DOWN=LD('.99999999')
TINY=LD('1e-100')
MEET=2032
GREEN=LD('.501')/np.sqrt(1+MODE**2)
FREQUENCY_WEIGHT=(1+MODE**2)**(LD(1)/3)
GROUPS=((0,1),(1,8),(8,25),(25,47),(47,97),(97,193),(193,258),(258,347),(347,355))


def upper(x):
    return np.nextafter(np.asarray(np.asarray(x,dtype=LD)*UP+TINY,dtype=float),np.inf).tolist()


def advance(old,T,V,low_width,high_width):
    """Free outer face, then exact 1D energy of one constant segment."""
    rate=np.sqrt(V/T)
    scale=np.sqrt(V*T)
    a=max(LD(0),low_width)*rate
    b=max(LD(0),high_width)*rate
    low=a/(1+a)*(1-LD('3e-15'))
    high=np.minimum(1,b)*(1+LD('3e-15'))
    # The map is increasing in the old endpoint stiffness. Its derivative
    # in tanh has the sign of scale squared minus old squared, so both
    # endpoints are tested. All operations inside each endpoint are positive.
    def updated(t):
        return scale*(old+scale*t)/(scale+old*t)
    return np.minimum(updated(low),updated(high))*(1-LD('4e-15'))


def trace_kernel(nodes,wt,side,root):
    e=np.searchsorted(nodes,root[0],side='right')-1
    if not nodes[e]<root[0]<=root[1]<nodes[e+1]:raise ValueError('turn outside original element')
    a,b=(0,MEET) if side==0 else (MEET,4119)
    if not a<=e<b:raise ValueError('wrong half for turning trace')
    V=wt[:,2,None]+wt[:,1,None]*MODE[None,:]**2
    zl=np.zeros(355,dtype=LD);zr=zl.copy()
    widths=np.diff(nodes)
    for i in range(a,e):zl=advance(zl,wt[i,0],V[i],widths[i],widths[i])
    for i in range(b-1,e,-1):zr=advance(zr,wt[i,0],V[i],widths[i],widths[i])
    eps=LD('2e-16')
    zl=advance(zl,wt[e,0],V[e],root[0]-nodes[e]-eps,root[1]-nodes[e]+eps)
    zr=advance(zr,wt[e,0],V[e],nodes[e+1]-root[1]-eps,nodes[e+1]-root[0]+eps)
    stiff=(zl+zr)*DOWN
    if np.any(stiff<=0):raise ArithmeticError('nonpositive free material trace stiffness')
    return 1/stiff*UP


def complement_trace(nodes,e,lo,hi):
    # Squared norm of evaluation in the zero-node derivative complement is
    # the residual squared of the step indicator after removing P0..P5.
    h=nodes[e+1]-nodes[e];mid=(lo+hi)/2
    x=(mid-nodes[e])/h
    P=np.zeros(7,dtype=LD);P[0]=1;P[1]=2*x-1
    for k in range(1,6):P[k+1]=((2*k+1)*P[1]*P[k]-k*P[k-1])/(k+1)
    costs=[(P[k+1]-P[k-1])**2/(4*(2*k+1)) for k in range(1,6)]
    center=max(LD(0),x*(1-x)-sum(costs)+LD('1e-13'))
    single=(np.sqrt(h*center)+np.sqrt(hi-lo+LD('1e-16')))**2*UP
    return np.full(355,single,dtype=LD),np.minimum(single,1/(2*np.sqrt(1+MODE**2)))*UP


def actual_remote(folder,side):
    tag=('south','north')[side]
    file=only(folder,tag+'-corrected-physical-row.npz',PORT[tag])
    receipt=json.loads(only(folder,tag+'-corrected-physical-row.json').read_text())
    if receipt['memberSHA']!=PORT[tag]:raise ValueError('incompatible actual pressure enclosure')
    with np.load(file,allow_pickle=False) as o:
        e=o['energyGrid'].astype(LD);r=o['portGrid'].astype(LD)
        hdr=o['rootHeight'].copy();p=o['signedWeakPort'].copy()
    ri=tuple(receipt['rowChoice'])
    if r.shape!=e.shape or r.ndim!=3 or r[ri]>LD(str(PRICE[tag])):
        raise ArithmeticError('wrong corrected-pressure candidate')
    # The first grid coordinate selects the nodal root stress. The other
    # two select independent inequalities on that same stress and root row.
    e=e[ri[0]].reshape(-1);r=r[ri[0]].reshape(-1)
    rho=LD('1.719') if side==0 else LD('1.399')
    upper_height=np.empty(355,dtype=LD)
    upper_height[0]=rho+LD('.008')*12+LD('.00016')
    upper_height[1:]=rho+2*np.sqrt(LD('3.632')*(LD('2.484')*MODE[1:]**2+LD('.008'))/3)
    U=upper_height*UP
    # In the original positive calculation r enclosed exactly
    # admitted*e+sqrt(.501)*(trace error+cut error) with outward arithmetic.
    # A lower bound for admitted suffices to recover the latter summand.
    ulo=upper_height.copy();ulo[0]=rho
    amin=np.sqrt(np.max(ulo*GREEN))*DOWN
    b=(np.maximum(0,r*(1+LD('3e-14'))-amin*e)/np.sqrt(GREEN[0]))*UP+TINY
    casting=LD('3e-13')*(1+np.linalg.norm(np.asarray(p,dtype=LD)))
    return dict(p=p,height=hdr,U=U,E=e,boundary=b,casting=casting,
                physicalRow=LD(str(PRICE[tag])),side=tag,choice=ri)


def remote_fee(d,kernel):
    conventional=d['physicalRow']*np.sqrt(np.max(kernel/GREEN))
    energy=np.sqrt(np.max(kernel*d['U']))
    value=np.sqrt(np.max(kernel))
    fees=d['E']*energy+(d['boundary']+d['casting'])*value
    return min(conventional,np.min(fees))*UP+TINY


def incident_fee(side,height,kernel,net):
    tag=('south','north')[side]
    eps=abs(LD(height))*LD(str(INCIDENT[tag]))
    cast=LD('2e-13')*(1+np.linalg.norm(np.asarray(net,dtype=LD)))
    return (eps*np.sqrt(np.max(kernel*FREQUENCY_WEIGHT))+cast*np.sqrt(np.max(kernel)))*UP+TINY


def actual_case(nodes,weights,neg,old,new,rho,ray):
    result={};joined=np.zeros(3,dtype=LD);port_sum=joined.copy();shift_sum=joined.copy()
    direction=np.asarray(RAYS[ray],dtype=LD)
    norm=NORMS[ray];half_sign=(-1,1)
    for side,d in enumerate(new):
        tag=d['side']
        root=np.asarray(TURN[side],dtype=LD)
        width=(root[1]-root[0]+LD('2e-16'))*UP
        e=np.searchsorted(nodes,root[0],side='right')-1
        h=nodes[e+1]-nodes[e]
        k=trace_kernel(nodes,weights,side,root)
        zd,zh=complement_trace(nodes,e,*root)
        kernels=(k,zd,zh)
        beta=np.zeros((3,2),dtype=LD);delta=np.zeros_like(beta)
        comp=[]
        for col,name in enumerate(('sn','ns')):
            key=name+'_'+tag[0];data=neg[key]
            remote=side==(1 if name=='sn' else 0)
            p=d['p'] if remote else old[key]
            if remote and not np.array_equal(d['height'],data[:,0]):raise ValueError('changed remote trace')
            if not remote and np.count_nonzero(data[:,0])!=1:raise ValueError('changed incident height')
            pure=np.asarray(p,dtype=LD)-half_sign[side]*np.asarray(data[:355,1],dtype=LD)
            pn=np.linalg.norm(pure)*UP+TINY
            for j,K in enumerate(kernels):
                beta[j,col]=remote_fee(d,K) if remote else incident_fee(side,data[355,0],K,p)
            # P6 derivative has degree five and point norm <=6/sqrt(h).
            delta[0,col]=pn*min(6*width/np.sqrt(h),np.sqrt(width))/np.sqrt(weights[e,0])*UP
            delta[1:,col]=pn*np.sqrt(width)*UP
            byband=[]
            for i,j in GROUPS:
                partial=np.zeros(355,dtype=LD);partial[i:j]=k[i:j]
                v=remote_fee(d,partial) if remote else incident_fee(side,data[355,0],partial,p)
                byband.append(float(v*UP+TINY))
            comp.append(dict(direction=name,remote=bool(remote),retainedBandDiagnostics=byband,
                             centeredCapMagnitude=float(pn),incidentScale=float(data[355,0])))
        port=beta@np.abs(direction)
        move=delta@np.abs(direction)
        joined+=(port+move)**2;port_sum+=port**2;shift_sum+=move**2
        groups=[]
        for i,j in GROUPS:
            m=i+int(np.argmax(k[i:j]/GREEN[i:j]))
            groups.append(dict(first=i,end=j,remoteWorst=int(m),maxTrace=float(np.max(k[i:j])*UP)))
        result[tag]=dict(costByNorm=upper(beta),displacementByNorm=upper(delta),
                         columnDetails=comp,traceKernelByBand=groups)
    return dict(rho=rho,ray=ray,bySide=result,portSquared=upper(port_sum/norm),
                displacementSquared=upper(shift_sum/norm),jointSquared=upper(joined/norm))


def run(base,out):
    with np.load(only(base/'weights','installed-weights.npz',WEIGHTS),allow_pickle=False) as f:
        ns=np.asarray(f['nodes'],dtype=LD);P=np.asarray(f['principal'],dtype=LD)
    with np.load(only(base/'extra','extra-physical-principal-weights.npz',EXTRA),allow_pickle=False) as f:
        if not np.array_equal(ns,f['nodes']):raise ValueError('different original meridian')
        keys=f['key'].tolist();extra=f['extra'].astype(LD)
    remote=[actual_remote(base/tag,side) for side,tag in enumerate(('south','north'))]
    with np.load(only(base/'negative','two-negative-material-loads.npz',VOLUME),allow_pickle=False) as neg, \
         np.load(only(base/'previous','two-full-scalar-material-columns.npz',BEFORE),allow_pickle=False) as old:
        if not np.array_equal(ns,neg['nodes']) or not np.array_equal(ns,old['nodes']):
            raise ValueError('different physical source grid')
        rows=[]
        for rho in (4.79154174e-10,2.43e-10):
            for ray,keyray in enumerate((4,9)):
                w=(P/(2*(1+1/LD('.90')))+rho)*DOWN
                key='%g:%g:%d:%g:%g'%(rho,2.1e-6,keyray,.90,.065)
                w[:,:2]+=LD('.25')*extra[keys.index(key)]*DOWN
                rows.append(actual_case(ns,w*DOWN,neg,old,remote,rho,ray))
    out.mkdir(parents=True,exist_ok=True)
    file=out/'two-actual-turning-pressure-trace-prices.json'
    file.write_text(json.dumps(dict(norms=['retained','zeroRadial','zeroFullH1'],rows=rows),
                              sort_keys=True,allow_nan=False)+'\n')
    print('ACTUAL_TURN_WEIGHTED_TRACES',digest(file),json.dumps([
          {k:v for k,v in row.items() if k!='bySide'} for row in rows],sort_keys=True),flush=True)
    print('WORST_SOURCE_BANDS',json.dumps([row['bySide'] for row in rows],sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('base','out'):p.add_argument(k,type=Path)
    run(**vars(p.parse_args()))
