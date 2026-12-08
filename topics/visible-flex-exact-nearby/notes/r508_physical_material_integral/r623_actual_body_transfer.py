"""Transfer complete adaptive weak residuals from the signed cubic to the R607 operator."""
import argparse
import json
import math
from pathlib import Path

import numpy as np

from r607_negative_gauss_time import base_angles
from r607_negative_wave_trials import NORTH,SOUTH
from r607_south_physical_dtn import CollarBank,digest
from r623_adaptive_reference_residual import ENDPOINT

UP=1.00000001
TINY=1e-120
FIELD_SHA='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
XI=1.699863e-7
ETA=8.449e-13
SH=2e-14


def metric_denominator(l,u,clock,groups):
    # Reproduce the *majorant* multiplying delta W in the fifth recorded
    # positive term. No curvature zero is divided by in the PDE.
    g=np.array(groups['groups'])
    R=np.array(groups['upper'])
    j=np.searchsorted(g,l,side='right')-1
    lo=np.array([r['l'] for r in clock]);hi=np.array([r['r'] for r in clock])
    k=np.searchsorted(lo,l,side='right')-1
    ix=np.clip(k,0,len(clock)-1)
    if len(clock)!=2952 or not np.array_equal(lo[1:],hi[:-1]):
        raise ValueError('unknown material clock')
    old=1.0000002
    valid=(k>=0)&(u<=hi[-1])
    ig=R[j,8]*old
    iw=np.minimum(ig,np.where(valid,old/np.array([a['w'][0] for a in clock])[ix],np.inf))
    mag=np.array([max(abs(a['k'][0]),abs(a['k'][1])) for a in clock])
    m=np.minimum(R[j,15]*old,np.where(valid,old*mag[ix]*iw**2,np.inf))
    if np.any(m<=0) or np.any(j<0) or np.any(u>g[j+1]):
        raise ValueError('missing positive stored magnitude')
    return m/UP


def geometry(tape,clock,groups):
    if digest(tape)!=FIELD_SHA:raise ValueError('different signed field comparison')
    with np.load(tape) as z:
        l,u,terms,widths,pulse=[z[k] for k in
              ('left','right','terms','width_X','physicalSupport')]
    if not np.array_equal(widths,[0.,.0027,.0054]) or len(l)!=12877:
        raise ValueError('unexpected comparison widths or meridian')
    km=metric_denominator(l,u,clock,groups)
    shoulder=(l<4.671418214845624+1e-13)|(u>6.230920331077979-1e-13)
    delta_kclock=2501*1.723**2*ETA+pulse.astype(float)*XI
    all_delta=[]
    for j,width in enumerate(widths):
        x,m,cc,w,_,_=base_angles(width)
        x=np.where(shoulder,np.maximum(x,17.),x)
        m=np.where(shoulder,np.maximum(m,7.),m)
        cc=np.where(shoulder,np.maximum(cc,8.),cc)
        t=terms[j]
        dc=UP*t[:,1]/x+TINY
        dm=UP*t[:,2]/(2*m)+TINY
        dw=UP*t[:,4]/km+TINY
        if max(dc.max(),dw.max())>.001:raise ValueError('analytic half-plane containment')
        # The R501 base bounds hold on a wider physical strip .005.
        W=.56890-dw
        C=.24325-dc
        J=UP/W**1.5;dj=UP*1.5*dw/W**2.5
        f0=1.885e-9*math.exp(194*3*width)*UP
        # Filled original F_b as a finite degree-194 polynomial of y.
        # The complete typed, central angular coefficient is J*(M^2+KW)/C.
        # Subtract X_b*C_new in its numerator before division.
        dtyped=UP*(t[:,1]+t[:,2]+t[:,4]+t[:,5]+f0)/C
        dcoef=J*dc+7.525*dj
        scoef=J*dm+1.141*dj
        gcoef=J*dtyped+8.152*dj
        vcoef=2*(1.722**2*9.582*dj+delta_kclock*J)+3*1.723**2*J*(UP*t.sum(axis=1)+f0)/W
        all_delta.append(UP*np.stack((dcoef,scoef,gcoef,vcoef),axis=1)+TINY)
    # Cauchy disks use physical theta, not the threefold material coordinate X.
    deriv=UP*np.minimum(all_delta[1][:,:3]/.0009,all_delta[2][:,:3]/.0018)+TINY
    return l,u,all_delta[0],deriv


def compression(header):
    # Negative-band R497 strip .07158 in material X maps into |Im y|<.18.
    # Height-derivative coefficients have y degrees 98,97,96 and W has
    # Re W>.37684. The radial potential has no polynomial amplification.
    supremum=np.array([2e9,2.5e8,2e9,260.])
    n=709;q=math.exp(-.07158)
    tail=UP*2*supremum*math.exp(-.07158*n)/(1-q)
    dtail=UP*3*tail*(n+q/(1-q))
    compressed=UP*(11*np.asarray(header[2:6])+tail)+TINY
    return UP*(compressed+tail)+TINY,UP*(2124*compressed[:3]+dtail[:3])+TINY


def overlap(l,r,a,b):
    # The price file uses independently rounded floating endpoints, and its
    # time RMS norms refer to the exact underlying dyadic step.
    lo=np.searchsorted(r,a-SH,side='left')
    hi=np.searchsorted(l,b+SH,side='right')
    if lo>=hi or l[lo]>a+SH or r[hi-1]<b-SH:
        raise ValueError(('missing true coefficient',a,b,lo,hi))
    weight=np.maximum(0.,np.minimum(r[lo:hi],b+SH)-np.maximum(l[lo:hi],a-SH))
    return slice(lo,hi),UP*weight+1e-100


def piece(row,bank,l,r,G,Ga):
    native=int(row[0]);a,b,w=row[1:4]; gn,gan,rn=row[4:7]
    h,p,ht,pt,ha,hta,haa=row[11:18]
    lower,cb,cba,iba=row[18:22]
    sel,dt=overlap(l,r,a,b)
    be,bea=compression(bank.rows[native][0])
    rates=G[sel]+be
    derivatives=Ga[sel]+bea
    mx=UP*np.max(rates,axis=0)+TINY
    ma=UP*np.max(derivatives,axis=0)+TINY
    # sqrt(length) ||delta||_L2(time) times the actual step RMS of the wave.
    av=UP*np.sqrt(w*(dt@(rates*rates)))+TINY
    aa=UP*np.sqrt(w*(dt@(derivatives*derivatives)))+TINY
    floor=(lower-mx[0])/UP-TINY
    if floor<=.005:raise ValueError(('coefficient sign',native,floor))
    c=UP*(cb*lower+mx[1])/floor
    # Bound |S/D| relative to the polynomial quotient before differentiating.
    diffq=UP*(mx[1]+cb*mx[0])/floor
    da=UP*iba*lower*lower
    dc=UP*(cba*lower+diffq*da+ma[1]+c*ma[0])/floor
    ia=UP*(da+ma[0])/floor**2
    g=w*gn+av[0]*ht+av[1]*ha
    ga=w*gan+aa[0]*ht+av[0]*hta+aa[1]*ha+av[1]*haa
    rr=w*rn+aa[1]*ht+av[1]*hta+aa[2]*ha+av[2]*haa+av[3]*h
    # L1_t norm of a pair is bounded by the SUM of the two integral
    # norms; using hypot of independently integrated components is unsafe.
    first=(g+ga)/floor+ia*g
    second=rr+c*ga+dc*g
    generator=UP*np.array([first+second,first,second,g,ga,rr])+TINY
    # Legendre point evaluation on degree <=7 gives sup_t ||u|| <=8 RMS.
    # These weighted squared masses are compatible on distinct time meshes.
    effective=np.minimum(mx,64*UP*(dt@rates)/w)*UP+TINY
    state=np.array([h,ht,ha])
    weighted=w*effective[:,None]*(state[None,:]**2)*UP+TINY
    zero=w*np.array([h*h,ht*ht,gn*gn,rn*rn])+TINY
    g_rms=gn+mx[0]*ht+mx[1]*ha
    return generator,UP*np.r_[zero,weighted.ravel(),w*g_rms*g_rms,w*g_rms*g_rms/floor**2]+TINY


def pad(endpoint,which,tau):
    # Constant height and pressure extension over the strict root uncertainty.
    with np.load(endpoint) as e:
        h,p=e[which][:,0,:].T
    n=3*np.arange(len(h));norm=lambda a:float(UP*np.linalg.norm(a)+TINY)
    H,P,Ha,Pa,Haa=map(norm,(h,p,n*h,n*p,n*n*h))
    # Shared complex root-neighborhood absolute estimates, see the proof.
    g=P+3*Ha
    ga=Pa+1700*Ha+3*Haa
    rr=2000*H+420000*Ha+750*Haa
    return UP*tau*np.array([(g+ga)*100+50000*g+rr+5*ga+3000*g,
                            (g+ga)*100+50000*g,rr+5*ga+3000*g,g,ga,rr])+TINY


def main(bank_path,tape,metrics,notes,bundles,ckroot,out):
    groupfile=notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'
    clock=list(metrics.rglob('metric.json'))
    if len(clock)!=1 or digest(clock[0])!='6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e':raise ValueError('ambiguous original clock')
    l,r,G,Ga=geometry(tape,json.loads(clock[0].read_text()),json.loads(groupfile.read_text()))
    bank=CollarBank(bank_path,SOUTH[1],NORTH[0])
    out.mkdir(exist_ok=True,parents=True)
    moments={};endpoint_norm={}
    for direction,key in [('south-to-north','sn'),('north-to-south','ns')]:
        cp=ckroot/key/'checkpoint.json';end=ckroot/key/'endpoints.npz'
        ck=json.loads(cp.read_text())
        if digest(end)!=ENDPOINT[direction] or ck['identity']['bank']!=bank.files:raise ValueError('bad original wave')
        alls=[]
        for f in sorted(bundles.glob('*/*.json')):
            meta=json.loads(f.read_text())
            if meta.get('direction')!=direction:continue
            a=f.with_suffix('.npz')
            if digest(a)!=meta['output']:raise ValueError('wrong positive moment package')
            with np.load(a) as data:alls.append((meta['first'],meta['end'],data['rows']))
        alls.sort(key=lambda e:e[0])
        if not alls or alls[0][0]!=0 or alls[-1][1]!=3930 or any(x[1]!=y[0] for x,y in zip(alls,alls[1:])):
            raise ValueError('incomplete body')
        data=np.vstack([x[2] for x in alls])
        price=[piece(z,bank,l,r,G,Ga) for z in data]
        sums=np.array([v[0] for v in price])
        m=np.zeros((3930,len(price[0][1])))
        np.add.at(m,data[:,0].astype(int),np.array([v[1] for v in price]))
        moments[key]=UP*m+TINY
        with np.load(end) as e:
            for qname,loc in [('initial',key[0]),('terminal',key[1])]:
                hh,pp=e[qname][:,0,:].T
                endpoint_norm[key,loc]=UP*np.array([np.linalg.norm(hh),np.linalg.norm(3*np.arange(len(hh))*hh),np.linalg.norm(pp)])+TINY
        near=pad(end,'initial',(SOUTH[1]-SOUTH[0]+5e-15) if key=='sn' else (NORTH[1]-NORTH[0]+5e-15))
        far=pad(end,'terminal',(NORTH[1]-NORTH[0]+5e-15) if key=='sn' else (SOUTH[1]-SOUTH[0]+5e-15))
        whole=UP*np.sum(sums,axis=0)+near+far+TINY
        output=out/(key+'-physical-source.npz')
        np.savez_compressed(output,times=data[:,1:4],fees=sums,pads=np.stack((near,far)),whole=whole)
        result=dict(direction=direction,cells=len(data),modelOnly=float(UP*(data[:,3]@data[:,7])),
            fullGeneratorL1=whole.tolist(),shortRootPads=[near.tolist(),far.tolist()],
            materialResidualSupport=float(r[-1]-l[0]),outputSHA=digest(output))
        (out/(key+'-physical-source.json')).write_text(json.dumps(result,sort_keys=True)+'\n')
        print('R607_TRUE_ADAPTIVE_SOURCE',json.dumps(result,sort_keys=True),flush=True)
    def scalar(f,z):
        pair=lambda a,b:float(UP*np.sum(np.sqrt(a*b))+TINY)
        # First 4 slots are h,ht,g_ref,R_ref. Then 4 coefficient times
        # 3 field energy slots for h,ht,htheta. The last two are full g,g/D.
        fG=f[:,4:16].reshape(-1,4,3)
        zG=z[:,4:16].reshape(-1,4,3)
        charges=[pair(f[:,2],z[:,1]),pair(f[:,3],z[:,0]),
             pair(fG[:,0,1],zG[:,0,1]),
             pair(fG[:,1,1],zG[:,1,2])+pair(fG[:,1,2],zG[:,1,1]),
             pair(fG[:,2,2],zG[:,2,2]),pair(fG[:,3,0],zG[:,3,0])]
        cross=min(pair(f[:,16],z[:,17]),pair(f[:,17],z[:,16]))
        return dict(referenceG=charges[0],referenceR=charges[1],trueDSGV=charges[2:],
               weakActionUpper=UP*sum(charges)+TINY,additionalCanonicalGProduct=cross,
               canonicalActionUpper=UP*(sum(charges)+cross)+TINY)
    report={k:scalar(moments[k],moments[other]) for k,other in [('sn','ns'),('ns','sn')]}
    pweak=0.;pgg=0.
    for endkey,span in [('s',SOUTH),('n',NORTH)]:
        h,a,p=endpoint_norm['sn',endkey]
        v,va,q=endpoint_norm['ns',endkey]
        d=span[1]-span[0]+5e-15
        pweak+=d*(750*a*va+2000*h*v)
        pgg+=d*100*(p+3*a)*(q+3*va)
    for v in report.values():
        v['rootPadWeak']=UP*pweak+TINY
        v['rootPadGProduct']=UP*pgg+TINY
        v['wholeCanonicalActionUpper']=UP*(v['canonicalActionUpper']+pweak+pgg)+TINY
    (out/'paired-physical-actions.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('ACTUAL_TWO_TRIAL_BODY_ACTION',json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('bank','tape','metrics','notes','bundles','checkpoints','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.bank,a.tape,a.metrics,a.notes,a.bundles,a.checkpoints,a.out)
