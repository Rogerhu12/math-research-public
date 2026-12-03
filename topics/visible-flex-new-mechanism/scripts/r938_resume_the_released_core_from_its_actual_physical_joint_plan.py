"""Free the complete inverse core, physical pole data and regular first amplitude.

One authenticated 2336 state. The fixed transferable leaf is only a receipt.
One linear program chooses a joint step for the two true signed outputs,
their two physical Robin magnitudes and the old terminal oval's positive Codazzi-window excess, with
sampled true diameter/shape constraints. All finite proposals are evaluated
on their own closed initial surface and true sphere. No interval claim.
"""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import linprog

import r938_full_shoulder_acceleration_budget_on_the_measured_finite_transfer_leaf as old

local = old.local
signed = local.signed
ports = signed.ports
BUDGET = "a5fe9ad3273028b4f8515765724a67fd84fbebc510751fe7efdbe14003b94802"
WITNESS = "0099bad868a8fa58428f56a5e38302f9914a61b56b174677a9525f5f68826174"
PLAN_RECEIPT = "3e6e08eaaea4e009a95ae6c1cb81a944442c5be04419e1f20c96f73542b4a79e"
PLAN_FILE = "dac95ec605a99c7e4bd9998038252f5c6e8694b208f14aac9fbcc46803bb7388"
HEIGHT = .005
X = Polynomial([0., 1.])
STEP = X**3*(10-15*X+6*X**2)


def authenticated(path, digest):
    if old.sha(path) != digest:
        raise ValueError("Wrong archived file: "+str(path))


def encoded(data):
    return json.dumps(data, allow_nan=False, default=lambda x: x.tolist())


def raw_rate(restored, a, width):
    """Exact local power representation of the measured physical generator."""
    s = Polynomial([a, width])
    mid = s(.5)
    m = restored.material
    j = int(np.clip(np.searchsorted(m.ends, mid)-1, 0, len(m.widths)-1))
    w = m.lo[j]+(m.hi[j]-m.lo[j])*STEP((s-m.ends[j])/m.widths[j])
    for c,(l,r,k) in zip(restored.old,signed.SUPPORTS):
        size = (r-l)*m.span
        t = (s-m.floor-l*m.span)/size
        if 0<t(.5)<1:
            w -= .5*c*signed.BUBBLES[k][1](t)/size
    for center,rad,c in zip(restored.centers,restored.radii,restored.actual):
        t = (s-center)/rad
        if abs(t(.5))<1:
            # phi=(35/32rad)*(1-t^2)^3 in the authenticated finite step.
            w += (3*c*35/(32*rad**2))*t*(1-t*t)**2
    return w


class Family:
    def __init__(self, original):
        m = original.material
        values = [m.ends[1]]
        # One set of physical nodal rates. The inlet and final rate are fixed.
        # A dedicated inlet node at the old 1/5 window can change that window.
        for j,frac in ((1,(.20,.53,1.)), (2,(1.,)), (3,(.18,.42,.70,1.)),
                       (4,(.25,.55,.80,1.)), (5,(.22,.48,.75,1.))):
            values.extend(m.ends[j]+m.widths[j]*np.asarray(frac))
        self.nodes = np.asarray(values)
        self.n = len(values)-2
        self.floor = m.ends[1]
        self.old_cut = m.ends[1]+m.widths[1]/5
        self.blocks = []
        self.audit = 0.
        for ref in original.blocks:
            a,b = ref[:2]
            cuts = [a,*self.nodes[(self.nodes>a+2e-14)&(self.nodes<b-2e-14)],b]
            for l,r in zip(cuts[:-1],cuts[1:]):
                h = r-l
                if h<=0:raise ValueError("Nonpositive core subinterval")
                w = raw_rate(original,l,h)
                q = w*w-w.deriv()/(2*h)
                cols = np.zeros((self.n,6))
                mid = (l+r)/2
                j = np.searchsorted(self.nodes,mid)-1
                if 0<=j<len(self.nodes)-1:
                    v = (Polynomial([l-self.nodes[j],h]))/(self.nodes[j+1]-self.nodes[j])
                    step = STEP(v)
                    for index,poly in ((j,1-step),(j+1,step)):
                        if 1<=index<len(self.nodes)-1:
                            cols[index-1,:len(poly.coef)] = poly.coef
                for u in (.047,.26,.5,.78,.957):
                    q0 = original.q(ref,(l-a+h*u)/(b-a))
                    self.audit = max(self.audit,abs(q(u)-q0)/(1+abs(q0)))
                self.blocks.append((l,r,w,cols))
        if self.audit>3e-8:
            raise ArithmeticError("Actual generator differs from recovered q: "+str(self.audit))

    def point(self,c):
        return Material(self,np.asarray(c,dtype=float))


class Material:
    def __init__(self, family, c):
        self.family = family
        self.c = c.copy()
        self.blocks = []
        self.parts = []
        for l,r,w0,cols in family.blocks:
            width = r-l
            w = w0+Polynomial(c@cols)
            q = w*w-w.deriv()/(2*width)
            deriv = np.array([np.pad(Polynomial(row).deriv().coef,
                           (0,6-len(Polynomial(row).deriv().coef))) for row in cols])/width
            self.parts.append((l,r,w,q,cols,deriv))
            def coefficient(t,q=q,width=width):
                return width,q(t)
            self.blocks.append((None,coefficient))

    def lens(self,unused):
        return np.zeros(1)


def qjac(part,t):
    l,r,w,q,coeff,dcoeff = part
    powers = t**np.arange(6)
    return 2*w(t)*(coeff@powers)-.5*(dcoeff@powers)


def number(tree, *path):
    for k in path:
        if str(k) in tree:
            tree=tree[str(k)]
        elif int(k) in tree:
            tree=tree[int(k)]
        else:
            raise KeyError("Missing physical harmonic "+str(k)+" within "+str(path))
    return tree


def measured(m,tol,nangles,snapshot):
    low = ports.direct(m,[0.],tol,True)
    snapshot("lower",low)
    if not np.isfinite(low["D0"]) or min(low["D0"],low["A2"])<=0:
        raise ValueError("Physical positive pole chart lost")
    if min(abs(low["H"+str(k)]) for k in (4,6,8,10))<1e-8:
        raise ValueError("A genuine nonresonant waist correction is singular")
    upper = signed.all_upper(m,low,tol,nangles)
    snapshot("upper",upper)
    return low,upper


def true_rows(m,low,upper,tol,adjoint):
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
    if max(audit["relative_d"],audit["relative_I"])>1e-6:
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

def geometry(m,paths,d,dd,sub):
    n=m.family.n
    chi=np.sqrt(d)
    dc=dd/(2*chi)
    coords=[];states=[];qq=[];jj=[]
    for i,part in enumerate(m.parts):
        l,r,w,q,*_=part
        tt=np.linspace(0.,1.,sub+1)
        if i:tt=tt[1:]
        for t in tt:
            coords.append(l+(r-l)*t);states.append(paths[i](t))
            qq.append(q(t));jj.append(qjac(part,t))
    s=np.asarray(coords)
    state=np.asarray(states)
    y,v=state[:,:2].T
    u,up=state[:,local.SIZE:local.SIZE+2].T
    q=np.asarray(qq);jq=np.asarray(jj)
    a,b,c=state[:,local.SIZE+2:].reshape(-1,3,n).transpose(1,0,2)
    if min(y)<=0 or not np.isfinite(state).all():
        raise ValueError("Lost a positive regular inverse core")
    dy=u[:,None]*a-y[:,None]*b
    dv=up[:,None]*a-v[:,None]*b
    du=u[:,None]*b-y[:,None]*c
    p=1/y;dp=-dy/y[:,None]**2
    z=HEIGHT+chi*u/y
    dz=(u/y)[:,None]*dc+chi*(du/y[:,None]-(u/y**2)[:,None]*dy)
    vel=d+v*v;dvel=dd+2*v[:,None]*dv
    kc=chi*y/np.sqrt(vel)
    dkc=kc[:,None]*(dc/chi+dy/y[:,None]-.5*dvel/vel[:,None])
    factor=chi*y**3/vel**1.5
    kr=q*factor
    dkr=kr[:,None]*(dc/chi+3*dy/y[:,None]-1.5*dvel/vel[:,None])+factor[:,None]*jq
    radius=np.hypot(p,z)
    dr=(p[:,None]*dp+z[:,None]*dz)/radius[:,None]
    pole=z[-1]+(1-v[-1]/y[-1])/chi
    dpole=(dz[-1]-(dv[-1]/y[-1]-v[-1]*dy[-1]/y[-1]**2)/chi
           -(1-v[-1]/y[-1])*dc/d)
    radius=np.r_[radius,abs(pole),np.hypot(1.,HEIGHT)]
    dr=np.vstack((dr,np.sign(pole)*dpole,np.zeros(n)))
    curvature=np.r_[kc,kr,-kr,chi,1.]
    dk=np.vstack((dkc,dkr,-dkr,dc,np.zeros(n)))
    use=np.flatnonzero(s>=m.family.floor-1e-14)
    x=s[use]
    if abs(x[0]-m.family.floor)>2e-13:
        raise ArithmeticError("First physical weak-window label is absent")
    def integ(values):
        return cumulative_trapezoid(values,x,axis=0,initial=0.)
    speed=np.sqrt(vel)/y**2
    dspeed=speed[:,None]*(.5*dvel/vel[:,None]-2*dy/y[:,None])
    J=integ((p*speed)[use])
    dJ=integ((dp*speed[:,None]+p[:,None]*dspeed)[use])
    g=speed[use]/p[use]**2
    dg=dspeed[use]/p[use,None]**2-2*g[:,None]*dp[use]/p[use,None]
    Xi=integ(J*g)
    dXi=integ(dJ*g[:,None]+J[:,None]*dg)
    TV=integ((abs(v)/y**2)[use])
    dTV=integ((np.sign(v[:,None])*dv/y[:,None]**2-
               2*abs(v[:,None])*dy/y[:,None]**3)[use])
    wc=d*y**3/(5*vel**2)
    lhs=wc*q
    dlhs=wc[:,None]*jq+lhs[:,None]*(dd/d+3*dy/y[:,None]-2*dvel/vel[:,None])
    excess=lhs[use]-.040625-5*TV-20*Xi/.60**2
    de=dlhs[use]-5*dTV-20*dXi/.60**2
    im=int(np.argmax(excess))
    ic=int(np.argmin(abs(x-m.family.old_cut)))
    if abs(x[ic]-m.family.old_cut)>2e-12:
        raise ArithmeticError("Old one-fifth shoulder window is missing")
    surf=dict(D=2*max(radius),kappa=max(curvature),thickness_product=2*max(radius)*max(curvature)/10,
              conditional_old_oval_lower=.718175/(2*max(radius)),
              max_old_waist_weak_excess=float(excess[im]),max_excess_s=float(x[im]),
              old_one_fifth_excess=float(excess[ic]),physical_old_cut=float(integ(speed[use])[ic]),
              worst_window=dict(q=float(q[use[im]]),pK_over_5=float(lhs[use[im]]),
                                variation=float(TV[im]),Xi=float(Xi[im])),
              old_window=dict(q=float(q[use[ic]]),pK_over_5=float(lhs[use[ic]]),
                              variation=float(TV[ic]),Xi=float(Xi[ic])),
              min_Y=min(y),pole=pole,canonical_nodes=len(s),negative_K_prefix=float(min(q[use[:ic+1]])))
    return surf,(radius,dr,curvature,dk,excess,de)


def linear_step(m,values,Ji,geom,grows,trust):
    r,dr,k,dk,W,dW=grows
    n=m.family.n
    nr,kr=max(r),max(k)
    # Remaining variables are the fractional radius and curvature majorants and
    # the common fractional reduction of both residual magnitudes and weak excess.
    rr=[];bb=[]
    def add(z,rad,kap,reward,rhs):
        z=np.atleast_2d(z);count=len(z)
        block=np.column_stack((z,np.broadcast_to(rad,count),np.broadcast_to(kap,count),np.broadcast_to(reward,count)))
        rr.extend(block);bb.extend(np.broadcast_to(rhs,count))
    for i,obj in enumerate(values):
        if abs(obj)<1e-12:
            raise ValueError("A baseline output is zero; joint fractional normalization changes")
        line=Ji[i]/obj
        add(line,0,0,1,0.);add(-line,0,0,1,2.)
    wm=max(0.,max(W))
    add(dW,0,0,wm,wm-W)
    add(dr/nr,-1,0,0,1-r/nr)
    add(dk/kr,0,-1,0,1-k/kr)
    # AM-GM bounds the product of the linearized positive majorants.
    margin=2*(np.sqrt(.9980/(2*nr*kr/10))-1)
    add(np.zeros(n),1,1,0,margin)
    zero=np.zeros(n)
    add(zero,1,0,0,2.38/(2*nr)-1)
    # The nodal bounds constrain the actual rate w-change in true canonical
    # units. The early old shoulder may need a large pointwise slope change.
    bounds=[(-trust,trust)]*n+[(-.20,.25),(-.22,.35),(0.,1.)]
    result=linprog(np.r_[np.zeros(n+2),-1.],A_ub=np.asarray(rr),b_ub=np.asarray(bb),bounds=bounds,method="highs")
    if not result.success:
        raise ArithmeticError("Physical linear joint model: "+result.message)
    c=result.x[:n]
    linW=W+dW@c
    return c,dict(trust_rate=trust,common_linear_fraction=float(result.x[-1]),
                  linear_I3_I5_R32_R52=(values+Ji@c).tolist(),predicted_max_old_window=float(max(linW)),
                  true_rate_nodes=m.family.nodes.tolist(),rate_change=c.tolist(),
                  linearized_D=float(2*max(r+dr@c)),linearized_kappa=float(max(k+dk@c)),
                  linearized_product=float(2*max(r+dr@c)*max(k+dk@c)/10),
                  active_bounds=int(np.sum(abs(c)>trust-1e-8)),geometry_rows=len(r)+len(k),window_rows=len(W))


def objectives(low,high):
    return np.array([low["I3"],high["I5"],number(high["true_third"]["Robin"],2),
                     number(high["true_fifth"]["Robin"],2)])


def four_derivatives(m,low,high,JI):
    a=low["A2"]
    if a<=0:raise ValueError("Positive regular first amplitude lost")
    # The integral of each physical nodal smoothstep basis function is
    # precisely half the distance between its two neighboring material nodes.
    da=-a*(m.family.nodes[2:]-m.family.nodes[:-2])
    v=objectives(low,high)
    check=np.max(abs(v[:2]+a*v[2:])/(1+abs(v[:2])))
    if check>2e-6:
        raise ArithmeticError("Physical Robin traces disagree with their Wronskians: "+str(check))
    JR=-JI/a+np.outer(v[:2]/a**2,da)
    return np.vstack((JI,JR)),da


def compact_low(low):
    return {k:low[k] for k in ("H2","H4","H6","H8","H10","D0","chi","regular_disk_angle",
                                "A2","waist4","I3","I3_annulus","I3_disk","Dsample","curvsample","kappa_D_over_10")}


def compact_high(high):
    return dict(I5=high["I5"],R5=high["R5"],R32=number(high["true_third"]["Robin"],2),waist=high["waist"],
                robin=high["true_fifth"]["Robin"],mean_seam=high["true_fifth"]["mean_seam"],
                wronskian_difference=high["true_fifth"]["Wronskian_difference"])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ("signed","state","leaf","new","budget","witness","previous","plan","output"):ap.add_argument("--"+key,required=True)
    args=ap.parse_args()
    root=Path(args.output);root.mkdir(exist_ok=True,parents=True)
    authenticated(args.budget,BUDGET);authenticated(args.witness,WITNESS)
    receipt=json.loads(Path(args.budget).read_bytes())
    if (receipt.get("physical_checkpoint")!=old.NEW or len(receipt.get("rows",[]))!=3
        or receipt["rows"][-1].get("checkpoint",{}).get("sha256")!=WITNESS):
        raise ValueError("The complete three-level fixed-transfer budget was not received")
    authenticated(args.previous,PLAN_RECEIPT);authenticated(args.plan,PLAN_FILE)
    previous=json.loads(Path(args.previous).read_bytes())
    if (previous.get("status")!="partial" or previous.get("previous_material")!=old.NEW
        or previous.get("budget_receipt")!=BUDGET or len(previous.get("rows",[]))!=1
        or previous.get("trials") or "KeyError('3')" not in previous.get("stop","")):
        raise ValueError("This recovery requires exactly the single measured plan before its failed polar read")
    prior=previous["rows"][0]
    if (prior.get("iteration")!=0 or prior.get("accepted") or prior["saved_plan"]["sha256"]!=PLAN_FILE
        or prior.get("directional_probe")!={} or prior["saved_plan"]["bytes"]!=Path(args.plan).stat().st_size):
        raise ValueError("Unexpected completed or changed probe payload")
    row=local.fixed_case(args.signed,args.state,old.SIGNED,"2336")
    restored=old.Restored(row,args.leaf,args.new)
    fam=Family(restored)
    out=dict(status="entered",source=old.sha(__file__),budget_receipt=BUDGET,locked_witness=WITNESS,
             previous_material=old.NEW,waist_halfwidth=HEIGHT,full_transfer_constraints=0,
             archived_material_searches=0,profile_identity_error=fam.audit,rows=[],trials=[])
    out.update(antecedent_partial=PLAN_RECEIPT,antecedent_plan=PLAN_FILE,
               repeated_initial_LP=0,repeated_initial_adjoint=0,
               prior_unarchived_probe="The old measured lower/upper probe was not in its artifact and must be reconstructed once")
    start=time.perf_counter_ns()
    oldheight=ports.WAIST
    def save():
        out["elapsed_ns"]=time.perf_counter_ns()-start
        p=root/"summary.tmp";p.write_text(encoded(out)+"\n");p.replace(root/"summary.json")
    def point_save(tag,c,extra):
        path=root/(tag+".npz")
        np.savez_compressed(path,material=old.NEW,nodes=fam.nodes,coefficients=c,
                            waist_halfheight=HEIGHT,**extra)
        return dict(name=path.name,sha256=old.sha(path),bytes=path.stat().st_size)
    def checkpoint_fields(item,tag):
        def snapshot(key,data):
            target=root/(tag+"-"+key+".json")
            temp=target.with_suffix(".tmp")
            temp.write_text(encoded(data)+"\n")
            temp.replace(target)
            item.setdefault("physical_fields",{})[key]=dict(name=target.name,bytes=target.stat().st_size,
                                                           sha256=old.sha(target))
            save()
        return snapshot
    save()
    try:
        ports.WAIST=HEIGHT
        c=np.zeros(fam.n)
        low,hi=restored.low,restored.high
        threshold=1e-4
        for step in range(3):
            m=fam.point(c)
            if step==0:
                # The initial dense path and its adjoint are deliberately not
                # reconstructed. The complete plan and all seven probe slopes
                # are in the authenticated scientific state and JSON row.
                base=dict(prior);audit=base["adjoint"];geom=base["baseline_geometry"]
                linear=base["linear_plan"];values=objectives(low,hi)
                with np.load(args.plan,allow_pickle=False) as z:
                    required=dict(coefficients=c,nodes=fam.nodes,direction=linear["rate_change"],
                        Ji=audit["released_I_rows"],JF=audit["released_I_rows"]+audit["Robin_rows"],
                        d_gradient=audit["Dgradient"],x_gradient=audit["xgradient"],da=audit["A2_gradient"])
                    for key,wanted in required.items():
                        if not np.array_equal(z[key],np.asarray(wanted)):
                            raise ArithmeticError("Prior physical plan field differs: "+key)
                    if (z["material"].item()!=old.NEW or float(z["waist_halfheight"])!=HEIGHT
                        or not np.array_equal(values,base["baseline_I3_I5_R32_R52"])):
                        raise ArithmeticError("Restored plan material, halfwidth or baseline true outputs differ")
                    cr=z["direction"].copy();dd=z["d_gradient"].copy();dx=z["x_gradient"].copy()
                    JJ=z["JF"].copy();da=z["da"].copy();baseW=float(z["old_window_max"])
                if abs(baseW-max(0.,geom["max_old_waist_weak_excess"]))>1e-14:
                    raise ArithmeticError("The saved weak-window baseline differs")
                base["restored_without_initial_adjoint_or_LP"]=True
                out["rows"].append(base);save()
            else:
                paths,dd,dx,Ji,audit=true_rows(m,low,hi,2e-11,True)
                geom,grows=geometry(m,paths,low["D0"],dd,44)
                values=objectives(low,hi)
                JJ,da=four_derivatives(m,low,hi,Ji)
                audit["A2_gradient"]=da.tolist();audit["Robin_rows"]=JJ[2:].tolist()
                if abs(geom["D"]-low["Dsample"])>7e-4 or abs(geom["kappa"]-low["curvsample"])>1e-2:
                    raise ArithmeticError("The independently reconstructed initial shape differs from full physical shooting")
                cr,linear=linear_step(m,values,JJ,geom,grows,3.0)
                baseW=max(geom["max_old_waist_weak_excess"],0.)
                base=dict(iteration=step,baseline_geometry=geom,baseline_I3_I5_R32_R52=values.tolist(),adjoint=audit,
                          linear_plan=linear,accepted=False)
                out["rows"].append(base)
                base["saved_plan"]=point_save("released-plan-"+str(step),c,dict(direction=cr,Ji=Ji,JF=JJ,da=da,
                                    d_gradient=dd,x_gradient=dx,old_window_max=baseW))
                save()
            if linear["common_linear_fraction"]<threshold:
                out["stop_reason"]="joint physical model below the useful-fraction threshold";break
            if step==0:
                # This independent probe re-solves d, x, first amplitude, all
                # subordinate harmonics and the complete physical upper disk.
                probe={}
                base["directional_probe"]=probe;save()
                h=2**-14
                p0=fam.point(c+h*cr)
                pl,ph=measured(p0,4e-12,64,checkpoint_fields(probe,"released-probe"))
                paths0,dummy,_,_,pa=true_rows(p0,pl,ph,4e-12,False)
                pg,_=geometry(p0,paths0,pl["D0"],dummy,44)
                dget=np.r_[(pl["D0"]-low["D0"])/h,(pa["x"]-audit["x"])/h,(pl["A2"]-low["A2"])/h,
                            (objectives(pl,ph)-values)/h]
                pred=np.r_[dd@cr,dx@cr,da@cr,JJ@cr]
                probe.update(epsilon=h,finite_divided=dget.tolist(),analytic=pred.tolist(),
                             abs_errors=abs(dget-pred).tolist(),relative_scaled=(abs(dget-pred)/(1+abs(pred))).tolist(),
                             true_first_Robin=pl["H2"],true_A2=pl["A2"],measured_window=pg["max_old_waist_weak_excess"])
                save()
                if np.max(abs(dget-pred)/(1+abs(pred)))>.07:
                    out["stop_reason"]="physical moving-endpoint directional audit failed";break
            taken=False
            for frac in (1.,.5,.25,.125,.0625):
                trial=dict(iteration=step,fraction=frac,accepted=False)
                out["trials"].append(trial)
                newc=c+frac*cr
                trial["state"]=point_save("released-trial-"+str(len(out["trials"])),newc,{})
                save()
                try:
                    fresh=fam.point(newc)
                    a,hg=measured(fresh,1.2e-11,56,checkpoint_fields(trial,"released-actual-"+str(len(out["trials"]))))
                    fs,dummy,_,_,aa=true_rows(fresh,a,hg,8e-12,False)
                    gg,_=geometry(fresh,fs,a["D0"],dummy,52)
                    rates=list(1-abs(objectives(a,hg)/values))
                    if baseW>1e-10:rates.append(1-max(0.,gg["max_old_waist_weak_excess"])/baseW)
                    elif gg["max_old_waist_weak_excess"]>5e-6:rates.append(-1.)
                    trial.update(low=compact_low(a),upper=compact_high(hg),geometry=gg,
                                 true_joint_fractions=rates,first_Robin=aa["first_Robin"])
                    save()
                    good=(min(rates)>threshold and max(gg["thickness_product"],a["kappa_D_over_10"])<.999
                          and a["Dsample"]<2.38 and abs(a["H2"])<2e-7*(1+abs(a["A2"])))
                    if not good:continue
                    # Frozen coefficients, independent higher tolerance and
                    # angular/spatial quadratures. Never infer a full motion.
                    trial["independent_fields"]={};save()
                    fine,high=measured(fresh,1.5e-12,80,checkpoint_fields(trial["independent_fields"],"released-refined-"+str(len(out["trials"]))))
                    fs2,zero,_,_,extra=true_rows(fresh,fine,high,1.5e-12,False)
                    final,_=geometry(fresh,fs2,fine["D0"],zero,113)
                    checks=list(1-abs(objectives(fine,high)/values))
                    if baseW>1e-10:checks.append(1-max(0.,final["max_old_waist_weak_excess"])/baseW)
                    elif final["max_old_waist_weak_excess"]>5e-6:checks.append(-1.)
                    trial["frozen_refinement"]=dict(low=compact_low(fine),upper=compact_high(high),
                         geometry=final,true_joint_fractions=checks,independent_reduced_rows=extra)
                    fixed=(min(checks)>threshold and abs(fine["H2"])<2e-7*(1+abs(fine["A2"]))
                           and max(final["thickness_product"],fine["kappa_D_over_10"])<.999
                           and max(final["D"],fine["Dsample"])<2.38)
                    if fixed:
                        trial["accepted"]=base["accepted"]=taken=True
                        c,low,hi=newc,fine,high
                    save()
                    if fixed:break
                except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as exc:
                    trial["stop"]=type(exc).__name__+": "+str(exc);save()
            if not taken:
                out["stop_reason"]="fixed macroscopic backtracks exhausted with no accepted joint improvement";break
            if max(abs(objectives(low,hi))/(1+abs(objectives(restored.low,restored.high))))<1e-7 and final["max_old_waist_weak_excess"]<=0:
                out["stop_reason"]="normalized two-mode numerical target with sampled weak gate";break
        out["status"]="completed released physical experiment"
        out["accepted_count"]=sum(bool(x["accepted"]) for x in out["rows"])
        out["scope"]="New geometry and shape readings are floating. Both I5 and its true R52 away from I3=0 are evaluated as the stated continuation, without assuming cubic closure. Passing sampled weak tests does not prove terminal accessibility, common zeros or a finite isometry."
        save()
    except Exception as exc:
        out["status"]="partial";out["stop"]=repr(exc);out["traceback"]=traceback.format_exc();save();raise
    finally:
        ports.WAIST=oldheight


if __name__=="__main__":
    main()
