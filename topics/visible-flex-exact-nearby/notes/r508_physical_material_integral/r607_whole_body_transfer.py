"""Transfer the full R524 body comparison to the actual R607 coefficients.

The original Hermite trial is not regenerated. All signed scalar/metric
changes use the existing complete R607 Gauss tape. New radial input consists
of the extra q' and eta-column derivative on these same physical intervals.
"""
import argparse, hashlib, json, math, subprocess
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar, root_table, prefix
from r518_pointwise_root_body import root_only, trace_coefficients, projected, CWIDTH
from r607_incoming_body_transfer import (
    METRIC_SOURCE as ROOT_SOURCE, bounds, full_source, endpoint_difference,
    one, high, bp)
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

CLOCK_SOURCE=r"""
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const [notes,input,output]=process.argv.slice(1);
const {amplitudeCells}=await import(pathToFileURL(notes+'/2026-12-07-e68bc6c3-R549-projected-finite-part.mjs'));
const data=JSON.parse(fs.readFileSync(notes+'/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'));
const clock=amplitudeCells(data),cuts=JSON.parse(fs.readFileSync(input)),rows=[];
function add(l,r,depth){
 if(!(r>l))return;
 let q;try{q=clock(l,r);}catch(err){
  const mid=(l+r)/2;
  if(depth>=25||mid===l||mid===r)throw err;
  add(l,mid,depth+1);add(mid,r,depth+1);return;
 }
 rows.push(q);
 if(rows.length%2048===0)console.log('R607_BODY_RADIAL_ROWS',rows.length);
}
for(let i=0;i+1<cuts.length;i++)add(cuts[i],cuts[i+1],0);
fs.writeFileSync(output,JSON.stringify(rows));
console.log('R607_BODY_RADIAL_ROWS_COMPLETE',rows.length);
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

def extended_initial(root,notes,N=8192):
    out=root/"full-body";out.mkdir(exist_ok=True)
    # Keep the isolated point calculation. Extend only the last continuous
    # core interval by 4e-12 to cover a common absolute-time initial face.
    src=ROOT_SOURCE.replace("'for(let n=0;n<4;n++){'","'for(let n=0;n<5;n++){'")
    anchor="if(point)b=b.replace(times,'const ta=I(0),tb=I(0);');"
    changed=anchor+"\n else b=b.replace(times,\"const ta=mul(I('.000005'),I(n)),tb=n===4?I('.000020000004'):mul(I('.000005'),I(n+1));\");"
    if src.count(anchor)!=1:
        raise ValueError("root metric source identity")
    src=src.replace(anchor,changed)
    destination=out/"extended-roots.json"
    subprocess.run(["node","--input-type=module","-e",src,str(notes),str(destination)],check=True)
    rays=json.loads(destination.read_text())
    zs=json.loads(one(root,"root-jets.json").read_text())
    Z=Scalar(one(root,"meta.json"),one(root,"jets.bin"))
    cs=root_table(N);answers=[]
    for side in (0,1):
        point=rays["point"][side][0];core=rays["core"][side]
        z=bounds(zs[side],0.,TMAX+1e-14)
        broad=z.copy();broad[0,0]+=CWIDTH*UP
        trace=trace_coefficients(Z,bp(point["root"]))
        tube=np.nextafter(np.pi/N+7.53*4*TMAX+1e-14,np.inf)
        start=np.nextafter(np.pi/N+1e-14,np.inf)
        maxima=np.zeros(7)
        for j in range(0,N,128):
            ids=np.arange(j,min(j+128,N))
            G,b,m,_,_=full_source(core,point,Z,side,ids,N,cs,tube,broad,(0.,TMAX))
            G0=projected(root_only(point,side),trace,Z,side,ids,N,cs,start,(0.,0.))[0]
            mm,bb,gg=high(m),high(b),high(G)
            if bb>=4 or mm*TMAX>=.5:
                raise ArithmeticError("whole common-face characteristic tube")
            error=math.sqrt(TMAX)*(high(G-G0)+mm*TMAX/(1-mm*TMAX)*gg)
            error+=(TMAX-T0)/(math.sqrt(TMAX)+math.sqrt(T0))*high(G0)
            df0,df1=endpoint_difference(point,Z,side,ids,N,cs,start,z)
            maxima=np.maximum(maxima,[error,mm,bb,gg,high(df0),high(df1),high(G0)])
        ee,mm,bb,gg,df0,df1,g0=map(float,maxima*UP+1e-130)
        old=root_only(point,side)
        f0=high(Ball(1.)/(48*bp(old["kap"][0]).sqrt()))
        f1=(.120,1.246)[side]
        B=(1.616,5.151)[side];Bt=(5.460,2.722)[side]
        # R524's response budgets use nonnegative mass at every substep.
        # Hence the first block gain bounds its residual on ANY subarc.
        first_gain=(.000729435280,.001408068920)[side]
        step=Ball(2.04e-12)
        drift=step*(gg/(2*math.sqrt(T0-2e-14))+bb*Bt+mm*B)
        rootmove=Ball((3.2e-13,1.92e-12)[side])
        axes=rootmove*(1.5*f0/(T0-2e-14)**2.5+.5*f1/(T0-2e-14)**1.5)
        singular=Ball(df0)/(T0-2e-14)**1.5+Ball(df1)/math.sqrt(T0-2e-14)
        allowance=(.000599416,.000653343)[side]
        extra=Ball(max(0.,ee-allowance))+first_gain+drift+axes+singular
        a=dict(side=side,commonFace=SOUTH+T0+2e-12 if side==0 else NORTH-T0-2e-12,
               extendedCore=TMAX,initialRegular=ee,oldAllowance=allowance,
               source=gg,mass=mm,speed=bb,oldF0=f0,oldF1=f1,
               firstBlockResidualPaidAgain=first_gain,trialMicroDrift=high(drift),
               rootAxisChange=high(axes),singularDataChange=high(singular),
               additionalInitial=high(extra))
        answers.append(a)
        print("R607_COMMON_BODY_FACE",json.dumps(a),flush=True)
    (out/"initial.json").write_text(json.dumps(answers,indent=2)+"\n")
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
    active=(L<NORTH-2/2048)&(R>NORTH-31/2048)
    index=np.floor((NORTH-R)*2048*n).astype(int)-2*n
    if np.any(index[active]<0) or np.any(index[active]>=len(mesh)):
        raise ArithmeticError("pulse cell selection")
    index=np.clip(index,0,len(mesh)-1)
    if np.any((NORTH-L[active])*2048*n>(index[active]+2*n+1)+2e-6):
        raise ArithmeticError("unresolved probability-density cell")
    c=np.where(active,values.c[index],0.);r=np.where(active,values.r[index],0.)
    d=np.where(active,derivatives.c[index],0.);dr=np.where(active,derivatives.r[index],0.)
    return active,Ball(c,r),Ball(d,dr)

def input_rows(root,notes):
    tape=one(root,"negative-gauss-time-budgets.npz")
    if hashlib.sha256(tape.read_bytes()).hexdigest()!=TAPE_SHA:
        raise ValueError("different complete Gauss tape")
    with np.load(tape) as f:
        L,R,terms,delta=f["left"],f["right"],f["terms"][0],f["upper"][0]
    if len(L)!=12877 or not np.array_equal(L[1:],R[:-1]):
        raise ValueError("incomplete physical Gauss cover")
    cuts=[SOUTH+T0,MID,NORTH-T0,SOUTH+.00090000002,NORTH-.00090000002]
    for ref,ep in ((SOUTH,1),(NORTH,-1)):
        t=T0
        while t<.781:
            cuts.append(ref+ep*t);t*=1.05
    cuts.extend(NORTH-np.arange(2*256,31*256+1)/float(2048*256))
    cuts=np.unique(np.r_[cuts,L,R])
    cuts=cuts[(cuts>=SOUTH+T0)&(cuts<=NORTH-T0)]
    out=root/"full-body";grid=out/"clock-grid.json";dst=out/"clock.json"
    grid.write_text(json.dumps(cuts.tolist()))
    subprocess.run(["node","--input-type=module","-e",CLOCK_SOURCE,str(notes),str(grid),str(dst)],check=True)
    rows=json.loads(dst.read_text())
    l=np.array([r["l"] for r in rows]);r=np.array([r["r"] for r in rows])
    if not np.array_equal(l[1:],r[:-1]) or l[0]!=cuts[0] or r[-1]!=cuts[-1]:
        raise ValueError("uncovered radial derivative clock")
    index=np.searchsorted(R,l,side="right")
    if np.any(r>R[index]) or np.any(l<L[index]):
        raise ValueError("Gauss tape crossing")
    return rows,l,r,terms[index],delta[index],hashlib.sha256(dst.read_bytes()).hexdigest()

def observe(root,notes):
    initial,zs=extended_initial(root,notes)
    rows,L,R,terms,delta,clock_sha=input_rows(root,notes)
    pick=lambda key:bp(np.array([x[key] for x in rows]).T)
    u0,k0,kp0=pick("u"),pick("k"),pick("kp")
    eta=np.array([x["eta"] for x in rows])
    eu=bp(eta[:,0].T);v=bp(eta[:,1].T);vp=bp(eta[:,2].T)
    active,pulse,pulseprime=shape_on_rows(L,R)
    q0=-k0;qp0=-kp0
    q=q0+Ball(0.,ETA)*v+Ball(0.,XI)*pulse
    qp=qp0+Ball(0.,ETA)*vp+Ball(0.,XI)*pulseprime
    if np.any(q.c-q.r<=0) or np.any(q0.c-q0.r<=0):
        raise ArithmeticError("unseparated true negative band")
    invq=q.recip();invz=q.sqrt().recip()
    width=Ball(R)-Ball(L)
    etaRow=(2*qp*vp-2.5*qp*qp*invq*v)*invq*invq*invz/32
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
        reg=source+mass[1]*Tmag+speed*Ttheta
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
                    completeRegular=regular,pureEta=etaPure,
                    purePulseVariation=xi_abs,purePulseSignedEnd=xi_end,purePulseSignedPrefix=xi_prefix,
                    pulseAbsoluteMass=pulse_mass,pulseAtExit=pulse_exit,
                    extraMassExponent=dm,bodyErrorAtMiddle=high(value),wholeHalfPrefixError=high(pref),
                    deltaInvZ=total((di*width).at(ids)),deltaZ=total((dz*width).at(ids)),
                    deltaKprimeOverZ3=total((dr*width).at(ids)),
                    actualFDeltaIntegral=total((dF*width).at(ids)))
        answers.append(report)
        print("R607_COMPLETE_BODY_TRANSFER",json.dumps(report),flush=True)
    mid_ids=np.flatnonzero((L<=MID)&(R>=MID))
    dl=high((gamma+dC/Cmin+dW/(2*Wmin)).at(mid_ids))
    if dl>=.1:
        raise ArithmeticError("middle Q relative change")
    qnew=Ball(2.651251)/(1-Ball(dl))
    dq=Ball(2.651251)*dl/(1-Ball(dl))
    mid=Ball(.012990471)+qnew*sum(x["bodyErrorAtMiddle"] for x in answers)+9*dq
    summary=dict(sides=answers,actualMidpoint=MID,middleQ=high(qnew),middleQDifference=high(dq),
                 trueMiddleDensityVersusA32=high(mid),clockSha256=clock_sha,tapeSha256=TAPE_SHA,
                 scope="complete same-direction material body comparison; labels/gauge and the full finite row remain separate")
    (root/"full-body"/"report.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("R607_TRUE_MIDDLE_BODY",json.dumps(summary),flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("input",type=Path);parser.add_argument("notes",type=Path)
    args=parser.parse_args();observe(args.input,args.notes)
