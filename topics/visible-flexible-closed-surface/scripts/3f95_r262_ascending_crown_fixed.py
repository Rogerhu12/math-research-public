"""Two genuinely nested fixed-metric children of a selected physical ascending R351 crown bridge."""
import argparse
import importlib.util
import json
import os
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.linalg import eigh, solve
from scipy.optimize import linprog
HERE=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
source=load("3f95_r262_ascending_crown_screen")
nested=load("3f95_short_arc_nested_level")
br=source.design.base

def tensor(t,u,n,m,L):
    desc=[(i,3*j) for j in range(m+1) for i in range(3) if i!=1 or j]
    return [br.radial(t,n,a)/L**a for a in range(3)],[br.angular(desc,u,b) for b in range(3)]

def physical(model,x):
    R,A=model["ops"]
    C=x.reshape(R[0].shape[1],A[0].shape[-1])
    return [v+np.einsum("tk,uck->tuc",R[a]@C,A[b],optimize=True)
            for (a,b),v in zip(source.KEY,model["base"])]

def forms(model,jets,i=None,j=None):
    V,U=jets[1:3];g=model["g"]
    if i is not None:V=V[i,j];U=U[i,j];g=g[i]
    else:g=g[:,None,:]
    e=np.sum(V*V,axis=-1)/g[...,0]-1
    f=np.sum(V*U,axis=-1)/np.sqrt(g[...,0]*g[...,1])
    h=np.sum(U*U,axis=-1)/g[...,1]-1
    return np.stack((e,f,h),axis=-1)

def jacobian(model,jets,i,j):
    R,A=model["ops"];V,U=jets[1][i,j],jets[2][i,j];g=model["g"][i]
    def first(v,a,b):
        k=np.einsum("nc,nck->nk",v,A[b][j],optimize=True)
        return (R[a][i,:,None]*k[:,None,:]).reshape(len(i),-1)
    J1=2*first(V,1,0)/g[:,0,None]
    J2=(first(U,1,0)+first(V,0,1))/np.sqrt(g[:,0]*g[:,1])[:,None]
    J3=2*first(U,0,1)/g[:,1,None]
    return np.stack((J1,J2,J3),axis=1)

def op(q):
    e,f,g=np.moveaxis(q,-1,0)
    return abs((e+g)/2)+np.hypot((e-g)/2,f)

def row_data(model,jets):
    q=forms(model,jets)
    norm=op(q);i,j=np.indices(norm.shape)
    # Wide backgrounds retain RMS coherence. All global hotspots and one local
    # maximum per radial/angular bin retain competing signs and meridians.
    active=set(zip(i[::4,::6].ravel(),j[::4,::6].ravel()))
    for a in range(0,norm.shape[0],4):
        for b in range(0,norm.shape[1],10):
            r,c=np.unravel_index(np.argmax(norm[a:a+4,b:b+10]),norm[a:a+4,b:b+10].shape)
            active.add((a+r,b+c))
    ids=np.argpartition(norm.ravel(),-48)[-48:]
    active.update(zip(*np.unravel_index(ids,norm.shape)))
    ii,jj=map(np.array,zip(*sorted(active)))
    return q[ii,jj],jacobian(model,jets,ii,jj)

def propose(raw,J,pk,power):
    e,f,g=raw.T;w=(.012+(op(raw)/pk)**power)/len(raw)
    M=J.copy();M[:,1]*=2**.5
    rhs=np.stack((e,2**.5*f,g),axis=1)
    A=M.reshape(-1,M.shape[-1]);weights=np.repeat(w,3)
    H=(A.T*weights)@A;grad=A.T@(weights*rhs.ravel())
    sc=1/np.sqrt(np.maximum(np.diag(H),1e-12))
    hn=sc[:,None]*H*sc[None,:];hn.flat[::len(hn)+1]+=.002
    d=-sc*solve(hn,sc*grad,assume_a="pos",check_finite=False)
    size=max(abs(d))
    return d*min(1.,.025/max(1e-15,size))

def exchange(raw,J,peak):
    e,f,g=raw.T;m=(e+g)/2;v=(e-g)/2;rad=np.hypot(v,f)
    th=.5*np.arctan2(f,v)
    C=[];bb=[]
    for sign in (-1.,1.):
        angle=th+(np.pi/2 if sign<0 else 0.);walls=sign*m+rad
        ix=np.flatnonzero(walls>.52*peak)
        cs,ss=np.cos(angle[ix]),np.sin(angle[ix])
        props=sign*np.stack((cs*cs,2*cs*ss,ss*ss),axis=1)
        A=np.einsum("ik,ikn->in",props,J[ix],optimize=True)
        C.append(A);bb.append(walls[ix])
    A=np.concatenate(C);cur=np.concatenate(bb)
    bound=.012/np.maximum(1.,np.linalg.norm(A,axis=0)/np.sqrt(len(A)))
    lp=linprog(np.r_[np.zeros(J.shape[-1]),1.],A_ub=np.c_[A*bound/peak,-np.ones(len(A))],b_ub=-cur/peak,
               bounds=[(-1,1)]*J.shape[-1]+[(0.,1.0000001)],method="highs")
    return bound*lp.x[:-1] if lp.success else None

def observation(model,jets):
    out=source.observe(jets,model["g"])
    i,j=out["K_index"];p,k=out["gram_index"]
    _,V,U,A,M,D=[v[i,j] for v in jets]
    normal=np.cross(U,V);normal/=np.linalg.norm(normal)
    tangents=np.stack((V,U));I=tangents@tangents.T
    II=np.array([[normal@A,normal@M],[normal@M,normal@D]])
    curvatures,directions=eigh(II,I)
    h=int(np.argmax(abs(curvatures)))
    out["K_at"]=[float(model["t"][i]),float(model["u"][j])]
    out["K_principal_ray"]=[float(curvatures[h]),*map(float,directions[:,h])]
    out["gram_at"]=[float(model["t"][p]),float(model["u"][k])]
    return out

def better(trial,current):
    breach=max(q["violation"] for q in trial);old=max(q["violation"] for q in current)
    pk=max(q["gram"] for q in trial);prev=max(q["gram"] for q in current)
    if old>0:return breach<old-1e-10 and pk<=1.05*prev
    return breach==0 and pk<prev*(1-2e-9)

def rank(obs):
    return max(o["violation"] for o in obs),max(o["gram"] for o in obs)

def native_rounding(family,ports,cut,d,selected):
    """Propagate the exact-cut coefficient discrepancies to all six bridge jets."""
    src=load("3f95_short_native_cut_exact_jet")
    L=d[3]
    stationary=src.exact_native(family,ports,cut,L,1.,0.,12)
    amplitude=Q(float(selected["amplitude"])) if selected else Q(0)
    damped=(src.exact_native(family,ports,cut,L,1.,selected["decay"],12)
            if selected else stationary)
    bump=(0,0,0,64,-192,192,-64)
    sup=[src.bernstein_abs(src.derivative(bump,a))/Q(float(L))**a for a in range(3)]
    column=stationary["exact_cut_minus_stored_endpoint"]
    # Both mean components are one projected vector on the original 181
    # angles. Its norm and either rotating-frame derivative are bounded
    # by the supremum of position error.
    result={}
    for a,b in source.KEY:
        key=f"{a},{b}"
        ordinary=Q(stationary["full_compensated_lift_difference"][key])
        modified=Q(damped["full_compensated_lift_difference"][key])
        correction=abs(Q(float(d[4])))*sup[a]*(Q(column[f"0,{b}"])+Q(column["0,0"]))
        result[key]=src.upper((1-amplitude)*ordinary+amplitude*modified+correction)
    return dict(ordinary=stationary,damped=damped,amplitude=float(amplitude).hex(),
                bump_lambda=float(d[4]).hex(),complete_six_jet_native_rounding=result,
                bound_source=source.inc.core.arc.hashfile(Path(src.__file__)),
                scope="exact original Hermite cut versus the stored inlet coefficients, with the same analytic Gamma, right collar and spline")

def family(manifest,data):
    return source.inc.IncomingCuts(manifest,data) if data is not None else load("3f95_r262_ascending_donor").Family(manifest)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("manifest","screen","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--data",type=Path)
    p.add_argument("--steps",type=int,default=8)
    p.add_argument("--modal-recovery",action="store_true")
    o=p.parse_args()
    if o.steps<1:raise ValueError("At least one genuine iteration is required")
    sel=json.loads(o.screen.read_text())
    if sel["donor"]!=source.EXPECTED or sel["source"]!=source.inc.core.arc.hashfile(Path(source.__file__)):
        raise ValueError("The physical screen or its complete donor differs")
    row=sel["final"][0];fam=family(o.manifest,o.data);ports=fam.at(row["s0"],0)
    if ports.payload_sha!=source.EXPECTED:raise ValueError("Unexpected actual R358 donor")
    left=source.left(ports,source.MID);mean=float(left[0,0,:,0].mean()),float(left[0,0,:,2].mean())
    d=source.Design(row["d"],mean);L=d[3];o.out.mkdir(parents=True,exist_ok=False)
    models=[]
    for nr,nu,full in ((49,79,False),(87,139,False),(143,631,True)):
        t,u=source.grid(nr,nu,full)
        l=source.left(ports,u);base=source.physical(l,None,t,u,d)
        g=source.metric(ports,t,source.physical(left,None,t,source.MID,d),d)
        models.append(dict(t=t,u=u,base=base,g=g))
    if source.digest(models[-1]["g"])!=row["common_metric_sha"]:raise ArithmeticError("Frozen selected metric mismatch")
    identity=dict(version="ascending-R351-crown-frozen-arithmetic-v1",donor=sel["donor"],screen_source=sel["source"],
                  receiver_source=sel["crown"],left_cut=row["s0"],design=list(d),reference_u=181,
                  cross_term=0,exact_endpoint_germs_width=.0002,observers=[source.digest(m["g"]) for m in models])
    ident=source.hashlib.sha256(json.dumps(identity,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    original=[observation(m,m["base"]) for m in models]
    if abs(original[-1]["gram"]-row["fine"]["gram"])>1e-11:raise ArithmeticError("The complete physical baseline changed")
    source.emit("ascending_actual_frozen_seed",target_sha=ident,field=identity,observations=original)
    modal_state=None
    if o.modal_recovery:
        # This trial changes the actual geometry only; all observers still hold
        # the previously bound arithmetic target and complete donor identity.
        wave=load("3f95_short_toroidal_true_solve")
        best=rank(original)
        selected=None
        for decay in (.35,.6,.9):
            ctx=SimpleNamespace(donor=ports,threshold=12.,decay=decay,length=L,fraction=1.)
            corr=[wave.Modal.correction(ctx,z["t"],z["u"]) for z in models]
            for amplitude in (.25,.5,.75,1.):
                new=[[v+amplitude*delta[key] for v,key in zip(z["base"],source.KEY)] for z,delta in zip(models,corr)]
                obs=[observation(z,jets) for z,jets in zip(models,new)]
                measure=rank(obs)
                if better(obs,original) and measure<best:
                    best=measure;selected=new;modal_state=dict(decay=decay,amplitude=amplitude,threshold=12.,fraction=1.,
                                                               source_sha=source.inc.core.arc.hashfile(Path(wave.__file__)))
        modal_field=None
        if selected is not None:
            for z,new in zip(models,selected):z["base"]=new
            archive=o.out/"modal-selected-physical.npz"
            with archive.open("xb") as f:
                np.savez_compressed(f,x=np.zeros(3*(3*4+2)),space=[4,4],target_sha=ident,source=sel["source"],
                                    design=list(d),cut=row["s0"],modal=json.dumps(modal_state,sort_keys=True))
            modal_field=source.inc.core.arc.hashfile(archive)
            modal_state["initial_field_sha"]=modal_field
        source.emit("ascending_actual_modal_trial",target_sha=ident,selected=modal_state,field_sha=modal_field,old=rank(original),new=best)
    material=native_rounding(fam,ports,row["s0"],d,modal_state)
    with (o.out/"exact-native-cut.json").open("x") as f:
        json.dump(material,f,sort_keys=True,allow_nan=False,separators=(",",":"))
    material_sha=source.inc.core.arc.hashfile(o.out/"exact-native-cut.json")
    source.emit("ascending_exact_native_coefficient_correction",target_sha=ident,receipt=material_sha,
                six=material["complete_six_jet_native_rounding"],scope=material["scope"])
    previous=None;records=[];x=None
    for n,m in ((4,4),(8,8)):
        for dat in models:dat["ops"]=tensor(dat["t"],dat["u"],n,m,L)
        if x is None:x=np.zeros((n-1)*(3*m+2))
        else:
            x,transfer=nested.embed(x,previous,(n,m),L)
            source.emit("ascending_exact_nested_transfer",target_sha=ident,from_space=previous,to_space=[n,m],jet_bounds=transfer)
        previous=(n,m);obs=[observation(z,physical(z,x)) for z in models]
        for step in range(o.steps):
            baseline=[physical(z,x) for z in models]
            rows=[row_data(z,y) for z,y in zip(models,baseline)]
            raw=np.concatenate([a for a,b in rows]);J=np.concatenate([b for a,b in rows])
            pk=max(q["gram"] for q in obs)
            rays=[("rms-6",propose(raw,J,pk,6)),("rms-18",propose(raw,J,pk,18)),("signed-lp",exchange(raw,J,pk))]
            attempts=[]
            for name,direction in rays:
                if direction is None:continue
                test=sorted(((float(op(raw+a*np.einsum("ibn,n->ib",J,direction)).max()),a)
                             for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125)))
                for _,alpha in test[:3]:
                    y=x+alpha*direction
                    metrics=[observation(z,physical(z,y)) for z in models]
                    if better(metrics,obs):attempts.append((rank(metrics),name,alpha,y,metrics))
            if not attempts:break
            before=rank(obs)
            _,label,alpha,x,obs=min(attempts,key=lambda z:z[0])
            archive=o.out/f"space{n}-{m}-step{step+1:03d}.npz"
            with archive.open("xb") as f:np.savez_compressed(f,x=x,space=[n,m],target_sha=ident,source=sel["source"],design=list(d),cut=row["s0"],modal=json.dumps(modal_state,sort_keys=True))
            item=dict(space=[n,m],step=step+1,strategy=label,alpha=alpha,observations=obs,before=before,
                      acceptance="actual-geometric-violation-recovery" if before[0]>0 else "feasible-frozen-gram-decrease",coefficient=source.digest(x),
                      field=source.inc.core.arc.hashfile(archive))
            records.append(item);source.emit("ascending_same_g_accepted",target_sha=ident,**item)
    final=[observation(z,physical(z,x)) for z in models]
    report=dict(target_sha=ident,definition=identity,modal=modal_state,native_cut_correction=material_sha,initial=original,final=final,accepted=records,
                common_peak_improved=max(q["gram"] for q in final)<max(q["gram"] for q in original),
                sampled_geometry_feasible=rank(final)[0]==0)
    (o.out/"same-g-receipt.json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False)+"\n")
    source.emit("ascending_same_g_result",target_sha=ident,radial_spaces=[4,8],accepted=len(records),initial=rank(original),final=rank(final),
                sampled_geometry_feasible=report["sampled_geometry_feasible"],same_domain_three_grid_decrease=report["common_peak_improved"])

if __name__=="__main__":main()
