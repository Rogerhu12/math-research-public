"""New all-angle quadratic Cartan moments with no second radial variation.

The old determinant producer is only an immutable input/helper dependency.
This consumer changes the weak representation, retains all 355 angle modes,
and records the radial complement and nonlinear terms as separate obligations.
"""
import argparse, json, math
from pathlib import Path
import numpy as np
import r596_signed_trial_quadratic as old
from r508_material_scalar import Ball
from r508_material_taylor import Taylor, poly

WIDTH=.07158
GRID=1024
MODES=355
SPAN=2.171e-7
TARGET=1.715474e-7

def jm(x,y):
    return [sum(x[k]*y[n-k] for k in range(n+1)) for n in range(3)]
def ja(x,y):return [a+b for a,b in zip(x,y)]
def js(x,y):return [a-b for a,b in zip(x,y)]
def ji(i,d,e):
    return [i,-i*i*d,i*i*i*d*d-i*i*e]

def second(b,h):
    wi,w2,u,p,a,aa,ta,ri,si,ii,rt,it=b
    z,pt,at,unused_tt,ta1,aa1,g,gt,unused_gtt=h
    dot=p*pt+a*at;norm=p*p+a*a
    s1=2*z-2*wi*(a*at-g*a*a)
    s2=wi*(-at*at+4*g*a*at-2*g*g*a*a)
    w1=2*z-2*wi*(dot-g*norm)
    w2c=wi*(-pt*pt-at*at+4*g*dot-2*g*g*norm)
    ir=ji(ri,2*z,0);is_=ji(si,s1,s2)
    t=w1*ii
    root=[rt,.5*rt*t,rt*(.5*w2c*ii-.125*t*t)]
    invroot=[it,-.5*it*t,it*(-.5*w2c*ii+.375*t*t)]
    iw=[wi,-2*g*wi,2*g*g*wi];ww=[w2,2*g*w2,2*g*g*w2]
    pp=[p,pt,0];an=[a,at,0];uu=[u,gt,0]
    ac=[aa,aa1,0];tc=[ta,ta1,0]
    P=jm(js(jm(jm(pp,js([1,0,0],jm(ac,iw))),is_),uu),invroot)
    A=ja(jm(jm(jm(jm(pp,js(tc,jm(uu,an))),iw),is_),invroot),
         jm(jm(jm(an,root),ir),is_))
    V=js(jm(jm(jm(ww,root),ir),ir),jm(ja(jm(pp,P),jm(an,A)),ir))
    return P[2],A[2],V[2]

def pairs(b,h):
    q=[second(b,v) for v in h]
    def cross(i,j):
        d=second(b,[a+c for a,c in zip(h[i],h[j])])
        return [(.5*(a-b-c)) for a,b,c in zip(d,q[i],q[j])]
    c02=cross(0,2)
    return [q[0],cross(0,1),[(a+2*b)/3 for a,b in zip(c02,q[1])],cross(1,2),q[2]]

class Degree:
    def __init__(self,d=0):self.d=d
    def __add__(self,b):return Degree(max(self.d,b.d if isinstance(b,Degree) else 0))
    __radd__=__add__
    __sub__=__add__
    __rsub__=__add__
    def __neg__(self):return self
    def __mul__(self,b):return Degree(self.d+(b.d if isinstance(b,Degree) else 0))
    __rmul__=__mul__
    def __truediv__(self,b):return self

def restricted(values):
    # Exact interval arithmetic also pays the parameter-change coefficients.
    t=(Ball(1.)-Ball(TARGET)/SPAN)/2
    u=(Ball(1.)+Ball(TARGET)/SPAN)/2
    def split(z,f):
        a,b,c=z;ab=a*(1-f)+b*f;bc=b*(1-f)+c*f;m=ab*(1-f)+bc*f
        return [a,ab,m],[m,bc,c]
    _,r=split(values,t)
    return split(r,(u-t)/(1-t))[0]

def restrict_controls(h):
    return [list(z) for z in zip(*[restricted(v) for v in zip(*h)])]

def models(af,row,l,r):
    w,u,k,p,a,W,C,M,X,J,v,q=old.on_cell(af,row,l,r,physical=True)
    ww=w*w;wi=ww.recip();R=2*v;S=R-a*a*wi
    root=W.sqrt()
    # The scalar field returns these two physical angular derivatives exactly
    # through C and M. Their complete Taylor radii are retained.
    aa=ww*(C+1)-u*p;ta=ww*M+u*a
    b=[wi,ww,u,p,a,aa,ta,R.recip(),S.recip(),W.recip(),root,root.recip()]
    wm=float(ww.rng().mag())**.5*(1+1e-12)
    iw=float(w.rng().recip().mag())*(1+1e-12)
    if wm>1.726 or iw>103 or float(u.rng().mag())>2.4:raise ValueError("outside the original physical metric boxes")
    return b,wm,iw

def wide(wm,iw,real,g,gt):
    # R567 Re W>.37684. With Im(theta)<=.07158/3:
    # |Im(p/w)| <= .02386*(2.815*1.726+2.4*1.325).
    # Hence Re S>.34005155418, |1/S|<3.
    # Real R>.61310 and |a_theta|<116.761128044 give
    # Re R>.54662793650, |1/R|<1.83. Both denominators stay on their original branch.
    B=[iw*iw,wm*wm,2.4,1.564*wm,1.325*wm,
       37.019*wm*wm+2.4*1.564*wm,2.815*wm*wm+2.4*1.325*wm,
       1.83,3.,2.654,2.945,1.63]
    H=[27*float(z) for z in real]+[g,gt,0.]
    return [old.Major(z*(1+1e-9)) for z in B],[old.Major(z*(1+1e-9)) for z in H]

def fft_ball(x,odd=False):
    center=np.fft.rfft(np.asarray(x.c),axis=-1)[...,:MODES]/GRID
    center=-center.imag if odd else center.real
    # The same normalized-FFT allowance as the existing real material
    # transforms, with an additional outward buffer.
    magnitude=np.max(abs(x.c)+np.broadcast_to(x.r,x.c.shape),axis=-1)
    radius=np.mean(np.broadcast_to(x.r,x.c.shape),axis=-1)+3e-11*magnitude+1e-145
    return Ball(center,radius[...,None])

def basis(x,h):
    val=old.sample_basis(x)
    leg=[Ball(np.ones_like(x.c)),x]
    for k in range(2,6):leg.append(((2*k-1)*x*leg[-1]-(k-1)*leg[-2])/k)
    der=[-Ball(np.ones_like(x.c))/h,Ball(np.ones_like(x.c))/h]+[2*b/h for b in leg[1:]]
    return val,der

def main(root,part,parts,out):
    if parts not in (8,16,32) or not 0<=part<parts:raise ValueError("invalid independent partition")
    degree=[v.d for v in second([Degree(3)]*12,[Degree(3)]*9)]
    if degree!=[45,48,54]:raise ArithmeticError(("unexpected time polynomial degree",degree))
    nquad=31
    if 2*nquad-1<max(degree)+6:raise ArithmeticError("insufficient exact quadrature")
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
    x,w=old.quad(nquad)
    out.mkdir(parents=True,exist_ok=True)
    shape=(hi-lo,7,MODES,5)
    result=np.lib.format.open_memmap(out/"body.npy","w+","<f8",shape);result[:]=0
    rounding=np.lib.format.open_memmap(out/"rounding.npy","w+","<f8",shape);rounding[:]=0
    model2=np.zeros((hi-lo,3,5));high2=np.zeros_like(model2)
    cap=np.zeros((2,MODES,5));caperr=np.zeros_like(cap);caphigh=np.zeros((2,5))
    modes=3*np.arange(MODES)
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
        bvalues=[old.evaluation(t,x) for t in b]
        hvalues=[[old.evaluation(t,x) for t in row] for row in h]
        center=pairs(bvalues,hvalues)
        errors=pairs([old.major(t) for t in b],[[old.major(t) for t in row] for row in h])
        gm=max(float(row[6].rng().mag()) for row in h)
        gt=max(float(row[7].rng().mag()) for row in h)
        bb,hh=wide(wm,iw,np.max(real,axis=0),gm,gt)
        wide_rows=pairs(bb,[hh,hh,hh])
        wide_bounds=np.array([[float(z.m) for z in row] for row in wide_rows])*(1+1e-8)+1e-140
        xi=((Ball(l)-nodes[cell])+(Ball(r)-nodes[cell+1])+L*x)/(Ball(nodes[cell+1])-nodes[cell])
        val,der=basis(xi,Ball(nodes[cell+1])-nodes[cell])
        def weighted(v):
            a=[t*w for t in v]
            return Ball(np.stack([t.c for t in a]),np.stack([np.broadcast_to(t.r,x.c.shape) for t in a]))
        VB,DB=weighted(val),weighted(der)
        for c in range(5):
            P0,A0,V0=center[c]
            Pj=fft_ball(P0);Aj=fft_ball(A0,True);Vj=fft_ball(V0)
            moment=(old.matrix(DB,Pj)+old.matrix(VB,Vj-Aj*modes))*L/2
            k=cell-lo;result[k,:,:,c]+=moment.c
            rounding[k,:,:,c]+=np.broadcast_to(moment.r,moment.c.shape)+2e-10*abs(moment.c)+1e-145
            for z in range(3):
                e=np.broadcast_to(errors[c][z].e,(GRID,))
                # Trapezoidal Parseval is exact for every retained material test.
                # The analytic true-coefficient alias is added independently.
                cost=math.sqrt(float(np.mean(e*e)))*(1+1e-8)+8e-20*wide_bounds[c,z]+1e-140
                model2[k,z,c]+=float(L.mag())*cost*cost*(1+1e-9)
                high2[k,z,c]+=float(L.mag())*(3.566e-11*wide_bounds[c,z])**2*(1+1e-9)
        # Only the genuine two free cuts are integrated by parts. Internal
        # traces cancel for the actual C2 field, including its metric profiles.
        for side,active,t in ((0,l==nodes[0],-1.),(1,r==nodes[-1],1.)):
            if active:
                xp=Ball(np.array([t]))
                coeff=pairs([old.evaluation(v,xp) for v in b],
                    [[old.evaluation(v,xp) for v in row] for row in h])
                for c in range(5):
                    Pj=fft_ball(coeff[c][0])
                    cap[side,:,c]=(1 if side==0 else -1)*Pj.c[0]
                    cap_model_error=float(np.mean(np.broadcast_to(errors[c][0].e,(GRID,))))
                    caperr[side,:,c]=np.broadcast_to(Pj.r,Pj.c.shape)[0]+cap_model_error*(1+1e-8)+3e-21*wide_bounds[c,0]+1e-140
                    caphigh[side,c]=3.566e-11*wide_bounds[c,0]*(1+1e-9)+1e-140
        if (count+1)%200==0:print("WEAK_CARTAN_PROGRESS",part,count+1,len(LL),flush=True)
    result.flush();rounding.flush()
    if not np.isfinite(result).all() or not np.isfinite(rounding).all() or np.min(model2)<0:
        raise ArithmeticError("nonfinite moments")
    np.save(out/"cut.npy",cap,allow_pickle=False)
    np.save(out/"cut-radius.npy",caperr,allow_pickle=False)
    np.savez_compressed(out/"bounds.npz",nodes=nodes[lo:hi+1],model2=model2,high2=high2,highCutL2=caphigh,oldCompletePolarRemainder=cuts)
    info=dict(first=lo,end=hi,part=part,controls="degree-four Bernstein on +/- binary64(1.715474e-7)",
        spanHex=float(TARGET).hex(),polynomialDegrees=degree,gaussOrder=nquad,angularGrid=GRID,
        materialAngles="all 0 through 354, physical frequency 3j, unnormalized cosine weak moments",
        representation="P phi_tau+A phi_theta+V phi minus the two free P_ann cut brackets",
        ordinaryPolarObligation="add the original complete polar Taylor remainder to the displayed cut centers",
        errorScope="model2 uses exact trapezoidal Parseval on finite angular tests; continuous radial remainder is separate",
        errors=np.sqrt(model2.sum(axis=0)*(1+1e-9)).tolist(),
        highAngular=np.sqrt(high2.sum(axis=0)*(1+1e-9)).tolist(),
        unresolved=["continuous radial source beyond the seven shapes","cubic and higher terms",
                    "old response subtraction, actual coefficients, C2 sleeves and exact polar lift"],
        files={name:old.digest(out/name) for name in ("body.npy","rounding.npy","cut.npy","cut-radius.npy","bounds.npz")})
    (out/"summary.json").write_text(json.dumps(info,separators=(",",":"))+"\n")
    print("WEAK_CARTAN_MOMENTS",json.dumps(info,separators=(",",":")),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path);p.add_argument("part",type=int);p.add_argument("parts",type=int);p.add_argument("out",type=Path)
    a=p.parse_args();main(a.root,a.part,a.parts,a.out)
