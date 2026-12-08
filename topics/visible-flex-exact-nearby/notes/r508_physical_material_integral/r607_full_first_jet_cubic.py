"""Complete first-jet cubic remainder on every original physical time cell.

Only the existing input bundle is consumed. No old quadratic moments, FFTs,
Gauss integrals, factors or source responses are recomputed.
"""
import argparse,json
from pathlib import Path
import numpy as np
import r596_signed_trial_quadratic as old
from r508_material_scalar import Ball
from r508_material_taylor import Taylor,poly
from r607_signed_weak_cartan import models,wide,restrict_controls

GRID=512
SPAN=2.171e-7
TARGET=1.715474e-7

def up(x):
    return np.nextafter(np.asarray(x,dtype=float)*(1+1e-12)+1e-150,np.inf)

def ja(x,y):
    return [up(a+b) for a,b in zip(x,y)]

def jm(x,y):
    return [up(sum(up(x[k]*y[n-k]) for k in range(n+1))) for n in range(4)]

def lin(a,b):
    return [up(a),up(b),0.,0.]

def invjet(i,d):
    out=[up(i)]
    for n in range(1,4):
        out.append(up(i*sum(up(d[k]*out[n-k]) for k in range(1,n+1))))
    return out

def powerjet(value,i,d,c):
    z=[0.]+[up(i*d[n]) for n in range(1,4)]
    z2=jm(z,z);z3=jm(z2,z)
    return [up(value)]+[up(value*(c[0]*z[n]+c[1]*z2[n]+c[2]*z3[n]))
                       for n in range(1,4)]

def safe_inverse(original,change):
    ratio=up(original*change)
    if np.max(ratio)>=.01:raise ValueError("whole-path denominator exceeds certified change")
    den=np.nextafter(1-ratio,-np.inf)
    return up(original/den),ratio,den

def third(B,H):
    """Sup |f'''(s)/6| for 0<=s<=1, componentwise at each real/complex angle."""
    B=[up(x) for x in B];H=[up(x) for x in H]
    wi,ww,u,p,a,aa,ta,ri,si,ii,rt,it=B
    h,pt,at,unused,ta1,aa1,g,gt,unused2=H
    if np.max(2*g)>=.0001:raise ValueError("log-metric path too large")
    # exp(2g)<=1/(1-2g), exp(2g)-1<=2g/(1-2g); no libm exponential.
    gd=up(2*g);den=np.nextafter(1-gd,-np.inf)
    eg=up(1/den);em=up(gd/den)
    ds=up(2*h+wi*(em*a*a+eg*(2*a*at+at*at)))
    dw=up(ds+wi*(em*p*p+eg*(2*p*pt+pt*pt)))
    rp,rr,_=safe_inverse(ri,up(2*h))
    sp,sr,_=safe_inverse(si,ds)
    ip,wr,wd=safe_inverse(ii,dw)
    root=up(rt*(1+wr));invr=up(it/wd)
    metric=[1.,gd,up(gd*gd/2),up(gd*gd*gd/6)]
    iw=[up(wi*eg*x) for x in metric];w2=[up(ww*eg*x) for x in metric]
    pp=lin(p+pt,pt);an=lin(a+at,at);uu=lin(u+gt,gt)
    ac=lin(aa+aa1,aa1);tc=lin(ta+ta1,ta1)
    ap=jm(iw,jm(an,an));wp=ja(ap,jm(iw,jm(pp,pp)))
    sd=[0.,up(2*h+ap[1]),ap[2],ap[3]]
    wdj=[0.,up(2*h+wp[1]),wp[2],wp[3]]
    ir=invjet(rp,[0.,up(2*h),0.,0.]);iss=invjet(sp,sd)
    sq=powerjet(root,ip,wdj,(.5,.125,.0625))
    isq=powerjet(invr,ip,wdj,(.5,.375,.3125))
    P=jm(ja(jm(jm(pp,ja([1.,0.,0.,0.],jm(ac,iw))),iss),uu),isq)
    A=ja(jm(jm(jm(jm(pp,ja(tc,jm(uu,an))),iw),iss),isq),
         jm(jm(jm(an,sq),ir),iss))
    V=ja(jm(jm(jm(w2,sq),ir),ir),jm(ja(jm(pp,P),jm(an,A)),ir))
    return [up(P[3]),up(A[3]),up(V[3])],[float(np.max(x)) for x in (rr,sr,wr)]

def main(root,part,parts,out):
    if parts not in (8,16,32) or not 0<=part<parts:raise ValueError("independent partition")
    head=json.loads(next(root.rglob("directional-head.json")).read_text())
    if head["state"]!="27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203":
        raise ValueError("different reference state")
    grid=np.asarray(head["grid"])
    known=next(root.rglob("known-strong-value.npz"))
    if old.digest(known)!="53604ccb3bad8235353e1230272129eb63e1d83cb64d7fca95741ca3be6a4716":
        raise ValueError("different actual meridian tube")
    with np.load(known) as f:nodes=f["nodes"];cuts=f["cut"].copy()
    lo,hi=4119*part//parts,4119*(part+1)//parts
    if len(grid)!=19602 or len(nodes)!=4120:raise ValueError("changed radial partition")
    clockpath=next(root.rglob("ritz-clock.json"))
    if old.digest(clockpath)!="f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("different physical clock")
    clock=np.asarray(json.loads(clockpath.read_text()))
    path=next(root.rglob("all-clock.ndjson"))
    if old.digest(path)!="279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a":
        raise ValueError("different original physical fit")
    rows=sorted([json.loads(x) for x in path.read_text().splitlines()],key=lambda x:x["l"])
    starts=np.array([v["l"] for v in rows])
    meta=next(p for p in root.rglob("meta.json") if old.digest(p)=="ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b")
    jets=next(root.rglob("jets.bin"))
    if old.digest(jets)!="55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5":
        raise ValueError("changed original field")
    sc=old.Scalar(meta,jets);bs=old.Basis(GRID);af=old.PhysicalField(sc,bs)
    nm=3*np.arange(47)[:,None]
    roots=bs.root[np.arange(47)[:,None]*np.arange(GRID)[None,:]%GRID]
    cm=Ball(roots.real,3e-16);sn=Ball(roots.imag,3e-16)
    bases=[cm,-sn*nm,-cm*nm*nm]
    held=Ball(np.array([[2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523]]))
    A=[old.matrix(held,Ball(v.c[:4],np.broadcast_to(v.r,v.c.shape)[:4])).at(0) for v in bases]
    y,p,q,params=old.design(root,grid,head["anchor"])
    ep,eq=old.actual_slopes_guard(grid,y,head["anchor"])
    pars=old.matrix(Ball(params.T),Ball(old.WTS,np.zeros_like(old.WTS)))
    eta=pars.at(0)/16
    nr=6.230920331077978;step=1/64
    outer=nr-step*(1/16+7/8+1/32)-2e-14;inner=nr-step/16+2e-14
    knots=[grid,nodes,starts,clock[:,0],sc.times,[4.64,5.05,6.,6.76,outer,inner]]
    for d in [0,7/32,21/32,7/8]:
        r=nr-step*(1/16+d)
        knots.append(np.linspace(r-step/32-3e-14,r+3e-14,132))
    edges=np.unique(np.concatenate(knots))
    edges=edges[(edges>=nodes[lo])&(edges<=nodes[hi])]
    LL,RR=edges[:-1],edges[1:];parents=np.searchsorted(nodes,LL,"right")-1
    if len(LL)>750000 or np.max(np.bincount(parents-lo,minlength=hi-lo))>50000:
        raise ValueError("summation depth exceeds the rounding allowance")
    shell=(RR>outer)&(LL<inner);shellid=np.cumsum(shell)-1
    sm=old.all_shapes(LL[shell],RR[shell]) if shell.any() else None
    out.mkdir(parents=True,exist_ok=True)
    cubic2=np.zeros((hi-lo,3));high2=np.zeros_like(cubic2)
    cut=np.zeros(2);cutHigh=np.zeros(2);ratio=np.zeros(3)
    maxima=np.zeros(3);hmax=np.zeros(9)
    for count,(l,r,cell) in enumerate(zip(LL,RR,parents)):
        ir=np.searchsorted(starts,l,"right")-1;ig=np.searchsorted(grid,l,"right")-1
        ic=np.searchsorted(clock[:,0],l,"right")-1
        if not (nodes[cell]<=l<r<=nodes[cell+1] and starts[ir]<=l<r<=rows[ir]["r"]
                and grid[ig]<=l<r<=grid[ig+1] and clock[ic,0]<=l<r<=clock[ic,1]):
            raise ValueError("uncovered common clock")
        L=Ball(r)-l
        b,wm,iw=models(af,rows[ir],l,r)
        h,real=old.meridian_controls(grid,ig,l,r,(y,p,q,ep,eq),bases)
        cw=clock[ic]
        xx=Taylor.affine(((Ball(l)-cw[0])+(Ball(r)-cw[1]))/(Ball(cw[1])-cw[0]),L/(Ball(cw[1])-cw[0]))
        gg=poly([Ball(c) for c in cw[7:10]],xx);gg.e+=cw[10]*(1+1e-13)+1e-145
        gp=poly([Ball(c) for c in cw[3:6]],xx);gp.e+=cw[6]*(1+1e-13)+1e-145
        ds=[Taylor.const(0.) for _ in range(3)]
        if shell[count]:
            idx=shellid[count]
            ds=[Taylor([v.at(idx) for v in coeff],err[idx]) for coeff,err in sm]
        for c,xi in enumerate((-SPAN,0.,SPAN)):
            pulse=[v*xi for v in ds]
            for z,(j,k) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                h[c][z]=h[c][z]+pulse[j]*A[k]
                real[c,z]+=float(pulse[j].rng().mag())*[2.32,.789,3.132][k]*(1+1e-9)
            h[c]+=[pulse[0]+gg*eta.at(c),pulse[1]+gp*eta.at(c),Taylor.const(0.)]
        h=restrict_controls(h)
        B=[old.major(v).m for v in b]
        H=[np.maximum.reduce([np.broadcast_to(old.major(row[k]).m,(GRID,)) for row in h])
           for k in range(9)]
        third_real,rat=third(B,H)
        gm=max(float(row[6].rng().mag()) for row in h)
        gt=max(float(row[7].rng().mag()) for row in h)
        bb,hh=wide(wm,iw,np.max(real,axis=0),gm,gt)
        third_wide,crat=third([v.m for v in bb],[v.m for v in hh])
        ratio=np.maximum(ratio,np.maximum(rat,crat))
        hmax=np.maximum(hmax,[np.max(x) for x in H])
        # f^2 is analytic on the original strip .07158.
        # The whole 512-point average error is <3e-16 M^2, including both signs.
        square=np.array([float(up(np.mean(up(v*v))+3e-16*up(M*M)))
                         for v,M in zip(third_real,third_wide)])
        widest=np.array([float(M) for M in third_wide])
        high=up((3.566e-11*widest)**2)
        k=cell-lo
        cubic2[k]=up(cubic2[k]+float(L.mag())*square)
        high2[k]=up(high2[k]+float(L.mag())*high)
        maxima=np.maximum(maxima,widest)
        for side,active in ((0,l==nodes[0]),(1,r==nodes[-1])):
            if active:
                cut[side]=float(up(np.sqrt(square[0])))
                cutHigh[side]=float(up(3.566e-11*widest[0]))
        if (count+1)%400==0:print("FULL_FIRST_JET_CUBIC_PROGRESS",part,count+1,len(LL),flush=True)
    if not np.isfinite(cubic2).all() or not np.isfinite(high2).all():
        raise ArithmeticError("nonfinite whole-path remainder")
    np.savez_compressed(out/"cubic-bounds.npz",nodes=nodes[lo:hi+1],cubic2=cubic2,
        high2=high2,cutCubicL2=cut,cutCubicHighL2=cutHigh,oldCompletePolarRemainder=cuts)
    info=dict(first=lo,end=hi,part=part,parts=parts,spanHex=float(TARGET).hex(),
        angularGrid=GRID,analyticWidth=.07158,commonCells=len(LL),
        scope="all original cells and all physical angular modes; all parameter values and 0<=epsilon<=1",
        coefficients="uniform third Taylor coefficient of P,A,V; full remainder begins at degree three",
        cubicSlots=np.sqrt(up(cubic2.sum(axis=0))).tolist(),
        highAngularSlots=np.sqrt(up(high2.sum(axis=0))).tolist(),
        cutCubicL2=cut.tolist(),cutCubicHighL2=cutHigh.tolist(),
        originalCompletePolarRemainder=cuts.tolist(),maxDenominatorRelativeChange=ratio.tolist(),
        maxComplexThirdCoefficient=maxima.tolist(),maxRealDirectionJets=hmax.tolist(),
        representation="integral(P phi_tau+A phi_theta+V phi) minus two genuine annular P cut brackets",
        unresolved=["quadratic continuous-radial complement","mixed terms with the old response",
          "actual-reference change on old response","C2 sleeve and exact final polar lift",
          "full high-frequency inverse, strong recovery and uniform nonlinear iteration"],
        files={"cubic-bounds.npz":old.digest(out/"cubic-bounds.npz")})
    (out/"summary.json").write_text(json.dumps(info,separators=(",",":"))+"\n")
    print("FULL_FIRST_JET_CUBIC",json.dumps(info,separators=(",",":")),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path);p.add_argument("part",type=int);p.add_argument("parts",type=int);p.add_argument("out",type=Path)
    a=p.parse_args();main(a.root,a.part,a.parts,a.out)
