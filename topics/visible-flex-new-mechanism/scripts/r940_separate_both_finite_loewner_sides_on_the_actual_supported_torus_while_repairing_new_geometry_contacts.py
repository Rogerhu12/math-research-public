"""Separate both finite Loewner sides against the actual affine-in-control tangent and shared tensor."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r940_continue_the_actual_smaller_diameter_torus_with_a_complete_free_tensor_and_world_bumps_vanishing_at_the_two_macro_landmarks as joint

base=joint.base
critical=joint.critical
OUT="expanded-torus-with-actual-finite-loewner-exchange-and-physical-geometry-repair"
def support_rows(w,H,F,t,q,R,bank):
    """Each upper support is globally necessary at fixed multiplier; each lower support is sufficient on its ray."""
    ns=q[0].shape[1];nf=3*F.shape[-1];nz=base.KNOTS*ns;start=nz+base.KNOTS;n=start+nf+2
    ks,a=base.splines(t);U=np.exp(R);D=1/U
    blocks=[];values=[]
    for it,active in enumerate(bank):
        if not active:continue
        phase_ids=np.array([e[0] for e in active],int)
        v=np.stack([e[1] for e in active])
        upper=np.array([e[2] for e in active],bool)
        b=np.stack([e[3] for e in active]);sign=np.where(upper,1.,-1.);fac=np.where(upper,U,D)
        Y=w[it,phase_ids];T=Y[:,1:3];L=np.linalg.cholesky(H[phase_ids,0])
        ell=np.einsum("pi,pij->pj",v,L);hvv=np.sum(ell*ell,axis=1)
        if np.max(abs(hvv-1))>5e-10:raise ArithmeticError("parent ray normalization")
        u=np.einsum("pi,pij->pj",v,T)
        offset=sign*(2*np.sum(b*u,axis=1)-np.sum(b*b,axis=1)-fac*hvv)
        J=np.zeros((len(v),n))
        for k,weight in ((ks[it],1-a[it]),(ks[it]+1,a[it])):
            if not weight:continue
            for j in range(ns):
                dy=joint.template(q,Y,k,j)[:,1:3]
                z=np.einsum("pi,pij->pj",v,dy)
                J[:,k*ns+j]=2*sign*weight*np.sum(b*z,axis=1)
            J[:,nz+k]=2*sign*weight*np.sum(b*u,axis=1)
        m0,m1=ell.T
        field=F[phase_ids,0,:]
        directional=np.concatenate([x[:,None]*field for x in (m0*m0,m1*m1,2*m0*m1)],axis=1)
        J[:,start:start+nf]=(-sign*fac)[:,None]*directional
        J[:,-2]=-fac
        # offset+J_without_tau <= fac*(tau-R), with the original tau in log units.
        blocks.append(sparse.csr_matrix(J));values.append(-offset-fac*R)
    if not blocks:return sparse.csr_matrix((0,n)),np.empty(0)
    return sparse.vstack(blocks,format="csr"),np.concatenate(values)
def collect(w,H,y,h,bank,frequency,count):
    for t in range(0,len(w),frequency):
        T=y[t,:,1:3];G=T@base.transpose(T)
        ev,V=base.spectral(G,np.linalg.inv(np.linalg.cholesky(h[:,0])))
        for side in (0,1):
            vs=V[:,:,side];price=np.log(ev[:,side])*(2*side-1)
            indices=np.argsort(price)[-count:]
            for i in indices:
                v=vs[i];v=v/np.sqrt(v@H[i,0]@v)
                # Parent polar support for lower side underestimates the actual squared stretch for every control.
                vel=v@(T[i] if side else w[t,i,1:3])
                bank[t].append((int(i),v.copy(),bool(side),vel.copy()))
def install(w,H,F,t,q,R,bank,work,ep):
    additional,rhs=support_rows(w,H,F,t,q,R,bank)
    def solve(obj,**kw):
        kw["A_ub"]=sparse.vstack((kw["A_ub"],additional),format="csr")
        kw["b_ub"]=np.concatenate((kw["b_ub"],rhs))
        end=base.KNOTS*q[0].shape[1];D0=float(joint.Q(ep["global_D0_upper"]));M0=float(joint.Q(ep["global_material_motion_lower"]))
        row=np.zeros(len(obj));row[end]=-D0/2;row[end+base.KNOTS-1]=max(0.,D0-2*M0)/2
        kw["A_ub"]=sparse.vstack((kw["A_ub"],sparse.csr_matrix(row[None])),format="csr")
        kw["b_ub"]=np.r_[kw["b_ub"],M0-.3*joint.D_LIMIT-1e-9]
        kw["bounds"]=list(kw["bounds"]);kw["bounds"][end+base.KNOTS-1]=(0.,.012)
        kw["options"]={**kw["options"],"time_limit":420.}
        return linprog(obj,**kw)
    work.__globals__["linprog"]=solve
    return additional,rhs
def audit_support(matrix,rhs,bank,Y,X,shared,threshold):
    prediction=matrix@X-rhs
    mu=np.exp(threshold);offset=0;worst=0.;min_square=np.inf
    for k,items in enumerate(bank):
        if not items:continue
        ids=np.array([e[0] for e in items],int);v=np.stack([e[1] for e in items])
        side=np.array([e[2] for e in items]);b=np.stack([e[3] for e in items])
        factor=np.where(side,mu,1/mu);sign=np.where(side,1.,-1.)
        u=np.einsum("bi,bij->bj",v,Y[k,ids,1:3])
        hvv=np.einsum("bi,bij,bj->b",v,shared[ids,0],v)
        true=sign*(np.sum(u*u,axis=1)-factor*hvv)
        square=np.sum((u-b)**2,axis=1)
        row=prediction[offset:offset+len(items)]-factor*threshold
        worst=max(worst,float(np.max(abs(row-(true-sign*square)))))
        min_square=min(min_square,float(square.min()))
        offset+=len(items)
    if offset!=len(rhs) or worst>3e-8:raise ArithmeticError(("finite support algebra",offset,len(rhs),worst))
    return dict(maximum_identity_error=worst,smallest_nonnegative_square=min_square)
def endpoint(a,s,mag,li,ep):
    # The inherited image certificate carries a lower bound D0_upper+2*E on the terminal diameter.
    q=joint.Q
    coef=np.array([[q.from_float(float(v)) for v in row] for row in a],dtype=object)
    scale=[q.from_float(float(v)) for v in s]
    s0,s1=scale[0],scale[-1]
    if s1<0 or 1+s0<=0:raise ArithmeticError("terminal expansion and positive initial scale required")
    D=q(ep["global_D0_upper"]);M=q(ep["global_material_motion_lower"]);E=q(ep["global_image_motion_lower"])
    displacement=(mag*np.abs(coef)).sum(axis=1)
    lip=max((li*np.abs(coef)).sum(axis=1)+np.abs(scale))
    newD=(1+s0)*D+2*displacement[0]
    newM=M-(abs(s0)*D+s1*max(q(0),D-2*M))/2
    end=(1+s1)*(D+2*E)-2*displacement[-1]
    newE=(end-newD)/2
    return dict(D0_upper=str(newD),material_lower=str(newM),image_lower=str(newE),
        terminal_diameter_lower=str(end),ambient_Lip_upper=str(lip),
        certified=bool(newD<=q(9531,1000) and newM>=3*newD/10 and newE>0 and lip<1),
        initial_scale_increment=str(s0),terminal_scale_increment=str(s1),
        endpoint_landmarks_in_ambient_zero_sets=True)
def trial_scales(w,h,world,dH):
    """Choose an additional time-step amplitude against all actual three-Gram entries."""
    from scipy.optimize import minimize_scalar
    T=w[:,:,1:3];dT=world[:,:,1:3]
    Q0=T@base.transpose(T);L=dT@base.transpose(T);Q1=L+base.transpose(L);Q2=dT@base.transpose(dT)
    H=h[:,0];Z=dH[:,0]
    def evaluate(a):
        g=Q0+a*(Q1+a*Q2);m=H+a*Z
        dg=g[...,0,0]*g[...,1,1]-g[...,0,1]**2
        dh=m[...,0,0]*m[...,1,1]-m[...,0,1]**2
        if float(dg.min())<=0 or float(dh.min())<=0 or float(m[...,0,0].min())<=0:return 1e6
        trace=g[...,0,0]*m[...,1,1]+g[...,1,1]*m[...,0,0]-2*g[...,0,1]*m[...,0,1]
        hi=(trace+np.sqrt(np.maximum(trace*trace-4*dg*dh,0)))/2
        return float(max(np.max(np.log(hi/dh)),-np.min(np.log(dg/hi))))
    grid=np.array([0.,.03125,.0625,.125,.25,.5,.75,1.])
    prices=[evaluate(a) for a in grid];k=int(np.argmin(prices))
    lo,up=grid[max(0,k-1)],grid[min(len(grid)-1,k+1)]
    one=minimize_scalar(evaluate,bounds=(lo,up),method="bounded",options={"maxiter":18,"xatol":2e-4})
    best=float(np.rint(one.x*65536)/65536)
    return sorted({1.,.5,.25,.125,.0625,.03125,best},reverse=True),dict(grid=grid.tolist(),peak=prices,
           proposed=best,proposed_peak=evaluate(best),scope="metric along the full physical ray; geometry evaluated independently")
def stage(w,h,z,t,ep,lr,fc,o,x):
    centers,mids,C,A,B,n,r=base.make_templates(w,h,t,z)
    q,extra,pairs=critical.extend(w,z,t,(C,A,B,n,r),centers,x)
    grid=[int(np.argmin(abs(t-k/(base.KNOTS-1)))) for k in range(base.KNOTS)]
    q=(*q,w[grid,:2,0].copy())
    F=base.density(z,mids);basis=joint.make_full(h,F);mag,li=critical.sizes(q[:6]);li=li+5*mag/joint.Q.from_float(joint.MARK_RADIUS)
    gradient=joint.gradient(w,h,F,t,q);solver=joint.setup_direction(h,F,basis,gradient)
    parent=base.stats(lr,fc,o,x);cap=parent["peak"]
    bank=[[] for _ in t];exchange=[[set(),{}] for _ in t]
    collect(w,h,w,h,bank,1,3)
    records=[];best=None;winner=None
    def debt(s):
        return max(0.,max(s[k] for k in ("focal","rolling","opposite"))-1)
    old_debt=debt(parent)
    for turn in range(3):
        cuts,rhs=install(w,h,F,t,q,cap,bank,solver,ep);a,s,c,report=solver(w,h,z,t,F,q,mag,li,ep,lr,fc,o,x,exchange)
        dH=joint.delta_metric(basis,c);dW=base.world_update(w,t,q,a,s)-w
        proof=audit_support(cuts,rhs,bank,w+dW,np.r_[a.ravel(),s,c,0.,0.],h+dH,cap)
        rec=dict(exchange_round=turn,finite_separating_rows=len(rhs),finite_row_identity=proof,solve=report,trials=[])
        records.append(rec)
        alphas,rec["actual_metric_ray"]=trial_scales(w,h,dW,dH)
        for alpha in alphas:
            if alpha<=0:continue
            aa=alpha*a;ss=alpha*s;cc=alpha*c
            money=endpoint(aa,ss,mag,li,ep)
            if not money["certified"] or joint.positive(cc)<=0:continue
            y=w+alpha*dW;hh=h+alpha*dH;ll,ff,oo,xx=base.extrema(y,hh)
            st=base.stats(ll,ff,oo,xx);k=float(abs(joint.curvature(hh)).max())
            if alpha in (1.,.5):
                collect(w,h,y,hh,bank,1,3)
                for j in range(len(t)):
                    ids=np.r_[np.argsort(abs(ll[j]).max(axis=1))[-8:],np.argsort(ff[j].max(axis=1))[-8:]]
                    exchange[j][0].update(map(int,ids))
                    for _,i,b,opp in oo[j][:2]+xx[j][:2]:
                        P=w[j,:,0];N=base.unit(np.cross(w[j,:,1],w[j,:,2]));d=P[b]-P[i]
                        v=joint.R*critical.opposite(P,N,np.array([i]),np.array([b]))[0] if opp else 2*joint.R*abs(d@N[i])/(d@d)
                        exchange[j][1][(i,b,opp)]=(float(v),i,b,opp)
            dv=debt(st)
            # Separate geometry-first correction when newly held materials expose a real violation.
            if old_debt>1e-6:
                good=(dv<old_debt-2e-6 and st["peak"]<=parent["peak"]+.006 and st["rms"]<=parent["rms"]+.001)
                score=(dv,st["peak"]+.3*st["rms"])
            else:
                good=(dv<=max(2e-8,old_debt+1e-8) and st["peak"]<parent["peak"]-1e-6 and st["rms"]<=parent["rms"]+1e-6+.08*max(0.,parent["peak"]-st["peak"]))
                score=(st["peak"]+.3*st["rms"],dv)
            good=bool(good and k<1/joint.R**2)
            trial=dict(alpha=alpha,actual=st,absolute_target_curvature=k,admissible=good,endpoint_certificate=money)
            rec["trials"].append(trial)
            print("ACTUAL FINITE LOEWNER EXCHANGE",turn,alpha,st,dv,good,flush=True)
            if good and (best is None or score<best):
                best=score;aux=dict(centers=q[0],linear=q[1],quadratic=q[2],normal=q[3],radius=q[4],translation=q[5],anchor_xy=q[6],
                         world_co=aa,sim=ss,full_shared_coeff=cc,shared_basis_material=mids)
                winner=(trial,y,hh,ll,ff,oo,xx,aux)
        if turn==1 and best is not None:break
    return records,winner
def closed_integrals(w,z):
    """Signed first curvature and Gauss--Bonnet diagnostics on two independent periodic material lattices."""
    def sample(n,m,shift):
        q=z*np.array([n,m])-np.array(shift)
        sel=np.max(abs(q-np.rint(q)),axis=1)<5e-11
        ids=np.flatnonzero(sel)
        if len(ids)!=n*m:raise ArithmeticError(("closed lattice registry",n,m,len(ids)))
        w0=w[:,ids];T,G,N,B,K,_=base.shape(w0)
        area=np.linalg.norm(np.cross(T[:,:,0],T[:,:,1]),axis=-1);mean=.5*K.sum(axis=-1);gauss=K.prod(axis=-1)
        values=(mean*area).mean(axis=1);gb=(gauss*area).mean(axis=1)
        # Dilation variation and normal-only load coincide on the continuum closed surface.
        dilation=-(gauss*area*np.sum(w0[:,:,0]*N,axis=-1)).mean(axis=1)
        return dict(lattice=[n,m],mean_curvature_integral=values.tolist(),spread=float(np.ptp(values)),
                    endpoints=list(map(float,values[[0,-1]])),gauss_bonnet_error=float(abs(gb).max()),
                    dilation_variation_error=float(abs(values-dilation).max()))
    return dict(fine=sample(49,31,(.2717,.8179)),independent=sample(31,23,(.7183,.2973)),
                scope="numerical closed-surface integrals on each actual held time, not continuum bounds")
def main():
    parent=json.loads(base.file("parent",".json").read_text())
    if not parent["complete"] or parent["physical_layers"]!=6 or parent["phases"]!=301:
        raise ValueError("the independent expanded bank must be complete")
    with np.load(base.file("parent",".npz")) as src:
        w=src["registered_six"];h=src["common_two"];z=src["material"];t=src["phase_numerator_768"]/768
    ep=parent["endpoint_certificate_from_the_same_physical_body"]
    base.RADIUS=joint.R;base.geometric_pairs=critical.critical_pairs;base.pair_grad=critical.derivative;base.template=joint.template
    lr,fc,o,x=base.extrema(w,h)
    result=dict(parent_world=48248867071,expanded_size=[len(t),len(z)],initial=base.stats(lr,fc,o,x),history=[],complete=False,accepted=0)
    result["parent_curvature_integrals"]=closed_integrals(w,z)
    layers={}
    def save():
        Path(OUT+".json").write_text(json.dumps(result,indent=2))
        if result["accepted"]:
            p=Path(OUT+".partial.npz");np.savez_compressed(p,final_six=w,final_common_two=h,material=z,phases=t,**layers);p.replace(OUT+".npz")
    save()
    for n in range(2):
        trace,win=stage(w,h,z,t,joint.data(ep),lr,fc,o,x)
        result["history"].append(dict(trace=trace,selected=None))
        if win is None:save();break
        rec,w,h,lr,fc,o,x,aux=win
        ep=rec["endpoint_certificate"];result["history"][-1]["selected"]=rec
        layers.update({"layer_"+str(n)+"_"+k:v for k,v in aux.items()})
        result["accepted"]+=1;save()
    result.update(complete=True,final=base.stats(lr,fc,o,x),endpoint_certificate=ep)
    if result["accepted"]:result["selected_curvature_integrals"]=closed_integrals(w,z)
    save()
    print("COMPLETE FINITE SUPPORT OUTCOME",result["accepted"],result["final"],flush=True)
if __name__=="__main__":
    main()
