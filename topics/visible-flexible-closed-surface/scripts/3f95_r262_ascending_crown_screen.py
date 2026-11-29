"""True R358 upward bridge screen to the certified full R351 toroidal crown."""
import argparse
import gc
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np

HERE=Path(__file__).resolve().parent
def module(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    md=importlib.util.module_from_spec(sp);sp.loader.exec_module(md);return md
inc=module("3f95_short_arc_incoming_cut")
crown=module("3f95_r262_toroidal_crown_port")
design=inc.design
KEY=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
MID=(np.arange(181)+.5)*np.pi/(3*181)
EXPECTED="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90"

def emit(tag,**q):
    print(json.dumps(dict(stage=tag,**q),allow_nan=False,separators=(",",":")),flush=True)

def digest(x):
    return hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()

def smooth(t):
    x=np.clip(t,0.,1.)
    return x**3*(10+x*(-15+x*6))

def grid(nr,nu,full):
    t=np.unique(np.r_[0.,1.,.00004,.00010,.00016,.99984,.99990,.99996,(np.arange(nr)+(.347 if full else .621))/nr])
    period=2*np.pi if full else np.pi/3
    u=np.unique(np.r_[0.,period,(np.arange(nu)+(.271 if full else .639))*period/nu,
                     np.linspace(.885,.951,19 if full else 7)])
    return t,u

def left(ports,u):
    return np.concatenate([ports.left(u[i:i+64]) for i in range(0,len(u),64)],axis=2)

def physical(prec,right,t,u,d):
    B,H,s,L,lam=d
    endpoint=crown.physical_jets(s,u,B,H) if right is None else right
    powers=L**np.arange(3)
    vals=[]
    for a,b in KEY:
        weights=design.base.upper.polynomials(t,a)*np.r_[powers,powers]/L**a
        v=np.einsum("tr,ruc->tuc",weights,np.concatenate([prec[:,b],endpoint[:,b]]),optimize=True)
        # A closed two-jet correction changes only the decay of the true noncircular left shape.
        # Its reference rotation is the average matching physical radius/height, held globally.
        vals.append(v)
    if lam:
        # mean radial/vertical modes are supplied by the object, never by a partial angular grid.
        ca,cz=d.mean
        if ca is None:raise ValueError("The actual incoming rotation reference is required")
        xy=np.zeros((3,len(u),3))
        xy[0,:,0]=ca;xy[0,:,2]=cz;xy[1,:,1]=ca;xy[2,:,0]=-ca
        corr=prec[0]-xy
        b0=64*t**3*(1-t)**3
        b1=192*t**2*(1-t)**2*(1-2*t)/L
        b2=384*t*(1-t)*(1-5*t+5*t*t)/L**2
        for v,(a,b) in zip(vals,KEY):
            v+=lam*(b0,b1,b2)[a][:,None,None]*corr[b]
    return vals

class Design(tuple):
    def __new__(cls,values,mean):
        out=super().__new__(cls,values)
        out.mean=mean
        return out

def metric(ports,t,ref,d):
    B,H,cut,L,_=d
    V,U=ref[1:3]
    g=np.stack([np.mean(np.sum(q*q,axis=-1),axis=1) for q in (V,U)],axis=-1)
    # The exact donor and receiving metric germs are fixed before any further shape solve.
    s=L*t
    f0,p0,mu2=ports.raw.f,ports.raw.p,ports.raw.mu2
    mu=np.sqrt(mu2)
    f=f0*np.cosh(mu*s)+p0*np.sinh(mu*s)/mu
    near=np.stack((np.ones_like(f),f*f),axis=-1)
    rr=1-(cut+L*(t-1))
    xx=rr*(1-rr);w=B-.45
    rad=.45+w*rr**3*(10-15*rr+6*rr**2)
    far=np.stack(((30*w*xx*xx)**2+((1-2*rr)*(1+2*xx))**2,rad**2),axis=-1)
    offset=0.0002
    hl=1-smooth((s-offset/3)/(2*offset/3));hr=1-smooth(((1-t)*L-offset/3)/(2*offset/3))
    return g*(1-hl-hr)[:,None]+hl[:,None]*near+hr[:,None]*far

def observe(jets,g):
    P,V,U,A,M,D=jets
    dot=lambda a,b:np.einsum("...i,...i->...",a,b)
    e,f,gg=dot(V,V),dot(V,U),dot(U,U)
    ge,gu=g.T
    re=e/ge[:,None]-1;rg=gg/gu[:,None]-1;rf=f/np.sqrt(ge*gu)[:,None]
    op=abs(re+rg)/2+np.hypot((re-rg)/2,rf)
    cross=np.cross(U,V);area=np.linalg.norm(cross,axis=-1)
    if area.min()<=1e-10:raise ArithmeticError("Degenerate physical bridge")
    n=cross/area[...,None];l,m,z=[dot(n,q) for q in (A,M,D)]
    tr=(gg*l-2*f*m+e*z)/area**2
    K=abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-(l*z-m*m)/area**2))
    rho=np.linalg.norm(P[:,:,:2],axis=2);zz=P[:,:,2]
    W=(1-.6/rho)*(P[:,:,0]*n[:,:,0]+P[:,:,1]*n[:,:,1])+design.r347_axial(zz)*n[:,:,2]
    near=zz<=.348
    a=dict(gram=float(op.max()),K=float(K.max()),support=float(W.min()),rho=float(rho.min()),
           z=float(zz.min()),area=float(area.min()),norm=float(np.linalg.norm(P,axis=2).max()),
           mixed=float(np.hypot(rho+2.194,abs(zz)+.233).max()),low=float(rho[near].max()) if near.any() else 0.,
           gram_index=list(map(int,np.unravel_index(np.argmax(op),op.shape))),
           K_index=list(map(int,np.unravel_index(np.argmax(K),K.shape))))
    a["violation"]=max(0.,.115*a["K"]-1,1-a["support"]/.115,.415/a["rho"]-1,
               a["norm"]/1.8795-1,a["mixed"]/3.759-1,a["low"]/.65-1,-a["z"],.015-a["area"])
    return a

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","data","out"):ap.add_argument("--"+k,type=Path,required=True)
    o=ap.parse_args()
    fam=inc.IncomingCuts(o.manifest,o.data)
    if fam.original.payload_sha!=EXPECTED:raise ValueError("Only the actual R358 donor is supported")
    o.out.mkdir(parents=True,exist_ok=False)
    coarse=grid(27,35,False); fine=grid(143,631,True)
    archives=[];filters=[]
    for s0 in (.65,.7292,.85,1.0,fam.end):
        ports=fam.at(s0,0)
        lmid=left(ports,MID); mean=(float(lmid[0,0,:,0].mean()),float(lmid[0,0,:,2].mean()))
        t,u=coarse;lco=left(ports,u)
        candidates=[]
        for B in (.9,.975,1.05):
            for H in (.90,1.05,1.15,1.25):
                for cut in (0.,.07):
                    r0,z0=crown.coefficients(cut,B,H)
                    gap=z0[0]-mean[1]
                    if gap<.10:continue
                    for factor in (.86,1.,1.16):
                        for lam in (-.14,0.,.14):
                            d=Design((B,H,cut,gap*factor,lam),mean)
                            ref=physical(lmid,None,t,MID,d);g=metric(ports,t,ref,d)
                            obs=observe(physical(lco,None,t,u,d),g)
                            candidates.append(dict(s0=s0,d=list(d),coarse=obs))
        # Retain three globally best metrics and two lowest-curvature viable start shapes per actual cut.
        candidates.sort(key=lambda y:(y["coarse"]["violation"],y["coarse"]["gram"]))
        top=candidates[:3]
        spare=sorted(candidates,key=lambda y:(y["coarse"]["violation"],y["coarse"]["K"],y["coarse"]["gram"]))[:2]
        for row in spare:
            if row not in top:top.append(row)
        t,u=fine;lf=left(ports,u)
        for row in top:
            d=Design(row["d"],mean);ref=physical(lmid,None,t,MID,d);g=metric(ports,t,ref,d)
            jets=physical(lf,None,t,u,d);obs=observe(jets,g)
            end=crown.physical_jets(d[2],u,d[0],d[1])
            seam=max(float(np.linalg.norm(v[i]-table[a,b],axis=1).max())
                     for v,(a,b) in zip(jets,KEY) for i,table in ((0,lf),(-1,end)))
            if seam>1e-10:raise ArithmeticError(("True physical two-jet mismatch",seam,d))
            row.update(fine=obs,exact_seam_numerics=seam,common_metric_sha=digest(g),
                       peak_at=[float(t[obs["gram_index"][0]]),float(u[obs["gram_index"][1]])])
            filters.append(row)
        archives.extend(candidates)
        emit("physical_crown_cut",cut=s0,screened=len(candidates),independent=len(top),
             best=min(top,key=lambda y:(y["fine"]["violation"],y["fine"]["gram"])))
        del ports,lco,lf,lmid,ref,jets;gc.collect()
    final=sorted(filters,key=lambda y:(y["fine"]["violation"],y["fine"]["gram"]))
    record=dict(donor=EXPECTED,source=inc.core.arc.hashfile(Path(__file__)),crown=inc.core.arc.hashfile(Path(crown.__file__)),
                mean_u=181,common_grid=[len(fine[0]),len(fine[1])],total=len(archives),independent=len(final),final=final,
                metric="candidate-specific 181-angle arithmetic mean with exact material target germs at both physical sutures")
    raw=(json.dumps(record,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
    (o.out/"selected-physical-crowns.json").write_bytes(raw)
    emit("actual_ascending_crown_result",total=len(archives),independent=len(final),
         sampled_geometry_feasible=sum(q["fine"]["violation"]==0 for q in final),
         best=final[0],receipt=hashlib.sha256(raw).hexdigest())
if __name__=="__main__":main()
