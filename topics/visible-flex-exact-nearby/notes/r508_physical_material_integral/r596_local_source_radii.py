"""Local physical angular moment radii for the signed reference source."""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from r596_signed_force_model_error import read
from r508_material_scalar import Ball

def run(root,band):
    j,rows,_=read(root,band)
    node=next(root.rglob('nodes.npy'))
    with node.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()=='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
    nodes=np.load(node)
    q=np.zeros((len(nodes)-1,len(j)))
    amin=[];amax=[];pos=0
    for k,(left,right) in enumerate(zip(nodes[:-1],nodes[1:])):
        a=left;vmin=np.full(len(j),np.inf);vmax=np.zeros(len(j))
        while a<right:
            lo,hi,c=rows[pos];b=min(right,hi);assert lo<=a<b<=hi
            r=c[:,9]
            q[k]+=(Ball(b)-a).mag()*r**2*(1+2e-12)+1e-170
            vmin=np.minimum(vmin,r);vmax=np.maximum(vmax,r)
            a=b
            if a==hi:pos+=1
        amin.append(float(vmin.min()));amax.append(float(vmax.max()))
    assert pos==len(rows)
    q=q*(1+2e-10)+1e-150
    out=root/('signed-q-integrals-'+band+'.npz')
    np.savez(out,order=j,nodes=nodes,q2=q)
    m=np.where(j,.5,1.)
    agg=np.sqrt(np.sum(q/(m*(1+9*j*j))))*(1+3e-11)
    print('R596_LOCAL_FORCE_RADII',json.dumps(dict(band=band,first=int(j[0]),last=int(j[-1]),aggregate=float(agg),sha=hashlib.sha256(out.read_bytes()).hexdigest(),
       note='q2[element,j] bounds the integral of squared weak-cosine moment error; p is identically zero')),flush=True)

if __name__=='__main__':run(Path(sys.argv[1]),sys.argv[2])
