"""Price a physical scalar test by an arbitrary continuous Dirichlet flux."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solveh_banded
from r508_material_scalar import Ball, EPS


def load(p):
    meta=json.loads((p/"signed.json").read_text())
    raw=(p/"row.bin").read_bytes()
    if hashlib.sha256(raw).hexdigest()!=meta["rowSha256"] or raw[:8] not in (b"HESSR001",b"HESSR046"):
        raise ValueError("changed signed test coefficients")
    n=25 if raw[:8]==b"HESSR001" else 47
    data=np.frombuffer(raw,"<f8",offset=8).reshape(-1,2+10*n)
    coeff=data[:,2:].reshape(-1,2,5,n)[:,:,:,:25]
    a=np.column_stack((data[:,:2],coeff.reshape(-1,250)))
    if len(a)!=meta["pieces"] or not np.isfinite(a).all():
        raise ValueError("invalid Taylor data")
    return meta,a


def design(a):
    h=a[:,1]-a[:,0]
    rows=a[:,2:].reshape(-1,2,5,25)
    f,g=rows[:,0,:4,:],rows[:,1,:4,:]
    fm=f[:,0]+f[:,2]/3
    gm=g[:,0]+g[:,2]/3
    xg=g[:,1]/3+g[:,3]/5
    d=np.zeros((len(h)+1,25))
    for j in range(25):
        inv=1/(1+9*j*j)
        diag=inv/h+h/3;off=-inv/h+h/6
        left=-inv*fm[:,j]+h*(gm[:,j]-xg[:,j])/2
        right=inv*fm[:,j]+h*(gm[:,j]+xg[:,j])/2
        mat=np.zeros((2,len(h)-1))
        mat[0]=diag[:-1]+diag[1:];mat[1,:-1]=off[1:-1]
        d[1:-1,j]=solveh_banded(mat,-(right[:-1]+left[1:]),lower=True)
    if not np.isfinite(d).all():
        raise ArithmeticError("invalid Dirichlet trial")
    return d


def price(a,d):
    n=len(a);width=(Ball(a[:,1])-Ball(a[:,0]))
    h=Ball(width.c[:,None],width.r[:,None])
    if not np.all(h.c>h.r) or np.any(d[[0,-1]]!=0.):
        raise ValueError("invalid time interval or nonzero end flux")
    rows=a[:,2:].reshape(-1,2,5,25)
    base=Ball(np.where(np.arange(25),.5,1.))
    def quad(data,weights,radial):
        coeff=[Ball(data[:,k]) for k in range(4)]
        dy=(Ball(d[1:])-Ball(d[:-1]))
        if radial:
            coeff[0]=coeff[0]+dy/h
        else:
            coeff[0]=coeff[0]+(Ball(d[1:])+Ball(d[:-1]))*.5
            coeff[1]=coeff[1]+dy*.5
        c=Ball(0.)
        for k in range(4):
            for m in range(k%2,4,2):
                c=c+coeff[k]*coeff[m]/(k+m+1)
        center=(c*h*weights).sum()
        er=(Ball(data[:,4])*Ball(data[:,4])*h*weights).sum()
        return (np.sqrt(max(0.,float(center.c+center.r)))+
                np.sqrt(max(0.,float(er.c+er.r))))**2
    sq=quad(rows[:,0],base/(1+9*np.arange(25)**2),True)+quad(rows[:,1],base,False)
    return (1+(80+n)*EPS)*np.sqrt(sq)+1e-143


def main(paths):
    blocks=sorted((load(p) for p in paths),key=lambda x:x[0]["first"])
    if len(blocks)!=8 or blocks[0][0]["first"]!=0 or blocks[-1][0]["end"]!=4119:
        raise ValueError("incomplete physical meridian")
    if any(a[0]["end"]!=b[0]["first"] for a,b in zip(blocks,blocks[1:])):
        raise ValueError("different physical row branches")
    if any(m["test"]!=1 or m["other"]!=1 for m,a in blocks):
        raise ValueError("wrong frozen test direction")
    arr=np.concatenate([a for m,a in blocks])
    if arr[0,0]!=0. or arr[-1,1]!=11.969690529955187 or np.any(arr[:-1,1]!=arr[1:,0]):
        raise ValueError("incomplete closed test field")
    df=design(arr);cost=price(arr,df);zero=price(arr,np.zeros_like(df))
    cut=[q for m,a in blocks for q in m["cutProjectedSquared"]]
    if [s for s,k in cut]!=[-1,1]:raise ValueError("wrong physical cap traces")
    # The R580 bounds apply to z_tau/w^2. The two old cut radii are
    # below .01832 and .009734. A factor two here also covers rounding.
    boundary=2*(np.sqrt(cut[0][1])*.01832**2*3.010e-9+np.sqrt(cut[1][1])*.009734**2*4.144e-9)
    output=dict(pieces=len(arr),mode=1,ungaugedDual=zero,dirichletDual=cost,
                cut=boundary,actualLinearFieldAction=(min(cost,zero)*4.505093e-11+boundary)*(1+1e-11),
                fluxSha256=hashlib.sha256(df.astype("<f8").tobytes()).hexdigest())
    print(json.dumps(output),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("parts",nargs="+",type=Path)
    main(p.parse_args().parts)
