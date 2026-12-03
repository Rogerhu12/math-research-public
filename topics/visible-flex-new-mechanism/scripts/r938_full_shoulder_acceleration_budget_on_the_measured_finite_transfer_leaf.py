"""Physical acceleration-budget maximin on the whole first shoulder of the restored finite leaf.

Only the tangent problem is solved. The two outputs and the three exterior
moments use the new finite material, the exact finite waist eliminations, and
a common full-support acceleration control. The dual is a numerical
quadrature reading; no interval claim is made for the continuum optimum.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.optimize import linprog

import r938_actual_microstep_on_the_five_frozen_full_transfer_shoulder_windows as micro

local = micro.local
SIGNED = micro.SIGNED
ORIGINAL = micro.STATE
LEAF = "5139b35847d2eaead02153a684760bd2b21df2e610b07066f9f7dfd1b9bc0dbe"
NEW = "7d84287f2bac3730b460e9561ba330047da70c9d1c76c214f0f2691d1de65e7c"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def solve(fn, span, initial, tol):
    sol = solve_ivp(fn, span, initial, method="DOP853", rtol=tol, atol=.003*tol,
                    dense_output=True, max_step=.10)
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol.sol, sol.y[:, -1]


class Restored:
    values = micro.Shoulder.values
    qpair = micro.Shoulder.qpair

    def __init__(self, original, leaf, npz):
        if sha(leaf) != LEAF or sha(npz) != NEW:
            raise ValueError("The first finite leaf receipt or checkpoint differs")
        doc = json.loads(Path(leaf).read_bytes())
        if doc["base_state_sha256"] != ORIGINAL or doc["signed_sha256"] != SIGNED:
            raise ValueError("The signed parent identity differs")
        row, = [r for r in doc["attempts"] if r.get("checkpoint",{}).get("sha256") == NEW]
        if not row["resolution_comparison"]["both_functionals_decrease_at_two_tolerances"]:
            raise ValueError("The selected physical row was incomplete")
        self.low = row["independent_short_initial_material"]
        self.high = row["independent_complete_upper"]
        self.material = local.signed.Material(original["parameters"])
        self.old = np.asarray(original["fixed_controls"])
        self.base = self.material.scalar(self.old)
        with np.load(npz,allow_pickle=False) as z:
            checks = [np.array_equal(z["parameters"],original["parameters"]),
                      np.array_equal(z["base_controls"],self.old),
                      np.array_equal(z["amplitudes"],row["amplitudes"]),
                      z["original_sha256"].item()==ORIGINAL, z["adjoint_sha256"].item()==micro.ADJOINT,
                      float(z["waist_halfheight"])==.005, float(z["theta"])==row["theta"]]
            if not all(checks):
                raise ValueError("The restored material labels or coefficients differ")
            self.centers = z["centers"].copy()
            self.radii = z["radii"].copy()
            self.actual = z["amplitudes"].copy()
        self.left,self.right = self.material.ends[1:3]
        if not (np.all(self.centers-self.radii>self.left)
                and np.all(self.centers+self.radii<self.right)):
            raise ValueError("Stored controls leave the original material shoulder")
        self.blocks=[]
        at=0.
        for _,cf in self.base.blocks:
            width=cf(.5)[0]
            left,right=at,at+width
            cuts=np.r_[left,right,self.centers-self.radii,self.centers+self.radii]
            cuts=np.unique(cuts[(cuts>=left)&(cuts<=right)])
            for a,b in zip(cuts[:-1],cuts[1:]):
                active=np.any(abs((a+b)*.5-self.centers)<self.radii)
                self.blocks.append((a,b,left,width,cf,active))
            at=right
        self.ix=[j for j,bb in enumerate(self.blocks) if self.left<(bb[0]+bb[1])*.5<self.right]
        if abs(self.blocks[self.ix[0]][0]-self.left)+abs(self.blocks[self.ix[-1]][1]-self.right)>1e-13:
            raise ValueError("The dense physical blocks disagree with both actual shoulder ends")

    def q(self, block, t):
        q,dq=self.qpair(block,t,1.,self.actual)
        return q+dq


class Kernels:
    def __init__(self,mat,tol):
        self.mat=mat
        self.anc=[]
        self.adj=[None]*len(mat.blocks)
        self.prim={}
        d=float(mat.low["D0"])
        self.d=d
        y=np.zeros(local.SIZE+2)
        y[0]=y[2]=y[-1]=1.
        y[list(local.WAIST_COLUMNS)]=[mat.low["waist4"],mat.high["waist"]["3"]["6"],mat.high["waist"]["4"]["4"]]
        for block in mat.blocks:
            width=block[1]-block[0]
            def rhs(t,z,bb=block,w=width):
                q=mat.q(bb,t)
                return w*np.r_[local.forward_rhs(z[:local.SIZE],q,d),z[-1],q*z[-2]]
            sol,y=solve(rhs,(0.,1.),y,tol)
            self.anc.append(sol)
        Y,V,a,b=y[:4]
        polar_x=(Y-V)/(Y+V)
        endpoint=np.asarray(local.outputs(y[:local.SIZE],polar_x))
        self.obj=np.array([mat.low["I3"],mat.high["I5"]])
        if min(self.obj)<=0:
            raise ValueError("Both measured functionals must be positive for this signed normalization")
        audit=dict(paired_outputs=endpoint.tolist(),official_outputs=self.obj.tolist(),
                   H2=2*(a+b),relative_d_error=abs(Y*Y-V*V-d)/(1+abs(d)))
        if (max(abs(endpoint[-2:]-self.obj)/(1+abs(self.obj)))>1e-7
                or abs(a-mat.low["A2"])/(1+abs(a))>1e-7
                or audit["relative_d_error"]>1e-9):
            raise ArithmeticError("The new physical trajectory does not reproduce its saved absolute outputs: "+str(audit))
        L=local.jacobian(lambda z:local.outputs(z,polar_x),y[:local.SIZE])
        for i in reversed(range(len(mat.blocks))):
            block=mat.blocks[i]
            def rhs(t,lam,i=i,bb=block):
                z=self.anc[i](t)[:local.SIZE]
                q=mat.q(bb,t)
                dz=local.jacobian(lambda v:local.forward_rhs(v,q,d),z)
                return (-(bb[1]-bb[0])*lam.reshape(5,local.SIZE)@dz).ravel()
            sol,last=solve(rhs,(1.,0.),L.ravel(),tol)
            self.adj[i]=sol
            L=last.reshape(5,local.SIZE)
        cc=L[:3,local.WAIST_COLUMNS]
        expected=np.tril(cc,-1)+np.diag([mat.low["H4"],mat.low["H6"],mat.low["H4"]])
        audit["subordinate_waist_error"]=float(np.max(abs(cc-expected)/(1+abs(expected))))
        if audit["subordinate_waist_error"]>5e-6:
            raise ArithmeticError("The true three subordinate waist columns were not recovered")
        self.elim=np.linalg.solve(cc.T,L[3:,local.WAIST_COLUMNS].T).T
        carry=np.zeros(5)
        for i in reversed(mat.ix):
            bb=mat.blocks[i]
            def rhs(t,unused,i=i,w=bb[1]-bb[0]):
                P,omega=self.weak(i,t)
                return -w*P*omega
            sol,carry=solve(rhs,(1.,0.),carry,tol)
            self.prim[i]=sol
        self.starts=np.array([mat.blocks[i][0] for i in mat.ix])
        audit["left_primitive"]=carry.tolist()
        self.audit=audit

    def weak(self,i,t):
        y=self.anc[i](t)
        z=y[:local.SIZE]
        Y,_,a,b=z[:4]
        U=y[-2]
        lam=self.adj[i](t).reshape(5,local.SIZE)
        rows=lam[3:]-self.elim@lam[:3]
        f=np.array(local.forward_rhs(z,1.,self.d))-np.array(local.forward_rhs(z,0.,self.d))
        if a<=0:
            raise ArithmeticError("The recovered first field vanishes inside the selected shoulder")
        return np.r_[Y*Y,Y*U,U*U,rows@f],-b/a

    def __call__(self,s):
        j=np.clip(np.searchsorted(self.starts,s,side="right")-1,0,len(self.starts)-1)
        i=self.mat.ix[j]
        bb=self.mat.blocks[i]
        t=np.clip((s-bb[0])/(bb[1]-bb[0]),0.,1.)
        P,_=self.weak(i,t)
        K=P/4-self.prim[i](t)
        x=(s-self.mat.left)/(self.mat.right-self.mat.left)
        return np.r_[1.,2*x-1,K[:3],-K[3:]/self.obj]


def quadrature(kernel,cells,order):
    n=len(cells)-1
    nodes,weights=leggauss(order)
    xx=[];ww=[];ids=[];bumps=[]
    for i,(a,b) in enumerate(zip(cells[:-1],cells[1:])):
        # A compact C2 acceleration with a long flat interior on each cell.
        # A gap at both ends also makes its twice-integrated field clamped
        # outside the overall open shoulder once the first two moments vanish.
        cc=np.array([0,.005,.045,.955,.995,1.])
        for lo,hi in zip(cc[:-1],cc[1:]):
            t=.5*((lo+hi)+(hi-lo)*nodes)
            s=a+(b-a)*t
            w=.5*(hi-lo)*(b-a)*weights
            v=np.clip(np.minimum((t-.005)/.04,(.995-t)/.04),0.,1.)
            bump=v**3*(10-15*v+6*v*v)
            xx.extend(s);ww.extend(w);ids.extend([i]*len(s));bumps.extend(bump)
    xx=np.asarray(xx);ww=np.asarray(ww);ids=np.asarray(ids);bumps=np.asarray(bumps)
    rows=np.array([kernel(s) for s in xx]).T
    return xx,ww,ids,bumps,rows


def norm_rows(rows,w):
    root=np.sqrt(w)
    f=rows[:5]
    scales=np.max(abs(f),axis=1)
    if np.any(scales==0):
        raise ArithmeticError("An entire conditional moment row vanishes")
    raw=f/scales[:,None]
    u,sv,vt=np.linalg.svd(raw*root[None,:],full_matrices=False)
    if min(sv)<=1e-13*max(sv):
        raise ArithmeticError("The five physical moment constraints lose numerical independence: "+str(sv))
    transf=(u.T/scales[None,:])/sv[:,None]
    orth=transf@f
    g=rows[-2:]
    proj=(g*w)@orth.T
    centered=g-proj@orth
    reward_scale=float(np.max(abs(centered)))
    if reward_scale<=0 or not np.isfinite(reward_scale):
        raise ArithmeticError("No nonzero residual reward after removing the constraints")
    return orth,centered/reward_scale,transf,proj,reward_scale,sv


def bounded_lp(kernel,cells,order):
    xx,w,ids,bump,rows=quadrature(kernel,cells,order)
    n=len(cells)-1
    f,g,trans,proj,rs,sv=norm_rows(rows,w)
    def cell_integrals(z):
        return np.stack([np.bincount(ids,weights=v*w*bump,minlength=n) for v in z])
    fc,gc=cell_integrals(f),cell_integrals(g)
    # Change the variable t to a reward density, keeping all LP rows well scaled.
    length=cells[-1]-cells[0]
    ff=fc/length;gg=gc/length
    primal=linprog(np.r_[np.zeros(n),-1.],
                   A_ub=np.column_stack((-gg,np.ones(2))),b_ub=np.zeros(2),
                   A_eq=np.column_stack((ff,np.zeros(5))),b_eq=np.zeros(5),
                   bounds=[(-1,1)]*n+[(None,None)],method="highs",
                   options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
    if not primal.success:
        raise ArithmeticError("Feasible compact accelerations: "+primal.message)
    amplitudes=primal.x[:-1]
    # The primal multipliers supply a legitimate dual competitor at every
    # continuous physical label, including between the quadrature sites.
    alpha=-primal.ineqlin.marginals
    alpha=np.maximum(0.,alpha);alpha/=sum(alpha)
    dual_moment=primal.eqlin.marginals
    target=alpha@g
    plus=target+dual_moment@f
    minus=target-dual_moment@f
    if float(abs(plus)@w)<float(abs(minus)@w):
        dual_moment=-dual_moment
    residual=target-dual_moment@f
    # Translate the evaluated dual competitor back to raw physical units.
    raw_multiplier=(alpha@proj+rs*dual_moment)@trans
    compact=cell_integrals(rows)@amplitudes
    primal_frac=compact[-2:]
    dual=rs*float(abs(residual)@w)
    witness=dict(cells=cells,amplitudes=amplitudes,dual_lambda=alpha,
                 raw_dual_moment=raw_multiplier)
    report=dict(cells=n,gauss_order=order,raw_constraint_scales_singular=sv.tolist(),
                nodal_primal_objective=float(primal.x[-1]*rs*length),
                unit_primal_both_fractions=primal_frac.tolist(),unit_dual_absolute_integral=dual,
                raw_five_constraint_residual=compact[:5].tolist(),
                normalized_primal_constraint_error=float(np.max(abs(ff@amplitudes))),
                dual_lambda=alpha.tolist(),raw_dual_moment=raw_multiplier.tolist(),
                magnitude_reductions_per_unit=np.multiply(primal_frac,kernel.obj).tolist(),
                scaling=rs)
    if np.min(primal_frac)<-1e-10 or np.min(primal_frac)>dual+1e-7*max(1.,dual):
        raise ArithmeticError("The finite primal exceeds the dual comparison")
    return witness,report


def reread(kernel,witness,order):
    cells=witness["cells"]
    s,w,ids,bump,rows=quadrature(kernel,cells,order)
    moment=rows@(w*bump*witness["amplitudes"][ids])
    raw=witness["dual_lambda"]@rows[-2:]-witness["raw_dual_moment"]@rows[:5]
    # This comparison uses a different physical quadrature, not a new LP.
    centered=witness["dual_lambda"]@rows[-2:]
    return dict(gauss_order=order,physical_moment=moment[:5].tolist(),
                both_relative_rewards=moment[-2:].tolist(),dual_upper_quadrature=float(abs(raw)@w),
                raw_two_reward_scale=float(abs(centered)@w),sample_count=len(s))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("signed","state","leaf","new","output"):ap.add_argument("--"+key,required=True)
    a=ap.parse_args()
    root=Path(a.output);root.mkdir(exist_ok=True,parents=True)
    initial=local.fixed_case(a.signed,a.state,SIGNED,"2336")
    material=Restored(initial,a.leaf,a.new)
    start=time.perf_counter_ns()
    doc=dict(status="entered",parent_leaf_summary=LEAF,physical_checkpoint=NEW,rows=[],
             old_searches=0,new_material_fits=0,scope="Linear tangents at the restored finite material, conditional on full exterior transfer. Quadratures are numerical; no continuum error bound or nonlinear closure follows. The budget bounds the second derivative of the log-control, not the principal curvature of a new finite surface.")
    def save():
        doc["elapsed_ns"]=time.perf_counter_ns()-start
        f=root/"temp.json";f.write_text(json.dumps(doc,allow_nan=False)+"\n");f.replace(root/"summary.json")
    save()
    try:
        for level,(tol,n,order) in enumerate(((5e-12,32,4),(1e-12,64,6),(4e-13,112,8))):
            kernel=Kernels(material,tol)
            lo,hi=material.left,material.right
            subdiv=np.array([material.blocks[i][0] for i in material.ix]+[hi])
            cuts=np.sort(np.r_[np.linspace(lo,hi,n+1),subdiv])
            cells=cuts[np.r_[True,np.diff(cuts)>1e-13]]
            cells[0]=lo;cells[-1]=hi
            wit,row=bounded_lp(kernel,cells,order)
            row.update(rtol=tol,forward_audit=kernel.audit,physical_budget_2_fractions=(2*np.array(row["unit_primal_both_fractions"])).tolist())
            doc["rows"].append(row)
            save()
            path=root/f"physical-shoulder-budget-{level}.npz"
            np.savez_compressed(path,**wit,new_parent_sha256=NEW,source_parameters=initial["parameters"],
                                geometry_read=np.array([material.low["Dsample"],material.low["curvsample"]]))
            row["checkpoint"]=dict(name=path.name,sha256=sha(path),bytes=path.stat().st_size)
            save()
            held=reread(kernel,wit,order+3)
            row["independent_fixed_coefficients"]=held
            row["physical_budget_2_dual_quadrature"]=2*held["dual_upper_quadrature"]
            save()
            print("PHYSICAL_BUDGET_LEAF_LEVEL "+json.dumps(row,allow_nan=False),flush=True)
        doc["status"]="three new full-support tangent budgets read on the same finite material"
        save()
    except Exception as e:
        doc["status"]="partial";doc["stop"]=repr(e);doc["traceback"]=traceback.format_exc();save();raise


if __name__=="__main__":
    main()
