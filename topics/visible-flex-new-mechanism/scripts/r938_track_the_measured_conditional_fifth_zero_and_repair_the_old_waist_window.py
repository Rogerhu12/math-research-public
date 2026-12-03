"""Track the measured fifth-projection crossing as an auxiliary scalar constraint.

Start only from the authentic opposite signs returned on one physical line.
A finite transverse scalar correction accompanies every new material. Two
new compact rates address the actual worst window and old one-fifth cut.
This is a floating material selection problem, not an exact fifth-order jet
while the cubic is unsolved, or a proof that any closed cap moves.
"""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import brentq, linprog
import r938_resume_the_released_core_from_its_actual_physical_joint_plan as ref

old=ref.old
local=ref.local
qjac=ref.qjac
number=ref.number
PARENT="232af5cefe815d08c4a2a4ca3c77c728015e2149bd837141f7491c784979c601"
TERMS={9:"72ef2f8aff68b172947b18698f2b0d9c53159d53a495649e2909378120518116",
       10:"09eaab91404a97534c204115ba72e5c4b5390e06f399baa39d522cf74b6512c2",
       13:"78a0125c4742e5e98513f4bc9167f44873b41a9135d33819fce86500138a3934"}
ROOT_TOL=.002


class Enriched:
    """Piecewise quintic columns plus optional true-window-localised rate columns."""
    def __init__(self,base,worst):
        self.floor=base.floor
        self.old_cut=base.old_cut
        self.nodes=base.nodes.copy()
        self.pulses=[]
        span=(base.old_cut-base.floor)*5
        final=base.blocks[-1][1]
        centers=[worst,base.old_cut]
        for i,m in enumerate(centers):
            # Station m lies halfway up the rising rate, where -rate'/2 acts
            # directly on the positive Gauss window. Its return is spread out.
            d=min((.072 if i==0 else .037)*span,.47*(m-base.floor),.085*(final-m))
            if d<=1e-9:continue
            self.pulses.append([m-d,m+d,m+2*d,m+(8 if i==0 else 11)*d])
        if not self.pulses:raise ValueError("No genuine interior window site available")
        self.pulses=np.asarray(self.pulses)
        self.n=base.n+len(self.pulses)
        self.blocks=[]
        self.gain=np.zeros(self.n)
        for a,b,w,cols in base.blocks:
            cut=np.unique(np.r_[a,self.pulses[(self.pulses>a+2e-14)&(self.pulses<b-2e-14)],b])
            for l,r in zip(cut,cut[1:]):
                x=Polynomial([(l-a)/(b-a),(r-l)/(b-a)])
                s=Polynomial([l,r-l])
                new=np.zeros((self.n,6))
                for j,cc in enumerate(cols):
                    h=Polynomial(cc)(x).coef;new[j,:len(h)]=h
                for j,(left,up,down,right) in enumerate(self.pulses,base.n):
                    mid=(l+r)/2
                    if left<mid<up: col=ref.STEP((s-left)/(up-left))
                    elif up<=mid<=down: col=Polynomial([1])
                    elif down<mid<right: col=1-ref.STEP((s-down)/(right-down))
                    else: continue
                    new[j,:len(col.coef)]=col.coef
                self.blocks.append((l,r,w(x),new))
                self.gain-=2*(r-l)*(new@(1/np.arange(1,7)))
        if max(abs(self.gain[:base.n]+base.nodes[2:]-base.nodes[:-2]))>3e-10:
            raise ValueError("Old physical gain identity failed after exact subpartitioning")

    def point(self,c):
        return ref.Material(self,c)

def resolved_rows(m,low,upper,tol,adjoint):
    """One dense path and exact variational moments on the full measured core."""
    n = m.family.n
    d = low["D0"]
    z = np.zeros(local.SIZE+2+3*n)
    z[0] = z[2] = z[local.SIZE+1] = 1.
    z[list(local.WAIST_COLUMNS)] = [low["waist4"],number(upper["waist"],3,6),
                                     number(upper["waist"],4,4)]
    paths = []
    for part in m.parts:
        l,r,w,q,*_ = part
        def field(t,z,q=q,part=part,width=r-l):
            y,v=z[:2]
            u,up=z[local.SIZE:local.SIZE+2]
            moments = (np.outer([y*y,y*u,u*u],qjac(part,t)).ravel()
                       if adjoint else np.zeros(3*n))
            return width*np.r_[local.forward_rhs(z[:local.SIZE],q(t),d),up,q(t)*u,moments]
        sol,z = old.solve(field,(0.,1.),z,tol)
        paths.append(sol)
    y,v = z[:2]
    u,up = z[local.SIZE:local.SIZE+2]
    xp = (y-v)/(y+v)
    drow = 2*((y*u-v*up)*z[local.SIZE+2:local.SIZE+2+n]
              -d*z[local.SIZE+2+n:local.SIZE+2+2*n])
    xrow = -2*z[local.SIZE+2:local.SIZE+2+n]/(y+v)**2
    vals=np.asarray(local.outputs(z[:local.SIZE],xp))
    audit = dict(d=d,x=xp,absolute_I=vals[3:].tolist(),independent_I=[low["I3"],upper["I5"]],
                 first_Robin=2*(z[2]+z[3]), A2=float(z[2]),
                 actual_polar_angle=low["regular_disk_angle"],
                 relative_d=abs(y*y-v*v-d)/(1+d),
                 relative_I=np.max(np.abs(vals[3:]-[low["I3"],upper["I5"]])/
                                          (1+np.abs([low["I3"],upper["I5"]]))),
                 subordinate_Robin=vals[:3].tolist())
    gap=np.abs(vals[3:]-[low["I3"],upper["I5"]])
    audit["independent_I_absolute_gap"]=gap.tolist()
    if audit["relative_d"]>1e-6 or gap[0]>1e-6*(1+abs(low["I3"])) or gap[1]>5e-4+1e-6*abs(upper["I5"]):
        raise ArithmeticError("Reduced exact-harmonic material disagrees with independent physical pole: "+str(audit))
    if not adjoint:
        return paths,drow,xrow,None,audit
    # x enters only the true spherical boundary evaluation. Coefficient
    # conjugation in the real polynomial recursion exchanges exponents only.
    px=np.imag(np.asarray(local.outputs(z[:local.SIZE],xp+1j*1e-25)))/1e-25
    L=local.jacobian(lambda h:local.outputs(h,xp),z[:local.SIZE])
    end=np.r_[L.ravel(),np.zeros(5),np.zeros(5*n)]
    for i in reversed(range(len(m.parts))):
        part=m.parts[i]
        l,r,w,q,*_=part
        def rhs(t,A,i=i,part=part,q=q,width=r-l):
            base=paths[i](t)[:local.SIZE]
            lam=A[:5*local.SIZE].reshape(5,local.SIZE)
            vq=q(t)
            fx=local.jacobian(lambda h:local.forward_rhs(h,vq,d),base)
            fd=np.imag(np.asarray(local.forward_rhs(base,vq,d+1j*1e-25)))/1e-25
            fq=(np.asarray(local.forward_rhs(base,1.,d))-
                np.asarray(local.forward_rhs(base,0.,d)))
            return -width*np.r_[(lam@fx).ravel(),lam@fd,np.outer(lam@fq,qjac(part,t)).ravel()]
        _,end=old.solve(rhs,(1.,0.),end,tol)
    left=end[:5*local.SIZE].reshape(5,local.SIZE)
    jd=end[5*local.SIZE:5*local.SIZE+5]
    frozen=end[5*local.SIZE+5:].reshape(5,n)
    total=frozen+np.outer(px,xrow)+np.outer(jd,drow)
    waist=left[:,local.WAIST_COLUMNS]
    schur=np.linalg.solve(waist[:3].T,waist[3:].T).T
    eliminate=lambda A:A[3:]-schur@A[:3]
    Ji=eliminate(total)
    audit.update(psi_x=px.tolist(),integrated_field_d=jd.tolist(),
                 Dgradient=drow.tolist(),xgradient=xrow.tolist(),
                 waist_matrix=waist.tolist(),q_only_rows=eliminate(frozen).tolist(),
                 released_I_rows=Ji.tolist())
    diag=np.diag(waist[:3]);expect=np.array([low["H4"],low["H6"],low["H4"]])
    if np.max(abs(diag-expect)/(1+abs(expect)))>1e-6:
        raise ArithmeticError("True three separate waist denominators disagree")
    return paths,drow,xrow,Ji,audit



def lp_step(values,Ji,gain,A2,geom,geom_diff,transverse):
    """At a positive sampled window prioritize crossing it on the true fifth level set.
    After passage keep all sampled inequalities and reduce the physical cubic.
    """
    rad,dr,kap,dk,W,dW=geom_diff;n=len(gain)
    R32=-values[0]/A2
    row_R32=-Ji[0]/A2-R32*gain
    dw0=float(max(W));positive=dw0>0.
    A=[];rhs=[]
    def add(V,ar=0.,ak=0.,pay=0.,cost=0.,bound=0.):
        V=np.atleast_2d(V);sz=len(V)
        A.append(np.column_stack((V,*[np.broadcast_to(i,sz) for i in (ar,ak,pay,cost)])))
        rhs.append(np.broadcast_to(bound,sz))
    for v,j in [(values[0],Ji[0]),(R32,row_R32)]:
        a=max(abs(v),.05)
        earn=.025 if positive else 1.
        add(j/a,pay=earn,bound=1-v/a);add(-j/a,pay=earn,bound=1+v/a)
    add(dW,pay=dw0+.002 if positive else 0.,bound=max(0.,dw0)-W)
    r0=max(rad);k0=max(kap);zero=np.zeros(n)
    add(dr/r0,ar=-1.,bound=1-rad/r0)
    add(dk/k0,ak=-1.,bound=1-kap/k0)
    add(zero,ar=1.,ak=1.,bound=2*(np.sqrt(.998/(2*r0*k0/10))-1))
    add(zero,ar=1.,bound=2.38/(2*r0)-1)
    add(np.eye(n),cost=-1.);add(-np.eye(n),cost=-1.)
    # The predictor is tangent to the fifth-level set; the true physical
    # scalar is re-solved nonlinearly afterwards, without using the LP value.
    hdiag=float(Ji[1]@transverse)
    if abs(hdiag)<2.:raise ArithmeticError("Measured transverse derivative too small for this chart")
    eq=np.r_[Ji[1]/abs(hdiag),np.zeros(4)][None,:]
    box=[(-1.4,1.4)]*n+[(-.16,.2),(-.16,.25),(0,1.),(0,1.4)]
    A=np.vstack(A);rhs=np.concatenate(rhs)
    def go(c,b):return linprog(c,A_ub=A,b_ub=rhs,A_eq=eq,b_eq=[0],bounds=b,method="highs")
    first=go(np.r_[np.zeros(n+2),-1,0],box)
    if not first.success:raise ArithmeticError(first.message)
    best=float(first.x[-2]);box[-2]=(.83*best,1.)
    second=go(np.r_[np.zeros(n+3),1],box)
    if not second.success:raise ArithmeticError(second.message)
    step=second.x[:n]
    return step,dict(mode="window" if positive else "physical cubic",best_fraction=best,
        chosen_fraction=float(second.x[-2]),max_rate=float(second.x[-1]),transverse_fifth=hdiag,
        predicted_cubic=float(values[0]+Ji[0]@step),predicted_R32=float(R32+row_R32@step),
        predicted_fifth_tangent=float(Ji[1]@step),predicted_window=float(np.max(W+dW@step)),
        zero_surface_rank=np.linalg.svd(np.stack((Ji[0]/max(1.,abs(values[0])),Ji[1]/abs(hdiag))),compute_uv=False).tolist())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("signed","state","leaf","new","parent","bundle","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    parser.add_argument("--steps",type=int,default=4)
    args=parser.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.perf_counter_ns();doc=dict(status="entered",samples=[],accepted=[],iterations=[],prior_fits_repeated=0,
        scope="The fitted fifth is conditional until the cubic and the other genuine pole equations hold. All geometry and waist windows are sampled.")
    def save():
        doc["elapsed_ns"]=time.perf_counter_ns()-tic
        tmp=out/"partial.json";tmp.write_text(ref.encoded(doc)+"\n");tmp.replace(out/"summary.json")
    def snap(tag,**arrays):
        dest=out/(tag+".npz");tmp=out/(tag+".partial.npz")
        np.savez_compressed(tmp,**arrays);tmp.replace(dest)
        return dict(name=dest.name,sha256=old.sha(dest),bytes=dest.stat().st_size)
    def put(tag,value):
        f=out/(tag+".json");tmp=f.with_suffix(".tmp");tmp.write_text(ref.encoded(value)+"\n");tmp.replace(f)
        return dict(name=f.name,bytes=f.stat().st_size,sha256=old.sha(f))
    save();oldH=ref.ports.WAIST
    try:
        ref.ports.WAIST=ref.HEIGHT
        ref.authenticated(args.parent,PARENT);parent=json.loads(args.parent.read_bytes())
        if parent["accepted_count"]!=5 or len(parent["trials"])!=13:raise ValueError("Wrong official five-step return")
        cc={};known={};coarse={}
        spec0=ref.local.fixed_case(args.signed,args.state,ref.old.SIGNED,"2336")
        base=ref.Family(ref.old.Restored(spec0,args.leaf,args.new))
        site=parent["trials"][12]["frozen"]["geometry"]["max_excess_s"]
        fam=Enriched(base,site)
        for idx in (9,10,13):
            item=parent["trials"][idx-1]
            path=args.bundle/item["state"]["name"];ref.authenticated(path,TERMS[idx])
            if item["state"]["sha256"]!=TERMS[idx]:raise ValueError("State identity")
            with np.load(path,allow_pickle=False) as f:
                if f["material"].item()!=ref.old.NEW or float(f["waist_halfheight"])!=ref.HEIGHT or not np.array_equal(f["nodes"],base.nodes):
                    raise ValueError("Different underlying material nodes")
                cc[idx]=np.r_[f["coefficients"],np.zeros(len(fam.pulses))]
            for stage in ("trial","frozen"):
                if stage not in item:continue
                fields={}
                for k,mark in item[stage]["fields"].items():
                    path=args.bundle/mark["name"];ref.authenticated(path,mark["sha256"])
                    if path.stat().st_size!=mark["bytes"]:raise ValueError("Archived harmonic size")
                    fields[k]=json.loads(path.read_bytes())
                rec=(fields["lower"],fields["upper"])
                if not np.array_equal(ref.objectives(*rec),item[stage]["four"]):
                    raise ValueError("Returned physical endpoint harmonics differ")
                if stage=="trial":coarse[idx]=rec
                else:known[idx]=rec
        left,right=cc[10],cc[9];h=right-left
        if not (coarse[10][1]["I5"]<0<coarse[9][1]["I5"]):raise ValueError("Stored conditional signs missing")
        doc.update(pulse_supports=fam.pulses.tolist(),old_nodes=fam.nodes.tolist(),actual_worst_s=site,
                   previous_physical_terminal=parent["trials"][12]["frozen"]["four"],
                   measured_bracket={"left":coarse[10][1]["I5"],"right":coarse[9][1]["I5"]})
        save();cache={}
        for i in (9,10,13):
            cache[(cc[i].tobytes(),"trial")]=coarse[i]
            if i in known:cache[(cc[i].tobytes(),"frozen")]=known[i]
        def field(c,stage,purpose):
            key=(c.tobytes(),stage)
            if key in cache:return cache[key]
            idx=len(doc["samples"])+1;tag=f"pole-{idx:03d}"
            item=dict(stage=stage,purpose=purpose,state=snap(tag,coefficients=c,old_nodes=fam.nodes,pulse_supports=fam.pulses))
            doc["samples"].append(item);save()
            tol,nangles=(1.2e-11,56) if stage=="trial" else (1.5e-12,80)
            def writer(k,v):
                item[k]=put(tag+"-"+k,v);save()
            ans=ref.measured(fam.point(c),tol,nangles,writer)
            item["four"]=ref.objectives(*ans).tolist();cache[key]=ans;save()
            return ans
        def physical(c,stage,purpose,adj=False):
            low,high=field(c,stage,purpose);m=fam.point(c)
            tol,nn=(1.2e-11,79) if stage=="trial" else (1.5e-12,149)
            paths,dd,dx,Ji,audit=resolved_rows(m,low,high,tol,adj)
            geom,gd=ref.geometry(m,paths,low["D0"],dd,nn)
            vals=ref.objectives(low,high)
            good=bool(max(low["kappa_D_over_10"],geom["thickness_product"])<.999 and
                      max(low["Dsample"],geom["D"])<2.38 and abs(low["H2"])<2e-7*(1+abs(low["A2"])))
            return dict(four=vals.tolist(),geometry=geom,A2=low["A2"],H2=low["H2"],
                        x=audit["x"],d=audit["d"],read_gap=audit["independent_I_absolute_gap"],physical_gates=good),Ji,gd
        def zero_on(basec,direction,stage,label,end_values=None,center=0.,limit=.70):
            # Each evaluated coefficient is snapshotted before its genuine pole solve.
            memo={}
            if end_values is not None:memo.update(end_values)
            def f(t):
                t=float(t)
                if t not in memo:memo[t]=float(field(basec+t*direction,stage,label)[1]["I5"])
                return memo[t]
            if end_values is None:
                f(center)
                for width in (.02,.06,.18,.45,limit):
                    for v in (center-width,center+width):
                        if abs(v)<=limit+1e-12:f(v)
                    ordered=sorted(memo)
                    pairs=[(a,b) for a,b in zip(ordered,ordered[1:]) if memo[a]*memo[b]<=0]
                    if pairs:break
            else:
                ordered=sorted(memo)
                pairs=[(a,b) for a,b in zip(ordered,ordered[1:]) if memo[a]*memo[b]<=0]
            if not pairs:raise ArithmeticError("No conditional-fifth sign bracket on permitted transverse segment")
            a,b=min(pairs,key=lambda z:abs((z[0]+z[1])/2-center))
            root=float(brentq(f,a,b,xtol=3e-10,rtol=1e-12,maxiter=24))
            c=basec+root*direction;value=float(field(c,stage,label)[1]["I5"])
            if abs(value)>ROOT_TOL:raise ArithmeticError("Physical fifth corrector insufficient: "+str(value))
            return c,dict(alpha=root,bracket=[a,b],fifth=value,total_f_samples=len(memo))
        init,proof=zero_on(left,h,"trial","stored crossing",{0.:coarse[10][1]["I5"],1.:coarse[9][1]["I5"]},.30,1.)
        check,_,_=physical(init,"frozen","independent initial crossing")
        if abs(check["four"][1])>ROOT_TOL:
            init,pc=zero_on(init,h,"frozen","refine initial physical crossing");proof["refinement"]=pc
            check,_,_=physical(init,"frozen","checked initial crossing")
        ccheck,_,_=physical(init,"trial","second reading of the same initial crossing")
        doc["initial_auxiliary_zero"]=dict(root=proof,physical=check,trial=ccheck,state=snap("initial-fifth-zero",coefficients=init,old_nodes=fam.nodes,pulse_supports=fam.pulses));save()
        if not (check["physical_gates"] and ccheck["physical_gates"] and max(abs(check["four"][1]),abs(ccheck["four"][1]))<=ROOT_TOL):raise ArithmeticError("Initial crossing loses the two-precision geometry or fifth gate")
        c=init;prev=check
        for it in range(args.steps):
            at,Ji,gd=physical(c,"frozen","current auxiliary zero",True)
            vals=np.asarray(at["four"])
            dp,model=lp_step(vals,Ji,fam.gain,at["A2"],at["geometry"],gd,h)
            row=dict(iteration=it,model=model,adjoint=snap(f"aux-tangent-{it}",controls=c,Ji=Ji,
                dlogA2=fam.gain,transverse=h,pulse_supports=fam.pulses,old_nodes=fam.nodes,predictor=dp),tries=[])
            doc["iterations"].append(row);save()
            if model["best_fraction"]<1e-4:doc["stop_reason"]="No productive local tangent plan";break
            accepted=False
            for frac in (1.,.5,.25,.125,.0625):
                item=dict(fraction=frac);row["tries"].append(item);save()
                try:
                    guess=c+frac*dp
                    cand,root=zero_on(guess,h,"trial",f"step {it} at {frac}")
                    item["root"]=root
                    previous=np.asarray(prev["four"]);W0=prev["geometry"]["max_old_waist_weak_excess"]
                    for stage in ("trial","frozen"):
                        acct,_,_=physical(cand,stage,"reconstructed fifth-level candidate")
                        if abs(acct["four"][1])>ROOT_TOL and stage=="frozen":
                            cand,refined=zero_on(cand,h,"frozen","independent stage recorrection")
                            item["frozen_recorrection"]=refined
                            redo,_,_=physical(cand,"trial","same corrected material at the original precision")
                            nw=np.asarray(redo["four"]);rw=redo["geometry"]["max_old_waist_weak_excess"]
                            wok=bool(rw<max(W0*(1-1e-3),0) if W0>0 else rw<=0)
                            same_ok=bool(redo["physical_gates"] and max(abs(nw[1]),abs(nw[3])*redo["A2"])<=ROOT_TOL and
                                         all(abs(nw[i])<=(1-1e-4)*abs(previous[i]) for i in (0,2)) and wok)
                            item["trial_after_frozen_recorrection"]=dict(physical=redo,passed=same_ok);save()
                            if not same_ok:break
                            acct,_,_=physical(cand,"frozen","verified fifth-level candidate")
                        now=np.asarray(acct["four"]);W=acct["geometry"]["max_old_waist_weak_excess"]
                        cubic=bool(all(abs(now[i])<=(1-1e-4)*abs(previous[i]) for i in (0,2)))
                        window=bool(W<max(W0*(1-1e-3),0) if W0>0 else W<=0)
                        passed=bool(acct["physical_gates"] and max(abs(now[1]),abs(now[3])*acct["A2"])<=ROOT_TOL and cubic and window)
                        item[stage]=dict(physical=acct,passed=passed);save()
                        if not passed:break
                        if stage=="frozen":
                            prev=acct;c=cand.copy();accepted=True
                            mark=snap(f"accepted-zero-{it}",coefficients=c,old_nodes=fam.nodes,pulse_supports=fam.pulses)
                            item["state"]=mark;doc["accepted"].append(dict(iteration=it,state=mark,physical=acct));save()
                    if accepted:break
                except (ArithmeticError,ValueError,FloatingPointError,np.linalg.LinAlgError) as exc:
                    item["stop"]=repr(exc);save()
            if not accepted:doc["stop_reason"]="No reconstructed finite fifth-level step passed cubic, window and geometry";break
        doc["status"]="measured conditional fifth-level continuation";save()
    except Exception as exc:
        doc.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise
    finally:
        ref.ports.WAIST=oldH


if __name__=="__main__":
    main()
