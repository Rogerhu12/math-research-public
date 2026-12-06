"""New physical apertures for the two positive radial-metric exits.

The aperture lower bounds are changed deliberately after the original narrow
inner-core throat rejected every tested circular first bend. The disk ODE and
its retained material points are not recomputed.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution,minimize
import new_radial_lid as window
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
def main(config,out):
    start=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    write(out/"restore-receipt.json",restore(cfg["parent"],out/"retained"))
    with np.load(out/"retained"/"d025-c040-disk-and-jets.npz") as f:data=dict(f)
    rows=[]
    for ci in (2,3):
        last=int(data["selected_circles"][ci]);s=float(data["s"][last])
        X=data["six"][:last+1,0].copy();N=data["frame"][:last+1,...,2].copy()
        X[...,2]*=-1;N[...,:2]*=-1
        B=float(data["curvature_bound"][:last+1].max())
        ii=np.unique(np.r_[np.linspace(0,last,21).astype(int),last]);jj=np.arange(0,X.shape[1],6)
        W=X[ii][:,jj].reshape(-1,3);NN=N[ii][:,jj].reshape(-1,3)
        points=X[-1,[0,X.shape[1]//4]];rays=np.arange(len(W)-len(jj),len(W),len(jj)//4)
        fw,fn=X.reshape(-1,3),N.reshape(-1,3);fr=np.arange(len(fw)-X.shape[1],len(fw),X.shape[1]//4)
        for ec in cfg["eccentricities"]:
            window.C=ec
            for a in cfg["new_holes"]:
                def get(x,full=False):
                    l,H=x
                    return window.metrics([l,a,H],fw if full else W,fn if full else NN,points,fr if full else rays,B)
                def fun(x):return -get(x)["gate"]
                sol=differential_evolution(fun,[(B*1.0002,2.75),(3.70,5.60)],seed=ci*317+int(1000*a+10000*ec),
                    popsize=12,maxiter=74,tol=.0001,polish=False,workers=1)
                # This only changes the two actual physical placement parameters.
                local=minimize(fun,sol.x,method="Nelder-Mead",bounds=[(B*1.0002,2.75),(3.70,5.60)],
                               options={"maxiter":450,"xatol":1e-9,"fatol":1e-10})
                x=local.x if local.fun<sol.fun else sol.x
                rec=get(x,True);rec.update(cut_index=ci,cut_s=s,eccentricity=ec,new_hole=a,
                    core_throat_radius=a-window.GSPAN-1.001,working=float(-min(sol.fun,local.fun)),
                    physical_evaluations=int(sol.nfev+local.nfev),curvature_bound_unscaled=B)
                if rec["gate"]>0:
                    rec["cross_phase_short_chords"]=window.checksphere(X[ii],N[ii],a,x[1],x[0],rec["necessary_radius"])
                    XX=fw*x[0];XX[:,2]+=x[1]
                    np.savez_compressed(out/f"actual-cut{ci}-a{a:.3f}-ecc{ec:.3f}.npz",position=XX,normal=fn,
                        raw_s=data["s"][:last+1],raw_u=data["u"],scale=x[0],height=x[1],hole=a,eccentricity=ec)
                rows.append(rec);write(out/"new-aperture-results.json",rows)
                print("NEW_TRUE_APERTURE",json.dumps(rec,allow_nan=False),flush=True)
    result=dict(results=rows,seconds=time.perf_counter()-start,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="New literal lower apertures and new upper scale and height. Finite whole retained hard fields only; no closed bridge, global reach or common-metric completion claimed.")
    write(out/"summary.json",result);print("NEW_APERTURE_FULL_RESULT",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True,type=Path);ap.add_argument("--out",required=True,type=Path)
    a=ap.parse_args();main(a.config,a.out)
