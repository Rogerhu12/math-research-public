"""Bound the exact radial H-minus-one norm of each stored high Fourier load."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import solve_banded

from r508_material_scalar import Ball
from r596_selected_meridian_adjoint import gauss10


def read_rows(folder):
    rows = []
    for file in folder.rglob('force-*.json'):
        clock = json.loads(file.read_text())
        coefficients = np.memmap(file.with_suffix('.bin'), dtype='<f8', mode='r')
        assert coefficients.size == len(clock)*308*10
        rows.extend((r[0], r[1], c) for r,c in zip(clock, coefficients.reshape(-1,308,10)))
    rows.sort(key=lambda item: item[0])
    assert len(rows) == 11906 and all(a[1] == b[0] for a,b in zip(rows,rows[1:]))
    edges = np.array([r[0] for r in rows] + [rows[-1][1]])
    data = np.stack([r[2] for r in rows])
    assert np.isfinite(data).all() and np.all(data[:,:,9]>=0)
    return edges,data


def design(edges,data,omega):
    h = np.diff(edges)[:,None]
    f = sum(data[:,:,k]/(k+1) for k in range(0,9,2))
    xf = sum(data[:,:,k]/(k+2) for k in range(1,9,2))
    mass = 1/h+h*omega/3
    off = -1/h+h*omega/6
    rhs = np.zeros((len(edges),len(omega)))
    rhs[:-1] += h*(f-xf)/2
    rhs[1:] += h*(f+xf)/2
    y=np.zeros_like(rhs)
    for j in range(len(omega)):
        band=np.zeros((3,len(edges)))
        band[1,1:] += mass[:,j]
        band[1,:-1] += mass[:,j]
        band[0,1:] = band[2,:-1] = off[:,j]
        y[:,j]=solve_banded((1,1),band,rhs[:,j],check_finite=False)
    dy=(y[1:]-y[:-1])/h
    l=dy-h*(omega*(2*y[:-1]+y[1:])/6-(f-xf)/2)
    r=dy+h*(omega*(y[:-1]+2*y[1:])/6-(f+xf)/2)
    p=np.zeros_like(y)
    p[1:-1]=(r[:-1]+l[1:])/2
    assert np.isfinite(y).all() and np.isfinite(p).all()
    return y,p


def run(folder):
    edges,data=read_rows(folder)
    omega=1+9*np.arange(47,355)**2
    y,p=design(edges,data,omega)
    t,w=gauss10()
    t=Ball(t.c.ravel()[:,None,None],t.r.ravel()[:,None,None])
    w=Ball(w.c.ravel()[:,None,None],w.r.ravel()[:,None,None])
    moments=[0. if k%2 else 1/(k+1) for k in range(9)]
    norm=np.zeros(308)
    for left in range(0,len(data),32):
        end=min(left+32,len(data))
        s=slice(left,end);r=slice(left+1,end+1)
        h=Ball(edges[r,None])-edges[s,None]
        dp=Ball(p[r])-p[s]
        dym=Ball(omega)*(Ball(y[r])-y[s])/2
        c=data[s,:,:9]
        fav=Ball(c[:,:,0])
        for k in range(2,9,2):
            fav=fav+Ball(c[:,:,k])/(k+1)
        # Integral of x^k - mean(x^k) starting from -1. Both endpoints vanish.
        powers=[Ball(np.ones((1,1,1)))]
        for k in range(9):
            powers.append(powers[-1]*t)
        primitive=Ball(np.zeros(c.shape[:2]))
        for k in range(1,9):
            b=(powers[k+1]-(-1)**(k+1))/(k+1)
            if k%2==0:
                b=b-(t+1)/(k+1)
            ck=(dym-Ball(c[:,:,k])) if k==1 else -Ball(c[:,:,k])
            primitive=primitive+ck*b
        flux=Ball(p[s])+(t+1)*dp/2+primitive*h/2
        value=fav+dp/h+dym*t
        # Minkowski for the value component on a cell. The error need not be polynomial.
        pf=((flux*flux*w).sum(axis=0)/2).mag()
        vf=((value*value*w).sum(axis=0)/2).mag()
        upper=(pf+(np.sqrt(vf)*(1+2e-14)+data[s,:,9]+1e-160)**2/omega)
        norm+=np.sum(2*h.mag()*upper,axis=0)*(1+2e-12)+1e-190
    norm=norm*(1+4e-12)+1e-155
    thresholds=[47,64,80,105,129,160,200,257,300,333,350]
    bands={j:float(np.sqrt(norm[j-47:].sum())*(1+2e-12)+1e-155) for j in thresholds}
    np.save(folder/'per-mode-source-squares.npy',norm)
    print('R596_PHYSICAL_FORCE_DUAL',json.dumps(bands),flush=True)

if __name__=='__main__':
    run(Path(sys.argv[1]))
