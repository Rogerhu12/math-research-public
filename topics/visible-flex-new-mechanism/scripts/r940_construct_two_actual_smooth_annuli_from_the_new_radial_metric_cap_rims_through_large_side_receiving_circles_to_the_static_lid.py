"""Actual C2 Hermite annuli through side receiving circles for new radial metric caps.

Every free sample is a position and its analytic two derivatives in each
parameter, matched to the true retained cap rim and to the true planar lid rim.
This is a changed initial surface search, not a common-metric continuation.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,ConvexHull,distance
from scipy.optimize import minimize
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as base

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):return None

def restore(spec,destination):
    api="https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/"+str(spec["id"])+"/zip"
    request=urllib.request.Request(api,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],
        "Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
    opener=urllib.request.build_opener(NoRedirect)
    for attempt in range(7):
        try:
            try:
                with opener.open(request,timeout=90) as response:raw=response.read()
            except urllib.error.HTTPError as e:
                if e.code not in (301,302,303,307,308):raise
                url=e.headers["Location"]
                if not url.startswith("https://"):raise ValueError("non-HTTPS artifact redirect")
                with urllib.request.urlopen(urllib.request.Request(url),timeout=120) as response:raw=response.read()
            digest=hashlib.sha256(raw).hexdigest()
            if digest!=spec["sha256"]:raise ArithmeticError(("wrong immutable archive",spec["id"],digest))
            archive=zipfile.ZipFile(io.BytesIO(raw));destination.mkdir(parents=True,exist_ok=True);receipt=[]
            for member in spec["members"]:
                names=[name for name in archive.namelist() if name.rsplit("/",1)[-1]==member]
                if len(names)!=1:raise ArithmeticError(("ambiguous retained member",member,names))
                data=archive.read(names[0]);(destination/member).write_bytes(data)
                receipt.append(dict(name=member,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
            print("RESTORED_EXACT_FIELDS",json.dumps(dict(id=spec["id"],zip_sha256=digest,members=receipt)),flush=True)
            return receipt
        except (urllib.error.URLError,TimeoutError) as e:
            if attempt==6:raise
            print("RESTORE_RETRY",attempt+1,type(e).__name__,flush=True);time.sleep(min(60,5*2**attempt))


def write(path,x):path.write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
def norm(x):return np.linalg.norm(x,axis=-1)
def crossmatrix(v):
    a=np.zeros(v.shape[:-1]+(3,3))
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):a[...,i,j]=-v[...,k];a[...,j,i]=v[...,k]
    return a
def load_upper(data,ids,spec):
    l,H=spec["scale"],spec["height"];T=np.array([1.,1.,-1.])
    E=data["frame"][ids];P=float(data["P"]);p=float(data["Ps"]);c=float(data["c"]);w=float(data["w"]);C=float(data["C"])
    u=data["u"][ids];co,si=np.cos(2*u),np.sin(2*u)
    n=C*w**3-w*c*co;m=c*si;k=C*w+c/w*co
    om=np.c_[P*k,-P*m,np.full(len(u),p)]
    om1=np.c_[-2*P*c/w*si,-2*P*c*co,np.zeros(len(u))]
    W,W1=crossmatrix(om),crossmatrix(om1)
    E1=E@W;E2=E@(W@W+W1)
    N=E[:,:,2];Nu=data["Nu"][ids];Nuu=data["Nuu"][ids]
    n1=2*w*c*si;n2=4*w*c*co
    pos=data["six"][[0,2,5]][:,ids]*l*T
    pos[0,:,2]+=H
    first=np.array([E[:,:,0],E1[:,:,0],E2[:,:,0]])*T
    second=np.array([n[:,None]*N,n1[:,None]*N+n[:,None]*Nu,
        n2[:,None]*N+2*n1[:,None]*Nu+n[:,None]*Nuu])*T/l
    return u,pos,first,second,-N*T
HCO=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],
             [0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],
             [0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])
def basis(v):
    return [np.array([np.polynomial.polynomial.polyval(v,np.polynomial.polynomial.polyder(row,k)) for row in HCO]).T for k in range(3)]
def hermite(A,B,v):
    endpoints=np.concatenate([A,B],axis=0)
    H=basis(v)
    raw=[np.einsum("vi,iuj->vuj",h,endpoints[:,j]) for h,j in
         [(H[0],0),(H[1],0),(H[0],1),(H[2],0),(H[1],1),(H[0],2)]]
    return np.array(raw).reshape(6,-1,3)
def surface(params,upper,spec,eps,v):
    ht,hm,hb,k,phi,beta,et,eb=params
    u,pos,fs,fss,N=upper
    top=np.array([pos,ht*fs,ht*ht*fss+et*fs])
    a=spec["circle_radius"];ga=spec["gamma"];el=spec["elevation"]*np.pi/180
    e=np.array([0.,np.cos(el),np.sin(el)]);f=np.array([-1.,0.,0.]);g=np.cross(e,f)
    center=spec["plane"]*e+spec["lateral"]*f+spec["vertical"]*g
    z=eps*u+phi;U=np.cos(z)[:,None]*f+np.sin(z)[:,None]*g
    V=-np.sin(z)[:,None]*f+np.cos(z)[:,None]*g
    Ud=eps*V;Udd=-U
    NN=np.cos(ga)*U+np.sin(ga)*e
    mid=np.array([
        np.array([center+a*U,a*Ud,a*Udd]),
        eps*hm*np.array([np.sin(ga)*U-np.cos(ga)*e,np.sin(ga)*Ud,np.sin(ga)*Udd]),
        hm*hm*k*np.array([NN,np.cos(ga)*Ud,np.cos(ga)*Udd])])
    q=u+beta;er=np.c_[np.cos(q),np.sin(q),np.zeros(len(q))]
    eu=np.c_[-np.sin(q),np.cos(q),np.zeros(len(q))]
    low=np.array([spec["hole"]*np.array([er,eu,-er]),hb*np.array([er,eu,-er]),eb*np.array([er,eu,-er])])
    j=np.concatenate([hermite(top,mid,v),hermite(mid,low,v)],axis=1)
    N,G,K,area=base.geometry(j,1)
    return dict(j=j,N=N,G=G,K=K,area=area),dict(top=top,mid=mid,lower=low)
def lid(spec,nu=96,nv=41):
    rs,tau,side=1.002,.0003,.001
    end=np.pi*rs/2+tau
    s=np.unique(np.r_[np.linspace(0,end,nv),np.linspace(0,tau,5),end-np.linspace(0,tau,5)])
    w,z,a,k,kp=base.quarter(s,rs,tau);g=float(w[-1])
    u=2*np.pi*(np.arange(nu)+.177)/nu;er=np.c_[np.cos(u),np.sin(u),np.zeros(nu)];eu=np.c_[-np.sin(u),np.cos(u),np.zeros(nu)]
    c=spec["eccentricity"];sm=.0001;ell=spec["hole"]+.004
    h=ell+.5*(c*np.sin(u)+np.sqrt(c*c*np.sin(u)**2+sm*sm))
    hp=.5*c*np.cos(u)+.5*c*c*np.sin(u)*np.cos(u)/np.sqrt(c*c*np.sin(u)**2+sm*sm)
    boundary=h[:,None]*er+hp[:,None]*eu
    W=np.r_[w,np.full(3,g),w[::-1]]
    Z=np.r_[-z,-g-np.linspace(0,side,3),-2*g-side+z[::-1]]
    A=np.r_[a,np.full(3,np.pi/2),np.pi-a[::-1]]
    X=boundary[None]+W[:,None,None]*er;X[:,:,2]=Z[:,None]
    N=np.sin(A)[:,None,None]*er;N[:,:,2]=np.cos(A)[:,None]
    # Both actual planar faces. The opening circle is represented separately.
    ru=boundary/np.linalg.norm(boundary[:,:2],axis=1)[:,None]
    top=np.array([(1-v)*spec["hole"]*ru+v*boundary for v in np.linspace(0,1,7)])
    bot=np.array([v*boundary for v in np.linspace(0,1,9)]);bot[:,:,2]=-2*g-side
    nt=np.zeros_like(top);nt[:,:,2]=1;nb=np.zeros_like(bot);nb[:,:,2]=-1
    return np.concatenate([X.reshape(-1,3),top.reshape(-1,3),bot.reshape(-1,3)]),np.concatenate([N.reshape(-1,3),nt.reshape(-1,3),nb.reshape(-1,3)])
def hard_disk(data,spec,stride_s=24,stride_u=4):
    end=spec["cut_s"];ids=np.where(data["s"]<=end+1e-12)[0]
    ids=np.unique(np.r_[ids[::stride_s],ids[-1]])
    js=np.arange(0,len(data["u"]),stride_u)
    X=data["six"][ids,0][:,js].reshape(-1,3)*spec["scale"]*np.array([1,1,-1]);X[:,2]+=spec["height"]
    N=data["frame"][ids][...,2][:,js].reshape(-1,3)*np.array([-1,-1,1])
    return X,N
def assessment(surf,hard,full=False):
    X=surf["j"][0];N=surf["N"];K=surf["K"];area=surf["area"]
    if not np.all(np.isfinite(K)) or not np.all(area>1e-10):return dict(objective=1e8,finite=False)
    P=np.concatenate([X,hard[0]]);Q=np.concatenate([N,hard[1]])
    tree=cKDTree(P);ordinary=[float(tree.query(P+sg*Q)[0].min()-1) for sg in (-1,1)]
    opposite=float(cKDTree(P-Q).query(P+Q)[0].min()-2)
    C=P-Q
    try:hc=C[ConvexHull(C).vertices];D=float(distance.pdist(hc).max()+2)
    except Exception:D=1e6
    kap=float(abs(K).max());penetration=max(0.,-min(ordinary+[opposite]))
    objective=max(kap-1,0.)+6*penetration+3*max(D-10,0.)
    rec=dict(objective=objective,finite=True,curvature=kap,curvature_witness=int(np.argmax(abs(K))//2),
        minimum_area=float(area.min()),ordinary=ordinary,opposite=opposite,inside_ball_diameter=D,
        free_points=len(X),hard_points=len(hard[0]),passed_finite=kap<=1 and penetration<2e-8 and D<=10)
    if full:
        Kmax=np.max(abs(K),axis=1);i=int(Kmax.argmax());rec.update(curvature_position=X[i].tolist(),curvature_normal=N[i].tolist())
    return rec
def main(config,out):
    start=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    write(out/"restore-receipt.json",restore(cfg["parent"],out/"retained"))
    with np.load(out/"retained"/"d025-c040-disk-and-jets.npz") as f:whole=dict(f)
    bounds=[(.25,15.),(.25,15.),(.25,12.),(-.85,.85),(-2*np.pi,2*np.pi),(-np.pi,np.pi),(-18,18),(-18,18)]
    allrows=[]
    for spec in cfg["inputs"]:
        dest=out/spec["code"];dest.mkdir(exist_ok=True)
        with np.load(out/"retained"/spec["member"]) as f:raw=dict(f)
        work=load_upper(raw,np.arange(0,len(raw["u"]),4),spec)
        v=np.linspace(0,1,21)
        a=hard_disk(whole,spec);b=lid(spec,72,29);hard=(np.concatenate([a[0],b[0]]),np.concatenate([a[1],b[1]]))
        np.savez_compressed(dest/"actual-hard-fields.npz",X=hard[0],N=hard[1])
        seeds=[]
        for eps in (-1,1):
            for phi in (0.,np.pi/2,np.pi,-np.pi/2):
                for ht,hm,hb in ((2.,4.,2.),(4.,7.,3.)):
                    z=np.array([ht,hm,hb,.15,phi,0.,0.,0.])
                    surf,_=surface(z,work,spec,eps,v);res=assessment(surf,hard)
                    seeds.append((res["objective"],eps,z,res))
        seeds.sort(key=lambda x:x[0]);hist=[]
        write(dest/"new-input-seeds.json",[dict(objective=t,orientation=e,parameters=z.tolist(),diagnostic=r) for t,e,z,r in seeds])
        for choice,(val,eps,z,rr) in enumerate(seeds[:3]):
            best=[val,z.copy(),rr];calls=0
            def fun(x):
                nonlocal calls
                calls+=1
                surf,_=surface(x,work,spec,eps,v);rec=assessment(surf,hard)
                if rec["objective"]<best[0]:
                    best[:]=[rec["objective"],x.copy(),rec]
                    hist.append(dict(seed=choice,evaluations=calls,orientation=eps,parameters=x.tolist(),**rec))
                    print("ACTUAL_SIDE_ANNULUS_ACCEPT",json.dumps(hist[-1],allow_nan=False),flush=True)
                return rec["objective"]
            sol=minimize(fun,z,method="Nelder-Mead",bounds=bounds,
                         options={"maxfev":cfg["maximum_evaluations"],"xatol":2e-5,"fatol":1e-6,"adaptive":True})
            zz=best[1];surf,ends=surface(zz,work,spec,eps,v)
            np.savez_compressed(dest/f"accepted-{choice}-working-field.npz",parameters=zz,orientation=eps,
                u=work[0],v=v,**surf,**ends)
            held=load_upper(raw,np.arange(1,len(raw["u"]),2),spec);vh=np.unique(np.r_[0.,1.,(np.arange(53)+.371)/53])
            ah=hard_disk(whole,spec,13,2);bh=lid(spec,149,61)
            hardh=(np.concatenate([ah[0],bh[0]]),np.concatenate([ah[1],bh[1]]))
            sf,ed=surface(zz,held,spec,eps,vh);r=assessment(sf,hardh,True)
            np.savez_compressed(dest/f"accepted-{choice}-independent-field.npz",parameters=zz,orientation=eps,
                u=held[0],v=vh,**sf,**ed)
            # Endpoint trace checks use only the actual curve and physical analytic derivatives.
            nu=len(work[0]);ne=len(v)*nu;j=surf["j"]
            seams=[np.max(abs(j[[0,2,5],:nu]-ends["top"][0])),
                   np.max(abs(j[[0,2,5],ne-nu:ne]-ends["mid"][0])),
                   np.max(abs(j[[0,2,5],ne:ne+nu]-ends["mid"][0])),
                   np.max(abs(j[[0,2,5],-nu:]-ends["lower"][0]))]
            row=dict(code=spec["code"],seed=choice,orientation=eps,parameters=zz.tolist(),evaluations=calls,
                work=best[2],independent=r,position_and_angular_two_jet_seam=max(float(x) for x in seams))
            allrows.append(row);print("ACTUAL_SIDE_ANNULUS_RESULT",json.dumps(row,allow_nan=False),flush=True)
        write(dest/"accepted-physical-history.json",hist)
    result=dict(results=allrows,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="New complete two-piece physical connecting annuli with genuine cap and planar-lid traces. Finite physical tests only; no shared metric, continuous reach or complete initial diameter certificate.")
    write(out/"summary.json",result);print("SIDE_ANNULUS_FULL_RESULT",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args();main(a.config,a.out)
