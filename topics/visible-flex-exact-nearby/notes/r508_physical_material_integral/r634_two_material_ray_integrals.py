"""Two certified action restrictions and signed densities on the original material-time tapes."""
import argparse
import json
from pathlib import Path
import numpy as np
from numba import njit
import r617_material_temporal_normal_form as tm

NS, NU = 144, 128
START, STOP = 1/16, 5/8

def larger(x):
    return np.nextafter(np.asarray(x)*(1+2e-8)+1e-220,np.inf)


def clocks(data, files):
    zhigh=[]
    rlo=[]
    rhi=[]
    for path in files:
        with np.load(path) as f:
            r=f["physical"][:,10:12].astype(np.float64)
            zhigh.extend(np.sqrt(f["clock"][:,0,1].astype(np.float64))*(1+1e-11))
        rlo.extend(np.min(r[:,:,:,0],axis=(1,2)))
        rhi.extend(np.max(r[:,:,:,1],axis=(1,2)))
    dt=data["dt"]
    l=dt*data["z"]*np.asarray(rlo)*(1-1e-9)
    h=dt*np.asarray(zhigh)*np.asarray(rhi)*(1+1e-9)
    south_lower=np.r_[0,np.cumsum(l[:-1])]*(1-1e-9)
    south_upper=.000167+np.cumsum(h)*(1+1e-9)
    north_lower=(tm.LENGTH-4e-12)-.000167-np.cumsum(h[::-1])[::-1]*(1+1e-9)
    north_upper=tm.LENGTH+4e-12-np.r_[np.cumsum(l[:0:-1])[::-1],0]*(1-1e-9)
    # tm.LENGTH-.001 < .685 < S < .70 < tm.LENGTH+.015.
    # The extra expansions apply to both arms of the intersection.
    lower=np.maximum(south_lower,north_lower)-1e-10-.001
    upper=np.minimum(south_upper,north_upper)+1e-10+.015
    if np.any(lower>upper): raise ValueError("inconsistent action clocks")
    return lower,upper


@njit
def rows(offset,n,dt,angular,r,lower,upper,clo,chi,bins):
    for i in range(len(dt)):
        if upper[i]<START or lower[i]>STOP: continue
        buf=np.zeros((2,NU))
        for j in range(256):
            p,m=angular[i,0,j],angular[i,1,j]
            eps=2e-10*(1+max(abs(p[0]),abs(p[1]),abs(m[0]),abs(m[1])))
            left=max(lower[i],(p[0]-m[1])/6-eps)
            right=min(upper[i],(p[1]-m[0])/6+eps)
            if right<START or left>STOP or right<left: continue
            for g in range(2):
                label=angular[i,g,j]
                u0=int(np.floor((label[0]-eps)*NU/(2*np.pi)-1e-10))
                u1=int(np.floor((label[1]+eps)*NU/(2*np.pi)+1e-10))
                if u1-u0>=NU: u0,u1=0,NU-1
                ratio=.5*(1+r[i,1-g,j,1]/r[i,g,j,0])
                fee=max(abs(clo[i,j]),abs(chi[i,j]))*(1+2e-10)+1e-240
                for v in range(u0,u1+1): buf[g,v%NU]=max(buf[g,v%NU],ratio*fee)
        bins[8*(offset+i)//n]+=dt[i]*buf


def main(folder,aligned,output):
    data=tm.inputs(folder,aligned)
    files=[tm.one(folder,f"r607-signed-material-{k:02d}.npz") for k in range(16)]
    lo,hi=clocks(data,files)
    raw=np.zeros((8,2,NU))
    # Scalar coefficient intervals for U_gamma^* d U_eta, on genuine unitary pulls.
    sums=np.zeros((8,3,3))
    whole=np.zeros((3,3))
    all_models=[]
    n=len(lo);offset=0
    for path in files:
        with np.load(path) as f:
            p=f["physical"][:,8:12].astype(float)
        rg=slice(offset,offset+len(p)); a=p[:,:2]; rr=p[:,2:]
        dt=data["dt"][rg]; cl=data["caplo"][rg];ch=data["caphi"][rg]
        rows(offset,n,dt,a,rr,lo[rg],hi[rg],cl,ch,raw)
        # Conservative expansion for every angle in the file, including the last period.
        ae=2e-10*(1+np.max(abs(a),axis=(1,3)))+8e-9
        pslo=np.maximum((a[:,0,:,0]-a[:,1,:,1])/6-ae,lo[rg,None])
        pshi=np.minimum((a[:,0,:,1]-a[:,1,:,0])/6+ae,hi[rg,None])
        hit=(pshi>=START)&(pslo<=STOP)&(pslo<=pshi)
        inside=(pslo>=START)&(pshi<=STOP)
        pp,mm=rr[:,0],rr[:,1]
        highratio=np.maximum(pp[:,:,1]/mm[:,:,0],mm[:,:,1]/pp[:,:,0])
        fac=(np.sqrt(highratio)+1/np.sqrt(highratio))/2+2e-12
        # First two channels are the individual same-foot multipliers; third is
        # common to both off-diagonal directions. Keep material angle y unchanged.
        factors=[(.5*(1+mm[:,:,0]/pp[:,:,1]),.5*(1+mm[:,:,1]/pp[:,:,0])),
                 (.5*(1+pp[:,:,0]/mm[:,:,1]),.5*(1+pp[:,:,1]/mm[:,:,0])),
                 (np.ones_like(fac),fac)]
        mids=[]
        for g,(fl,fh) in enumerate(factors):
            fl=fl*(1-1e-13);fh=fh*(1+1e-13)
            l=np.minimum(cl*fl,cl*fh);h=np.maximum(ch*fl,ch*fh)
            t=np.stack((np.maximum(-l,h),(h-l)/2,abs((h+l)/2)),axis=-1)
            whole[g]+=np.sum(dt[:,None]*np.max(t,axis=1),axis=0)
            l=np.where(hit,np.where(inside,l,np.minimum(l,0.)),0.)
            h=np.where(hit,np.where(inside,h,np.maximum(h,0.)),0.)
            mid=l/2+h/2
            radius=np.maximum(h-mid, mid-l)+2e-13*np.maximum(abs(l),abs(h))+1e-220
            t=np.stack((np.maximum(-l,h),radius,abs(mid)),axis=-1)
            local=dt[:,None]*np.max(t,axis=1)
            np.add.at(sums[:,g],8*np.arange(offset,offset+len(a))//n,local)
            mids.append(mid)
        all_models.append(np.stack(mids,axis=1))
        offset+=len(a)
    if offset!=n: raise ValueError("short input")
    arms=larger(raw).max(axis=-1)
    block=np.maximum(arms,np.sqrt(arms[:,0]*arms[:,1])[:,None])
    price=larger(block.sum(axis=0))
    body=larger(np.sum(sums,axis=0))
    # Modest outward display slack, including the extra angular cover and reread.
    if np.max(price)>1004.289 or max(body[2])>781.605 or body[2,1]>419.277:
        raise ValueError(("prior independent price exceeded",price,body))
    output.mkdir(parents=True,exist_ok=True)
    model=output/"material-unitary-centers.npz"
    np.savez_compressed(model,centers=np.concatenate(all_models),rows=data["rows"],
                        fixedBinMass=larger(raw),signedPrices=larger(sums),
                        actionLower=lo,actionUpper=hi)
    report=dict(sourceFiles=[tm.sha(p) for p in files],aligned=tm.TABLE,model=tm.sha(model),
                fixedLabelAbsoluteByFoot=price.tolist(),central=body.tolist(),
                completeMeasuredRows=larger(whole).tolist(),scope="two fixed-label arms and three genuine material-phase density factors on the central regular return")
    (output/"material-two-arm-prices.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("R634_ACTUAL_MATERIAL_ARMS",json.dumps(report,allow_nan=False))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ["folder","aligned","output"]:p.add_argument(k,type=Path)
    w=p.parse_args();main(w.folder,w.aligned,w.output)
