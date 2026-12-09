"""Full signed R607 ray prefixes, using saved body and material-potential covers.

No wave, characteristic, old body trial, or metric producer is repeated.
The singular radial primitive is combined before any absolute value.
"""
import argparse, hashlib, json, math
from pathlib import Path
from decimal import Decimal as D
import numpy as np
from r607_signed_action_mass import Box, box, span, sq, positive_bounds, read, shape_ratio
from r607_whole_body_transfer import shape_on_rows
from r518_pointwise_root_body import root_only

ROOT=(4.671418214845624,6.230920331077978)
MID=(ROOT[0]+ROOT[1])/2
CLOCK="9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e"
THIRD="e92b6bce52a0be5a9e20c4ece15a427a4ed019b8a27a3caf0b8c1777cab4e355"
GAUSS="2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a"
PI=Box("3.141592653589793238462643383279","3.141592653589793238462643383280")
LENGTH=PI*(1114-3*box(3).sqrt())/(3*1693)
RGLOBAL=Box(".7369","1.2169")
RHO=box("1.34164624")
PURE=box("49.906141") + box(".000012005")
PARAMS=[
("20.35","20.54","1.00700424143398","1.00700424391063",".653927","1.233977","21.352","22228"),
("2.1964","2.27355",".91952739486138",".91952739743839",".877642","1.109188","4.591","8506")]
CORE=[box("7.129497")+box("21.209019"),box("23.448799")+box(".728640")]

def one(root,name):
    p=list(root.rglob(name))
    if len(p)!=1:raise ValueError((name,len(p)))
    return p[0]

def hashed(root,name,want):
    p=one(root,name)
    if hashlib.sha256(p.read_bytes()).hexdigest()!=want:raise ValueError(("hash",name))
    return p

def hull(xs):
    return Box(min(x.lo for x in xs),max(x.hi for x in xs))

def babs(x):
    return box(x.mag())

def cot_regular(s):
    # Evaluate at the upper endpoint: 1/s - (pi/S)cot(pi*s/S)
    # is nonnegative and strictly increasing on 0<s<S.
    t=box(s.hi)
    if t.lo<=0 or t.hi>=LENGTH.lo:raise ValueError("opposite pole")
    rate=PI/LENGTH;x=rate*t
    c=box(1);sine=x;ct=box(1);st=x
    for k in range(1,33):
        ct=-ct*sq(x)/((2*k-1)*(2*k))
        st=-st*sq(x)/((2*k)*(2*k+1))
        c+=ct;sine+=st
    # |x|<pi<4, 4^66/66! < 1e-50.
    c+=Box("-1e-50","1e-50");sine+=Box("-1e-50","1e-50")
    if sine.lo<=0:raise ValueError("sine enclosure")
    return babs(box(5)/36*(rate*c/sine-box(1)/t))

class OldBody:
    def __init__(self,root):
        self.rows=json.loads(hashed(root,"clock.json",CLOCK).read_text())
        more=json.loads(hashed(root,"third-slots.json",THIRD).read_text())
        if len(self.rows)!=20726 or len(more)!=20726:raise ValueError("body cover")
        self.l=np.array([a["l"] for a in self.rows]);self.r=np.array([a["r"] for a in self.rows])
        if not np.array_equal(self.r[:-1],self.l[1:]):raise ValueError("body gaps")
        for a,b in zip(self.rows,more):
            if a["l"]!=b["l"] or a["r"]!=b["r"]:raise ValueError("third slot time")
            a["qpp"]=-Box(*b["kpp"])
        reused=json.loads(one(root,"renormalized-initial.json").read_text())["reusedInputs"]
        for name,want in reused.items():hashed(root,name,want)
        rays=json.loads(one(root,"extended-roots.json").read_text())
        self.mu=[];self.cumulative=[]
        for side in (0,1):
            p=root_only(rays["point"][side][0],side)
            z=rays["core"][side][-1]
            if z["t"][1]<.000020000004:raise ValueError("incomplete old launch")
            self.mu.append(Box(*p["kap"][0]))
            current=(2*babs(Box(*z["kap"][1]))+box(".000040000008")*babs(Box(*z["kap"][2]))).hi
            vals=[D(0)]*len(self.rows)
            for i in (range(len(vals)) if side==0 else range(len(vals)-1,-1,-1)):
                current=max(current,self.rows[i]["qpp"].mag())
                vals[i]=current
            self.cumulative.append(vals)

    def regular(self,l,r,side):
        # Every closed old cell meeting the requested physical interval is retained.
        a=max(0,int(np.searchsorted(self.r,l-2e-14,side="left")))
        b=min(len(self.rows),int(np.searchsorted(self.l,r+2e-14,side="right")))
        if a==b or l<self.l[0] or r>self.r[-1]:raise ValueError("old body domain")
        rows=self.rows[a:b]
        q=hull([-Box(*x["k"]) for x in rows])
        qp=(1-2*side)*hull([-Box(*x["kp"]) for x in rows])
        t=(Box(l,r)-box(ROOT[side])) if side==0 else (box(ROOT[side])-Box(l,r))
        t+=Box("-2e-14","2e-14")
        if t.lo<=0:raise ValueError("old root distance")
        M=max(self.cumulative[side][a:b])
        radius=(box(M)/2).hi
        derivative=Box(-radius,radius)
        mu=(q/t).cut(self.mu[side]+t*derivative)
        rm=((mu-self.mu[side])/t).cut(derivative)
        mt=((qp-mu)/t).cut(derivative)
        rt=mu.sqrt();r0=self.mu[side].sqrt()
        hc=-rm/(48*rt*r0*(rt+r0))+mt/(48*mu*rt)
        return box(("1.616","5.151")[side])+(box((".120","1.246")[side])+babs(hc))/t.sqrt()+box((".002791674015",".062551340796")[side])

def observe(root,notes,out):
    receipt=json.loads((notes/"2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json").read_text())
    sides=read(root,receipt)
    body=OldBody(root)
    with np.load(hashed(root,"negative-gauss-time-budgets.npz",GAUSS)) as f:
        # The old scalar constant is also charged, conservatively.
        fdelta=box(float(np.nextafter(np.max(f["upper"][0]),np.inf)))
    qmax=max((-Box(*a["k"])).hi for a in body.rows)
    qmax=max(qmax,(box("20.54")*box(".000020000004")).hi)
    KMAX=box(qmax)/sq(box(".898"))
    FMAX=fdelta+box("1.885001e-9")+4*box("8.960e-11")*KMAX
    ray_factor=(1+box(RGLOBAL.hi)/box(RGLOBAL.lo))/2
    if RHO.lo<=ray_factor.hi:raise ValueError("unproved volume to ray factor")
    p=box("1.517")*box("1.726");aa=box(".517")*box("1.726")
    C=box(".385");W=box(".628");w=box(".898")
    tangential=(p*box("1.17")/C+aa)/(w*W.sqrt())
    far=[]
    for rows in sides:
        rows=sorted(rows,key=lambda x:x[0][0])
        value=box(0)
        for row,_ in rows[1:-1]:
            if row[3]>0:value+=(box(row[1])-box(row[0]))*box(row[3]).sqrt()
        far.append(box(value.lo)/box("1.370091"))
    summaries=[];records=[]
    for side,rows in enumerate(sides):
        sign=1-2*side
        rows=sorted(rows,key=lambda x:sign*x[0][0])
        if any((a[0][1]!=b[0][0] if side==0 else a[0][0]!=b[0][1]) for a,b in zip(rows,rows[1:])):
            raise ValueError("potential half gap")
        ls=np.array([r[0][0] for r in rows]);rs=np.array([r[0][1] for r in rows])
        _,pulse,pulse_d=shape_on_rows(ls,rs)
        mu0,mu1,qlb,qhb,m,M,B,C3=map(box,PARAMS[side]);qbar=Box(qlb.lo,qhb.hi)
        A=L=Z=T=box(0)
        pastL=box(0)
        top=box(0);mass=box(0);weighted=box(0);worst=None
        core=RHO*(CORE[side]+PURE)
        for i,(row,f) in enumerate(rows):
            l,r,_,ql,qh,hl,hh,pl,ph,bl,bh=row
            left,right=(box(l)-ROOT[side],box(r)-ROOT[side]) if side==0 else (box(ROOT[side])-r,box(ROOT[side])-l)
            if right.hi<D("-3e-12"):continue
            ta=positive_bounds(left+Box("-3e-12","3e-12"));tb=positive_bounds(right+Box("-3e-12","3e-12"))
            dt=box(r)-box(l)
            if ta.lo==0:dt=Box(min(dt.lo,tb.lo),min(dt.hi,tb.hi))
            z=Box(ql,qh).sqrt();dz=dt*z
            if tb.hi<D(".0008"):
                dz=dz.cut(positive_bounds(tb*tb.sqrt()-ta*ta.sqrt())*2/3*Box(mu0.lo,mu1.hi).sqrt())
            An=A+dz;As=span(A,An)
            H=Box(hl,hh);Ln=(L-sign*H*dt).cut(Box("-.259",".259"))
            currentL=span(L,Ln);pastL=span(pastL,currentL)
            kap=currentL.exp();Zn=Z+dz*kap;Zs=span(Z,Zn)
            q2=Box(*f["q2"]);Tn=T+dt*As*q2;Ts=span(T,Tn)
            if tb.hi>=D(".0008"):
                q=Box(ql,qh);qp=sign*Box(*f["qt"])
                if min(q.lo,As.lo,Zs.lo)<=0 or (pl==0 and ph==0):raise ValueError("missing positive action")
                if (side==0 and r>MID+2e-14) or (side==1 and l<MID-2e-14):raise ValueError("old half trial")
                x=(3*Ts/(2*q*z)).cut(3*As*qp/(2*q*z)-1)
                rfoot=(kap*Box(m.lo,M.hi)/qbar).cut(RGLOBAL)
                optical=(Zs*Box(m.lo,M.hi)/qbar).cut(As*RGLOBAL)
                d=box(min((M-m).hi,(B*3*Zs/qbar).hi))
                secant=Box((box(1)/(1+d/m)).lo,(1+d/m).hi).cut(Box((m/M).lo,(M/m).hi))
                normalized=(Zs/(As*kap)).cut((pastL-currentL).exp())
                ratio=normalized*secant
                pole=box(5)/36/optical*babs(1-ratio*(1+x))
                reg=body.regular(l,r,side)
                pulse_value=box(float(np.nextafter(abs(pulse.c[i])+np.broadcast_to(pulse.r,pulse.c.shape)[i],np.inf)))
                pd=box(float(np.nextafter(abs(pulse_d.c[i])+np.broadcast_to(pulse_d.r,pulse_d.c.shape)[i],np.inf)))
                extra=box("1.699863e-7")/48*(pd/(q*z)+box("1.5")*babs(qp)*pulse_value/(sq(q)*z))
                reg+=extra
                g=box("1.004")+2*p*(q/(sq(w)*C)+FMAX/(C*W))
                drift=(g/(2*z)+tangential)/rfoot
                values=[pole,2*reg/rfoot,drift,cot_regular(optical),box(("15.547262","8.161577")[side])]
                bound=sum(values,box(0))
                coeff=box(5)/36/sq(As)
                p0=(coeff*(2*x+sq(x))-q2/(4*sq(q))-H*sign*qp/(4*sq(q))+Box(bl,bh)/q).cut(Box(row[7],row[8])-coeff)
                pr=sq(box(1)/normalized)*shape_ratio(m,M,B,C3,3*Zs/qbar)
                rad=box(5)/36*sq(box("4.59"))
                if (As/box(".59")).hi>=D(".342"):
                    rad=box(max(rad.hi,(box(5)/36*sq(box("3.142")/(2*far[1-side]))).hi))
                density=z*(p0+coeff*(1-pr))*Box(".8139352","1.370091")-z*Box(0,(box("1.230")*rad).hi)
                rowmass=RHO*dt*babs(density)
                absolute_prefix=core+mass+rowmass
                analytic_prefix=bound.hi
                bound=box(min(bound.hi,absolute_prefix.hi))
                if bound.hi>top.hi:
                    top=box(bound.hi);worst={"l":l,"r":r,"terms":[str(v.hi) for v in values],"prefix":str(bound.hi),"analytic":str(analytic_prefix),"absolute":str(absolute_prefix.hi)}
                mass+=rowmass;weighted+=rowmass*bound
                records.append({"side":side,"l":l,"r":r,"prefix":str(bound.hi),"analytic":str(analytic_prefix),"absolute":str(absolute_prefix.hi),"retainedRayMass":str(rowmass.hi)})
            A,L,Z,T=An,Ln,Zn,Tn
        if side==1:weighted=box(min(weighted.hi,(RHO*box("1336.516952")*top).hi))
        end=max(core.hi,top.hi)
        summaries.append({"side":side,"corePrefix":str(core.hi),"bulkPrefix":str(top.hi),
          "completeInwardPrefix":str(end),"bulkMass":str(mass.hi),
          "retainedMassTimesInwardPrefix":str(weighted.hi),"worst":worst})
    whole=2*(3*PI*box(".70523388664")+3*box("4.270832155224"))
    total=max(D(summaries[0]["completeInwardPrefix"]),(whole+box(summaries[1]["completeInwardPrefix"])).hi)
    out.mkdir(exist_ok=True)
    report={"scope":"Complete real signed ray prefixes, without any claim of an angular derivative or full Volterra bound",
            "sides":summaries,"wholeRayIntegral":str(whole.hi),"wholeSouthPrefix":str(total),
            "unallocatedPureMass":str((RHO*PURE).hi),"Fupper":str(FMAX.hi),"oldKupper":str(KMAX.hi),"rayToMaterialFactor":str(ray_factor.hi),
            "correlation":"Z/(A k) intersects the positive weighted average of exp(L(v)-L(t)); both feet and complete cells are enclosed",
            "bodyClock":CLOCK,"bodyThird":THIRD,"potentialReceipt":receipt["metricSHA256"]}
    (out/"ray-prefix.json").write_text(json.dumps(report,indent=2)+"\n")
    (out/"ray-prefix-rows.json").write_text(json.dumps(records,separators=(",",":"))+"\n")
    print("R617_SIGNED_RAY_PREFIX",json.dumps(report),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("notes",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();observe(a.root,a.notes,a.out)
