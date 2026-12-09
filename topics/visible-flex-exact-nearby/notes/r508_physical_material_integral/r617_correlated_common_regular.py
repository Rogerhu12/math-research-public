"""Common-optical-time regular potential using the saved correlated radial pole."""
import argparse,hashlib,json
from pathlib import Path
from decimal import Decimal as D
import numpy as np
from r607_signed_action_mass import Box,box,span,sq,positive_bounds,read,shape_ratio
from r508_material_scalar import Ball
import r617_common_time_wave_shear as ct

PARAMS=[
("20.35","20.54","1.00700424143398","1.00700424391063",".653927","1.233977","21.352","22228"),
("2.1964","2.27355",".91952739486138",".91952739743839",".877642","1.109188","4.591","8506")]
def one(p,n):
    z=list(p.rglob(n))
    if len(z)!=1:raise ValueError((n,len(z)))
    return z[0]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bb(a):
    a=np.asarray(a,dtype=float)
    return Ball.endpoints(np.nextafter(a[...,0],-np.inf),np.nextafter(a[...,1],np.inf))
def ends(a):
    return np.stack((np.nextafter(a.c-a.r,-np.inf),np.nextafter(a.c+a.r,np.inf)),axis=-1)
def decimal_ends(a):
    return [np.nextafter(float(a.lo),-np.inf),np.nextafter(float(a.hi),np.inf)]
def correlated(prefix,notes):
    cert=json.loads((notes/"2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json").read_text())
    sides=read(prefix,cert)
    far=[]
    for rows in sides:
        rows=sorted(rows,key=lambda a:a[0][0]);v=box(0)
        for row,_ in rows[1:-1]:
            if row[3]>0:v+=(box(row[1])-box(row[0]))*box(row[3]).sqrt()
        far.append(box(v.lo)/box("1.370091"))
    result=[]
    for side,rows in enumerate(sides):
        sign=1-2*side
        rows=sorted(rows,key=lambda a:sign*a[0][0])
        if any((a[0][1]!=b[0][0] if side==0 else a[0][0]!=b[0][1]) for a,b in zip(rows,rows[1:])):
            raise ValueError("old potential cover gap")
        mu0,mu1,qlo,qhi,m,M,B,C=map(box,PARAMS[side])
        qbar=Box(qlo.lo,qhi.hi)
        A=L=Z=T=past=box(0)
        for row,f in rows:
            l,r,_,ql,qh,hl,hh,pl,ph,bl,bh=row
            root=box(ct.ROOT[side])
            left,right=(box(l)-root,box(r)-root) if side==0 else (root-box(r),root-box(l))
            if right.hi<D("-3e-12"):continue
            ta=positive_bounds(left+Box("-3e-12","3e-12"))
            tb=positive_bounds(right+Box("-3e-12","3e-12"))
            dt=box(r)-box(l)
            if ta.lo==0:dt=Box(min(dt.lo,tb.lo),min(dt.hi,tb.hi))
            z=Box(ql,qh).sqrt();dz=dt*z
            if tb.hi<D(".0008"):
                dz=dz.cut(positive_bounds(tb*tb.sqrt()-ta*ta.sqrt())*2/3*Box(mu0.lo,mu1.hi).sqrt())
            An=A+dz;As=span(A,An)
            H=Box(hl,hh);Ln=(L-sign*H*dt).cut(Box("-.259",".259"))
            logk=span(L,Ln);past=span(past,logk);k=logk.exp()
            Zn=Z+dz*k;Zs=span(Z,Zn)
            q2=Box(*f["q2"]);Tn=T+dt*As*q2;Ts=span(T,Tn)
            if tb.hi>=D(".0008"):
                q=Box(ql,qh);qp=sign*Box(*f["qt"])
                if min(q.lo,As.lo,Zs.lo)<=0 or (pl==0 and ph==0):raise ValueError("missing signed pole")
                x=(3*Ts/(2*q*z)).cut(3*As*qp/(2*q*z)-1)
                c=box(5)/36/sq(As)
                p0=(c*(2*x+sq(x))-q2/(4*sq(q))-sign*H*qp/(4*sq(q))+Box(bl,bh)/q).cut(Box(pl,ph)-c)
                nk=(Zs/(As*k)).cut((past-logk).exp())
                pr=sq(box(1)/nk)*shape_ratio(m,M,B,C,3*Zs/qbar)
                rad=box(5)/36*sq(box("4.59"))
                if (As/box(".59")).hi>=D(".342"):
                    rad=box(max(rad.hi,(box(5)/36*sq(box("3.142")/(2*far[1-side]))).hi))
                # This is exactly the established pointwise material density,
                # before any integration or ray factor. No time supremum is moved.
                density=z*(p0+c*(1-pr))*Box(".8139352","1.370091")-z*Box(0,(box("1.230")*rad).hi)
                result.append([l,r,side,*decimal_ends(density)])
            A,L,Z,T=An,Ln,Zn,Tn
    result=np.asarray(sorted(result,key=lambda x:x[0]))
    if np.any(result[1:,0]<result[:-1,1]):raise ValueError("correlated rows overlap")
    return result

def run(data,prefix,notes,out):
    rows=correlated(prefix,notes)
    starts=rows[:,0];stops=rows[:,1]
    candidates=[p for p in data.rglob("summary.json") if "tapes" in json.loads(p.read_text())]
    if len(candidates)!=1:raise ValueError("material join")
    summary=json.loads(candidates[0].read_text());tapes=summary["tapes"]
    if summary["cells"]!=18545 or len(tapes)!=16 or summary["interior"]!=list(ct.FAR):
        raise ValueError("complete material rectangles required")
    phys=ct.PhysicalInputs(data,notes)
    sLo,sHi=ct.sector_clocks(data,tapes)
    ct.SLOTS=("regular","upper","negative_lower")
    bins=ct.OpticalBins()
    total=retained=skipped=0
    old_mass=new_mass=0.
    last=ct.FAR[0]
    for part,sha in enumerate(tapes):
        path=one(data,f"r607-signed-material-{part:02d}.npz")
        if digest(path)!=sha:raise ValueError("changed true physical rectangles")
        with np.load(path) as f:
            rr=f["rows"];geom=f["physical"].astype(float);rad=f["clock"].astype(float)
        if rr[0,0]!=last or np.any(rr[1:,0]!=rr[:-1,1]):raise ValueError("material gap")
        last=rr[-1,1]
        for j,row in enumerate(rr):
            l,r,side,_=row;side=int(side)
            ia=np.searchsorted(stops,l-2e-14,side="left")
            ib=np.searchsorted(starts,r+2e-14,side="right")
            selected=rows[ia:ib]
            selected=selected[selected[:,2]==side]
            # A missing row is allowed only wholly within the independently
            # certified root collar, which is charged below in common time.
            if len(selected)==0 or selected[0,0]>l+2e-14 or selected[-1,1]<r-2e-14:
                distance=max(abs(l-ct.ROOT[side]),abs(r-ct.ROOT[side]))+ct.SHIFT
                if distance>=.0008:raise ValueError(("uncovered exterior",l,r,side))
                skipped+=1;continue
            v=np.array([np.min(selected[:,3]),np.max(selected[:,4])])
            g=geom[j]
            # ell is positive and increasing in q, r_plus and r_minus.
            # Enclose its endpoints monotonically, before any centered quotient.
            q=rad[j,0];rp,rm=g[10],g[11]
            if min(q[0],rp[:,0].min(),rm[:,0].min())<=0:raise ValueError("positive material lapse")
            elo=2*np.sqrt(q[0])/(1/rp[:,0]+1/rm[:,0])*(1-1e-10)
            ehi=2*np.sqrt(q[1])/(1/rp[:,1]+1/rm[:,1])*(1+1e-10)
            ell=bb(np.stack((elo,ehi),axis=-1))
            old=ends(bb(g[12])/ell)
            new=ends(bb(v)/ell)
            lo=np.maximum(old[:,0],new[:,0]);hi=np.minimum(old[:,1],new[:,1])
            slack=1e-10*np.maximum.reduce([abs(old[:,0]),abs(old[:,1]),abs(new[:,0]),abs(new[:,1])])+1e-10
            if np.any(lo>hi+slack):raise ArithmeticError(("empty independent potential intersection",part,j))
            lo=lo-slack;hi=hi+slack
            mag=np.maximum(abs(lo),abs(hi))
            ci=np.searchsorted(phys.l,l,"right")-1
            if r>phys.r[ci]:raise ValueError("radial cell containment")
            signed_lo=(g[8,:,0]-g[9,:,1])/6-2e-14
            signed_hi=(g[8,:,1]-g[9,:,0])/6+2e-14
            alo=max(ct.FLOOR*phys.before[ci]*(1-1e-10),ct.SLO-ct.CEILING*phys.from_right[ci])
            ahi=min(ct.CEILING*phys.through[ci],ct.SHI-ct.FLOOR*phys.after[ci]*(1-1e-10))
            optical_lo=np.maximum.reduce([signed_lo,sLo[total+j],np.full(256,alo-2e-14)])/ct.SHI-1e-12
            optical_hi=np.minimum.reduce([signed_hi,sHi[total+j],np.full(256,ahi+2e-14)])/ct.SLO+1e-12
            bins.put(optical_lo,optical_hi,np.stack((mag,hi,-lo),axis=-1))
            old_mass+=(r-l)*np.max(np.abs(g[12]))
            new_mass+=(r-l)*min(np.max(np.abs(g[12])),max(abs(v)))
            retained+=1
        total+=len(rr)
        print("CORRELATED_REGULAR_CHUNK",part,len(rr),sha,flush=True)
    if total!=18545 or last!=ct.FAR[1]:raise ValueError("incomplete common-time comparison")
    env=bins.finish();dt=ct.up(np.diff(bins.edges)*ct.SHI)
    # The old complete positive .0008 power bounds at the actual optical times.
    core=sum((ct.CEILING/ct.FLOOR)*np.sqrt(mhi/mlo)*v for (mlo,mhi),v in zip(ct.MU,(28.338516,24.177439)))
    # Independent previous common-time price for restoring the small raw
    # acceleration on the cores. The new interior already keeps that slot.
    restored=9.703750276114064*(1+1e-9)
    turns=[(2/3)*ct.CEILING*np.sqrt(z[1])*(.0008+2*ct.SHIFT)**1.5/ct.SLO for z in ct.MU]
    free=(bins.edges[:-1]>turns[0]+1e-12)&(bins.edges[1:]<1-turns[1]-1e-12)
    if not np.isfinite(env[free,1:]).all():raise ValueError("missing central optical slice")
    center=np.zeros(len(dt));center[free]=(env[free,1]-env[free,2])/2
    width=env[:,0].copy()
    width[free]=ct.up(np.maximum(env[free,1]-center[free],center[free]+env[free,2]))
    mass=float(ct.up(np.sum(dt*env[:,0])+core+restored))
    rest=float(ct.up(np.sum(dt*width)+core+restored))
    ranks=np.argsort(dt*env[:,0])[-12:][::-1]
    out.mkdir(exist_ok=True,parents=True)
    p=out/"correlated-common-regular.npz"
    np.savez_compressed(p,edges=bins.edges,envelopes=env,center=center,correlatedMaterialRows=rows)
    report=dict(scope="Complete regular potential on common optical time; pure third derivative is separate",
      completeMaterialRows=total,retainedRows=retained,coreRowsChargedSeparately=skipped,
      absoluteCommonMass=mass,afterCertifiedRadialCenter=rest,radialCenterMass=float(ct.up(np.sum(dt*abs(center)))),
      independentOldMass=172008.34901294118,corePower=float(ct.up(core)),coreAcceleration=restored,
      oldMaterialIntegral=float(ct.up(old_mass)),intersectedMaterialIntegral=float(ct.up(new_mass)),
      worst=[dict(s=[float(bins.edges[k]),float(bins.edges[k+1])],mass=float(dt[k]*env[k,0])) for k in ranks],
      tableSHA256=digest(p))
    (out/"correlated-regular.json").write_text(json.dumps(report,sort_keys=True)+"\n")
    print("TRUE_CORRELATED_COMMON_REGULAR",json.dumps(report,sort_keys=True),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("data","prefix","notes","out"):p.add_argument(name,type=Path)
    a=p.parse_args();run(a.data,a.prefix,a.notes,a.out)
