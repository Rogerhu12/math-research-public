"""Signed full-meridian Green pairing for the two saved, independently cap-launched waves."""
import argparse
import ctypes
import gzip
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r607_negative_wave_reference_residual import bernstein, gauss
from r607_negative_wave_trials import SOUTH,NORTH
from r607_south_physical_dtn import CollarBank,digest
from r623_actual_body_transfer import compression
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Cubic,Synthesis
from r634_physical_midpoint_seeds import certified_geometry,select
from r634_two_cap_incidences import CAP_PRIMITIVE,FREE,MID,ORDER,unique
from r634_critical_cap_residuals import G0,G1,E,B,EPS,R,root,tent

UP=1.00001
PAD=1e-70
TIMES=tuple(map(Q,(SOUTH[0],SOUTH[1])))+(MID,)+tuple(map(Q,(NORTH[0],NORTH[1])))

def cells(dir_,meta,reverse):
    for fname,sha,n in (reversed(meta["blocks"]) if reverse else meta["blocks"]):
        path=dir_/fname
        assert digest(path)==sha
        with np.load(path,allow_pickle=False) as f:
            controls=f["controls"]
            indices=f["indices"]
            assert controls.shape==(n,4,ORDER+1,5,2) and indices.shape==(n,4)
            for tag,c in zip(indices[::-1] if reverse else indices,controls[::-1] if reverse else controls):
                yield tuple(tag),c

def wave(control,width,basis,slope,fft,weights):
    freq=3*np.arange(ORDER+1)
    rate=3*np.diff(control,axis=0)/width
    en=np.einsum("qi,imks->sqkm",basis,control)
    yt=np.einsum("qi,imk->qkm",slope,rate[:,:,:,0])
    y,p=en
    modes=np.stack((y,yt,-y*freq,p),axis=2)
    scale=np.full(ORDER+1,math.sqrt(2));scale[0]=1.
    out=fft.grid(modes*scale,[0,0,1,0]).transpose(2,0,1,3)
    sc=np.max(abs(control),axis=0)*1.415*UP
    st=np.max(abs(rate[:,:,:,0]),axis=0)*1.415*UP
    caps=np.stack((sc[:,:,0].sum(axis=0),st.sum(axis=0),np.sum(sc[:,:,0]*freq[:,None],axis=0),sc[:,:,1].sum(axis=0)))
    rms=np.sqrt(np.einsum("q,sqk->sk",weights,np.mean(out*out,axis=-1)))
    return out,caps,UP*(rms+5e-10*caps)+PAD

def products(a,b,c,weights):
    # Input shape quadrature, five rays, angular samples. Return north rows by south columns.
    return np.einsum("qnk,qjk->nj",a*weights[:,None,None]*c[:,None,:],b,optimize=True)/a.shape[-1]

def sample_pair(south,north,left,right,cubic,changes,amin,amax,root_pad,quad):
    nodes,weights,basis,slope,fft=quad
    width=float(right-left)
    C,cb,cr=wave(south,width,basis,slope,fft,weights)
    T,tb,tr=wave(north,width,basis,slope,fft,weights)
    d,s,g,v=cubic.at(left,right,nodes)[:4]
    D,S,G,V=cubic.maximum[:4]
    ms=C[3]+d[:,None,:]*C[1]+s[:,None,:]*C[2]
    mn=T[3]+d[:,None,:]*T[1]+s[:,None,:]*T[2]
    def moments(raw,cap,actualRMS):
        envelope=cap[3]+D*cap[1]+S*cap[2]
        norm=UP*(np.sqrt(weights@np.mean(raw*raw,axis=-1))+5e-10*envelope)+PAD
        diff=changes[0]*actualRMS[1]+changes[1]*actualRMS[2]
        return envelope,norm,UP*diff+PAD
    mc,msnorm,ds=moments(ms,cb,cr)
    mt,mnnorm,dn=moments(mn,tb,tr)
    assert 0<amin<=amax
    # True -1/D is positive. Shift by a constant so that every named
    # integral stays a degree <=12 polynomial in time and order <=1672 in X.
    il=1/amax;iu=1/amin
    pos=(il+iu)/2
    rad=UP*((iu-il)/2+1e-12*iu)+PAD
    bank=((1,1,d,D,changes[0]),(1,2,s,S,changes[1]),(2,1,s,S,changes[1]),
          (2,2,g,G,changes[2]),(0,0,v,V,changes[3]))
    center=np.zeros((5,5));err=np.zeros_like(center);moment=np.zeros_like(center)
    change=np.zeros_like(center)
    calc=np.zeros_like(center)
    for i,j,co,am,da in bank:
        if root_pad:
            # The exact cut is inside this cell. Charge the full integral
            # of the absolute value; no quadrature is made on an unknown segment.
            err+=(am+da)*np.outer(tr[i],cr[j])
        else:
            center+=products(T[i],C[j],co,weights)
            change+=da*np.outer(tr[i],cr[j])
            calc+=am*np.outer(tb[i],cb[j])
    if root_pad:
        err+=iu*np.outer(mnnorm+dn,msnorm+ds)
    else:
        center+=pos*products(mn,ms,np.ones_like(d),weights)
        moment=rad*np.outer(mnnorm,msnorm)+iu*(np.outer(mnnorm,ds)+
                np.outer(dn,msnorm)+np.outer(dn,ds))
        calc+=pos*np.outer(mt,mc)
    calc=UP*5e-9*calc+PAD
    return width*center,UP*width*np.stack((change,moment,calc,err))+PAD

def cap_first(e,cap,opposite,free,tail):
    """R614 free-pressure bound, evaluated on the actual opposite literal heights."""
    side=("south","north")[e]
    f=cap[side]
    h=opposite[:,:,0]
    gram=np.array(f["form"])+np.eye(5)*float(R[e])
    rad=np.array(f["entryRadius"])
    v=h[:5]
    # Both original cap solves constrain the same material even boundary basis.
    d0=np.einsum("ik,ij,jk->k",v,gram,v)+np.einsum("ik,ij,jk->k",abs(v),rad,abs(v))
    d0+=1e-10*np.sum(abs(v),axis=0)**2+PAD
    assert np.min(d0)>=0
    kval=np.array([float(tent(e,i)) for i in range(5,len(h))])
    en=UP*(np.sqrt(d0)+np.sqrt(np.sum(kval[:,None]*h[5:]**2,axis=0)))+PAD
    r=np.array(E[e],dtype=float)
    b=np.array(B[e],dtype=float)+float(EPS[e])+tail
    return UP*(np.outer(r,en)+np.outer(b,np.linalg.norm(h,axis=0)))+PAD

def run(work,out):
    dirs=[unique(work/"incidents",side+"-cap-physical-data.npz").parent for side in ("south","north")]
    meta=[json.loads((p/"receipt.json").read_text()) for p in dirs]
    bank_path=unique(work/"original","material-eight-shard-0-47927124421/rows.bin")
    bank=CollarBank(bank_path.parent.parent,SOUTH[0]-1e-13,NORTH[1]+1e-13)
    assert bank.files=={f"material-eight-shard-{i}-47927124421":sha for i,sha in enumerate(BANK_SHA)}
    geo_file=unique(work/"actual","full-material-coefficient-budgets.json.gz")
    original_sha=digest(geo_file)
    edges,delta,_=certified_geometry(geo_file,work/"weak-prices-temp.json.gz")
    with gzip.open(geo_file,"rt") as f: gd=json.load(f)["rows"]
    limits=np.array([[x["G"]["amin"],x["G"]["Amax"]] for x in gd],dtype=float)
    del gd
    ways=[];dp=[];inp=[]
    for e,(p,m,side) in enumerate(zip(dirs,meta,("south","north"))):
        src=p/(side+"-cap-physical-data.npz")
        assert m["result"]==("5c6615d51718d27871fb7ebbd093d95793c9642f3af4e8a71b9939157db708d9","7cbae3d8e1dd4bfddcca7c3d3b837c0f3a186e4e964f5abcf4770a154a2c2983")[e] and m["bodyGeometry"]==original_sha and m["banks"]==BANK_SHA and digest(src)==m["result"]
        assert m["capPrimitive"]==CAP_PRIMITIVE[side] and m["freeRows"]==FREE[side]
        assert m["side"]==side and tuple(map(Q,m["spans"]))==TIMES
        z=np.load(src,allow_pickle=False)
        ways.append(z["opposite"]);dp.append(z["truncatedPrimitiveTail"])
        cap_file=unique(work/"free",side+"-cap-trial-and-all-primitive.npz")
        assert digest(cap_file)==CAP_PRIMITIVE[side]
        inp.append(np.load(cap_file,allow_pickle=False)["rootModelFreePressure"][:ORDER+1])
    n,w=gauss(7);fft=Synthesis(ctypes.CDLL(str((work/"synthesis.so").resolve())),2048)
    quad=n,w,bernstein(3,n),bernstein(2,n),fft
    centered=np.zeros((5,5));rounding=np.zeros((4,5,5))
    previous=TIMES[0];count=0
    for l,r in itertools.zip_longest(cells(dirs[0],meta[0],False),cells(dirs[1],meta[1],True)):
        assert l is not None and r is not None and l[0]==r[0]
        (i,lf,rt,k),X=l;Y=r[1];i,k=int(i),int(k)
        a,b=map(Q,bank.rows[i][0][:2]);left,right=max(a,TIMES[k]),min(b,TIMES[k+1])
        assert previous==left<right and (lf,rt)==(float(left),float(right))
        ls=select(edges,left,right)
        changes=UP*(np.max(delta[ls],axis=0)+compression(bank.rows[i][0])[0])+PAD
        center,error=sample_pair(X,Y,left,right,Cubic(bank,i,fft),changes,
            np.min(limits[ls,0])/UP,np.max(limits[ls,1])*UP,k in (0,3),quad)
        centered+=center;rounding+=error
        previous=right;count+=1
    assert previous==TIMES[-1] and count==meta[0]["cells"]==meta[1]["cells"]
    # p_N(its root)=-P_N, p_S(its root)=+P_S with canonical positive tau momentum.
    ends= -inp[1].T@ways[0][:,:,0] -ways[1][:,:,0].T@inp[0]
    rounding[2]+=1e-10*(abs(inp[1]).T@abs(ways[0][:,:,0])+abs(ways[1][:,:,0]).T@abs(inp[0]))+PAD
    cap=json.loads(unique(work/"free","cap-bilinear-test.json").read_text())
    endpoint=cap_first(0,cap,ways[1],work/"free",dp[0]).T+cap_first(1,cap,ways[0],work/"free",dp[1])
    critfile=work/"critical-costs.json";crit=json.loads(critfile.read_text())
    # Each half integral has G0/G1 on its own inward propagation.
    # The full first volume term was evaluated above; all terms here are quadratic.
    V=np.array([m["total"] for m in meta]);V=np.stack((V[:,:2].sum(axis=1),V[:,2:].sum(axis=1)),axis=1)*UP
    assert V.shape==(2,2,2,5)
    wmid=np.array(crit["weakMiddle"],dtype=float)
    zweak=np.array(crit["scaledWeakInward"],dtype=float)
    zmax=(2.905081,.935773)
    capcap=np.array(crit["double"],dtype=float)
    localVolume=[];capVol=[]
    def mul(n,s):
        return np.outer(n,s)
    g0=list(map(float,G0));g1=list(map(float,G1))
    # Integrate the opposite literal residual against the near-ended discrepancy.
    # At a general slice sqrt(sup a)/2 <2.5 also prices the original pressure mean.
    for e in range(2):
        v=V[e,e];f=V[1-e,e]
        term=np.minimum(mul(f[1],g0[e]*v[0]),mul(f[0],g1[e]*v[1]))*zmax[e]
        ce=mul(f[1],zweak[e])
        localVolume.append(2.5*(term.T if e else term))
        capVol.append(2.5*(ce.T if e else ce))
    mv=.3951*np.minimum(mul(g0[1]*V[1,1,0],g1[0]*V[0,0,1]),mul(g1[1]*V[1,1,1],g0[0]*V[0,0,0]))
    mc=.3951*(mul(wmid[1],g1[0]*V[0,0,1])+mul(g1[1]*V[1,1,1],wmid[0]))
    R=UP*(np.sum(rounding,axis=0)+endpoint+sum(localVolume)+sum(capVol)+mv+mc+capcap)+PAD
    total=centered+ends
    result={"center":total,"signedEnd":ends,"signedInterior":centered,"radius":R,"lo":total-R,"hi":total+R,
        "coefficientErrors":rounding,"linearCaps":endpoint,"farSourceNearVolume":localVolume,
        "farSourceNearCap":capVol,"midVolumeVolume":mv,"midVolumeCap":mc,"midCapCap":capcap}
    assert all(np.isfinite(v).all() for v in map(np.asarray,result.values()))
    report={k:np.asarray(v).tolist() for k,v in result.items()}
    report.update(criticalSHA256=digest(critfile),incidentSHA256=[m["result"] for m in meta],cells=count)
    out.write_text(json.dumps(report,sort_keys=True)+"\n")
    print("R634_COMPLETE_CAP_PAIRING",json.dumps({"lo":report["lo"],"hi":report["hi"],"sha":digest(out)}),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("work",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.work,a.out)
