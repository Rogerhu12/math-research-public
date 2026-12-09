"""Read true R607 material variations for two multipliers of the full wave."""
import argparse
import json
from pathlib import Path

import numpy as np
from r617_common_time_wave_shear import (
    CEILING, END, FAR, FLOOR, LEVELS, MU, ROOT, SHI, SHIFT, SLO, START,
    OpticalBins, PhysicalInputs, digest, mag, sector_clocks, single, up,
)

COMPONENTS=("third_tilt","cutoff","material_rate","angular_drift",
            "angular_A0","angular_h2","angular_label")


def angular_weights():
    # Upper dyadic sector weights for physical dX/(2pi).
    n=np.arange(256);t=np.pi*np.minimum(n,256-n)/128
    term=np.ones(256);cos=term.copy()
    for j in range(1,13):
        term*=-(t*t)/((2*j-1)*(2*j))
        cos+=term
    low=np.maximum(-1,cos-np.pi/256-1e-11)
    return up((1-.43**2)/(1+.43**2+2*.43*low)/256)


def atoms(h,hx,h3,q,qp,Qlo,Qhi,A,Ap,Am,cp,cm,lp,hp,lm,hm,
          chi,dchi,rXoverQ,max_diff):
    z=np.sqrt(q)
    rp=1/lp;rm=1/lm
    delta=np.minimum(up(np.maximum(hp-lm,hm-lp)),max_diff)
    txinv=up(delta/(lp*lm))
    jt=up(Qhi*delta/6)  # J_c |tau_x|, with both feet still correlated
    zratio,dtclip=qp
    jb=up(zratio*hp*hm) # J_c/(z_lo Q) when the common z cancels
    # For the two h3 and chi' terms take the derivative difference
    # before the absolute value, so gamma retains its tilt factor twice.
    cof=up(A*(rp+rm)/(2*z))
    dif=up(A*txinv/(2*z))
    base=up(chi*h3*jt); cut=up(dchi*h*jt)
    md=up(chi*jt*h*(rp*(Ap+A*dtclip)+rm*(Am+A*dtclip))/(2*z))
    ang=up(chi*jt*hx*A*(rp*cp+rm*cm)/(2*z))
    ax=up(chi*jb*h*110*(rp**2+rm**2)/2)
    ah=up(chi*jb*hx*A*(rp**2+rm**2)/6)
    ar=up(chi*jb*h*A*rXoverQ*Qhi*(rp**3+rm**3)/2)
    a=np.stack(np.broadcast_arrays(up(cof*base),up(cof*cut),md,ang,ax,ah,ar),axis=-1)
    b=a.copy();b[...,0]=up(dif*base);b[...,1]=up(dif*cut)
    # Return J_c times each derivative majorant. Dividing by an independent
    # lower J_c also gives valid Lipschitz bounds for the same optical box.
    jlo=z*Qlo*lp*lm*(1-1e-10)
    return a,b,up(chi*cof*h),up(chi*dif*h),jlo


class Holder:
    def __init__(self):
        self.bins=OpticalBins()
        self.dx=angular_weights()
        # A time cell that meets several coarse bins contributes to each
        # affected upper, while the whole-domain total is accrued just once.
        h=.5*2.**(-np.arange(33))
        self.group=np.unique(np.r_[0,h,1-h,1])
        self.local=np.zeros((len(self.group)-1,2,2,7))
        self.whole=np.zeros((2,2,7))
        self.count=0

    def accept(self,lo,hi,a,b,beta,gamma,jlo,dt,angle=True):
        if np.any(lo<=0) or np.any(hi>=1) or np.any(lo>hi):
            raise ValueError("admitted shear box touches a singular end")
        lo,hi=np.broadcast_arrays(lo,hi)
        scale=dt*self.dx if angle else dt
        arg=np.minimum(lo,1-hi)
        pole=up(4.59/(6*np.sin(np.pi*arg)*(1-1e-10)))
        stacked=np.stack((a,b),axis=-2)
        rates=np.stack((np.ones_like(pole),pole),axis=-1)
        weight=scale[...,None,None,None]*rates[...,None,:,None]*stacked[...,:,None,:]
        qty=weight.reshape(-1,2,2,7)
        self.whole+=np.sum(qty,axis=0)
        ii=np.clip(np.searchsorted(self.group,lo.ravel(),"left")-1,0,len(self.group)-2)
        jj=np.clip(np.searchsorted(self.group,hi.ravel(),"right")-1,0,len(self.group)-2)
        for i in range(int(ii.min()),int(jj.max())+1):
            touched=(ii<=i)&(jj>=i)
            if np.any(touched):self.local[i]+=np.sum(qty[touched],axis=0)
        vals=np.stack(np.broadcast_arrays(beta,gamma,up(a.sum(axis=-1)/jlo),
              up(b.sum(axis=-1)/jlo),*(up(a[...,j]/jlo) for j in range(7))),axis=-1)
        self.bins.put(lo,hi,vals)
        self.count+=lo.size


def center(data,p,holder,tapes,slo,shi):
    last=FAR[0];first=0
    for part,sha in enumerate(tapes):
        path=single(data,f"r607-signed-material-{part:02d}.npz")
        if digest(path)!=sha:raise ValueError("different actual material volume")
        with np.load(path) as f:
            rows,g,w,fee=[f[k] for k in ("rows","physical","clock","fees")]
        if rows[0,0]!=last or np.any(rows[1:,0]!=rows[:-1,1]):
            raise ValueError("missing radial shell")
        for j in range(0,len(rows),32):
            rr=rows[j:j+32];geom=g[j:j+32].astype(float);cl=w[j:j+32].astype(float)
            ff=fee[j:j+32];l,r=rr[:,0],rr[:,1]
            i=np.searchsorted(p.l,l,"right")-1
            ii=slice(first+j,first+j+len(rr))
            qs=cl[:,0,0,None];qh=cl[:,0,1,None]
            a,b=geom[:,8],geom[:,9]
            lo=np.maximum.reduce(np.broadcast_arrays((a[...,0]-b[...,1])/6-2e-14,slo[ii],
                  (FLOOR*p.before[i]*(1-1e-10)-2e-14)[:,None],
                  (SLO-CEILING*p.from_right[i]-2e-14)[:,None]))/SHI-1e-12
            hi=np.minimum.reduce(np.broadcast_arrays((a[...,1]-b[...,0])/6+2e-14,shi[ii],
                  (CEILING*p.through[i]+2e-14)[:,None],
                  (SHI-FLOOR*p.after[i]*(1-1e-10)+2e-14)[:,None]))/SLO+1e-12
            h=ff[:,7,None];hx=ff[:,8,None];h3=p.excess(l,r)[:,3,0,None]
            rp,rm=geom[:,10],geom[:,11]
            # The global label derivative is bounded by 86.1 Q. The
            # independent universal R618 bound 128000 is retained as well.
            qlo,qhi=geom[:,0,:,0],geom[:,0,:,1]
            rate=np.minimum(86.1,128000/qhi)
            args=atoms(h,hx,h3,qs,(up(np.sqrt(qh/qs)),up(mag(cl[:,1])[:,None]/(2*qs))),
                qlo,qhi,mag(geom[:,3]),mag(geom[:,4]),mag(geom[:,5]),mag(geom[:,6]),
                mag(geom[:,7]),rp[...,0],rp[...,1],rm[...,0],rm[...,1],1.,0.,rate,.4801)
            holder.accept(lo,hi,*args,up((r-l)[:,None]))
        first+=len(rows);last=rows[-1,1]
        print("VARIATION_CHUNK",part,first,flush=True)
    if first!=18545 or last!=FAR[1]:raise ValueError("incomplete input")


def cores(p,holder):
    knots=np.unique(np.r_[p.nodes,p.sl,p.sr,p.grid])
    for side,(mlo,mhi) in enumerate(MU):
        rt=ROOT[side];sgn=1-2*side;far=sgn*(FAR[side]-rt)
        dR=(21.2,5.46)[side]
        for m in p.clock:
            u,v=sorted((sgn*(m["l"]-rt),sgn*(m["r"]-rt)))
            if u>=far or v<=START-2e-14:continue
            le,ri=sorted((rt+sgn*max(START-2e-14,u),rt+sgn*min(v,far)))
            mesh=np.unique(np.r_[le,knots[np.searchsorted(knots,le,"right"):np.searchsorted(knots,ri,"left")],
                     [rt+sgn*t for t in (START,END) if le<rt+sgn*t<ri],ri])
            l,r=mesh[:-1],mesh[1:]
            aa,bb=np.minimum(sgn*(l-rt),sgn*(r-rt))-2e-14,np.maximum(sgn*(l-rt),sgn*(r-rt))+2e-14
            t=aa-SHIFT;T=bb+SHIFT;q=t*mlo*(1-1e-10)
            if np.any(t<=0):raise ArithmeticError("singular cutoff")
            e=p.excess(l,r)
            high_A=up((2/3)*np.sqrt(mhi)*T**1.5)
            dlo=2*FLOOR*np.sqrt(mlo)*t**1.5/(3*SHI)*(1-1e-10)
            dhi=up(CEILING*high_A/SLO)
            lo,hi=(dlo,dhi) if side==0 else (1-dhi,1-dlo)
            delta=np.minimum(.4801,up(6*1.000025*dR*high_A))
            args=atoms(e[:,2,0],e[:,2,1],e[:,3,0],q,
                 (up(np.sqrt(mhi*T/q)),up(max(abs(x) for x in m["qt"])/(2*q))),
                 .16,17.,up(1.515/(m["w"][0]*.6299)),1500.,1500.,4.,4.,
                 FLOOR,CEILING,FLOOR,CEILING,up(np.clip((bb-START)/(END-START),0,1)),
                 np.where((aa<END)&(bb>START),1.00000001/(END-START),0.),dR,delta)
            holder.accept(lo-1e-12,hi+1e-12,*args,up(r-l),False)



def split_certificate(holder,field,old,report):
    edges=holder.bins.edges;l,r=edges[:-1],edges[1:]
    dt=up((r-l)*SHI);active=np.any(field[:,:2]>0,axis=1)
    sin=np.sin(np.pi*np.minimum(l,1-r))*(1-1e-10)
    if np.any(sin[active]<=0):raise ValueError("singular end reached by the cutoff")
    rate=np.zeros_like(l);rate[active]=up(4.59/(6*sin[active]))
    # The groups are an exact subset of the finer, stored graded grid.
    if not np.isin(holder.group,edges).all():raise ValueError("optical group edge split")
    groups=np.searchsorted(holder.group,(l+r)/2,"right")-1
    groups=np.clip(groups,0,len(holder.group)-2)
    local=up(holder.local.sum(axis=-1))
    whole=up(holder.whole.sum(axis=-1))
    def isum(x):return float(up(np.sum(x)))
    prices={}
    for L in LEVELS:
        n=max(1,3*L); ca=1. if L else 2**.25
        norms=[];ordinary=[]
        for kind in range(2):
            g=np.ones_like(l) if kind else 1+rate/n
            # B,Lip are the common-time envelopes for this multiplier.
            B=field[:,kind];Lip=field[:,kind+2]
            options=[]
            first=local[:,kind,0]+(local[:,kind,1]/n if kind==0 else 0)
            allvar=whole[kind,0]+(whole[kind,1]/n if kind==0 else 0)
            for scale in (.01,.1,1.,10.,100.):
                ratio=np.divide(Lip,B,out=np.zeros_like(B),where=B>0)
                K=np.maximum(max(L,1),scale*ratio)
                logprod=1+np.log(np.maximum(1,np.pi*ratio/2))
                if L:
                    # The homogeneous scale |3D|, both angular signs.
                    sk=(2/3)*(1/L+np.log((K+1)/L))
                else:
                    sk=1+(2/3)*(1+np.log(K+1))
                coeff=up(3*np.pi/2*B*logprod*sk)
                # k=ceil(K); W∞=pi*B*Lip. Both spectral pieces are
                # orthogonal in the input H1/2 norm. Taking the triangle
                # after the square root is an upper bound for integration.
                base=isum(g*dt*(ca*B+np.sqrt(up(np.pi*B*Lip/K))))
                bins=np.bincount(groups,weights=dt*g*coeff,minlength=len(first))
                localfee=isum(np.sqrt(up(bins*first)))
                globalfee=float(up(np.sqrt(up(isum(dt*g*coeff)*allvar))))
                options.append(up(base+min(localfee,globalfee)))
            best=min(options)
            # The H1-interpolation bound is independent of the BV argument.
            coarse=isum(g*dt*np.sqrt(up(B*(B+3*Lip/n))))
            norms.append(float(up(min(best,coarse))))
            ordinary.append(float(up(coarse)))
        amp=2**(1/3)*(1.000001 if L else 3.25)
        scalar=(isum(dt*(old[:,2]+old[:,3]))+report["rawCore"])/n
        prices[str(L)]=dict(beta=norms[0],gamma=norms[1],interpolation=ordinary,
                     pureGenerator=float(up(amp*(2*sum(norms)+scalar))))
    return prices


def run(data,notes,out):
    summary=json.loads(next(f for f in data.rglob("summary.json") if "tapes" in json.loads(f.read_text())).read_text())
    if len(summary["tapes"])!=16 or summary["cells"]!=18545:raise ValueError("missing actual angle boxes")
    archive=single(data,"common-optical-time-potentials.npz")
    if digest(archive)!="9dacf1a625fe3d4e8e773246fe533735cfa4b696d44350d300497be5b1e209d6":
        raise ValueError("different optical-time upper sums")
    previous=json.loads(single(data,"shear-costs.json").read_text())
    with np.load(archive) as f:
        edges,old=f["edges"],f["envelopes"]
    p=PhysicalInputs(data,notes);holder=Holder()
    lo,hi=sector_clocks(data,summary["tapes"])
    center(data,p,holder,summary["tapes"],lo,hi)
    cores(p,holder)
    if not np.array_equal(edges,holder.bins.edges):raise ValueError("different graded intervals")
    env=holder.bins.finish();env[~np.isfinite(env)]=0.
    prices=split_certificate(holder,env,old,previous)
    widths=np.diff(edges)*SHI
    top=lambda a:[(float(edges[i]),float(edges[i+1]),float(a[i])) for i in np.argsort(a)[-7:][::-1]]
    thirds=np.sum(env[:,4:]*widths[:,None],axis=0)
    out.mkdir(parents=True,exist_ok=True)
    dest=out/"symmetric-variation.npz"
    np.savez_compressed(dest,edges=edges,group=holder.group,variation=up(holder.local),
                    whole=up(holder.whole),envelope=env)
    obj=dict(components=COMPONENTS,normalizedVariation=up(holder.whole).tolist(),
             betaCommonLipschitzByPart=up(thirds).tolist(),trueBoundingBoxes=holder.count,
             priorRegularPeaks=top(old[:,8]*widths),priorFixedDerivativePeaks=top(old[:,5]*widths),
             slopeDerivativeRatio=86.1,turnRatios=(21.2,5.46),prices=prices,
             outputSHA256=digest(dest))
    (out/"full-half-order-variation.json").write_text(json.dumps(obj)+"\n")
    print("FULL_UNBOUNDED_SHEAR",json.dumps(obj),flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("data",type=Path)
    a.add_argument("notes",type=Path);a.add_argument("out",type=Path)
    args=a.parse_args();run(args.data,args.notes,args.out)
