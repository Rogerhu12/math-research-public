"""Full material-time transport defect of a stored two-leg polynomial trial."""
import bisect
import json
import math
import sys
from pathlib import Path

import numpy as np

from material_terminal_directed import roots
from matched_compact_condensation import load_zip
from matched_physical_null_charts import cells


N=4096
M=32
# N=4096 and F degree<=1480. In time use u=(1+cos(phi))/2 and
# degree<=11. The nearest grid point bounds a real extremum by Bernstein.
TN=1/(1-(11*3.141593/(2*M))**2/2)
AN=1/(1-(1480*3.141593/N)**2/2)
FACT=AN*TN*(1+1.e-12)
RT=roots(N)
TT=(1+RT[np.arange(M+1)*(N//(2*M))].real)*.5
REV=np.array([int(format(i,'012b')[::-1],2) for i in range(N)])
MCH=3.711074e-6,3.467491e-6,4.66e-6
BASE=False


def grid(pos):
    """Physical grid of signed positive coefficients via bounded butterflies."""
    width=pos.shape[-1]
    x=np.zeros((*pos.shape[:-1],N),complex)
    x[...,:width]=pos;x[...,N-width+1:]=pos[...,1:][...,::-1].conj()
    x=x[...,REV]
    for p in range(1,N.bit_length()):
        m=2**p;h=m//2
        y=x.reshape((*x.shape[:-1],-1,m))
        l=y[...,:h].copy();r=y[...,h:]*RT[::N//m][:h]
        y[...,:h]=l+r;y[...,h:]=l-r
    return x.real


def l1(a):
    return 2*np.sum(np.abs(a),axis=-1)*(1+3.e-12)+1.e-27


def signed(c):
    pos=np.zeros((3,4,709),complex)
    for h,ch in enumerate((0,1,4)):
        for k in range(4):
            cc=c[ch,k]
            pos[h,k,:len(cc)]=cc*(-1j if ch==1 else 1)
    # The odd channel mean is exactly zero.
    pos[1,:,0]=0
    return grid(pos),l1(pos),l1(pos*np.arange(709))


def metric(m,l,r):
    """A quadratic secant product q(t) approximating z/w, plus uniform error."""
    c,d=m['l'],m['r']
    u=np.array([((t-c)+(t-d))/(d-c) for t in (l,r)])
    if np.max(np.abs(u))>1.00000000001:raise ValueError('metric cut')
    k=np.array(m['k']);v=np.mean(k,axis=1)
    ep=np.polynomial.polynomial.polyval(u,v)
    zz=np.sqrt(np.maximum(0,-ep))
    delta=7.75e-9+(1.847e-7 if r>=6.230920331077978-.0181 and l<=6.230920331077978-.00097 else 0.)
    ik=np.arange(len(k))
    kerr=(np.max(abs(ep+zz**2))+sum(k[:,1]-k[:,0])+m['remainder'][1]
          +((2*(r-l)/(d-c))**2*np.sum(ik*(ik-1)*np.abs(v))
            +2*(zz[1]-zz[0])**2)/8+delta+1.e-11)
    kerr=kerr*(1+1.e-10)+1.e-15
    zmin=min(zz)
    if BASE:
        # Exact trial polynomial in the centered child variable; check its
        # square against the whole enclosing original curvature polynomial.
        x=(u[0]+u[1])*.5; rad=(u[1]-u[0])*.5
        K=np.array([sum(v[q]*math.comb(q,j)*x**(q-j)*rad**j for q in range(j,len(v)))
                    for j in range(len(v))])
        zmid=max(math.sqrt(max(0.,-K[0])),(zz[0]+zz[1])/4+1.e-14)
        az=np.array([zmid,(zz[1]-zz[0])/2,(zz[1]+zz[0])/2-zmid])
        res=np.polynomial.polynomial.polyadd(K,np.convolve(az,az))
        kerr=(sum(abs(res))+sum(k[:,1]-k[:,0])+m['remainder'][1]
              +3e-13*(1+sum(abs(v))))*(1+1e-10)+1e-15
        controls=[zz[0],zz[1],2*zmid-(zz[0]+zz[1])/2]
        zmin=max(0.,min(controls)-1e-13)
    ze=min(math.sqrt(kerr),kerr/max(zmin+math.sqrt(max(0,zmin*zmin-kerr)),1.e-99))
    lw=np.array(m['lw']); L=np.polynomial.polynomial.polyval(u,np.mean(lw,axis=1))
    # exp(-L) via degree 26 Taylor on |L|<1. Its real remainder <2e-27.
    if np.max(abs(L))>=1:raise ValueError('radius logarithm bound')
    perm=np.polynomial.polynomial.polyval(-L,[1/math.factorial(k) for k in range(27)])
    we=2*(sum(lw[:,1]-lw[:,0])+m['remainder'][2]+2e-10)+(r-l)**2+1e-11
    # w^{-1}''=(k+u^2)/w. Its absolute value is <8 on the core.
    qe=(1.112*ze+max(zz)*we)*(1+1e-10)+1.e-13
    q=((1-TT)*zz[0]+TT*zz[1])*((1-TT)*perm[0]+TT*perm[1])
    if BASE:
        we=2*(sum(lw[:,1]-lw[:,0])+m['remainder'][2])+8*(r-l)**2/8+1e-12
        zm=max(controls)+1e-12
        qe=(1.112*ze+zm*we)*(1+1e-10)+1e-13
        q=np.polynomial.polynomial.polyval(2*TT-1,az)*((1-TT)*perm[0]+TT*perm[1])
        return q,qe,zm*max(perm)+1e-11
    return q,qe,max(zz)*max(perm)+1e-11


def hermite(data,j):
    old=data['offset'][j];new=data['offset'][j+1]
    a,b=data['leftSlope'][j],data['rightSlope'][j]
    dt=data['nodes'][j+1]-data['nodes'][j]
    dy=new-old
    C=np.stack((old,dt*a,3*dy-dt*(2*a+b),-2*dy+dt*(a+b)),axis=1)
    k=np.arange(C.shape[-1])
    # Forward arithmetic of the four linear combinations is bounded
    # before cancellation, including both complex components.
    s=(l1(dy) if BASE else l1(old)+l1(new))+dt*(l1(a)+l1(b))
    V=C[:,1:]*np.array([1,2,3])[None,:,None]/dt
    J=C*(1j*k)
    vnorm=np.sum(l1(V),axis=1);jnorm=1+np.sum(l1(J),axis=1)
    ve=2e-12*(1+s/dt+vnorm);je=2e-12*(1+k[-1]*s+jnorm)
    return grid(V),grid(J),vnorm+ve,jnorm+je,ve,je


def horner(a,t):
    y=a[-1]
    for k in range(len(a)-2,-1,-1):
        y=y*t+a[k]
    return y


def run(path,part,total):
    if BASE:
        arch=np.load(path/'graded-physical-charts.npz')
        data={'nodes':arch['nodes']}
        for key,f in [('offset','p'),('leftSlope','l'),('rightSlope','r')]:
            v=arch[f];data[key]=np.stack((-v.conj(),v),axis=1)
    else:
        arch=np.load(path/'bare-physical-charts.npz')
        data={k:arch[k] for k in arch.files}
    ts=data['nodes'];n=len(ts)-1
    if np.any(np.diff(ts)<=0):raise ValueError('ordered chart knots')
    first,last=n*part//total,n*(part+1)//total
    banks=json.loads((path/'compact-runs.json').read_text())
    ends=[row[3] for row in banks]
    clk=sorted(map(json.loads,(path/'all-clock.ndjson').read_text().splitlines()),key=lambda r:r['l'])
    mt=[r['r'] for r in clk];cache={};old=None
    sums=np.zeros((2,3));maximum=np.zeros(2);trace=[]
    for j in range(first,last):
        l,r=ts[j:j+2];h=r-l
        k=bisect.bisect_right(ends,l);row=banks[k]
        name,offset,bl,br=row[:4]
        if not bl<=l<r<=br:raise ValueError('signed trace cut')
        if (name,offset)!=old:
            if name not in cache:
                cache={name:dict(cells(load_zip(path/'bank'/name)))}
            a,b,es,c=cache[name][offset];vals,norm,dnorm=signed(c)
            old=name,offset
        im=bisect.bisect_right(mt,l);m=clk[im]
        if not m['l']<=l<r<=m['r']:raise ValueError('clock piece')
        q,qe,qmax=metric(m,l,r)
        # v=(-1..1) on the coefficient cell, exact affine target at
        # Lobatto nodes; its computed error is <1e-12.
        v=(((l-a)+(l-b))+2*TT*h)/(b-a)
        D,S,H=(horner(u,v[:,None]) for u in vals)
        nD,nS,nH=np.sum(norm,axis=1)
        # Uniform true D/S error takes the smaller of two independent bounds.
        rad=[min(row[8],MCH[i]+8.63*es[i]+1e-14) for i in range(2)]
        he=MCH[2]+8.63*es[4]+1e-14
        if BASE:
            rad=[8.63*es[i]+1e-14 for i in range(2)]
            he=8.63*es[4]+1e-14
        sd=math.pi/N*np.sum(dnorm[0])+h/(b-a)*math.pi/(2*M)*sum(k*norm[0,k] for k in range(4))
        dmin=max(.385/(4.426**1.5),-float(D.max())-sd-rad[0]-2.e-11*(1+nD))
        A0,A1,vn,jn,ve,je=hermite(data,j)
        local=[]
        for side,sg in enumerate((-1,1)):
            ut=horner(A0[side],TT[:,None]);ux=1+horner(A1[side],TT[:,None])
            cb=S+sg*q[:,None]*H*H
            residual=np.max(np.abs(D*ut+3*cb*ux))
            # Each unnormalised FFT has 12 butterflies with certified
            # twiddles. 2e-11 times its input Wiener norm also pays Horner,
            # the Lobatto-node enclosure, and the final sampled products.
            nr=nS+(qmax+1.e-11)*nH*nH
            rnd=2.e-11*(1+(1+nD)*vn[side]+3*(1+nr)*jn[side])+nD*ve[side]+3*nr*je[side]
            fitted=FACT*(residual+rnd)
            mismatch=rad[0]*vn[side]+3*jn[side]*(rad[1]+qe/.627+qmax*he*(2.53+he))
            values=np.array([fitted,mismatch,fitted+mismatch])*(1+1.e-10)/dmin
            sums[side]+=h*values
            maximum[side]=max(maximum[side],values[2])
            local.append(values[2])
        trace.append([l,r,*local])
    sums=sums*(1+1e-9)+1e-13
    # Save per-cell errors as well as the complete ledger for these charts.
    np.savez_compressed(path/f'defect-{part}.npz',rows=np.array(trace))
    out={'part':part,'total':total,'panels':[first,last],'time':[ts[first],ts[last]],
         'accumulatedDesignFieldTotal':sums.tolist(),'maximumTransportDefect':maximum.tolist()}
    print(json.dumps(out,sort_keys=True))

if __name__=='__main__':
    if len(sys.argv)>4:
        if sys.argv[4]!='--graded-baseline':raise ValueError('unknown chart')
        BASE=True;N=8192
        TN=1/(1-(12*3.141593/(2*M))**2/2)
        AN=1/(1-(1672*3.141593/N)**2/2)
        FACT=AN*TN*(1+1e-12)
        RT=roots(N);REV=np.array([int(format(i,'013b')[::-1],2) for i in range(N)])
    run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
