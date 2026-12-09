"""Price the full physical source from its shared first weak variation and signed quadratic."""
import hashlib
import json
from fractions import Fraction as F
import math
from pathlib import Path
import sys

import numpy as np

import r628_joint_nonlinear_meridian_source as P
from r508_material_scalar import Ball
from r607_join_weak_quadratic import MANIFEST
from r628_correlated_meridian_model_errors import weighted_controls
from r628_joint_nonlinear_meridian_source import DT, O, ROUND, TINY, UP, Series, digest


def prepare(root,work,side):
    original=P.actual_slopes_guard
    kept={}
    def save(grid,y,anchor):
        d,q=original(grid,y,anchor)
        kept.update(d=d,q=q,grid=grid)
        # The exactly selected current dyadic slopes define the comparison
        # field. The actual original-versus-selected slope change is kept below.
        return np.zeros_like(d),np.zeros_like(q)
    P.actual_slopes_guard=save
    try:P.prepare(root,work,side)
    finally:P.actual_slopes_guard=original
    path=work/"physical-trial.json"
    meta=json.loads(path.read_text())
    grid=kept["grid"];freq=3*np.arange(47);mass=np.where(freq,.5,1.)
    controls=weighted_controls()
    def norm(z):return np.sqrt(np.sum(mass*z*z)*UP)*UP+TINY
    guards=[]
    for L,R,_ in meta["trial"]:
        i=np.searchsorted(grid,L)
        if grid[i]!=L or grid[i+1]!=R:raise ValueError("different literal grid")
        h=DT(R-L)*UP
        row=[]
        for ctrl in controls:
            co=ctrl.mag()
            p=np.maximum(kept["d"][i,0],kept["d"][i,1])@co
            q=np.maximum(kept["q"][i,0],kept["q"][i,1])@co
            # Separate exact Hermite endpoint slope/second-derivative errors.
            # These are the already proved uniform quintic shape bounds of R596.
            v=(2*h*p+h*h*q)*UP; t=(20*p+8*h*q)*UP
            row.append([float(z*UP) for z in (norm(t),norm(freq*v),norm(v))])
        guards.append(row)
    meta["firstJetIdentity"]=guards
    path.write_text(json.dumps(meta,separators=(",",":"))+"\n")


def derivative_integrals(l,r,L,R):
    a=((F(l)-F(L))+(F(r)-F(R)))/(F(R)-F(L));b=(F(r)-F(l))/(F(R)-F(L))
    h=F(R)-F(L);leg=[[F(1)],[a,b]]
    for k in range(2,6):
        c=[F(0)]*(k+1)
        for j,v in enumerate(leg[-1]):c[j]+=(2*k-1)*a*v/k;c[j+1]+=(2*k-1)*b*v/k
        for j,v in enumerate(leg[-2]):c[j]-=(k-1)*v/k
        leg.append(c)
    sh=[[-1/h],[1/h]]+[[2*v/h for v in p] for p in leg[1:]]
    M=np.zeros((7,O+1),DT);er=np.zeros_like(M)
    for i,z in enumerate(sh):
        for k in range(O+1):
            w=F(r-l)*sum(v/(j+k+1) for j,v in enumerate(z) if not (j+k)%2)
            v=float(w);M[i,k]=v;er[i,k]=float(abs(w-F(v)))*(1+1e-12)+1e-170
    return M,er


def restrict_quadratic(x):
    # Original Q is quartic Bernstein on +/- binary64(1.715474e-7).
    left=(1-Ball(1.699864e-7,1e-22)/Ball(1.715474e-7))/2
    right=1-left
    def blend(args):
        w=list(x)
        for t in args:w=[a*(1-t)+b*t for a,b in zip(w[:-1],w[1:])]
        return w[0]
    return [blend([left]*(4-k)+[right]*k) for k in range(5)]


def check(root,work,out):
    if np.finfo(DT).eps>=DT("2e-19"):raise ArithmeticError("extended arithmetic")
    base=json.loads((work/"reference.json").read_text());t=json.loads((work/"physical-trial.json").read_text())
    n=2049; raw=P.mappath(work.parent/"reference.bin")
    if raw.nbytes!=base["bytes"] or base["O"]!=O or base["N"]!=4096:raise ValueError("shared physical input")
    freq=3*np.arange(355);nu=np.where(freq,.5,1.)
    def matrix(d):
        return {key:np.stack([raw[a//8:a//8+n] for a in off]).astype(DT) for key,off in d.items()}
    geo=matrix(base["basis"]);phy=matrix(base["physical"])
    gr=np.asarray(base["rad"]);pr=np.asarray(base["pr"]);nw=np.ones(n,dtype=DT)/2048;nw[[0,-1]]/=2
    projection=[phy[key]*nw for key in ("C","S")]
    cells=t["cells"];ns=t["node3"];principal=np.asarray(t["principal"],DT)
    trial=t["trial"];starts=np.array([v[0] for v in trial]);clock=np.asarray(t["clock"])
    part=cells[0]*32//4119
    a,b=4119*part//32,4119*(part+1)//32
    if not a<=cells[0]<=cells[1]<b:raise ValueError("signed Q block")
    qroot=root/("quarter-%d"%part);qpath=P.unique(qroot,"summary.json").parent
    qs=json.loads((qpath/"summary.json").read_text());qb,qz=MANIFEST[part]
    if qs["first"]!=a or qs["end"]!=b or qs["files"]["body.npy"]!=qb or qs["files"]["bounds.npz"]!=qz:
        raise ValueError("different signed Cartan partition")
    if qs["spanHex"]!=float(1.715474e-7).hex():raise ValueError("different Q calibration")
    for name,want in qs["files"].items():
        if digest(qpath/name)!=want:raise ValueError("different "+name)
    take=np.array(cells)-a
    Q=np.load(qpath/"body.npy",mmap_mode="r")[take];Qe=np.load(qpath/"rounding.npy",mmap_mode="r")[take]
    with np.load(qpath/"bounds.npz") as q:
        if not np.array_equal(q["nodes"][take[0]:take[1]+2],ns):raise ValueError("different Q cells")
        Qm=q["model2"][take]
    qq=restrict_quadratic([Ball(Q[...,i],Qe[...,i]) for i in range(5)])
    # Positively combine L2 norm allowances (before squaring) by the same blossom.
    qfe=restrict_quadratic([Ball(np.sqrt(Qm[...,i])*(1+1e-12)) for i in range(5)])
    strong=P.unique(root/"known"/("south" if cells[0]<2000 else "north"),"physical-joint-moments.npz")
    with np.load(strong) as fi:
        if not np.array_equal(fi["cells"],cells):raise ValueError("different strong pilot")
        ksample=[Ball(fi["kappaCenter"][...,j],fi["kappaRounding"][...,j]) for j in (0,2,4)]
        kfield=[ksample[0],2*ksample[1]-(ksample[0]+ksample[2])*.5,ksample[2]]
        fr=.0+3*np.sqrt(np.max(fi["frozenH1DualSquared"],axis=-1))*UP
        prev=fi["center"]
    hats=np.zeros((2,7,355,3),DT);rad=np.zeros_like(hats)
    model=np.zeros((2,3,3),DT);ident=np.zeros_like(model)
    maxslots=np.zeros((2,3,3),DT);fbmax=np.zeros(2,DT)
    for l,r,fields in base["pieces"]:
        i=int(l>=ns[1]);L,R=ns[i:i+2]
        it=np.searchsorted(starts,l,"right")-1;gl,gh,ts=trial[it]
        cw=clock[np.searchsorted(clock[:,0],l,"right")-1]
        if not (gl<=l<r<=gh and cw[0]<=l<r<=cw[1] and (cw[1]<=4.64 or cw[0]>=6.76)):raise ValueError("outside verified plateaux")
        fields0=[]
        for idx,(off,m,e,odd) in enumerate(fields):
            z=raw[off//8:off//8+(O+1)*(m+1)].reshape(O+1,m+1)
            if idx==1:Wstrip=float((abs(z).sum()+e)*1.055**196*1.00001)
            fields0.append(P.sample(z,e,geo["S" if odd else "C"][:m+1],gr[odd,:m+1]) if m else Series(z[:,0],e))
        F0,W,X,C,M,p,aa,wi,u,k=fields0
        w2=wi.inverse();iw=W.inverse();inv=W.inverse(root=True);J=inv*inv*inv;N=F0*w2*J
        vb2=W+wi*(p*p+aa*aa);K=k*wi
        Vfield=2*w2*K*J+3*N*iw
        Vmetric=N*(Series.con(1)-3*vb2*iw)-2*w2*J*(X+C+K*vb2)
        def am(z):return float(np.max(z.n+z.e)*UP)
        # Interior quadratics use the original true trial and carry their own
        # radius, so the frame identity applies only to this linear variation.
        sc=np.array([[am(C*J),am(M*J),0],[am(M*J),am(X*J),0],[0,0,am(Vfield)]])
        gc=Ball(cw[7],cw[10]);eta=[Ball(*t["eta"][j]) for j in (0,2,4)]
        gamma=[gc*z for z in (eta[0],2*eta[1]-(eta[0]+eta[2])*.5,eta[2])]
        H,E=P.shape_integrals(l,r,L,R);dH,dE=derivative_integrals(l,r,L,R)
        def sample_extra(idx,dr,da):
            arg,er=P.restrict(ts[idx],dr,l,r,gl,gh);m=(1 if da==0 else -1)*freq[:47]**da
            z=P.sample(arg*m,er*abs(m),phy["S" if da else "C"][:47],pr[:47])
            strip=float(((np.sum(abs(arg),axis=0)+er)*abs(m)).sum()*2.64*UP)
            return z,strip
        physical=[];sa=[]
        for depth in ((0,0),(1,0),(0,1)):
            zz=[sample_extra(j,*depth) for j in (0,2,4)]
            e0,e1,e2=(p[0] for p in zz);p0,p1,p2=(p[1] for p in zz)
            physical.append([e0,2*e1-(e0+e2)*.5,e2]);sa.append([p0,2*p1+(p0+p2)*.5,p2])
        for j in range(3):
            v,tt,th=(p0[j] for p0 in physical);g=Series.con(DT(gamma[j].c),DT(gamma[j].r))
            slots=[J*(M*th-C*tt),J*(M*tt-X*th),N-Vfield*v+Vmetric*g]
            hh,pt,at=(p0[j] for p0 in sa)
            jmax=2.09;ww=am(w2);kk=am(K);gg=float(gamma[j].mag());v2=Wstrip+1.529**2+.707**2
            nm=8e-8*ww*jmax
            strip=[jmax*(12.251*pt+1.475*at),jmax*(1.475*pt+8.206*at),
                   nm*(1+3*hh/.613+gg*(1+3*v2/.613))+
                   2*ww*jmax*(kk*hh+gg*(8.206+12.251+kk*v2))]
            val=np.zeros((7,355),DT);er=np.zeros_like(val)
            for d,f in enumerate(slots):
                al=DT(2.0001e-34*strip[d]);ang=int(d==1)
                c=f.c@projection[ang].T
                rnd=(DT(4*n+8)*np.finfo(DT).eps+max(pr))*np.sum(abs(f.c)*nw)*UP
                rad1=(np.sum(f.e*nw)+al+rnd)*UP
                rr=(np.sqrt(np.sum(f.e*f.e*nw)*UP)+np.sqrt(709)*(al+rnd))*UP
                model[i,d,j]+=(r-l)*rr*rr*UP
                maxslots[i,d,j]=max(maxslots[i,d,j],rr)
                mult=-freq if d==1 else 1.
                test,te=(dH,dE) if d==0 else (H,E)
                mfull=2/(R-L) if d==0 else 1.
                term=(test@c)*mult
                val+=term
                er+=abs(mult)*(te@abs(c)+ROUND*(abs(test)@abs(c))+(r-l)*mfull*rad1)+ROUND*abs(val)
            errframe=sc@np.asarray(t["firstJetIdentity"][it][j])
            ident[i,:,j]+=(r-l)*errframe*errframe*UP
            rad[i,:,:,j]+=er+ROUND*(abs(hats[i,:,:,j])+abs(val))
            hats[i,:,:,j]+=val
            fbmax[i]=max(fbmax[i],np.sqrt(np.sum(N.e*N.e*nw)*UP))
    line=[]
    for j in range(3):
        v=hats[...,j].astype("<f8")
        er=(rad[...,j]+abs(hats[...,j]-v.astype(DT)))*UP
        line.append(Ball(v,np.asarray(er,dtype="<f8")*(1+1e-12))+kfield[j])
    def elevate(v):
        a,b,c=v;return [a,(a+b)*.5,(a+4*b+c)/6,(b+c)*.5,c]
    linear=elevate(line)
    W=np.asarray(t["principal"],DT);G=np.sqrt(model)*UP+np.sqrt(ident)*UP
    sample_e=elevate([Ball(np.asarray(G[...,i]*(1+1e-12),dtype="<f8")) for i in range(3)])
    out.mkdir(exist_ok=True,parents=True)
    # Correct the three original unrefined Bernstein controls to the same
    # span; the stored reference action on s^0 is targeted at these data.
    path=P.unique(root/"old3","joined-physical-body.npy")
    if digest(path)!="a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff":raise ValueError("unshifted target")
    orig=np.load(path,mmap_mode="r")[cells]
    u=(1-Ball(1.699864e-7,1e-22)/Ball(2.171e-7))/2;v=1-u
    old=elevate([Ball(orig[...,0])*(1-p)*(1-q)+Ball(orig[...,1])*(p*(1-q)+q*(1-p))+Ball(orig[...,2])*p*q
                 for p,q in ((u,u),(u,v),(v,v))])
    arrays={};closed=[];common=[];diffdual=[];coefdual=[]
    for j in range(5):
        b=linear[j]+qq[j]-old[j]
        closed.append(np.concatenate((b.c[:,2:].reshape(10,355),(b.c[0,1]+b.c[1,0])[None])))
        globalq=sample_e[j].mag()+qfe[j].mag()
        common.append([float(np.sqrt(np.sum(globalq*globalq/(W/34+reserve))*UP)+np.sqrt(np.sum(fr*fr)*UP)/math.sqrt(reserve))
                       for reserve in (4.79154174e-10,2.43e-10)])
        arrays["center%d"%j]=(linear[j]+qq[j]).c
        arrays["radius%d"%j]=(linear[j]+qq[j]).r
        arrays["source-minus-three-%d"%j]=b.c
        arrays["source-minus-three-radius-%d"%j]=b.r
        # All eleven field coordinates vanish at both exterior nodes.
        # The two constant endpoint derivatives and five nonconstant Legendre
        # bubble derivatives give an exact diagonal lower bound per harmonic.
        el,er=b.at((0,1)),b.at((1,0))
        m=el+er
        prices=np.concatenate((b.r[:,2:].reshape(10,355),np.broadcast_to(m.r,(1,355))))
        h=np.diff(ns)
        dc=[];cc=[]
        for reserve,nr in zip((4.79154174e-10,2.43e-10),common[-1]):
            wr=(W[:,0]/34+reserve)*(1-1e-12)
            diag=np.stack([4*wr[i]*nu/(h[i]*(2*k-1)) for i in range(2) for k in range(2,7)]+
                          [nu*np.sum(wr/h)])
            cv=float(np.sqrt(np.sum(prices*prices/diag)*UP)*UP)
            dv=float(np.sqrt(np.sum((prices+abs(closed[-1]))**2/diag)*UP)*UP)
            cc.append(cv);dc.append((dv+nr)*(1+1e-10))
        coefdual.append(cc);diffdual.append(dc)
    np.savez_compressed(out/"joint-weak-meridian.npz",cells=cells,nodes=ns,frameSquared=np.asarray(ident*UP,dtype="<f8")*(1+1e-12),modelSquared=np.asarray(model*UP,dtype="<f8")*(1+1e-12),
         qModel=np.stack([x.mag() for x in qfe]),frozenFrame=fr,closedLinearDifference=np.array(closed),common=np.array(common)*(1+1e-10),
         compactCoefficientRadius=np.array(coefdual)*(1+1e-10),compactDifferenceDual=np.array(diffdual),
         **arrays)
    rep=dict(cells=cells,sourceMembers=dict(originalStrong=digest(strong),quadraticBody=qb,quadraticBounds=qz,reference=digest(work.parent/"reference.bin")),common=np.array(common).tolist(),signedCenterDifference=float(np.max(np.abs(closed))),compactCoefficientRadius=coefdual,compactDifferenceDual=diffdual,
             maximumModelSlots=maxslots.max(axis=(0,2)).astype(float).tolist(),baseForceDensityRMS=fbmax.astype(float).tolist(),
             frameOrdinary=np.sqrt(ident.sum(axis=(0,1))*UP).astype(float).tolist(),
             arithmeticOrdinary=np.sqrt(model.sum(axis=(0,1))*UP).astype(float).tolist(),
             cubicForGluedH1Tests=1.344e-26,freeCutRows="outside these compact windows")
    (out/"joint-weak-meridian.json").write_text(json.dumps(rep)+"\n")
    print("JOINT_FIRST_WEAK_PHYSICAL_MERIDIAN",json.dumps(rep),flush=True)


if __name__=="__main__":
    if sys.argv[1]=="prepare":prepare(Path(sys.argv[2]),Path(sys.argv[3]),int(sys.argv[4]))
    else:check(*map(Path,sys.argv[2:5]))
