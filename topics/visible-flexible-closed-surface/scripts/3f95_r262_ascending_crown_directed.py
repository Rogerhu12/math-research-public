"""Directed whole-bridge geometry of the actual selected ascending quintic, before modal/spline refinement."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from fractions import Fraction as Q
from pathlib import Path
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from mpmath import iv
HERE=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);return mod
G=load("3f95_short_arc_geometry")
core=load("3f95_short_native_cut_exact_jet")
F,I=G.F,G.I
iv.dps=44
CUT=Q(.85);L=Q(.4089625397995302);RIGHT=Q(.07)
B=Q(21,20);H=Q(5,4);INNER=Q(9,20);R=Q(3,5)
PAYLOAD="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90"
PARENT="a1b9686566539dd1d595ff96608057b969af516f55af9f0efa0e5b16e7da36e0"
PAIRS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def box(q):
    v=float(q);f=Q(v)
    return (F.lo(v) if f>q else v,F.hi(v) if f<q else v)
def exact_iv(q):
    return iv.mpf(q.numerator)/q.denominator
def hull(a,b):return np.minimum(a[0],b[0]),np.maximum(a[1],b[1])
def grow(x,r):return F.lo(x[0]-r),F.hi(x[1]+r)
def mag(x):return np.maximum(abs(x[0]),abs(x[1]))
def scalar(v):return F.pt(float(v))

def coefficients(manifest):
    j=json.loads(manifest.read_text());path=manifest.parent/j["payload_file"]
    if (F.sha(manifest)!="7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e" or
        j["payload_sha256"]!=PAYLOAD or F.sha(path)!=PAYLOAD or j["case"]!="gentle07" or
        tuple(j["shape"])!=(385,3,3,961)):raise ValueError("Wrong original finite donor")
    mesh=j["s"];i=int(np.searchsorted(mesh,float(CUT),side="right"))-1
    lo,hi=map(lambda z:Q(float(z)),mesh[i:i+2]);h=hi-lo;u=(CUT-lo)/h
    if not 0<=u<=1:raise ArithmeticError("Physical cut outside its local cell")
    data=np.memmap(path,mode="r",dtype="<f8",shape=tuple(j["shape"]))
    ends=data[i:i+2].reshape(6,3,961)
    weights=[[core.evaluate(core.derivative(core.HERMITE[k],a),u)*h**(k%3-a) for k in range(6)] for a in range(3)]
    table=np.zeros((3,2882,3,2,2));rest=[[Q(0) for b in range(3)] for a in range(3)]
    for m in range(961):
        n=3*m
        for d in range(3):
            vals=[Q(float(v)) for v in ends[:,d,m]]
            for a in range(3):
                q=sum(x*y for x,y in zip(weights[a],vals))
                if d==2 and not m:q+=CUT if a==0 else 1 if a==1 else 0
                if d==1 and not m:
                    if q:raise ArithmeticError("Tangential constant sine has a stored displacement")
                    continue
                for b in range(3):rest[a][b]+=abs(q)*(n+1)**b*n**3
                v=q if not m else (-q if d==1 else q)/2
                table[a,n,d,int(d==1),:]=box(v)
    return (table[...,0],table[...,1]),np.array([[core.upper(q) for q in row] for row in rest]),i

def angular_endpoints(manifest,frame,N):
    raw,rest,idx=coefficients(manifest)
    dft=F.DirectedDFT(N)
    c,r=F.physical_spectra(raw,dft,dft.phase(raw[0].shape[1],1,N))
    arr=(F.lo(c-r),F.hi(c+r))
    delta=F.ivbox(iv.pi/N)[1]
    def at(a,d,j):return arr[0][j,a,d],arr[1][j,a,d]
    def part(a,b,j):
        v=[at(a,k,j+b) for k in range(3)]
        if b==1:
            v[0]=F.sub(v[0],at(a,1,j));v[1]=F.add(v[1],at(a,0,j))
        elif b==2:
            v[0]=F.sub(F.sub(v[0],F.mul(scalar(2),at(a,1,j+1))),at(a,0,j))
            v[1]=F.sub(F.add(v[1],F.mul(scalar(2),at(a,0,j+1))),at(a,1,j))
        return v
    rawjets={}
    for a in range(3):
        for b in range(3):
            val,slope,acc=[part(a,b,j) for j in range(3)]
            rem=core.upper(Q(delta)**3*Q(rest[a,b])/6)
            ab=core.upper(Q(delta)**2/2)
            rawjets[a,b]=[grow(v,F.hi(F.hi(F.hi(delta*mag(w))+F.hi(ab*mag(y)))+rem))
                          for v,w,y in zip(val,slope,acc)]
    tab=json.loads(frame.read_text())
    if tab["kernel_blob"]!="2d4d847c4b9566bc7816ad15f932be2bdaab72d5" or tab["tau"]!=1 or len(tab["rows"])!=N:
        raise ValueError("Wrong true R351 tangent data")
    # Enclose the true cylindrical components on the entire angular box.
    # Their first ordinary angular derivative is X_(b+1)-J X_b.
    # Use |Gamma|<1.104, |Gamma'|=1, k<3.621, |k'|<135.
    limits=(2.11,4.63,153.)
    for b in range(3):
        for d in (0,1):
            lo=np.empty(N);hi=np.empty(N)
            for k,row in enumerate(tab["rows"]):
                if row["query"]!={"pi":[2*k+1,N]}:raise ValueError("Wrong phase or order of true half-grid")
                bounds=row["jets"][b][d]
                lo[k]=math.nextafter(float(bounds[0]),-math.inf)
                hi[k]=math.nextafter(float(bounds[1]),math.inf)
            gamma=grow((lo,hi),F.hi(delta*limits[b]))
            rawjets[0,b][d]=F.add(rawjets[0,b][d],gamma)
    return rawjets,idx

def crown():
    y=1-RIGHT;x=y*(1-y);s=1-2*y;w=B-INNER
    rr=(INNER+w*y**3*(10-15*y+6*y*y),-30*w*x*x,60*w*x*s)
    zz=(H+x+x*x,-s*(1+2*x),-12*x)
    return {(a,b):[box(q) for q in ((rr[a],0,zz[a]) if b==0 else (0,rr[a],0) if b==1 else (-rr[a],0,0))] for a in range(3) for b in range(3)}

def chart_range(poly,l,h):
    n=len(poly)-1
    shifted=[sum(poly[k]*math.comb(k,j)*l**(k-j) for k in range(j,n+1))*h**j for j in range(n+1)]
    controls=[sum(Q(math.comb(i,j),math.comb(n,j))*shifted[j] for j in range(i+1)) for i in range(n+1)]
    return box(min(controls))[0],box(max(controls))[1]

def physical(left,right,l,h):
    ans={}
    # Y=P_left+h01*(P_right-P_left)+h10 L V_left+...
    # For both positive radial derivatives the unweighted P_left vanishes.
    for a,b in PAIRS:
        line=[]
        basis=[chart_range([Q(c)*L**(k%3-a) for c in core.derivative(core.HERMITE[k],a)],l,h) for k in (3,1,2,4,5)]
        for d in range(3):
            z=left[0,b][d] if not a else scalar(0)
            vals=(F.sub(right[0,b][d],left[0,b][d]),left[1,b][d],left[2,b][d],right[1,b][d],right[2,b][d])
            for wt,v in zip(basis,vals):z=F.add(z,F.mul(wt,v))
            line.append(z)
        ans[a,b]=line
    return ans

def metric_boxes(jets,ids,l,h):
    V,U=jets[1,0],jets[0,1];E,Fg,Gg=I.normsq(V),I.dot(V,U),I.normsq(U)
    def avg(x):
        # All terms nonnegative, pairwise or sequential accumulation each
        # falls under 181*eps/(1-181*eps). Both divisions are directed.
        lower=np.maximum(0.,x[0][ids])
        a=F.lo(np.sum(lower)*(1-1e-13));b=F.hi(np.sum(x[1][ids])*(1+1e-13))
        return F.div((a,b),scalar(len(ids)))
    e,g=avg(E),avg(Gg)
    if l*L<Q(".0002"):
        s0=Q(2,5);r=Q(9,500);eps=Q(1,10000);c=Q(49,100)
        f0=1+eps*s0**4;p0=4*eps*s0**3;f2=12*eps*s0*s0
        ff=f0+p0*r+(2*f2+c)*r*r/6;pp=p0+(f2+c)*r/2
        mu=iv.sqrt(exact_iv(c/ff))
        s=iv.mpf([exact_iv(CUT+L*l-s0-r).a,exact_iv(CUT+L*(l+h)-s0-r).b])
        v=mu*s;ep=iv.exp(v);em=iv.exp(-v)
        ff=exact_iv(ff)*(ep+em)/2+exact_iv(pp)*(ep-em)/(2*mu)
        e,g=hull(e,scalar(1)),hull(g,F.ivbox(ff*ff))
    if (1-l-h)*L<Q(".0002"):
        # Exact far germ at radius parameter RIGHT+L(t-1); use rational
        # Bernstein ranges for the crown's radius and first derivatives.
        y0=1-RIGHT+L*(1-l-h);dy=L*h;w=B-INNER
        rr=chart_range([INNER,0,0,10*w,-15*w,6*w],y0,dy)
        rp=chart_range([0,0,-30*w,60*w,-30*w],y0,dy)
        zp=chart_range([-1,0,6,-4],y0,dy)
        e=hull(e,F.add(I.square(rp),I.square(zp)));g=hull(g,I.square(rr))
    return e,g

def metric_range(jets,ids,l,h):
    e,g=metric_boxes(jets,ids,l,h)
    V,U=jets[1,0],jets[0,1];E,Fg,Gg=I.normsq(V),I.dot(V,U),I.normsq(U)
    re=F.sub(F.div(E,e),scalar(1));rg=F.sub(F.div(Gg,g),scalar(1));fg=F.div(Fg,I.iroot(F.mul(e,g)))
    return float(np.max(F.hi(np.maximum(mag(re),mag(rg))+mag(fg))))

def prove(o):
    if o.angles<8192 or o.angles&(o.angles-1) or o.radial<32:raise ValueError("Expected full circle and positive grid")
    left,span=angular_endpoints(o.manifest,o.frame,o.angles);right=crown()
    # Each mathematical odd*pi/(6*181) is strictly inside its cell. Verify
    # that the actual numpy binary evaluation used by the frozen producer
    # lies in exactly the same closed cell.
    ids=[];N=o.angles
    for j,v in enumerate((np.arange(181)+.5)*np.pi/(3*181)):
        k=((2*j+1)*N)//(12*181)
        if not (F.ivbox(2*k*iv.pi/N)[1]<v<F.ivbox(2*(k+1)*iv.pi/N)[0]):
            raise ArithmeticError("Literal frozen reference angle outside proved angular cell")
        ids.append(k)
    a=dict(W=math.inf,rho=math.inf,z=math.inf,area=math.inf,sylvester=math.inf,norm=0.,mixed=0.,gram=0.)
    failed=[];rows=[]
    for j in range(o.radial):
        l=Q(j,o.radial);h=Q(1,o.radial);jets=physical(left,right,l,h);P=jets[0,0]
        m=G.raw_measure(jets,8.69)
        cross=I.cross(jets[0,1],jets[1,0]);rho=I.iroot(I.add(I.square(P[0]),I.square(P[1])))
        horizontal=I.add(F.mul(P[0],cross[0]),F.mul(P[1],cross[1]))
        w=F.add(F.mul(F.sub(scalar(1),F.div(box(R),rho)),horizontal),F.mul(G.vertical_flow(P[2]),cross[2]))
        w=F.div(w,I.iroot(I.normsq(cross)))
        r=dict(W=float(w[0].min()),rho=float(rho[0].min()),z=m["z"],area=m["area"],
               sylvester=m["raw_K_Sylvester_min"],norm=m["norm"],mixed=m["mixed"],gram=metric_range(jets,ids,l,h))
        for k in a:a[k]=(max if k in ("norm","mixed","gram") else min)(a[k],r[k])
        ok=(r["area"]>0 and r["sylvester"]>0 and r["W"]>.115001 and r["rho"]>.415001 and r["z"]>.348001
            and r["norm"]<1.879499 and r["mixed"]<3.758999)
        if not ok:failed.append(j)
        rows.append(r)
    out=dict(schema="actual-ascending-crown-quintic-entire-bridge-v1",source=F.sha(Path(__file__)),frame_sha=F.sha(o.frame),
             manifest_sha=F.sha(o.manifest),payload=PAYLOAD,cut_span=span,cut=float(CUT).hex(),length=float(L).hex(),
             crown_B=str(B),crown_H=str(H),crown_cut=float(RIGHT).hex(),target_numeric_parent=PARENT,
             radial=o.radial,angles=N,boxes=o.radial*N,K=8.69,whole_geometry_pass=not failed,failed=failed,summary=a)
    with o.out.open("x") as f:json.dump(dict(out,rows=rows),f,separators=(",",":"),allow_nan=False)
    print(json.dumps(dict(out,receipt=F.sha(o.out)),allow_nan=False),flush=True)
    if failed:raise ArithmeticError(("unresolved radial strips",len(failed)))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","frame","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--angles",type=int,default=8192);p.add_argument("--radial",type=int,default=256)
    prove(p.parse_args())
