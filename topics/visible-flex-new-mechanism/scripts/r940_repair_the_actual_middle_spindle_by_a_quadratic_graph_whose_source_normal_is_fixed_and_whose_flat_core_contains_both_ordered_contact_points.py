"""Change the curvature over an actual contact chord by fixing the source normal on a compact quadratic graph."""
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
import r939_separate_the_actual_ordered_ball_witnesses_by_compact_plateau_translations_and_finite_normal_preservation_at_critical_sources as ordered

core = ordered.core
area = ordered.area


class PairQuadratic(core.Quadratic):
    def __init__(self, C, normal, tangent, radius, source):
        super().__init__(4,C,normal,tangent,radius)
        self.source = np.asarray(source)
        self.inner2 = 25/64

    def read(self, X, order=2):
        delta = X-self.C
        q = np.sum(delta*delta,axis=1)/self.r**2
        t = np.clip((q-self.inner2)/(1-self.inner2),0.,1.)
        cut = 1-t**3*(10+t*(-15+6*t))
        a = (X-self.source)@self.v
        value = .5*cut*a*a
        if order==0:
            return (value,)
        cd = -30*t*t*(1-t)**2/(1-self.inner2)
        dcut = (2/self.r**2)*cd[:,None]*delta
        grad = (cut*a)[:,None]*self.v + (.5*a*a)[:,None]*dcut
        if order==1:
            return value,grad
        cdd = -60*t*(1-t)*(1-2*t)/(1-self.inner2)**2
        hcut = (2/self.r**2)*cd[:,None,None]*np.eye(3)+(4/self.r**4)*cdd[:,None,None]*delta[:,:,None]*delta[:,None,:]
        hess = cut[:,None,None]*np.outer(self.v,self.v)
        hess += a[:,None,None]*(self.v[None,:,None]*dcut[:,None,:]+dcut[:,:,None]*self.v[None,None,:])
        hess += (.5*a*a)[:,None,None]*hcut
        return value,grad,hess


def upper_norm(x):
    return core.upward_root(sum(Fraction(float(v))**2 for v in x))


def field_bound(f):
    r = Fraction(f.r)
    offset = core.upward_root(sum((Fraction(float(x))-Fraction(float(y)))**2 for x,y in zip(f.C,f.source)))
    s = r+offset
    return upper_norm(f.e)*upper_norm(f.v)**2*(s + Fraction(15,8)*s*s/(r*Fraction(39,64)))


def set_of_fields(rows,cover,op,radius_cap):
    ranked = sorted(((float(v),ii,j) for ii,row in enumerate(rows) for j,v in enumerate(row["loss"])),reverse=True)
    fs, records = [], []
    for _,ii,j in ranked:
        row=rows[ii]
        if not np.array_equal(row["left"][j],row["right"][j]):
            continue
        x,y,n = row["x"][j],row["z"][j],row["N"][j]
        n=n/np.linalg.norm(n)
        d=y-x
        C=(x+y)/2
        length=np.linalg.norm(d)
        R=min(radius_cap,2.9*length,.94*(C[2]-.05),cover.lower(C,radius_cap+.006)-.0015)
        if R<=0 or max(np.linalg.norm(x-C),np.linalg.norm(y-C))>=.618*R:
            continue
        signed=float(np.dot(d,n))
        vt=d-signed*n
        tangent2=float(np.dot(vt,vt))
        if tangent2<=1e-12 or tangent2>=op["work_radius"]**2:
            continue
        v=vt/np.sqrt(tangent2)
        if any(np.linalg.norm(f.C-C)<.10*min(f.r,R) and np.linalg.norm(f.source-x)<.08*min(f.r,R) and abs(v@f.v)>.97 for f in fs):
            continue
        f=PairQuadratic(C,n,v,R,x)
        hess_step=(row["sign"]*tangent2/(op["work_radius"]+np.sqrt(op["work_radius"]**2-tangent2))-signed)/(.5*tangent2)
        value,grad,_=f.read(np.stack((x,y)))
        actual=y+hess_step*value[1]*n
        residual=float(np.linalg.norm(actual-x-row["sign"]*op["work_radius"]*n)-op["work_radius"])
        if abs(value[0])+np.linalg.norm(grad[0])>2e-13 or abs(residual)>2e-11:
            raise ArithmeticError(("The exact anchored contact step changed",ii,j,residual))
        records.append(dict(layout=ii,pair=j,sign=int(row["sign"]),gap=float(row["loss"][j]),length=length,
                            radius=R,coefficient=hess_step,residual=residual))
        fs.append(f)
        if len(fs)==op["groups"]:break
    return fs,records


def basis_test():
    f=PairQuadratic(np.array([.014,.08,-.12]),np.array([.1,.2,.9]),np.array([.6,.8,0]),.23,np.array([-.03,.09,-.12]))
    X=np.array([f.source,f.C+np.array([.17,.045,.011]),f.C+np.array([.052,-.02,.037]),f.C+np.array([.26,0,0])])
    val,grad,H=f.read(X)
    delta=1e-6
    d=[];dd=[]
    for col in np.eye(3):
        vp,gp=f.read(X+delta*col,1);vm,gm=f.read(X-delta*col,1)
        d.append((vp-vm)/(2*delta));dd.append((gp-gm)/(2*delta))
    err=float(np.max(abs(grad-np.stack(d,axis=1))))
    second=float(np.max(abs(H-np.stack(dd,axis=2))))
    if err>1e-7 or second>2e-6 or np.max(abs(grad[0]))>1e-13 or np.max(abs(H[0]-np.outer(f.v,f.v)))>1e-13:
        raise ArithmeticError(("Shifted compact quadratic two-jet test failed",err,second))
    return err,second


def main(cfg,src,out):
    op=cfg["pair_quad"]
    start=time.perf_counter();log=[]
    def emit(tag,**fields):
        row=dict(tag=tag,seconds=time.perf_counter()-start,**fields)
        log.append(row)
        (out/"summary.json").write_text(json.dumps(log,allow_nan=False))
        print("REGISTERED_CHORD_QUADRATIC",tag,json.dumps(row,allow_nan=False),flush=True)
    emit("shifted_two_jet",errors=basis_test())
    for j in op["indices"]:
        hard=area.read(src,f"closed-shape-hard-{j}.npz")
        H=hard["X"],hard["N"]
        cover=ordered.hard_cover.Cover(H)
        D=[];M=[];states=[];refs=[]
        for k in range(6):
            d=area.read(src,f"ball-core-true-world-{j}-2-{k}.npz")
            m=area.read(src,f"ball-core-true-mesh-{j}-2-{k}.npz")
            ref=area.read(src,f"facewise-new-reference-closed-0-{k%2}.npz")
            d["pl_reference"]=area.pl(ref["X"],ref["F"])
            D.append(d);M.append(m);states.append(core.physical(d["W"],d["N"],d["reference_G"]))
            refs.append(dict(upper=ref["P1"],lower=ref["CR"]))
        with np.load(src/f"after-three-steps-ordered-pairs-{j}.npz") as saved:
            bb = np.array([saved[f"loss_{i}"].max() for i in range(16)])
        for step in range(op["steps"]):
            if bb.max()<=0:break
            rows=ordered.source_contacts(states,H,op["work_radius"],op["contacts_per_sign"])
            np.savez_compressed(out/f"chord-quadratic-working-pairs-{j}-{step}.npz",**{f"{key}_{i}":v for i,row in enumerate(rows) for key,v in row.items()})
            K=np.array([abs(p[0]["K"]).max() for p in states])
            G=np.array([abs(p[3]).max() for p in states])
            A=np.array([core.measured(d,m,p[4]) for d,m,p in zip(D,M,states)])
            S=np.array([max(m["ratios"]) for m in M])
            emit("base",index=j,step=step,ordered=bb.tolist(),curvature=K.tolist(),metric=G.tolist(),area=A.tolist())
            accepted=False
            for mode,cap in enumerate(op["widths"]):
                fields,reg=set_of_fields(rows,cover,op,cap)
                if not fields:continue
                owner=np.arange(len(fields));limits=[field_bound(f) for f in fields]
                proposal=dict(r=op["work_radius"],trust=op["trust"],preserved_normals=0)
                c,unused,pred=ordered.proposal(D,M,states,rows,fields,proposal,2,out,j,step*10+mode)
                emit("quadratics",index=j,step=step,width=cap,columns=reg,linear_drop=pred)
                directions=[]
                if c is not None:directions.append(("coupled",c))
                # Use the previously derived finite one-pair coefficients as independent proposals.
                # Duplicate reflected copies are removed in set_of_fields. Only try these on a failed coupled step.
                picked=np.zeros(len(fields))
                for i,row in enumerate(reg):
                    if row["gap"]<=0:continue
                    if any(picked[k] and np.linalg.norm(fields[k].C-fields[i].C)<fields[k].r+fields[i].r for k in range(i)):continue
                    picked[i]=np.clip(row["coefficient"],-op["trust"],op["trust"])
                if np.any(picked):directions.append(("separate_pairs",picked))
                for kind,c in directions:
                    for amp in op["amplitudes"]:
                        co=c*amp
                        L=sum(abs(Fraction(float(v)))*lv for v,lv in zip(co,limits))
                        if L>=1:continue
                        wn=[core.apply(d["W"],p[0]["N"],fields,owner,co) for d,p in zip(D,states)]
                        new=[core.physical(w,n,d["reference_G"]) for d,(w,n) in zip(D,wn)]
                        kv=np.array([abs(p[0]["K"]).max() for p in new]);gv=np.array([abs(p[3]).max() for p in new])
                        ok=np.all(kv<=np.maximum(K,1/op["r"])+.00025) and max(kv)<=max(K)+.000025 and np.all(gv<=G+.00018)
                        gap=av=sv=None
                        if ok:
                            points=[core.mesh_step(m,fields,owner,co) for m in M]
                            av=np.array([core.measured(d,dict(X=x[0],F=x[2]),p[4]) for d,x,p in zip(D,points,new)])
                            ok=np.all(abs(av)<=abs(A)+.000009)
                        if ok:
                            gap=core.contacts([p[0] for p in new],H,op["r"]).ravel()
                            ok=np.all(gap<=np.maximum(0.,bb+2e-8)) and gap.max()<bb.max()-max(1e-8,.004*bb.max())
                        if ok:
                            systems=ordered.old.middle.systems(points,refs,op["loads"])
                            sv=np.array([max(m["ratios"]) for m in systems])
                            ok=np.all(sv<=S+.00010) and max(sv)<=max(S)+.00008
                        def packed(v):return v.tolist() if v is not None else None
                        emit("trial",index=j,step=step,mode=mode,kind=kind,amplitude=amp,
                             lipschitz=float(L),metric=gv.tolist(),curvature=kv.tolist(),ordered=packed(gap),
                             area=packed(av),closed=packed(sv),accepted=bool(ok))
                        if not ok:continue
                        np.savez_compressed(out/f"accepted-true-chord-quadratic-{j}-{step}.npz",center=[f.C for f in fields],
                                            normal=[f.e for f in fields],source=[f.source for f in fields],tangent=[f.v for f in fields],
                                            radius=[f.r for f in fields],coeff=co,lower=str(1-L),index=j,time=cfg["times"][str(j)])
                        for k,(d,p,(w,n),m) in enumerate(zip(D,new,wn,systems)):
                            d.update(W=w,**{key:p[0][key] for key in ("G","II","K","N")})
                            np.savez_compressed(out/f"chord-quadratic-physical-world-{j}-{step}-{k}.npz",**{key:value for key,value in d.items() if key!="pl_reference"})
                            np.savez_compressed(out/f"chord-quadratic-physical-mesh-{j}-{step}-{k}.npz",**m)
                        states,M,bb=new,systems,gap
                        accepted=True;break
                    if accepted:break
                if accepted:break
            if not accepted:break
    emit("complete",accepted=[v.name for v in sorted(out.glob("accepted-true-chord-quadratic*.npz"))])


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
