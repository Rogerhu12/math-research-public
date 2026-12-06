"""Reduce both signed curvature extrema on the contact-passing middle spindles at their complete registered layouts."""
import json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r940_repair_the_actual_middle_spindle_by_a_quadratic_graph_whose_source_normal_is_fixed_and_whose_flat_core_contains_both_ordered_contact_points as chord

ordered,core,area=chord.ordered,chord.core,chord.area


def focal_columns(states,cover,op,cap):
    ranks=[]
    for k,(f,V,_,_,_) in enumerate(states):
        i,j=np.where(abs(f["K"])>1/op["r"]-.09)
        ranks.extend((float(abs(f["K"][a,b])),k,a,b) for a,b in zip(i,j))
    ranks.sort(reverse=True)
    selected=[];terms=[];owner=[];addresses=[]
    for val,k,i,j in ranks:
        f,V=states[k][:2]
        pos=f["X"][i];e=f["N"][i]
        R=min(cap,.87*(pos[2]-.05),cover.lower(pos,cap+.006)-.0015)
        if R<.008:continue
        if any(np.linalg.norm(pos-q[0])<.37*min(R,q[1]) for q in selected):continue
        tangent=V[i,:,j]@f["T"][i];tangent/=np.linalg.norm(tangent)
        transverse=np.cross(e,tangent);transverse/=np.linalg.norm(transverse)
        group=len(selected);selected.append((pos.copy(),R))
        for v in (tangent,transverse,(tangent+transverse)/np.sqrt(2.)):
            terms.append(chord.PairQuadratic(pos,e,v,R,pos));owner.append(group)
        addresses.append([int(k),int(i),int(j),val,float(R)])
        if len(selected)>=op["groups"]:break
    return terms,np.asarray(owner),addresses


def propose(datasets,meshes,states,rows,fields,op,out,j,step,mode):
    n=len(fields);A=[];B=[]
    def add(M,b,e=0.):
        M=np.atleast_2d(M)
        if len(M):
            A.append(np.column_stack((M,np.broadcast_to(e,len(M)))));B.extend(np.broadcast_to(b,len(M)))
    highest=max(np.max(np.abs(s[0]["K"])) for s in states)
    for d,m,(f,V,ray,g,am) in zip(datasets,meshes,states):
        k=f["K"];peak=np.max(abs(k));kg,gg,da,sp=core.gradients(d,m,f,V,ray,g,am,fields)
        i,i2=np.where(abs(k)>=max(1/op["r"]-.17,peak-.27))
        signed=np.sign(k[i,i2,None])*kg[i,i2]
        add(signed,highest-abs(k[i,i2]),1.)
        add(signed,max(1/op["r"],peak)+op["k_room"]-abs(k[i,i2]))
        eg=np.max(abs(g));i,i2=np.where(abs(g)>eg-.10)
        add(np.sign(g[i,i2,None])*gg[i,i2],eg+.00011-abs(g[i,i2]))
        a=core.measured(d,m,am)
        add(da,abs(a)+.000004-a);add(-da,abs(a)+.000004+a)
        add(sp,max(m["ratios"])+.00004-m["ratios"])
    for row in rows:
        _,_,dr=ordered.gradient_rows(row,fields,op["r"])
        # All old true gaps are negative. Retain a fraction of that clearance, capped at a micron.
        clearance=np.maximum(0.,np.minimum(-.22*row["loss"],1e-6))
        add(1e4*dr,1e4*(-clearance-row["loss"]))
    A=np.vstack(A);B=np.asarray(B)
    bound=op["trust"]
    target=min(.05,max(0.,highest-1/op["r"])+.001)
    sol=linprog(np.r_[np.zeros(n),-1.],A_ub=A,b_ub=B,bounds=[(-bound,bound)]*n+[(0,target)],method="highs-ds")
    z=sol.x if sol.success else np.array([])
    if len(z) and z[-1]>1e-6:
        drop=.965*z[-1];eye=np.eye(n)
        zrows=np.block([[A[:,:-1],np.zeros((len(A),1))],[eye,-np.ones((n,1))],[-eye,-np.ones((n,1))]])
        least=linprog(np.r_[np.zeros(n),1.],A_ub=zrows,b_ub=np.r_[B-A[:,-1]*drop,np.zeros(2*n)],
                      bounds=[(-bound,bound)]*n+[(0,bound)],method="highs-ds")
        if least.success:z=np.r_[least.x[:-1],drop]
    np.savez_compressed(out/f"contact-safe-focal-model-{j}-{step}-{mode}.npz",A=A,b=B,z=z,status=sol.message)
    return z


def main(cfg,src,out):
    start=time.perf_counter();log=[];op=cfg["focal"]
    def emit(tag,**values):
        row=dict(tag=tag,seconds=time.perf_counter()-start,**values);log.append(row)
        (out/"summary.json").write_text(json.dumps(log,allow_nan=False))
        print("REGISTERED_CONTACT_SAFE_FOCAL",tag,json.dumps(row,allow_nan=False),flush=True)
    for j in op["indices"]:
        hard=area.read(src,f"closed-shape-hard-{j}.npz");cloud=hard["X"],hard["N"]
        cover=ordered.hard_cover.Cover(cloud);D=[];M=[];states=[];refs=[]
        for k in range(6):
            d=area.read(src,f"chord-quadratic-physical-world-{j}-{1 if j==2 else 0}-{k}.npz")
            m=area.read(src,f"chord-quadratic-physical-mesh-{j}-{1 if j==2 else 0}-{k}.npz")
            ref=area.read(src,f"facewise-new-reference-closed-0-{k%2}.npz");d["pl_reference"]=area.pl(ref["X"],ref["F"])
            D.append(d);M.append(m);states.append(core.physical(d["W"],d["N"],d["reference_G"]))
            refs.append(dict(upper=ref["P1"],lower=ref["CR"]))
        for step in range(op["steps"]):
            if step==0:
                rows=[]
                with np.load(src/f"after-anchored-quadratics-ordered-pairs-{j}.npz") as data:
                    keys={key.rsplit("_",1)[0] for key in data.files}
                    for i in range(16):
                        row={key:data[f"{key}_{i}"] for key in keys}
                        for key in ("sign","layout"):row[key]=int(row[key])
                        rows.append(row)
            else:
                rows=ordered.source_contacts(states,cloud,op["r"],op["pairs"])
            K=np.array([abs(p[0]["K"]).max() for p in states]);G=np.array([abs(p[3]).max() for p in states])
            A=np.array([core.measured(d,m,p[4]) for d,m,p in zip(D,M,states)])
            S=np.array([max(m["ratios"]) for m in M]);old_gaps=np.array([r["loss"].max() for r in rows])
            if old_gaps.max()>2e-12:raise ArithmeticError("A previous physical shape has a positive sampled ball gap")
            emit("base",index=j,step=step,curvature=K.tolist(),metric=G.tolist(),worst_gap=max(old_gaps))
            if max(K)<=1/op["r"]:break
            accepted=False
            for mode,cap in enumerate(op["radii"]):
                fs,owners,points=focal_columns(states,cover,op,cap)
                if not fs:continue
                z=propose(D,M,states,rows,fs,op,out,j,step,mode)
                emit("model",index=j,step=step,mode=mode,sites=points,drop=float(z[-1]) if len(z) else None)
                if not len(z) or z[-1]<=1e-6:continue
                limits=[chord.field_bound(f) for f in fs]
                for amp in op["amplitudes"]:
                    c=amp*z[:-1];L=sum(abs(Fraction(float(v)))*lv for v,lv in zip(c,limits))
                    if L>=1:continue
                    wn=[core.apply(d["W"],p[0]["N"],fs,owners,c) for d,p in zip(D,states)]
                    new=[core.physical(w,n,d["reference_G"]) for d,(w,n) in zip(D,wn)]
                    kv=np.array([abs(p[0]["K"]).max() for p in new]);gv=np.array([abs(p[3]).max() for p in new])
                    ok=kv.max()<K.max()-max(3e-6,.03*amp*z[-1]) and np.all(kv<=np.maximum(K,1/op["r"])+op["k_room"]) and np.all(gv<=G+.00018)
                    gap=av=sv=None
                    if ok:
                        xyz=[core.mesh_step(m,fs,owners,c) for m in M]
                        av=np.array([core.measured(d,dict(X=x[0],F=x[2]),p[4]) for d,x,p in zip(D,xyz,new)])
                        ok=np.all(abs(av)<=abs(A)+.000009)
                    if ok:
                        gap=core.contacts([p[0] for p in new],cloud,op["r"]).ravel()
                        ok=gap.max()<=0
                    if ok:
                        systems=ordered.old.middle.systems(xyz,refs,op["loads"])
                        sv=np.array([max(m["ratios"]) for m in systems]);ok=np.all(sv<=S+.00010) and max(sv)<=max(S)+.00008
                    def vec(v):return None if v is None else v.tolist()
                    emit("trial",index=j,step=step,mode=mode,amplitude=amp,accepted=bool(ok),lipschitz=float(L),
                         curvature=kv.tolist(),metric=gv.tolist(),area=vec(av),closed=vec(sv),ordered=vec(gap))
                    if not ok:continue
                    np.savez_compressed(out/f"accepted-contact-safe-full-focal-{j}-{step}.npz",center=[f.C for f in fs],
                                         normal=[f.e for f in fs],source=[f.source for f in fs],tangent=[f.v for f in fs],
                                         radius=[f.r for f in fs],owner=owners,coeff=c,lower=str(1-L),index=j,time=cfg["times"][str(j)])
                    for k,(d,p,(w,n),m) in enumerate(zip(D,new,wn,systems)):
                        d.update(W=w,**{key:p[0][key] for key in ("G","II","K","N")})
                        np.savez_compressed(out/f"contact-safe-focal-world-{j}-{step}-{k}.npz",**{key:value for key,value in d.items() if key!="pl_reference"})
                        np.savez_compressed(out/f"contact-safe-focal-mesh-{j}-{step}-{k}.npz",**m)
                    states,M=new,systems;accepted=True;break
                if accepted:break
            if not accepted:break
    emit("complete",accepted=[v.name for v in sorted(out.glob("accepted-contact-safe-full-focal-*.npz"))])


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
