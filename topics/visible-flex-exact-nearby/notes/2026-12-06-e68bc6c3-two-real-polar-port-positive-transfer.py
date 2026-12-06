"""Whole material spectra at two different cap boundaries for a positive middle band.
All numerical output is floating. The tridiagonal map solves the exact linearization
at the rotational reference q=sqrt(1-u^2), P=0 for the stated radial metric.
The nonlinear input fields are measured on the same fixed material-angle grid.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar


def read_port(path):
    port = json.loads(Path(path).read_text())
    q, p = np.array(port["q"]), np.array(port["p"])
    n = len(q)
    assert q.shape == p.shape and n % 2 == 0 and min(q) > 0
    c = np.fft.rfft(q) / n
    d = np.fft.rfft(p) / n
    amp_q, amp_y = 2*c[1:-1], 2j*d[1:-1]
    j = np.arange(1, len(amp_q)+1)
    C = np.sum(np.real(amp_y*np.conj(amp_q)) / (8*j))
    var = np.sum(abs(amp_y)**2 / (32*j*j))
    return dict(w=port["w0"], u=port["u0"], k=port["k0"], q=q, p=p,
                qh=amp_q, yh=amp_y, qbar=float(c[0].real),
                J=float(C+port["u0"]*var/2), nyq=float(abs(c[-1])+abs(d[-1])),
                axis=port["info"]["ax"])


def radial(lower, upper, kL, kR, peak, power, cells, skew=0):
    x = (np.arange(cells)+0.5) / cells
    k = kL*(1-x) + kR*x + peak*np.sin(np.pi*x)**power*np.exp(skew*(2*x-1))
    T = (lower["u"]+upper["u"]) / np.mean(k)
    dt = T/cells
    un = np.r_[lower["u"], lower["u"]-dt*np.cumsum(k)]
    u = (un[1:]+un[:-1])/2
    logw = np.r_[0, dt*np.cumsum(u)]
    w = lower["w"]*np.exp((logw[1:]+logw[:-1])/2)
    return dict(k=k, u=u, w=w, dt=dt, T=T, wEnd=lower["w"]*np.exp(logw[-1]),
                wMax=lower["w"]*np.exp(np.max(logw)), uNodes=un, logw=logw)


def schur(rad, modes, lower, upper):
    # z=qrot*delta Q, h=w*i*delta P for positive complex material frequencies.
    # The frozen mid-cell system z'=m*qrot*h/w, h'=m*wk*z/qrot^3 has an exact
    # positive two-boundary map. Eliminate internal z, avoiding growing exponentials.
    k, u, w = rad["k"], rad["u"], rad["w"]
    qrot = np.sqrt(1-u*u)
    ab = 4*modes[:,None]*rad["dt"]*np.sqrt(k)/qrot
    Z = w*np.sqrt(k)/qrot**2
    neg = np.exp(-ab)
    den = -np.expm1(-2*ab)
    co = Z*(1+neg*neg)/den
    cs = Z*2*neg/den
    left = co[:,0].copy()
    right = co[:,0].copy()
    off = cs[:,0].copy()
    for i in range(1,len(u)):
        pivot = right+co[:,i]
        left -= off*off/pivot
        right = co[:,i]-cs[:,i]**2/pivot
        off = off*cs[:,i]/pivot
    a = np.sqrt(1-lower["u"]**2)
    b = np.sqrt(1-upper["u"]**2)
    w0, w1 = lower["w"], rad["wEnd"]
    return -left*a/w0, off*b/w0, -off*a/w1, right*b/w1


def positive_axis_intervals(lower, upper, rad, swap, shape_limit, pole_height):
    # Each reflection-aligned meridian carries at least d(beta)/L of arclength.
    length=float(np.sum(rad["w"])*rad["dt"])
    sigma=rad["wEnd"]/upper["w"]
    intervals=[]
    for i,(r0,z0,beta) in enumerate(lower["axis"]):
        r1,z1,b1=upper["axis"][1-i if swap else i]
        end=np.pi-b1
        rem=length-(end-beta)/shape_limit
        dx=sigma*r1-r0-(np.sin(end)-np.sin(beta))/shape_limit
        if rem<=0 or dx/rem<np.cos(end) or dx/rem>np.cos(beta):
            return dict(feasible=False,intervals=intervals,length=length)
        ratio=(dx/rem-np.cos(end))/(np.cos(beta)-np.cos(end))
        base=(1+sigma)*pole_height+z0+sigma*z1+(np.cos(beta)-np.cos(end))/shape_limit
        lo=base+rem*(ratio*np.sin(beta)+(1-ratio)*np.sin(end))
        hi=base+np.sqrt(max(0.,rem*rem-dx*dx))
        intervals.append([float(lo),float(hi)])
    lo=max(x[0] for x in intervals);hi=min(x[1] for x in intervals)
    return dict(feasible=bool(lo<=hi),lo=lo,hi=hi,intervals=intervals,length=length)


def two_end(lower, upper, kL=.25, kR=1.25, peak=8, power=1, cells=160, skew=0, swap=None,
            shape_limit=None, pole_height=None):
    rad=radial(lower,upper,kL,kR,peak,power,cells,skew)
    qa,ya,qb,yb=(lower["qh"],lower["yh"],upper["qh"],upper["yh"])
    j=np.arange(1,len(qa)+1)
    D00,D01,D10,D11=schur(rad,j,lower,upper)
    # Pullback (theta+delta) and reversal of outward meridians negate the upper y.
    a0,b0=D00*qa-ya,D01*qb
    a1,b1=D10*qa,D11*qb+yb
    base=np.sum(abs(a0)**2+abs(b0)**2+abs(a1)**2+abs(b1)**2)/2
    coefficients=np.conj(a0)*b0+np.conj(a1)*b1
    def objective(phi):
        return float(base+np.sum((coefficients*np.exp(1j*j*phi)).real))
    # phi=4*delta. The dense scan locates the best basin of the *entire* spectrum.
    F=np.fft.ifft(coefficients,n=max(2048,4*len(coefficients)))*max(2048,4*len(coefficients))
    fast_base=base+(F*np.exp(2j*np.pi*np.arange(len(F))/len(F))).real
    i=np.argmin(fast_base);step=2*np.pi/len(F)
    phi=minimize_scalar(objective,bounds=((i-1)*step,(i+1)*step),method="bounded",
                        options={"xatol":1.e-12}).x
    if swap is not None:phi=np.pi if swap else 0.
    phase=np.exp(1j*j*phi)
    err0=a0+b0*phase
    err1=a1+b1*phase
    sig=rad["wEnd"]/upper["w"]
    def bound(port,W,L):
        X=W*L-port["q"]
        return None if min(X)<=0 else float(np.min(W*L*(port["q"]-port["p"]**2/X)))
    return dict(cells=cells, kL=kL, kR=kR, peak=peak,power=power,skew=skew,
        time=rad["T"], wEnd=rad["wEnd"],wMax=rad["wMax"], scaleUpper=sig,
        delta=float((phi+np.pi)%(2*np.pi)-np.pi)/4,
        bothTraceRms=float(np.sqrt(max(0,objective(phi))/2)),
        lowerTraceRms=float(np.sqrt(np.sum(abs(err0)**2)/2)),
        upperTraceRms=float(np.sqrt(np.sum(abs(err1)**2)/2)),
        firstFourErrors=[[float(abs(e)) for e in v[:4]] for v in (err0,err1)],
        signedPhaseBudget=float(-lower["w"]*lower["J"]-rad["wEnd"]*upper["J"]),
        positiveKEdgeLimitsAtL6=[bound(lower,lower["w"],6),bound(upper,rad["wEnd"],6)],
        inletQMeans=[lower["qbar"],upper["qbar"]],
        realNyquist=max(lower["nyq"],upper["nyq"]),
        axisWindow=positive_axis_intervals(lower,upper,rad,swap,shape_limit,pole_height)
                   if swap is not None and shape_limit is not None and pole_height is not None else None)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lower")
    ap.add_argument("upper")
    ap.add_argument("--peak",type=float,default=8)
    ap.add_argument("--left",type=float,default=.25)
    ap.add_argument("--right",type=float,default=1.25)
    ap.add_argument("--power",type=float,default=1)
    ap.add_argument("--skew",type=float,default=0)
    ap.add_argument("--cells",type=int,default=160)
    ap.add_argument("--fixed-phase",choices=["align","swap"])
    ap.add_argument("--shape-limit",type=float,default=None)
    ap.add_argument("--lower-pole-height",type=float,default=None,help="Common unscaled pole-to-reference height for donors with identical radial core")
    args=ap.parse_args()
    print(json.dumps(two_end(read_port(args.lower),read_port(args.upper),args.left,args.right,
                             args.peak,args.power,args.cells,args.skew,
                             None if args.fixed_phase is None else args.fixed_phase=="swap",
                             args.shape_limit,args.lower_pole_height),indent=2))

