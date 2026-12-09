"""Localize both full physical source errors on the eight explicitly recovered P6 fields."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np
from r623_full_scalar_material_columns import TURN
from r623_negative_material_loads import MASS,original_shapes
from r623_two_material_responses import NAMES,PRICE,INCIDENT,VOLUME,MESH_SHA
UP=1.0000002
TINY=1.e-110
SOURCE='3bc9b378e6a56ccfd4bd8f225c9eecba1c158f638013fddfab18e57b1bee8279'
POT=(1.463154e-7,7.87500e-8)
def sha(f):
    with f.open('rb') as b:return hashlib.file_digest(b,'sha256').hexdigest()

def read(directory,name,hash):
    files=list(directory.rglob(name))
    if len(files)!=1 or sha(files[0])!=hash:raise ValueError('unmatched '+name)
    return files[0]

def unit_fields(fields,loads,source,out):
    body=np.load(read(loads,'two-body.npy',SOURCE),mmap_mode='r',allow_pickle=False)
    nodes=np.load(read(loads,'nodes.npy',MESH_SHA),allow_pickle=False)
    physical=np.load(read(source,'two-negative-material-loads.npz',VOLUME),allow_pickle=False)
    if not np.array_equal(nodes,physical['nodes']):raise ValueError('clock changed')
    rad=physical['coefficientMomentRadius'];vol=physical['physicalCoefficientSquares'];pad=physical['rootPadSquares']
    old=physical['negativeResidual'];meta=json.loads((fields/'part.json').read_text())
    lo,hi=meta['first'],meta['end'];side=meta['side']
    if meta['names']!=NAMES or (side=='south')!=(lo==0):raise ValueError('wrong physical test columns')
    def f(n):return read(fields,n,meta['files'][n])
    vals=np.load(f('values.npy'),mmap_mode='r',allow_pickle=False);ins=np.load(f('interiors.npy'),mmap_mode='r',allow_pickle=False)
    with np.load(f('weak-actions.npz'),allow_pickle=False) as z:E=z['energy']
    if (vals.shape!=(hi-lo+1,355,8) or ins.shape!=(hi-lo,5,355,8)
        or E.shape!=(hi-lo,3,8) or np.min(E)<0):raise ValueError('missing all material components')
    js=3*np.arange(355);lam=np.sqrt(1+js**2);m=np.sqrt(MASS)
    w=2/np.arange(3,12,2,dtype=float)
    upperV=np.zeros(8);c=np.zeros((2,8));ab=np.zeros_like(c);fe=np.zeros((2,7,8))
    face={np.searchsorted(nodes,r[0],'right')-1:(i,r) for i,r in enumerate(TURN)}
    for a in range(lo,hi,12):
        b=min(hi,a+12);ii=np.arange(a,b);t0,t1=a-lo,b-lo
        v=np.concatenate((vals[t0:t1,None],vals[t0+1:t1+1,None],ins[t0:t1]),axis=1)
        VM=np.maximum(abs(v[:,0]),abs(v[:,1]))+np.einsum('s,esjk->ejk',w,abs(v[:,2:]))
        VT=(abs(v[:,1]-v[:,0])+2*abs(v[:,2:]).sum(axis=1))/np.diff(nodes[a:b+1])[:,None,None]
        withmask=(nodes[a:b]<TURN[1][1])&(nodes[a+1:b+1]>TURN[0][0])
        if np.any(withmask):upperV=np.maximum(upperV,np.max(np.linalg.norm(VM[withmask]*m[None,:,None],axis=1),axis=0)*UP)
        for n,di in enumerate(('sn','ns')):
            load=body[a:b,:,:,n]
            c[n]+=np.einsum('esj,esjk->k',load,v,optimize=True)
            ab[n]+=np.einsum('esj,esjk->k',abs(load),abs(v),optimize=True)
            fe[n,0]+=np.einsum('es,esk->k',rad[a:b,:,n],abs(v).sum(axis=2),optimize=True)
            energy=E[t0:t1]
            fe[n,1]+=np.sum(np.sqrt(vol[a:b,:2,n,None]*energy[:,:2,:]),axis=(0,1))
            fe[n,2]+=np.sum(np.sqrt(vol[a:b,2,n,None]*energy[:,2,:]),axis=0)
            for e in ii:
                if int(e) not in face:continue
                root,(left,right)=face[int(e)];north=bool(root);d=e-a
                inner=left if north else right;h=nodes[e+1]-nodes[e];delta=(right-left+5e-15)*UP
                xx=((inner-nodes[e])+(inner-nodes[e+1]))/h
                z=original_shapes([xx],h)[0][0]@v[d].reshape(7,-1);z=z.reshape(355,8)*m[:,None]
                vmax=VM[d]*m[:,None]*UP+TINY;dmax=VT[d]*m[:,None]*UP+TINY
                obs=abs(z)+delta*dmax+1e-12*vmax+TINY
                ep='north' if north else 'south';jkey=di+'_'+ep[0];data=physical[jkey]
                # The true point load is added once to the two end shapes.
                # Recover its dyadic center for this rounding fee, admitting
                # the last floating addition of both the pressure and volume.
                merged=body[e,:2,:,n];original=old[e,:2,:,n]
                center=np.sum(merged-original,axis=0)/m
                pc=1e-12*(1+np.sum((abs(merged)+abs(original))/m[None,:]))+TINY
                pn=np.linalg.norm(center)*UP+pc
                fe[n,0]+=(4e-13*pn+6e-15*(np.max(abs(body[e,:,:,n]))+np.max(abs(old[e,:,:,n]))+pn))*np.sum(abs(v[d]),axis=(0,1))
                if north==(di=='sn'):
                    zfee=PRICE[ep]*np.linalg.norm(obs*np.sqrt(lam/.501)[:,None],axis=0)
                else:
                    zfee=(data[355,0]*INCIDENT[ep]*np.linalg.norm(obs*lam[:,None]**(1/3),axis=0)
                          +1e-13*(1+pn)*np.linalg.norm(obs,axis=0))
                fe[n,3]+=zfee*UP+TINY
                sign=1 if north else -1
                # Translate only the conormal that was actually evaluated
                # at the unknown turning circle; retain the known native term.
                fe[n,4]+=delta*(np.linalg.norm(center-sign*data[:355,1])*UP+pc)*np.linalg.norm(dmax,axis=0)
                rate=np.stack([np.linalg.norm(dmax,axis=0),np.linalg.norm(js[:,None]*vmax,axis=0),np.linalg.norm(vmax,axis=0)])
                fe[n,5]+=np.sum(np.sqrt(pad[e,:,n,None]*delta)*rate,axis=0)
    fe[:,6]=3e-9*ab+TINY
    out.mkdir(parents=True,exist_ok=True);dest=out/(side+'-two-physical-source-on-eight.npz')
    np.savez_compressed(dest,first=lo,end=hi,signed=c,radii=fe*UP+TINY,heightSup=upperV,
                       parameters=np.load(f('parameters.npy'),allow_pickle=False),names=NAMES)
    print('TWO_TRUE_SOURCES_ON_EIGHT_HALF',side,sha(dest),c.tolist(),fe.sum(axis=1).tolist(),flush=True)

def combine(path,out):
    z=[np.load(next(path.rglob(side+'-two-physical-source-on-eight.npz')),allow_pickle=False) for side in ('south','north')]
    s,n=z
    if s['first']!=0 or s['end']!=n['first'] or n['end']!=4119 or list(s['names'])!=list(n['names']) or not np.array_equal(s['parameters'],n['parameters']):raise ValueError('inconsistent two directions')
    c=s['signed']+n['signed'];f=(s['radii']+n['radii'])*UP+TINY
    sup=np.maximum(s['heightSup'],n['heightSup'])
    f[:,2]=np.minimum(f[:,2],np.asarray(POT)[:,None]*sup)*UP+TINY
    e=(f.sum(axis=1)+1e-13*(abs(s['signed'])+abs(n['signed'])))*UP+TINY
    result=dict(names=NAMES,center=c.tolist(),radius=e.tolist(),parts=f.tolist(),
                order=['physical signed model arithmetic','two true fluxes','true value',
                       'both genuine cap conormals','true root positions','constant extensions','floating assembly'],
                parameters=s['parameters'].tolist())
    out.mkdir(parents=True,exist_ok=True);dest=out/'complete-true-scalar-material-actions.json'
    dest.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('TRUE_ORIGINAL_SCALAR_ACTIONS_ON_EIGHT',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1]=='combine':combine(Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        p=argparse.ArgumentParser()
        for k in ('fields','loads','source','out'):p.add_argument(k,type=Path)
        unit_fields(**vars(p.parse_args()))
