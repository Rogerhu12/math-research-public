"""All-frequency geometric enclosure of the opposite-leg affine-triangle center.

The trial vertices are the exact binary64 values returned by the constructor.
An independent bounded Fourier grid checks their distance from the exact
stored splines and coefficient polynomials. The center evaluation itself is
priced separately from this geometric estimate.
"""
import bisect
import json
import math
import sys
from pathlib import Path
import numpy as np
from matched_compact_condensation import load_zip
from matched_opposite_principal import selected_cells
from matched_physical_null_charts import samples
import matched_null_chart_defects as cert


def l1(x):
    return 2*np.sum(abs(x),axis=-1)*(1+2e-12)+1e-26


def run(area,part,parts,n):
    sharp=n==4096
    channels=(3,4,0) if sharp else (3,4)
    cert.N=n
    cert.RT=cert.roots(n)
    cert.REV=np.array([int(format(i,'0%db'%(n.bit_length()-1))[::-1],2) for i in range(n)])
    arc=np.load(area/'graded-physical-charts.npz')
    ts=arc['nodes']; count=len(ts)-1; first,last=count*part//parts,count*(part+1)//parts
    P,L,R=(arc[key][first:last+(key=='p')] for key in ('p','l','r'))
    clk=sorted(map(json.loads,(area/'all-clock.ndjson').read_text().splitlines()),key=lambda z:z['l'])
    mends=[m['r'] for m in clk]
    rows=json.loads((area/'compact-runs.json').read_text())
    ends=[row[3] for row in rows]
    modes=np.arange(P.shape[-1]); dx=2*math.pi/n
    xs=dx*np.arange(n+1)
    totals=np.zeros(6); correlated=0.; max_ratio=1.; previous=np.zeros(n); last_key=shard=None
    mah=chaprice=0.
    def chart(k):
        v=P[k-first]
        c=np.fft.irfft(v,n=n)*n
        dc=np.max(abs(c-cert.grid(v)))+2e-11*(1+l1(v))
        if np.min(dx+np.roll(c,-1)-c)<1e-8:
            raise ValueError('nonmonotone affine chart')
        return xs+np.r_[c,c[0]], dc

    g,ge=chart(first)
    for i in range(first,last):
        j=i-first; l,r=ts[i:i+2]; dt=r-l
        gg,gge=chart(i+1)
        name,offset,rl,rr,*_=row=rows[bisect.bisect_right(ends,l)]
        if not rl<=l<r<=rr:raise ValueError('coefficient clock')
        if name!=shard:
            data=dict(selected_cells(load_zip(area/'bank'/name),channels))
            shard=name
        if last_key!=(name,offset):
            a,b,es,coeff=data[offset]
            length=max(len(x) for x in coeff.values())
            v=np.zeros((len(channels),4,length))
            for u,ch in enumerate(channels):
                for t in range(4):v[u,t,:len(coeff[ch,t])]=coeff[ch,t]
            kk=np.arange(length); deg=np.arange(4)[None,:]
            # The displayed fixed N grid aliases frequencies above its Nyquist
            # index exactly. Use an independent grid with all 709 positives.
            fine=max(n,2048)
            if n not in (1024,4096):raise ValueError('uncertified grid size')
            fv=np.array([[samples(v[k,t],n,False) for t in range(4)] for k in range(len(channels))])
            # Evaluate the same aliases in a directed radix-two transform,
            # folding the Nyquist coefficient explicitly.
            full=np.zeros((len(channels),4,n))
            for mode in range(length):
                full[:,:,mode%n]+=v[:,:,mode]
                if mode:full[:,:,(-mode)%n]+=v[:,:,mode]
            ny=full[:,:,n//2].copy()
            exact=cert.grid(full[:,:,:n//2].astype(complex))+ny[:,:,None]*((-1)**np.arange(n))
            fpe=np.sum(np.max(abs(exact-fv),axis=-1),axis=-1)+2e-11*(1+np.sum(l1(v),axis=1))
            norm=l1(v)
            maxf=norm.sum(axis=1); fx=l1(v*kk).sum(axis=1); fxx=l1(v*kk**2).sum(axis=1)
            fq=(deg*norm).sum(axis=1); fqq=(deg*(deg-1)*norm).sum(axis=1)
            fxq=(deg*l1(v*kk)).sum(axis=1)
            last_key=(name,offset)
        m=clk[bisect.bisect_right(mends,l)]
        if not m['l']<=l<r<=m['r']:raise ValueError('metric clock')
        cert.BASE=sharp
        q,qe,qmax=cert.metric(m,l,r)
        qr,ql,qm=q[0],q[-1],q[len(q)//2]
        q2=2*(qr+ql-2*qm); q1=qr-ql-q2
        dq=abs(q1)+2*abs(q2)+1e-11; ddq=2*abs(q2)+1e-11
        if sharp:
            # The quadratic z and linear radius reference have degree three.
            # Bound its range and derivatives using Lobatto and Markov before
            # charging the actual change of metric.
            center=(max(q)+min(q))/2
            osc=max(abs(q-center))/(1-(3*math.pi/(2*cert.M))**2/2)+1e-13
            dq=18*osc+1e-12; ddq=144*osc+1e-12
            delta=7.75e-9+(1.847e-7 if r>=6.230920331077978-.0181 and l<=6.230920331077978-.00097 else 0.)
            lower=max(0.,(center-osc-qe)/1.112)
            zdiff=min(math.sqrt(delta),delta/max(lower+math.sqrt(max(0.,lower**2-delta)),1e-50))
            qe+=1.112*zdiff+2e-10*qmax+1e-12
        s=2*dt/(b-a)
        ft=s*fq; ftx=s*fxq; ftt=s*s*fqq
        hh,hx,hxx,ht,hxt,htt=[x[1] for x in (maxf,fx,fxx,ft,ftx,ftt)]
        rx=2*qmax*(hh*hxx+hx**2)
        rt=ddq*hh**2+4*dq*hh*ht+2*qmax*(ht**2+hh*htt)
        rxt=2*dq*hh*hx+2*qmax*(ht*hx+hh*hxt)
        intH=(rt+dx*dx*rx)/8+dx*rxt/4
        dh=(4.8e-8 if sharp else 4.66e-6)+8.63*es[4]+1e-14
        epsH=qe/.627+qmax*dh*(2.53+dh)+intH+1e-9*(1+maxf[1]**2)
        epsV=min(row[8],4.6645e-5+8.63*es[3]+1e-14)+(ftt[0]+dx*dx*fxx[0])/8+dx*ftx[0]/4+fpe[0]
        kc=np.mean(m['k'],axis=1); lw=np.mean(m['lw'],axis=1)
        def physical(t):
            z=((t-a)+(t-b))/(b-a); u=((t-m['l'])+(t-m['r']))/(m['r']-m['l'])
            vv,h=(((fv[:,3]*z+fv[:,2])*z+fv[:,1])*z+fv[:,0])[:2]
            qval=math.sqrt(max(0.,-np.polynomial.polynomial.polyval(u,kc)))*math.exp(-np.polynomial.polynomial.polyval(u,lw))
            return qval*h*h,vv,qval
        hl,vl,el=physical(l); hr,vr,er=physical(r)
        epsH+=max(abs(ql-el),abs(qr-er))*hh**2+qmax*fpe[1]*(2*hh+fpe[1])
        zmax=(qmax+qe)*1.726+1e-9
        # int_X J/(2pi) <= 6 z exp(int Hflux)/Q_N, using one exact degree.
        totals[0]+=dt*(2*1.0062/.739814705)*zmax*epsH
        d=P[j+1]-P[j]
        A=np.stack((P[j],dt*L[j],3*d-dt*(2*L[j]+R[j]),-2*d+dt*(L[j]+R[j])))
        ideg=np.arange(4)
        dxx=sum(l1(A*modes**2))
        dtt=sum(ideg*(ideg-1)*l1(A))
        dxt=sum(ideg*l1(A*modes))
        edge=1.97e-6+dx*dx*dxx/8+max(ge,gge)
        inside=edge+dtt/8+dx*dxt/4+1e-11*(1+dxx+dtt+dxt)
        chaprice=max(chaprice,inside)
        # Horizontal jump times either angular total variation, both 2pi.
        jump=np.max(abs(hl-previous))
        nominal_t=np.max(abs(gg-g))
        true_t=dt*3*1.0062/.739814705*(1.726*1.142/math.sqrt(.627)+zmax)
        h_x=max(np.max(abs(np.roll(hl,-1)-hl)),np.max(abs(np.roll(hr,-1)-hr)))/dx
        h_t=np.max(abs(hr-hl))
        totals[1]+=(2*edge*jump+inside*(2*h_t+(true_t+nominal_t)*h_x))/3
        if sharp:
            # Compare derivatives of every convex intermediate coordinate
            # using Q on this same material rectangle.
            mid=(l+r)*.5; ftm=((mid-a)+(mid-b))/(b-a)
            hmid,dmid=-(((fv[[1,2],3]*ftm+fv[[1,2],2])*ftm+fv[[1,2],1])*ftm+fv[[1,2],0])
            dh0=dh+fpe[1]+ft[1]/2+dx*fx[1]+1e-9
            dD=3.711074e-6+8.63*es[0]+fpe[2]+ft[2]/2+dx*fx[2]+1.e-9
            im=((mid-m['l'])+(mid-m['r']))/(m['r']-m['l'])
            wm=math.exp(np.polynomial.polynomial.polyval(im,lw))
            # All metric clock files include the log-radius remainder.
            wlerr=2*(sum(x[1]-x[0] for x in m['lw'])+m['remainder'][2])+2*dt+1e-8
            qlo=wm*(1-wlerr)*np.maximum(.385/(4.426**1.5),dmid-dD)/np.minimum(1/math.sqrt(.627),hmid+dh0)**2
            qhi=wm/(1-wlerr)*(dmid+dD)/np.maximum(1/math.sqrt(4.426),hmid-dh0)**2
            sec=2*(1.97e-6+max(ge,gge)+1e-10)/dx
            mn=np.maximum(.10,.690*qlo-sec); mx=np.minimum(24.,1.362*qhi+sec)
            if np.any(qlo<=0) or min(mn)<=0: raise ValueError('bad local angle speed')
            ratio=np.sqrt(mx/mn)*(1+2e-9)
            max_ratio=max(max_ratio,max(ratio))
            ha=np.maximum(abs(np.roll(hr,-1)-hr),abs(np.roll(hl,-1)-hl))/dx
            ht0=np.maximum(abs(hr-hl),abs(np.roll(hr-hl,-1)))
            velT=dt*3*(1.726*1.142/math.sqrt(.627)+zmax)/qlo
            velL=np.maximum(abs(gg[:-1]-g[:-1]),abs(gg[1:]-g[1:]))/mn
            # Both orientations face the same Q on the material rectangle.
            boundary=np.max(ratio*abs(hl-previous))
            correlated+=(2*edge*boundary+inside*max(ratio*(2*ht0+(velT+velL)*ha)))/3
        totals[2]+=dt*epsV/9
        totals[3]+=dt*inside*max(np.max(abs(vl)),np.max(abs(vr)))/9
        mah=max(mah,epsH)
        pts=np.stack((g,2*math.pi-g[::-1])); nxt=np.stack((gg,2*math.pi-gg[::-1]))
        wm=max(np.max(abs(hl)),np.max(abs(hr))); vm=max(np.max(abs(vl)),np.max(abs(vr)))
        if max(np.max(abs(pts)),np.max(abs(nxt)))>20:raise ValueError('vertex range')
        for p0,p1,p2 in ((pts[:,:-1],nxt[:,:-1],nxt[:,1:]),(pts[:,:-1],nxt[:,1:],pts[:,1:])):
            d1=p1-p0; d2=p2-p0; x1=d1[0]*d2[1]; x2=d1[1]*d2[0]
            totals[4]+=wm*np.sum(2e-7*abs(x1-x2)+1e-12*(abs(x1)+abs(x2)))/(12*np.pi)
        totals[5]+=2.e-7*dt*vm/9
        previous=hr
        g,ge=gg,gge
    totals[1]+=2*edge*np.max(abs(previous))/3
    if sharp:correlated+=2*edge*np.max(ratio*abs(previous))/3
    # The small additive allowance covers edge sums, norm summation, square
    # roots and endpoint clock uncertainty. Each piece remains independently usable.
    totals=totals*(1+2e-8)+2e-8
    return dict(part=part,parts=parts,N=n,bounds=totals.tolist(),
                maxCoordinateInterpolation=chaprice,maxHInterpolation=mah,\n                correlatedStokes=(1+2e-8)*correlated+2e-8,localRatio=max_ratio)

if __name__=='__main__':
    import matched_opposite_principal as producer
    from matched_opposite_triangle import mean as certified_mean
    area=Path(sys.argv[1]); part=int(sys.argv[2])
    n=int(sys.argv[3]) if len(sys.argv)>3 else 1024
    enclosure=run(area,part,8,n)
    producer.triangle_mean=certified_mean
    if n==1024:
        center=producer.run(area,part,8,n)
    else:
        orders=[(354,354),(355,355),(356,356),(355,354),(356,355),(3359,3359),(13441,13441)]
        center=producer.run(area,part,8,n,orders)
    print(json.dumps({'enclosure':enclosure,'center':center},sort_keys=True))
