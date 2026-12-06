"""Move the high signed curvature, near-contact chords and independent area-bearing regions of the actual spindle."""
import json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r940_repair_the_actual_middle_spindle_by_a_quadratic_graph_whose_source_normal_is_fixed_and_whose_flat_core_contains_both_ordered_contact_points as chord

core,ordered,area=chord.core,chord.ordered,chord.area


class Carrier(core.Quadratic):
    """Use the retained directional quadratic or its centered isotropic displacement."""
    def __init__(self,C,e,v,R,kind,rz=None):
        super().__init__(0 if kind=="area" else 2,C,e,v,R)
        self.kind=kind
        self.source=self.C
        self.rz=float(R if rz is None else rz)
        self.inv2=1./np.array([self.r**2,self.r**2,self.rz**2])

    def read(self,X,order=2):
        if self.rz==self.r:
            physical=super().read(X,order)
            return tuple(v/10. for v in physical) if self.kind=="area" else physical
        if self.kind!="focal":raise ArithmeticError("Only the tangential curvature carriers are flattened")
        delta=X-self.C
        d=delta*self.inv2
        q=np.maximum(0.,1.-np.sum(d*delta,axis=1))
        a=delta@self.v;q3=q**3;q4=q3*q;q5=q4*q
        f=.5*a*a*q5
        if order==0:return f,
        g=(a*q5)[:,None]*self.v-(5*a*a*q4)[:,None]*d
        if order==1:return f,g
        H=q5[:,None,None]*np.outer(self.v,self.v)
        H-=(10*a*q4)[:,None,None]*(self.v[None,:,None]*d[:,None,:]+d[:,:,None]*self.v[None,None,:])
        H+=(a*a)[:,None,None]*(40*q3[:,None,None]*d[:,:,None]*d[:,None,:]-5*q4[:,None,None]*np.diag(self.inv2))
        return f,g,H


def lip(f):
    if type(f) is chord.PairQuadratic:return chord.field_bound(f)
    E=chord.upper_norm(f.e);R=Fraction(float(f.r))
    if Fraction(float(f.C[2]))-Fraction(float(f.rz))<=Fraction(1,20):
        raise ArithmeticError("The lower hard shoulder enters an active ellipsoid")
    Z=Fraction(float(f.rz));scale=max(Fraction(1),R/Z)
    if f.kind=="area":return E*R*scale*Fraction(1,3)*Fraction(8,9)**4
    # In spherical coordinates Hess norm <=|v|^2 and 0<=f<=R^2|v|^2*5^5/(2*6^6).
    # Taylor along plus/minus grad(f)/|v|^2 gives |grad f|^2<=|v|^2*osc(f).
    # Pullback by diag(1,1,R/rz) multiplies the norm by at most scale.
    return E*R*scale*chord.upper_norm(f.v)**2*Fraction(3,16)


def overlap_graph(fs):
    centers=[tuple(Fraction(float(c)) for c in f.C) for f in fs]
    radii=[Fraction(float(f.r)) for f in fs]
    heights=[Fraction(float(getattr(f,"rz",f.r))) for f in fs]
    links=[[] for f in fs]
    for i,left in enumerate(centers):
        for j in range(i+1):
            distance=sum((a-b)**2 for a,b in zip(left,centers[j]))
            if distance<(radii[i]+radii[j])**2 and abs(left[2]-centers[j][2])<heights[i]+heights[j]:
                links[i].append(j)
                if i!=j:links[j].append(i)
    return links


def maximum_active_gradient(fs,coeff,links):
    bound=[abs(Fraction(float(c)))*lip(f) for f,c in zip(fs,coeff)]
    return max((sum((bound[j] for j in row),Fraction(0)) for row in links),default=Fraction(0))


def physical_sites(states,rows,cover,settings,r):
    fields=[];owner=[];sites=[]
    def allowed(x,cap):
        return min(cap,cover.lower(x,cap+.007)-.0015)
    def distinct(x,R,centers,frac):
        return all(np.hypot(np.linalg.norm(x[:2]-y[:2])/min(R,h),abs(x[2]-y[2])/min(.86*(x[2]-.05),.86*(y[2]-.05),R,h))>=frac for y,h in centers)
    curv=[]
    for k,(F,V,_,_,_) in enumerate(states):
        ids,ii=np.where(abs(F["K"])>=1/r-.12)
        curv.extend((float(abs(F["K"][i,d])),k,i,d) for i,d in zip(ids,ii))
    high=[]
    for peak,k,i,d in sorted(curv,reverse=True):
        F,V=states[k][:2];P=F["X"][i];N=F["N"][i];R=allowed(P,settings["focal_radius"])
        rz=min(R,.86*(P[2]-.05));R=min(R,settings["focal_aspect"]*rz)
        if min(R,rz)<.01 or not distinct(P,R,high,.42):continue
        U=V[i,:,d]@F["T"][i];U=U/np.linalg.norm(U);V2=np.cross(N,U);V2=V2/np.linalg.norm(V2)
        group=len(sites);high.append((P,R))
        for v in (U,V2,(U+V2)/np.sqrt(2.)):
            fields.append(Carrier(P,N,v,R,"focal",rz));owner.append(group)
        sites.append(dict(kind="focal",layout=int(k),point=int(i),peak=float(F["K"][i,d]),radius=float(R),vertical_radius=float(rz)))
        if len(high)>=settings["focal_sites"]:break
    proposed={}
    for k,(F,*_) in enumerate(states):
        curvature=F["K"];margin=1/r-np.max(np.abs(curvature),axis=1)
        for i in np.flatnonzero((margin>.12)&(F["X"][:,2]>.11)):
            P=F["X"][i]
            maximum_radius=min(settings["area_radius"],.86*(P[2]-.05))
            score=float(abs(sum(curvature[i]))*min(1.,margin[i]))
            key=tuple(np.floor(P/.075).astype(int))
            candidate=(score*maximum_radius**4,k,int(i),score)
            if key not in proposed or candidate[0]>proposed[key][0]:proposed[key]=candidate
    candidates=[]
    for _,k,i,score in sorted(proposed.values(),reverse=True)[:720]:
        P=states[k][0]["X"][i]
        R=min(allowed(P,settings["area_radius"]),.86*(P[2]-.05))
        if R>=.055:candidates.append((score*R**4,k,i,R))
    broad=[]
    for score,k,i,R in sorted(candidates,reverse=True):
        F=states[k][0];P=F["X"][i];N=F["N"][i]
        if not distinct(P,R,broad,.74):continue
        group=len(sites);broad.append((P,R))
        fields.append(Carrier(P,N,np.zeros(3),R,"area"));owner.append(group)
        sites.append(dict(kind="area",layout=k,point=i,score=score,radius=float(R)))
        if len(broad)>=settings["area_sites"]:break
    fs,records=chord.set_of_fields(rows,cover,dict(work_radius=r+.0008,groups=settings["contact_sites"]),settings["chord_radius"])
    for f,q in zip(fs,records):
        owner.append(len(sites));fields.append(f);sites.append(dict(kind="chord",**q))
    return fields,np.asarray(owner),sites


def propose(D,M,states,rows,fs,r,settings,out,j,step):
    n=len(fs);A=[];b=[];area_derivatives=[]
    def add(X,y,target=0.):
        X=np.atleast_2d(X)
        if len(X):
            A.append(np.column_stack((X,np.broadcast_to(target,len(X)))))
            b.extend(np.broadcast_to(y,len(X)))
    K=np.array([abs(p[0]["K"]).max() for p in states]);global_k=max(K);dk=max(0.,global_k-1/r)
    old_area=np.array([core.measured(d,m,p[4]) for d,m,p in zip(D,M,states)])
    # Use the second quadrature of the finest current material layout and the original fine layout.
    anchor_ids=[1,len(D)-1];targets=old_area[anchor_ids,1]
    common_area=abs(targets).min()>.00015 and targets[0]*targets[1]>0
    old_ball=max(float(row["loss"].max()) for row in rows)
    for d,m,(F,V,ray,g,density),km,aa in zip(D,M,states,K,old_area):
        kg,gg,da,sp=core.gradients(d,m,F,V,ray,g,density,fs);kk=F["K"]
        ii,dd=np.where(abs(kk)>=max(1/r-.2,km-.27));val=abs(kk[ii,dd]);s=np.sign(kk[ii,dd,None])*kg[ii,dd]
        add(s,max(global_k,1/r)-val,settings["curvature_fraction"]*dk);add(s,np.maximum(km,1/r)+.0008-val)
        gm=abs(g).max();i,h=np.where(abs(g)>gm-.10)
        add(np.sign(g[i,h,None])*gg[i,h],gm+.00016-abs(g[i,h]))
        add(da,abs(aa)+.000012-aa);add(-da,abs(aa)+.000012+aa)
        area_derivatives.append(da)
        add(sp,max(m["ratios"])+.00008-m["ratios"])
    for idx in (anchor_ids if common_area else ()):
        sgn=np.sign(old_area[idx,1]);add(sgn*area_derivatives[idx][1],0.,settings["area_fraction"]*abs(old_area[idx,1]))
    for row in rows:
        _,_,dr=ordered.gradient_rows(row,fs,r);loss=row["loss"]
        if old_ball>0:
            add(1.e4*dr,1.e4*(old_ball-loss),1.e4*settings["contact_fraction"]*max(old_ball,2.e-6))
        else:
            buffer=np.minimum(-.18*loss,1.e-6);add(1.e4*dr,1.e4*(-loss-buffer))
    A=np.vstack(A);b=np.asarray(b);bound=settings["trust"]
    sol=linprog(np.r_[np.zeros(n),-1.],A_ub=A,b_ub=b,bounds=[(-bound,bound)]*n+[(0,.48)],method="highs-ds")
    z=sol.x if sol.success else np.array([])
    if len(z) and z[-1]>1.e-5:
        eta=.945*z[-1];eye=np.eye(n)
        lhs=np.block([[A[:,:-1],np.zeros((len(A),1))],[eye,-np.ones((n,1))],[-eye,-np.ones((n,1))]])
        further=linprog(np.r_[np.zeros(n),1.],A_ub=lhs,b_ub=np.r_[b-A[:,-1]*eta,np.zeros(2*n)],
                        bounds=[(-bound,bound)]*n+[(0,bound)],method="highs-ds")
        if further.success:z=np.r_[further.x[:-1],eta]
    np.savez_compressed(out/f"joint-focal-contact-area-model-{j}-{step}.npz",A=A,b=b,z=z,old_area=old_area,
                        common_area=common_area,status=sol.message)
    return z,old_area,common_area


def basis_audit():
    C=np.array([.28,-.17,.42])
    e=np.array([.6,.8,0.]);v=np.array([.8,-.36,.48])
    f=Carrier(C,e,v,.25,"focal",.073)
    a=Carrier(C,e,v,.25,"area")
    sample=C+np.array([[0.,0.,0.],[.075,-.031,.026],[-.19,.05,.016],[.28,.03,-.01]])
    result=[]
    for field,target in ((f,np.outer(v,v)),(a,-np.eye(3))):
        value,g,H=field.read(sample,2)
        diff=[];dd=[];delta=1.e-6
        for axis in np.eye(3):
            vp,gp=field.read(sample+delta*axis,1);vm,gm=field.read(sample-delta*axis,1)
            diff.append((vp-vm)/(2*delta));dd.append((gp-gm)/(2*delta))
        loss=max(float(np.max(abs(g-np.stack(diff,axis=1)))),float(np.max(abs(H-np.stack(dd,axis=2)))))
        if loss>3.e-7 or np.max(abs(H[0]-target))>1.e-12 or np.max(abs(g[0]))>1.e-13:
            raise ArithmeticError(("Physical ellipsoid derivative audit",field.kind,loss))
        result.append(loss)
    return result


def read_anchor(cfg,src,out,j):
    spec=cfg["anchors"][str(j)]
    rr=[];D=[];M=[];states=[]
    hard=area.read(src,f"closed-shape-hard-{j}.npz")
    for k,item in enumerate(spec["inputs"]):
        ref=area.read(src,f"facewise-new-reference-closed-0-{k%2}.npz")
        rr.append(dict(upper=ref["P1"],lower=ref["CR"]))
        d=area.read(src,item["world"])
        if k>=2 and (not all(np.array_equal(d[t],D[k%2][t]) for t in ("x","u")) or
                       np.max(abs(d["reference_G"]-D[k%2]["reference_G"]))>2e-12):
            raise ArithmeticError("An input changed its actual material grid or its reference")
        d["pl_reference"]=area.pl(ref["X"],ref["F"])
        p=core.physical(d["W"],d["N"],d["reference_G"])
        if max(np.max(abs(p[0][q]-d[q])) for q in ("G","II"))>3e-8:
            raise ArithmeticError("An original six-jet disagrees with its own signed forms")
        if k>=2 and core.old.orientation(p[0])*core.old.orientation(states[k%2][0])<0:
            p=core.physical(d["W"],-d["N"],d["reference_G"])
        changes=item.get("changes",[])
        for member in changes:
            data=area.read(src,member)
            fs=[core.old.field.Field(int(m),C,e,v,float(r),(0,1)) for m,C,e,v,r in
                zip(data["mode"],data["center"],data["direction"],data["tangent"],data["radius"])]
            w,n=core.apply(d["W"],p[0]["N"],fs,data["owner"],data["coeff"])
            d["W"]=w;p=core.physical(w,n,d["reference_G"])
        d.update({key:p[0][key] for key in ("G","K","II","N")})
        if "mesh" in item:
            m=area.read(src,item["mesh"])
        else:
            waist=int(np.count_nonzero(abs(M[k%2]["X"][:,2])<1e-13))
            if not waist or 192%waist:raise ArithmeticError("The number of complete waist intervals changed")
            X,N,F,_=core.old.middle.spectra.surface.build(d,hard,192,29,192//waist)
            m=core.old.middle.shape_mesh(X,N,F,rr[k],cfg["loads"])
            np.savez_compressed(out/f"joint-original-closed-mesh-{j}-{k}.npz",**m)
            np.savez_compressed(out/f"joint-original-physical-world-{j}-{k}.npz",**{key:value for key,value in d.items() if key!="pl_reference"})
        D.append(d);M.append(m);states.append(p)
    if np.max(abs(np.array([abs(p[0]["K"]).max() for p in states])-spec["curvature_audit"]))>3e-8:
        raise ArithmeticError("The registered complete curvature layouts changed")
    return hard,D,M,states,rr


def main(cfg,src,out):
    start=time.perf_counter();history=[];r=cfg["radius"]
    def emit(tag,**values):
        row=dict(tag=tag,seconds=time.perf_counter()-start,**values)
        history.append(row);(out/"summary.json").write_text(json.dumps(history,allow_nan=False))
        print("REGISTERED_JOINT_BENDING_AREA_CONTACT",tag,json.dumps(row,allow_nan=False),flush=True)
    emit("actual_spatial_basis",errors=basis_audit())
    for jj,settings in cfg["anchors"].items():
        j=int(jj);hard,D,M,states,fixed=read_anchor(cfg,src,out,j)
        cloud=hard["X"],hard["N"]
        if max(cloud[0][:192*29,2])>=.049:raise ArithmeticError("The physical radius gate would enter the lower donor")
        cover=ordered.hard_cover.Cover(cloud)
        for step in range(cfg["max_steps"]):
            rows=ordered.source_contacts(states,cloud,r,settings["pair_count"])
            old_ball=core.contacts([p[0] for p in states],cloud,r)
            saved_losses=np.array([float(row["loss"].max()) for row in rows])
            if max(abs(np.sort(old_ball.ravel())-np.sort(saved_losses)))>5e-10:
                raise ArithmeticError("The derivative contact witness list disagrees with the independent full ordered read")
            oldK=np.array([abs(p[0]["K"]).max() for p in states]);oldG=np.array([abs(p[3]).max() for p in states])
            oldS=np.array([max(m["ratios"]) for m in M])
            fs,owner,sites=physical_sites(states,rows,cover,settings,r)
            np.savez_compressed(out/f"joint-original-chords-{j}-{step}.npz",**{f"{key}_{i}":v for i,row in enumerate(rows) for key,v in row.items()})
            emit("base",index=j,step=step,curvature=oldK.tolist(),metric=oldG.tolist(),ordered=old_ball.tolist(),sites=sites)
            if not fs:break
            z,A,area_active=propose(D,M,states,rows,fs,r,settings,out,j,step)
            emit("proposal",index=j,step=step,target_fraction=float(z[-1]) if len(z) else None,areas=A.tolist(),area_active=bool(area_active))
            if not len(z) or z[-1]<1e-5:break
            accepted=False;links=overlap_graph(fs)
            for amplitude in cfg["amplitudes"]:
                c=amplitude*z[:-1]
                L=maximum_active_gradient(fs,c,links)
                if L>=1:continue
                wn=[core.apply(d["W"],p[0]["N"],fs,owner,c) for d,p in zip(D,states)]
                nxt=[core.physical(w,n,d["reference_G"]) for (w,n),d in zip(wn,D)]
                K=np.array([abs(p[0]["K"]).max() for p in nxt]);G=np.array([abs(p[3]).max() for p in nxt])
                ok=K.max()<=max(1/r,oldK.max()-max(3e-6,.025*amplitude*z[-1]*(oldK.max()-1/r)))
                ok=ok and np.all(K<=np.maximum(oldK,1/r)+.0009) and np.all(G<=oldG+.00020)
                gaps=av=sv=None
                if ok:
                    xyz=[core.mesh_step(m,fs,owner,c) for m in M]
                    av=np.array([core.measured(d,dict(X=x[0],F=x[2]),p[4]) for d,x,p in zip(D,xyz,nxt)])
                    ok=np.all(abs(av)<=abs(A)+.000015)
                    if ok and area_active:
                        ii=[1,len(D)-1]
                        ok=np.all(abs(av[ii,1])<=abs(A[ii,1])*(1.-.02*amplitude*z[-1]*settings["area_fraction"]))
                if ok:
                    gaps=core.contacts([p[0] for p in nxt],cloud,r)
                    old_max=old_ball.max()
                    ok=gaps.max()<=max(0.,old_max*(1.-.04*amplitude*z[-1]))
                    ok=ok and np.all(gaps<=np.maximum(0.,old_ball+4e-8))
                if ok:
                    systems=core.old.middle.systems(xyz,fixed,cfg["loads"])
                    sv=np.array([max(m["ratios"]) for m in systems])
                    ok=np.all(sv<=oldS+.00010) and sv.max()<=oldS.max()+.00008
                def vector(v):return None if v is None else v.tolist()
                emit("trial",index=j,step=step,amplitude=amplitude,accepted=bool(ok),lipschitz=float(L),curvature=K.tolist(),
                     metric=G.tolist(),area=vector(av),ordered=vector(gaps),spectrum=vector(sv))
                if not ok:continue
                np.savez_compressed(out/f"accepted-joint-bending-area-contact-{j}-{step}.npz",center=[f.C for f in fs],
                    normal=[f.e for f in fs],source=[f.source for f in fs],tangent=[f.v for f in fs],radius=[f.r for f in fs],
                    kinds=[f.kind if type(f) is Carrier else "chord" for f in fs],vertical_radius=[getattr(f,"rz",f.r) for f in fs],owner=owner,coeff=c,lower=str(1-L),
                    index=j,time=settings["time"])
                for k,(d,p,(w,n),m) in enumerate(zip(D,nxt,wn,systems)):
                    d.update(W=w,**{key:p[0][key] for key in ("G","K","II","N")})
                    np.savez_compressed(out/f"joint-bending-area-world-{j}-{step}-{k}.npz",**{key:value for key,value in d.items() if key!="pl_reference"})
                    np.savez_compressed(out/f"joint-bending-area-mesh-{j}-{step}-{k}.npz",**m)
                states,M=nxt,systems;accepted=True;break
            if not accepted:break
    emit("complete",accepted=[v.name for v in sorted(out.glob("accepted-joint-bending-area-contact-*.npz"))])


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
