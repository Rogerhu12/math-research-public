"""Signed two-foot mean designs on all 355 continuous material meridians.

The stored row is a reference calculation. The cap and gauge blocks of the
augmented transpose, and the comparison to the actual R607 mean, are separate.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from numpy.polynomial.polynomial import polyval

from material_terminal_load_budget import radial_file
from material_terminal_moments import Bank
from r596_refined_compact_control import DensityMoments


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def only(root, name):
    paths = list(root.rglob(name))
    if len(paths) != 1:
        raise ValueError(f"expected one {name}, found {len(paths)}")
    return paths[0]


def location(grid, x):
    i = int(np.searchsorted(grid, x, side="right") - 1)
    if not 0 <= i < len(grid) - 1:
        raise ValueError("time outside the certified material cells")
    return i


def pulse(t, north, moments):
    h, width, start, L = 1/64, 1/32, 1/16, 7/32
    a = (north-t)/h - (start+L*np.array([0,1,3,4]))
    if a[0]<=0 or a[-1]>=width:
        return 0.,0.,0.
    m = np.asarray(moments.evaluate(np.clip(a/width,0,1)),dtype=float)
    jump=np.array([1.,-2.,2.,-1.])
    return h*h/2*(jump@(m[:,0]*a*a-2*width*a*m[:,1]+width**2*m[:,2])), -h*(jump@(m[:,0]*a-width*m[:,1])), jump@m[:,0]


def design(o):
    chart = only(o.inputs, "graded-physical-charts.npz")
    metric = only(o.inputs, "all-clock.ndjson")
    if digest(chart) != "d3cd50b4da1bb4b886fbec59c02adcc21055b4b4b2ddcee01c73602ec1407186":
        raise ValueError("changed terminal characteristic")
    if digest(metric) != "279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a":
        raise ValueError("changed conformal clock")
    arc = np.load(chart)
    ts, up, sl, sr = [arc[k] for k in ("nodes", "p", "l", "r")]
    if up.shape != (8768,257) or sl.shape != sr.shape or sl.shape != (8767,257):
        raise ValueError("incomplete characteristic spline")
    clocks = sorted(map(json.loads, metric.read_text().splitlines()),key=lambda a:a["l"])
    cm = np.array([a["l"] for a in clocks]+[clocks[-1]["r"]])
    if any(a["r"]!=b["l"] for a,b in zip(clocks,clocks[1:])):
        raise ValueError("incomplete true clock")
    data=o.inputs/"banks"
    B = Bank(list(data.rglob("rows.bin")),data/"ritz-clock.json",data/"directional-head.json")
    rk = B.clock
    cg = np.r_[rk[:,0],rk[-1,1]]
    cb = np.r_[B.starts,B.rows[-1][0][1]]
    rd = radial_file(only(o.inputs,"penalties.bin"))
    nodes = np.r_[rd[:,0],rd[-1,1]]
    if len(nodes)!=4120 or not np.all(np.diff(nodes)>0):
        raise ValueError("different material grid")
    label = json.loads(o.label.read_text())["phase"]["physicalOutputLabel"]
    if len(label)!=76 or abs(label[0]-.03590218570468831)>1e-15:
        raise ValueError("unexpected northern physical polynomial")
    # Evaluate the fixed reference northern polynomial derivative in X=3 theta.
    k=np.arange(1,len(label)+1)
    dl = np.r_[1.,3*k*label]
    sample = np.arange(o.angular)*2*np.pi/o.angular
    fourier = np.arange(709)
    kept = np.arange(355)
    uorder = np.arange(257)
    def physical(z):
        return np.fft.irfft(z,n=o.angular,axis=-1)*o.angular
    cuts = np.unique(np.r_[ts,cb[(cb>ts[0])&(cb<ts[-1])],cm[(cm>ts[0])&(cm<ts[-1])],
                          cg[(cg>ts[0])&(cg<ts[-1])],nodes[(nodes>ts[0])&(nodes<ts[-1])]])
    xg,wg=leggauss(o.gauss)
    bd=np.zeros((4119,7,355))
    eta=0.; direct=0.
    moments=DensityMoments()
    held=np.array([2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523])
    pulseA=np.polynomial.chebyshev.chebval(np.cos(sample),held)
    pulseAt=sum(-3*j*held[j]*np.sin(j*sample) for j in range(1,4))
    extrema=[np.inf,-np.inf,np.inf,-np.inf]
    prev=-1
    for l,r in zip(cuts[:-1],cuts[1:]):
        mid=l+(r-l)/2
        # Tiny slivers may have no binary64 interior; use their left endpoint.
        i,ib,im,ic,ip=[location(grid,l) for grid in (ts,cb,cm,cg,nodes)]
        if any(r>grid[idx+1] for grid,idx in ((ts,i),(cb,ib),(cm,im),(cg,ic),(nodes,ip))):
            raise ValueError("a common cell crosses a source boundary")
        if ib!=prev:
            cc=B.data(ib)
            sym=cc[:,[0,1,2,4,6],:].astype(complex)
            sym[:,1]*=-1j
            syms=physical(np.concatenate((sym,(cc[:,4:5,:]*(3j*fourier))[...,:]),axis=1))
            prev=ib
        mt=clocks[im]
        kc=np.mean(mt["k"],axis=1)
        lw=np.mean(mt["lw"],axis=1)
        for z,gw in zip(xg,wg):
            rel=lambda gg,j: ((l-gg[j])+(r-gg[j+1])+(r-l)*z)/(gg[j+1]-gg[j])
            hts=ts[i+1]-ts[i]
            v=(1+rel(ts,i))*.5
            U=(1-v)**2*((1+2*v)*up[i]+hts*v*sl[i])+v*v*((3-2*v)*up[i+1]+hts*(v-1)*sr[i])
            g=sample+physical(U)
            dg=1+physical(1j*uorder*U)
            H=np.polynomial.chebyshev.chebval(np.cos(g),dl)
            lam=(3*H*dg)**2/(3*np.pi)  # both reflected feet, normalized cycles
            extrema=[min(extrema[0],float(np.min(dg))),max(extrema[1],float(np.max(dg))),
                     min(extrema[2],float(np.min(H))),max(extrema[3],float(np.max(H)))]
            y=rel(cb,ib)
            D,S,G,Z,T,Zth=((syms[3]*y+syms[2])*y+syms[1])*y+syms[0]
            W=1/Z**2
            J=-Z**3
            C,M,X=D/J,-S/J,G/J
            # W_theta/2=-p M-a C and bank[6]=-J(p C-a M).
            # W=Z^-2, hence -W_theta/2=Z_theta/Z^3.
            dden=C*C+M*M
            p=(C*(-T/J)+M*(Zth/Z**3))/dden
            a=(-M*(-T/J)+C*(Zth/Z**3))/dden
            ym=rel(cm,im);w=np.exp(polyval(ym,lw));ks=polyval(ym,kc)
            n=np.sqrt(max(1e-18,-ks))
            u=polyval(ym,np.arange(1,len(lw))*lw[1:])*2/(cm[im+1]-cm[im])
            t=n*np.sqrt(W)/w
            c=(-M+t)/C
            b0=lam*t/(W*C)
            bp=lam*(-c*u-t*p/W)/(w*w*C)
            ba=lam*(-u*X/C-t*c*p/W)/(w*w*C)
            ft=np.fft.rfft(np.array((bp,b0,ba)),axis=1)[:,:355]/o.angular
            P=ft[0].real
            V=ft[1].real+3*kept*ft[2].imag
            xx=rel(nodes,ip);hn=nodes[ip+1]-nodes[ip]
            pol=legvander(np.array([xx]),6)[0]
            f=np.r_[(1-xx)/2,(1+xx)/2,(pol[2:]-pol[:-2])/(2*np.arange(2,7)-1)]
            df=np.r_[-1.,1.,2*pol[1:6]]/hn
            wt=(r-l)*gw/2
            bd[ip]+=wt*(df[:,None]*P+f[:,None]*V)
            e=rel(cg,ic);row=rk[ic]
            g0=polyval(e,row[7:10])/16
            gp=polyval(e,row[3:6])/16
            gpp=(row[4]+2*e*row[5])*2/(16*(cg[ic+1]-cg[ic]))
            def metric_column(g0,gp,gpp):
                dM=-2*g0*M-gp*a/(w*w)
                dC=-2*g0*(C+1)+gp*p/(w*w)
                dt=t*(-g0+g0*(p*p+a*a)/(w*w*W))+gpp*np.sqrt(W)/(2*w*n)
                return lam*(-dM-c*dC+dt)/C
            eta+=wt*np.mean(metric_column(g0,gp,gpp))
            d,dp,dpp=pulse(mid+z*(r-l)/2,ts[-1],moments)
            if d or dp or dpp:
                direct+=wt*np.mean(metric_column(d,dp,dpp)+(d*b0+dp*bp)*pulseA+d*ba*pulseAt)
    if not (0<extrema[0]<=extrema[1] and .8<extrema[2]<=extrema[3]<1.2):
        raise ArithmeticError("real characteristic or reference label folded")
    o.out.mkdir(parents=True,exist_ok=True)
    np.save(o.out/"phase-body.npy",bd,allow_pickle=False)
    np.save(o.out/"nodes.npy",nodes,allow_pickle=False)
    result=dict(cells=len(cuts)-1,chartSHA=digest(chart),shape=list(bd.shape),
                eta16=eta,kappa=0.,directXi=direct,angular=o.angular,quadrature=o.gauss,
                extrema=extrema,bodySHA=digest(o.out/"phase-body.npy"),
                nodeSHA=digest(o.out/"nodes.npy"),scope="signed R497 center and 76-term northern label; root and coefficient errors pending")
    (o.out/"phase-row.json").write_text(json.dumps(result)+"\n")
    print(json.dumps(result),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("inputs","label","out"):
        p.add_argument("--"+name,required=True,type=Path)
    p.add_argument("--angular",type=int,default=2048)
    p.add_argument("--gauss",type=int,default=4)
    design(p.parse_args())
