"""Freeze the actual five meridians on the two pairs of P6 cells for the joint density."""
import json
from pathlib import Path
import sys

import numpy as np

from r508_material_scalar import Ball
from r596_full_physical_trial_load import actual_slopes_guard, design
from r596_joined_physical_load import COEFF, SPAN
from r628_correlated_meridian_model_errors import combine, open_model, unique
from r628_darboux_null_test_pairings import NODE_SHA, digest


def prepare(root, out, side):
    B, borders = open_model(root / "model")
    weights = unique(root / "weights", "installed-weights.npz")
    with np.load(weights) as w:
        nodes, principal = w["nodes"], w["principal"]
    out.mkdir(exist_ok=True, parents=True)
    np.save(out / "nodes.npy", nodes)
    if digest(out / "nodes.npy") != NODE_SHA or principal.shape != (4119, 3):
        raise ValueError("different original meridian")
    center = (3.70, 7.26)[side]
    first = int(np.searchsorted(nodes, center, "right") - 1)
    inds = [first, first+1]
    L, R = nodes[first], nodes[first+2]
    if not (R < 4.64 or L > 6.76):
        raise ValueError("pilot requires the constant metric column and no compact pulse")
    grid = np.asarray(B.head["grid"])
    y, dp, dq, port = design(root / "five", grid, B.head["anchor"])
    ep, eq = actual_slopes_guard(grid, y, B.head["anchor"])
    r = Ball(1.699864e-7, 1e-22) / Ball(SPAN)
    controls = []
    for z in (-1, -.5, 0, .5, 1):
        u = (1+r*z)/2
        controls.append(Ball(COEFF[:,0])*(1-u)*(1-u) + Ball(COEFF[:,1])*2*u*(1-u)
                        + Ball(COEFF[:,2])*u*u)
    pars = [combine(Ball(port.T), t) for t in controls]
    all_edges = np.unique(np.r_[L, R, nodes[first+1], grid, B.clock[:, 0], borders[0].starts, borders[1].starts])
    edges = all_edges[(L <= all_edges) & (all_edges <= R)]
    trials = []
    for k in range(np.searchsorted(grid,L,"right")-1,np.searchsorted(grid,R,"left")):
        h = Ball(grid[k+1])-grid[k]
        zz = []
        for ctrl in controls:
            v0, v1 = (combine(Ball(t),ctrl) for t in (y[k],y[k+1]))
            p0, p1 = (combine(Ball(dp[k,j],ep[k,j]),ctrl)*h for j in range(2))
            q0, q1 = (combine(Ball(dq[k,j],eq[k,j]),ctrl)*h*h for j in range(2))
            a=v1-v0-p0-q0/2;b=p1-p0-q0;c=q1-q0
            coeff=[v0,p0,q0/2,10*a-4*b+c/2,-15*a+7*b-c,6*a-3*b+c/2]
            zz.append([[f.c.tolist(),np.broadcast_to(f.r,np.shape(f.c)).tolist()] for f in coeff])
        trials.append([grid[k],grid[k+1],zz])
    def pair(x):
        return [float(x.c),float(x.r)]
    clock=B.clock[(B.clock[:,0]<R)&(B.clock[:,1]>L)]
    meta=dict(cells=inds,span=[L,R],edges=edges.tolist(),node3=nodes[first:first+3].tolist(),
              principal=principal[inds].tolist(),clock=clock.tolist(),
              eta=[pair(p.at(0)/16) for p in pars],kappa=[pair(p.at(1)) for p in pars],
              controls=[-1,-.5,0,.5,1],xiMax=1.699864e-7, mesh=NODE_SHA,trial=trials)
    (out/"physical-trial.json").write_text(json.dumps(meta,separators=(",",":"))+"\n")



import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np

from r508_material_scalar import Ball


O=12
DT=np.longdouble
UP=DT("1.000000000002")
ROUND=DT("4.e-17")
TINY=DT("1.e-170")
ONE=DT(1)


class Series:
    """Ordinary powers in the common normalized time and one real-circle value radius."""
    def __init__(self,c,e=0):
        self.c=np.asarray(c,dtype=DT)
        self.e=np.asarray(e,dtype=DT)*UP+TINY
        self.n=np.sum(abs(self.c),axis=0)*UP+TINY

    @classmethod
    def con(cls,x,e=0):
        x=np.asarray(x,dtype=DT)
        c=np.zeros((O+1,)+x.shape,dtype=DT);c[0]=x
        return cls(c,e)

    def __neg__(self):return Series(-self.c,self.e)

    def __add__(self,x):
        if not isinstance(x,Series):x=Series.con(x)
        a,b=align(self.c,x.c)
        return Series(a+b,self.e+x.e+ROUND*(self.n+x.n))

    __radd__=__add__

    def __sub__(self,x):return self+(-x)

    def __mul__(self,x):
        if not isinstance(x,Series):
            return Series(self.c*x,abs(x)*(self.e+ROUND*self.n))
        a,b=align(self.c,x.c)
        c=np.zeros((2*O+1,)+np.broadcast_shapes(a.shape[1:],b.shape[1:]),DT)
        for i in range(O+1):
            c[i:i+O+1]+=a[i]*b
        e=(self.n*x.e+x.n*self.e+self.e*x.e+ROUND*self.n*x.n
           +np.sum(abs(c[O+1:]),axis=0))
        return Series(c[:O+1],e)

    __rmul__=__mul__

    def inverse(self,root=False):
        # Coefficients are witnesses only. Verify the full product on [-1,1].
        a=self.c;y=np.zeros_like(a);y[0]=1/np.sqrt(a[0]) if root else 1/a[0]
        for k in range(1,O+1):
            if root:
                y[k]=-sum((2*k-j)*a[j]*y[k-j] for j in range(1,k+1))/(2*k*a[0])
            else:
                y[k]=-sum(a[j]*y[k-j] for j in range(1,k+1))/a[0]
        w=Series(y);p=(self*w*w if root else self*w)-1
        lo=a[0]-np.sum(abs(a[1:]),axis=0)*UP-self.e-ROUND*self.n
        if root:
            ly=y[0]-np.sum(abs(y[1:]),axis=0)*UP-ROUND*w.n
            if np.min(ly)<=0:raise ArithmeticError("nonpositive inverse-root witness")
            lo=lo*ly/UP
        if np.min(lo)<=0:raise ArithmeticError("uncovered denominator")
        return Series(y,(p.n+p.e)*UP/lo)


def align(a,b):
    n=max(a.ndim,b.ndim)
    return (a.reshape((O+1,)+(1,)*(n-a.ndim)+a.shape[1:]),
            b.reshape((O+1,)+(1,)*(n-b.ndim)+b.shape[1:]))


def restrict(coeff,der,l,r,L,R):
    h=Ball(R)-L
    c=[Ball(np.asarray(v[0]),np.asarray(v[1])) for v in coeff]
    for k in range(der):c=[j*c[j]/h for j in range(1,len(c))]
    a=((Ball(l)-L)+(Ball(r)-L))/(2*h);b=(Ball(r)-l)/(2*h)
    zero=Ball(np.zeros_like(c[0].c));z=[zero]
    for f in reversed(c):
        zz=[val*a for val in z]+[zero]
        for j in range(len(z)):zz[j+1]=zz[j+1]+z[j]*b
        zz[0]=zz[0]+f;z=zz
    z=z[:-1]
    v=np.zeros((O+1,c[0].c.size),DT)
    e=np.zeros(c[0].c.size,DT)
    for j,t in enumerate(z):
        v[j]=t.c;e+=np.broadcast_to(t.r,e.shape)
    return v,e*UP


def sample(c,e,mat,me):
    c=np.asarray(c,dtype=DT);mat=np.asarray(mat,dtype=DT)
    # Input c may be a binary64 matrix lifted exactly to long double.
    s=c@mat
    gamma=DT(4*len(mat)+12)*np.finfo(DT).eps
    err=np.asarray(e,dtype=DT).sum()*UP+np.sum(np.sum(abs(c),axis=0)*(np.asarray(me,dtype=DT)+gamma))*UP
    return Series(s,err)


def shape_integrals(l,r,L,R):
    # Integrate exact dyadic endpoints before converting the signed functional
    # to extended precision. Every coefficient has its own conversion bound.
    a=((F(l)-F(L))+(F(r)-F(R)))/(F(R)-F(L));b=(F(r)-F(l))/(F(R)-F(L))
    leg=[[F(1)],[a,b]]
    for n in range(2,7):
        p,q=leg[-2:];z=[F(0)]*(n+1)
        for j,t in enumerate(q):z[j]+=(2*n-1)*a*t/n;z[j+1]+=(2*n-1)*b*t/n
        for j,t in enumerate(p):z[j]-=(n-1)*t/n
        leg.append(z)
    shapes=[[(1-a)/2,-b/2],[(1+a)/2,b/2]]
    for n in range(2,7):
        z=leg[n].copy()
        for j,t in enumerate(leg[n-2]):z[j]-=t
        shapes.append([v/(2*n-1) for v in z])
    out=np.zeros((7,O+1),DT);err=np.zeros_like(out)
    for i,sp in enumerate(shapes):
        for k in range(O+1):
            exact=(F(r)-F(l))*sum(v/(j+k+1) for j,v in enumerate(sp) if not ((j+k)&1))
            c=float(exact);out[i,k]=c
            err[i,k]=float(abs(exact-F(c)))*(1+1e-14)+1e-180
    return out,err


def mappath(path):
    return np.memmap(path,dtype="<f8",mode="r")


def interpolation_bound():
    # For t in [l/D,(l+1)/D], multiply the endpoint maxima of each
    # linear Lagrange factor. Scale all five rational bounds by one denominator.
    D=32768;points=(-D,-D//2,0,D//2,D);common=24*D**4;worst=0
    for l in range(-D,D):
        total=0
        for x in points:
            p=math.prod(max(abs(l-y),abs(l+1-y)) for y in points if x!=y)
            den=math.prod(abs(x-y) for y in points if x!=y)
            assert not common%den
            total+=p*(common//den)
        worst=max(worst,total)
    if worst!=61098269622222302256 or common!=27670116110564327424:
        raise ArithmeticError("different five-point interpolation bound")
    return [worst,common]


def measure(root,work,out):
    if np.finfo(DT).eps>=DT("2e-19"):raise ArithmeticError("extended arithmetic required")
    meta=json.loads((work/"reference.json").read_text());trial=json.loads((work/"physical-trial.json").read_text())
    raw=mappath(work.parent/"reference.bin");O1=meta["O"]+1
    if raw.nbytes!=meta["bytes"] or O1!=O+1 or meta["N"]!=4096:raise ValueError("partial physical stream")
    N=4096;n=N//2+1
    def mats(spec):
        return {k:np.stack([raw[t//8:t//8+n] for t in spec[k]]).astype(DT) for k in ("C","S")}
    geo=mats(meta["basis"]);phys=mats(meta["physical"])
    rad=np.asarray(meta["rad"]);pr=np.asarray(meta["pr"])
    Freq=3*np.arange(47)
    norm=np.ones(n,dtype=DT)*2/N;norm[[0,-1]]=ONE/N
    projection=phys["C"]*norm
    models,borders=open_model(root/"model")
    oldp=unique(root/"old3","joined-physical-body.npy")
    if hashlib.file_digest(oldp.open("rb"),"sha256").hexdigest()!="a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff":
        raise ValueError("different original three controls")
    old=np.load(oldp,mmap_mode="r")
    out.mkdir(exist_ok=True,parents=True)
    rhs=np.zeros((2,7,355,5),DT);fee=np.zeros_like(rhs)
    kap=np.zeros_like(rhs);caperr=np.zeros_like(rhs)
    model2=np.zeros((2,5),DT);alias2=np.zeros_like(model2);frozen2=np.zeros_like(model2)
    ee=np.zeros((2,5),DT);peak=np.zeros((2,5),DT)
    g3=trial["node3"]
    starts=np.array([t[0] for t in trial["trial"]]);clock=np.asarray(trial["clock"])
    for l,r,fields in meta["pieces"]:
        ii=int(l>=g3[1]);L,R=g3[ii:ii+2];it=np.searchsorted(starts,l,"right")-1
        gl,gr,zs=trial["trial"][it]
        row=clock[np.searchsorted(clock[:,0],l,"right")-1]
        if not (L<=l<r<=R and gl<=l<r<=gr and row[0]<=l<r<=row[1]):raise ValueError("unmatched common clocks")
        base=[];native_w_bound=0.
        for nfield,(off,m,er,odd) in enumerate(fields):
            c=raw[off//8:off//8+O1*(m+1)].reshape(O1,m+1)
            if nfield==1:
                # On |Im X|=.021 the .43 disk map has max(|exp(iy)|,|exp(-iy)|)<1.055.
                # The exact W has balanced degree at most 194 (two 96 fields and two J factors).
                native_w_bound=float((abs(c).sum()+er)*1.055**196*1.00001)
            if m:
                base.append(sample(c,er,geo["S" if odd else "C"][:m+1],rad[odd,:m+1]))
            else:base.append(Series(c[:,0],er))
        f,w,x,c,sm,p,a,wi,u,k=base
        w2=wi.inverse();K=k*wi; H,hr=shape_integrals(l,r,L,R)
        # Outside the supported metric transition the first two derivatives
        # vanish and g is constant. Its true value belongs to the midpoint
        # enclosure of this exact, measured g-model.
        gc=Ball(row[7],row[10])
        # Evaluate at the native clock midpoint, which may lie outside the
        # pilot piece but must itself be on the same plateau.
        if not(row[1]<=4.64 or row[0]>=6.76):
            raise ValueError("amplitude clock row crosses a support edge")
        for j,coeff in enumerate(zs):
            h=[]
            for dr,da in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                co,er=restrict(coeff,dr,l,r,gl,gr)
                trig=phys["S" if da==1 else "C"][:47]
                mode=(1 if da==0 else -1)*Freq**da
                h.append(sample(co*mode,er*abs(mode),trig,pr[:47]))
            v,pt,at,tt,ta,aa=h
            gm=gc*Ball(*trial["eta"][j])
            g=DT(gm.c);eg=DT(gm.r)*UP
            if abs(g)+eg>DT("1e-8"):raise ArithmeticError("metric plateau enclosure")
            de0=-2*g+2*g*g
            de=Series.con(de0,(2*eg+ROUND*abs(g)+3*(abs(g)+eg)**3)*UP)
            ee0=1+de;ia=wi*ee0
            dx=de*(x+1)+ia*(tt-u*pt)
            dc=de*(c+1)+ia*(aa+u*pt)
            dm=de*sm+ia*(ta-u*at)
            dw=2*v-(wi*de)*(p*p+a*a)-ia*(pt*(2*p+pt)+at*(2*a+at))
            changed=w+dw
            ff=f+(c*dx+x*dc-2*sm*dm)+(dx*dc-dm*dm)-K*dw-(K*de)*changed
            jj=changed.inverse(root=True)
            den=(w2*ee0.inverse())*(jj*jj*jj)
            result=ff*den
            # Strip .021 in physical X. The incoming balanced field has the
            # R567 bounds and every meridian field is a finite Fourier sum.
            # Twice the real angular Wiener bound inflated by exp(46*.021)
            # is obtained directly from the signed time coefficients.
            hnorm=[]
            for dr,da in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
                arr,ers=restrict(coeff,dr,l,r,gl,gr)
                hnorm.append(float((np.sum(abs(arr),axis=0)+ers).__mul__(Freq**da).sum()*2.64*UP))
            z,ps,az,qq,aq,ab=hnorm
            iv=float(wi.n+wi.e)*1.000000001;w_hi=float(w2.n+w2.e)**.5*1.00000001;ec=2.001*(abs(float(g))+float(eg))
            ddx=ec*9.206+iv*(1+ec)*(qq+float(u.n+u.e)*ps)
            ddc=ec*13.251+iv*(1+ec)*(ab+float(u.n+u.e)*ps)
            ddm=ec*1.475+iv*(1+ec)*(aq+float(u.n+u.e)*az)
            ddw=2*z+iv*(ec*((1.529*w_hi)**2+(.707*w_hi)**2)+(1+ec)*(ps*(3.058*w_hi+ps)+az*(1.414*w_hi+az)))
            if ddw>=.01:raise ArithmeticError("complex W tube")
            # The strip denominator is >.603. Compute a positive upper
            # without cancellation; true absolute F_b <=8e-8 on this strip.
            kk=float(K.n+K.e)*1.00000001
            mag=(8e-8+12.251*ddx+8.206*ddc+ddx*ddc+2*1.475*ddm+ddm*ddm
                 +kk*ddw+kk*ec*(native_w_bound+ddw))
            ac=DT(1.0003*2*w_hi*w_hi*(1+ec)*mag/.603**1.5*1e-34)
            # exp[-.021*(4096-354)]/(1-exp[-.021*4096]) < 1e-34.
            nc=result.c@projection.T
            nerr=(np.sum(np.abs(result.c)*norm)*DT(4*n+8)*np.finfo(DT).eps
                  +np.sum(abs(result.c)*norm)*max(pr)+np.sum(result.e*norm)+ac)*UP+TINY
            scale=np.sum(abs(result.c),axis=0)
            tround=(DT(4*n+8)*np.finfo(DT).eps+max(pr))*np.sum(abs(result.c)*norm)*UP
            rr=(np.sqrt(np.sum(result.e*result.e*norm)*UP)+np.sqrt(709)*tround)*UP
            alias2[ii,j]+=(r-l)*709*ac*ac*UP
            model2[ii,j]+=(r-l)*(rr+ac*np.sqrt(709))**2*UP
            ee[ii,j]=max(ee[ii,j],rr)
            peak[ii,j]=max(peak[ii,j],np.max(scale+result.e))
            add=H@nc; ar=hr@abs(nc)+ROUND*(abs(H)@abs(nc))
            # Integral of the uniform-in-time projected remainder. Every
            # nodal/bubble P6 shape has sup at most one.
            ar+=(r-l)*nerr*UP
            fee[ii,:,:,j]+=ar+ROUND*(abs(add)+abs(rhs[ii,:,:,j]))
            rhs[ii,:,:,j]+=add
            for bd in borders:
                idx=np.searchsorted(bd.starts,l,"right")-1
                bl,br,be,_,_=bd.rows[idx]
                if r>br:raise ValueError("frozen-column grid")
                # Native coefficients are ordinary powers of y=(2*tau-bl-br)/(br-bl).
                kc=np.asarray(bd.data(idx)); midpoint=((Ball(l)-bl)+(Ball(r)-br))/(Ball(br)-bl)
                slope=(Ball(r)-l)/(Ball(br)-bl)
                zp=[Ball(np.zeros(kc.shape[1])) for _ in range(4)]
                for i in range(4):
                    ap=[Ball(1.)];bp=[Ball(1.)]
                    for t in range(i):ap.append(ap[-1]*midpoint);bp.append(bp[-1]*slope)
                    for t in range(i+1):zp[t]=zp[t]+ap[i-t]*bp[t]*math.comb(i,t)*kc[i]
                sk=Ball(*trial["kappa"][j]); ps=[v0*sk for v0 in zp]
                frozen2[ii,j]+=(r-l)*(sk.mag()*be)**2/(1+9*bd.first**2)*UP
                pp=np.stack([p0.c for p0 in ps]);prad=np.stack([np.broadcast_to(p0.r,p0.c.shape) for p0 in ps])
                val=H[:,:4]@pp
                ce=abs(H[:,:4])@prad+hr[:,:4]@abs(pp)+ROUND*(abs(H[:,:4])@abs(pp))
                sl=slice(bd.first,bd.last)
                caperr[ii,:,sl,j]+=ce+ROUND*(abs(val)+abs(kap[ii,:,sl,j]))
                kap[ii,:,sl,j]+=val
    # Upper bound the final conversion to binary64 and the piece summation.
    guard=DT("5e-15")*(len(meta["pieces"])+1)
    def frozen(x):
        c=x.astype("<f8");return c,(abs(x-c.astype(DT))+guard*abs(x)+TINY)
    center,conv=frozen(rhs);cc,kconv=frozen(kap)
    rb=np.asarray((fee+conv)*UP,dtype="<f8")*(1+1e-12)
    kb=np.asarray((caperr+kconv)*UP,dtype="<f8")*(1+1e-12)
    adj=np.asarray(old[trial["cells"]])
    vals=np.array(trial["controls"]);t=(1+vals*(trial["xiMax"]/2.171e-7))/2
    funcs=np.stack([(1-t)**2,2*t*(1-t),t*t])
    diff=center+cc-np.einsum("ihjk,kv->ihjv",adj,funcs)
    signed=np.concatenate((diff[:,2:].reshape(10,355,5),(diff[0,1]+diff[1,0])[None]))
    np.savez_compressed(out/"physical-joint-moments.npz",cells=trial["cells"],nodes=g3,
      center=center,radius=rb,kappaCenter=cc,kappaRounding=kb,modelL2Squared=np.asarray(model2*UP,dtype="<f8")*(1+1e-12),
      aliasL2Squared=np.asarray(alias2*UP,dtype="<f8")*(1+1e-12),
      frozenH1DualSquared=np.asarray(frozen2*UP,dtype="<f8")*(1+1e-12),
      commonValueDensityDual=np.array([np.sqrt(np.sum(model2/(np.asarray(trial["principal"])[:,2:3]/34+reserve),axis=0)*UP) for reserve in (4.79154174e-10,2.43e-10)],dtype="<f8")*(1+1e-10),
      closedDifferenceDiagnostic=signed,
      diagnosticsReference="three nominal physical rows before refined force and five Cartan differences")
    print("JOINT_NONLINEAR_GAUSS",json.dumps(dict(cells=trial["cells"],nodes=g3,pieces=len(meta["pieces"]),
      peak=peak.astype(float).tolist(),interpolation=interpolation_bound(),
      cubicScope="whole H1 test only: five bubbles per cell and common two-cell nodal hat; each outer half-hat is saved as a fixed-parameter integral",
      peakPointModel=ee.astype(float).tolist(),densityModelL2=(np.sqrt(model2)*UP).astype(float).tolist(),
      closedOldThreeCenterDifference=float(np.max(abs(signed))),maxNumericRadius=float(rb.max()))),flush=True)



if __name__=="__main__":
    if sys.argv[1]=="prepare":
        prepare(Path(sys.argv[2]),Path(sys.argv[3]),int(sys.argv[4]))
    elif sys.argv[1]=="measure":
        measure(*map(Path,sys.argv[2:5]))
    else:
        raise ValueError("expected prepare or measure")
