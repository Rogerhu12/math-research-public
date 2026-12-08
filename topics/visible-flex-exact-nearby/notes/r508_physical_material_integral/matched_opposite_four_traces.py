"""Signed two-by-two opposite blocks on both four-trace material profiles."""
import bisect
import json
import math
import sys
from pathlib import Path

import numpy as np

import matched_null_chart_defects as cert
from matched_compact_condensation import load_zip
from matched_opposite_principal import selected_cells
from matched_opposite_triangle import mean
from matched_opposite_weight import cubic_rates, l1
from matched_physical_null_charts import samples


def profiles(t,sign,span):
    u=t*(1-t)
    return np.array([(1-t)*(1+sign*u),t*(1-sign*u)]),np.array([
        -1+sign*(1-t)*(1-3*t),1+sign*t*(3*t-2)])/span


def run(area,part):
    cert.BASE=True
    arc=np.load(area/'graded-physical-charts.npz')
    ts=arc['nodes'];n=4096; nn=len(ts)-1
    first,last=nn*part//8,nn*(part+1)//8
    p=arc['p'][first:last+1]
    tx=np.arange(n+1)*(2*np.pi/n);dx=2*math.pi/n
    positive=np.arange(n+1)%n;negative=(-np.arange(n+1))%n
    clock=sorted(map(json.loads,(area/'all-clock.ndjson').read_text().splitlines()),key=lambda m:m['l'])
    rows=json.loads((area/'compact-runs.json').read_text())
    eb=[r[3] for r in rows];em=[r['r'] for r in clock]
    T=ts[-1]-ts[0]
    if not 1.559<T<1.560:raise ValueError('duration')
    R=1.502;m0=.1
    maxg=[1.002e-5,1.268e-5,1.175e-5,5.366e-6,3.231e-6,2.505e-6,2.325e-6,2.830e-6][part]
    orders=[(354,354),(355,355),(356,356),(355,354),(356,355),(3359,3359),(13441,13441)]
    values=np.zeros((len(orders),2,2),complex)
    # Wedge addition, 10/11 contributions from each derivative term,
    # order-zero and one-derivative interpolation for the mass/potential.
    costs=np.zeros(6); rnd=np.zeros(3); old=bank=None
    w1,w2,w3=1/1.559,1/1.559**2,1/1.559**3
    def coords(z):
        u=np.fft.irfft(z,n=n)*n
        return np.stack((tx+u[positive],tx-u[negative]))
    g=coords(p[0])
    for i in range(first,last):
        l,r=ts[i:i+2];dt=r-l
        gg=coords(p[i-first+1])
        name,offset,bl,br,*_=rows[bisect.bisect_right(eb,l)]
        if not bl<=l<r<=br:raise ValueError('coefficient clock')
        if bank!=name:
            chunk=dict(selected_cells(load_zip(area/'bank'/name),(4,0,3)));bank=name
        if old!=(name,offset):
            a,b,es,c=chunk[offset]
            size=max(len(z) for z in c.values())
            v=np.zeros((3,4,size));modes=np.arange(size)
            for u,ch in enumerate((4,0,3)):
                for k in range(4):v[u,k,:len(c[ch,k])]=c[ch,k]
            fv=np.array([[samples(y,n,False) for y in x] for x in v])
            # Positive radial mass A is minus bank channel zero.
            v[1]*=-1;fv[1]*=-1
            norms=l1(v); deg=np.arange(4)
            absf=norms.sum(axis=1); fx=l1(v*modes).sum(axis=1); fxx=l1(v*modes**2).sum(axis=1)
            ft=(norms*deg).sum(axis=1);ftt=(norms*deg*(deg-1)).sum(axis=1)
            fxt=(l1(v*modes)*deg).sum(axis=1)
            fpe=np.max(abs(fv-cert.grid(v)),axis=2).sum(axis=1)+2e-11*(1+absf)
            old=name,offset
        mr=clock[bisect.bisect_right(em,l)]
        if not mr['l']<=l<r<=mr['r']:raise ValueError('metric clock')
        q,qe,qm=cert.metric(mr,l,r); dq,ddq=cubic_rates(q)
        center=(max(q)+min(q))*.5;osc=max(abs(q-center))/(1-(3*math.pi/64)**2/2)+1e-13
        lower=max(0.,(center-osc-qe)/1.112)
        delta=7.75e-9+(1.847e-7 if r>=6.230920331077978-.0181 and l<=6.230920331077978-.00097 else 0.)
        qe+=1.112*min(math.sqrt(delta),delta/max(lower+math.sqrt(max(0.,lower*lower-delta)),1e-50))+2.e-10*qm+1.e-12
        k=np.mean(mr['k'],axis=1);lw=np.mean(mr['lw'],axis=1)
        def input_at(t):
            x=((t-mr['l'])+(t-mr['r']))/(mr['r']-mr['l'])
            # Same parent-coordinate parenthesization as previous signed vertices.
            z=((t-a)+(t-b))/(b-a)
            hb,A,V=((fv[:,3]*z+fv[:,2])*z+fv[:,1])*z+fv[:,0]
            qv=math.sqrt(max(0.,-np.polynomial.polynomial.polyval(x,k)))*math.exp(-np.polynomial.polynomial.polyval(x,lw))
            return np.stack((qv*hb*hb,A,V))[:,positive],qv
        L,ql=input_at(l);U,qr=input_at(r)
        scale=2*dt/(b-a); hh=absf[0];ht=scale*ft[0]
        hx=fx[0];htt=scale**2*ftt[0];hxt=scale*fxt[0]
        rxx=2*qm*(hh*fxx[0]+hx*hx)
        rtt=ddq*hh*hh+4*dq*hh*ht+2*qm*(ht*ht+hh*htt)
        rtx=2*dq*hh*hx+2*qm*(ht*hx+hh*hxt)
        dh=4.8e-8+8.63*es[4]+1e-14
        eH=qe/.627+qm*dh*(2.53+dh)+(rtt+dx*dx*rxx)/8+dx*rtx/4+1e-9*(1+hh**2)
        eH+=max(abs(ql-q[-1]),abs(qr-q[0]))*hh**2+qm*fpe[0]*(2*hh+fpe[0])
        ep=np.array([eH,3.711074e-6+8.63*es[0]+fpe[1],4.6645e-5+8.63*es[3]+fpe[2]])
        ep[1:]+=(scale**2*ftt[1:]+dx**2*fxx[1:])/8+dx*scale*fxt[1:]/4+1e-9*(1+absf[1:])
        sup=np.maximum(abs(L).max(axis=1),abs(U).max(axis=1))
        txrange=abs(U-L).max(axis=1)
        ax=np.maximum(np.max(abs(np.diff(L)),axis=1),np.max(abs(np.diff(U)),axis=1))
        deltafield=txrange+ax
        def covariance(ch,A0,A1,A2):
            return sup[ch]*A2*dt**2/8+deltafield[ch]*A1*dt/4+2e-10*(1+sup[ch])*(1+A0+A1)
        # Add these prices to the earlier complete unweighted wedge estimate.
        weightcost=covariance(0,1,4*w1,16*w2)
        zmax=(qm+qe)*1.726+1e-9
        costs[0]+=dt*(2*1.0062/.739814705*zmax*weightcost+2*maxg*R*4*w1*sup[0]/3)
        # U_X V or U V_X. Change the weight first; integrate the coordinate
        # derivative of U-U_h by parts on the period before bounding its norm.
        err1=2*w1*ep[0]+covariance(0,2*w1,8*w2,30*w3)
        costs[1]+=dt*(err1*R+maxg*(2*w1*ax[0]/dx)/m0)/3
        costs[2]+=dt*4*w1*sup[0]*R*maxg/3
        # A a'b' and V ab, including both coordinate differences.
        err0=4*w2*ep[1]+ep[2]+covariance(1,4*w2,16*w3,56*w1**4)+covariance(2,1,4*w1,16*w2)
        costs[3]+=dt*err0/(9*m0)
        costs[4]+=dt*maxg*(4*w2*sup[1]+sup[2])/(9*m0)
        lp,ld=profiles((l-ts[0])/T,+1,T);rp,rd=profiles((r-ts[0])/T,+1,T)
        lm,lf=profiles((l-ts[0])/T,-1,T);rm,rf=profiles((r-ts[0])/T,-1,T)
        for ix,(z0,z1,z2,wi,wj,wk) in enumerate((
              (g[:,:-1],gg[:,:-1],gg[:,1:],L[:,:-1],U[:,:-1],U[:,1:]),
              (g[:,:-1],gg[:,1:],g[:,1:],L[:,:-1],U[:,1:],L[:,1:]))):
            d1=z1-z0; d2=z2-z0
            x=d1[0]*d2[1];y=d1[1]*d2[0];jac=(x-y)/(4*math.pi)
            jx=(z2-z1)/dx if ix==0 else (z2-z0)/dx
            if np.min(jx)<=.1 or np.max(jx)>=24:raise ValueError('nonmonotone chart')
            triangle_area=dt*dx/(4*math.pi)
            rnd[0]+=sup[0]*sum(6.1e-7*abs(x-y)+2e-12*(abs(x)+abs(y)))/(12*math.pi)
            rnd[1]+=6.1e-7*triangle_area*2*w1*sup[0]*np.max(jx)*n/3
            rnd[2]+=6.1e-7*triangle_area*(4*w2*sup[1]+sup[2])*n/9
            for it,(j,k0) in enumerate(orders):
                t0=j*z0[0]-k0*z0[1];t1=j*z1[0]-k0*z1[1];t2=j*z2[0]-k0*z2[1]
                un=np.ones(n);zz=np.zeros(n)
                moments=[mean(t0,t1,t2,*w) for w in ((un,zz,zz),(zz,un,zz),(zz,zz,un))]
                for mo,ww,shape1,der1,shape2,der2 in zip(moments,(wi,wj,wk),
                        (lp,rp,rp if ix==0 else lp),(ld,rd,rd if ix==0 else ld),
                        (lm,rm,rm if ix==0 else lm),(lf,rf,rf if ix==0 else lf)):
                    H,A,V=ww
                    pp=-np.sum(mo*jac*H)/3-triangle_area*np.sum(mo*V)/(9*j*k0)
                    pd=1j*triangle_area*np.sum(mo*H*jx[0])/(3*k0)
                    dp=1j*triangle_area*np.sum(mo*H*jx[1])/(3*j)
                    dd=triangle_area*np.sum(mo*A)/(9*j*k0)
                    values[it]+=pp*np.outer(shape1,shape2)+pd*np.outer(shape1,der2)+dp*np.outer(der1,shape2)+dd*np.outer(der1,der2)
        g=gg
    return dict(part=part,orders=orders,blocks=np.stack((values.real,values.imag),axis=-1).tolist(),
                extra=(costs*(1+1e-7)+5e-8).tolist(),moment=(rnd*(1+1e-7)+5e-8).tolist())


if __name__=='__main__':
    print(json.dumps(run(Path(sys.argv[1]),int(sys.argv[2])),sort_keys=True))
