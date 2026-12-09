"""Joint physical torus steps with two endpoint landmarks and a complete spatially varying shared SPD response."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
import r940_solve_for_supported_physical_torus_deformations_using_the_true_normalized_critical_radius_of_every_opposite_normal_pair as critical
base=critical.base
R=critical.R
D_LIMIT=critical.D_LIMIT
OUT="landmark-preserving-local-world-and-full-spatial-tensor-on-the-actual-critical-radius-torus"
MARK_RADIUS=.72
def product(x,y):
    r=np.empty_like(x*y);r[:,0]=x[:,0]*y[:,0]
    for i in (1,2):r[:,i]=x[:,0]*y[:,i]+x[:,i]*y[:,0]
    for a,(i,j) in enumerate(base.SECOND,3):
        r[:,a]=x[:,0]*y[:,a]+x[:,a]*y[:,0]+x[:,1+i]*y[:,1+j]+x[:,1+j]*y[:,1+i]
    return r
def power(x,p):
    g=np.zeros_like(x);v=x[:,0]
    g[:,0]=v**p;d=p*v**(p-1);dd=p*(p-1)*v**(p-2)
    g[:,1:3]=d[:,None]*x[:,1:3]
    for a,(i,j) in enumerate(base.SECOND,3):g[:,a]=d*x[:,a]+dd*x[:,i+1]*x[:,j+1]
    return g
def gate(w,anchor):
    y=w[:,0]-anchor;r2=MARK_RADIUS**2;q=np.sum(y*y,axis=1)/r2
    J=np.zeros((len(w),6));J[:,0]=1;i=q<1
    if not np.any(i):return J
    q=q[i];a=y[i];ww=w[i];T=ww[:,1:3];d=2*np.einsum("pi,pai->pa",a,T)/r2
    f=1-q;J[i,0]=1-(1+5*q)*f**5;v=30*q*f**4;dv=30*f**3*(1-5*q)
    J[i,1:3]=v[:,None]*d
    for j,(b,c) in enumerate(base.SECOND,3):
        d2=2*np.sum(T[:,b]*T[:,c]+a*ww[:,j],axis=1)/r2
        J[i,j]=v*d2+dv*d[:,b]*d[:,c]
    return J
def template(q,w,k,j):
    t=critical.templates(q[:6],w,k,j)
    support=np.any(t!=0,axis=(1,2))
    if not np.any(support):return t
    y=w[support];a,b=q[6][k];mask=product(gate(y,a),gate(y,b))
    t[support]=product(t[support],mask[:,:,None]);return t
def make_full(H,F):
    a=power(H[:,:,0,0],.5);b=product(H[:,:,1,0],power(a,-1));c=power(H[:,:,1,1]-product(b,b),.5)
    basis=np.zeros((len(H),6,2,2,3*F.shape[2]));n=F.shape[2]
    for i,j,v,k in ((0,0,product(a,a),0),(0,1,product(a,b),0),(0,1,product(a,c),2),
                     (1,1,product(b,b),0),(1,1,product(c,c),1),(1,1,2*product(b,c),2)):
        h=product(v[:,:,None],F);basis[:,:,i,j,k*n:(k+1)*n]=h
        if i!=j:basis[:,:,j,i,k*n:(k+1)*n]=h
    return basis
def curvature(H):
    g=H[:,0];inv=np.linalg.inv(g);D=H[:,1:3]
    G=np.empty((len(g),2,2,2),dtype=H.dtype)
    for i in range(2):
        for j in range(2):G[:,i,j]=np.einsum("pik,pk->pi",inv,(D[:,i,:,j]+D[:,j,:,i]-D[:,:,i,j]))/2
    def dot(i,j,k,l):return np.einsum("pi,pij,pj->p",G[:,i,j],g,G[:,k,l])
    return (H[:,4,0,1]-.5*(H[:,5,0,0]+H[:,3,1,1])+dot(0,1,0,1)-dot(0,0,1,1))/np.linalg.det(g)
def dK(H,B):
    step=1e-25
    return np.column_stack([curvature(H+1j*step*v).imag/step for v in np.moveaxis(B,-1,0)])
def features(L,V,F):
    v=base.transpose(L)@V
    a=v[:,0];b=v[:,1]
    return np.concatenate([m[:,:,None]*F[:,None,:] for m in (a*a,b*b,2*a*b)],axis=2).reshape(-1,3*F.shape[1])
def gradient(w,H,F,t,q):
    nt,nz=w.shape[:2];ns=q[0].shape[1];nf=3*F.shape[-1]
    A=np.zeros((base.KNOTS,ns));S=np.zeros(base.KNOTS);C=np.zeros(nf);cost=0.
    L=np.linalg.cholesky(H[:,0]);G0=np.linalg.inv(L);knots,f=base.splines(t)
    for it,(k,u) in enumerate(zip(knots,f)):
        Y=w[it];T=Y[:,1:3]
        v,U=base.spectral(T@base.transpose(T),G0);ell=np.log(v);cost+=np.sum(ell**2)
        C-=ell.ravel()@features(L,U,F[:,0])
        vel=np.einsum("pij,pic->pjc",U,T)
        for kk,a in ((k,1-u),(k+1,u)):
            if not a:continue
            S[kk]+=a*2*np.sum(ell)
            for j in range(ns):
                dw=template(q,Y,kk,j)
                ray=np.einsum("pij,pic->pjc",U,dw[:,1:3])
                A[kk,j]+=a*np.sum(2*ell*np.sum(ray*vel,axis=2)/v)
    rms=np.sqrt(cost/(2*nt*nz))
    return np.r_[A.ravel(),S,C,0,0]/(2*nt*nz*rms)
def setup_direction(H,F,B,rmsg):
    src=getsource(base.direction)
    def rep(before,after):
        nonlocal src
        if src.count(before)!=1:raise ValueError(("changed fixed physical constructor",before))
        src=src.replace(before,after)
    src=src.replace("9.55","D_LIMIT")
    rep("nF=fields.shape[-1]","nF=3*fields.shape[-1]")
    rep("f=np.repeat(fields[mid,0],2,axis=0)","f=features(np.linalg.cholesky(H[mid,0]),U,fields[mid,0])")
    rep("single(np.r_[np.arange(ns),np.arange(nZ-ns,nZ),nZ],np.r_[np.asarray(mag[0],float),np.asarray(mag[-1],float),-D0/2],motion-3*D_LIMIT/10-1e-9)",
        "single([nZ],[-D0/2],motion-3*D_LIMIT/10-1e-9)")
    rep("K,lap=metric_geometry(H,fields);lim=max(.955**-2,abs(K).max()+2e-10)","K=curvature(H);lim=max(RADIUS**-2,abs(K).max()+2e-10)")
    rep("B=-.5*sign*lap-lim*fields[:,0]","B=sign*curvature_derivative")
    rep("mat=sparse.vstack(matrices,format=\"csr\");rhs=np.concatenate(values)","matrices.append(sparse.csr_matrix(rmsg[None]));values.append([0.]);mat=sparse.vstack(matrices,format=\"csr\");rhs=np.concatenate(values)")
    rep("target[:nZ]=.0004/nZ","target[:nZ]=.0004/nZ;target+=1.5*rmsg")
    scope=dict(base.__dict__,features=features,curvature=curvature,D_LIMIT=D_LIMIT,rmsg=rmsg,curvature_derivative=dK(H,B))
    exec(src,scope)
    return scope["direction"]
def endpoint(a,s,mag,li,ep):
    ans=base.field_size_price(None,a,s,mag,li,ep);D=Q(ep["global_D0_upper"])
    bounds=Q(ep["global_material_motion_lower"])-abs(Q.from_float(float(s[0])))*D/2
    ans["material_lower"]=str(bounds)
    nd=Q(ans["D0_upper"])
    ans["certified"]=bool(nd<=Q(9531,1000) and bounds>=3*nd/10 and Q(ans["image_lower"])>0 and Q(ans["ambient_Lip_upper"])<1)
    ans["endpoint_landmarks_in_ambient_zero_sets"]=True
    return ans
def data(ep):
    return {k:ep[v] for k,v in zip(("global_D0_upper","global_material_motion_lower","global_image_motion_lower"),("D0_upper","material_lower","image_lower"))}
def delta_metric(B,c):
    return np.einsum("psijc,c->psij",B,c,optimize=True)
def positive(c):
    a,b,d=np.reshape(c,(3,-1))
    L=lambda x:sum(abs(Q.from_float(float(v))) for v in x)
    return Q(1)-max(L(a)+L(d),L(b)+L(d))
def refine(w,h,z,t,ep,lr,fc,o,x):
    centers,mids,C,A,B,n,r=base.make_templates(w,h,t,z)
    q,extra,pairs=critical.extend(w,z,t,(C,A,B,n,r),centers,x)
    ks=[int(np.argmin(abs(t-k/(base.KNOTS-1)))) for k in range(base.KNOTS)]
    q=(*q,w[ks,:2,0,:].copy());G=base.density(z,mids)
    mag,li=critical.sizes(q[:6]);li=li+5*mag/Q.from_float(MARK_RADIUS)
    b=make_full(h,G);gr=gradient(w,h,G,t,q)
    solver=setup_direction(h,G,b,gr);ps=base.stats(lr,fc,o,x)
    exchange=[[set(),{}] for _ in t];best=None;chosen=None;tests=[];steps=[]
    for turn in range(2):
        co,ss,dm,info=solver(w,h,z,t,G,q,mag,li,ep,lr,fc,o,x,exchange);steps.append(info)
        d=delta_metric(b,dm);world=base.world_update(w,t,q,co,ss)-w
        drms=gr@np.r_[co.ravel(),ss,dm,0,0]
        def actual_rms(sign):
            T=w[:,:,1:3]+sign*2e-4*world[:,:,1:3]
            W=np.linalg.inv(np.linalg.cholesky(h[:,0]+sign*2e-4*d[:,0]));v=np.linalg.eigvalsh(W@(T@base.transpose(T))@base.transpose(W))
            return np.sqrt(np.mean(np.log(v)**2))
        err=abs((actual_rms(1)-actual_rms(-1))/4e-4-drms)
        if err>2e-7:raise ArithmeticError(("full actual RMS derivative",err))
        info["full_RMS_FD"]=float(err);info["full_RMS_derivative"]=float(drms)
        kh=dK(h,b)@dm;ke=abs((curvature(h+1e-5*d)-curvature(h-1e-5*d))/2e-5-kh).max()
        if ke>3e-6:raise ArithmeticError(("shared SPD curvature derivative",ke))
        info["full_K_FD"]=float(ke)
        for alpha in (1.,.5,.25,.125,.0625):
            a=alpha*co;s=alpha*ss;c=alpha*dm
            money=endpoint(a,s,mag,li,ep);spd=positive(c)
            if not money["certified"] or spd<=0:continue
            y=w+alpha*world;H=h+alpha*d;l2,k2,o2,x2=base.extrema(y,H)
            state=base.stats(l2,k2,o2,x2);K=float(abs(curvature(H)).max())
            record=dict(turn=turn,alpha=alpha,actual=state,endpoint_certificate=money,positive_tensor_lower=str(spd),target_K=K)
            tests.append(record)
            if alpha>=.5:
                for it in range(len(t)):
                    exchange[it][0].update(map(int,np.r_[np.argsort(abs(l2[it]).max(axis=1))[-7:],np.argsort(k2[it].max(axis=1))[-4:]]))
                    for _,i,j,opp in o2[it][:2]+x2[it][:2]:
                        X=w[it,:,0];N=base.unit(np.cross(w[it,:,1],w[it,:,2]));wd=X[j]-X[i]
                        val=R*critical.opposite(X,N,np.array([i]),np.array([j]))[0] if opp else 2*R*abs(wd@N[i])/(wd@wd)
                        exchange[it][1][(i,j,opp)]=(float(val),i,j,opp)
            good=state["peak"]<ps["peak"]-5e-7 and state["rms"]<=ps["rms"]+2e-7 and K<1/R**2
            good &= all(state[k]<=max(1.,ps[k])+1e-8 for k in ("focal","rolling","opposite"))
            score=state["peak"]+.8*state["rms"]
            print("REAL FULL SPD AND WORLD TRIAL",turn,alpha,state["peak"],state["rms"],state["focal"],state["rolling"],state["opposite"],K,good,flush=True)
            if good and (best is None or score<best):
                best=score;aux=dict(centers=q[0],linear=q[1],quadratic=q[2],normal=q[3],radius=q[4],translation=q[5],
                    anchor_xy=q[6],world_co=a,sim=s,full_shared_coeff=c,shared_basis_material=mids)
                chosen=(record,y,H,l2,k2,o2,x2,aux)
        if chosen is not None:break
    return chosen,tests,steps
def main():
    start=json.loads(base.file("parent",".json").read_text());selected=start["selected"]
    if not start["completed"] or not selected or start["parent_run"]!=48246307709:
        raise ValueError("require the selected normalized-contact continuation")
    with np.load(base.file("parent",".npz")) as f:
        w=f["final_six"];h=f["final_common_two"];z=f["material"];t=f["phases"]
    base.RADIUS=R;base.geometric_pairs=critical.critical_pairs;base.pair_grad=critical.derivative;base.template=template
    ep=selected["endpoint_certificate"];lr,fc,o,x=base.extrema(w,h)
    summary=dict(parent_run=48247405760,initial=base.stats(lr,fc,o,x),history=[],complete=False)
    aux={};n=0
    def write():
        Path(OUT+".json").write_text(json.dumps(summary,indent=2))
        if n:
            temp=Path(OUT+".partial.npz")
            np.savez_compressed(temp,final_six=w,final_common_two=h,material=z,phases=t,accepted_layer_count=n,**aux)
            temp.replace(OUT+".npz")
    write()
    for stage in range(4):
        chosen,trials,steps=refine(w,h,z,t,data(ep),lr,fc,o,x)
        info=dict(stage=stage,steps=steps,trials=trials,selected=None)
        summary["history"].append(info)
        if chosen is None:
            write();break
        record,w,h,lr,fc,o,x,vals=chosen
        info["selected"]=record
        for k,v in vals.items():aux["stage_"+str(stage)+"_"+k]=v
        ep=record["endpoint_certificate"];n+=1;summary["accepted_physical_layers"]=n
        write();print("ACCEPTED INDEPENDENT FULL SPD AND WORLD",n,json.dumps(record),flush=True)
    summary["complete"]=True;summary["accepted_physical_layers"]=n
    if n:summary["final"]=dict(actual=base.stats(lr,fc,o,x),endpoint_certificate=ep)
    write();print("COMPLETE FULL SPD AND ANCHORED WORLD",n,json.dumps(summary.get("final",summary["initial"])),flush=True)
if __name__=="__main__":
    main()
