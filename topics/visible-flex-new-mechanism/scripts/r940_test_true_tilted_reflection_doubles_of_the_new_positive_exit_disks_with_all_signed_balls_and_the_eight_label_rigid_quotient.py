"""Actual tilted reflection doubles of the retained positive radial-metric disks.

This changes both hard components. It has no static planar lid and therefore
does not reuse the forced-hole material route. Each candidate contains a true
disk and its actual mirror, with real normals, radius and material labels.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,ConvexHull,distance
from scipy.optimize import differential_evolution,minimize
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


def write(p,x):p.write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
def norm(x):return np.linalg.norm(x,axis=-1)
def reflect(X,e,h=0.):return X-2*(X@e-h)[:,None]*e
def diameter(C):
    H=C[ConvexHull(C).vertices]
    # The diameter of the finite convex hull is achieved at vertices.
    out=0.
    for i in range(0,len(H),512):
        out=max(out,float(distance.cdist(H[i:i+512],H).max()))
    return out,len(H)
def quotient(P,Q):
    p=P-P.mean(axis=0);q=Q-Q.mean(axis=0)
    C=p.T@q/len(p)
    a=float(np.mean(np.sum(p*p,axis=1)));b=float(np.mean(np.sum(q*q,axis=1)))
    singular=np.linalg.svd(C,compute_uv=False)
    return float(np.sqrt(max(0,a+b-2*singular.sum()))),C,singular
def fields(data,ci,full):
    last=int(data["selected_circles"][ci])
    ids=np.arange(last+1) if full else np.unique(np.r_[np.linspace(0,last,19).astype(int),last])
    js=np.arange(len(data["u"])) if full else np.arange(0,len(data["u"]),4)
    X=data["six"][ids,0][:,js].reshape(-1,3)*np.array([1,1,-1])
    normal=data["frame"][ids][...,2][:,js]
    tangent=data["six"][ids,1][:,js]
    if normal.shape!=tangent.shape:raise ArithmeticError(("material shape",normal.shape,tangent.shape))
    if np.max(np.abs(np.sum(normal*tangent,axis=-1)))>2e-10:raise ArithmeticError("normal must match its own radial tangent")
    N=normal.reshape(-1,3)*np.array([-1,-1,1])
    four=data["six"][last,0,np.arange(4)*len(data["u"])//4]*np.array([1,1,-1])
    return X,N,four,float(data["curvature_bound"][:last+1].max()),float(data["s"][last])
def read(z,field,hvalue=None,save=False):
    beta,az,gap,r=z;X,N,four,B,s=field
    e=np.array([np.sin(beta)*np.cos(az),np.sin(beta)*np.sin(az),np.cos(beta)])
    h=float((X@e).min()-gap) if hvalue is None else hvalue
    lower=reflect(X,e,h);lowN=reflect(N,e)
    centers={sg:X+sg*r*N for sg in (-1,0,1)}
    lows={sg:lower+sg*r*lowN for sg in (-1,0,1)}
    pairs=((-1,0,1),(1,0,1),(-1,1,2))
    cross=[float(cKDTree(lows[t]).query(centers[a])[0].min()-k*r) for a,t,k in pairs]
    P=np.concatenate([X,lower]);Q=np.concatenate([N,lowN])
    D,nvertices=diameter(P-r*Q);D+=2*r
    turn=np.array([[0,1,0],[-1,0,0],[0,0,1]])
    endfour=four[[1,2,3,0]]@turn.T;ende=turn@e
    M0=np.concatenate([four,reflect(four,e,h)]);M1=np.concatenate([endfour,reflect(endfour,ende,h)])
    mr,cov,singular=quotient(M0,M1)
    # These cross checks are strict between distinct hard disks. Same-disk
    # equal-foot sphere contact is not misused as a zero-valued objective.
    score=min(min(cross)/r,10-D/r,(mr-.3*D)/r,1-r*B,float((X@e-h).min())/r)
    rec=dict(score=float(score),cut_s=s,plane_normal=e.tolist(),plane_height=h,radius=float(r),
        tilt=float(beta),azimuth=float(az),minimum_plane_gap=float((X@e-h).min()),
        cross_gaps=cross,inside_ball_diameter=float(D),diameter_over_radius=float(D/r),
        curvature_times_radius=float(r*B),eight_mark_rms_lower=mr,marked_ratio_lower=float(mr/D),
        covariance=cov.tolist(),singular_values=singular.tolist(),upper_points=len(X),hull_vertices=nvertices)
    if save:
        tree=cKDTree(X)
        own=[float(tree.query(X+sg*r*N)[0].min()-r) for sg in (-1,1)]
        opp=float(cKDTree(X-r*N).query(X+r*N)[0].min()-2*r)
        rec.update(upper_ordinary_gaps=own,upper_opposite_gap=opp,
            passed_finite=bool(score>0 and min(own+[opp])>-2e-8))
        return rec,dict(position=P,normal=Q,marked_initial=M0,marked_terminal=M1,
                        plane_normal=e,plane_height=h,radius=r,parameters=np.array(z))
    return rec
def main(config,out):
    start=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    write(out/"restore-receipt.json",restore(cfg["parent"],out/"retained"))
    with np.load(out/"retained"/"d025-c040-disk-and-jets.npz") as f:data=dict(f)
    # The previous run used mixed advanced indices that permuted the normal
    # array relative to material positions. Its scores are withdrawn. Restore
    # the original validated fields, now extract the normal column BEFORE the
    # angular advanced index, and check the already proved horizontal baseline.
    baseline,_=read([np.pi,0,.4,.410],fields(data,3,True),hvalue=-.8214752,save=True)
    write(out/"horizontal-material-pairing-regression.json",baseline)
    assert baseline["inside_ball_diameter"]<4.10,baseline
    assert min(baseline["cross_gaps"])>.018,baseline
    assert min(baseline["upper_ordinary_gaps"]+[baseline["upper_opposite_gap"]])>-1e-7,baseline
    print("TRUE_NORMAL_HORIZONTAL_BASELINE",json.dumps(baseline),flush=True)
    rows=[]
    for ci in (2,3):
        field=fields(data,ci,False);B=field[3];hist=[]
        # Search actual nonhorizontal planes near the previously proved side.
        # The material-paired normal is retained, and the horizontal baseline
        # only checks this corrected indexing; it is not a new disk integration.
        bounds=[(np.pi-.35,np.pi-.0001),(0,np.pi/2),(.005,.80),(.385,min(.413,.9995/B))]
        best=[1e30,None,None]
        def fun(z):
            rec=read(z,field)
            val=-rec["score"]
            if val<best[0]:
                best[:]=[val,np.array(z),rec]
                hist.append(dict(parameters=list(map(float,z)),**rec))
            return val
        seed=np.array([np.pi-.002,np.pi/4,0.,.410])
        ee=np.array([np.sin(seed[0])*np.cos(seed[1]),np.sin(seed[0])*np.sin(seed[1]),np.cos(seed[0])])
        seed[2]=float((field[0]@ee).min()+.8214752)
        fun(seed)
        opt=differential_evolution(fun,bounds,popsize=12,maxiter=110,tol=.0001,seed=906751+ci,workers=1,polish=False,x0=seed)
        fine=minimize(fun,opt.x,method="Nelder-Mead",bounds=bounds,
                      options={"maxfev":1600,"xatol":1e-8,"fatol":1e-9,"adaptive":True})
        z=best[1];coarse=best[2];full=fields(data,ci,True)
        rec,arrays=read(z,full,hvalue=coarse["plane_height"],save=True)
        rec.update(cut_index=ci,working=coarse,physical_evaluations=int(opt.nfev+fine.nfev))
        np.savez_compressed(out/f"actual-tilted-double-cut{ci}.npz",**arrays)
        write(out/f"new-plane-history-cut{ci}.json",hist)
        rows.append(rec);write(out/"summary-so-far.json",rows)
        print("ACTUAL_TILTED_DOUBLE",json.dumps(rec,allow_nan=False),flush=True)
    result=dict(results=rows,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="New actual reflected hard pieces and labelled endpoint poses. Finite tests only. The equatorial connecting band, common metric and unmarked deformation remain separate requirements.")
    write(out/"summary.json",result);print("TILTED_DOUBLE_FULL_RESULT",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True,type=Path);ap.add_argument("--out",required=True,type=Path)
    a=ap.parse_args();main(a.config,a.out)
