"""Registered shear variations on the actual 121-phase affine world, with two exactly fixed points."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from scipy import sparse
import clarabel
from flint import ctx
import r940_reconstruct_only_the_adaptive_intermediate_phases_of_the_returned_97_phase_torus_with_its_three_true_regularity_repairs as raw
import r940_differentiate_the_full_log_tensor_of_physical_material_splines_in_the_proved_global_torus_chart_with_a_shared_free_metric as tensor
import r940_certify_both_registered_endpoint_displacements_of_the_complete_material_spline_torus_by_exact_cardinal_weights_and_control_diameters as exact

NX,NY,NT=9,7,13
OUTPUT="two-exactly-marked-periodic-shears-on-the-actual-affine-torus"
PARENT="initial-affine-shape-and-local-material-update-on-the-true-121-phase-torus"
DISTRIBUTED="complete-121-phase-geometry-and-distributed-metric-continuation"
tr=tensor.tr

class TwoAnchors:
    def __init__(self,labels):
        self.labels=np.asarray(labels)
        n=NX*NY
        W=np.full((2,n),Q(0),object)
        for h,(x,y) in enumerate(labels):
            for i,v in exact.one_dimension(exact.exact(x),NX):
                for j,w in exact.one_dimension(exact.exact(y),NY):
                    W[h,i*NY+j]=v*w
        det=lambda i,j:W[0,i]*W[1,j]-W[1,i]*W[0,j]
        piv=max(((i,j) for i in range(n) for j in range(i+1,n)),key=lambda q:abs(det(*q)))
        h,k=piv
        d=det(h,k)
        if not d:raise ValueError("the two material evaluation rows are dependent")
        self.free=[i for i in range(n) if i not in piv]
        self.M=np.full((n,n-2),Q(0),object)
        for f,i in enumerate(self.free):
            self.M[i,f]=1
            self.M[h,f]=-det(i,k)/d
            self.M[k,f]=-det(h,i)/d
        if np.any(W@self.M):raise ArithmeticError("the cardinal coefficients omitted an exact mark equation")
        self.floatM=np.array(self.M,float)
        self.piv=piv
    def basis(self,z):
        return [np.asarray(b@self.floatM) for b in tensor.fit.spline_all(z,NX,NY)[:6]]
    def positive(self,u):
        # Dyadic free inputs, rational pivot rows, and convex cardinal derivative weights.
        data=np.vectorize(exact.exact,otypes=[object])(u)
        full=np.stack([self.M@c for c in data]).reshape(NT,NX,NY,2)
        xu=1+NX*(np.roll(full[:,:,:,0],-1,axis=1)-full[:,:,:,0])
        yv=1+NY*(np.roll(full[:,:,:,1],-1,axis=2)-full[:,:,:,1])
        return min(xu.flat),min(yv.flat)
    def map(self,z,c):
        b=self.basis(z)
        u=np.stack([a@c[:,0] for a in b],axis=-1)
        u[:,0]+=z[:,0]
        u[:,1]+=1
        t=np.stack((u[:,0]%1,z[:,1]),axis=1)
        v=np.stack([a@c[:,1] for a in self.basis(t)],axis=-1)
        q=np.stack((u[:,0],z[:,1]+v[:,0]),axis=1)%1
        J=np.stack((u[:,1],v[:,1]*u[:,1],u[:,2],1+v[:,1]*u[:,2]+v[:,2]),axis=-1).reshape(-1,2,2)
        H=np.stack((u[:,3],v[:,3]*u[:,1]**2+v[:,1]*u[:,3],
                    u[:,4],(v[:,3]*u[:,2]+v[:,4])*u[:,1]+v[:,1]*u[:,4],
                    u[:,5],v[:,3]*u[:,2]**2+2*v[:,4]*u[:,2]+v[:,5]+v[:,1]*u[:,5]),axis=-1).reshape(-1,3,2)
        return q,J,H

def pullback(W,J,H):
    second=np.stack((W[:,3],W[:,4],W[:,4],W[:,5]),axis=1).reshape(-1,2,2,3)
    first=W[:,1:3]
    u=np.einsum("pia,pjb,pabc->pijc",J,J,second,optimize=True)
    return np.concatenate((W[:,:1],J@first,np.stack((u[:,0,0],u[:,0,1],u[:,1,1]),axis=1)+H@first),axis=1)

def loads(W,L):
    second=np.stack((W[...,3,:],W[...,4,:],W[...,4,:],W[...,5,:]),axis=-2).reshape(W.shape[:-2]+(2,2,3))
    position=np.einsum("...ad,...kad->...k",L,second,optimize=True)
    derivative=L@tr(W[...,1:3,:])
    return np.stack((position,derivative[...,0,:],derivative[...,1,:]),axis=-2)

def tangent(W,V,DV):
    second=np.stack((W[...,3,:],W[...,4,:],W[...,4,:],W[...,5,:]),axis=-2).reshape(W.shape[:-2]+(2,2,3))
    shift=np.einsum("...k,...kad->...ad",V,second,optimize=True)
    return shift+DV@W[...,1:3,:]

def design_rows(fields,times,sites,ids,local):
    n=2*fields[0].shape[1]
    b=sum(fields[j][sites,:,None]*local[:,j,None,:] for j in range(3)).reshape(len(sites),n)
    rows=[]
    for k in range(NT):
        rows.append(sparse.csr_matrix(times[ids,k,None]*b))
    return sparse.hstack(rows,format="csr")

def fit_step(m,anchors,z,t,weights):
    B=anchors.basis(z)
    a=abs(m.logs)
    chosen=set()
    for j,cur in enumerate(a):
        for k in range(2):
            for sign in (-1,1):
                for p in np.argsort(-sign*m.logs[j,:,k],kind="stable")[:12]:
                    chosen.add((j,int(p),k,sign))
    for idx in np.argpartition(a.ravel(),-2600)[-2600:]:
        i,p,k=np.unravel_index(idx,a.shape);chosen.add((int(i),int(p),int(k),int(np.sign(m.logs[i,p,k]))))
    entries=np.array(sorted(chosen))
    i,p,k,sign=entries.T
    vec=m.U[i,p,:,k]
    load=2*(tr(m.L)[p]@vec[...,None])@(vec[:,None,:]@m.T[i,p])
    load*= (sign/m.lam[i,p,k])[:,None,None]
    A=design_rows(B,m.W,p,i,loads(m.X[i,p],load))
    n=A.shape[1]
    rms=np.sqrt(np.einsum("tp,tpij,tpij->",weights,m.R,m.R,optimize=True)/2)
    L=2*tr(m.L)[None]@m.logdiff(m.R*weights[:,:,None,None]/(2*rms))@m.T
    weights3=loads(m.X,L)
    per_t=sum(np.einsum("fp,tpk->tfk",B[j].T,weights3[:,:,j,:],optimize=True) for j in range(3))
    g=np.einsum("tl,tfk->lfk",m.W,per_t,optimize=True).ravel()
    # Full positive quadratic regularization stabilizes the many inactive material coefficients.
    ep=sparse.hstack((A,-np.ones((len(i),1))),format="csr")
    cap=np.full(n,.004)
    aabb=sparse.hstack((sparse.eye(n),sparse.csr_matrix((n,1))),format="csr")
    C=sparse.vstack((ep,aabb,-aabb),format="csc")
    h=np.r_[-sign*m.logs[i,p,k],cap,cap]
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=150
    sol=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,16.),0],format="csc"),np.r_[.75*g,1.],C,h,[clarabel.NonnegativeConeT(len(h))],cfg).solve()
    if str(sol.status) not in ("Solved","AlmostSolved"):raise ArithmeticError(("material QP",str(sol.status)))
    c=np.array(sol.x[:-1]).reshape(NT,-1,2)
    rng=np.random.default_rng(7311)
    d=rng.normal(size=c.shape);d/=np.max(abs(d))
    dt=np.einsum("tk,kfa->tfa",m.W,d,optimize=True)
    V=np.einsum("pf,tfa->tpa",B[0],dt,optimize=True)
    DV=np.stack([np.einsum("pf,tfa->tpa",v,dt,optimize=True) for v in B[1:3]],axis=2)
    delta=tangent(m.X,V,DV);dc=(m.L[None]@delta)@tr(m.T)
    ratio=float(np.max(abs((A@d.ravel())-sign*np.einsum("pi,pij,pj->p",vec,(dc+tr(dc))[i,p],vec)/m.lam[i,p,k])))
    rmserr=float(abs(g@d.ravel()-np.sum((dc+tr(dc))*(m.logdiff(m.R)*weights[:,:,None,None])/(2*rms))))
    if max(ratio,rmserr)>1e-8:raise ArithmeticError(("actual material transpose",ratio,rmserr))
    return c,dict(rows=len(i),coefficients=n,xmax=float(abs(c).max()),peak_linear=float(sol.x[-1]),rms_slope=float(g@c.ravel()),spectral_row_error=ratio,distributed_error=rmserr)

def proxy_velocity(c,anchors,z,m):
    B=anchors.basis(z)
    dt=np.einsum('tk,kfa->tfa',m.W,c,optimize=True)
    U=np.einsum("pf,tfa->tpa",B[0],dt,optimize=True)
    DU=np.stack([np.einsum("pf,tfa->tpa",b,dt,optimize=True) for b in B[1:3]],axis=2)
    return m.L[None]@tangent(m.X,U,DU)

def price_proxy(alpha,velocity,m,weights):
    T=m.T+alpha*velocity
    sq=np.log(np.linalg.eigvalsh(T@tr(T)))
    return float(abs(sq).max()),float(np.sqrt((weights[:,:,None]*sq**2).sum()/2))

def restore_world():
    raw.clear_source_duplicates()
    rec=raw.receipt.unique
    with np.load(rec("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as a,np.load(
            rec("post-interval-contact-torus-continuation.npz")) as e,np.load(rec(DISTRIBUTED+".npz")) as f,np.load(rec(PARENT+".npz")) as g:
        layers=np.stack([a["reduced_controls"],a["complete_controls"],*e["extra_world_layers"],*f["extra_world_layers"]])
        affine=g["physical_material_coefficients"]
    if layers.shape!=(8,13,135,3) or affine.shape!=(13,138,3):raise ValueError(("true physical layer stack",layers.shape,affine.shape))
    model=raw.surface.Model()
    def sample(t,z):
        w,T,_=model.at(t,z)
        y,_=raw.surface.registered_six(model,t,z,w,T)
        B=tensor.fit.spline_all(z,15,9)[:6]
        for k,a in raw.surface.real.time_weights(t,13):
            C=float(a)*layers[:,k].sum(axis=0)
            y+=np.stack([b@C for b in B],axis=1)
        c=sum(float(a)*affine[k] for k,a in raw.surface.real.time_weights(t,13))
        # The single saved affine candidate acts on the already completed F3.
        return y@(np.eye(3)+c[135:])+np.stack([b@c[:135] for b in B],axis=1)
    return sample

def material_weights(t,z):
    coords=raw.surface.family.chart.grid(49,31,(.2717,.8179))
    ids={tuple(q):i for i,q in enumerate(z)}
    wz=np.zeros(len(z));wz[[ids[tuple(q)] for q in coords]]=1/len(coords)
    h=np.r_[np.diff(t)[0]/2,(t[2:]-t[:-2])/2,np.diff(t)[-1]/2]
    if abs(wz.sum()-1)+abs(h.sum()-1)>1e-13:raise ArithmeticError("incomplete area-time quadrature")
    return h[:,None]*wz[None,:]

def main():
    ctx.prec=144
    rec=raw.receipt.unique
    parent=json.loads(rec(PARENT+".json").read_text())
    if not parent["complete"] or parent["parent"]!=48226087669 or parent["best"]["turn"]!=1:
        raise ArithmeticError("missing actual selected G2 field")
    with np.load(rec(PARENT+".npz")) as f:
        t=f["phase"];z=f["material"];W=f["final_six"];H=f["final_common_two"]
    if W.shape!=(121,1612,6,3):raise ValueError(("input registry",W.shape))
    weights=material_weights(t,z)
    m=tensor.JetTensor(W,H[:,0],z,t)
    phi=TwoAnchors(z[:2])
    c,checks=fit_step(m,phi,z,t,weights)
    oldrms=np.sqrt(np.sum(weights[:,:,None]*m.logs**2)/2)
    oldpeak=float(abs(m.logs).max())
    if abs(oldpeak-parent["best"]["log"])+abs(oldrms-parent["best"]["distributed_rms"])>2e-11:
        raise ArithmeticError("mismatched physical parent or fixed metric")
    sample=restore_world()
    nodes=[Q(round(float(v)*192),192) for v in t]
    if max(abs(float(q)-v) for q,v in zip(nodes,t))>1e-15:raise ValueError("phase denominator")
    ids=np.unique([0,1,3,135,260,472,1044,1411,len(z)-1])
    recheck=[]
    for j in (0,13,61,101,120):
        val=sample(nodes[j],z[ids])
        recheck.append(float((abs(W[j,ids]-val)/(1+abs(W[j,ids]))).max()))
    if max(recheck)>1e-7:raise ArithmeticError(("actual unshifted world reconstruction",recheck))
    velocity=proxy_velocity(c,phi,z,m)
    options=[]
    for exponent in range(8):
        l=2.**(-exponent);candidate=l*c
        a,b=phi.positive(candidate)
        if min(a,b)<=Q(1,4):continue
        M,R=price_proxy(l,velocity,m,weights)
        options.append((M+.75*R,l,M,R,str(a),str(b)))
    options.sort()
    base=dict(phase_count=121,material_count=len(z),physical_parent=48229319216,
              selected_physical_parent_turn=1,marked_material_points=z[:2].tolist(),free_basis_indices=phi.free,
              pivot_indices=phi.piv,shape_kept_fixed=True,comparison_metric_kept_fixed=True,
              origin_max_log=oldpeak,origin_rms=oldrms,root_reconstruction=recheck,
              candidate_options=options,lie_rows=checks,parent_directed_endpoints=parent["best"]["directed_endpoints"],
              complete=False,trials=[],accepted_count=0)
    def write():
        Path(OUTPUT+".json").write_text(json.dumps(base,indent=2))
    write()
    print("MATERIAL LIE AND ANCHOR CHECK",json.dumps(dict(differential=checks,root_checks=recheck,
          predicted=options[0][:4] if options else [],old=[oldpeak,oldrms])),flush=True)
    if not options:raise ArithmeticError("all proposed material maps lose the directed Jacobian margin")
    winner=None
    for opt in options[:2]:
        _,alpha,_,_,a,b=opt
        candidate=alpha*c
        V=np.einsum("tk,kfa->tfa",m.W,candidate,optimize=True)
        vals=[];qs=[];wnew=np.zeros_like(W)
        cap=0.;rolling=0.;worst=None
        for j,phase in enumerate(nodes):
            q,J,C=phi.map(z,V[j])
            q[:2]=z[:2]  # Their exact rational spline evaluations vanish.
            w=pullback(sample(phase,q),J,C);wnew[j]=w
            T=m.L@w[:,1:3];log=np.log(np.linalg.eigvalsh(T@tr(T)));vals.append(log)
            metric=raw.metrics(w,H[:,0])
            cap=max(cap,metric['focal']);rolling=max(rolling,metric['rolling'])
            if worst is None or metric['log']>worst[0]:worst=(metric['log'],j)
            qs.append(float(np.linalg.det(J).min()))
            if j in (0,30,60,90,120):
                print("TRUE SHIFTED MATERIALS",alpha,j,metric["log"],metric["focal"],metric["rolling"],flush=True)
        vals=np.array(vals)
        peak=float(abs(vals).max());distributed=float(np.sqrt(np.sum(weights[:,:,None]*vals**2)/2))
        fixed=float(abs(wnew[:,:2,0]-W[:,:2,0]).max())
        if fixed>2e-7:raise ArithmeticError(("two genuine fixed marks",fixed))
        result=dict(alpha=alpha,max_log=peak,distributed_rms=distributed,max_focal=cap,max_rolling=rolling,
              directed_global_shear_derivative_lowers=[a,b],sampled_min_Jacobian=min(qs),
              independent_mark_error=fixed,worst=list(map(int,np.unravel_index(abs(vals).argmax(),vals.shape))))
        base["trials"].append(result)
        if peak<oldpeak and distributed<oldrms:
            base["accepted_count"]=1;base["best"]=result
            np.savez_compressed(OUTPUT+".npz",phases=t,material=z,final_six=wnew,final_common_two=H,
                  two_shear_free_coefficients=candidate,pivots=np.array(phi.piv),free_basis=phi.free,
                  material_marks=z[:2],accepted_scale=alpha)
            winner=result
        write()
        print("TRUE REGISTERED TRIAL",json.dumps(result),flush=True)
        if winner is not None:break
    base["complete"]=True;write()
    if winner is None:np.savez_compressed(OUTPUT+".npz",proposed_shear_free_coefficients=c,phases=t,material=z)
    print("RESULT "+json.dumps(dict(accepted=base["accepted_count"],trials=base["trials"],old=[oldpeak,oldrms],checks=checks)),flush=True)

if __name__=="__main__":
    main()
