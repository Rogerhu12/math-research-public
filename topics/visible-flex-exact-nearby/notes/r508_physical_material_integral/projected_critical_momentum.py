"""Inward critical propagation on the actual nonlinear P3/rotation zero (R556)."""
import argparse,json
from pathlib import Path
import numpy as np
from two_sided_critical_momentum import (
    Ball,Scalar,FullAngular,hi,lo,mag,upp,positive_ratio,positive_product,
    scalar_fields,q_at,radial_fields,intersect,exp,
)
from matched_critical_impulses import geometry,one_weight


def bounds(rows,key,index):
    return Ball.endpoints(min(r[key][index][0] for r in rows),max(r[key][index][1] for r in rows))


def lifted_cells(folder,side):
    Z=Scalar(folder/'meta.json',folder/'jets.bin')
    AF=FullAngular(Z,512)
    rows=[json.loads(line) for line in (folder/'metric.ndjson').read_text().splitlines()]
    caps=json.loads((folder/'aligned-metric.json').read_text())[side]
    if any(a['r']!=b['l'] for a,b in zip(rows,rows[1:])):raise ValueError('metric gap')
    R=Ball.endpoints(*caps[0]['root'])+Ball(0.,caps[0]['rootShift'])
    rr=np.array([a['l'] for a in rows]);eps=1-2*side
    ctr=(4.671418214845624,6.230920331077978)[side];mid=5.45176731631273
    seam=ctr+eps*.00014
    ll,hh=sorted((lo(R) if not side else hi(R),mid))
    extra=[ll,hh,5.05,6.,seam]
    extra.extend(ctr+eps*t for t in (.000005,.00001,.00002,.00005,.00009,.00012,.00024,.00048,
        .00096,.00192,.00384,.00768,.01536,.03072,.001,.003,.006,.01,.015,.025,.04))
    extra.extend(ctr+eps*r['t'][0] for r in caps if r['t'][0]<.00015)
    cuts=np.unique(np.r_[extra,rr,Z.times]);cuts=cuts[(cuts>=ll)&(cuts<=hh)]
    cells=[];edge=[1e9,-1e9,0.]
    rel=(.000021385,.001521384)[side];log_extra=(.000079433,.004400856)[side]
    for ind in (range(len(cuts)-1) if side==0 else range(len(cuts)-2,-1,-1)):
        l,r=cuts[ind:ind+2];dt=Ball(r)-Ball(l)
        t=(Ball.endpoints(l,r)-R)*eps;tmax=max(hi(t),0.)
        if hi(t)<0:continue
        inside=(r<=seam if side==0 else l>=seam)
        if inside:
            items=[h for h in caps if h['t'][1]>=lo(t) and h['t'][0]<=tmax]
            if not items:raise ValueError('missed moving root')
            mu=bounds(items,'kap',0)+bounds(items,'deltaKap',0)
            muv=bounds(items,'kap',1)+bounds(items,'deltaKap',1)
            inc=mu+Ball.endpoints(0.,tmax)*muv
            if lo(inc)<=.5*hi(mu):raise ValueError('weak signed root rate')
            u=bounds(items,'u',0)+bounds(items,'deltaU',0)
            ww=Ball.endpoints(min(h['w'][0] for h in items),max(h['w'][1] for h in items))
            dw=max(h['dlogW'] for h in items)
            w=ww*Ball.endpoints(1-1.001*dw,1+1.001*dw)
            kn=Ball.endpoints(0.,tmax)*mu
            kap=kn;slope=None;lint=Ball(0.)
        else:
            j=rr.searchsorted(l,'right')-1
            if j<0 or r>rows[j]['r']:raise ValueError('uncut metric panel')
            ub,kb,kpb,wb=radial_fields(rows[j],l,r);kap=(-kb).rng()
            if lo(kap)<=0:raise ValueError('interior lost sign')
            kn=kap*(1+Ball(0.,rel));u=ub.rng()+Ball(0.,1.4e-8);w=wb.rng()*(1+Ball(0.,2.2e-10))
            slope=eps*kpb.rng();mu=kn/Ball(tmax)
            lint=dt*Ball(max(0.,hi(slope)))/Ball(lo(kap))
            if lo(slope)>=0:
                # Exact base log antiderivative on every sign-definite physical piece.
                from decimal import Decimal,localcontext
                a,b=(l,r) if side==0 else (r,l)
                kh=hi((-radial_fields(rows[j],a,a)[1]).rng());kl=lo((-radial_fields(rows[j],b,b)[1]).rng())
                if kl<=0:raise ValueError('log endpoint')
                with localcontext() as ctx:
                    ctx.prec=50
                    lg=(Decimal.from_float(kh)/Decimal.from_float(kl)).ln().next_plus()
                    lint=Ball(max(0.,np.nextafter(float(lg)+1e-13,np.inf)))
        i=Z.times.searchsorted(l,'right')-1
        if i<0 or r>Z.times[i+1]:raise ValueError('uncut scalar panel')
        region='before' if r<=5.05 else ('after' if l>=6. else 'inside')
        vr,pr=scalar_fields(AF,i,l,r,region)
        v,a,aa,aaa=[x.rng() for x in vr]
        p,pa,paa,_=[x.rng() for x in pr]
        q,qa=[x.rng() for x in q_at(AF,i,l,r,region)]
        j2=w*w
        # The frozen degree-96 scalar is evaluated with the actual metric. The remaining
        # scalar difference has finite physical degree nine. Bounds are from the six
        # R539 group prices scaled by 2.24 plus the R536 quintic and x*d1*A.
        e=Ball(0.,.000032)
        C=intersect((aa+u*p)/j2-1+e,-7.61,-.386)
        S=intersect((q-u*p)/j2-1+e,-8.154,8.154)
        M=intersect((pa-u*a)/j2+e,-1.144,1.144)
        P=p+Ball(0.,6.7e-7);A=a+Ball(0.,4.2e-8)
        W=intersect(2*(v+Ball(0.,1.36e-8))-(P*P+A*A)/j2,.630,4.426)
        F=Ball(0.,.0006)
        h=eps*(u*S/C+P*F/(C*W));dw=-2*eps*P*(-kn/j2+F/W)/C
        ga=h-eps*u-dw;gd=-h-eps*u-dw
        ws=W.sqrt()
        a0=positive_ratio(positive_product(W,ws),-C)
        d0=positive_ratio(Ball(1.),positive_product(positive_product(j2,-C),ws))
        Q=positive_ratio(positive_product(w,-C),ws)
        local={}
        if lo(t)<.26:
            Ctheta=(aaa+u*pa)/j2+Ball(0.,.00032)
            Stheta=(qa-u*pa)/j2+Ball(0.,.00032)
            Mtheta=(paa-u*aa)/j2+Ball(0.,.00032)
            Wtheta=-2*(P*M+A*C)
            Ftheta=Stheta*C+S*Ctheta-2*M*Mtheta+kn*Wtheta/j2
            Htheta=eps*(u*(Stheta/C-S*Ctheta/(C*C))+((pa+Ball(0.,.0000061))*F+P*Ftheta)/(C*W)
                        -P*F*(Ctheta/C+Wtheta/W)/(C*W))
            local=dict(lwa=mag(Wtheta/W),ha=mag(Htheta),mu=Ball(lo(mu)))
            if l<=hi(R) and r>=lo(R):
                edge[0]=min(edge[0],lo(Q));edge[1]=max(edge[1],hi(Q))
                edge[2]=max(edge[2],hi(mag(Ctheta/C-Wtheta/(2*W))))
        cells.append(dict(H=h,ga=ga,gd=gd,a=a0,d=d0,q=Q,w=w,j=j2,W=W,F=F,k=upp(kn),
          kbase=kap,t=t,dt=dt,mu=mu,local=local,isgerm=inside,slope=slope,c=mag(M/C),
          km=Ball(lo(kn)) if not inside else None,logInt=lint))
    if not 0<edge[0]<edge[1]<10:raise ValueError('uncovered endpoint density')
    geometry(cells,side,(edge[0],edge[1],edge[2]))
    z=cells[-1]
    return dict(side=side,mid=mid,midA=hi(z['a']),midK=hi(z['k']),density=edge,
       cells=len(cells),strong=[one_weight(cells,side,1,h,log_extra) for h in (1.,2.,4.,8.)],
       weak=[one_weight(cells,side,0,h,log_extra) for h in (.25,.5,1.,2.)])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',required=True,type=int,choices=(0,1));a=p.parse_args()
    result=lifted_cells(a.data,a.side)
    a.out.write_text(json.dumps(result)+'\n')
    print('PRICE',json.dumps(result),flush=True)
