"""Large real ambient twists and vertical quadrupoles of the smaller complete lobe.

All original physical samples are restored.  The map is a global C2
diffeomorphism, equal to the identity on the hard disk and static lower body.
Actual geometry is recomputed from D Phi and D2 Phi in an orthonormal physical
frame, avoiding the artificial stiffness of a material-coordinate shape basis.
"""
from pathlib import Path
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
import numpy as np
from numpy.polynomial import Polynomial
from scipy.spatial import cKDTree,ConvexHull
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

def step(z,height):
    t=np.clip(z/height,0.,1.);p=Polynomial([0.,0.,0.,64.,-192.,192.,-64.])
    inside=(z>0.)&(z<height)
    return [np.where(inside,p.deriv(d)(t)/height**d,0.) for d in range(3)]

def mul(a,b):
    av,ag,ah=a;bv,bg,bh=b
    return (av*bv,ag*bv[:,None]+bg*av[:,None],
            ah*bv[:,None,None]+bh*av[:,None,None]+ag[:,:,None]*bg[:,None,:]+bg[:,:,None]*ag[:,None,:])
def inverse(a):
    v,g,h=a
    return (1/v,-g/v[:,None]**2,2*g[:,:,None]*g[:,None,:]/v[:,None,None]**3-h/v[:,None,None]**2)
def add(a,b,sign=1.):
    return tuple(x+sign*y for x,y in zip(a,b))
def coordinates(X):
    n=len(X);eye=np.eye(3);zero=np.zeros((n,3,3))
    return [(X[:,i],np.broadcast_to(eye[i],(n,3)),zero.copy()) for i in range(3)]

def ambient(X,yaw,vertical,height):
    # Vertical quadrupole first. |Q|<1 and |b'|<=3.435/height.
    # Thus |vertical|<=.32, height=1.20 gives det D Phi>.084,
    # including at arbitrarily large horizontal coordinates.
    xx,yy,zz=coordinates(X);x2=mul(xx,xx);y2=mul(yy,yy)
    one=(np.ones(len(X)),np.zeros((len(X),3)),np.zeros((len(X),3,3)))
    Q=mul(add(x2,y2,-1.),inverse(add(one,add(x2,y2))))
    bb=step(X[:,2],height);bg=np.zeros((len(X),3));bg[:,2]=bb[1]
    bh=np.zeros((len(X),3,3));bh[:,2,2]=bb[2]
    f=mul((bb[0],bg,bh),Q);fv,fg,fh=[vertical*v for v in f]
    V=X.copy();V[:,2]+=fv
    Av=np.broadcast_to(np.eye(3),(len(X),3,3)).copy();Av[:,2]+=fg
    # Apply a true z-dependent yaw to that new point.
    tt=step(V[:,2],height);theta=yaw*tt[0];k=yaw*tt[1];ell=yaw*tt[2]
    co=np.cos(theta);si=np.sin(theta);Y=V.copy()
    Y[:,0]=co*V[:,0]-si*V[:,1];Y[:,1]=si*V[:,0]+co*V[:,1]
    At=np.zeros_like(Av);At[:,0,0]=At[:,1,1]=co
    At[:,0,1]=-si;At[:,1,0]=si;At[:,2,2]=1.
    At[:,0,2]=-k*Y[:,1];At[:,1,2]=k*Y[:,0]
    Ht=np.zeros((len(X),3,3,3))
    Ht[:,0,0,2]=Ht[:,0,2,0]=-k*si
    Ht[:,1,0,2]=Ht[:,1,2,0]=k*co
    Ht[:,0,1,2]=Ht[:,0,2,1]=-k*co
    Ht[:,1,1,2]=Ht[:,1,2,1]=-k*si
    Ht[:,0,2,2]=-ell*Y[:,1]-k*k*Y[:,0]
    Ht[:,1,2,2]=ell*Y[:,0]-k*k*Y[:,1]
    A=At@Av
    H=np.einsum("noab,nai,nbj->noij",Ht,Av,Av)+At[:,:,2,None,None]*fh[:,None]
    return Y,A,H

def old_geometry(j):
    T=j[:,1:3].transpose(0,2,1);g=T.transpose(0,2,1)@T
    Li=np.linalg.inv(np.linalg.cholesky(g));B=Li.transpose(0,2,1);U=T@B
    cross=np.cross(T[:,:,0],T[:,:,1]);area=np.linalg.norm(cross,axis=1);N=cross/area[:,None]
    second=np.empty_like(g);second[:,0,0]=(N*j[:,3]).sum(1);second[:,0,1]=second[:,1,0]=(N*j[:,4]).sum(1);second[:,1,1]=(N*j[:,5]).sum(1)
    S=Li@second@B
    return dict(U=U,N=N,S=S,area=area,g=g)

def transformed(j,old,yaw,vertical,height):
    X,A,H=ambient(j[:,0],yaw,vertical,height)
    actual=np.empty_like(j);actual[:,0]=X
    actual[:,1:3]=np.einsum("nab,nib->nia",A,j[:,1:3])
    for slot,i,k in ((3,1,1),(4,1,2),(5,2,2)):
        actual[:,slot]=np.einsum("nab,nb->na",A,j[:,slot])+np.einsum("nabc,nb,nc->na",H,j[:,i],j[:,k])
    U=old["U"];TU=A@U;G=TU.transpose(0,2,1)@TU
    cross=np.cross(TU[:,:,0],TU[:,:,1]);jac=np.linalg.norm(cross,axis=1);N=cross/jac[:,None]
    scalar=np.einsum("na,nab,nb->n",N,A,old["N"])
    HU=np.einsum("nabc,nbi,ncj->naij",H,U,U)
    second=scalar[:,None,None]*old["S"]+np.einsum("na,naij->nij",N,HU)
    Li=np.linalg.inv(np.linalg.cholesky(G));white=Li@second@Li.transpose(0,2,1)
    K=np.linalg.eigvalsh(white);spectrum=np.linalg.eigvalsh(G)
    if not all(np.all(np.isfinite(v)) for v in (actual,N,K,spectrum)):raise ArithmeticError("nonfinite actual ambient body")
    return actual,N,K,spectrum,old["area"]*jac,np.linalg.det(A)

def load_layout(directory,tag):
    jets=[];labels=[]
    for i in range(1,6):
        with np.load(directory/f"smaller-clock-{i}-0-{tag}.npz") as f:
            x=f["x"].ravel();u=f["u"].ravel();j=f["actual"]
            if len(x)!=len(j) or len(u)!=len(j):
                xx,uu=np.meshgrid(x,u,indexing="ij");x=xx.ravel();u=uu.ravel()
            if len(x)!=len(j):raise ArithmeticError(("unexpected retained material layout",i,tag))
            jets.append(j);labels.append(np.column_stack((np.full(len(j),i),x,u)))
    return np.concatenate(jets),np.concatenate(labels)

def full_gates(c,actual,N):
    r=c["target_reach"];P=actual[:,0]
    S={s:P+s*r*N for s in (-1,0,1)};trees={s:cKDTree(v) for s,v in S.items()}
    HX,HN=base.hard(c,64,307);HT={s:cKDTree(HX+s*r*HN) for s in (-1,0,1)}
    tabs=base.meridians(c,768);rows=[]
    for a,b,f in ((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)):
        ds,ix=trees[b].query(S[a]);dh,ih=HT[b].query(S[a]);dl=base.near_static(S[a],tabs[b])
        ii=int(ds.argmin());jj=int(dh.argmin())
        rows.append(dict(order=[a,b,f],self=float(ds[ii]-f*r),self_pair=[ii,int(ix[ii])],
            upper=float(dh[jj]-f*r),upper_pair=[jj,int(ih[jj])],lower=float(dl.min()-f*r)))
    joined=np.r_[S[-1],HX-r*HN];hull=joined[ConvexHull(joined).vertices]
    maximum=0.;pair=[]
    for lo in range(0,len(joined),128):
        delta=joined[lo:lo+128,None]-hull[None]
        dd=np.einsum("nma,nma->nm",delta,delta);at=np.unravel_index(dd.argmax(),dd.shape)
        value=float(dd[at])
        if value>maximum:maximum=value;pair=[lo+int(at[0]),int(at[1])]
    expression=max(float(base.far_static(S[-1],c).max()),np.sqrt(maximum)+2*r)
    return dict(orders=rows,finite_inside_ball_diameter_expression=expression,
                necessary_inside_ball_diameter=float(np.sqrt(maximum)+2*r),diameter_pair=pair)

def json_write(path,value):path.write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")

def main(config,out):
    started=time.perf_counter();out.mkdir(parents=True,exist_ok=True);cfg=json.loads(config.read_text())
    receipt=restore(cfg["parent"],out/"retained");json_write(out/"restore-receipt.json",receipt)
    if any(abs(v)*3.435/cfg["height"]>=1 for _,v in cfg["new_parameters"]):raise ArithmeticError("vertical ambient map loses its global monotonicity proof")
    c=json.loads((out/"retained"/"smaller-geometry.json").read_text());c["target_reach"]=cfg["radius"]
    j,labels=load_layout(out/"retained","work");old=old_geometry(j)
    eligible=np.flatnonzero((j[:,0,2]>.05)&(j[:,0,2]<cfg["height"]-.05));eligible=eligible[::max(1,len(eligible)//256)]
    X=j[eligible,0];rng=np.random.default_rng(122612);v=rng.normal(size=X.shape);v/=np.linalg.norm(v,axis=1)[:,None]
    a,b=.8,-.24;eps=2e-4
    Y,A,H=ambient(X,a,b,cfg["height"]);P=ambient(X+eps*v,a,b,cfg["height"])[0];M=ambient(X-eps*v,a,b,cfg["height"])[0]
    first=(P-M)/(2*eps);ftrue=np.einsum("nab,nb->na",A,v)
    second=(P+M-2*Y)/eps**2;strue=np.einsum("nabc,nb,nc->na",H,v,v)
    first_error=float(np.max(abs(first-ftrue)/(1+abs(first)+abs(ftrue))))
    second_error=float(np.max(abs(second-strue)/(1+abs(second)+abs(strue))))
    json_write(out/"actual-ambient-two-derivative-check.json",dict(points=len(X),step=eps,first_error=first_error,second_error=second_error))
    print("LARGE_AMBIENT_DIFFERENTIAL",json.dumps(dict(first=first_error,second=second_error)),flush=True)
    if max(first_error,second_error)>3e-5:raise ArithmeticError("incorrect new ambient two-jet")
    rows=[];good=[]
    for index,(yaw,vertical) in enumerate(cfg["new_parameters"]):
        actual,N,K,spectrum,area,det=transformed(j,old,yaw,vertical,cfg["height"])
        at=np.unravel_index(abs(K).argmax(),K.shape);pieces=[]
        for i in range(1,6):
            ids=np.flatnonzero(labels[:,0]==i);kk=abs(K[ids]);ij=np.unravel_index(kk.argmax(),kk.shape)
            pieces.append(dict(piece=i,curvature=float(kk[ij]),label=labels[int(ids[ij[0]])].tolist()))
        row=dict(index=index,yaw=yaw,vertical=vertical,layout="work",points=len(j),maximum_curvature=float(abs(K).max()),
            curvature_witness=labels[at[0]].tolist(),witness_position=actual[at[0],0].tolist(),
            maximum_material_position_change=float(np.linalg.norm(actual[:,0]-j[:,0],axis=1).max()),
            minimum_area=float(area.min()),ambient_jacobian_minimum=float(det.min()),
            relative_metric_spectrum=[float(spectrum[:,0].min()),float(spectrum[:,1].max())],
            maximum_relative_quasiconformal_dilation=float(np.sqrt(spectrum[:,1]/spectrum[:,0]).max()),pieces=pieces)
        passes=row["maximum_curvature"]<1/c["target_reach"]
        if passes:
            row["geometry"]=full_gates(c,actual,N)
            values=[p[k] for p in row["geometry"]["orders"] for k in ("self","upper","lower")]
            passes=min(values)>=-1e-9 and row["geometry"]["finite_inside_ball_diameter_expression"]<c["diameter_limit"]
        row["passed_finite"]=bool(passes);rows.append(row)
        np.savez_compressed(out/f"new-ambient-{index:02d}-work.npz",actual=actual,normal=N,curvature=K,labels=labels,relative_metric=spectrum)
        json_write(out/f"new-ambient-{index:02d}-work.json",row)
        print("LARGE_AMBIENT_ACTUAL_BODY",json.dumps(row),flush=True)
        if passes:good.append(index)
    if good:
        # This is an independent retained physical layout, not a repeat of old geometry.
        jh,lh=load_layout(out/"retained","held");oh=old_geometry(jh)
        for index in good:
            yaw,vertical=cfg["new_parameters"][index]
            actual,N,K,spectrum,area,det=transformed(jh,oh,yaw,vertical,cfg["height"])
            gates=full_gates(c,actual,N);values=[p[k] for p in gates["orders"] for k in ("self","upper","lower")]
            row=dict(index=index,yaw=yaw,vertical=vertical,layout="held",points=len(jh),curvature=float(abs(K).max()),
                minimum_area=float(area.min()),geometry=gates,
                passed_finite=bool(abs(K).max()<1/c["target_reach"] and min(values)>=-1e-9 and gates["finite_inside_ball_diameter_expression"]<c["diameter_limit"]))
            np.savez_compressed(out/f"new-ambient-{index:02d}-held.npz",actual=actual,normal=N,curvature=K,labels=lh,relative_metric=spectrum)
            rows.append(row);print("LARGE_AMBIENT_INDEPENDENT_BODY",json.dumps(row),flush=True)
    summary=dict(scope="New globally invertible physical bodies with unchanged hard trajectories; no transferred reach or common metric",
        actual_new_physical_maps=len(cfg["new_parameters"]),old_physical_queries_replayed=0,results=rows,work_positive=good,
        seconds=time.perf_counter()-started,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    json_write(out/"summary.json",summary);print("LARGE_AMBIENT_RESULT",json.dumps(summary),flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--config",type=Path,required=True);parser.add_argument("--out",type=Path,required=True)
    a=parser.parse_args();main(a.config,a.out)
