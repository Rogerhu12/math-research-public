"""Certify the coefficient change on a frozen full angular endpoint trial."""
import json
import math
import numpy as np
from material_terminal_lift_residual import Ball,EPS,Energy,read,design,coercivity

def norm_upper(A):
    # Both Schur row sums include absolute values before cancellation.
    M=np.abs(A.c)+A.r
    row=np.max(np.sum(M,axis=1));col=np.max(np.sum(M,axis=0))
    return math.sqrt(float(row*col))*(1+(sum(M.shape)+12)*EPS)+1e-147

def gram_upper(mats,weights):
    # Accumulate squared column inner products and bound the total rounding
    # in operator norm. A maximum row sum then encloses the largest eigenvalue.
    n,k=mats[0].c.shape;G=np.zeros((k,k));err=0.
    for x,w in zip(mats,weights):
        y=x.c*w;z=y.T@y;nom=norm_upper(Ball(y))
        rad=norm_upper(Ball(np.broadcast_to(x.r,x.c.shape)*abs(w)))+(3*EPS)*nom+1e-148
        err+=(2*nom+rad)*rad+((n+8)*EPS)*norm_upper(Ball(abs(y)))**2
        err+=(3*EPS)*(norm_upper(Ball(G))+norm_upper(Ball(z)))
        G+=z
    return math.sqrt(max(0.,float(np.max(np.sum(np.abs(G),axis=1)))*(1+(k+12)*EPS)
                            +err*(1+40*len(mats)*EPS)))+1e-145

def charge(cells,E,p,local,U=None):
    L,R=cells[0][0],cells[-1][1];h=Ball(R)-L;n=E.m+1
    if U is None:U=design(cells,E,p,0,-1,True)
    der=[(b-a)*p/h for a,b in zip(U,U[1:])]
    w=np.where(np.arange(n),np.sqrt(.5),1.)[:,None]
    f=3*np.arange(n)[:,None]
    # Integral Jensen, using the exact Bernstein masses 1/(p+1).
    # Charge both square-root weights as rounded. The comparison theorem
    # only requires the larger of the resulting directed energy bounds.
    def energy(A,angular=False):
        W=w*f if angular else w
        size=len(A)
        return gram_upper(A,[W/math.sqrt(size)]*size)*(1+20*EPS)
    dv=energy(der);av=energy(U,True);vv=energy(U)
    ce=np.max([np.array(v[2][:4])+local(v[0],v[1]) for v in cells],axis=0)*(1+16*EPS)
    direct=h.mag()*(ce[0]*dv*dv+2*ce[1]*dv*av+ce[2]*av*av+ce[3]*vv*vv)*(1+45*EPS)+1e-147
    t=h.mag()/3.14159265358979;omega=3*E.m*t
    bank=np.max([v[2][:4] for v in cells],axis=0)
    return dict(p=p,interval=[L,R],columns=2*n,trialRootMeanSquares=[dv,av,vv],coefficientCost=direct,
                bankConeSubtraction=float(bank[0]+2*omega*bank[1]+omega**2*bank[2]+t*t*bank[3])*(1+30*EPS)+1e-14)

def local_table(path):
    import json,hashlib
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!='eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0':
        raise ValueError('different locked state')
    rows=np.array([json.loads(x) for x in raw.splitlines()])
    return lambda l,r:np.max(rows[(rows[:,0]<r)&(rows[:,1]>l),2:6],axis=0)

if __name__=='__main__':
    import argparse
    from pathlib import Path
    a=argparse.ArgumentParser();a.add_argument('bank',type=Path);a.add_argument('local',type=Path)
    a.add_argument('--m',type=int,default=354);a.add_argument('--degree',type=int,default=6)
    z=a.parse_args();print(json.dumps(charge(read(z.bank),Energy(z.m),z.degree,local_table(z.local))))
