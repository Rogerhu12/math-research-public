"""Twist the actual inward core first, then take its true R-parallel boundary.
The floor image remains radial but its domain and lower edge change. Both fans
use the new incident normals and the actual third edge jet. These new C1 pieces
are not the old physical surface under an ambient twist, and their reach and
a common material metric are not inherited. Arrays are retained in artifacts.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as base
import r940_build_a_raised_radial_core_with_two_actual_normal_fans_and_a_complete_vertical_curtain as raised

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


def write(path,data):
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")

def bump(z,h):
    t=z/h
    def derivatives(x):
        y=np.clip(x,0.,1.); active=(x>0)&(x<1)
        co=((4,256.),(5,-1024.),(6,1536.),(7,-1024.),(8,256.))
        vals=[]
        for d in range(4):
            val=np.zeros_like(y)
            for n,c in co:
                factor=c
                for k in range(d):factor*=n-k
                val+=factor*y**(n-d)
            vals.append(np.where(active,val,0.))
        return vals
    return base.compose(t,derivatives)

def twisted(core,a,h):
    x,y,z=[base.J(core[:,:,d]/base.FAC[:,None]) for d in range(3)]
    theta=a*bump(z,h);co,si=base.cos(theta),base.sin(theta)
    return base.true_derivatives([co*x-si*y,si*x+co*y,z])

def new_floor(c,p,u):
    pp,uu=np.meshgrid(p,u,indexing="ij")
    pj,uj=base.J.var(pp.ravel(),1),base.J.var(uu.ravel(),2)
    A,_=base.amplitude_j(pj,c)
    B=pj**3/3*base.smooth((pj-c["core_neck"])/c["planar_ramp"])
    taper=base.smooth((pj-c["core_neck"]-.001)/.002)
    X=(pj+taper*A)*base.cos(uj)-taper*B*base.cos(3*uj)
    Y=(pj-taper*A)*base.sin(uj)+taper*B*base.sin(3*uj)
    Z=raised.raised_j(base.sqrt(X*X+Y*Y),c)
    return base.true_derivatives([X,Y,Z]),np.column_stack((pp.ravel(),uu.ravel()))

def edge_from_grid(cj,ids):
    e=np.zeros((10,len(ids),3))
    e[[0,2,5,9]]=cj[[0,2,5,9]][:,ids]
    return e

def new_wall(c,u,v):
    vv,uu=np.meshgrid(v,u,indexing="ij")
    uj,vj=base.J.var(uu.ravel(),2),base.J.var(vv.ravel(),1)
    P,_=base.rim_j(uj,c)
    f=raised.raised_j(base.sqrt(P[0]*P[0]+P[1]*P[1]),c)
    core=base.true_derivatives([P[0],P[1],(1-vj)*P[2]+vj*f])
    return core,np.column_stack((vv.ravel(),uu.ravel()))

def parallel(cj,c,sign):
    nj,core_area=base.normal_jets(cj,sign)
    cn,cg,ck,_=base.geometry(cj[:6],sign)
    factor=1-c["offset_radius"]*ck
    j=cj[:6]+c["offset_radius"]*nj
    n,g,k,area=base.geometry(j,sign)
    mapped=ck/factor
    # Regularity keeps the orientation and the monotone ordering of eigenvalues.
    error=float(np.max(abs(mapped-k)/(1+abs(mapped))))
    normal_error=float(np.max(np.linalg.norm(n-nj[0],axis=1)))
    return dict(j=j,N=n,G=g,k=k,area=area,core=cj,nj=nj,core_k=ck,
                normal_factor=factor,offset_identity_error=error,normal_identity_error=normal_error,
                core_area=core_area)

def summarize_piece(name,d,labels):
    ij=np.unravel_index(abs(d["k"]).argmax(),d["k"].shape)
    res=dict(name=name,points=len(labels),maximum_curvature=float(abs(d["k"]).max()),
        signed_curvature=[float(d["k"].min()),float(d["k"].max())],witness=labels[ij[0]].tolist(),
        position=d["j"][0,ij[0]].tolist(),normal_factor_minimum=float(d["normal_factor"].min()),
        minimum_area=float(d["area"].min()),normal_identity_error=d["normal_identity_error"])
    if "offset_identity_error" in d:res["offset_identity_error"]=d["offset_identity_error"]
    if "psi" in d:res["fan_angle_range"]=[float(d["psi"].min()),float(d["psi"].max())]
    return res

def quarter_from_retained(directory):
    f=np.load(directory/"smaller-clock-5-0-work.npz")
    j=f["original"]
    if j.shape[1:]!=(6,3):raise ArithmeticError(("wrong parent quarter layout",j.shape))
    j=np.moveaxis(j,0,1)
    # The old material clock points downward into the actual opening.
    n,g,k,area=base.geometry(j,1)
    if np.median(n[:,2])<-.99:
        raise ArithmeticError("Unexpected entire quarter orientation")
    x,u=f["x"],f["u"]
    if x.size*u.size==j.shape[1] and x.size!=j.shape[1]:
        xx,uu=np.meshgrid(x,u,indexing="ij");labels=np.c_[xx.ravel(),uu.ravel()]
    elif x.size==u.size==j.shape[1]:labels=np.c_[x.ravel(),u.ravel()]
    else:raise ArithmeticError(("parent label shape",x.shape,u.shape,j.shape))
    return dict(j=j,N=n,G=g,k=k,area=area,normal_factor=np.ones(len(n)),normal_identity_error=0.),labels

def fixed_gate_inputs(c):
    hx,hn=base.hard(c,64,307)
    r=c["target_reach"]
    return hx,hn,{s:cKDTree(hx+s*r*hn) for s in (-1,0,1)},base.meridians(c,768)

def gates(c,j,N,fixed):
    r=c["target_reach"];P=j[0]
    S={s:P+s*r*N for s in (-1,0,1)};trees={s:cKDTree(v) for s,v in S.items()}
    hx,hn,ht,tabs=fixed;rows=[]
    for a,b,f in ((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)):
        ds,ix=trees[b].query(S[a]);dh,ih=ht[b].query(S[a]);dl=base.near_static(S[a],tabs[b])
        ii,jj=int(ds.argmin()),int(dh.argmin())
        rows.append(dict(order=[a,b,f],self=float(ds[ii]-f*r),self_pair=[ii,int(ix[ii])],
            upper=float(dh[jj]-f*r),upper_pair=[jj,int(ih[jj])],lower=float(dl.min()-f*r)))
    joined=np.r_[S[-1],hx-r*hn];hull=joined[ConvexHull(joined).vertices]
    maximum=0.;pair=[]
    for lo in range(0,len(joined),128):
        delta=joined[lo:lo+128,None]-hull[None]
        dd=np.einsum("nma,nma->nm",delta,delta);at=np.unravel_index(dd.argmax(),dd.shape)
        val=float(dd[at])
        if val>maximum:maximum=val;pair=[lo+int(at[0]),int(at[1])]
    expression=max(float(base.far_static(S[-1],c).max()),np.sqrt(maximum)+2*r)
    return dict(orders=rows,finite_inside_ball_diameter_expression=expression,diameter_pair=pair)

def read_layout(c,nr,nu,nv,shift):
    ps=c["core_neck"]+.001
    # New points include both endpoints, the short exact neck taper, and the rim.
    p=np.unique(np.r_[np.linspace(ps,c["rho"],nr),ps+np.array([.00025,.0005,.001,.0015,.002,.003])])
    u=2*np.pi*(np.arange(nu)+shift)/nu;v=np.linspace(0.,1.,nv)
    fc,fl=new_floor(c,p,u);wc,wl=new_wall(c,u,v)
    uj=base.J.var(u,2);pj,nj=base.rim_j(uj,c)
    topedge=base.true_derivatives(pj);hardnormal=base.true_derivatives(nj)[:6]
    rim=(len(p)-1)*len(u)+np.arange(len(u))
    return dict(p=p,u=u,v=v,floor=fc,floor_labels=fl,wall=wc,wall_labels=wl,
        topedge=topedge,hardnormal=hardnormal,rim=rim)

def build(c,layout,a,h,quarter,qlabels):
    l=layout;nu=len(l["u"]);v=l["v"]
    fc=twisted(l["floor"],a,h);wc=twisted(l["wall"],a,h)
    floor=parallel(fc,c,-1);wall=parallel(wc,c,1)
    topids=np.arange(nu);bottomids=(len(v)-1)*nu+np.arange(nu)
    top=raised.fan(l["topedge"],l["hardnormal"],wall["nj"][:,topids],v,c)
    edge=edge_from_grid(wc,bottomids)
    low=raised.fan(edge,wall["nj"][:,bottomids],floor["nj"][:,l["rim"]],v,c)
    items=[("upper_fan",top,l["wall_labels"]),("twisted_wall",wall,l["wall_labels"]),
           ("new_lower_fan",low,l["wall_labels"]),("radial_floor",floor,l["floor_labels"]),
           ("unchanged_quarter_image",quarter,qlabels)]
    j=np.concatenate([d["j"] for _,d,_ in items],axis=1)
    n=np.concatenate([d["N"] for _,d,_ in items])
    k=np.concatenate([d["k"] for _,d,_ in items])
    labels=np.concatenate([np.c_[np.full(len(lab),i+1),lab] for i,(_,_,lab) in enumerate(items)])
    seam=max(float(np.max(abs(top["j"][[0,2,5],-nu:]-wall["j"][[0,2,5],:nu]))),
        float(np.max(abs(wall["j"][[0,2,5],-nu:]-low["j"][[0,2,5],:nu]))),
        float(np.max(abs(low["j"][[0,2,5],-nu:]-floor["j"][[0,2,5]][:,l["rim"]]))))
    return items,j,n,k,labels,seam

def main(config,out):
    started=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    receipt=restore(cfg["parent"],out/"retained");write(out/"restore-receipt.json",receipt)
    c=json.loads((out/"retained"/"smaller-geometry.json").read_text())
    end=np.pi*c["roll"]/2+c["ramp"];c["g"]=float(base.quarter(np.array([end]),c["roll"],c["ramp"])[0][0])
    c["core_neck"]=c["hole"]-c["g"]-c["offset_radius"];c["target_reach"]=cfg["radius"]
    write(out/"new-core-configuration.json",c)
    if not cfg["height"]<c["height"]-c["rho"]**2-c["offset_radius"]*(1-c["rho"]**2)/(1+c["rho"]**2):
        raise ArithmeticError("Ambient cutoff would alter the true top edge")
    q,ql=quarter_from_retained(out/"retained")
    layout=read_layout(c,cfg["radial"],cfg["angles"],cfg["fan"],.283)
    np.savez_compressed(out/"new-core-parent-third-jets.npz",floor=layout["floor"],floor_labels=layout["floor_labels"],
        wall=layout["wall"],wall_labels=layout["wall_labels"],topedge=layout["topedge"],hardnormal=layout["hardnormal"])
    rows=[];good=[];fixed=None
    for index,a in enumerate(cfg["yaw_amplitudes"]):
        items,j,n,k,labels,seam=build(c,layout,a,cfg["height"],q,ql)
        pieces=[summarize_piece(name,d,lab) for name,d,lab in items]
        regular=all(p["normal_factor_minimum"]>0 and p["normal_identity_error"]<2e-5
            and p.get("offset_identity_error",0)<2e-5
            and (p.get("fan_angle_range",[0,0])[1]<np.pi) for p in pieces)
        curvature=float(abs(k).max())
        row=dict(index=index,yaw=a,points=j.shape[1],curvature=curvature,pieces=pieces,
            C1_seam_position_and_angular_two_jet=seam,ordinary_offset_regular=bool(regular))
        passes=regular and seam<2e-7 and curvature<1/c["target_reach"]
        if passes:
            if fixed is None:fixed=fixed_gate_inputs(c)
            row["geometry"]=gates(c,j,n,fixed)
            values=[p[z] for p in row["geometry"]["orders"] for z in ("self","upper","lower")]
            passes=min(values)>=-1e-9 and row["geometry"]["finite_inside_ball_diameter_expression"]<c["diameter_limit"]
        row["passed_finite"]=bool(passes)
        arrays=dict(actual=j,normal=n,curvature=k,labels=labels)
        for name,d,_ in items:
            for key in ("core","nj","core_k","normal_factor","edge_core_k","psi"):
                if key in d:arrays[name+"_"+key]=d[key]
        np.savez_compressed(out/f"new-core-yaw-{index:02d}.npz",**arrays)
        write(out/f"new-core-yaw-{index:02d}.json",row)
        rows.append(row);print("NEW_CORE_FIRST_YAW",json.dumps(row),flush=True)
        if passes:good.append(index)
    if good:
        held=read_layout(c,cfg["held_radial"],cfg["held_angles"],cfg["held_fan"],.417)
        for index in good:
            a=cfg["yaw_amplitudes"][index]
            items,j,n,k,labels,seam=build(c,held,a,cfg["height"],q,ql)
            pieces=[summarize_piece(name,d,lab) for name,d,lab in items]
            row=dict(index=index,yaw=a,layout="held",points=j.shape[1],curvature=float(abs(k).max()),
                C1_seam_position_and_angular_two_jet=seam,pieces=pieces,geometry=gates(c,j,n,fixed))
            values=[p[z] for p in row["geometry"]["orders"] for z in ("self","upper","lower")]
            row["passed_finite"]=bool(row["curvature"]<1/c["target_reach"] and min(values)>=-1e-9
                and row["geometry"]["finite_inside_ball_diameter_expression"]<c["diameter_limit"] and seam<2e-7)
            np.savez_compressed(out/f"new-core-yaw-{index:02d}-held.npz",actual=j,normal=n,curvature=k,labels=labels)
            rows.append(row);print("NEW_CORE_FIRST_HELD",json.dumps(row),flush=True)
    summary=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        actual_new_core_maps=len(cfg["yaw_amplitudes"]),work_positive=good,results=rows,
        seconds=time.perf_counter()-started,
        scope="New inward-core geometries and rebuilt true R-fans. All finite C1 images only; no C2 material sewing, continuous reach or common metric is claimed.")
    write(out/"summary.json",summary);print("NEW_CORE_FIRST_RESULT",json.dumps(summary),flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args();main(a.config,a.out)
