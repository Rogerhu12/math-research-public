"""Natural B energy and generalized torque on a prescribed q151 two-clamp preload."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
from scipy.fft import dct
from q151_geometry import Q151Geometry
from q151_ritz import D, DC, E, L, NU, R, T, components, forms
from held_preload_path import blend, mask

WIDTH = .05
DEG = np.arange(0.,91.,5.)


def gauss(breaks, order):
    z,w=np.polynomial.legendre.leggauss(order)
    h=np.diff(breaks)/2
    return ((breaks[:-1]+h)[:,None]+h[:,None]*z).ravel(),(h[:,None]*w).ravel()


def reference(yb, rw, n):
    a,b,_,jac=forms(yb)
    v=1/jac**2
    return a,b,(a[2]*v,-a[1]*v,a[0]*v,v),2*jac*(2*np.pi/n)*rw[:,None]


def work(y, ref):
    a0,b0,ai,area=ref
    a,b,_,_=forms(y)
    out=[]
    for t,r,C in [(a,a0,E*T/(8*(1-NU**2))),(b,b0,E*T**3/(24*(1-NU**2)))]:
        xx,xy,yy=[c-d for c,d in zip(t,r)]
        tr=ai[0]*xx+2*ai[1]*xy+ai[2]*yy
        out.append(np.sum(area*C*(tr*tr-2*(1-NU)*ai[3]*(xx*yy-xy*xy))))
    return np.asarray(out)


def run(geom, order, n):
    u=2*np.pi*np.arange(n)/n
    hi=L+DC-.1*D
    lo=hi-WIDTH*D
    bs=np.unique(np.r_[geom.rep.x, lo, hi])
    capbs=np.unique(np.r_[0.,1e-9,1e-5,np.linspace(0,R,97)])
    base=np.zeros(2)
    scale=150/geom.height
    off=np.deg2rad(DEG)
    h=1.e-4
    offsets=np.unique(np.r_[off,off-h,off+h,off-h/2,off+h/2])
    collar=np.zeros((len(offsets),2))
    at=lambda a:np.searchsorted(offsets,a)
    jet_check=np.zeros(6)
    for chart, breaks in [('shoulder',bs),('cap',capbs)]:
        q,w=gauss(breaks,order)
        for i in range(0,len(q),24):
            s=q[i:i+24]
            y0=np.array(geom.jets(chart,s,u))*scale
            yb=np.array(geom.jets(chart,s,u,reference='revolution'))*scale
            ref=reference(yb,w[i:i+24],n)
            base+=work(y0,ref)
            inc=(s>lo)&(s<hi)
            if chart!='shoulder' or not np.any(inc):
                continue
            s=s[inc]
            rest=y0[:,inc]
            natural=reference(yb[:,inc],w[i:i+24][inc],n)
            wint=mask(s,L,DC,WIDTH)
            local0=work(rest,natural)
            # In material cylindrical components the six vector jets are
            # ordinary periodic translates. Check all six against original
            # source geometry at a non-grid phase in every collar block.
            spec=np.fft.fft(components(rest,u),axis=2)
            kk=np.fft.fftfreq(n,1/n)
            def shifted(alpha):
                v=np.fft.ifft(spec*np.exp(-1j*kk*alpha)[None,None,:,None],axis=2).real
                return components(v,u,True)
            probe=np.deg2rad(31.83)
            chk=np.array(geom.jets(chart,s,u,probe))*scale
            jet_check=np.maximum(jet_check,np.max(np.abs(shifted(probe)-chk),axis=(1,2,3)))
            for j,alpha in enumerate(offsets):
                ph=rest if alpha==0 else shifted(alpha)
                collar[j]+=work(blend(rest,ph,wint),natural)-local0
    e=(base[None,:]+collar[at(off)])/1000
    vals=np.sum(collar,axis=1)/1000
    t1=(vals[at(off+h)]-vals[at(off-h)])/(2*h)
    t2=(vals[at(off+h/2)]-vals[at(off-h/2)])/h
    direct=(4*t2-t1)/3
    U=np.sum(e,axis=1)
    nr=len(U)-1
    c=dct(U,type=1)/nr
    c[[0,-1]]*=.5
    m=np.arange(len(c))*2
    def torque_spectrum(a):
        return (-np.sin(np.outer(a,m))*(m*c)[None,:]).sum(axis=1)
    aa=np.deg2rad(np.arange(0.,90.0001,.01))
    tau=torque_spectrum(aa)
    im=int(np.argmax(np.abs(tau)))
    return dict(gaussOrder=order,azimuths=n,meridionalShoulderIntervals=len(bs)-1,
                capIntervals=len(capbs)-1,baseline_Q151_Nmm=list(base),
                sourceJetCheckMaxMm=list(jet_check),torqueStepMaxDifferenceNm=float(np.max(abs(t1-t2))),
                harmonicTorqueVsDirectMaxNm=float(np.max(abs(torque_spectrum(off)-direct))),
                peakInterpolatedTorqueNm=float(tau[im]),peakInterpolatedPhaseDeg=float(np.rad2deg(aa[im])),
                rows=[dict(phase_deg=float(p),Um_J=float(a),Ub_J=float(b),U_J=float(a+b),
                           derivative_Nm=float(t)) for p,(a,b),t in zip(DEG,e,direct)])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    geom=Q151Geometry.from_cache(args.cache)
    args.out.mkdir(parents=True,exist_ok=True)
    records=[]
    for order,n in [(2,256),(4,512)]:
        row=run(geom,order,n)
        records.append(row)
        (args.out/'B_preload_phase.json').write_text(json.dumps(dict(
            natural='B, same metric and physical scale as q151 H=150 mm',
            state='q151 pointwise fixed patches; explicit X0+w(Fa-X0) transition width .05D',
            quadrature='Both hemispheres by reflection. Exact full-ring rotation invariance outside the collar. '
                       'Static micro-markers have zero strain on both fixed caps.',
            torque='External along-path derivative under prescribed material motion, fourth-order Richardson '
                   'extrapolation of centered differences of collar energy, h=1e-4 and h/2 rad. '
                   'Interpolated peak from cosine harmonics of the independent energies at 5 degree spacing.',
            levels=records),indent=2)+'\n')
        print('LEVEL',order,n,row['rows'][0],row['rows'][-1],row['peakInterpolatedTorqueNm'],flush=True)
    with (args.out/'B_preload_phase.csv').open('w',newline='') as f:
        names=['gauss','angles',*records[0]['rows'][0]]
        writer=csv.DictWriter(f,fieldnames=names)
        writer.writeheader()
        for rec in records:
            for row in rec['rows']:
                writer.writerow(dict(gauss=rec['gaussOrder'],angles=rec['azimuths'],**row))


if __name__=='__main__':main()
