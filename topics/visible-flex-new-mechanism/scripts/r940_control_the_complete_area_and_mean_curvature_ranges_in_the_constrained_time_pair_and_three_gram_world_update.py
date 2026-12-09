"""Take a true physical update with two free global integral values and both metric extrema."""
from fractions import Fraction as Q
from inspect import getsource
from textwrap import dedent
from pathlib import Path
from types import SimpleNamespace
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import clarabel
import r940_minimize_the_actual_all_time_pair_metric_distortion_and_full_registered_tensor_together_after_the_accepted_world_step as pair

first=pair.first;field=pair.field;base=pair.base
OUT="joint-real-world-wide-integral-range-and-complete-time-pair-step-on-the-returned-material-torus"
class JointPressure(first.pressure.IntegralPressure):
    retain_global_differentials=True
    def solve(self,c,**kw):
        model=self.model;A=kw["A_ub"].tocsc();b=np.asarray(kw["b_ub"]);n=len(c)
        bounds=kw["bounds"];nw=model.nw;nc=n-2
        # Four free auxiliaries give the log central values and half ranges.
        # A fifth may only repay an already existing margin deficit at old geometry rows.
        aep=np.asarray(A.getcol(n-1).todense()).ravel();arc=np.asarray(A.getcol(n-2).todense()).ravel()
        geom=np.flatnonzero((abs(aep)<1e-12)&(arc>0))
        geomcol=np.zeros(len(b));geomcol[geom]=-1.
        A0=sparse.hstack((A,sparse.csc_matrix((len(b),4)),sparse.csc_matrix(geomcol[:,None])),format="csc")
        lm=np.log(self.measured_integrals);cent=(lm.max(0)+lm.min(0))/2;old=np.ptp(lm,axis=0)/2
        Arows=[A0];rhs=[b];massids=[];mark=len(b)
        for j in range(2):
            rd=sparse.hstack((sparse.csc_matrix(self.integral_rows[:,j,:]),sparse.csc_matrix((len(lm),n-nw))),format="csc")
            for sg in (-1,1):
                C=np.zeros((len(lm),5));C[:,j]=-sg;C[:,2+j]=-1
                Arows.append(sparse.hstack((sg*rd,sparse.csc_matrix(C)),format="csc"))
                bb=-sg*(lm[:,j]-cent[j]);rhs.append(bb);ids=np.argsort(bb)[:min(100,len(bb))]
                massids.extend((mark+ids[np.unique(np.linspace(0,len(ids)-1,12).astype(int))]).tolist());mark+=len(bb)
        AA=sparse.vstack(Arows,format="csc");bb=np.concatenate(rhs)
        short=max(0.,-float(b[geom].min()))
        up=np.r_[[x[1] for x in bounds],.08,.08,old+1e-8,short+2e-8]
        lo=np.r_[[x[0] for x in bounds],-.08,-.08,0.,0.,0.]
        # The old spectral epigraph and both old integral spans remain feasible.
        I=sparse.eye(n+5,format="csc");combined=sparse.vstack((AA,I,-I),format="csc");bound=np.r_[bb,up,-lo]
        zero=np.zeros(n+5);zero[n-1]=-b[aep<-.5].min()+1e-8;zero[n+2:n+4]=old;zero[-1]=short
        if np.max(combined@zero-bound)>1e-7:raise ArithmeticError("unperturbed joint global envelope is infeasible")
        def select(ids,cnt):
            if not len(ids):return []
            best=ids[np.argsort(b[ids])][:min(len(ids),400)]
            return best[np.unique(np.r_[np.arange(min(5,len(best))),np.linspace(0,len(best)-1,min(cnt,len(best))).astype(int)])]
        metric=np.flatnonzero(aep<-.5);paircap=np.flatnonzero((abs(aep)<1e-12)&(abs(arc)<1e-12)&(b<.25))
        ids=np.unique(np.r_[select(metric,45),select(geom,45),select(paircap,35),massids]).astype(int)
        R=np.column_stack((AA[ids,:nc].toarray().T,self.gradient[:nc]))
        fac=splu(self.P[:nc,:nc].tocsc());Y=fac.solve(R)
        G=(R.T@Y+Y.T@R)/2;ev,U=np.linalg.eigh(G);keep=ev>max(1e-12,ev[-1]*3e-11)
        V=Y@(U[:,keep]/np.sqrt(ev[keep]));S=np.zeros((n+5,V.shape[1]+7))
        S[:nc,:-7]=V;S[nc:,-7:]=np.eye(7)
        obj=np.r_[c+self.gradient,0.,0.,1.4,.9,18.]
        diag=np.r_[np.ones(V.shape[1]),self.P.diagonal()[-2:],np.full(5,1e-7)]
        st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=130;st.time_limit=180
        sol=clarabel.DefaultSolver(sparse.diags(diag,format="csc"),S.T@obj,sparse.csc_matrix(combined@S),bound,
                   [clarabel.NonnegativeConeT(len(bound))],st).solve()
        if sol.x is None:return SimpleNamespace(x=None,status=2,message=str(sol.status))
        x=S@np.asarray(sol.x);err=np.max(combined@x-bound)
        if not np.isfinite(err) or err>2e-6:return SimpleNamespace(x=None,status=3,message=str(sol.status))
        info=dict(status=str(sol.status),basis=V.shape[1],rows=len(bound),baseline_log_half_ranges=old.tolist(),
           predicted_log_half_ranges=x[n+2:n+4].tolist(),physical_reserve_slack=float(x[-1]),old_reserve_slack=short,linear_residual=float(err))
        print("JOINT TRUE GLOBAL-ROW PRIMAL",info,flush=True);self.report["last_primal"]=info
        return SimpleNamespace(x=x[:n],status=0,message=str(info))

def spans(w,q):
    vals=np.asarray([field.global_field.moments(i,q)[:2] for i in w])
    if min(vals.min(0))<=0:raise ArithmeticError("new physical integrals have inconsistent orientation")
    return np.ptp(np.log(vals),axis=0)/2

def main():
    # The parent material change holds all images and both marks. Its completion is required.
    material_prefix="actual-positive-material-return-with-all-time-pair-and-held-world-torus-prices"
    contact_prefix="true-off-grid-physical-and-temporal-pair-contacts-on-the-new-complete-gaussian-torus"
    mbase=Path("fresh-material")/material_prefix;ibase=Path("fresh-contact")/contact_prefix
    mr=json.loads(mbase.with_suffix(".json").read_text());ir=json.loads(ibase.with_suffix(".json").read_text())
    if not mr["complete"] or not ir["complete"]:raise ValueError("the joint parent did not finish")
    path=(mbase if mr["accepted"] else ibase).with_suffix(".npz")
    with np.load(path) as f:w,h,z,t,knots=[f[k] for k in ("final_six","final_common_two","material","phases","real_knot_times")]
    ep=ir["directed_endpoint"].copy()
    [proof]=Path("true-gaussian").glob("*.json");strong=json.loads(proof.read_text())
    if strong["physical_update_runs"]!=[48274102493,48279781125,48281844062] or not strong["complete"]:raise ValueError("incorrect directed parent")
    ep["D0_upper"]=str(min(Q(ep["D0_upper"]),Q(strong["D0_upper"])))
    for key in ("image_lower","material_lower"):ep[key]=str(max(Q(ep[key]),Q(strong[key])))
    def parent():
        return dict(accepted=1),w,h,z,t,knots,dict(diameter_upper=ep["D0_upper"],material_lower=ep["material_lower"],image_lower=ep["image_lower"])
    fresh=dict(first.__dict__,source=parent,pressure=SimpleNamespace(IntegralPressure=JointPressure))
    # Keep the previously checked ray, focal and opposite-foot Jacobians. Change only
    # the genuinely new global integral rows and the actual acceptance criteria.
    from types import SimpleNamespace as Scope
    src=dedent(getsource(pair.main))
    scope=dict(pair.__dict__,OUT=OUT,first=Scope(**fresh),spans=spans)
    subs=[
      ('def main():','def run_joint():'),
      ('exec(src,scope)','scope["allowed_reserve"]=lambda:objective.report.get("last_primal",{}).get("physical_reserve_slack",0.)\n    src=src.replace("if maxgap>2e-6:return None,info","if maxgap>2e-6+allowed_reserve():return None,info")\n    exec(src,scope)'),
      ('objective=first.pressure.IntegralPressure(model);','qvol=field.global_field.weights(z);origspan=spans(W,qvol);\n    objective=first.pressure.IntegralPressure(model);'),
      ('baseline=base.stats(lr,fc,o,x)','baseline=base.stats(lr,fc,o,x);oldviolation=max(0.,max(baseline[g] for g in ("focal","rolling","opposite"))-1)'),
      ('integrated=objective.report,history=[]','integrated=objective.report,initial_log_half_ranges=origspan.tolist(),history=[]'),
      ('oldray=ray_cost(y,exact);','newspan=spans(y,qvol);newviolation=max(0.,max(val[g] for g in ("focal","rolling","opposite"))-1);\n            oldray=ray_cost(y,exact);'),
      ('macro=cert["display"])','macro=cert["display"],log_integral_half_ranges=newspan.tolist())'),
      ('if max(val[g] for g in ("focal","rolling","opposite"))<=1 and val["peak"]<baseline["peak"]-2e-7 and oldray.max()<gap.max()-2e-7:',
       'if (oldviolation<=0 and newviolation<=0 and np.all(newspan<origspan-1e-8) and val["peak"]<baseline["peak"]-2e-7 and oldray.max()<gap.max()-2e-7) or (oldviolation>0 and newviolation<oldviolation-1e-6 and val["peak"]<=baseline["peak"]+.001 and oldray.max()<=gap.max()+.001):'),
      ('if other[0].max()<gap.max()-2e-7:', 'if other[0].max()<gap.max()-2e-7 or (oldviolation>0 and other[0].max()<gap.max()+.001):'),
      ('score=val["peak"]+float(other[0].max())','score=100*newviolation+val["peak"]+float(other[0].max())+newspan.sum()')]
    for a,b in subs:
        if a==b:continue
        if src.count(a)!=1:raise RuntimeError(("parent source mismatch",a))
        src=src.replace(a,b)
    exec(src,scope);scope["run_joint"]()
if __name__=="__main__":main()
