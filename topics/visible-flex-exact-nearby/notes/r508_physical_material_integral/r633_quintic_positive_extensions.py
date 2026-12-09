"""Build two explicit closed-surface C2 waves with all four physical turning heights."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

from r623_native_reference_material_defects import only
from r623_north_two_complete_high_trials import NORTH,SOUTH
from r623_remote_positive_trials import INPUT,FACE,CUT
from r633_conforming_negative_waves import LD,UP,ROUND,TINY,JETS


def filehash(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle,'sha256').hexdigest()


OLD={'south':'fb078f80f8c2c195afdf0842a7de8d1510eeff63fd52795f17853c0bed13d5a2',
     'north':'ba5cfc88cd9d307da96361cb9035f457f4eaebf9ca80e6162a52b4d9a2fccad8'}


def p4_end(y,h,right):
    # Endpoint L,R plus the three integrated Legendre shapes (P_d-P_(d-2))/(2d-1).
    # Their physical derivatives are 2P_(d-1)/h and 4P'_(d-1)/h².
    x=LD(1 if right else -1)
    y=y.astype(LD,copy=False)
    v=y[int(right)].copy()
    d=(y[1]-y[0]+2*sum(x**(j-1)*y[j] for j in (2,3,4)))/h
    a=2*sum(j*(j-1)*x**j*y[j] for j in (2,3,4))/h**2
    m=np.sum(abs(y),axis=0)
    return [v,d,a],[ROUND*m,15*ROUND*m/h,50*ROUND*m/h**2]


def controls(left,right,lr,rr,h):
    # Exact degree-five Bernstein definition from common value, physical slope
    # and physical second derivative. Inputs can also be paired interval radii.
    b=[];rad=[]
    for data,errors,sgn in ((left,lr,1),(right,rr,-1)):
        v,d,a=data;ev,ed,ea=errors
        z=sgn*h*d/5;w=h*h*a/20
        ez=h*ed/5+ROUND*abs(z);ew=h*h*ea/20+ROUND*abs(w)
        mag=abs(v)+2*abs(z)+abs(w)
        part=[v,v+z,v+2*z+w]
        err=[ev,ev+ez+ROUND*mag,ev+2*ez+ew+ROUND*mag]
        if sgn<0:part=part[::-1];err=err[::-1]
        b.extend(part);rad.extend(err)
    return np.asarray(b),np.asarray(rad)*UP+TINY


def costs(b,rad,omega,h):
    mx=abs(b)+rad
    db=np.diff(b,axis=0)
    er=rad[1:]+rad[:-1]+ROUND*(mx[1:]+mx[:-1])+TINY
    da=(abs(db)+er)*5/h
    dda=(abs(np.diff(db,axis=0))+er[1:]+er[:-1]+ROUND*(abs(db[1:])+abs(db[:-1])))*20/h**2
    weighted=mx*omega
    sq=[h/6*np.sum(mx**2,axis=(0,1)),h/6*np.sum(weighted**2,axis=(0,1)),
        h/5*np.sum(da**2,axis=(0,1))]
    mass=np.full_like(omega,LD('1.414213562373096'));mass[0]=1
    peak=[np.max(np.sum(z*mass,axis=1),axis=0) for z in
          (mx,weighted,weighted*omega,da,da*omega,dda)]
    return np.asarray(sq)*UP+TINY,np.asarray(peak)*UP+TINY


def build(base,side,out):
    north=side=='north';model=NORTH if north else SOUTH
    orig=only(base,f'{side}-two-complete-high-trials.npz',OLD[side])
    with np.load(orig,allow_pickle=False) as f:
        nodes=f['nodes'];ms=f['modes'];y=f['coefficients'];target=f['root']
    if not np.array_equal(nodes,model.mesh()) or not np.array_equal(ms,np.arange(model.count+48)):
        raise ValueError('incompatible positive wing')
    if not np.array_equal(y[:-1,1],y[1:,0]) or not np.array_equal(y[0 if north else -1,0 if north else 1],target):
        raise ValueError('nonconforming original model')
    t=only(base,'two-negative-material-loads.npz',INPUT)
    with np.load(t,allow_pickle=False) as f:
        physical=[f[d+'_'+side[0]][:,0] for d in ('sn','ns')]
    inc=int(north);amp=float(physical[inc][355])
    if np.count_nonzero(physical[inc])!=1 or not .0009389<amp<.0009391:
        raise ValueError('wrong incident trace or physical convention')
    root=np.zeros((len(ms),2))
    for i,row in enumerate(physical):
        if len(row)>len(ms):
            if np.any(row[len(ms):]):raise ValueError('nonzero modes outside the wing model')
            row=row[:len(ms)]
        root[:len(row),i]=row
    if not np.array_equal(target[:,0],root[:,1-inc]) or not np.array_equal(target[:,1]*amp,root[:,inc]):
        raise ValueError('negative and positive turning heights differ')
    if not north:
        y=y[:,:,:,::-1]
    # Select an exact dyadic normalization from the original P7 cap launch.
    # Rounding during multiplication defines the new literal P4 input, distinct
    # from any normalized Poisson solution in the R633 energy comparison.
    y=y.copy()
    y[:,:,:,inc]*=amp
    if not np.array_equal(y[0 if north else -1,0 if north else 1],root):
        raise ValueError('failed literal incident normalization')
    h=np.diff(nodes.astype(LD));n=len(h);m=len(ms)
    jets=np.zeros((n+1,3,m,2),dtype=float)
    jets[0,0]=y[0,0]
    jets[1:,0]=y[:,1]
    for i in range(1,n):
        left,_=p4_end(y[i-1],h[i-1],True)
        right,_=p4_end(y[i],h[i],False)
        jets[i,1]=(left[1]+right[1])/2
        jets[i,2]=(left[2]+right[2])/2
    cut=-1 if north else 0;face=0 if north else -1
    oldcut=jets[cut,0].copy()
    jets[cut]=0
    if not np.array_equal(jets[face,0],root) or np.any(jets[face,1:]) or np.any(jets[cut]):
        raise ValueError('incorrect turn or polar seam')
    omega=3*ms[:,None].astype(LD)
    sq=np.zeros((3,2),dtype=LD);change=sq.copy();peak=np.zeros((6,2),dtype=LD)
    for i,dt in enumerate(h):
        l=jets[i].astype(LD);r=jets[i+1].astype(LD);zero=np.zeros_like(l)
        if not np.isfinite(l).all() or not np.isfinite(r).all():raise ArithmeticError('invalid nodal row')
        b,br=controls(l,r,zero,zero,dt);energy,strong=costs(b,br,omega,dt)
        sq+=energy;peak=np.maximum(peak,strong)
        a,ar=p4_end(y[i],dt,False);c,cr=p4_end(y[i],dt,True)
        dl=l-np.asarray(a);dr=r-np.asarray(c)
        ar=np.asarray(ar)+ROUND*(abs(l)+np.abs(a));cr=np.asarray(cr)+ROUND*(abs(r)+np.abs(c))
        be,ber=controls(dl,dr,ar,cr,dt)
        ce,_=costs(be,ber,omega,dt);change+=ce
    # Cross the complete fixed-face/true-turn bracket with precisely this
    # height and zero radial jets. Both possible bracket endpoints are fixed.
    from r607_negative_wave_trials import NORTH as nroot,SOUTH as sroot
    edge=nroot[0] if north else sroot[1]
    width=abs(LD(edge)-LD(FACE[side]))*UP+TINY
    if width>LD('7e-12'):raise ValueError('unpriced full turning window')
    sq[0]+=width*np.sum(root.astype(LD)**2,axis=0)
    sq[1]+=width*np.sum((root.astype(LD)*omega)**2,axis=0)
    out.mkdir(exist_ok=True,parents=True)
    p=out/f'{side}-quintic-wing-node-jets.npz'
    np.savez_compressed(p,nodes=nodes,modes=ms,physicalJets=jets,
                        columns=['forward','reverse'],slots=['height','physical slope','physical second derivative'])
    result=dict(side=side,sourceSHA=OLD[side],traceSHA=INPUT,memberSHA=filehash(p),
                edge=float(edge),positiveFace=float(FACE[side]),padLength=float(width),
                originalCutNorm=np.linalg.norm(oldcut,axis=0).tolist(),rootNorm=np.linalg.norm(root,axis=0).tolist(),
                h1=np.asarray(np.sqrt(sq.sum(axis=0)*UP),dtype=float).tolist(),
                p4ChangeH1=np.asarray(np.sqrt(change.sum(axis=0)*UP),dtype=float).tolist(),
                strong=dict(zip(JETS,np.asarray(peak*UP,dtype=float).tolist())))
    p=out/f'{side}-quintic-wing-bounds.json'
    p.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+'\n')
    print('WHOLE_QUINTIC_WING',json.dumps(result,sort_keys=True),filehash(p),flush=True)


def main(base,out):
    for side in ('south','north'):
        build(base,side,out)


if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
