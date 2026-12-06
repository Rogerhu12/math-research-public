"""Actual six-jet focal loads and their exact reverse through r*sigma(Z)."""
import numpy as np

def multiply_pullback(other,cotangent):
    out=np.empty_like(cotangent)
    out[:,0]=np.sum(other*cotangent,axis=1)
    out[:,1]=other[:,0]*cotangent[:,1]+2*other[:,1]*cotangent[:,3]+other[:,2]*cotangent[:,4]
    out[:,2]=other[:,0]*cotangent[:,2]+other[:,1]*cotangent[:,4]+2*other[:,2]*cotangent[:,5]
    out[:,3:]=other[:,0,None]*cotangent[:,3:]
    return out

def world_jet_pullback(h,r,Z,load):
    x,z=Z[:,:,0],Z[:,:,1]
    one=h.const(np.ones(len(r)))
    q=h.mul(x,x)+h.mul(z,z)
    v=h.inv(one+q);w=h.mul(r,v)
    lx=multiply_pullback(w,2*load[:,:,0])
    lz=multiply_pullback(w,2*load[:,:,2])
    lw=multiply_pullback(x,2*load[:,:,0])+multiply_pullback(z,2*load[:,:,2])
    lw+=multiply_pullback(one-q,load[:,:,1])
    lq=-multiply_pullback(w,load[:,:,1])
    lr=multiply_pullback(v,lw)
    lv=multiply_pullback(r,lw)
    lq-=multiply_pullback(h.mul(v,v),lv)
    lx+=2*multiply_pullback(x,lq);lz+=2*multiply_pullback(z,lq)
    return lr,np.stack((lx,lz),axis=-1)

def negative_part(A):
    values,vectors=np.linalg.eigh(A)
    values=np.minimum(values,0.)
    return (vectors*values[:,None,:])@vectors.swapaxes(1,2),np.sum(values*values,axis=1)

def actual_focal_objective(h,r,Z,weight,rho,focal_weight,support_weight,need_gradient):
    F=h.inverse_map(Z.transpose(2,0,1),r)
    tang=F[:,1:3]
    G=tang@tang.swapaxes(1,2)
    cross=np.cross(tang[:,0],tang[:,1])
    area=np.linalg.norm(cross,axis=1)
    if np.min(area)<=1.e-12:return None
    N=cross/area[:,None]
    second=np.einsum("nij,nj->ni",F[:,3:],N)
    II=second[:,[0,1,1,2]].reshape(-1,2,2)
    positive,positive_cost=negative_part(G+rho*II)
    negative,negative_cost=negative_part(G-rho*II)
    error=G-np.eye(2)
    support=np.einsum("ni,ni->n",F[:,0],N)
    violation=np.minimum(support-rho,0.)
    terms=dict(metric=float(.5*np.sum(weight[:,None,None]*error**2)),
        focal=float(.5*focal_weight*np.sum(weight*(positive_cost+negative_cost))),
        support=float(.5*support_weight*np.sum(weight*violation**2)))
    result=dict(objective=sum(terms.values()),terms=terms,F=F,N=N,G=G,err=error,
        support=support,min_area=float(np.min(area)))
    if not need_gradient:return result
    qG=weight[:,None,None]*(error+focal_weight*(positive+negative))
    qB=rho*focal_weight*weight[:,None,None]*(positive-negative)
    load=np.zeros_like(F)
    load[:,3]=qB[:,0,0,None]*N
    load[:,4]=2*qB[:,0,1,None]*N
    load[:,5]=qB[:,1,1,None]*N
    qN=qB[:,0,0,None]*F[:,3]+2*qB[:,0,1,None]*F[:,4]+qB[:,1,1,None]*F[:,5]
    qs=support_weight*weight*violation
    load[:,0]+=qs[:,None]*N
    qN+=qs[:,None]*F[:,0]
    qcross=(qN-N*np.einsum("ni,ni->n",N,qN)[:,None])/area[:,None]
    load[:,1:3]=2*qG@tang
    load[:,1]+=np.cross(tang[:,1],qcross)
    load[:,2]+=np.cross(qcross,tang[:,0])
    qr,qz=world_jet_pullback(h,r,Z,load)
    result.update(radial_direct=qr,sphere_direct=qz)
    return result


from pathlib import Path
from types import SimpleNamespace
import argparse,hashlib,json,time
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
import old_adjoint as old
h=old.h

def dump(path,value):
    Path(path).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")

def select_local_centers(xi,labels,old_gram,old_kappa,bound,rho):
    p=xi[:,0];level=bound.radial_level(p)
    score=old_gram+.15*np.maximum(rho*old_kappa-1,0)
    centers=[];scales=[];groups=[]
    for label,spacing,maximum in ((2,.028,40),(1,.05,18),(0,.06,18)):
        candidates=np.flatnonzero((labels==label)&(level<.98)&(score>.01))
        candidates=candidates[np.argsort(-score[candidates],kind="stable")]
        local=[]
        for idx in candidates:
            if local and min(np.linalg.norm(p[idx]-p[np.asarray(local)],axis=1))<spacing:
                continue
            local.append(int(idx))
            if len(local)>=maximum:break
        centers.extend(p[local]);scales.extend([2.7*spacing]*len(local))
        groups.append(dict(label=label,selected=len(local),separation=spacing,support=2.7*spacing))
    return np.asarray(centers).reshape(-1,2),np.asarray(scales),groups

def kernel_operators(xi,mask,centers,scales):
    n=len(xi);m=len(centers);tree=cKDTree(xi[:,0]);rows=[];cols=[]
    for j,(c,s) in enumerate(zip(centers,scales)):
        ids=tree.query_ball_point(c,s)
        rows.extend(ids);cols.extend([j]*len(ids))
    i=np.asarray(rows,dtype=int);j=np.asarray(cols,dtype=int)
    w=xi[i,0]-centers[j];scale=scales[j]
    q=np.maximum(1-np.sum(w*w,axis=1)/scale**2,0)
    dw=-10*q[:,None]**4*w/scale[:,None]**2
    H=80*q[:,None,None]**3*w[:,:,None]*w[:,None,:]/scale[:,None,None]**4
    H-=10*q[:,None,None]**4*np.eye(2)[None]/scale[:,None,None]**2
    T=xi[i,1:3]
    grad=np.einsum("nij,nj->ni",T,dw)
    A=T@H@T.swapaxes(1,2)
    Hess=A[:,[0,0,1],[0,1,1]]+np.einsum("nij,nj->ni",xi[i,3:],dw)
    entries=h.mul(mask[i],np.column_stack((q**5,grad,Hess)))
    return [sp.coo_matrix((entries[:,k],(i,j)),shape=(n,m)).tocsr() for k in range(6)]

class CombinedBasis:
    def __init__(self,old_basis,extra,centers,scales):
        self.op=[sp.hstack((A,B),format="csr") for A,B in zip(old_basis.op,extra)]
        self.dim=self.op[0].shape[1]
        self.old_centers=old_basis.cen.copy()
        self.extra_centers=centers;self.extra_scales=scales
    def apply(self,c):
        return np.stack([A@c for A in self.op],axis=1)

class FocalProblem(old.WholeProblem):
    def __init__(self,cfg):
        super().__init__(.115)
        self.rho=float(cfg["rho"])
        self.focal_weight=float(cfg["focal_weight"])
        self.support_weight=float(cfg["support_weight"])
        saved=np.load("previous/actual-global-radial-adjoint-final.npz")
        restored=self.rbase+self.B.apply(saved["radial_coefficients"])
        self.restored_difference=float(np.max(abs(restored-saved["radial_two_jet"])))
        if self.restored_difference>2.e-10:raise ArithmeticError("Changed retained radial field")
        self.old_diagnostics=dict(gram=float(max(saved["gram_error"])),
            curvature=float(max(saved["curvature"])),support=float(min(saved["support"])))
        self.rbase=restored
        center,scale,self.refinement=select_local_centers(self.xi,self.ref.labels,
            saved["gram_error"],saved["curvature"],self.bound,self.rho)
        mask,_=self.bound.lifts(self.xi,self.bound.Zdata,True)
        extra=kernel_operators(self.xi,mask,center,scale)
        self.B=CombinedBasis(self.B,extra,center,scale)
        self.U,self.V=self.B.op[1:3]
        equal=np.zeros_like(self.W)
        for label in range(4):
            ids=self.ref.labels==label;equal[ids]=1/(4*sum(ids))
        self.W=.75*self.W+.25*equal
        p,q=self.r0[:,1:3].T;a=np.sqrt(1-p*p-q*q)
        xx=(a+p*p/a)*self.dA;xy=p*q/a*self.dA;yy=(a+q*q/a)*self.dA
        self.zero_correction=self.U.T@(xx[:,None]*self.xi[:,1]+xy[:,None]*self.xi[:,2])
        self.zero_correction+=self.V.T@(xy[:,None]*self.xi[:,1]+yy[:,None]*self.xi[:,2])
        P=self.B.op[0].T@old.mulrows(self.B.op[0],self.W)
        for k in (1,2):P+=.15**2*(self.B.op[k].T@old.mulrows(self.B.op[k],self.W))
        for k,m in ((3,1),(4,2),(5,1)):
            P+=m*.15**4*(self.B.op[k].T@old.mulrows(self.B.op[k],self.W))
        eps=1.e-9*max(P.diagonal())
        self.preconditioner=splu((P+eps*sp.eye(self.B.dim)).tocsc())
        self.w2_floor=self.rho**2
        self.calls=0

    def solve(self,c,gradient=True):
        r=self.rbase+self.B.apply(c)
        u=r[:,1:3];a2=1-np.sum(u*u,axis=1);w2=r[:,0]**2*a2
        if min(r[:,0])<=0 or min(a2)<=1.e-8 or min(w2)<self.w2_floor:return None
        a=np.sqrt(a2);p,q=u.T
        xx=(a+p*p/a)*self.dA;xy=p*q/a*self.dA;yy=(a+q*q/a)*self.dA
        A=self.U.T@(old.mulrows(self.U,xx)+old.mulrows(self.V,xy))
        A+=self.V.T@(old.mulrows(self.U,xy)+old.mulrows(self.V,yy))
        rhs=-self.U.T@(xx[:,None]*self.base[:,1]+xy[:,None]*self.base[:,2])
        rhs-=self.V.T@(xy[:,None]*self.base[:,1]+yy[:,None]*self.base[:,2])
        rhs+=self.zero_correction
        diagonal=A.diagonal();active=int(np.argmax(diagonal))
        K=(A+self.reg_factor*diagonal[active]*sp.eye(self.B.dim)).tocsc()
        factor=splu(K);coeff=factor.solve(rhs)
        Z=self.base+self.B.apply(coeff)
        obj=actual_focal_objective(h,r,Z,self.W,self.rho,self.focal_weight,
                                  self.support_weight,gradient)
        if obj is None:return None
        result=dict(objective=obj["objective"],objective_terms=obj["terms"],
            r=r,Z=Z,coeff=coeff,G=obj["G"],err=obj["err"],
            min_w2=float(min(w2)),min_lambda=float(min(a2)),
            weak_residual=float(np.max(abs(K@coeff-rhs))),
            active_reg_diagonal=active)
        self.calls+=1
        if not gradient:return result
        qr,qz=obj["radial_direct"],obj["sphere_direct"]
        qc=sum(B.T@qz[:,k] for k,B in enumerate(self.B.op))
        adj=factor.solve(qc)
        DAdj=np.stack((self.U@adj,self.V@adj),axis=1)
        DZ=Z[:,1:3]
        M=.5*(DAdj@DZ.swapaxes(1,2)+DZ@DAdj.swapaxes(1,2))
        gactive=np.column_stack((self.U[:,active].toarray().ravel(),
                                 self.V[:,active].toarray().ravel()))
        M+=self.reg_factor*float(np.sum(adj*coeff))*gactive[:,:,None]*gactive[:,None,:]
        Mu=np.einsum("nij,nj->ni",M,u);trace=np.trace(M,axis1=1,axis2=2)
        state=(trace/a-old.dot(u,Mu)/a**3)[:,None]*u-2*Mu/a[:,None]
        qr[:,1:3]+=self.dA[:,None]*state
        grad=sum(B.T@qr[:,k] for k,B in enumerate(self.B.op))
        result.update(gradient=grad,adjoint=adj,radial_six_cotangent=qr,
                      sphere_six_direct_cotangent=qz)
        return result

    def diagnostics(self,res):
        data,fields=super().diagnostics(res)
        data["objective_terms"]=res["objective_terms"]
        return data,fields

    def checkpoint(self,c,res,fields,iteration):
        F,N,err,k,support,edge=fields
        temp=Path("out/actual-focal-cap-current.tmp.npz")
        np.savez_compressed(temp,six=F,N=N,labels=self.ref.labels,
            gram_error=err,curvature=k,support=support,
            radial_two_jet=res["r"],sphere_chart_two_jets=res["Z"],
            radial_increment_coefficients=c,harmonic_coefficients=res["coeff"],
            old_centers=self.B.old_centers,extra_centers=self.B.extra_centers,
            extra_scales=self.B.extra_scales,radial_six_cotangent=res["radial_six_cotangent"],
            sphere_six_direct_cotangent=res["sphere_six_direct_cotangent"],
            radial_gradient=res["gradient"],edge_six=edge,iteration=iteration,phase=.025)
        temp.replace("out/actual-focal-cap-current.npz")

def main(cfg):
    start=time.perf_counter();Path("out").mkdir(exist_ok=True)
    problem=FocalProblem(cfg);c=np.zeros(problem.B.dim)
    current=problem.solve(c)
    if current is None:raise ArithmeticError("Retained radial field lost admissibility")
    diag,fields=problem.diagnostics(current)
    initialization=dict(retained_radial_jet_difference=problem.restored_difference,
        previous_actual=problem.old_diagnostics,new_fixed_g_refinement=diag,
        basis=problem.B.dim,refinement=problem.refinement,points=len(problem.rbase))
    print("ACTUAL_FOCAL_REFINEMENT_INITIAL",json.dumps(initialization),flush=True)
    problem.checkpoint(c,current,fields,0)
    rng=np.random.default_rng(94020261207)
    tests=[]
    for direction_id in range(2):
        d=rng.normal(size=problem.B.dim)
        d6=problem.B.apply(d)
        scale=max(float(max(abs(d6[:,0]))),
            float(max(np.linalg.norm(d6[:,1:3],axis=1))),
            .05*float(max(np.linalg.norm(d6[:,3:],axis=1))),1.e-14)
        d/=scale;prediction=float(current["gradient"]@d)
        for eps in (3.e-5,1.5e-5):
            plus=problem.solve(c+eps*d,gradient=False)
            minus=problem.solve(c-eps*d,gradient=False)
            if plus is None or minus is None:raise ArithmeticError("New focal derivative left admissible radius")
            actual=(plus["objective"]-minus["objective"])/(2*eps)
            rel=abs(actual-prediction)/max(abs(actual),abs(prediction),1.e-8)
            row=dict(direction=direction_id,epsilon=eps,prediction=prediction,
                actual=actual,relative_error=rel,
                same_regularizer_index=(plus["active_reg_diagonal"]==minus["active_reg_diagonal"]==current["active_reg_diagonal"]))
            tests.append(row);print("ACTUAL_FOCAL_FULL_WORLD_ADJOINT_CHECK",json.dumps(row),flush=True)
            if rel>8.e-4:raise ArithmeticError(("New actual six-jet adjoint failed",row))
    rows=[dict(iteration=0,**diag)];history=[]
    for iteration in range(1,int(cfg["iterations"])+1):
        d=problem.direction(current["gradient"],history)
        predicted=float(current["gradient"]@d)
        if predicted>=0 or np.linalg.norm(d)==0:break
        step=1.;accepted=None;trials=[]
        for trial in range(16):
            candidate=problem.solve(c+step*d)
            reason="radial_support"
            if candidate is not None:
                det=np.linalg.det(candidate["Z"][:,1:3])*np.sign(np.linalg.det(problem.xi[:,1:3]))
                reason="angle_fold" if min(det)<=0 else "true_objective"
                if min(det)>0 and candidate["objective"]<=current["objective"]+1.e-4*step*predicted:
                    accepted=candidate;break
            trials.append(dict(step=step,reason=reason,
                objective=None if candidate is None else candidate["objective"]))
            step*=.5
        if accepted is None:
            print("ACTUAL_FOCAL_NO_ACCEPTED_STEP",json.dumps(dict(iteration=iteration,trials=trials)),flush=True)
            break
        newc=c+step*d;s=newc-c;y=accepted["gradient"]-current["gradient"];sy=float(s@y)
        if sy>1.e-12*np.linalg.norm(s)*np.linalg.norm(y):
            history.append((s,y,1/sy));history=history[-8:]
        c=newc;current=accepted;diag,fields=problem.diagnostics(current)
        row=dict(iteration=iteration,step=step,failed_trials=len(trials),**diag)
        rows.append(row);print("ACTUAL_FOCAL_TRUE_CAP_STEP",json.dumps(row),flush=True)
        dump("out/actual-focal-cap-steps.json",rows)
        problem.checkpoint(c,current,fields,iteration)
        if diag["gram"]<=1.e-6 and diag["curvature"]<=1/problem.rho and diag["support"]>=problem.rho:break
    F,N,err,k,support,edge=fields
    samples=np.r_[np.flatnonzero(problem.ref.labels==0)[::6],
                  np.flatnonzero(problem.ref.labels==1)[::3],
                  np.flatnonzero(problem.ref.labels==2)[::2],
                  np.flatnonzero(problem.ref.labels==3)]
    belt=np.load("actual-hard.npz")["jets"]
    omega=2j*np.pi*np.fft.fftfreq(belt.shape[1],d=h.cap.PERIOD/belt.shape[1])
    bf=np.fft.ifft(np.fft.fft(belt[::max(1,len(belt)//12)],axis=1)
        *np.exp(omega*.32*.025/.95)[None,:,None,None],axis=1).real[:,::max(1,belt.shape[1]//192)]
    balls=h.surf.pair_gates(np.vstack((F[samples,0],bf[:,:,0].reshape(-1,3))),
        np.vstack((N[samples],h.surf.unpack(bf.reshape(-1,6,3)))),.946346)
    summary=dict(initialization=initialization,checks=tests,steps=rows,balls=balls,
        calls=problem.calls,seconds=time.perf_counter()-start,
        previous_scalar_and_pure_metric_steps_repeated=0,old_negative_belt_pde_calls=0,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="A new actual six-jet full-cap objective and a local C4 refinement of the same regular initial material disk; finite samples are not a continuous tube or exact-common-metric theorem.")
    dump("out/actual-focal-cap-summary.json",summary)
    print("ACTUAL_FOCAL_ENTIRE_CAP_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()))
