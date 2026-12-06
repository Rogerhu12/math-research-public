"""Interior packet observation in the full two-turn optical comparison.

Input from the same physical sample as the directional finite-part observer.
The signed co-propagating coefficient is supplied independently on complete
rays. Omitted end windows, angular truncation and sampling are diagnostic.
"""
import argparse
import json
import math
from pathlib import Path
import numpy as np
from scipy.special import gammaln, jv, jvp


def smooth(x):
    u = np.clip(x, 0, 1)
    return u * u * (3 - 2 * u)


def regular_column(n, s, S):
    # At these short exterior windows the linear inverse-square Bessel
    # solution gives a regular initial column. The baseline below is
    # propagated with the same datum and subtracted at the opposite face.
    w = np.pi / S
    mu, X = n / w, w * s
    v = 1 / 6
    rc = 3 * 2**(-2/3) * math.gamma(2/3) / math.gamma(1/3)
    ratio = rc * np.exp(gammaln(mu + 5/6) - gammaln(mu + 1/6))
    den = np.sqrt(w * (2/3) * ratio * 2*np.sqrt(3))
    vals = np.zeros_like(n)
    ders = np.zeros_like(n)
    for a, multiplier in ((v, 1.), (1-v, ratio)):
        nu = a-.5
        c = multiplier * math.gamma(a+.5) * (2/mu)**nu / den
        B = jv(nu, mu * X)
        vals += c * math.sqrt(X) * B
        ders += w*c*(B/(2*math.sqrt(X)) + math.sqrt(X)*mu*jvp(nu,mu*X))
    return np.sqrt(n)*vals, ders/np.sqrt(n)


def coefficients(points, pole, cap, S, width):
    U = np.zeros((len(points),width+1))
    for a in range(pole.shape[1]):
        x = pole[:,a]
        keep = np.r_[True, np.diff(x) > 2e-13]
        f = np.interp(points,x[keep],cap[keep,a])
        U += f[:,None] * np.cos(2*np.pi*a*np.arange(width+1)/pole.shape[1])
    U /= pole.shape[1]
    return U*smooth((points/S-.005)/.01)[:,None]*smooth((.998-points/S)/.003)[:,None]


def packet(z, zz, center, width, depth, multiple=1, columns=None):
    S=(1114-3*np.sqrt(3))/1693*np.pi/3
    p=z['st'][1:-2].astype(float);v=z['pot'][1:-2].astype(float)
    # resolve both strong shoulders of this material metric
    q = np.unique(np.r_[np.linspace(.005,.90,4001*multiple),
                 np.linspace(.90,.965,1301*multiple),np.linspace(.965,.998,3301*multiple)])*S
    dt = np.diff(q)
    t = (q[1:]+q[:-1])*.5
    h=np.arange(-width,width+1)
    n=3.*(center+h)
    assert n[0]>0
    # list of distinct *signed* source filters required by these orders
    diff=(h[:,None]-h[None,:]); sep=n[:,None]-n[None,:]; sig=n[:,None]+n[None,:]
    U=coefficients(t,p,v,S,2*width)
    V=(5/36)*(np.pi/S/np.sin(np.pi*t/S))**2
    meter=np.sqrt(n[:,None]*n[None,:])
    M=len(n); eye=np.eye(M)
    use=np.arange(M) if columns is None else np.array(columns)+width
    y,b=regular_column(n,q[0],S)
    c,s=np.cos(n*q[0]),np.sin(n*q[0])
    ic=np.r_[np.diag(c*y-s*b)[:,use],np.diag(s*y+c*b)[:,use]]
    state=ic.copy()
    base=ic.copy()
    peak=0.
    for i,tm in enumerate(t):
        d=dt[i]
        e=(U[i][np.abs(diff)]+V[i]*eye)*d/(2*meter)
        co=np.cos(sep*tm)*np.sinc(sep*d/(2*np.pi))
        so=np.sin(sep*tm)*np.sinc(sep*d/(2*np.pi))
        cs=np.cos(sig*tm)*np.sinc(sig*d/(2*np.pi))
        ss=np.sin(sig*tm)*np.sinc(sig*d/(2*np.pi))
        # rotated sine/cosine variation. The time integral of the linear
        # interaction for this frozen potential is exact, including both beats.
        A=e*(ss+so);B=e*(co-cs);C=-e*(co+cs);D=-e*(ss-so)
        K=np.block([[A,B],[C,D]])
        kmax=np.max(np.sum(abs(K),axis=1))
        peak=max(peak,kmax)
        val=state.copy()
        for j in range(1,depth+1):
            val=K@val/j
            state+=val
        e0=V[i]*d/(2*n)
        ai,bi,ci,di=e0*ss.diagonal(),e0*(1-cs.diagonal()),-e0*(1+cs.diagonal()),-e0*ss.diagonal()
        fa,fb=base[:M].copy(),base[M:].copy()
        for j in range(1,depth+1):
            fa,fb=(ai[:,None]*fa+bi[:,None]*fb)/j,(ci[:,None]*fa+di[:,None]*fb)/j
            base[:M]+=fa;base[M:]+=fb
    yN,bN=regular_column(n,S-q[-1],S)
    cn,sn=np.cos(n*q[-1]),np.sin(n*q[-1])
    def north(vect):
        Y=cn[:,None]*vect[:M]+sn[:,None]*vect[M:]
        P=-sn[:,None]*vect[:M]+cn[:,None]*vect[M:]
        return bN[:,None]*Y+yN[:,None]*P
    # Change in matching row from the interior packet, before mean correction.
    delta=north(state-base)
    offs=diff[:,use]
    raw=(dt[:,None]*U*np.exp(-3j*t[:,None]*np.arange(2*width+1))).sum(axis=0)
    def expand(arr):
        a=arr[np.abs(offs)]
        return np.where(offs<0,a.conj(),a)
    req=2*width+1
    zslow=np.zeros(req,complex)
    count=min(req,len(zz))
    zslow[:count]=zz[:count]
    correction=-np.imag(np.exp(1j*n[:,None]*S)*expand(-2*zslow-raw))/(2*meter[:,use])
    full=np.diag(np.cos(n*S))[:,use]+delta+correction
    return full,delta,correction,peak


def main():
    p=argparse.ArgumentParser()
    p.add_argument('directory',type=Path)
    p.add_argument('--center',type=int,default=1120)
    p.add_argument('--band',type=int,default=8)
    p.add_argument('--multiple',type=int,default=1)
    p.add_argument('--column',action='store_true')
    args=p.parse_args()
    root=args.directory
    z=np.load(root/'opt-normal-U-256.npz')
    with open(Path(__file__).with_name('directional_observation.json')) as file:
        pair=np.array(json.load(file)['z'])
    zz=pair[:,0]+1j*pair[:,1]
    M=args.band
    F,delta,corr,peak=packet(z,zz,args.center,M,6,args.multiple,[0] if args.column else None)
    h=M;col=0 if args.column else M
    print(json.dumps(dict(center=args.center,band=M,clock=args.multiple,maxElementInteraction=peak,
       centerMatching=float(F[h,col]),diagonalTimesOrder=float(F[h,col]*args.center),
       perturbationFromInterior=float(delta[h,col]),directionalCompletion=float(corr[h,col]),
       nearColumn=(args.center*F[h-4:h+5,col]).tolist(),
       singular=([] if args.column else np.linalg.svd(F,compute_uv=False)[-4:].tolist()),
       effective=(None if args.column else float(1/np.linalg.inv(F)[h,h]))),indent=2))
if __name__=='__main__':main()
