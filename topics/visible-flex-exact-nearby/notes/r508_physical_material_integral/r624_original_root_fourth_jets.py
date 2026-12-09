"""New physical fourth jets on the original R607 root cores.
Only reads the certified whole-jet envelope and R497 scalar. No wave is solved.
All displayed derivative bounds use the existing outward Ball arithmetic.
"""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar
from r508_material_inner import J
from nonlinear_optical_exterior_mass import field_rows
from nonlinear_optical_root_mass import bp,hi,low,mag
from material_positive_poisson import intersect
from p24_wave_exterior import Angular

ROOT=(4.671418214845624,6.230920331077978)
ROOT_RAD=(3e-13,1.9e-12)
FIELD_SHA="d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59"
CLOCK_SHA="c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599"
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def one(root,name,want=None):
    hits=sorted(Path(root).rglob(name))
    if want is not None:
        hits=[p for p in hits if sha(p)==want]
    if not hits:raise ValueError("missing original "+name)
    hashes={sha(p) for p in hits}
    if len(hashes)!=1:raise ValueError("ambiguous original "+name)
    return hits[0]

def original_envelope(n,k,l,r,nodes,reg,short,sl,sr,grid,lowjets):
    if not (nodes[n]<=l<r<=nodes[n+1] and grid[k]<=l<r<=grid[k+1]):
        raise ValueError("crossed original polynomial patch")
    e=reg[n]+lowjets[k]
    hn=Ball(float(nodes[n+1]))-float(nodes[n])
    hk=Ball(float(grid[k+1]))-float(grid[k])
    # P6 third derivative has degree <=3; quintic third has degree <=2.
    fourth=18*Ball(float(reg[n,3,0]))/hn+8*Ball(float(lowjets[k,3,0]))/hk
    sleeves=[]
    if l<sl[n] or r>sr[n]:
        raise ValueError("a certified root core unexpectedly reaches a Hermite sleeve")
    return e*1.0000001+1e-130,hi(fourth*1.0000001+1e-130),sleeves

def physical_derivatives(V,e,e4,m):
    if m.get("on") or m.get("edge"):
        raise ValueError("held pulse intersects the root core")
    def f(i,j):
        if i+j>4:raise ValueError("unavailable total jet")
        base=V[j][min(i,2)].a[max(i-2,0)]*(2 if i==4 else 1)
        err=e4 if (i,j)==(4,0) else float(e[i,j])
        return base+Ball(0.,err)
    # Three straight directions (tau,theta,tau+theta). Taylor coefficient
    # two is half the second derivative. The mixed derivative is recovered
    # before applying the varying physical drift and its acceleration.
    dr=Ball(np.array([[1.],[0.],[1.]]))
    da=Ball(np.array([[0.],[1.],[1.]]))
    def jet(i,j):
        return J(f(i,j),dr*f(i+1,j)+da*f(i,j+1),
                 (dr*dr*f(i+2,j)+2*dr*da*f(i+1,j+1)+da*da*f(i,j+2))/2)
    u0,q0,qt,q2,w0=[bp(m[k]) for k in ("u","q","qt","q2","w")]
    u=J(u0,dr*q0,dr*dr*qt/2)
    q=J(q0,dr*qt,dr*dr*q2/2)
    w=J(w0,dr*w0*u0,dr*dr*w0*(u0*u0+q0)/2)
    v,p,a,pp,pa,aa=[jet(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    ww=w*w
    W=2*v-(p*p+a*a)/ww
    W.a[0]=intersect(W.a[0],.6299,7.28)
    S=(pp-u*p)/ww-1
    C=(aa+u*p)/ww-1
    C.a[0]=intersect(C.a[0],-20.,-.3859)
    M=(pa-u*a)/ww
    F=C*S-M*M+q*W/ww
    c=-M/C
    H=u*S/C+p*F/(C*W)
    cv,ct,ca=c.a[0],c.a[1].at(0),c.a[1].at(1)
    ht,ha=H.a[1].at(0),H.a[1].at(1)
    htt,haa=2*H.a[2].at(0),2*H.a[2].at(1)
    hta=H.a[2].at(2)-H.a[2].at(0)-H.a[2].at(1)
    DH=ht+cv*ha
    DaDH=hta+cv*haa+ca*ha
    DDH=htt+2*cv*hta+cv*cv*haa+(ct+cv*ca)*ha
    a0=-p/(W*ww)
    Da0=a0.a[1].at(0)+cv*a0.a[1].at(1)
    h3=Ball(0.,float(e[3,0]))
    h3a=Ball(0.,float(e[3,1]))
    Dh3=Ball(0.,e4)+cv*h3a
    Dpure=Da0*h3+a0.a[0]*Dh3
    out={k:mag(v) for k,v in {
        "H":H.a[0],"D0H":DH,"thetaD0H":DaDH,"D0D0H":DDH,
        "drift":cv,"D0drift":ct+cv*ca,"a0":a0.a[0],
        "D0a0":Da0,"pureB":a0.a[0]*h3,"D0pureB":Dpure,
        "thirdJumpToD0H":(u.a[0]/C.a[0]+p.a[0]/W.a[0])/(w.a[0]*w.a[0])}.items()}
    out.update(h3=float(e[3,0]),h3theta=float(e[3,1]),h4=float(e4))
    return out

def main(root,outdir):
    root=Path(root);outdir=Path(outdir);outdir.mkdir(parents=True,exist_ok=True)
    field=one(root,"actual-r607-bivariate-jets.npz",FIELD_SHA)
    clock=one(root,"r607-wave-clock.json",CLOCK_SHA)
    meta=one(root,"meta.json");jets=one(root,"jets.bin")
    z=Scalar(meta,jets);ang=Angular(z,256)
    with np.load(field,allow_pickle=False) as bag:
        nodes,reg,short,sl,sr,grid,lowjets=[bag[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    mesh=np.unique(np.r_[nodes,sl,sr,grid])
    metrics=json.loads(clock.read_text())
    rows=[]
    for midx,m in enumerate(metrics):
        side=int(m["side"]);center=ROOT[side];delta=ROOT_RAD[side]
        lo,up=(center-delta,center+.0003+delta) if side==0 else (center-.0003-delta,center+delta)
        left=max(float(m["l"]),lo);right=min(float(m["r"]),up)
        if right<=left:continue
        i=int(m["i"])
        if not (z.times[i]<=left<right<=z.times[i+1]):raise ValueError("R497 cell alignment")
        corepts=[center-delta,center+delta,center+(1-2*side)*.00002-delta,center+(1-2*side)*.00002+delta]
        pts=np.unique(np.r_[left,mesh[np.searchsorted(mesh,left,"right"):np.searchsorted(mesh,right,"left")],
                             [x for x in corepts if left<x<right],right])
        for l,r in zip(pts,pts[1:]):
            n=int(np.searchsorted(nodes,l,"right")-1);k=int(np.searchsorted(grid,l,"right")-1)
            ee,e4,sleeves=original_envelope(n,k,l,r,nodes,reg,short,sl,sr,grid,lowjets)
            values=physical_derivatives(field_rows(ang,i,float(l),float(r)),ee,e4,m)
            dmin=max(0.,min(abs(float(l)-center),abs(float(r)-center))-delta)
            if l<=center<=r:dmin=0.
            rows.append(dict(side=side,l=float(l),r=float(r),metricRow=midx,scalarCell=i,
                             originalP6Cell=n,quinticCell=k,sleeves=sleeves,distanceLower=dmin,upper=values))
    if not rows:raise ValueError("empty root cores")
    summaries=[]
    for side in (0,1):
        for depth in (.00002,.0003):
            active=[r for r in rows if r["side"]==side and r["distanceLower"]<=depth]
            if not active:raise ValueError("missing core")
            summaries.append(dict(side=side,depth=depth,pieces=len(active),
                   upper={k:max(r["upper"][k] for r in active) for k in active[0]["upper"]},
                   sleevePieces=sum(bool(r["sleeves"]) for r in active)))
    seams=[]
    for side in (0,1):
        active=[r for r in rows if r["side"]==side]
        left=min(r["l"] for r in active);right=max(r["r"] for r in active)
        # Original R497 acceleration is C2, so its integrated height is C4.
        # No P6 sleeve meets these cores (checked for every piece above).
        # Only the original added quintics can have third-jet jumps here.
        for k,t in enumerate(grid):
            if not (0<k<len(grid)-1 and left<float(t)<right):continue
            adjacent=[r for r in active if r["l"]<=float(t)<=r["r"]]
            if not adjacent:raise ValueError("uncovered original quintic seam")
            jump=hi((Ball(float(lowjets[k-1,3,0]))+float(lowjets[k,3,0]))*1.0000001+1e-130)
            jumpa=hi((Ball(float(lowjets[k-1,3,1]))+float(lowjets[k,3,1]))*1.0000001+1e-130)
            hf=max(r["upper"]["thirdJumpToD0H"] for r in adjacent)
            bf=max(r["upper"]["a0"] for r in adjacent)
            seams.append(dict(side=side,t=float(t),quinticKnot=k,h3Jump=jump,h3ThetaJump=jumpa,
                         D0HJump=hi(Ball(hf)*jump),fullBJump=hi(Ball(bf)*jump)))
    record=dict(fieldSHA256=sha(field),clockSHA256=sha(clock),metaSHA256=sha(meta),jetsSHA256=sha(jets),
                physicalAngularCells=256,rootCenters=ROOT,rootRadii=ROOT_RAD,
                summaries=summaries,rows=rows,seams=seams,
                scope="physical one-sided derivatives on each original patch; material third-jet jumps remain explicit")
    output=outdir/"r624-original-root-fourth-jets.json"
    output.write_text(json.dumps(record,separators=(",",":"),allow_nan=False)+"\n")
    print("E68_R624_ROOT_FOURTH_JETS",json.dumps(dict(summaries=summaries,pieces=len(rows),seams=seams,
          outputSHA256=sha(output),fieldSHA256=sha(field),clockSHA256=sha(clock))),flush=True)
if __name__=="__main__":main(sys.argv[1],sys.argv[2])
