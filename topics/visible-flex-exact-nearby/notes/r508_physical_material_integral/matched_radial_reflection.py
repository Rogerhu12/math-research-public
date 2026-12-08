"""Signed first radial reflection, transported on both complete physical characteristic maps."""
import bisect
import json
import math
import sys
from pathlib import Path

import numpy as np


ORDERS=((354,354),(355,355),(356,356),(355,354),(354,355),(356,355))
SHOULDER=.00014
ROOT=(4.671418214845624,6.230920331077978)
MID=5.45176731631273


def cis(x):
    k=np.rint(x*(2/math.pi))
    t=x-k*(math.pi/2)
    if np.max(abs(t))>.786:raise ValueError('quadrant')
    q=-t*t
    c=1/math.factorial(16);s=1/math.factorial(17)
    for h in range(7,-1,-1):
        c=c*q+1/math.factorial(2*h)
        s=s*q+1/math.factorial(2*h+1)
    return (c+1j*t*s)*np.array([1.,1j,-1.,-1j])[k.astype(np.int64)%4]


class Fourier:
    def __init__(self,n):
        self.n=n;self.x=np.arange(n)*(2*math.pi/n)
        self.roots=cis(self.x)
        self.rev=np.array([int(format(i,'0%db'%(n.bit_length()-1))[::-1],2) for i in range(n)])
    def real(self,p):
        n=self.n;h=p.shape[-1]
        a=np.zeros((*p.shape[:-1],n),complex)
        a[...,:h]=p;a[...,n-h+1:]=p[...,1:][...,::-1].conj()
        a=a[...,self.rev]
        for k in range(1,n.bit_length()):
            m=2**k;s=m//2;v=a.reshape((*p.shape[:-1],-1,m))
            l=v[...,:s].copy();r=v[...,s:]*self.roots[::n//m][:s]
            v[...,:s]=l+r;v[...,s:]=l-r
        return a.real


def discrete_coefficients(B):
    m=np.arange(B.shape[-1]); c=abs(B).max(axis=0)+2e-14*(1+abs(B).max(axis=0))
    D=3*(B[1:]-B[:-1]); DD=2*(D[1:]-D[:-1])
    dc=abs(D).max(axis=0)+2e-13*(1+c);ddc=abs(DD).max(axis=0)+8e-13*(1+c)
    l2=lambda y:math.sqrt(2*np.sum(y*y))*(1+1e-11)+1e-12
    j2=math.sqrt(1+l2(m*c)**2)+1e-10
    pmax=2*l2(dc)*j2
    pt=2*(l2(ddc)*j2+l2(dc)*l2(m*dc))
    second=[]; alias=[]
    for j,k in ORDERS:
        phase=abs(-k*B.conj()-j*B).max(axis=0)+1e-14
        phit=2*np.sum(abs(-k*D.conj()-j*D).max(axis=0))+1e-10
        second.append(j*(pt+phit*pmax)*(1+1e-9)+1e-9)
        curves=[]
        for s in (.001,.002,.004,.008,.012,.018,.024):
            log=abs(k-j)*s+2*sum(phase*np.sinh(m*s))+math.log(1+2*sum(m*c*np.cosh(m*s)))
            curves.append((s,log))
        alias.append(curves)
    return np.array(second),j2,alias


def run(d,part):
    a=np.load(d/'graded-physical-charts.npz')
    nodes=a['nodes'];count=len(nodes)-1;first=count*part//8;last=count*(part+1)//8
    ps=a['p'][first:last+1];ls=a['l'][first:last];rs=a['r'][first:last]
    clock=sorted(map(json.loads,(d/'all-clock.ndjson').read_text().splitlines()),key=lambda m:m['l'])
    ends=[m['r'] for m in clock];ngrid={n:Fourier(n) for n in (4096,8192,16384)}
    intervals=((ROOT[0]+SHOULDER,MID),(MID,ROOT[1]-SHOULDER))
    ce=np.zeros((2,len(ORDERS)),complex);err=np.zeros_like(ce.real);peak=err.copy()
    hi=[{},{}];ranges=[None,None];ta=0;co=0;max_alias=0.;maxsub=0
    js=np.array([j for j,k in ORDERS]);ks=np.array([k for j,k in ORDERS])
    for i in range(first,last):
        l,r=nodes[i:i+2];h=r-l
        if r<=intervals[0][0] or l>=intervals[1][1]:continue
        B=np.array([ps[i-first],ps[i-first]+h*ls[i-first]/3,
                    ps[i-first+1]-h*rs[i-first]/3,ps[i-first+1]])
        second,mean_jac,alias=discrete_coefficients(B)
        n=4096
        while True:
            ae=np.array([min(2.1*math.exp(min(0.,v-n*s))/(1-math.exp(-n*s)) for s,v in c) for c in alias])
            if ae.max()<1e-7 or n==16384:break
            n*=2
        if ae.max()>1e-6:raise ValueError(('unresolved angular integral',n,ae.max()))
        max_alias=max(max_alias,ae.max()); f=ngrid[n];ar=np.arange(B.shape[-1]);rev=(-np.arange(n))%n
        values=f.real(B);slope=f.real(1j*ar*B)
        def atom(x):
            y=1-x;c=np.array([y**3,3*y*y*x,3*y*x*x,x**3])
            up=c@values;ds=1+(c@slope)[rev]
            phi=(ks-js)[:,None]*f.x-ks[:,None]*up[rev]-js[:,None]*up
            return (cis(phi)*ds).mean(axis=1)
        m=clock[bisect.bisect_right(ends,l)]
        if not m['l']<=l<r<=m['r']:raise ValueError('chart and metric cuts')
        poly=np.array(m['k']);c=np.mean(poly,axis=1);d0=m['l'];duration=m['r']-d0
        baseerr=sum(poly[:,1]-poly[:,0])+m['remainder'][1]+7.75e-9+1e-12
        if r>=ROOT[1]-.0181 and l<=ROOT[1]-.00097:baseerr+=1.847e-7
        k1=sum(i*abs(v) for i,v in enumerate(c))+1e-11
        k2=sum(i*(i-1)*abs(v) for i,v in enumerate(c))+1e-11
        polymax=lambda x:-np.polynomial.polynomial.polyval(x,c)
        tcoord=lambda t:((t-d0)+(t-m['r']))/duration
        for side,(cut0,cut1) in enumerate(intervals):
            l0=max(l,cut0);r0=min(r,cut1)
            if l0>=r0:continue
            nsub=min(128,max(1,math.ceil((r0-l0)/h*math.sqrt(second.max()/(8*.00035)))))
            maxsub=max(maxsub,nsub)
            times=np.linspace(l0,r0,nsub+1);x0=(l0-l)/h;left=atom(x0)
            cm=abs(B).max(axis=0)+2e-14
            du=2e-12*(1+2*sum(cm)); dd=2e-12*(1+2*sum(ar*cm))
            left_noise=ae+dd+(1+mean_jac)*((js+ks)*du+2e-10)
            for t0,t1 in zip(times,times[1:]):
                pp=tcoord(t0); qq=tcoord(t1)
                span=qq-pp;klo=polymax((pp+qq)/2)-span*k1/2-baseerr
                if klo<=0:raise ValueError(('negative band not certified',klo,t0))
                ell0=.25*math.log(polymax(pp));ell1=.25*math.log(polymax(qq))
                endpoint_err=.25*baseerr/klo+2e-12
                le=endpoint_err+(k2/klo+(k1/klo)**2)*span**2/32+2e-12
                right=atom((t1-l)/h)
                # Combine adjacent nominal curvature values and both signed numerical J endpoints.
                if not hi[side]:
                    ranges[side]=[float(t0),float(t1)]
                    err[side]+=endpoint_err*(mean_jac+left_noise)
                else:
                    old=hi[side]
                    if abs(t0-old['t'])>1e-11:raise ValueError('missing inner time interval')
                    err[side]+=(mean_jac+left_noise)*abs(ell0-old['ell'])
                    # integration-by-parts jump uses the small metric mismatch, not the absolute log.
                    err[side]+=(abs(left-old['J'])+2*left_noise)*(endpoint_err+abs(ell0-old['ell']))
                dl=ell1-ell0
                ce[side]+=(left+right)*(dl/2)
                err[side]+=(abs(right-left)+2*left_noise)*le+2e-11*(1+abs(dl))
                peak[side]=np.maximum(peak[side],js*1.970001e-6*(1+mean_jac)+second*((t1-t0)/h)**2/8+left_noise)
                hi[side]={'J':right.copy(),'ell':ell1,'t':t1,'err':endpoint_err,'noise':mean_jac+left_noise}
                ranges[side][1]=float(t1);left=right;co+=1
            ta+=1
    for side,old in enumerate(hi):
        if old:err[side]+=old['err']*old['noise']
    def vec(c):return np.stack([c.real,c.imag],axis=-1).tolist()
    return dict(part=part,orders=ORDERS,center=vec(ce),metricError=(err*(1+1e-7)+1e-8).tolist(),
                uniformKernelError=(peak*(1+1e-7)+1e-8).tolist(),ranges=ranges,nodes=co,
                panels=ta,maxSub=maxsub,maxAlias=max_alias)

if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]),int(sys.argv[2])),separators=(',',':')))
