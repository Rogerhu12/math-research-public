"""Signed first-insertion data on the actual material rectangles, including both feet."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from nonlinear_optical_exterior_mass import field_rows
from p24_wave_exterior import Angular
from r508_material_scalar import Ball, Scalar, root_table
from r607_counter_regular_wave import coefficient, one
from r617_material_label_rectangles import (
    CEILING, FLOOR, LENGTH, NORM_PI, LabelRectangles, add_symmetric, clip, lower, upper,
)

ROOT = (4.671418214845624,6.230920331077978)
N = 256
NAMES = ("Q","QH","QB_regular","primitive","Dprimitive_plus","Dprimitive_minus",
         "c_plus","c_minus","u_plus","u_minus","r_plus","r_minus","regular_density")
CLOCK_NAMES = ("q","qt","q2","Gamma_q")
FAR = (4.67218,6.23017)
E0_LO = "27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203"
BASIS_SHA = "76a5c234d6e85b70c7f51c669f3984e1985409b5c1f142fac7c5fe67d49f9de5"


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def outward(a):
    l=np.nextafter(np.asarray(lower(a),dtype="<f4"),np.float32(-np.inf))
    r=np.nextafter(np.asarray(upper(a),dtype="<f4"),np.float32(np.inf))
    if not np.isfinite(l).all() or not np.isfinite(r).all():
        raise ArithmeticError("unbounded material box")
    return np.stack(np.broadcast_arrays(l,r),axis=-1)


def prefix_floors(metrics):
    # Monotonicity in both true root distances gives a positive optical floor
    # before every cell. Each summand uses the whole closed metric interval.
    order=sorted(range(len(metrics)),key=lambda i:metrics[i]["l"])
    gaps=[]
    for p,i in enumerate(order):
        m=metrics[i]; l,r=m["l"],m["r"]
        if p and l<metrics[order[p-1]]["r"]:
            raise ValueError("overlap in interval clock")
        if l>=ROOT[0]+3.01e-12 and r<=ROOT[1]-3.01e-12:
            h=float(lower(Ball(r)-l)); lo=max(0.,np.nextafter(m["q"][0],-np.inf))
            gaps.append(max(0.,h*np.sqrt(lo)*(1-1e-12)))
        else:
            gaps.append(0.)
    before=np.cumsum([0.]+gaps[:-1])*(1-1e-10)
    after=np.cumsum([0.]+gaps[:0:-1])[::-1]*(1-1e-10)
    out={}
    for p,i in enumerate(order):
        out[i]=max(0.,min(before[p],after[p])*FLOOR*(1-1e-12))
    return out


def core_third(l,r,root,side,err,m):
    # For a moving turn T, the integral of (t-T)_+^{-1/2} over a cell is
    # largest at T=clamp(l,Tlo,Thi). The outward root enclosure is explicit.
    if r<=l:return 0.
    if side:l,r,root=-r,-l,-root
    R=min(max(l,root-3.01e-12),root+3.01e-12)
    if r<=R:return 0.
    x=max(0.,r-R); y=max(0.,l-R)
    # Exact-order operands are binary64, all three time subtractions
    # involve positive numbers of nearly identical absolute magnitude.
    d=2*(r-max(l,R))/(np.sqrt(x)+np.sqrt(y))
    mu=(20.35,2.1964)[side]
    wlo=m["w"][0]
    if min(mu,wlo)<=0:raise ArithmeticError("degenerate root material mass")
    return d/np.sqrt(mu)*1.515*err[3,0]/(.6299*wlo*FLOOR)*(1+1e-9)+1e-85


class Pieces:
    def __init__(self,folder):
        z=one(folder,"signed-optical-measure.npz")
        if digest(z)!=BASIS_SHA:
            raise ValueError("signed comparison file changed")
        with np.load(z,allow_pickle=False) as f:
            a=f["real"]
            if np.any(f["imag"]) or a.shape!=(129,17):
                raise ValueError("signed Fourier convention")
        self.a=a
        self.c,self.s=root_table(4096)
        self.freq=np.arange(17)[:,None]
        self.scale=np.where(self.freq==0,1.,2.)

    def local_sin(self,t):
        k=np.rint(4096*t.c/(2*np.pi)).astype(np.int64)
        d=(t-NORM_PI*(2*k/4096)).mag()
        return clip(add_symmetric(self.s.at(k%4096),d),-1.,1.)

    def value(self,clock,angle):
        r=clip(clock/LENGTH,0.,1.)
        lo=np.clip(np.floor(128*lower(r)).astype(int),0,127)
        hi=np.clip(np.floor(128*upper(r)).astype(int),0,127)
        k=np.rint(4096*angle.c/(2*np.pi)).astype(np.int64)
        d=(angle-NORM_PI*(2*k/4096)).mag()
        phase=clip(add_symmetric(self.c.at((k[None,:]*self.freq)%4096),
                                 self.freq*d*(1+2e-14)+1e-15),-1.,1.)*self.scale
        low=np.full(len(lo),np.inf); high=-low
        for m in range(int(lo.min()),int(hi.max())+1):
            use=(lo<=m)&(m<=hi)
            if not np.any(use): continue
            at=np.flatnonzero(use)
            w=clip(128*r.at(at)-m,0.,1.)
            a=Ball(self.a[m,:,None])
            b=Ball(self.a[m+1,:,None])
            val=((a+w*(b-a))*phase.at((slice(None),at))).sum(axis=0)
            low[at]=np.minimum(low[at],lower(val)); high[at]=np.maximum(high[at],upper(val))
        return Ball.endpoints(low,high)


def read_slabs(root):
    out={}
    for side in range(2):
        for l,r,_,lo,hi,_ in json.loads(one(root,f"material-{side}.json").read_text()):
            # Round the published decimal endpoints outward when importing binary64.
            out[(l,r)]=Ball.endpoints(np.nextafter(float(lo),-np.inf),np.nextafter(float(hi),np.inf))
    if len(out)!=13178: raise ValueError("missing signed exterior cells")
    return out


def run(root,notes,out,part,count):
    cert=json.loads((notes/"2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json").read_text())
    clock=one(root,"r607-wave-clock.json")
    jets=one(root,"actual-r607-bivariate-jets.npz")
    if digest(clock)!=cert["metricSHA256"] or digest(jets)!=cert["fieldSHA256"]:
        raise ValueError("different R607 clock or material rectangles")
    metrics=sorted(json.loads(clock.read_text()),key=lambda d:d["l"]); indices=np.array_split(np.arange(len(metrics)),count)[part]
    floor_by_clock=prefix_floors(metrics)
    with np.load(jets) as f:
        nodes,reg,sleeve,sl,sr,lowgrid,lowjets=[f[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    desc=json.loads((notes/"2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json").read_text())
    if desc["stateSha256"]!=E0_LO:
        raise ValueError("different H0 label")
    lab=LabelRectangles(one(root,"graded-physical-charts.npz"),N,desc["phase"]["physicalOutputLabel"])
    mod=Pieces(root); old=read_slabs(root)
    scalar=Scalar(one(root,"meta.json"),one(root,"jets.bin"))
    ang=Angular(scalar,N)
    cuts=np.unique(np.r_[nodes,sl,sr,lowgrid])
    row_records=[]; geom=[]; radial=[]; costs=[]; side_tot=np.zeros((2,9))
    freqmax=float(upper(NORM_PI/LENGTH));core=np.zeros(2)
    for ig in indices:
        m=metrics[int(ig)];side=m["side"];li,ri=m["l"],m["r"];i=m["i"]
        if li<scalar.times[i] or ri>scalar.times[i+1]:
            raise ValueError("scalar parent missed a knot")
        whole=np.r_[li,cuts[np.searchsorted(cuts,li,"right"):np.searchsorted(cuts,ri,"left")],ri]
        for a,b in zip(whole,whole[1:]):
            sector=(a,b) in old
            # Before the deterministic two interior faces the full old turn-germ
            # certificate is retained. The new interior starts *inside* .0008.
            n=np.searchsorted(nodes,a,"right")-1; j=np.searchsorted(lowgrid,a,"right")-1
            if b>nodes[n+1] or b>lowgrid[j+1]:raise ValueError("crossed a material reconstruction cell")
            err=reg[n]+lowjets[j]
            if a<sl[n]:err=err+sleeve[n,0]
            if b>sr[n]:err=err+sleeve[n,1]
            err=err*1.0000001+1e-130
            if a<FAR[0]:core[0]+=core_third(a,min(b,FAR[0]),ROOT[0],0,err,m)
            if b>FAR[1]:core[1]+=core_third(max(a,FAR[1]),b,ROOT[1],1,err,m)
            if b<=FAR[0] or a>=FAR[1]:continue
            mesh=np.unique(np.r_[max(a,FAR[0]),lab.knots[(lab.knots>a)&(lab.knots<b)],min(b,FAR[1])])
            mesh=mesh[(mesh>=FAR[0])&(mesh<=FAR[1])]
            for l,r in zip(mesh,mesh[1:]):
                if r<=l:continue
                values=[]
                coefficient(field_rows(ang,i,l,r),err,m,material=lambda *v:values.extend(v))
                Q,H,B,W,p,pp,pa,wa,Wd,drift,w,u,q,qp,qpp=values
                z=q.sqrt();w2=w*w
                up,um,jp,jm=lab.get(l,r)
                rp=clip(jp/Q,FLOOR,CEILING); rm=clip(jm/Q,FLOOR,CEILING)
                s=(up-um)/6; x=(up+um)/2
                # A lower optical distance from either true root. The side clock
                # is integrated separately; this crude elementary floor is only
                # needed to enclose the envelope derivative on these interior cells.
                dist=min(l-ROOT[0]-3.01e-12,ROOT[1]-r-3.01e-12)
                if dist<=0:raise ValueError("crossed a true turn")
                tr=min(dist,.0007)
                near=max(floor_by_clock[int(ig)],(2/3)*np.sqrt(2.1964)*tr**1.5*FLOOR*(1-1e-12))
                s=clip(s,near,float(upper(LENGTH))-near)
                sin=mod.local_sin(s*(NORM_PI/LENGTH))
                sin=clip(sin,2*near/float(upper(LENGTH))*(1-1e-12),1.)
                # Square the positive interval monotonically at each endpoint.
                # A centered sine ball multiplied by itself can straddle zero.
                scale=(NORM_PI/LENGTH)*(NORM_PI/LENGTH)*5/36
                bound=2*near/float(upper(LENGTH))*(1-1e-12)
                sinlo=np.maximum(lower(sin),bound)
                vref=Ball.endpoints(lower(scale)/upper(sin)**2*(1-1e-12),
                                   upper(scale)/sinlo**2*(1+1e-12))
                P=-qpp/(4*q*q)+5*qp*qp/(16*q*q*q)-H*qp/(4*q*q)+B/q
                prod=rp*rm; ell=2*z*prod/(rp+rm)
                val=2*z/(rp+rm)*(P-prod*vref)
                if sector:
                    val=clip(val,float(lower(old[(a,b)])),float(upper(old[(a,b)])))
                design=mod.value(s,x)
                err_density=val-ell*design
                # All three coefficients involving h_tau,tau are integrated
                # in Q dX. The factors z, q'/2q are kept in the clock slots.
                primitive=-p/(W*w2)
                cplus=drift-z/Q; cminus=drift+z/Q
                d0=[];d1=[]
                for c in (cplus,cminus):
                    DW=Wd+(c-drift)*wa
                    A0=-(pp+c*pa+p*(H-2*u-DW/W))/(W*w2)
                    d0.append(A0)
                    d1.append((A0-primitive*qp/(2*q))/z)
                slots=(Q,Q*H,Q*B,primitive,*d0,cplus,cminus,up,um,rp,rm,val)
                geom.append(np.stack([np.broadcast_to(outward(k),(N,2)) for k in slots]))
                gamma=-qpp/(4*q*z)+5*qp*qp/(16*q*q*z)
                radial.append(np.array([outward(k) for k in (q,qp,qpp,gamma)]))
                # Terms before the Abel/Jost and endpoint norm factors. No paid
                # core mass or global h''' estimate is silently added here.
                dt=float(upper(Ball(r)-l))
                main=max(np.max(k.mag()) for k in d1)*err[2,0]
                angle=max(np.max((c*primitive/z).mag()) for c in (cplus,cminus))*err[2,1]
                carrier=np.max(primitive.mag())*CEILING*err[2,0]
                tmin=float(np.min(lower(sin)))
                bd=np.max((primitive/z).mag())*err[2,0]
                fees=np.asarray([np.max(err_density.mag()),np.max(val.mag()),main,angle,
                                 carrier,carrier*freqmax/tmin,bd,err[2,0],err[2,1]])*(1+1e-9)+1e-75
                costs.append(np.nextafter(fees,np.inf))
                side_tot[side]+=dt*fees
                row_records.append((l,r,side,int(sector)))
    if not len(row_records):raise ValueError("empty material shard")
    if any(v[0]!=u[1] for u,v in zip(row_records,row_records[1:])):raise ValueError("hole or reordering inside material shard")
    out.mkdir(parents=True,exist_ok=True)
    f=out/f"r607-signed-material-{part:02d}.npz"
    np.savez_compressed(f,rows=np.asarray(row_records),physical=np.asarray(geom),clock=np.asarray(radial),fees=np.asarray(costs))
    report=dict(part=part,parts=count,rows=len(row_records),start=int(indices[0]),end=int(indices[-1])+1,
                names=NAMES,clock=CLOCK_NAMES,sha=digest(f),sums=(side_tot*(1+1e-9)+1e-64).tolist(),
                derivativeFee="the fifth and sixth slots retain separately the plane and envelope derivatives",
                interval=[row_records[0][0],row_records[-1][1]],endFees=[costs[0][6],costs[-1][6]],
                coreThird=(core*(1+1e-9)+1e-65).tolist(),ends=FAR)
    (out/f"material-{part:02d}.json").write_text(json.dumps(report)+"\n")
    print("TRUE_MATERIAL_SIGNED",json.dumps(report),flush=True)


def join(root,out,expected):
    files=sorted(root.rglob("material-??.json"))
    reports=sorted([json.loads(f.read_text()) for f in files],key=lambda d:d["part"])
    if [r["part"] for r in reports]!=list(range(expected)):
        raise ValueError("missing or duplicated angular shard")
    if (any(r["parts"]!=expected or r["names"]!=list(NAMES) or
            r["clock"]!=list(CLOCK_NAMES) or r["ends"]!=list(FAR) for r in reports)
            or reports[0]["interval"][0]!=FAR[0] or reports[-1]["interval"][1]!=FAR[1]
            or any(a["end"]!=b["start"] or a["interval"][1]!=b["interval"][0]
                   for a,b in zip(reports,reports[1:]))):
        raise ValueError("incomplete signed material cover")
    mass=np.sum(np.asarray([r["sums"] for r in reports]),axis=0)*(1+1e-10)+1e-63
    core=np.sum(np.asarray([r["coreThird"] for r in reports]),axis=0)*(1+1e-10)+1e-63
    # Boundary terms use the two physical faces only; h'' is continuous at
    # every original C2 collar and at every subdivision used by these data.
    faces=[reports[0]["endFees"][0],reports[-1]["endFees"][-1]]
    out.mkdir(parents=True,exist_ok=True)
    sums=dict(cells=sum(r["rows"] for r in reports),interior=FAR,corePure=core.tolist(),
              integral=mass.tolist(),physicalFacePure=faces,tapes=[r["sha"] for r in reports],
              materialNames=NAMES,clock=CLOCK_NAMES)
    (out/"summary.json").write_text(json.dumps(sums)+"\n")
    print("TRUE_SIGNED_MATERIAL_JOIN",json.dumps(sums),flush=True)


if __name__=="__main__":
    import sys
    if sys.argv[1:2]==["join"]:
        join(Path(sys.argv[2]),Path(sys.argv[3]),int(sys.argv[4]));sys.exit(0)
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path);p.add_argument("notes",type=Path);p.add_argument("out",type=Path)
    p.add_argument("part",type=int);p.add_argument("--parts",type=int,default=16)
    args=p.parse_args();run(args.root,args.notes,args.out,args.part,args.parts)
