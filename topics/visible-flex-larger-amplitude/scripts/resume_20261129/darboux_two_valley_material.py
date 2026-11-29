"""One R814 Euler insertion, true archived R780 cut rays and one common finite metric."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import math
import os
import zipfile
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly, CubicHermiteSpline, CubicSpline
from scipy.optimize import least_squares

A=.075
B=.22
MID=.145
L0=1/512
HMAX=.56
RHO={-1:15/44,1:1.}
FIRST={-1:-3,1:-2}
CUT={i:(A if i==-1 else B)-i*RHO[i]*np.ldexp(L0,-FIRST[i]) for i in (-1,1)}
ARCHIVE_SHA="2d55cb1780e49c40b1d51605518f69d3ccd919505d0cc7d50bba3633c22de155"
FINAL_SHA="f2e6bd3ab5162ca953a2a9ddc7717f73513dad609f6e5a13c2d854ac3862985a"
JOURNAL_SHA="31b748dbdbd67753f05310072bb664021c9a5c52ba5664f7cf97c62e19505420"
MODES=np.array([2.,3.,4.,5.,6.])


def midpoint(q):
    return (float(Fraction(str(q[0])))+float(Fraction(str(q[1]))))/2


def digest_file(path):
    h=sha256()
    with Path(path).open("rb") as f:
        for z in iter(lambda:f.read(1<<20),b""):h.update(z)
    return h.hexdigest()


def donor():
    path=Path(os.environ["R816_R780_ARCHIVE"])
    if path.stat().st_size!=106371761 or digest_file(path)!=ARCHIVE_SHA:
        raise ValueError("wrong complete R780 archive")
    with zipfile.ZipFile(path) as z:
        def member(name):
            hits=[v for v in z.namelist() if Path(v).name==name]
            if len(hits)!=1:raise ValueError("missing or ambiguous R780 member "+name)
            return hits[0]
        raw=z.read(member("final.json"))
        if sha256(raw).hexdigest()!=FINAL_SHA:raise ValueError("wrong original R780 FINAL")
        data=json.loads(raw)["actual"];rays={};h=sha256()
        with z.open(member("units.jsonl")) as stream:
            for line in stream:
                h.update(line)
                if b'r780_true_cap_all_five_lines_' not in line:continue
                row=json.loads(line);key=row["key"]
                for side in (-1,1):
                    if key=="r780_true_cap_all_five_lines_"+str(side):rays[side]=row["value"]
        if h.hexdigest()!=JOURNAL_SHA or len(rays)!=2:raise ValueError("incomplete signed cap ray source")
    return data,rays


def ramp(t):
    v=np.clip(t,0.,1.)
    return v**3*(10+v*(-15+6*v)),30*v*v*(1-v)**2,60*v*(1-v)*(1-2*v)


def hcap(t,L):
    d=L/.22
    a,ap,_=ramp((t-.5-d/2)/(d/2));b,bp,_=ramp((t-.75+d)/(2*d));c,cp,_=ramp((t-1+d)/(d/2))
    return (1-a)/2+b-c/2,-ap/d+bp/(2*d)-cp/d


def cap(r,side):
    rim=A if side==-1 else B
    x=np.maximum(np.abs(r-rim)/RHO[side],1e-24)
    n=np.floor(np.log2(L0/x)).astype(int);L=np.ldexp(L0,-n)
    t=x/L;h,ht=hcap(t,L);ell=np.log(256/x**2)
    W=x**5*np.exp(h*ell)/32
    Wr=-side*W*((5-2*h)/x+ht*ell/L)/RHO[side]
    return np.where(r==rim,0,W),np.where(r==rim,0,Wr)


def smoothr(x):
    eps=.0002;t=np.clip((x+eps)/(2*eps),0,1)
    value=280*eps*t**5*(1/20+t*(-1/10+t*(1/14-t/56)))
    der=140*t**4*(.25+t*(-.6+t*(.5-t/7)))
    return np.where(x<=-eps,0,np.where(x>=eps,x,value)),np.where(x<=-eps,0,np.where(x>=eps,1.,der))


def cell_cuts(depth):
    cuts=[A,B,MID,.102,.188,CUT[-1],CUT[1],CUT[-1]+.0002,CUT[1]-.0002]
    for st in (.081,.124,.167):
        for c in (st,st+.018,st+.024,st+.042):
            cuts.extend((c-.0002,c+.0002))
    for side in (-1,1):
        rim=A if side==-1 else B
        for n in range(FIRST[side],depth+1):
            L=np.ldexp(L0,-n);d=L/.22
            cuts.extend(rim-side*RHO[side]*L*np.array([.5,.5+d/2,.5+d,.75-d,.75+d,1-d,1-d/2,1.]))
    return np.unique(cuts)


def old_profile(r,valleys):
    r=np.asarray(r,float);h=0*r;hp=h.copy()
    for st in (.081,.124,.167):
        y=r-st;sign=np.where(y<.021,1.,-1.)
        u=np.minimum(y,.042-y)
        b,db=smoothr(u);e,de=smoothr(u-.018)
        h+=HMAX*(b-e)/.018;hp+=sign*HMAX*(db-de)/.018
    v=np.where(r<=MID,valleys[0],valleys[1]);vp=0*r
    for side in (-1,1):
        rim=A if side==-1 else B
        ext=(r<.102 if side==-1 else r>.188)
        dist=np.abs(r-rim);edge=RHO[side]*np.ldexp(L0,-FIRST[side])
        u=np.clip((dist-edge)/.0002,0,1)
        y=edge+.0002*(u-u**4*(2.5-3*u+u*u))
        w=.5*(y/RHO[side])**4
        base=w/np.sqrt(1+w*w)
        deriv=-side*2*y**3*(1-ramp(u)[0])/RHO[side]**4/(1+w*w)**1.5
        v=np.where(ext,base,v);vp=np.where(ext,deriv,vp)
    a=v+(1-v/HMAX)*h;ap=vp*(1-h/HMAX)+(1-v/HMAX)*hp
    w=a/np.sqrt(1-a*a);wp=ap/(1-a*a)**1.5
    for side in (-1,1):
        active=r<CUT[side] if side==-1 else r>CUT[side]
        # Restrict the true deep-cell formula to its physical domain.
        rr=np.where(active,r,CUT[side]);wc,wpc=cap(rr,side)
        w=np.where(active,wc,w);wp=np.where(active,wpc,wp)
    return w,wp


class Patch:
    def __init__(self,center,width,amplitude,packet_center=.1):
        self.x0=math.log(center);self.width=width;self.amplitude=amplitude
        self.phi=(Polynomial([1.,0.,-1.])**12)
        self.center=packet_center
        z=self.width*.14
        self.h=self.phi.deriv(4)-(4**2+6**2)*z*z*self.phi.deriv(2)+24**2*z**4*self.phi
        self.norm=max(np.max(abs(self.h(np.linspace(-1,1,257)))),1.)
        self.dh=self.h.deriv()

    def log(self,r):
        x=np.log(r)-self.x0;y=x/self.width
        t,dt,_=ramp((1-np.abs(y))/.48)
        tx=-dt*np.sign(y)/(.48*self.width)
        z=(y-self.center)/.14;active=np.abs(z)<1;zc=np.clip(z,-1,1)
        val=self.amplitude*np.where(active,self.h(zc),0.)/self.norm
        dx=self.amplitude*np.where(active,self.dh(zc),0.)/(self.norm*self.width*.14)
        return t*x+val,t+x*tx+dx

    def grain(self):
        z=[-1.,-.52,.52,1.,self.center-.14,self.center,self.center+.14]
        return np.exp(self.x0+self.width*np.array(z))


class Material:
    def __init__(self,valleys,patch):
        self.valleys=np.asarray(valleys);self.patch=patch
        self.delta=None

    def profile(self,r):
        w,wp=old_profile(r,self.valleys)
        if self.patch is None:return w,wp
        e,e_x=self.patch.log(np.asarray(r));f=np.exp(e)
        return w*f,(wp+w*e_x/r)*f

    def metric(self,r):
        w,wp=self.profile(r);E=1+w*w;Ep=2*w*wp
        if self.delta is not None:
            inside=(r>self.metric_bounds[0])&(r<self.metric_bounds[1])
            lo,hi=self.metric_bounds;rc=np.clip(r,lo,hi)
            d=np.where(inside,self.delta(rc),0.);dp=np.where(inside,self.delta(rc,1),0.)
            fac=np.exp(d);E=1+w*w*fac;Ep=fac*(2*w*wp+w*w*dp)
        return E,Ep


def central_scalar(mat,r):
    # The transfer domain stops at the original two true-cap cuts.
    def sm(x):
        eps=.0002
        if x<=-eps:return 0.,0.
        if x>=eps:return x,1.
        t=(x+eps)/(2*eps)
        return (280*eps*t**5*(1/20+t*(-1/10+t*(1/14-t/56))),
                140*t**4*(.25+t*(-.6+t*(.5-t/7))))
    h=hp=0.
    for st in (.081,.124,.167):
        y=r-st;sg=1. if y<.021 else -1.;u=min(y,.042-y)
        b,db=sm(u);e,de=sm(u-.018)
        h+=HMAX*(b-e)/.018;hp+=sg*HMAX*(db-de)/.018
    if .102<=r<=.188:
        v=mat.valleys[0 if r<=MID else 1];vp=0.
    else:
        side=-1 if r<.102 else 1
        rim=A if side==-1 else B;rho=RHO[side]
        edge=rho*math.ldexp(L0,-FIRST[side])
        t=min(1.,max(0.,(abs(r-rim)-edge)/.0002))
        y=edge+.0002*(t-t**4*(2.5-3*t+t*t))
        w=.5*(y/rho)**4;v=w/math.sqrt(1+w*w)
        vp=-side*2*y**3*(1-t**3*(10+t*(-15+6*t)))/rho**4/(1+w*w)**1.5
    av=v+(1-v/HMAX)*h;ap=vp*(1-h/HMAX)+(1-v/HMAX)*hp
    w=av/math.sqrt(1-av*av);wp=ap/(1-av*av)**1.5
    patch=mat.patch
    if patch is None:return w,wp
    x=math.log(r)-patch.x0;y=x/patch.width
    if abs(y)>=1:return w,wp
    t=min(1.,(1-abs(y))/.48)
    b=t**3*(10+t*(-15+6*t));db=-30*t*t*(1-t)**2*math.copysign(1.,y)/(.48*patch.width)
    z=(y-patch.center)/.14;v=dv=0.
    if abs(z)<1:
        fac=patch.amplitude/patch.norm
        v=fac*patch.h(z);dv=fac*patch.dh(z)/(patch.width*.14)
    fac=math.exp(b*x+v)
    return w*fac,(wp+w*(b+x*db+dv)/r)*fac


def transfers(mat,slopes,modes,meter,dense=False):
    jj=np.asarray(modes,int);sides={}
    for side in (-1,1):
        init=np.stack((np.ones(len(jj)),[slopes[side,j] for j in jj]),axis=1).ravel()
        lo=CUT[side];hi=MID
        # Every narrow physical ramp and Euler control boundary is an integration endpoint.
        rows=np.unique(np.r_[lo,hi,cell_cuts(-4),[] if mat.patch is None else mat.patch.grain()])
        rows=rows[(rows>=min(lo,hi))&(rows<=max(lo,hi))]
        if side==1:rows=rows[::-1]
        packs=[]
        for l,h in zip(rows[:-1],rows[1:]):
            if h==l:continue
            def deriv(r,y):
                w,wp=central_scalar(mat,r);f,fp=y.reshape(-1,2).T
                return np.stack((fp,(wp/w)*(jj*jj*f/r-fp)),axis=1).ravel()
            sol=solve_ivp(deriv,(l,h),init,method="DOP853",rtol=meter,atol=meter*1e-3,
                         max_step=max(abs(h-l)/3,1e-12),dense_output=dense)
            if not sol.success or not np.isfinite(sol.y[:,-1]).all():
                raise FloatingPointError("finite physical characteristic transfer failed")
            init=sol.y[:,-1];packs.append((min(l,h),max(l,h),sol.sol))
        sides[side]=(init.reshape(-1,2),packs)
    return sides


def match(sides,modes):
    u=sides[-1][0].copy();v=sides[1][0].copy()
    a=MID/np.asarray(modes)**2
    u[:,1]*=a;v[:,1]*=a
    nl=np.linalg.norm(u,axis=1);nr=np.linalg.norm(v,axis=1)
    det=(u[:,0]*v[:,1]-u[:,1]*v[:,0])/(nl*nr)
    scale=np.sum(u*v,axis=1)/nr**2
    return det,scale


def sparse_state(sides,side,r):
    packs=sides[side][1];r=np.asarray(r)
    out=np.empty((r.size,len(sides[side][0]),2))
    used=np.zeros(r.size,bool)
    for l,h,solution in packs:
        ids=np.flatnonzero((r>=l-2e-14)&(r<=h+2e-14)&~used)
        if len(ids):out[ids]=solution(np.clip(r[ids],l,h)).T.reshape(len(ids),-1,2);used[ids]=True
    if not np.all(used):raise ValueError("query outside central transfer")
    return out


def pick_material(opt,prior,rays):
    fp={(side,j):midpoint(prior["true_cap_readout"][str(side)]["cut_fprime"][str(j)])
        for side in (-1,1) for j in (2,3,4,5,6)}
    original=np.array([midpoint(v) for v in prior["strict_original_box"]])
    # Original paid left states only specify the Euler insertion station.
    old=Material(original,None)
    prelim=transfers(old,fp,[2],opt["shoot_rtol"],True)
    choices=np.array([.1436,.1443,.1448])
    state=sparse_state(prelim,-1,choices)[:,0,:]
    merit=np.abs(choices*state[:,1]-2*state[:,0])/(1+np.abs(state[:,0])+choices*np.abs(state[:,1]))
    center=float(choices[np.argmax(merit)])
    trials=[]
    for amp in opt["insertion_amplitudes"]:
        patch=Patch(center,opt["euler_log_halfwidth"],amp)
        def error(z):
            mat=Material(z,patch)
            return match(transfers(mat,fp,[2,3],opt["shoot_rtol"]),[2,3])[0]
        fit=least_squares(error,original,bounds=(np.full(2,1e-8),np.full(2,HMAX-.00001)),
                    xtol=1e-13,ftol=1e-13,gtol=1e-13,max_nfev=opt["shoot_evaluations"])
        mat=Material(fit.x,patch);sides=transfers(mat,fp,MODES,opt["shoot_rtol"],True)
        det,scale=match(sides,MODES)
        # Integrate the new full central signed expression, before (uncertain) old cap contributions.
        x=np.unique(np.r_[np.linspace(CUT[-1],CUT[1],1201),patch.grain(),MID])
        vals=np.empty((len(x),2,2))
        for s in (-1,1):
            mask=(x<=MID if s==-1 else x>MID)
            vals[mask]=sparse_state(sides,s,x[mask])[:,:2,:]*(1 if s==-1 else scale[:2,None])
        ff,gg=vals[:,0,0],vals[:,1,0];df,dg=vals[:,0,1],vals[:,1,1]
        raw=(x*df*dg-9*df*gg-4*ff*dg+12*ff*gg/x)/(2*mat.profile(x)[0]*x*x)
        bnum=float(np.trapz(raw,x))
        trial=dict(valleys=fit.x.tolist(),amplitude=amp,center=center,low_mismatch=det[:2].tolist(),
                   high_mismatch=det[2:].tolist(),multipliers=scale.tolist(),signed_central_tilt=bnum,
                   nfev=int(fit.nfev),cost=float(fit.cost))
        trials.append((max(abs(det[:2])),trial,mat,sides,scale))
    best=min(trials,key=lambda row:(row[0]>1e-6,-min(abs(np.asarray(row[1]["high_mismatch"]))),row[0]))
    mat,sides,scale=best[2:]
    mat.prior=prior;mat.rays=rays;mat.sides=sides;mat.scale=scale
    mat.record=dict(old_archive=ARCHIVE_SHA,selected=best[1],all_insertions=[r[1] for r in trials],
                    seed_scope="Numerical new double shoot and signed central transfer; the old full uncertain tilt interval is not a sign certificate for this numerical point.")
    return mat


def cap_anchors(mat,side,j):
    rec=mat.rays[side][str(j)]
    rim=A if side==-1 else B
    den=midpoint(mat.prior["true_cap_readout"][str(side)]["original_cut_f"][str(j)])
    out=[(rim,0.,0.,0.)]
    for nstr,pair in rec["data"].items():
        n=int(nstr)
        if n<rec["first"] or n>rec["nstar"] or nstr not in rec["gauge"]:continue
        L=np.ldexp(L0,-n);r=rim-side*RHO[side]*L
        q=midpoint(rec["gauge"][nstr]);F,Z=[q*midpoint(w) for w in pair]
        w=L**4/2
        f=(r/rim)**(j*j)*F/den
        fp=j*j*f/r+side*(rim/r)**(j*j)*L**4*Z/(32*RHO[side]*w*den)
        _,wp=mat.profile(r);fpp=(wp/w)*(j*j*f/r-fp)
        out.append((r,f,fp,fpp))
    return sorted(out)


def build_seed(mat):
    # Global finite C2 trial modes: true retained dyadic endpoint jets and both actual central rays.
    mesh=np.unique(np.r_[np.linspace(CUT[-1],CUT[1],501),mat.patch.grain(),MID,CUT[-1],CUT[1]])
    allv=np.empty((len(mesh),2,2))
    for side in (-1,1):
        use=mesh<=MID if side==-1 else mesh>MID
        allv[use]=sparse_state(mat.sides,side,mesh[use])[:,:2,:]*(1 if side==-1 else mat.scale[:2,None])
    mat.modes=[]
    for i,j in enumerate((2,3)):
        records=cap_anchors(mat,-1,j)
        plus=cap_anchors(mat,1,j)
        for index,r in enumerate(mesh):
            y,yp=allv[index,i];w,wp=mat.profile(r)
            records.append((r,y,yp,(wp/w)*(j*j*y/r-yp)))
        records.extend((r,y*mat.scale[i],yp*mat.scale[i],ypp*mat.scale[i]) for r,y,yp,ypp in plus)
        records.sort(key=lambda q:q[0]);unique=[]
        for row in records:
            if unique and abs(row[0]-unique[-1][0])<=2e-12:continue
            unique.append(row)
        rs=np.array([row[0] for row in unique]);vectors=np.array([row[1:] for row in unique])
        scale=max(float(np.max(abs(vectors[:,0]))),.04*float(np.max(abs(vectors[:,1]))),1e-20)
        mat.modes.append(BPoly.from_derivatives(rs,vectors/scale))
    nodes=np.unique(np.r_[np.linspace(A,B,901),cell_cuts(18),mat.patch.grain()])
    nodes=nodes[np.r_[True,np.diff(nodes)>1e-12]];nodes[-1]=B
    w,wp=mat.profile(nodes)
    mat.height=CubicHermiteSpline(nodes,w,wp).antiderivative()
    mat.z_top=float(mat.height(B))
    return mat
