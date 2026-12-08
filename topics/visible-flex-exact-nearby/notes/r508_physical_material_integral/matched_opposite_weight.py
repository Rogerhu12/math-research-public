"""Cubic weight and common-face correction for the 4096-angle opposite form."""
import bisect
import json
import math
import sys
from pathlib import Path

import numpy as np

import matched_null_chart_defects as cert
from matched_compact_condensation import load_zip
from matched_opposite_principal import selected_cells
from matched_physical_null_charts import samples


def l1(x):
    return 2*np.sum(abs(x),axis=-1)*(1+2.e-12)+1.e-26


def cubic_rates(q):
    left, mid, right=q[-1],q[16],q[0]
    v2=2*(right+left-2*mid)
    v1=right-left-v2
    s=cert.TT[8]
    # q minus its interpolating quadratic vanishes at 0, 1/2, 1.
    v3=(q[8]-left-s*(v1+s*v2))/(s*(s-.5)*(s-1))
    a=v1+.5*v3
    b=v2-1.5*v3
    guard=1.e-9*(1+max(abs(q)))
    return abs(a)+2*abs(b)+3*abs(v3)+guard, 2*abs(b)+6*abs(v3)+guard


def run(base,part,total=8):
    cert.BASE=True
    if cert.N!=4096 or cert.M!=32:raise ValueError('chart grid')
    dx=2*math.pi/4096
    arc=np.load(base/'graded-physical-charts.npz'); ts=arc['nodes']
    n=len(ts)-1; start=n*part//total; stop=n*(part+1)//total
    p=arc['p'][start:stop+1]; ls=arc['l'][start:stop]; rs=arc['r'][start:stop]
    rows=json.loads((base/'compact-runs.json').read_text())
    clock=sorted(map(json.loads,(base/'all-clock.ndjson').read_text().splitlines()),key=lambda m:m['l'])
    eb=[r[3] for r in rows]; em=[r['r'] for r in clock]
    bank=old=None
    fee=0.; faces=[]
    for i in range(start,stop):
        l,r=ts[i:i+2]; dt=r-l
        name,off,sl,sr,*_=rows[bisect.bisect_right(eb,l)]
        if not sl<=l<r<=sr:raise ValueError('bank clock')
        if bank!=name:
            material=dict(selected_cells(load_zip(base/'bank'/name),(4,)));bank=name
        if old!=(name,off):
            a,b,es,coeff=material[off]
            v=np.zeros((4,max(len(c) for c in coeff.values())))
            for t in range(4):v[t,:len(coeff[4,t])]=coeff[4,t]
            mode=np.arange(v.shape[1]); deg=np.arange(4)
            norm=l1(v); hh=sum(norm); hx=sum(l1(v*mode)); hxx=sum(l1(v*mode**2))
            fq=sum(deg*norm); fqq=sum(deg*(deg-1)*norm); fxq=sum(deg*l1(v*mode))
            fv=np.array([samples(c,4096,False) for c in v])
            fpe=sum(np.max(abs(fv-cert.grid(v)),axis=1))+2e-11*(1+hh)
            old=(name,off)
        m=clock[bisect.bisect_right(em,l)]
        if not m['l']<=l<r<=m['r']:raise ValueError('metric clock')
        q,qe,qmax=cert.metric(m,l,r)
        center=(max(q)+min(q))/2
        osc=max(abs(q-center))/(1-(3*math.pi/64)**2/2)+1.e-13
        lb=max(0.,(center-osc-qe)/1.112)
        delta=7.75e-9+(1.847e-7 if r>=6.230920331077978-.0181 and l<=6.230920331077978-.00097 else 0.)
        qe+=1.112*min(math.sqrt(delta),delta/max(lb+math.sqrt(max(0.,lb*lb-delta)),1.e-50))+2e-10*qmax+1.e-12
        dq,ddq=cubic_rates(q)
        scale=2*dt/(b-a); ht=scale*fq; htt=scale**2*fqq; hxt=scale*fxq
        xx=2*qmax*(hh*hxx+hx**2)
        tt=ddq*hh**2+4*dq*hh*ht+2*qmax*(ht**2+hh*htt)
        tx=2*dq*hh*hx+2*qmax*(ht*hx+hh*hxt)
        dh=4.8e-8+8.63*es[4]+1e-14
        ep=qe/.627+qmax*dh*(2.53+dh)+1.e-9*(1+hh**2)+qmax*fpe*(2*hh+fpe)
        kr=np.mean(m['k'],axis=1);lw=np.mean(m['lw'],axis=1)
        def qvalue(t):
            x=((t-m['l'])+(t-m['r']))/(m['r']-m['l'])
            return math.sqrt(max(0.,-np.polynomial.polynomial.polyval(x,kr)))*math.exp(-np.polynomial.polynomial.polyval(x,lw))
        ql,qr=qvalue(l),qvalue(r)
        ep+=max(abs(q[-1]-ql),abs(q[0]-qr))*hh**2
        fee+=dt*2*1.0062/.739814705*((qmax+qe)*1.726+1.e-9)*(ep+(tt+dx*dx*xx)/8+dx*tx/4)
        if i==start or i==stop-1:
            j=i-start
            lp=p[j+1]-p[j]
            A=np.stack((p[j],dt*ls[j],3*lp-dt*(2*ls[j]+rs[j]),-2*lp+dt*(ls[j]+rs[j])))
            angle=np.arange(p.shape[-1])
            dxx=sum(l1(A*angle**2))
            edge=1.97e-6+dx*dx*dxx/8
            ge=max(max(abs(np.fft.irfft(z,n=4096)*4096-cert.grid(z)))+2e-11*(1+l1(z)) for z in (p[j],p[j+1]))
            lo,hi=(edge-1.e-11,edge+ge+1.e-11)
            for t,qs,active in ((l,ql,i==start),(r,qr,i==stop-1)):
                if active:
                    y=((t-a)+(t-b))/(b-a)
                    h=((fv[3]*y+fv[2])*y+fv[1])*y+fv[0]
                    w=max(abs(qs*h*h))
                    faces.append([float(t),float(max(0.,w-1.e-10)),float(lo),float(hi),float(ep+1.e-10)])
    return dict(part=part,total=total,faces=faces,weight=float(fee*(1+2.e-8)+2.e-8))


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]),int(sys.argv[2])),sort_keys=True))
