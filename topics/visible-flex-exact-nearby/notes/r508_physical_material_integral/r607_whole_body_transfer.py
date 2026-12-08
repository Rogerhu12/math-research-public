"""Renormalized complete R607/R524 transport on the saved closed cover.

Reuse the certified common faces and all 20726 radial rows. The only new
metric slots are q_tau_tau and eta-column third derivative. The radial
primitive cancels the common leading root singularity and opposite midface
values. Every closed probability cell intersected by a pulse row is used.
"""
import argparse, hashlib, json, math, subprocess
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, prefix
from r518_pointwise_root_body import root_only, CWIDTH
from projected_root_third import T, Pair
from projected_aligned_phase import sqrt_p
from r607_incoming_body_transfer import bounds, one, high, bp
from moderate_radial_source import convolution

SOUTH=4.671418214845624
NORTH=6.230920331077978
MID=(SOUTH+NORTH)/2
T0=2e-5
TMAX=.000020000004
ETA=8.449e-13
XI=1.699863e-7
SLOPE=7/2048
SHAPE=SLOPE*SLOPE
UP=1.00000000002
TAPE_SHA="2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a"
CLOCK_SHA="9853c13e4af2018597cddcc8c2f3003112e8ac9ac4ff19b9be42dcd249002f3e"

CLOCK_SOURCE=r"""
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const [notes,input,output]=process.argv.slice(1);
const {amplitudeCells}=await import(pathToFileURL(notes+'/2026-12-07-e68bc6c3-R549-projected-finite-part.mjs'));
const data=JSON.parse(fs.readFileSync(notes+'/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'));
const clock=amplitudeCells(data,3),old=JSON.parse(fs.readFileSync(input)),rows=[];
for(const r of old){
 const q=clock(r.l,r.r);
 rows.push({l:r.l,r:r.r,kpp:q.kpp,eta3:q.eta[3]});
 if(rows.length%2048===0)console.log('R607_BODY_NEW_THIRD_SLOTS',rows.length);
}
fs.writeFileSync(output,JSON.stringify(rows));
console.log('R607_BODY_NEW_THIRD_SLOTS_COMPLETE',rows.length);
"""

def upper(x):
    return np.asarray(x.mag())*UP+1e-290

def pos(x):
    return Ball(x)

def ab(x):
    return pos(upper(x))

def total(x):
    return high(x.sum())

def expo(x):
    # All exponents below are nonnegative and less than one.
    z=high(x) if isinstance(x,Ball) else float(x)*UP
    if not 0<=z<1:
        raise ArithmeticError(("exponential majorant outside domain",z))
    return Ball(1.)/(1-Ball(z))

def paired(value,delta=0.):
    return (value if isinstance(value,Ball) else Ball(value),
            delta if isinstance(delta,Ball) else Ball(delta))

def product(a,b):
    return (a[0]*b[0],a[1]*b[0]+a[0]*b[1])

def products(*items):
    ans=paired(1.)
    for item in items:
        ans=product(ans,item)
    return ans

def add(*items):
    return (sum((x[0] for x in items),Ball(0.)),
            sum((x[1] for x in items),Ball(0.)))

def scale(k,a):
    return product(paired(k),a)

def inv(lower,difference):
    return paired(Ball(1.)/lower,difference/(lower*lower))

def cached_initial(root):
    out=root/"renormalized-body";out.mkdir(exist_ok=True)
    ip=one(root,"initial.json");rp=one(root,"extended-roots.json")
    old=json.loads(ip.read_text());rays=json.loads(rp.read_text())
    zs=json.loads(one(root,"root-jets.json").read_text())
    if len(old)!=2 or len(rays["core"])!=2:
        raise ValueError("missing certified common face")
    answers=[]
    for side in (0,1):
        point=rays["point"][side][0];core=rays["core"][side][-1]
        if core["t"][1]<TMAX:
            raise ValueError("old extended core does not cover the common face")
        a=dict(old[side])
        if a["side"]!=side or a["extendedCore"]!=TMAX:
            raise ValueError("different incoming receipt")
        rootmove=Ball((3.2e-13,1.92e-12)[side])
        # kap[n] encloses mu^(n)/n!. Its cumulative hull also contains
        # the integral difference quotient (mu(t)-mu(0))/t.
        mu0=bp(root_only(point,side)["kap"][0])
        mu=bp(core["kap"][0]);mut=bp(core["kap"][1])
        dmu0=ab(bp(point["deltaKap"][0]))
        dmu=ab(bp(core["deltaKap"][0]))
        dmu=dmu+rootmove*ab(mut+bp(core["deltaKap"][1]))
        dmut=ab(bp(core["deltaKap"][1]))
        dmut=dmut+2*rootmove*ab(bp(core["kap"][2])+bp(core["deltaKap"][2]))
        def pair(x,d):
            return Pair(T([x]),T([Ball(0.,high(d))]))
        m0=pair(mu0,dmu0);m=pair(mu,dmu)
        mt=pair(mut,dmut);rm=pair(mut,dmut)
        r0=sqrt_p(m0);r=sqrt_p(m)
        hc=(-rm/(r*r0*(r+r0))+mt/(m*r))/48
        # Exactly K-P=(f1+hc)/sqrt(t). The saved singularDataChange is
        # already >= |delta f1|/sqrt(tmin); retaining it is conservative.
        tmin=Ball(T0)-2e-14
        hcd=high(hc.b.a[0]);hcb=high(hc.a.a[0])
        axis=rootmove*(Ball(a["oldF1"])+hcb)/(2*tmin*tmin.sqrt())
        singular=Ball(a["singularDataChange"])+Ball(hcd)/tmin.sqrt()+axis
        extra=Ball(max(0.,a["initialRegular"]-a["oldAllowance"]))
        extra=extra+a["firstBlockResidualPaidAgain"]+a["trialMicroDrift"]+singular
        a.update(previousUnrenormalizedAxis=a["rootAxisChange"],
                 rootAxisChange=high(axis),radialRegularCoefficientDifference=hcd,
                 oldRadialRegularCoefficient=hcb,renormalizedSingularDataChange=high(singular),
                 additionalInitial=high(extra))
        answers.append(a)
        print("R607_RENORMALIZED_COMMON_FACE",json.dumps(a),flush=True)
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ip,rp)}
    (out/"renormalized-initial.json").write_text(json.dumps(
        {"sides":answers,"reusedInputs":hashes},indent=2)+"\n")
    return answers,zs

def shape_on_rows(L,R,n=256):
    # Exact dyadic time cells in the genuine R577 first R540 shape.
    mesh=np.arange(2*n,31*n)
    g,F=convolution(n)
    values=Ball(np.zeros(len(mesh)));derivatives=Ball(np.zeros(len(mesh)))
    for location,jump in ((2,1),(9,-2),(23,2),(30,-1)):
        idx=mesh-location*n;inside=(idx>=0)&(idx<n)
        c=np.where(idx>=n,1.,0.);rad=np.zeros(len(mesh))
        c[inside]=((F.c-F.r)[idx[inside]]+(F.c+F.r)[idx[inside]+1])/2
        rad[inside]=np.maximum(c[inside]-(F.c-F.r)[idx[inside]],
                              (F.c+F.r)[idx[inside]+1]-c[inside])*(1+1e-13)+1e-290
        d=np.zeros(len(mesh));dr=d.copy()
        d[inside]=g.c[idx[inside]];dr[inside]=g.r[idx[inside]]
        values=values+jump*Ball(c,rad)
        derivatives=derivatives-2048*jump*Ball(d,dr) # ordinary tau derivative
    # The reference center itself lies within 2e-15 of NORTH. A 2e-14
    # physical pad covers that enclosure plus all binary endpoint arithmetic.
    tl=np.nextafter(NORTH-R-2e-14,-np.inf)
    tr=np.nextafter(NORTH-L+2e-14,np.inf)
    first=np.floor(np.nextafter(tl*(2048*n),-np.inf)).astype(int)-2*n
    last=np.floor(np.nextafter(tr*(2048*n),np.inf)).astype(int)-2*n
    active=(last>=0)&(first<len(mesh))
    vc,vr=values.c,values.r;dc,dr=derivatives.c,derivatives.r
    vl=np.nextafter(vc-vr,-np.inf);vh=np.nextafter(vc+vr,np.inf)
    dl=np.nextafter(dc-dr,-np.inf);dh=np.nextafter(dc+dr,np.inf)
    lo=np.zeros(len(L));hi=lo.copy();dlo=lo.copy();dhi=lo.copy()
    for i in np.flatnonzero(active):
        a=max(0,first[i]);b=min(len(mesh)-1,last[i])+1
        lo[i]=vl[a:b].min();hi[i]=vh[a:b].max()
        dlo[i]=dl[a:b].min();dhi[i]=dh[a:b].max()
        if first[i]<0 or last[i]>=len(mesh):
            lo[i]=min(0.,lo[i]);hi[i]=max(0.,hi[i])
            dlo[i]=min(0.,dlo[i]);dhi[i]=max(0.,dhi[i])
    return active,Ball.endpoints(np.nextafter(lo,-np.inf),np.nextafter(hi,np.inf)),Ball.endpoints(
        np.nextafter(dlo,-np.inf),np.nextafter(dhi,np.inf))

def input_rows(root,notes):
    tape=one(root,"negative-gauss-time-budgets.npz")
    if hashlib.sha256(tape.read_bytes()).hexdigest()!=TAPE_SHA:
        raise ValueError("different complete Gauss tape")
    with np.load(tape) as f:
        L,R,terms,delta=f["left"],f["right"],f["terms"][0],f["upper"][0]
    if len(L)!=12877 or not np.array_equal(L[1:],R[:-1]):
        raise ValueError("incomplete physical Gauss cover")
    cp=one(root,"clock.json")
    if hashlib.sha256(cp.read_bytes()).hexdigest()!=CLOCK_SHA:
        raise ValueError("different complete closed radial cover")
    rows=json.loads(cp.read_text())
    l=np.array([r["l"] for r in rows]);r=np.array([r["r"] for r in rows])
    if len(rows)!=20726 or not np.array_equal(l[1:],r[:-1]) or l[0]!=SOUTH+T0 or r[-1]!=NORTH-T0:
        raise ValueError("uncovered radial derivative clock")
    out=root/"renormalized-body";dst=out/"third-slots.json"
    subprocess.run(["node","--input-type=module","-e",CLOCK_SOURCE,str(notes),str(cp),str(dst)],check=True)
    more=json.loads(dst.read_text())
    if len(more)!=len(rows):
        raise ValueError("third-slot row count")
    for a,b in zip(rows,more):
        if a["l"]!=b["l"] or a["r"]!=b["r"]:
            raise ValueError("third-slot physical cover mismatch")
        a["kpp"]=b["kpp"];a["eta"].append(b["eta3"])
    index=np.searchsorted(R,l,side="right")
    if np.any(r>R[index]) or np.any(l<L[index]):
        raise ValueError("Gauss tape crossing")
    return rows,l,r,terms[index],delta[index],hashlib.sha256(dst.read_bytes()).hexdigest()

def observe(root,notes):
    initial,zs=cached_initial(root)
    rows,L,R,terms,delta,clock_sha=input_rows(root,notes)
    pick=lambda key:bp(np.array([x[key] for x in rows]).T)
    u0,k0,kp0=pick("u"),pick("k"),pick("kp")
    eta=np.array([x["eta"] for x in rows])
    eu=bp(eta[:,0].T);v=bp(eta[:,1].T);vp=bp(eta[:,2].T);vpp=bp(eta[:,3].T)
    active,pulse,pulseprime=shape_on_rows(L,R)
    q0=-k0;qp0=-kp0;qpp0=-pick("kpp")
    q=q0+Ball(0.,ETA)*v+Ball(0.,XI)*pulse
    qp=qp0+Ball(0.,ETA)*vp+Ball(0.,XI)*pulseprime
    if np.any(q.c-q.r<=0) or np.any(q0.c-q0.r<=0):
        raise ArithmeticError("unseparated true negative band")
    invq=q.recip();invz=q.sqrt().recip()
    width=Ball(R)-Ball(L)
    # q_eta excludes the remote xi pulse. P=-eps*q_tau/(48*q^1.5).
    # R(q_eta)-R(q0)=P_t+delta(q_tau_tau/q^1.5)/48 exactly.
    qe=q0+Ball(0.,ETA)*v
    qpe=qp0+Ball(0.,ETA)*vp;qppe=qpp0+Ball(0.,ETA)*vpp
    if np.any(qe.c-qe.r<=0):
        raise ArithmeticError("unseparated eta segment")
    ie=qe.recip();ize=qe.sqrt().recip()
    radialPrimitive=ab((vp-1.5*qpe*ie*v)*ie*ize)*(Ball(ETA)/48)
    etaRow=(vpp-1.5*qppe*ie*v)*ie*ize/48
    xiRow=(2*qp*pulseprime-2.5*qp*qp*invq*pulse)*invq*invq*invz/32
    di=ab(-.5*v*invq*invz)*ETA+ab(-.5*pulse*invq*invz)*XI
    dz=ab(.5*v*invz)*ETA+ab(.5*pulse*invz)*XI
    dr=ab((vp-1.5*qp*invq*v)*invq*invz)*ETA
    dr=dr+ab((pulseprime-1.5*qp*invq*pulse)*invq*invz)*XI
    # Actual scalar/metric coefficient changes already include eta, xi and
    # every narrow sleeve in the complete tape. Only the old constant adds
    # 2c to W and 2Kc to F.
    wmin,wmax,Cmin,Wmin=.898,1.726,.385,.628
    qmag=ab(q);Kmag=qmag/(wmin*wmin)
    dX=pos(terms[:,0])*UP/7.61
    dC=pos(terms[:,1])*UP/8.154
    dM=pos(terms[:,2])*UP/(2*1.145)
    Klo=pos((q0.c-q0.r)*(1-1e-13)/(wmax*wmax))
    dW=pos(terms[:,4])*UP/Klo+2*CWIDTH
    dK=pos(terms[:,5])*UP/4.427
    dF=pos(delta)*UP+2*CWIDTH*ab(q0)/(wmin*wmin)
    Fb=Ball(1.885001e-9)+2*CWIDTH*ab(q0)/(wmin*wmin)
    gamma=Ball(1.2351*ETA)+pos(active.astype(float))*XI*SHAPE
    du=ab(eu)*ETA+pos(active.astype(float))*XI*SLOPE
    dp=np.full(len(L),1.216776e-8*wmax)
    da=np.full(len(L),2.150871e-9*wmax)
    dv=np.full(len(L),3.672288e-10)
    for side,ref in enumerate((SOUTH,NORTH)):
        ep=1-2*side
        left=np.minimum(ep*(L-ref),ep*(R-ref))
        right=np.maximum(ep*(L-ref),ep*(R-ref))
        for i in np.flatnonzero((left<.00090000002)&(right>0)):
            z=bounds(zs[side],max(0.,left[i]-2e-12),right[i]+2e-12)
            dp[i]=max(dp[i],z[1,0]);da[i]=max(da[i],z[0,1]);dv[i]=max(dv[i],z[0,0])
    dp=pos(dp)*UP+pos(active.astype(float))*XI*SLOPE*2.32
    da=pos(da)*UP+pos(active.astype(float))*XI*SHAPE*.789
    dv=pos(dv)*UP+pos(active.astype(float))*XI*SHAPE*2.32+CWIDTH
    pmag,amag=1.517*wmax,.517*wmax
    kinetic=(pmag*pmag+amag*amag)/(wmin*wmin)
    dWdirect=2*dv+(2*pmag*dp+dp*dp+2*amag*da+da*da)/(wmin*wmin)
    dWdirect=dWdirect+(2*gamma/(1-2*gamma))*kinetic
    dW=pos(np.minimum(upper(dW),upper(dWdirect)))
    p=paired(pmag,dp);a=paired(amag,da)
    u=paired(ab(u0)+du,du)
    X=paired(8.218,dX);C=paired(7.62,dC);M=paired(1.17,dM)
    ci=inv(Ball(Cmin),dC);Wi=inv(Ball(Wmin),dW)
    K=paired(Kmag,dK);F=paired(Fb+dF,dF)
    wsq=paired(wmax*wmax,(wmax*wmax)*(2*gamma/(1-2*gamma)))
    qi_mag=Ball(math.sqrt(7.04))/(wmin*Cmin)
    dlogqi=dW/(2*Wmin)+dC/Cmin+gamma
    Qi=paired(qi_mag,qi_mag*dlogqi)
    gg=add(u,scale(2,products(p,add(products(K,ci),products(F,ci,Wi)))))
    mass=add(products(u,X,ci),products(p,F,ci,Wi))
    ell=scale(2,products(add(products(p,M),products(a,C)),Wi))
    invcoef=add(scale(.125,products(gg,gg)),scale(1.5,products(wsq,F,ci,Wi)))
    zcoef=add(ci,scale(.125,products(ell,ell,Qi,Qi)))
    speed0=products(M,ci)
    source=(gg[1]*ab(qp0*q0.recip()/q0.sqrt())+gg[0]*dr)/8
    source=source+invcoef[1]/q0.sqrt()+invcoef[0]*di
    source=source+q0.sqrt()*zcoef[1]+zcoef[0]*dz
    speed=speed0[1]+q0.sqrt()*Qi[1]+Qi[0]*dz
    answers=[]
    for side,ref in enumerate((SOUTH,NORTH)):
        ids=np.flatnonzero(R<=MID) if side==0 else np.flatnonzero(L>=MID)[::-1]
        if not len(ids):
            raise ValueError("missing incoming half")
        ep=1-2*side
        time=np.minimum(ep*(L-ref),ep*(R-ref))-2e-14
        if np.any(time[ids]<=0):
            raise ValueError("initial comparison before true positive distance")
        ti=pos(np.maximum(time,1e-6)).sqrt().recip()
        f0=initial[side]["oldF0"];f1=(.120,1.246)[side]
        Tmag=Ball((1.616,5.151)[side])+f0*ti*ti*ti+f1*ti
        Ttheta=Ball((5.460,2.722)[side])+.00281*ti
        reg=source+mass[1]*Tmag+speed*Ttheta+mass[0]*radialPrimitive
        dm=total((mass[1]*width).at(ids))
        regular=total((reg*width).at(ids))
        etaPure=total((ab(etaRow)*ETA*width).at(ids))
        xi_inc=(xiRow*width).at(ids)
        xi_abs=total(ab(xi_inc))*XI
        xi_end=high(xi_inc.sum())*XI
        xi_prefix=high(ab(prefix(xi_inc)))*XI
        pulse_ids=ids[active[ids]]
        pulse_mass=.044*total(width.at(pulse_ids))+total((mass[1]*width).at(pulse_ids)) if len(pulse_ids) else 0.
        gain=high(expo(pulse_mass)-1) if pulse_mass else 0.
        pulse_exit=xi_end+gain*xi_abs
        pulse_max=xi_prefix+gain*xi_abs
        old=(.001726152,.002324341)[side];oldM=(.265,.038)[side]
        common=initial[side]["additionalInitial"]+regular+etaPure
        value=expo(dm)*old+expo(dm+oldM)*(common+pulse_exit)
        pref=expo(dm)*old+expo(dm+oldM)*(common+pulse_max)
        report=dict(side=side,cells=len(ids),oldR524=old,additionalInitial=initial[side]["additionalInitial"],
                    completeRegular=regular,renormalizedEta=etaPure,
                    radialPrimitiveMass=total((mass[0]*radialPrimitive*width).at(ids)),
                    radialPrimitiveSup=high(radialPrimitive.at(ids)),
                    purePulseVariation=xi_abs,purePulseSignedEnd=xi_end,purePulseSignedPrefix=xi_prefix,
                    pulseAbsoluteMass=pulse_mass,pulseAtExit=pulse_exit,
                    extraMassExponent=dm,bodyErrorAtMiddle=high(value),wholeHalfPrefixErrorVersusCorrectedTrial=high(pref),
                    deltaInvZ=total((di*width).at(ids)),deltaZ=total((dz*width).at(ids)),
                    deltaKprimeOverZ3=total((dr*width).at(ids)),
                    actualFDeltaIntegral=total((dF*width).at(ids)))
        answers.append(report)
        print("R607_RENORMALIZED_BODY_TRANSFER",json.dumps(report),flush=True)
    mid_ids=np.flatnonzero((L<=MID)&(R>=MID))
    dl=high((gamma+dC/Cmin+dW/(2*Wmin)).at(mid_ids))
    if dl>=.1:
        raise ArithmeticError("middle Q relative change")
    qnew=Ball(2.651251)/(1-Ball(dl))
    dq=Ball(2.651251)*dl/(1-Ball(dl))
    mid=Ball(.012990471)+qnew*sum(x["bodyErrorAtMiddle"] for x in answers)+9*dq
    summary=dict(sides=answers,actualMidpoint=MID,middleQ=high(qnew),middleQDifference=high(dq),
                 trueMiddleDensityVersusA32=high(mid),originalClockSha256=CLOCK_SHA,
                 newThirdSlotsSha256=clock_sha,tapeSha256=TAPE_SHA,
                 scope="complete material comparison against old trial plus signed radial primitive; the two primitives cancel at the common midpoint; true labels/gauge and full finite matching remain")
    (root/"renormalized-body"/"report.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("R607_RENORMALIZED_TRUE_MIDDLE",json.dumps(summary),flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("input",type=Path);parser.add_argument("notes",type=Path)
    args=parser.parse_args();observe(args.input,args.notes)
