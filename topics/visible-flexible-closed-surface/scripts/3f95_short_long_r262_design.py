"""Design real W585-to-R262 Hermite bridges and refine one frozen radial metric.

The old native six jets and all mixed angular derivatives are supplied directly,
before the original common-cut correction. One exact finite Fourier inlet is held
fixed. Every design field is a single quintic-Hermite/B-spline Cartesian map.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
from types import SimpleNamespace

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.linalg import solveh_banded,LinAlgError

HERE=Path(__file__).resolve().parent
def module(stem):
    spec=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj
api=module("3f95_short_long_r262_connector")
base,band=api.base,api.band
def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw),allow_nan=False),flush=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def arrsha(x):return hashlib.sha256(np.asarray(x,"<f8").tobytes()).hexdigest()


class Ports:
    def __init__(self,raw):
        self.raw=raw
        self.native_tables={}
        self.left_tables={}
        self.left_fields={}

    def left(self,u):
        key=u.tobytes()
        if key not in self.left_tables:
            self.left_tables[key]=np.stack([np.stack([base.angular(self.raw.modes,u,b)@a for b in range(3)])
                                            for a in self.raw.left_coef])
        return self.left_tables[key]

    def left_field(self,t,u,L):
        key=t.tobytes(),u.tobytes(),L
        if key not in self.left_fields:
            P,V,A=self.raw.left_coef
            # Keep low cylindrical modes as ordinary Hermite interpolation.
            # Decay the sharper actual modes over their angular wavelength.
            # The compensating Taylor terms preserve all prescribed radial jets.
            rates=.6*L*np.maximum(np.asarray(self.raw.modes)[:,1]-12,0)
            incoming=np.stack((P,L*V+rates*P,L*L*A+2*rates*L*V+rates**2*P))
            exp=np.exp(-t[:,None]*rates)
            tables=[base.upper.polynomials(t,a)[:,:3]@incoming for a in range(3)]
            factors=(exp*tables[0],exp*(tables[1]-rates*tables[0])/L,
                     exp*(tables[2]-2*rates*tables[1]+rates*rates*tables[0])/L**2)
            ans={}
            angular=[base.angular(self.raw.modes,u,b) for b in range(3)]
            for a,b in api.KEYS:
                ans[a,b]=np.einsum("tk,uck->tuc",factors[a],angular[b],optimize=True)
            self.left_fields[key]=ans
        return self.left_fields[key]

    def right(self,end,scale,shift,u):
        key=end,u.tobytes()
        if key not in self.native_tables:
            cfg=copy.copy(self.raw)
            cfg.s0,cfg.scale,cfg.height=end,1.,0.
            self.native_tables[key]=cfg.native_entrance(u)
        b=self.native_tables[key]*scale**(1-np.arange(3))[:,None,None,None]
        b[0,0,:,2]+=shift
        return b



class Field(base.Field):
    def __init__(self,ports,design,t,u,spans,modes,operators=True):
        self.t,self.u,self.shape=t,u,(len(t),len(u))
        self.operator=False
        end,scale,shift,L=design
        left=ports.left_field(t,u,L)
        right=ports.right(end,scale,shift,u)
        z={}
        for a,b in api.KEYS:
            # The original native s increases toward the receiving cap.
            h=base.upper.polynomials(t,a)[:,3:]*L**np.arange(3)/L**a
            z[a,b]=left[a,b]+np.einsum("tr,ruc->tuc",h,right[:,b])
        self.base={k:v.reshape(-1,3) for k,v in z.items()}
        self.factors={}
        self.nn=(spans-1)*(3*modes+2)
        if operators:
            ch=[(axis,k*3) for k in range(modes+1) for axis in range(3) if axis!=1 or k]
            for a,b in api.KEYS:self.factors[a,b]=base.radial(t,spans,a)/L**a,base.angular(ch,u,b)
    def jets(self,x,keys):
        if x is None:return [self.base[k] for k in keys]
        return super().jets(x,keys)


def mean_metric(field,x):
    v,u=[a.reshape(field.shape+(3,)) for a in field.jets(x,[(1,0),(0,1)])]
    return np.stack(((v*v).sum(axis=2).mean(axis=1),(u*u).sum(axis=2).mean(axis=1)),axis=1)


def observe(model,x,target,cap):
    xyz,_,op,_,dirs=band.arrays(model,x,target)
    P,V,U,A,B,D,n,area=xyz
    rho=np.linalg.norm(P[:,:,:2],axis=2)
    z=P[:,:,2]
    k=np.maximum(abs(dirs[0][-1]),abs(dirs[1][-1]))
    supp=-(P[:,:,0]*n[:,:,0]+P[:,:,1]*n[:,:,1]+np.maximum(z-.781,0)*n[:,:,2])
    E=target[:,0]
    # The material length for a target with variable E is integral sqrt(E) ds.
    # This displayed composite trapezoid is a numerical meridian diagnostic.
    length=float(np.trapezoid(np.sqrt(E),model.t))*cap["L"]
    chord=np.linalg.norm(P[-1]-P[0],axis=1)
    peak=np.unravel_index(np.argmax(op),op.shape)
    return dict(gram=float(op.max()),k=float(k.max()),area=float(area.min()),support=float(supp.min()),
        norm=float(np.linalg.norm(P,axis=2).max()),mixed=float(np.hypot(2.194+rho,.233+abs(z)).max()),
        zmin=float(z.min()),mean_metric_meridian=length,max_end_chord=float(chord.max()),
        chord_reserve=length-float(chord.max()),peak=[float(model.t[peak[0]]),float(model.u[peak[1]])])


def retained(ports,ends):
    raw=ports.raw
    # Original source tables are genuine on this range, C vanishes, and R249/R253
    # bound the remaining original W. Sampling radii by equal physical length and
    # angles by true material length also gives an explicit position cover.
    edge=float(raw.src.common_start/raw.src.metric.lam)
    if edge<=float(api.joint.ad.base.ld(raw.src.metric.prefix)):raise ValueError("Final corrected prefix was expected inside the terminal decreasing arc")
    last=np.nextafter(edge,0.)
    u=np.linspace(0,np.pi/3,81)
    keep={}
    for end in ends:
        if end>=last:continue
        s=np.linspace(end,last,47)
        ref=copy.copy(raw)
        ref.scale,ref.height=1.,0.
        p=np.stack([ref.point(si,u)[0] for si in s])
        f=np.asarray(raw.src.metric.profile(np.array([last],dtype=api.joint.LD))[0],float)[0]
        # f is decreasing from the common correction to the true .6 cut.
        # At each circle D3 equivariance and the material 2pi/3 arc give
        # rho<=2pi*f/(3sqrt(3))*sqrt(1+2e-9). The true remaining tail has
        # f=r<=.6; the interior cap is the inherited flat disk.
        rhotop=max(f,.6)*2*np.pi/(3*np.sqrt(3))*1.000000002
        cover=((last-end)/92+1.074*np.pi/(6*80))*1.000000002+2.27e-7
        # R262 full-domain ||P|| bound and final tail meridian length. The
        # manifest's numerical tail length is rounded up by 0.0002 here; this
        # particular remaining-height transfer is a diagnostic, not a directed
        # proof of that integral.
        zlower=float(p[-1,:,2].min())-1.074*np.pi/(6*80)-2.27e-7-(
               float(raw.src.metric.total)-last+.457+.151)*1.000000002
        keep[end]=(p,cover,rhotop,zlower)
    return keep


def cap_bounds(data,design):
    p,cover,rhomax,zlow=data
    _,scale,shift,L=design
    R=1.893511
    zfloor=scale*zlow+shift
    # Cap and shoulder points have nonnegative height on this upper half.
    rim=scale*p.copy()
    rim[:,:,2]+=shift
    rho=np.linalg.norm(rim[:,:,:2],axis=2)
    bound0=float(np.linalg.norm(rim,axis=2).max())+scale*cover
    mix0=float(np.hypot(2.194+rho,.233+abs(rim[:,:,2])).max())+scale*cover
    # On the part after the true common-start use ||X||<=R, rho<=rhomax,
    # z>=zlow. Mixed squared distance is bounded by scale^2 R^2+2 scale
    # times the maximum of 2.194*rho + (.233+shift)*sqrt(R^2-rho^2).
    assert -.233<=shift<=0 and 0<=rhomax<R and zfloor>0
    b=.233+shift
    at=min(rhomax,R*2.194/np.hypot(2.194,b))
    extra=2.194*at+b*np.sqrt(R*R-at*at)
    mix1=np.sqrt(scale**2*R**2+2*scale*extra+2.194**2+b*b)
    upper=np.sqrt(scale**2*R**2+2*scale*shift*zlow+shift*shift)
    minheight=min(float(rim[:,:,2].min())-scale*cover,zfloor)
    return dict(L=L,retained_norm_upper=float(max(bound0,upper)),retained_mixed_upper=float(max(mix0,mix1)),
          retained_z_lower=float(minheight),retained_arm_height_gap=float(minheight-.463),
          retained_original_K=8.490841/scale,unshifted_final_z_lower=float(zlow),final_rho_upper=float(rhomax))


def score(o,cap):
    # Unacceptable complete remaining cap/arm geometry is penalized here,
    # before choosing any candidate for the inverse solve.
    return (o["gram"]+.13*max(o["k"]-8.30,0)+2*max(.145-o["support"],0)
          +5*max(max(o["mixed"],cap["retained_mixed_upper"])-3.759,0)
          +10*max(max(o["norm"],cap["retained_norm_upper"])-1.8795,0)
          +3*max(.025-cap["retained_arm_height_gap"],0)
          +2*max(.10-o["area"],0)+4*max(-o["chord_reserve"],0))


def target_frozen(ports,design,t,space,x):
    m=Field(ports,design,t,(np.arange(181)+.5)*np.pi/(3*181),*space)
    g=mean_metric(m,x)
    # Anchor the value and first physical radial derivative on each side,
    # always using the very same 181 angles and literal finite seed field.
    end,scale,shift,L=design
    ma=Field(ports,design,np.array([0.,1.]),m.u,*space)
    V,U,A,B=[v.reshape(ma.shape+(3,)) for v in ma.jets(x,[(1,0),(0,1),(2,0),(1,1)])]
    dg=2*np.stack(((V*A).sum(axis=2).mean(axis=1),(U*B).sum(axis=2).mean(axis=1)),axis=1)
    pair=mean_metric(ma,x)
    fn,pn,_=ports.raw.src.metric.profile(np.array([end],dtype=api.joint.LD))
    intended=np.array([[1.,ports.raw.f**2],[1.,(scale*float(fn[0]))**2]])
    slopes=np.array([[0.,2*ports.raw.f*ports.raw.p],[0.,2*scale*float(fn[0])*float(pn[0])]])
    eps=1e-4
    for j,sgn in ((0,1),(1,-1)):
        d=sgn*(t-j)*L
        h=api.trans(np.minimum(d/eps,1),0)
        g+=h[:,None]*(intended[j]-pair[j]+sgn*d[:,None]*(slopes[j]-dg[j]))
    if np.min(g)<=0:raise ValueError("Frozen radial metric lost positivity")
    return g


def transfer(x,old,new):
    so,mo=old
    sn,mn=new
    tt=np.linspace(0,1,8*max(so,sn)+1)
    samp=base.radial(tt,so,0)@x.reshape(so-1,3*mo+2)
    z=np.zeros((sn-1,3*mn+2))
    z[:,:samp.shape[1]]=np.linalg.lstsq(base.radial(tt,sn,0),samp,rcond=None)[0]
    return z.ravel()
def solve_stage(ports,d,case,space,x,steps,frozen=None):
    sp,mo=space
    t=np.r_[0,(np.arange(3*sp+3)+.5)/(3*sp+3),1]
    u=np.linspace(0,np.pi/3,max(41,3*mo+2))
    if frozen is None:
        target=lambda md,y:mean_metric(md,y)
    else:
        fs,fx=frozen
        cached={}
        def target(md,y):
            key=md.t.tobytes()
            if key not in cached:cached[key]=target_frozen(ports,d,md.t,fs,fx)
            return cached[key]
    train=Field(ports,d,t,u,*space)
    tv=np.unique(np.r_[0.,1.,(np.arange(4*sp+7)+.371)/(4*sp+7),np.arange(sp+1)/sp])
    uv=np.unique(np.r_[0.,np.pi/3,(np.arange(4*mo+19)+.289)*np.pi/(3*(4*mo+19))])
    test=Field(ports,d,tv,uv,*space)
    # Use the same 181-point definition at every frozen evaluation. At design
    # time each proposed step gets its own angular averages and curvature guard.
    cfg=SimpleNamespace(peak_weight=5.,support=-1e4,sw=0.,kw=.17,kappa=8.08)
    mu=.002
    testobs=observe(test,x,target(test,x),case)
    best=(score(testobs,case),x.copy(),testobs,0)
    history=[testobs]
    for i in range(1,steps+1):
        g=target(train,x)
        H,grad,w=band.normal_system(train,x,g,cfg)
        loss=band.objective(train,x,g,w,cfg)[0]
        sc=1/np.sqrt(np.maximum(H[0],1e-10))
        for j in range(len(H)):H[j,:len(x)-j]*=sc[j:]*sc[:len(x)-j]
        base_diag=H[0].copy()
        accepted=False
        for _ in range(6):
            H[0]=base_diag+mu
            try:dx=sc*solveh_banded(H,-sc*grad,lower=True,check_finite=False)
            except LinAlgError:
                mu*=6
                continue
            for factor in (1,.5,.25,.125,.0625,.03125):
                y=x+factor*dx
                yloss=band.objective(train,y,target(train,y),w,cfg)[0]
                if yloss>=loss:continue
                obs=observe(test,y,target(test,y),case)
                # Enforce the physical estimates on the true shifted mesh.
                if obs["k"]>max(8.54,1.012*testobs["k"]):continue
                if obs["support"]<min(.13,testobs["support"]-.002):continue
                if obs["area"]<max(.04,.85*min(testobs["area"],.4)):continue
                x,testobs=y,obs
                history.append(obs)
                if score(obs,case)<best[0]:best=(score(obs,case),x.copy(),obs,i)
                mu=max(1e-9,mu*.45)
                accepted=True
                break
            if accepted:break
            mu*=6
        if not accepted:break
    return best[1],dict(first=history[0],best=best[2],last=history[-1],accepted=len(history)-1,
                        chosen=best[3],coefficient_sha=arrsha(best[1]))


def independent(ports,d,case,space,x,frozen,packet):
    sp,mo=space
    t=np.unique(np.clip(np.r_[0.,1.,(np.arange(139)+.403)/139,np.arange(sp+1)/sp,
            np.arange(sp+1)/sp+2e-5,np.arange(sp+1)/sp-2e-5],0,1))
    rows=np.asarray(packet["rows"])
    rows=rows[rows[:,0]<=np.pi/3+1e-12]
    scoreq=abs(np.diff(rows[:,13],2))+abs(np.diff(rows[:,14],2))
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(173)+.619)*np.pi/(3*173),
                      rows[1:-1,0][np.argsort(scoreq)[-28:]]])
    model=Field(ports,d,t,u,*space)
    gm=target_frozen(ports,d,t,*frozen)
    obs=observe(model,x,gm,case)
    ends=Field(ports,d,np.array([0.,1.]),u,*space)
    A,B=ports.left(u),ports.right(*d[:3],u)
    trace=copy.copy(ports.raw)
    trace.s0,trace.scale,trace.height=d[0],d[1],d[2]
    direct=trace.point(d[0],u)
    lj,rj=[],[]
    for key,z,old in zip(api.KEYS,ends.jets(x,api.KEYS),direct):
        a,b=key
        z=z.reshape(2,len(u),3)
        lj.append(float(np.linalg.norm(z[0]-A[a,b],axis=-1).max()))
        rj.append(float(np.linalg.norm(z[1]-old,axis=-1).max()))
    if max(lj+rj)>5e-9:raise ArithmeticError(f"Physical Hermite seam mismatch: {lj}, {rj}")
    return dict(**obs,angle_sites=len(u),radial_sites=len(t),left_sixjet=lj,right_sixjet=rj,
                target_grid_sha=arrsha(gm),field_coef_sha=arrsha(x))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work",type=Path,required=True)
    p.add_argument("--data",type=Path)
    args=p.parse_args()
    args.work.mkdir(parents=True,exist_ok=True)
    work=Path(tempfile.mkdtemp(prefix="w585-design-",dir=args.work))
    recover=module("2ecf-r262-four-field-reconstruction")
    data=args.data if args.data else work/"m12-prefix-data.npz.gz"
    if not args.data:recover.fetch_blob(recover.PREFIX_BLOB,3112330,recover.PREFIX_SHA,data)
    if sha(data)!=recover.PREFIX_SHA:raise ValueError("Changed R262 prefix")
    raw,proj=work/"raw.json",work/"proj.json"
    subprocess.run(["node",str(HERE/"3f95_short_long_donor_physical.cjs"),"6144",".2","1.75",str(raw)],check=True)
    subprocess.run(["node",str(HERE/"3f95_short_long_donor_project.cjs"),str(raw),str(proj)],check=True)
    ring=json.loads(proj.read_text())
    opts=SimpleNamespace(data=data,ring=proj,start=.77,end=1.24,shift=-.04,width=.30,decay=1.2,inlet_modes=400)
    ports=Ports(api.Setup(opts))
    current=os.environ.get("SCIENTIFIC_COMMIT",os.environ.get("GITHUB_SHA","local source hashes"))
    emit("source",commit=current,driver_sha=sha(Path(__file__)),raw_sha=sha(data),
         projected_rim_sha=sha(proj),body="new W585-to-raw-R262 designs; 5778 correction assessed by R249 budgets")
    ends=[1.12,1.27,1.42,1.57,1.70]
    old=retained(ports,ends)
    t=np.unique(np.r_[np.linspace(0,1,25),.004,.012,.03,.97,.988,.996])
    u=np.linspace(0,np.pi/3,37)
    # Test the signed physical endpoint maps before any expensive solve.
    tt=np.array([0.,1.])
    dcheck=(ends[0],1.015,-.125,.59)
    test=Field(ports,dcheck,tt,u,4,2,False)
    left,right=ports.left(u),ports.right(*dcheck[:3],u)
    for a,b in api.KEYS:
        q=test.base[a,b].reshape(2,len(u),3)
        if max(abs(q[0]-left[a,b]).max(),abs(q[1]-right[a,b]).max())>5e-9:
            raise ArithmeticError(f"Signed physical Hermite endpoint jets disagree at {(a,b)}")
    choices=[]
    for end in old:
        for scale in (.985,1.015,1.045):
            for shift in (-.225,-.175,-.125,-.085,-.055):
                for L in (.36,.47,.59,.73,.88,1.05):
                    d=end,scale,shift,L
                    cap=cap_bounds(old[end],d)
                    model=Field(ports,d,t,u,4,2,False)
                    o=observe(model,None,mean_metric(model,None),cap)
                    choices.append((score(o,cap),d,cap,o))
    choices.sort(key=lambda z:z[0])
    passed=[r for r in choices if r[2]["retained_norm_upper"]<=1.8795 and
            r[2]["retained_mixed_upper"]<=3.759 and r[2]["retained_arm_height_gap"]>0 and
            r[2]["retained_original_K"]<1/.115]
    ranked=passed if passed else choices
    # Choose physically different parameter triples, not two identical copies
    # of the best candidate that happen to use adjacent interpolation lengths.
    picks=[ranked[0],next((r for r in ranked[1:] if r[1][:3]!=ranked[0][1][:3]),ranked[1])]
    emit("actual_physical_screen",examined=len(choices),passed_retained_geometry=len(passed),
        top=[dict(score=z[0],physical=z[1],retained=z[2],seed=z[3]) for z in ranked[:4]])
    space=(12,9)
    fits=[]
    for _,d,cap,oldobs in picks:
        x,r=solve_stage(ports,d,cap,space,np.zeros((space[0]-1)*(3*space[1]+2)),32)
        emit("variable_metric_design",design=d,retained=cap,**r)
        fits.append((score(r["best"],cap),d,cap,x))
    _,d,cap,x=min(fits,key=lambda z:z[0])
    frozen=(space,x.copy())
    freezehash=arrsha(np.r_[d,space,x])
    emit("freeze",physical=d,space=space,control_sha=arrsha(x),frozen_sha=freezehash,
        metric="181 fixed half-sector midpoint means of E and G for this exact finite field; F=0; both endpoint value/slope anchored at physical width .0001")
    # The 12, 24 and 48 radial knot spaces are literally nested.
    stages=((24,12,34),(48,20,40))
    last=space
    for ns,nm,nsteps in stages:
        nsps=(ns,nm)
        seed=transfer(x,last,nsps)
        x,r=solve_stage(ports,d,cap,nsps,seed,nsteps,frozen)
        obs=independent(ports,d,cap,nsps,x,frozen,ring)
        emit("same_frozen_level",physical=d,space=nsps,frozen_sha=freezehash,retained=cap,
             solver=r,independent=obs)
        last=nsps
    emit("scope",status="physical finite experiment; retained cap uses original R249/R262 and a separate numerical height bound; exact W585-to-inlet C2 still open; no whole continuous metric certificate")
if __name__=="__main__":main()
