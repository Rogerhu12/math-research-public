"""Closed physical equal-foot moments at the R607 meridian, including actual port conventions."""
import argparse
import json
import math
from decimal import Decimal,localcontext
from pathlib import Path
import numpy as np
from numba import njit
import r617_material_temporal_normal_form as tm
import r617_jost_dictionary as jd

NA,NF,NK=128,20,12
PERIOD=(1114-3*math.sqrt(3))*math.pi/(3*1693)
SHIFT=3.011e-12
R=.0008
M0=(20.35,2.1964)
M1=(20.54,2.27355)


def block_ranges(rows,q):
    dt=rows[:,1]-rows[:,0]
    zl=dt*np.sqrt(q[:,0]);zh=dt*np.sqrt(q[:,1])
    ts=rows[0,0]-tm.ROOT[0];tn=tm.ROOT[1]-rows[-1,1]
    def start(mu,t,shift):
        return (2/3)*math.sqrt(mu)*(t+shift)**1.5
    al=(start(M0[0],ts,-SHIFT)+np.r_[0.,np.cumsum(zl[:-1])])*(1-5e-10)
    ah=(start(M1[0],ts,SHIFT)+np.cumsum(zh))*(1+5e-10)
    bl=(start(M0[1],tn,-SHIFT)+np.r_[np.cumsum(zl[:0:-1])[::-1],0.])*(1-5e-10)
    bh=(start(M1[1],tn,SHIFT)+np.cumsum(zh[::-1])[::-1])*(1+5e-10)
    north=rows[:,2]!=0
    e0=np.maximum(.7369748*np.where(north,bl,al)/(PERIOD+2e-15),
                 1-1.216867*np.where(north,ah,bh)/(PERIOD-2e-15))-2e-15
    e1=np.minimum(1.216867*np.where(north,bh,ah)/(PERIOD-2e-15),
                 1-.7369748*np.where(north,al,bl)/(PERIOD+2e-15))+2e-15
    begin=tm.ROOT[0]+R-SHIFT-2e-14;end=tm.ROOT[1]-R+SHIFT+2e-14
    dt=np.maximum(0,np.minimum(rows[:,1],end)-np.maximum(rows[:,0],begin))
    keep=np.flatnonzero(dt>0)
    if np.any(e0[keep]<=0) or np.any(e1[keep]>=1) or np.any(e0[keep]>=e1[keep]):
        raise ValueError("positive inward action")
    out=[];low=high=first=last=None
    for i in keep:
        a,b=float(e0[i]),float(e1[i])
        l,h=(a,b) if first is None else (min(low,a),max(high,b))
        ratio=max(h/l,(1-l)/(1-h))
        if last is not None and (ratio>2.49 or north[last]!=north[i]):
            out.append((first,last+1,low,high,int(north[last])));first=None
        if first is None:first=i;low=a;high=b
        else:low=min(low,a);high=max(high,b)
        last=i
    out.append((first,last+1,low,high,int(north[last])))
    width=max(max(b/a,(1-a)/(1-b)) for _,_,a,b,_ in out)
    if width>2.49000001:raise ValueError(("single material cell",width))
    return dt,e0,e1,out,width


@njit
def integrate(lo,hi,up,um,rp,rm,dt,e0,e1,z0,z1,north,crt,period,ng):
    deg=crt.shape[0]
    outlo=np.zeros((2,deg,ng));outhi=np.zeros_like(outlo)
    absolute=0.;minhits=999999
    for i in range(len(dt)):
        low=1e300*np.ones((2,deg,ng));high=-low
        hits=np.zeros((2,ng),np.int64)
        for y in range(lo.shape[1]):
            fl=(up[i,y,0]-um[i,y,1])/6
            fh=(up[i,y,1]-um[i,y,0])/6
            if north!=0:fl,fh=period-fh,period-fl
            fl=max(e0[i],fl/period-8e-14);fh=min(e1[i],fh/period+8e-14)
            if fl>fh:raise ValueError("inconsistent characteristic action")
            al=max(-1.,2*(fl-z0)/(z1-z0)-1-1e-10)
            ah=min(1.,2*(fh-z0)/(z1-z0)-1+1e-10)
            tl=np.ones(deg);th=np.ones(deg);tl[1]=al;th[1]=ah
            for k in range(2,deg):
                tl[k]=2*al*tl[k-1]-tl[k-2];th[k]=2*ah*th[k-1]-th[k-2]
            for k in range(deg):
                v=max(-1.,min(tl[k],th[k])-2e-11)
                w=min(1.,max(tl[k],th[k])+2e-11)
                for j in range(1,k):
                    if al-2e-14<=crt[k,j]<=ah+2e-14:
                        if j%2:v=-1.
                        else:w=1.
                tl[k]=v;th[k]=w
            for g in range(2):
                u=up[i,y] if g==0 else um[i,y]
                rs=rp[i,y] if g==0 else rm[i,y]
                ro=rm[i,y] if g==0 else rp[i,y]
                dl=.5*(1+max(.7369748,ro[0])/min(1.216867,rs[1]))
                dh=.5*(1+min(1.216867,ro[1])/max(.7369748,rs[0]))
                a=min(lo[i,y]*dl,lo[i,y]*dh);b=max(hi[i,y]*dl,hi[i,y]*dh)
                pad=3e-10*(max(abs(a),abs(b))+1e-65);a-=pad;b+=pad
                left=int(math.floor(ng*(u[0]-1e-10)/(2*math.pi)+.5))
                right=int(math.floor(ng*(u[1]+1e-10)/(2*math.pi)+.5))
                if right-left>=ng:left=0;right=ng-1
                for node in range(left,right+1):
                    cell=node%ng;hits[g,cell]+=1
                    for k in range(deg):
                        l=min(tl[k]*a,tl[k]*b,th[k]*a,th[k]*b)
                        h=max(tl[k]*a,tl[k]*b,th[k]*a,th[k]*b)
                        low[g,k,cell]=min(low[g,k,cell],l)
                        high[g,k,cell]=max(high[g,k,cell],h)
        if np.min(hits)<=0:raise ValueError("uncovered label bin")
        minhits=min(minhits,np.min(hits))
        outlo+=dt[i]*low;outhi+=dt[i]*high
        absolute+=dt[i]*max(np.max(np.abs(low)),np.max(np.abs(high)))
    fee=5e-10*(absolute+1e-60)
    return outlo-fee,outhi+fee,absolute,minhits


def fejer(lo,hi):
    n=lo.shape[-1];v=lo/2+hi/2;k=np.arange(n)
    c=np.fft.fft(v,axis=-1)/n*(1-k/n)
    nbig=16*n
    def evaluate(d):
        array=np.zeros((*c.shape[:-1],nbig),dtype=complex)
        array[...,:n]=d;array[...,-n+1:]=d[...,1:][...,::-1].conj()
        return np.fft.ifft(array,axis=-1).real*nbig
    val=evaluate(c);dv=evaluate(1j*k*c);d2=2*np.sum(abs(c)*k*k,axis=-1)
    ix=(16*np.arange(n)[:,None]+np.arange(-8,9))%nbig
    rad=np.pi/nbig
    diff=rad*abs(dv[...,ix])+rad*rad/2*d2[...,None,None]
    low=np.min(val[...,ix]-diff,axis=-1);high=np.max(val[...,ix]+diff,axis=-1)
    err=np.maximum(hi-low,high-lo)
    scale=np.max(np.maximum(abs(lo),abs(hi)),axis=-1)
    return c,np.max(err,axis=-1)+1e-9*(1e-60+scale)


def price(coef,err,bins,width):
    prices=[]
    for first in (0,355,4096,80000,170000):
        cc=coef[:,bins[:,1]>=first]
        amp=np.max(np.sum(abs(cc),axis=-1),axis=1)+1e-8
        dc=cc[:,:,0].copy();dc[:,:,0]-=1
        diff=np.max(np.sum(abs(dc),axis=-1),axis=1)+1e-8
        raw=np.zeros((len(err),2));corrected=np.zeros_like(raw)
        for p in range(NF):
            for q in range(NF):
                e=(err[:,:,p+q]+err[:,:,abs(p-q)])/2
                raw+=(amp[:,p]*amp[:,q])[:,None]*e
                if p==q==0:corrected+=(diff*(1+amp[:,0]))[:,None]*e
                else:corrected+=(amp[:,p]*amp[:,q])[:,None]*e
        headroom=(1/.63 if first==0 else (1+3*first)/(6*first))*math.sqrt(3)
        core=28.338516+24.177439+.000012005
        b0=(1+5/(36*(1+3*first/4.59)))*(1+.791509/(6*math.sqrt(2)))/math.sqrt(.754)
        c0=2*headroom*core*b0*b0;c1=c0+2*headroom*core/.754
        corecdf={355:(194.880634,166.265398),80000:(23.825785,75.770304),
                 170000:(16.604706,59.400856)}
        if first in corecdf:c1=min(c1,2*headroom*(sum(corecdf[first])+.000082557))
        eps=jd.compression(width,NF,NK)
        rep=2*headroom*jd.RULE_MASS*(2*b0*eps+eps*eps)
        h=headroom*(1+3e-8)
        prices.append(dict(first=first,bodyFull=(h*np.sum(raw,axis=0)).tolist(),
            bodyCorrection=(h*np.sum(corrected,axis=0)).tolist(),coreFull=c0*(1+3e-8),
            coreCorrection=c1*(1+3e-8),scalarApprox=rep*(1+3e-8),
            worstId=int(np.argmax(np.max(corrected,axis=1))),worst=float(h*np.max(corrected))))
    return prices


def main(data,aligned,basis,out):
    d=tm.inputs(data,aligned);hl=[];ql=[]
    for i in range(16):
        with np.load(tm.one(data,f"r607-signed-material-{i:02d}.npz")) as f:
            hl.append(f["physical"][:,8:12]);ql.append(f["clock"][:,0])
    h=np.concatenate(hl).astype(float);q=np.concatenate(ql).astype(float)
    del hl,ql
    dt,e0,e1,bs,width=block_ranges(d["rows"],q)
    deg=2*NF-1;critical=np.zeros((deg,deg))
    with localcontext() as ctx:
        ctx.prec=78
        for k in range(2,deg):
            for j in range(1,k):
                critical[k,j]=float(jd.cos_decimal(jd.PI_DEC*j/k))
    moments=[];errors=[];centers=[];radii=[];masses=[]
    for begin,end,a,b,north in bs:
        sl=slice(begin,end)
        l,u,mass,count=integrate(d["caplo"][sl],d["caphi"][sl],h[sl,0],h[sl,1],
            h[sl,2],h[sl,3],dt[sl],e0[sl],e1[sl],a,b,north,critical,PERIOD,NA)
        c,e=fejer(l,u);moments.append(c);errors.append(e)
        centers.append((l+u)/2);radii.append((u-l)/2);masses.append((float(mass),int(count)))
    with np.load(tm.one(basis,"indices-and-ends.npz")) as f:
        mag=f["magnitudes"];south,north=f["south"],f["north"]
        if len(mag)!=94546 or abs(float(f["S"])-PERIOD)>2e-15:
            raise ValueError("published finite basis changed")
    bins=jd.shells(0,int(mag[-1]));inward=np.array([[b[2],b[3]] for b in bs])
    sign=np.array([1-2*b[4] for b in bs])
    coef,res=jd.form_tables(inward,sign,bins,PERIOD,NF,NK)
    errors=np.asarray(errors);prices=price(coef,errors,bins,width)
    out.mkdir(exist_ok=True,parents=True)
    path=out/"jost-moment-dictionary.npz"
    np.savez_compressed(path,magnitudes=mag,south=south,north=north,bins=bins,inward=inward,
        direction=sign,blocks=np.asarray(bs),coefficients=coef,moments=np.asarray(moments),
        errors=errors,angularCenter=np.asarray(centers),angularRadius=np.asarray(radii),period=PERIOD)
    rec=dict(mask=len(mag),signedModes=2*len(mag)-1,sourceRows=len(dt),
        retainedRows=int(np.sum(dt>0)),blocks=len(bs),width=float(width),shells=len(bins),
        ntime=NF,nfreq=NK,nangle=NA,scalarResidual=res,prices=prices,betaRuleNodes=201,
        materialMassByBlock=masses,omittedRegion="two actual .0008 cores, separately priced",
        member=tm.sha(path))
    (out/"jost-moment-dictionary.json").write_text(json.dumps(rec,indent=2)+"\n")
    print("TRUE_JOST_DICTIONARY",json.dumps({k:v for k,v in rec.items() if k!="materialMassByBlock"}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("data","aligned","basis","out"):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.data,a.aligned,a.basis,a.out)
