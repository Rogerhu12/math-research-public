"""Mixed principal and potential entries on both real characteristic ordinates.

Only the signed finite center is evaluated here. A separate enclosure can act
on these continuous piecewise-affine charts without differentiating the
unknown characteristic coordinates.
"""
import argparse
import bisect
import json
import math
import struct
from pathlib import Path

import numpy as np

from matched_compact_condensation import load_zip
from matched_physical_null_charts import samples


def selected_cells(raw,channels=(3,4)):
    if raw[:10] != b'MTERM001'+bytes((8,4)):
        raise ValueError('wrong row bank')
    pos=10
    while pos<len(raw):
        offset=pos
        l,r,*eps=struct.unpack_from('<10d',raw,pos)
        pos+=80
        cs={}
        for ch in range(8):
            for t in range(4):
                n,=struct.unpack_from('<H',raw,pos)
                pos+=2
                if ch in channels:
                    cs[ch,t]=np.frombuffer(raw,'<f8',count=n,offset=pos)
                pos+=8*n
        yield offset,(l,r,eps,cs)


def triangle_mean(a,b,c,wa,wb,wc):
    """Integral, with unit area, of affine weight times exp(i affine phase)."""
    u=b-a
    v=c-a
    swap=np.abs(u)>np.abs(v)
    u,v=np.where(swap,v,u),np.where(swap,u,v)
    w1,w2=np.where(swap,wc,wb)-wa,np.where(swap,wb,wc)-wa
    small=np.abs(v)<.25
    out=np.empty_like(a,dtype=complex)

    def moments(x):
        e=np.exp(1j*x)
        f=np.sinc(x/(2*np.pi))*np.exp(.5j*x)
        h=np.empty_like(e)
        m=abs(x)<.02
        t=1j*x[m]
        h[m]=sum(t**q/(math.factorial(q)*(q+2)) for q in range(9))
        h[~m]=(e[~m]-f[~m])/(1j*x[~m])
        return f,h

    q=~small
    if np.any(q):
        p=u[q]
        t=v[q]
        f,h=moments(p)
        g,j=moments(p-t)
        iv=1j*t
        e=np.exp(iv)
        center=2*(e*g-f)/iv
        smean=2*(e*j-h)/iv
        tmean=(2*e*(g-j)-center)/iv
        out[q]=wa[q]*center+w1[q]*smean+w2[q]*tmean
    if np.any(small):
        p=1j*u[small]
        t=1j*v[small]
        base=wa[small]
        db,dc=w1[small],w2[small]
        # Integrate the Taylor polynomial on the reference simplex.
        total=np.asarray(base+(db+dc)/3,dtype=complex)
        pm=tm=np.ones_like(p)
        hom=pm.copy()
        sx=pm.copy()
        sy=tm.copy()
        for n in range(1,13):
            pm=pm*p
            tm=tm*t
            old=hom
            hom=p*old+tm
            sx=p*sx+hom
            sy=t*sy+hom
            total+=2*(base*hom/math.factorial(n+2)+(db*sx+dc*sy)/math.factorial(n+3))
        out[small]=total
    return np.exp(1j*a)*out


def run(area,part,nparts,nangle,orders=None):
    arc=np.load(area/'graded-physical-charts.npz')
    nodes=arc['nodes']
    count=len(nodes)-1
    first,last=count*part//nparts,count*(part+1)//nparts
    pos=arc['p'][first:last+1]
    clocks=sorted(map(json.loads,(area/'all-clock.ndjson').read_text().splitlines()),key=lambda z:z['l'])
    mends=[v['r'] for v in clocks]
    rows=json.loads((area/'compact-runs.json').read_text())
    ends=[q[3] for q in rows]
    coords=np.arange(nangle+1)*(2*np.pi/nangle)
    dx=2*np.pi/nangle
    mirror=(-np.arange(nangle+1))%nangle
    if orders is None: orders=[(47,47),(47,48),(139,139),(355,355),(355,354),(3359,3359),
            (47,-47),(355,-355)]
    totals=np.zeros((len(orders),2),complex)
    signed_volume=0.
    last_key=None
    shard=None

    def charts(k):
        u=np.fft.irfft(pos[k-first],n=nangle)*nangle
        return np.array([coords+u[np.arange(nangle+1)%nangle],coords-u[mirror]])

    a=charts(first)
    for i in range(first,last):
        lo,hi=nodes[i:i+2]
        dt=hi-lo
        b=charts(i+1)
        name,offset,rl,rr,*_=rows[bisect.bisect_right(ends,lo)]
        if not rl<=lo<hi<=rr:
            raise ValueError('signed cell boundary')
        if name!=shard:
            data=dict(selected_cells(load_zip(area/'bank'/name)))
            shard=name
        if last_key!=(name,offset):
            zl,zr,es,coeff=data[offset]
            fields=np.array([[samples(coeff[ch,q],nangle,False) for q in range(4)] for ch in (3,4)])
            last_key=name,offset
        m=clocks[bisect.bisect_right(mends,lo)]
        if not m['l']<=lo<hi<=m['r']:
            raise ValueError('material clock boundary')
        kc=np.mean(m['k'],axis=1)
        lw=np.mean(m['lw'],axis=1)

        def weights(t):
            v=((t-zl)+(t-zr))/(zr-zl)
            u=((t-m['l'])+(t-m['r']))/(m['r']-m['l'])
            potential,h=((fields[:,3]*v+fields[:,2])*v+fields[:,1])*v+fields[:,0]
            k=np.polynomial.polynomial.polyval(u,kc)
            q=math.sqrt(max(0.,-k))*math.exp(-np.polynomial.polynomial.polyval(u,lw))
            return np.array([q*h*h,potential])[:,np.arange(nangle+1)%nangle]
        L,R=weights(lo),weights(hi)
        for g0,g1,g2,w0,w1,w2 in (
            (a[:,:-1],b[:,:-1],b[:,1:],L[:,:-1],R[:,:-1],R[:,1:]),
            (a[:,:-1],b[:,1:],a[:,1:],L[:,:-1],R[:,1:],L[:,1:])):
            gu=g1-g0
            gv=g2-g0
            ar=(gu[0]*gv[1]-gu[1]*gv[0])/(4*np.pi)
            signed_volume+=np.sum(ar)
            for k,(j,ell) in enumerate(orders):
                t0=j*g0[0]-ell*g0[1]
                t1=j*g1[0]-ell*g1[1]
                t2=j*g2[0]-ell*g2[1]
                mixed=triangle_mean(t0,t1,t2,w0[0],w1[0],w2[0])
                pot=triangle_mean(t0,t1,t2,w0[1],w1[1],w2[1])
                totals[k,0]-=np.sum(ar*mixed)/3
                totals[k,1]-=np.sum(pot)*dt*dx/(4*np.pi*9*j*ell)
        a=b
    return {'parts':nparts,'part':part,'range':[first,last],'N':nangle,'orders':orders,
            'signedAreaOverTwoPi':signed_volume,'principalPotentialComplex':
            np.stack((totals.real,totals.imag),axis=-1).tolist()}


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('area',type=Path)
    p.add_argument('part',type=int)
    p.add_argument('--parts',type=int,default=8)
    p.add_argument('--angles',type=int,default=1024)
    a=p.parse_args()
    print(json.dumps(run(a.area,a.part,a.parts,a.angles),sort_keys=True))
