"""Measure and physically repair the fixed fda radial means on the actual compact R327 exterior."""
import argparse
import copy
import hashlib
import importlib.util
import inspect
import json
import os
from pathlib import Path
from types import SimpleNamespace as NS

for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
from scipy.linalg import solve

ROOT=Path(__file__).resolve().parent
IDS=("acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd",
     "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65",
     "fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7",
     "34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859",
     "aee81199e32c4442791e49fbbb3d5e8c45e53207b92d700b00973a5d8bf61e7b")
SITES=(.72,.75,.8,.82,.85,.8802765072765073,.9,.92,.95,.97,.9821476091476091,.99,.999,.9999,1.)


def load(k):
    sp=importlib.util.spec_from_file_location(k,ROOT/(k+".py"));r=importlib.util.module_from_spec(sp);sp.loader.exec_module(r);return r


def digest(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()


def emit(name,**kw):
    print(json.dumps(dict(stage=name,**kw),allow_nan=False,default=lambda x:x.item()),flush=True)


def original_prefix(o):
    replay=load("3f95_strong_99958_replay")
    if digest(replay.__file__)!="2845eb321e8770571a1a11c067fe8d12e83ffa60fa0ca2b30875b3b4ef852e9f":
        raise ValueError("The original physical source chain changed")
    code=inspect.getsource(replay.main)
    def cut(mark):
        if code.count(mark)!=1:raise ValueError(("Changed reconstruction boundary",mark))
        return code.index(mark)
    code=code[:cut('    if "overlay" not in actual:')]
    unrelated='    if not (work/"intrinsic-curvature.json").exists():'
    ix=cut(unrelated)
    end=code.index("\n",ix)
    code=code[:ix]+'    check_prefix(prefix)'+code[end:]
    code+="    return prefix+[actual['core']]\n"
    def check_prefix(pp):
        have=tuple(map(digest,pp))
        emit("early-actual-frozen-data-identity",sha256=have,registered=have==IDS[:4])
        if have!=IDS[:4]:raise ValueError("This backend did not regenerate the registered complete fda/seed input")
    env=dict(replay.__dict__,check_prefix=check_prefix)
    exec(compile(code,replay.__file__,"exec"),env)
    files=env["main"](NS(work=o.work,checkpoint=[],legacy_source=o.legacy_source,new_literal=True))
    return files,o.work/"disk/d3fine.json",o.work/"disk/d3m15.npz"


def dot(v,w):
    return (v*w).sum(axis=-1)


def normalized(V,U,e,g):
    p=dot(V,V)/e[:,None]-1
    f=dot(V,U)/np.sqrt(e*g)[:,None]
    q=dot(U,U)/g[:,None]-1
    return np.stack((p,f,q),axis=-1)


def spectral(Q):
    x,y,z=Q.transpose(2,0,1)
    return abs((x+z)/2)+np.hypot((x-z)/2,y)


def target(oracle,ref,t,L,transition):
    V,A,U,B,D=oracle.jets(ref,t,[(1,0),(2,0),(0,1),(1,1),(2,1)])
    mean=lambda v:v.mean(axis=1)
    E=mean(dot(V,V))+2.**-60;G=mean(dot(U,U))+2.**-60
    Es=2*mean(dot(V,A));Gs=2*mean(dot(U,B));Gss=2*mean(dot(B,B)+dot(U,D))
    width=.0001;w0=2*width/3
    p,h1,h2=transition((1-t-width/3)/w0)
    h,hs,hss=1-p,h1/(L*w0),-h2/(L*w0)**2
    r=.675+L*(1-t);w=.000055*(r/.5)**-17
    he,hg=1+w*w,r*r;hes,hgs=34*w*w/r,-2*r
    e=E*(1-h)+he*h;g=G*(1-h)+hg*h
    es=Es*(1-h)+hes*h+hs*(he-E);gs=Gs*(1-h)+hgs*h+hs*(hg-G)
    gss=Gss*(1-h)+2*h+2*hs*(hgs-Gs)+hss*(hg-G)
    K=-gss/(2*e*g)+gs*gs/(4*e*g*g)+es*gs/(4*e*e*g)
    rad=(e.astype(np.longdouble)-gs.astype(np.longdouble)**2/(4*g.astype(np.longdouble))).astype(float)
    germ=t>=1-width/3
    rad[germ]=w[germ]**2
    K[germ]=-17*w[germ]**2/(r[germ]**2*(1+w[germ]**2)**2)
    return e,g,es,gs,K,rad


def setup(files,grid,physical):
    if tuple(map(digest,files))!=IDS:raise ValueError(("Different original source chain",list(map(digest,files))))
    collar,port,ref_path,seed_path,core=files
    with np.load(core,allow_pickle=False) as data:
        if list(data["region"])!=[0.,.36] or str(data["seedSHA"])!=IDS[3] or str(data["frozenSHA"])!=IDS[2]:
            raise ValueError("Core is not the registered compact zero exterior")
    loc=load("3f95_strong_local_bridge");rp=loc.replay;st=load("3f95_strong_streamed_inlet")
    br,_,ends=st.physical_ports(rp,collar,port,1.55)
    tag=hashlib.sha256(f"{IDS[1]}/{float(1.55).hex()}/{digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    ref=rp.read_state(ref_path,IDS[0],tag);seed=rp.read_state(seed_path,IDS[0],tag)
    u=(np.arange(181)+.5)*(np.pi/3)/181
    ref_eval=rp.Replay(br,ends,u)
    native=load("3f95_r338_closed_meshes");ep=load("3f95_short_exact_port")
    knots=np.array(json.loads(grid.read_text())["rows"])[:,3]
    with np.load(physical,allow_pickle=False) as z:
        fields=tuple(z[k] for k in ("delta","derivative","second"))
    if tuple(hashlib.sha256(x.astype("<f8").tobytes()).hexdigest() for x in (knots,*fields))!=native.ARRAYS:
        raise ValueError("The actual disk polynomial representatives differ")
    exact,_=native.exact_port(ep,knots,fields)
    real=copy.copy(ends)
    real.rc=np.stack([exact[:,c,k//3] for c,k in ends.rm],axis=1)
    angles=np.r_[0.,u,np.pi/3]
    actual=rp.Replay(br,real,angles)
    return NS(rp=rp,real_ends=real,br=br,L=seed[0],ref=ref,seed=seed,reference=ref_eval,actual=actual,angles=angles,
              transition=load("3f95_strong_99958_target_curvature").transition,fixed=load("3f95_strong_material_warp").fixed_metric)


def observed(F,t):
    keys=("e","g","es","gs","K","D","d","ds","bs","bd","mz","height","rho","angle_difference","Q","V","U")
    dest={k:[] for k in keys};err=0.
    for start in range(0,len(t),6):
        s=t[start:start+6]
        e,g,es,gs,K,rad=target(F.reference,F.ref,s,F.L,F.transition)
        supplied=F.fixed(F.reference,F.ref,s)
        err=max(err,float(np.max(abs(supplied-np.stack((e,g),axis=1)))))
        P,V,U,B=F.actual.jets(F.seed,s,[(0,0),(1,0),(0,1),(1,1)])
        # The exact angular registration includes 181 interior nodes. The two
        # added axes enter pointwise scoring only, not the arithmetic mean.
        p,v,u,b=[x[:,1:-1] for x in (P,V,U,B)]
        means=lambda x:x.mean(axis=1)
        theta=means(u[:,:,1]);rawG=means(dot(u,u))
        disc=theta*theta+(g-rawG)
        if np.any(disc<=0) or np.any(theta<=0):raise ArithmeticError("No small positive mean-radius branch")
        d=(g-rawG)/(theta+np.sqrt(disc))
        ds=(gs-2*means(dot(u,b))-2*d*means(b[:,:,1]))/(2*(theta+d))
        vd=v.copy();vd[:,:,0]+=ds[:,None]
        mz=means(v[:,:,2])
        gap=e-means(dot(vd,vd));bd=gap+mz*mz
        bs=np.full_like(mz,np.nan)
        ok=(bd>0)&(mz<0)
        # The right endpoint has negative mean vertical velocity. The small
        # branch is rationalized and is never continued across a sign change.
        bs[ok]=gap[ok]/(mz[ok]-np.sqrt(bd[ok]))
        Q=normalized(V,U,e,g)
        angle_difference=np.max(abs(Q-Q[:,1:-1].mean(axis=1)[:,None,:]),axis=(1,2))
        values=(e,g,es,gs,K,rad,d,ds,bs,bd,mz,means(p[:,:,2]),means(p[:,:,0]),angle_difference,Q,V,U)
        for k,val in zip(keys,values,strict=True):dest[k].append(val)
    if err>2e-13:raise ArithmeticError(("Different canonical target",err))
    return {k:np.concatenate(rows) for k,rows in dest.items()},err


def greville(F,n):
    K=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5]
    free=np.arange(n-1)
    return np.array([K[i+4:i+9].mean() for i in free]),K[free+3]


def suffix(t,good):
    bad=np.flatnonzero(~good)
    i=0 if not len(bad) else int(bad[-1])+1
    return float(t[i]) if i<len(t) else None


def score(F,t,data,C,n):
    change=F.br.radial(t,n,0)@C
    rate=F.br.radial(t,n,1)@C/F.L
    V=data["V"].copy();U=data["U"].copy()
    V[:,:,0]+=rate[:,0,None];V[:,:,2]+=rate[:,1,None];U[:,:,1]+=change[:,0,None]
    S=spectral(normalized(V,U,data["e"],data["g"]))
    i,j=np.unravel_index(np.argmax(S),S.shape)
    return float(S[i,j]),float(t[i]),float(F.angles[j])


def independent_score(F,ts,C,n):
    angles=np.unique(np.r_[0.,np.pi/3,(np.arange(577)+.391)*(2*np.pi/577)])
    rr=F.rp.Replay(F.br,F.real_ends,angles)
    best=[(0.,0.,0.),(0.,0.,0.)]
    for offset in range(0,len(ts),8):
        t=ts[offset:offset+8];e,g=F.fixed(F.reference,F.ref,t).T
        V,U=rr.jets(F.seed,t,[(1,0),(0,1)])
        change=F.br.radial(t,n,0)@C;rate=F.br.radial(t,n,1)@C/F.L
        for j in range(2):
            if j:
                V[:,:,0]+=rate[:,0,None];V[:,:,2]+=rate[:,1,None];U[:,:,1]+=change[:,0,None]
            S=spectral(normalized(V,U,e,g))
            i,k=np.unravel_index(np.argmax(S),S.shape)
            if S[i,k]>best[j][0]:best[j]=(float(S[i,k]),float(t[i]),float(angles[k]))
    return best,len(angles)


def report(F,output,n,panels):
    x,left=greville(F,n);sites=np.array(SITES)
    edges=np.unique(np.r_[.72,1.,sites,x[x>=.72],np.linspace(.72,1.,panels+1),
                           np.linspace(1-.0001,1.,65),np.linspace(0,1,F.ref[1]+1),np.linspace(0,1,F.seed[1]+1)])
    edges=edges[edges>=.72];a,b=edges[:-1],edges[1:]
    # Every emitted Greville value is a real integration boundary. Positive
    # roots or mean branches used below are sampled at endpoints and GL nodes.
    gl,wt=np.polynomial.legendre.leggauss(5)
    quad=(a[:,None]+b[:,None])/2+(b-a)[:,None]*gl/2
    grid=np.unique(np.r_[edges,quad.ravel()]);D,err=observed(F,grid)
    qi=np.searchsorted(grid,quad);ei=np.searchsorted(grid,edges)
    wt=F.L*(b-a)[:,None]*wt/2
    rad=D["D"];ok=rad>0
    alat=np.full(len(grid),np.inf);amer=alat.copy()
    alat[ok]=np.sqrt(rad[ok]/(D["g"][ok]*D["e"][ok]))
    amer[ok]=abs(D["K"][ok])/alat[ok]
    rev=ok&(np.maximum(alat,amer)<9.52)
    br=np.isfinite(D["bs"]);p1=suffix(grid,br);p2=suffix(grid,rev)
    def integrate(y):
        w=np.sum(wt*np.nan_to_num(y,nan=0.)[qi],axis=1)
        return np.r_[np.cumsum(w[::-1])[::-1],0.]
    bfun=-integrate(D["bs"]);rev_z=1.55+integrate(np.sqrt(np.maximum(rad,0.)))
    exact_old_point=float(D["Q"][np.searchsorted(grid,.9821476091476091),0,0])
    if abs(exact_old_point+.00016615988664869796)>1.e-10:raise ArithmeticError(("Exterior parent observer mismatch",exact_old_point))
    rows=[]
    for v in sites:
        i=np.searchsorted(grid,v);j=np.searchsorted(edges,v)
        rows.append(dict(t=v,rotation_discriminant=rad[i],rotation_lat=alat[i] if ok[i] else None,
                         rotation_merid=amer[i] if ok[i] else None,valid_revolution_height=(rev_z[j] if p2 is not None and v>=p2 else None),
                         actual_height=D["height"][i],actual_mean_radial=D["rho"][i],target_radius=np.sqrt(D["g"][i]),
                         actual_peak=float(spectral(D["Q"][i:i+1]).max()),largest_nonaxis_component=D["angle_difference"][i],
                         mean_radius_displacement=D["d"][i],mean_radius_derivative=D["ds"][i],mean_vertical_discriminant=D["bd"][i],
                         negative_branch_correction=(D["bs"][i] if br[i] else None),valid_integrated_vertical=(bfun[j] if p1 is not None and v>=p1 else None)))
    emit("actual-fixed-metric-terminal-shape-diagnostic",nodes=len(grid),target_material_angles=181,score_angles=183,
         historical_point=exact_old_point,frozen_value_agreement=err,rotation_last_bad_then_suffix=p2,mean_last_bad_then_suffix=p1,
         min_revolution_discriminant=float(rad.min()),min_mean_vertical_discriminant=float(D["bd"].min()),rings=rows)
    indexes=np.searchsorted(grid,edges)
    data={k:arr[indexes] for k,arr in D.items()}
    old=score(F,edges,data,np.zeros((n-1,2)),n)
    choices=[]
    for A,width in ((.72,.055),(.82,.04),(.90,.025),(.95,.014)):
        use=np.flatnonzero(left>=A)
        if len(use)<3:continue
        xx=x[use]
        ii=np.searchsorted(grid,xx);jj=np.searchsorted(edges,xx)
        if not np.array_equal(grid[ii],xx):raise ArithmeticError("Missing actual interpolation site")
        w=np.clip((xx-A)/width,0,1);w=w**3*(10+w*(-15+6*w))
        matrix=F.br.radial(xx,n,0)[:,use]
        for kind in ("mean-radial","mean-radial-vertical","circle"):
            if kind=="circle" and (p2 is None or A<p2):continue
            if kind=="mean-radial-vertical" and (p1 is None or A<p1):continue
            if kind=="circle":
                # This is a mean-position direction toward the actual reference
                # meridian. All true existing nonaxis Fourier coefficients remain.
                y=np.stack((np.sqrt(D["g"][ii])-D["rho"][ii],rev_z[jj]-D["height"][ii]),axis=1)
            else:y=np.stack((D["d"][ii],bfun[jj] if kind=="mean-radial-vertical" else np.zeros(len(ii))),axis=1)
            C=np.zeros((n-1,2));C[use]=solve(matrix,w[:,None]*y,assume_a="gen")
            if not np.isfinite(C).all() or np.max(abs(matrix@C[use]-w[:,None]*y))>3e-13:raise ArithmeticError("Bad physical projection")
            for size in (.125,.25,.5,.75,1.,1.25):
                peak,ts,us=score(F,edges,data,size*C,n)
                choices.append((peak,dict(cut=A,width=width,kind=kind,alpha=size,peak=peak,t=ts,u=us),size*C))
    if not choices:raise ValueError("No nonzero finite exterior mean directions")
    peak,par,C=min(choices,key=lambda x:x[0])
    verify=np.unique(np.r_[.72,1.,.9821476091476091,.8802765072765073,.7721683991683992,
                            .72+.28*(np.arange(571)+.417)/571,1-np.linspace(0,.0001,31)])
    (pold,pnew),iu=independent_score(F,verify,C,n)
    if np.any(C[left<par["cut"]]) or not np.any(C):raise ValueError("Protected prefix or physical correction differs")
    output.mkdir(parents=True,exist_ok=True);path=output/"physical-mean-tail-direction.npz"
    with path.open("xb") as f:np.savez_compressed(f,C=C,n=n,L=F.L,source=digest(__file__),frozen=IDS[2],physical_seed=IDS[3],active=[0.,1.])
    emit("actual-clamped-two-coordinate-tail-position",frozen=IDS[2],seed=IDS[3],direction=digest(path),
         data_sha256=hashlib.sha256(C.astype("<f8").tobytes()).hexdigest(),candidate=par,old=old,
         independent_parent=pold,independent_field=pnew,independent_radial=len(verify),independent_angles=iu,
         numerical_tail_descent=(peak<old[0] and pnew[0]<pold[0]),physical_groups="axisymmetric radial and vertical only",
         scope="actual exterior finite physical position, protected earlier support; no full geometry or all-angle interval inference")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work",type=Path);parser.add_argument("--legacy-source",type=Path,required=True)
    parser.add_argument("--panels",type=int,default=240);parser.add_argument("--spans",type=int,default=192)
    opt=parser.parse_args();files,grid,coefs=original_prefix(opt)
    if tuple(map(digest,files))!=IDS:raise ValueError(("Registered compact exterior source mismatch",list(map(digest,files))))
    emit("real-registered-pre-d1-exterior-inputs",sha256=IDS,physical_kernel="h24 past .72, core and original compact W zero, chart identity")
    report(setup(files,grid,coefs),opt.work/"terminal-target",opt.spans,opt.panels)
