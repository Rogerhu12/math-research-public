"""Signed bulk comparison in the two graded physical feet, on the flat optical cylinder."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from r508_material_scalar import Scalar

CHART_SHA = "d3cd50b4da1bb4b886fbec59c02adcc21055b4b4b2ddcee01c73602ec1407186"
STATE = "27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203"
ALPHA = (-1114+3*np.sqrt(3.))/1693.
LENGTH = -np.pi*ALPHA/3
OMEGA = np.pi/LENGTH


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def one(folder, name):
    out = list(folder.rglob(name))
    if len(out) != 1:
        raise ValueError(f"{name}: expected one file, found {len(out)}")
    return out[0]


def scalar_modes(z,t):
    i = np.searchsorted(z.times,t,side="right")-1
    v,p,h,co = z.data(i)
    d=t-z.times[i]
    x=d/h.c
    c=np.array([c.c for c in co])
    deg=np.arange(1,7)[:,None]
    pol=np.polynomial.polynomial.polyval
    v0=v.c+d*p.c+d*d*pol(x,c/(deg*(deg+1)))
    p0=p.c+d*pol(x,c/deg)
    q0=pol(x,c)
    b0=pol(x,c[1:]*np.arange(1,6)[:,None])/h.c
    h1=6.-5.05
    for b,g in zip(([0,0,0,1,-3,3,-1],[0,0,0,-1,5,-9,7,-2]),(z.ca.c,z.cb.c)):
        y=np.clip((t-5.05)/h1,0.,1.)
        b=np.array(b,dtype=float)
        k=np.arange(1,len(b)+1)
        pd=h1*y*pol(y,b/k)
        vd=h1*h1*y*y*pol(y,b/(k*(k+1)))+max(t-6.,0.)*pd
        in_bubble = 5.05<t<6.
        v0+=vd*g;p0+=pd*g
        if in_bubble:
            q0+=pol(y,b)*g
            b0+=pol(y,b[1:]*np.arange(1,len(b)))/h1*g
    return np.stack((v0,p0,q0,b0))



class SignedTrial:
    """Nominal xi=0 member, with the same signed quintics and interior P6 shape functions."""
    def __init__(self,root,X):
        from r596_full_physical_trial_load import design
        head=json.loads(one(root/"five","directional-head.json").read_text())
        if head["state"]!=STATE: raise ValueError("low state")
        self.grid=np.asarray(head["grid"])
        y,p,q,_=design(root/"five",self.grid,head["anchor"])
        # de Casteljau at 1/2 for the three quadratic controls yields h0+c(0).
        self.y,self.p,self.q=[v[...,0]+v[...,3] for v in (y,p,q)]
        self.wgt=np.array([.25,.5,.25])
        cut=json.loads(one(root/"collars","short-collars.json").read_text())
        self.nodes=np.load(one(root/"trace","nodes.npy"))
        vpath=one(root/"trace","values.npy")
        if sha(vpath)!=cut["referenceTrace"] or sha(one(root/"trace","nodes.npy"))!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":
            raise ValueError("signed P6 node or trace")
        self.values=np.load(vpath,mmap_mode="r")@self.wgt
        powers=one(root/"collars","collar-powers.npy")
        if sha(powers)!=cut["files"]["collar-powers.npy"]: raise ValueError("sleeve hash")
        self.width=np.diff(self.nodes)[:,None]*np.exp2(-np.load(powers).astype(float))
        self.parts=[]
        expected=0
        for a in sorted((json.loads(p.read_text())["first"],p) for p in (root/"interiors").rglob("summary.json") if p.with_name("interiors.npy").exists()):
            lo,summary=a
            rec=json.loads(summary.read_text());hi=rec["end"]
            arr=summary.with_name("interiors.npy")
            if lo!=expected or rec["nodalTraceSHA"]!=cut["referenceTrace"] or sha(arr)!=rec["interiorSha256"]:
                raise ValueError("P6 interior manifest")
            self.parts.append((lo,hi,np.load(arr,mmap_mode="r")))
            expected=hi
        if expected!=4119: raise ValueError("incomplete bubble basis")
        self.cc=np.cos(np.arange(355)[:,None]*X)
        from numpy.polynomial import Legendre
        self.shape=[(Legendre([.5,-.5])),(Legendre([.5,.5]))]
        self.shape += [(Legendre.basis(k)-Legendre.basis(k-2))/(2*k-1) for k in range(2,7)]
        self.skip=0

    def jets(self,t):
        i=np.searchsorted(self.grid,t)-1
        h=self.grid[i+1]-self.grid[i];x=(t-self.grid[i])/h
        y0,y1=self.y[i:i+2];d0,d1=self.p[i]*h;e0,e1=self.q[i]*h*h
        dd=y1-y0-d0-e0/2;b=d1-d0-e0;c=e1-e0
        co=np.stack([y0,d0,e0/2,10*dd-4*b+c/2,-15*dd+7*b-c,6*dd-3*b+c/2])
        low=np.stack([np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(co,order,axis=0))/h**order for order in range(4)])
        i=np.searchsorted(self.nodes,t)-1
        l,r=self.nodes[i:i+2];h=r-l
        if t<=l+self.width[i,0] or t>=r-self.width[i,1]:
            self.skip+=1
            return None
        lo,_,block=next(row for row in self.parts if row[0]<=i<row[1])
        values=np.concatenate((self.values[i:i+2],block[i-lo]@self.wgt))
        v=2*(t-l)/h-1
        deriv=np.array([[p.deriv(k)(v)*(2/h)**k for p in self.shape] for k in range(4)])
        modes=-deriv@values
        modes[:,:47]+=low
        return modes@self.cc


def geometry(modes,cos_y,theta_freq,w,u,q,qp,qpp,correction):
    # Evaluate the actual background expansion in its Möbius angle, then
    # differentiate the sampled physical angle at fixed material time.
    v,p,pp,ppp=modes@cos_y+correction
    hats=np.fft.rfft(np.stack((v,p,pp)),axis=1)
    def d(i,n):
        return np.fft.irfft(hats[i]*(1j*theta_freq)**n,n=len(v))
    a,aa,aaa=d(0,1),d(0,2),d(0,3)
    pa,paa,ppa=d(1,1),d(1,2),d(2,1)
    ww=w*w
    W=2*v-(p*p+a*a)/ww
    C=(aa+u*p)/ww-1
    M=(pa-u*a)/ww
    X=(pp-u*p)/ww-1
    if np.min(W)<.5 or np.max(C)>-.25:
        raise ValueError("physical pivot")
    ca=(aaa+u*pa)/ww
    ma=(paa-u*aa)/ww
    xa=(ppa-u*pa)/ww
    b=-M/C
    Q=-w*C/np.sqrt(W)
    Wa=-2*(p*M+a*C)
    Waa=-2*(pa*M+p*ma+aa*C+a*ca)
    Wd=-2*(p*X+a*M)+b*Wa
    L=(-Waa/W+Wa*Wa/W**2+ca*Wa/(C*W))/(2*Q*Q)
    T=X-M*M/C
    F=C*T+q*W/ww
    g=2*p*T/W-u
    H=u*X/C+p*F/(C*W)
    xd=(ppp-q*p-u*pp)/ww-2*u*(X+1)+b*xa
    md=xa-q*a/ww-2*u*M+b*ma
    cd=ma+u*(X-C)+q*p/ww+b*ca
    Td=xd+2*b*md+b*b*cd
    gd=2*((pp+b*pa)*T+p*Td-p*T*Wd/W)/W-q
    vol=w*ww*(-2*q/(ww*np.sqrt(W))+3*F/W**1.5)/Q
    B=-gd/2-g*g/4-H*g/2+q*L+vol
    P=-qpp/(4*q*q)+5*qp*qp/(16*q**3)-H*qp/(4*q*q)+B/q
    return Q,P


def feet(arc,t,X,label):
    nodes=arc["nodes"]
    i=np.searchsorted(nodes,t)-1
    h=nodes[i+1]-nodes[i]
    v=(t-nodes[i])/h
    c=(1-v)**2*((1+2*v)*arc["p"][i]+h*v*arc["l"][i])+v*v*((3-2*v)*arc["p"][i+1]+h*(v-1)*arc["r"][i])
    k=np.arange(len(c))
    g=X+len(X)*np.fft.irfft(c,n=len(X))
    gp=1+len(X)*np.fft.irfft(1j*k*c,n=len(X))
    m=np.arange(1,len(label)+1)
    h0=g+3*label@np.sin(m[:,None]*g)
    hp=1+3*(m*label)@np.cos(m[:,None]*g)
    plus=h0-np.pi*ALPHA
    ix=(-np.arange(len(X)))%len(X)
    minus=X-(plus-X)[ix]
    dplus=hp*gp
    dminus=dplus[ix]
    return (plus+minus)/2,(plus-minus)/6,dplus,dminus


def current_measure_error(root,receipt,coef):
    # Work in true flat x on each material time. For any fixed x the true
    # optical clock starts at 0 (or S) and has rate ell = 2zr+r-/(r++r-).
    # No chart approximation enters these bounds. The callback retains both
    # signs of the R617 signed potential on each of the 13,364 true cells.
    from r607_signed_action_mass import read,side_price,Box,box,D
    rows=read(root,receipt)
    bins=len(coef)-1
    envelope=[]
    for c in coef:
        c0=box(float(c[0]))
        tail=sum((box(float(abs(a)))*2 for a in c[1:]),box(0))
        envelope.append(c0+Box(-tail.hi,tail.hi))
    norm=Box(".685",".686")
    span=Box(".729","1.230")
    # Sum of four real root costs, the whole pure additional third derivative
    # and the small restored narrow-source fee, each from R617 real mass.
    total=box("7.129497")+box("21.209019")+box("23.448799")+box(".728640")+box("49.906141")+box(".000012005")
    details=[]
    for side,row in enumerate(rows):
        correction=box(0);design=box(0);original=box(0)
        def receive(As,z,dt,v):
            nonlocal correction,design,original
            r=(As*span)/norm
            if side:r=box(1)-r
            j=max(0,min(bins,int(np.floor(float(r.lo*bins)))-1))
            k=max(j,min(bins,int(np.ceil(float(r.hi*bins)))+1))
            take=envelope[j:k+1]
            val=z*span*Box(min(e.lo for e in take),max(e.hi for e in take))
            correction+=dt*(v-val).mag()
            design+=dt*val.mag()
            original+=dt*v.mag()
        other=sorted(rows[1-side],key=lambda p:p[0][0])
        far=sum(((box(w[1])-box(w[0]))*box(w[3]).sqrt() for w,g in other[1:-1] if w[3]>0),box(0))/box("1.370091")
        side_price(row,side,box(far.lo),observe=receive)
        if side:correction=box(min(correction.hi,(box("1336.516952")+design).hi))
        total+=correction
        details.append(dict(residual=str(correction.hi),projected=str(design.hi),signedOriginal=str(original.hi)))
    # On both .0008 initial cores, r <= 1.230*.00081/.685 < .00146.
    # The masked comparison is exactly zero there at both ends.
    occupied=np.flatnonzero(np.any(coef!=0,axis=1))
    if len(occupied) and min(occupied[0]-1,bins-occupied[-1]-1)/bins<.00146:
        raise ValueError("bulk cutoff overlaps the complete true core")
    return str(total.hi),details


def main(root, notes, out, harmonic, bins, n):
    receipt=json.loads((notes/"2026-12-08-e68bc6c3-R617-reflected-ad-receipt.json").read_text())
    cp=one(root,"r607-wave-clock.json")
    if sha(cp)!=receipt["metricSHA256"]:raise ValueError("metric hash")
    clock=sorted(json.loads(cp.read_text()),key=lambda d:d["l"])
    rb=np.array([f["r"] for f in clock])
    ap=one(root,"graded-physical-charts.npz")
    if sha(ap)!=CHART_SHA:raise ValueError("chart hash")
    with np.load(ap,allow_pickle=False) as f:
        arc={k:f[k] for k in ("nodes","p","l","r")}
    label_json=json.loads((notes/"2026-12-06-e68bc6c3-amplitude-anchored-physical-foot-receipt.json").read_text())
    if label_json["stateSha256"]!=STATE:raise ValueError("label hash")
    label=np.array(label_json["phase"]["physicalOutputLabel"])
    z=Scalar(one(root/"five","meta.json"),one(root/"five","jets.bin"))
    X=np.arange(n)*2*np.pi/n
    unit=np.exp(1j*X)
    trial=SignedTrial(root,X)
    y=np.angle((unit-.43)/(1-.43*unit))
    cos_y=np.cos(np.arange(z.jets.shape[1])[:,None]*y)
    theta_freq=np.arange(n//2+1)*3.
    time=np.linspace(4.72,6.18,513)
    ss=[]; uu=[]; jpmin=1e5;jpmax=0.
    used=[]
    for t in time:
        correction=trial.jets(t)
        if correction is None:continue
        used.append(t)
        row=clock[np.searchsorted(rb,t)]
        if not (row["l"]<=t<=row["r"]): raise ValueError("clock hole")
        w,u,q,qp,qpp=(np.mean(row[k]) for k in ("w","u","q","qt","q2"))
        Q,P=geometry(scalar_modes(z,t),cos_y,theta_freq,w,u,q,qp,qpp,correction)
        flat,s,ja,jb=feet(arc,t,X,label)
        jpmin=min(jpmin,np.min(ja),np.min(jb));jpmax=max(jpmax,np.max(ja),np.max(jb))
        if jpmin<=0 or np.min(np.diff(np.r_[flat,flat[0]+2*np.pi]))<=0 or np.min(s)<=0 or np.max(s)>=LENGTH:
            raise ValueError("comparison map folded or outside cylinder")
        U=P*Q*Q/(ja*jb)-5*OMEGA**2/(36*np.sin(OMEGA*s)**2)
        ss.append(np.interp(X,flat,s,period=2*np.pi)/LENGTH)
        uu.append(np.interp(X,flat,U,period=2*np.pi))
    ss=np.array(ss);uu=np.array(uu)
    if np.min(np.diff(ss,axis=0))<=0:raise ValueError("optical time order")
    r=np.arange(bins+1)/bins
    lo=float(np.max(ss[0]));hi=float(np.min(ss[-1]))
    keep_lo=np.ceil((lo+.02)*bins)/bins
    keep_hi=np.floor((hi-.02)*bins)/bins
    if keep_hi-keep_lo<.5:raise ValueError("missing bulk")
    taper=np.clip(np.minimum(r-keep_lo,keep_hi-r)*32,0,1)
    values=taper[:,None]*np.column_stack([np.interp(r,ss[:,j],uu[:,j]) for j in range(n)])
    coeff=np.fft.rfft(values,axis=1)[:,:harmonic+1]/n
    if np.max(abs(coeff.imag))>1e-5*max(1,np.max(abs(coeff.real))):
        raise ValueError("reflection of the signed bulk")
    re=coeff.real.copy()
    bounds=np.abs(re[:,0])+2*np.abs(re[:,1:]).sum(axis=1)
    mass=LENGTH/bins*(bounds[:-1]+bounds[1:]).sum()/2
    mass_up=Fraction(69,100)*sum((1 if k in (0,bins) else 2)*sum((1 if j==0 else 2)*abs(Fraction.from_float(float(v))) for j,v in enumerate(row)) for k,row in enumerate(re))/(2*bins)
    mass_ceiling=float(np.nextafter(float(mass_up),np.inf))
    coupling_ceiling=float(np.nextafter(float(4*(Fraction(2149367929,1000000)+mass_up)),np.inf))
    out.mkdir(exist_ok=True)
    np.savez(out/"signed-optical-measure.npz",clock=r,real=re,imag=np.zeros_like(re),s=LENGTH,
             material_tau=np.array(used),flat_time_min=ss.min(axis=1),flat_time_max=ss.max(axis=1))
    true_mass,details=current_measure_error(root,receipt,re)
    report=dict(trueMinusInterpolatedMeasureL1=true_mass,directedTrueHalves=details,physicalChart=sha(ap),trueClock=sha(cp),scalar=STATE,model="xi=0 signed t-s plus R497 scalar, R607 enclosed metric midpoints and reference northern foot",ignoredSampleOnSleeve=trial.skip,
                signedMeasure="Uhat_j(s) ds in period 2pi for 3x",modes=harmonic+1,
                regularBulk=[float(keep_lo),float(keep_hi)],rootTaper="zero with linear 1/32 shoulders",
                parityMaxImag=float(np.max(abs(coeff.imag))),modelMass=float(mass),modelMassUpper=mass_ceiling,uniformComplexEntryComparison=coupling_ceiling,
                untruncatedSource="R617 signed-action-and-shells: integral of sup_flatX |ell U| dt <2149.367929; includes narrow C2 sleeves, true roots and t-s",
                pairedJostEntryDefect="|true integral - exact model integral| <= 4*(2149.367929+mass_upper), all signed j,k and frequency signs; no order times chart error",
                pending=["sharp kernel error incl unresolved rho(r) and angular/time tails","higher ordered and opposite endpoint feedback, both true polar graphs","710 distributed history, material and phase border"])
    (out/"comparison.json").write_text(json.dumps(report,indent=2)+"\n")
    print("SIGNED_MEASURE",json.dumps(report),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("root",type=Path);p.add_argument("notes",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--harmonic",type=int,default=16);p.add_argument("--bins",type=int,default=128);p.add_argument("--angular",type=int,default=1024)
    a=p.parse_args();main(a.root,a.notes,a.output,a.harmonic,a.bins,a.angular)
