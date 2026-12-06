"""Attach the actual rotational inner quarter and innermost reflected collar
to the retained four upper pieces. Only the new cross-pairs are evaluated.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as base
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):return None
def get_artifact(c,out):
    api="https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/"+str(c["parent_artifact"])+"/zip"
    token=os.environ["GH_TOKEN"]
    request=urllib.request.Request(api,headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
    op=urllib.request.build_opener(NoRedirect)
    for attempt in range(7):
        try:
            try:
                resp=op.open(request,timeout=90);raw=resp.read()
            except urllib.error.HTTPError as e:
                if e.code not in (301,302,303,307,308):raise
                location=e.headers["Location"]
                if not location.startswith("https://"):raise ValueError("Non-HTTPS artifact redirect")
                with urllib.request.urlopen(urllib.request.Request(location),timeout=120) as f:raw=f.read()
            digest=hashlib.sha256(raw).hexdigest()
            if digest!=c["parent_archive_sha256"]:raise ValueError("Parent artifact digest mismatch "+digest)
            z=zipfile.ZipFile(io.BytesIO(raw))
            selected={}
            for key,wanted in c["parent_members"].items():
                names=[n for n in z.namelist() if n.rsplit("/",1)[-1]==key]
                if len(names)!=1:raise ValueError("Ambiguous parent member "+key)
                data=z.read(names[0])
                if hashlib.sha256(data).hexdigest()!=wanted:raise ValueError("Parent member mismatch "+key)
                selected[key]=data
            print("RESTORED_ORIGINAL_PARENT",c["parent_artifact"],len(raw),digest,flush=True)
            return selected
        except (urllib.error.URLError,TimeoutError) as e:
            if attempt==6:raise
            print("ARTIFACT_RETRY",attempt+1,type(e).__name__,flush=True);time.sleep(min(60,5*2**attempt))

def locate(c,rho):
    end=np.pi*c["roll"]/2+c["ramp"];lo=0.;hi=end
    for _ in range(55):
        s=(lo+hi)/2;w,d,a,k,kp=base.quarter(np.array([s]),c["roll"],c["ramp"])
        value=c["hole"]-w[0]-c["offset_radius"]*np.sin(a[0])
        if value>rho:lo=s
        else:hi=s
    return (lo+hi)/2
def make_neck(c,n,nu,shift):
    end=np.pi*c["roll"]/2+c["ramp"];cut=locate(c,c["inner_core_cover"])
    low=np.unique(np.r_[np.linspace(0,end,n+1),np.linspace(0,c["ramp"],13),end-np.linspace(0,c["ramp"],13)])
    high=np.unique(np.r_[np.linspace(cut,end,n//2+1),end-np.linspace(0,c["ramp"],13)])
    high=high[high>=cut]
    angle=2*np.pi*(np.arange(nu)+shift)/nu;co,si=np.cos(angle)[None,:],np.sin(angle)[None,:]
    parts=[];tabs={j:[] for j in (-1,0,1)};meridians=[];parameters=[];patch=[]
    for ind,s in enumerate((low,high)):
        w,d,gamma,k,kp=base.quarter(s,c["roll"],c["ramp"])
        rho=c["hole"]-w;z=d if ind==0 else 2*c["g"]-d;vert=1 if ind==0 else -1
        sn,cs=np.sin(gamma),np.cos(gamma);sn2,cs2=sn[:,None],cs[:,None];rr=rho[:,None];kk=k[:,None]
        broad=lambda x:np.broadcast_to(x,(len(s),nu))
        stack=lambda x,y,z:np.stack((broad(x),broad(y),broad(z)),axis=-1)
        J=np.array([stack(rr*co,rr*si,z[:,None]),stack(-cs2*co,-cs2*si,vert*sn2),
            stack(-rr*si,rr*co,np.zeros_like(rr)),stack(kk*sn2*co,kk*sn2*si,vert*kk*cs2),
            stack(cs2*si,-cs2*co,np.zeros_like(rr)),stack(-rr*co,-rr*si,np.zeros_like(rr))]).reshape(6,-1,3)
        N,G,K,area=base.geometry(J,-1 if ind==0 else 1)
        prescribed=stack(sn2*co,sn2*si,vert*cs2).reshape(-1,3)
        if np.max(np.linalg.norm(N-prescribed,axis=1))>2e-11:raise AssertionError("True inner-quarter normal disagrees")
        target=np.stack((-sn/rho,k),axis=1);target=np.broadcast_to(target[:,None,:],(len(s),nu,2)).reshape(-1,2)
        if np.max(abs(np.sort(K,axis=1)-np.sort(target,axis=1)))>2e-10:raise AssertionError("True quarter curvature disagreement")
        parts.append(dict(j=J,N=N,G=G,k=K,area=area));parameters.append(np.array(np.meshgrid(s,angle,indexing="ij")).reshape(2,-1).T)
        patch.extend([ind]*(len(s)*nu))
        meridians.append(np.column_stack((rho,z,sn,vert*cs,s)))
        for j in (-1,0,1):
            radial=rho+j*c["target_reach"]*sn;height=z+j*c["target_reach"]*vert*cs
            if np.min(radial)<=0:raise AssertionError("Signed radial meridian crossed axis")
            tabs[j].append(np.column_stack((radial,radial,height)))
    out={key:np.concatenate([p[key] for p in parts],axis=1 if key=="j" else 0) for key in ("j","N","G","k","area")}
    out["parameters"]=np.concatenate(parameters);out["patch_id"]=np.array(patch);out["true_meridians"]=np.concatenate(meridians)
    out["tables"]={j:np.concatenate(rows) for j,rows in tabs.items()};out["cut_arclength"]=cut
    return out
def new_pairs(z,c,neck,out,tag,hard_nr,hard_nu):
    X=np.r_[z["radial_floor_j"][0],z["complete_sides_j"][0]]
    N=np.r_[z["radial_floor_N"],z["complete_sides_N"]]
    old={j:X+j*c["target_reach"]*N for j in (-1,0,1)};r=c["target_reach"];tabs=neck["tables"]
    mer=neck["true_meridians"];nx=np.column_stack((mer[:,0],np.zeros(len(mer)),mer[:,1]));nn=np.column_stack((mer[:,2],np.zeros(len(mer)),mer[:,3]))
    ns={j:nx+j*r*nn for j in (-1,0,1)}
    hx,hn=base.hard(c,hard_nr,hard_nu);hard={j:hx+j*r*hn for j in (-1,0,1)}
    orders=((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2));records=[];arrays={}
    for a,b,k in orders:
        delta=base.near_static(old[a],tabs[b])-k*r
        new_static=base.near_static(ns[a],z["true_lower_meridians_"+str(b)])-k*r
        new_hard=base.near_static(hard[a],tabs[b])-k*r
        selfgap=base.near_static(ns[a],tabs[b])-k*r
        vals=[delta,new_static,new_hard,selfgap]
        if not all(np.all(np.isfinite(v)) for v in vals):raise ArithmeticError("Nonfinite true new cross test")
        names=["retained_four_vs_new_neck","new_neck_vs_original_static","hard_vs_new_neck","entire_new_neck_self"]
        row=dict(order=[a,b,k])
        for name,v in zip(names,vals):
            row[name]=dict(minimum=float(np.min(v)),index=int(np.argmin(v)))
            arrays[name+"_"+str(a)+"_"+str(b)]=v
        records.append(row)
    az=np.clip(ns[1][:,2],-2*c["g"]-c["cylinder"]+r,c["height"]-r)
    axis=np.sqrt(ns[1][:,0]**2+(ns[1][:,2]-az)**2)-2*r
    cone=ns[-1][:,0]+c["hole"]*(ns[-1][:,2]+r)/c["height"]-c["hole"]
    arrays["positive_neck_vs_entire_axis"]=axis;arrays["negative_neck_centers_cone_excess"]=cone
    np.savez_compressed(out/(tag+"-only-new-ordered-pairs.npz"),**arrays)
    return dict(ordered_pairs=records,axis_minimum=float(np.min(axis)),inside_ball_center_cone_excess=float(np.max(cone)),
       original_four_points=len(X),new_full_neck_points=len(neck["N"]),new_meridian_nodes=len(mer),
       hard_new_points=len(hx),curvature_low=float(np.min(neck["k"])),curvature_high=float(np.max(neck["k"])),
       cut_arclength=neck["cut_arclength"],
       whole_azimuth="All meridian radii of signed centers are positive. The exact azimuth minimum is the aligned radial distance; no finite angle search enters these pair minima.")
def save_neck(out,tag,c,neck):
    data={k:v for k,v in neck.items() if k!="tables"}
    for j,v in neck["tables"].items():data["signed_meridian_"+str(j)]=v
    data["source_config_json"]=json.dumps(c)
    np.savez_compressed(out/(tag+"-actual-new-neck-six-jets.npz"),**data)
def main(cfg,out):
    start=time.monotonic();out=Path(out);out.mkdir(parents=True,exist_ok=True);data=get_artifact(cfg,out);rows=[]
    for key,n,nu,shift,hr,hu,tag in (
       ("complete-four-patch-physical-field.npz",256,193,.319,48,197,"first"),
       ("independent-complete-four-patch-physical-field.npz",768,385,.413,96,521,"independent")):
        z=np.load(io.BytesIO(data[key]),allow_pickle=False);c=json.loads(str(z["source_config_json"]))
        if c["source_git_blob"]!=cfg["parent_physical_source"]:raise AssertionError("Unexpected retained physical parent")
        c["inner_core_cover"]=cfg["inner_core_cover"]
        neck=make_neck(c,n,nu,shift);save_neck(out,tag,c,neck)
        report=new_pairs(z,c,neck,out,tag,hr,hu);rows.append(report)
        (out/(tag+"-new-pair-report.json")).write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        print("ACTUAL_ADDED_ROTATIONAL_NECK",tag,json.dumps(report,allow_nan=False),flush=True)
    result=dict(scientific_seconds=time.monotonic()-start,parameters=cfg,first=rows[0],independent=rows[1],
       scope="The genuine lower inner quarter and the innermost reflected arclength collar are now explicit and tested against retained four upper patches, the upper disk and the original static body. Only new pairs were evaluated. Finite tests, C1 fan seams and no common-g claim.")
    (out/"actual-new-neck-completion.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    result["files"]=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.iterdir()) if p.is_file()]
    print("ACTUAL_RETAINED_CORE_WITH_ITS_TRUE_NECK",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",required=True);ap.add_argument("--out",required=True);a=ap.parse_args()
    main(json.loads(Path(a.config).read_text()),a.out)
