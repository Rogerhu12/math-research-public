"""One common signed material model for all central regular R607 height interactions."""
import argparse
import json
from pathlib import Path
import numpy as np
import r617_material_temporal_normal_form as tm

def up(x):
    return np.nextafter(np.asarray(x)*(1+1e-8)+1e-180,np.inf)

def run(root,out):
    data=root/"data"
    summary=[p for p in data.rglob("summary.json") if "tapes" in json.loads(p.read_text())]
    if len(summary)!=1:raise ValueError("wrong signed density receipt")
    receipt=json.loads(summary[0].read_text())
    expected=("Q","QH","QB_regular","primitive","Dprimitive_plus","Dprimitive_minus","c_plus","c_minus","u_plus","u_minus","r_plus","r_minus","regular_density")
    if tuple(receipt["materialNames"])!=expected or receipt["cells"]!=18545:
        raise ValueError("wrong material axis")
    files=[tm.one(data,f"r607-signed-material-{i:02d}.npz") for i in range(16)]
    if [tm.sha(p) for p in files]!=receipt["tapes"]:raise ValueError("different material tape")
    rows=[]; rates=[]
    for p in files:
        with np.load(p) as f:
            rows.append(f["rows"])
            q=f["clock"][:,0].astype(float)
            rs=f["physical"][:,10:12].astype(float)
        rates.append(np.column_stack((np.sqrt(q[:,0])*np.min(rs[:,:,:,0],axis=(1,2)),
                                      np.sqrt(q[:,1])*np.max(rs[:,:,:,1],axis=(1,2)))))
    r=np.concatenate(rows); vel=np.concatenate(rates);dt=r[:,1]-r[:,0]
    if (len(r)!=18545 or not np.array_equal(r[:-1,1],r[1:,0]) or
        r[0,0]!=tm.FAR[0] or r[-1,1]!=tm.FAR[1] or (dt<=0).any()):
        raise ValueError("incomplete material clock")
    l=dt*vel[:,0]*(1-1e-9);h=dt*vel[:,1]*(1+1e-9)
    lo=np.maximum(np.r_[0,np.cumsum(l[:-1])]*(1-1e-9),
                  .685-.000167-np.cumsum(h[::-1])[::-1]*(1+1e-9))-1e-10
    hi=np.minimum(.000167+np.cumsum(h)*(1+1e-9),
                  .700-np.r_[np.cumsum(l[:0:-1])[::-1],0]*(1-1e-9))+1e-10
    if np.any(lo>hi):raise ValueError("disjoint true action bounds")
    # Four alternatives for one and the same material multiplier.
    # 0=three exact-radial/true-Q slots and two signed bin midpoints
    # 1=radial intervals also replaced by midpoints, true Q in denominator
    # 2=material L²(QdX) pure binary center with no true Q in the multiplier
    # 3=direct signed physical-X multiplier, norm of its error divided by true Q
    sums=np.zeros((8,4));field=[[],[],[],[]];parts=[];diag=[]
    off=0
    for p in files:
        with np.load(p) as f:
            a=f["physical"].astype(float); clock=f["clock"].astype(float)
        I=slice(off,off+len(a)); q=clock[:,0];qt=clock[:,1];ga=clock[:,3]
        Q,H,B=a[:,0],a[:,1],a[:,2]
        Qlo,Qhi=Q[:,:,0],Q[:,:,1]
        if np.min(Qlo)<=0 or np.min(q[:,0])<=0:raise ValueError("vanishing lapse")
        scl=1/np.sqrt(q[:,1]);sch=1/np.sqrt(q[:,0])
        tlo=-qt[:,1]/4;thi=-qt[:,0]/4
        xl=np.minimum(tlo*sch**3,tlo*scl**3)
        xh=np.maximum(thi*sch**3,thi*scl**3)
        ma=lambda a:a[...,0]/2+a[...,1]/2
        Hm,Bm=ma(H),ma(B)
        hrad=np.maximum(Hm-H[:,:,0],H[:,:,1]-Hm)
        brad=np.maximum(Bm-B[:,:,0],B[:,:,1]-Bm)
        xmag=np.maximum(abs(xl),abs(xh))[:,None]; smag=sch[:,None]
        pure=(xmag*hrad+smag*brad)/Qlo
        xmid=xl/2+xh/2;smid=scl/2+sch/2;gmid=ma(ga)
        xrad=up(np.maximum(xmid-xl,xh-xmid));srad=up(np.maximum(smid-scl,sch-smid))
        grad=up(np.maximum(gmid-ga[:,0],ga[:,1]-gmid))
        fixed=pure+grad[:,None]+(abs(Hm)*xrad[:,None]+abs(Bm)*srad[:,None])/Qlo
        # Direct binary midpoint in L²(QdX).  Separate the radial gamma before
        # forming the two angular numerator products, avoiding spurious Q*gamma error.
        corners=np.stack([x[:,None]*y for x in (xl,xh) for y in (H[:,:,0],H[:,:,1])])
        zcorners=np.stack([x[:,None]*y for x in (scl,sch) for y in (B[:,:,0],B[:,:,1])])
        L=np.min(corners,axis=0)+np.min(zcorners,axis=0)
        U=np.max(corners,axis=0)+np.max(zcorners,axis=0)
        zl=ga[:,0,None]+np.minimum(L/Qlo,L/Qhi);zu=ga[:,1,None]+np.maximum(U/Qlo,U/Qhi)
        center=zl/2+zu/2;binary=np.maximum(center-zl,zu-center)
        # Physical X measure can absorb Q completely for a signed row test.
        zlan=np.minimum(ga[:,0,None]*Qlo,ga[:,0,None]*Qhi)+L
        zuan=np.maximum(ga[:,1,None]*Qlo,ga[:,1,None]*Qhi)+U
        angular=zlan/2+zuan/2;xerr=np.maximum(angular-zlan,zuan-angular)/Qlo
        eps=4e-12*(abs(ga).max(axis=1)[:,None]+1+(xmag*np.maximum(abs(H[:,:,0]),abs(H[:,:,1]))
              +smag*np.maximum(abs(B[:,:,0]),abs(B[:,:,1])))/Qlo)
        ae=2e-10*(1+np.max(abs(a[:,8:10]),axis=(1,3)))+8e-9
        start=np.maximum(lo[I,None],(a[:,8,:,0]-a[:,9,:,1])/6-ae)
        end=np.minimum(hi[I,None],(a[:,8,:,1]-a[:,9,:,0])/6+ae)
        hit=(start<=5/8)&(end>=1/16)&(start<=end)
        radii=np.stack([np.max(np.where(hit,x+eps,0),axis=1) for x in (pure,fixed,binary,xerr)],axis=1)
        local=dt[I,None]*radii
        np.add.at(sums,8*np.arange(off,off+len(a))//len(r),local)
        # Stored model coefficients are shared by all temporal/spatial combinations.
        for j,val in enumerate((Hm,Bm,center,angular)):field[j].append(val)
        parts.append(np.column_stack([gmid,xmid,smid]));diag.append(radii)
        off+=len(a)
    out.mkdir(parents=True,exist_ok=True)
    model=out/"common-signed-q-density.npz"
    np.savez_compressed(model,rows=r,actionLower=lo,actionUpper=hi,
                        qh=np.concatenate(field[0]),qb=np.concatenate(field[1]),
                        binaryQ=np.concatenate(field[2]),binaryX=np.concatenate(field[3]),
                        radial=np.concatenate(parts),radii=np.concatenate(diag),
                        increments=up(sums))
    total=up(sums.sum(axis=0))
    result=dict(tapes=receipt["tapes"],member=tm.sha(model),totals=total.tolist(),
                truePlaneArms=up(total/.73697).tolist(),slices=up(sums).tolist(),
                description="regular body central optical cut. Signed common Q-measure model; exact pole kept separately on both sides; true geometric pulls and identical cut retained")
    (out/"common-signed-q-density.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("R634_SIGNED_Q_MODEL",json.dumps(result,allow_nan=False))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.root,a.out)
