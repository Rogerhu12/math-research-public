"""Exact discrete radial adjoint of the actual complete harmonic cap.

No old scalar optimization or negative-belt PDE is repeated. The saved actual
two-jet field is the base; each new radial trial is a C2 global function in the
same regular initial stereographic disk and preserves all hard two-jets.
"""
from pathlib import Path
import argparse,hashlib,json,time
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.signal import resample
import harmonic as h

def dump(path,value):
    Path(path).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
def mulrows(A,w):
    return A.multiply(w[:,None]).tocsr()
def dot(x,y):
    return np.einsum("...i,...i->...",x,y)

class WholeProblem:
    def __init__(self,spacing):
        self.ref=h.surf.Reference(.025)
        old=np.load("stored/full-developed-sphere-2.npz")
        self.j,self.xi,self.r0,self.rbase=h.reference_fields(self.ref,old,"harmonic")
        self.bound=h.Boundary(self.ref.raw[0],self.ref.hard.j)
        self.dA,self.area=h.weights(self.xi,self.bound)
        self.W=self.dA/sum(self.dA)
        mask,D=self.bound.lifts(self.xi,self.bound.Zdata,True)
        self.base=np.stack([self.xi[:,:,i]+D[i] for i in range(2)],axis=-1)
        self.B=h.Basis(self.xi,mask,spacing,self.bound)
        self.U,self.V=self.B.op[1:3]
        self.reg_factor=1.e-11
        p,q=self.r0[:,1:3].T
        a=np.sqrt(1-p*p-q*q)
        xx=(a+p*p/a)*self.dA;xy=p*q/a*self.dA;yy=(a+q*q/a)*self.dA
        self.zero_correction=self.U.T@(xx[:,None]*self.xi[:,1]+xy[:,None]*self.xi[:,2])
        self.zero_correction+=self.V.T@(xy[:,None]*self.xi[:,1]+yy[:,None]*self.xi[:,2])
        P=self.B.op[0].T@mulrows(self.B.op[0],self.W)
        for k in (1,2):
            P+=.15**2*(self.B.op[k].T@mulrows(self.B.op[k],self.W))
        for k,m in ((3,1),(4,2),(5,1)):
            P+=m*.15**4*(self.B.op[k].T@mulrows(self.B.op[k],self.W))
        eps=1.e-9*max(P.diagonal())
        self.preconditioner=splu((P+eps*sp.eye(self.B.dim)).tocsc())
        w2=self.rbase[:,0]**2*(1-np.sum(self.rbase[:,1:3]**2,axis=1))
        self.initial_w2_min=float(min(w2))
        self.w2_floor=min(.955**2,.995*self.initial_w2_min)
        self.calls=0

    def solve(self,c,gradient=True,provided_coeff=None):
        r=self.rbase+self.B.apply(c)
        u=r[:,1:3];a2=1-np.sum(u*u,axis=1)
        w2=r[:,0]**2*a2
        if min(r[:,0])<=0 or min(a2)<=1.e-8 or min(w2)<self.w2_floor:
            return None
        a=np.sqrt(a2);p,q=u.T
        xx=(a+p*p/a)*self.dA;xy=p*q/a*self.dA;yy=(a+q*q/a)*self.dA
        A=self.U.T@(mulrows(self.U,xx)+mulrows(self.V,xy))
        A+=self.V.T@(mulrows(self.U,xy)+mulrows(self.V,yy))
        rhs=-self.U.T@(xx[:,None]*self.base[:,1]+xy[:,None]*self.base[:,2])
        rhs-=self.V.T@(xy[:,None]*self.base[:,1]+yy[:,None]*self.base[:,2])
        rhs+=self.zero_correction
        diagonal=A.diagonal();active=int(np.argmax(diagonal))
        reg=self.reg_factor*diagonal[active]
        K=(A+reg*sp.eye(self.B.dim)).tocsc()
        factor=splu(K)
        coeff=factor.solve(rhs) if provided_coeff is None else np.asarray(provided_coeff).copy()
        Z=self.base+self.B.apply(coeff)
        v=Z[:,0];DZ=Z[:,1:3];den=1+dot(v,v)
        C=4*r[:,0]**2/den**2
        ZZ=DZ@DZ.swapaxes(1,2)
        G=u[:,:,None]*u[:,None,:]+C[:,None,None]*ZZ
        err=G-np.eye(2)
        objective=float(.5*np.sum(self.W[:,None,None]*err**2))
        result=dict(objective=objective,r=r,Z=Z,coeff=coeff,G=G,err=err,
            min_w2=float(min(w2)),min_lambda=float(min(a2)),
            weak_residual=float(np.max(abs(K@coeff-rhs))),
            active_reg_diagonal=active,reg=float(reg))
        self.calls+=1
        if not gradient:return result
        T=self.W[:,None,None]*err
        contraction=np.einsum("nij,nij->n",T,ZZ)
        qr=2*C/r[:,0]*contraction
        qu=2*np.einsum("nij,nj->ni",T,u)
        qz=(-4*C/den*contraction)[:,None]*v
        qdz=2*C[:,None,None]*(T@DZ)
        qc=self.B.op[0].T@qz+self.U.T@qdz[:,0]+self.V.T@qdz[:,1]
        adj=factor.solve(qc)
        DAdj=np.stack((self.U@adj,self.V@adj),axis=1)
        M=.5*(DAdj@DZ.swapaxes(1,2)+DZ@DAdj.swapaxes(1,2))
        # The source's regularizer is 1e-11 * max(diag(A)).
        # Differentiate the actually active diagonal as well.
        gactive=np.column_stack((self.U[:,active].toarray().ravel(),
                                 self.V[:,active].toarray().ravel()))
        M+=self.reg_factor*float(np.sum(adj*coeff))*gactive[:,:,None]*gactive[:,None,:]
        Mu=np.einsum("nij,nj->ni",M,u)
        trace=np.trace(M,axis1=1,axis2=2)
        state=((trace/a-dot(u,Mu)/a**3)[:,None]*u-2*Mu/a[:,None])
        qu+=self.dA[:,None]*state
        grad=self.B.op[0].T@qr+self.U.T@qu[:,0]+self.V.T@qu[:,1]
        result.update(gradient=grad,adjoint=adj,radial_value_load=qr,
                      radial_gradient_load=qu)
        return result

    def diagnostics(self,res):
        F,N,err,k,support=h.geometry(self.j,res["r"],res["Z"].transpose(2,0,1))
        formula_gap=float(np.max(abs(res["G"]-F[:,1:3]@F[:,1:3].swapaxes(1,2))))
        parts={}
        for label in range(4):
            ids=self.ref.labels==label
            parts[str(label)]=dict(points=int(sum(ids)),gram=float(max(err[ids])),
                curvature=float(max(k[ids])),support=float(min(support[ids])))
        det=np.linalg.det(res["Z"][:,1:3])*np.sign(np.linalg.det(self.xi[:,1:3]))
        n=len(self.ref.s);native=self.ref.raw[0];targetN=h.surf.unpack(native)
        tang=native[:,1:3];metric=tang@tang.swapaxes(1,2)
        A0=np.linalg.inv(np.linalg.cholesky(metric));E=A0@tang
        A0[:,1,:]*=np.sign(dot(np.cross(E[:,0],E[:,1]),targetN))[:,None]
        E=A0@tang;U0=np.linalg.inv(A0)
        conn=native[:,3:]@E.swapaxes(1,2)
        cov=F[:n,[3,4,4,5]].reshape(n,2,2,3)
        hh=np.einsum("nia,njb,nabc->nijc",U0,U0,cov,optimize=True)[:,[0,0,1],[0,1,1]]
        hh+=conn@F[:n,1:3]
        native_F=np.concatenate((F[:n,:1],U0@F[:n,1:3],hh),axis=1)
        H=resample(self.ref.hard.j,n,axis=0)
        edge=np.max(np.linalg.norm(native_F-H,axis=2),axis=0)
        out=dict(objective=res["objective"],gram=float(max(err)),curvature=float(max(k)),
            support=float(min(support)),min_w2=res["min_w2"],
            min_lambda=res["min_lambda"],jacobian=[float(min(det)),float(max(det))],
            physical_gram_formula_error=formula_gap,hard_six=edge.tolist(),
            parts=parts,weak_residual=res["weak_residual"])
        return out,(F,N,err,k,support,native_F)

    def direction(self,grad,history):
        v=grad.copy();alphas=[]
        for s,y,rho in reversed(history):
            a=rho*float(s@v);alphas.append(a);v-=a*y
        z=self.preconditioner.solve(v)
        for (s,y,rho),a in zip(history,reversed(alphas)):
            z+=s*(a-rho*float(y@z))
        d=-z
        if float(grad@d)>=0:d=-self.preconditioner.solve(grad)
        dr=self.B.apply(d)
        ratio=max(float(max(np.linalg.norm(dr[:,1:3],axis=1)))/.025,
                  float(max(abs(dr[:,0])))/.05,1.)
        return d/ratio

def main(cfg):
    start=time.perf_counter();Path("out").mkdir(exist_ok=True)
    problem=WholeProblem(float(cfg["spacing"]))
    c=np.zeros(problem.B.dim)
    stored=np.load("saved-harmonic/harmonic-world-0.115-1.npz")
    if not np.array_equal(stored["centers"],problem.B.cen):
        raise ValueError("This continuation changed the actual saved trial space")
    initial=problem.solve(c,provided_coeff=stored["coefficients"])
    if initial is None:raise ValueError("Saved physical radius is not admissible")
    initial_match=dict(
        radius=float(np.max(abs(initial["r"]-stored["radial_two_jet"]))),
        sphere_jets=float(np.max(abs(initial["Z"]-stored["sphere_chart_two_jets"]))),
        source_weak_residual=initial["weak_residual"])
    if max(initial_match["radius"],initial_match["sphere_jets"])>2.e-10:
        raise ArithmeticError(("actual saved field differs",initial_match))
    diag,fields=problem.diagnostics(initial)
    print("ACTUAL_GLOBAL_ADJOINT_INITIAL",json.dumps(dict(match=initial_match,
        basis=problem.B.dim,points=len(problem.rbase),area=problem.area,
        w2_floor=problem.w2_floor,physical=diag)),flush=True)
    # New independent directional differences of the complete solved world
    # objective, not of a virtual Gauss/Codazzi residual.
    rng=np.random.default_rng(94020261206)
    tests=[]
    for direction_id in range(3):
        d=rng.normal(size=problem.B.dim)
        d6=problem.B.apply(d)
        d/=max(float(max(np.linalg.norm(d6[:,1:3],axis=1))),float(max(abs(d6[:,0]))),1.e-14)
        prediction=float(initial["gradient"]@d)
        for eps in (2.e-5,1.e-5):
            plus=problem.solve(c+eps*d,gradient=False)
            minus=problem.solve(c-eps*d,gradient=False)
            if plus is None or minus is None:raise ArithmeticError("Directional test left feasible radius")
            actual=(plus["objective"]-minus["objective"])/(2*eps)
            error=abs(actual-prediction)/max(abs(actual),abs(prediction),1.e-8)
            row=dict(direction=direction_id,epsilon=eps,prediction=prediction,
                actual=actual,relative_error=error,
                same_regularizer_index=(plus["active_reg_diagonal"]==minus["active_reg_diagonal"]==initial["active_reg_diagonal"]))
            tests.append(row)
            print("ACTUAL_GLOBAL_DISCRETE_ADJOINT_CHECK",json.dumps(row),flush=True)
            if error>5.e-4:raise ArithmeticError(("full physical adjoint failed",row))
    current=initial;history=[];rows=[dict(iteration=0,**diag)]
    for iteration in range(1,int(cfg["iterations"])+1):
        d=problem.direction(current["gradient"],history)
        descent=float(current["gradient"]@d)
        if descent>=0 or np.linalg.norm(d)==0:break
        step=1.;accepted=None;tries=[]
        for trial in range(14):
            candidate=problem.solve(c+step*d)
            reason="radius_constraint"
            if candidate is not None:
                det=np.linalg.det(candidate["Z"][:,1:3])*np.sign(np.linalg.det(problem.xi[:,1:3]))
                reason="angle_fold" if min(det)<=0 else "armijo"
                if min(det)>0 and candidate["objective"]<=current["objective"]+1.e-4*step*descent:
                    accepted=candidate;break
            tries.append(dict(step=step,reason=reason,
                objective=None if candidate is None else candidate["objective"]))
            step*=.5
        if accepted is None:
            print("ACTUAL_GLOBAL_ADJOINT_NO_ACCEPTABLE_STEP",json.dumps(dict(iteration=iteration,trials=tries)),flush=True)
            break
        newc=c+step*d;s=newc-c;y=accepted["gradient"]-current["gradient"];sy=float(s@y)
        if sy>1.e-12*np.linalg.norm(s)*np.linalg.norm(y):
            history.append((s,y,1/sy));history=history[-8:]
        c=newc;current=accepted
        diag,fields=problem.diagnostics(current)
        row=dict(iteration=iteration,step=step,failed_trials=len(tries),**diag)
        rows.append(row);print("ACTUAL_GLOBAL_RADIAL_STEP",json.dumps(row),flush=True)
        dump("out/actual-global-radial-steps.json",rows)
        if diag["gram"]<=1.e-6:break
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
    np.savez_compressed("out/actual-global-radial-adjoint-final.npz",
        six=F,N=N,labels=problem.ref.labels,gram_error=err,curvature=k,support=support,
        radial_two_jet=current["r"],sphere_chart_two_jets=current["Z"],
        centers=problem.B.cen,radial_coefficients=c,harmonic_coefficients=current["coeff"],
        discrete_radial_gradient=current["gradient"],radial_value_load=current["radial_value_load"],
        radial_gradient_load=current["radial_gradient_load"],edge_six=edge,
        source_spacing=cfg["spacing"],phase=.025)
    final=dict(initial_match=initial_match,checks=tests,steps=rows,balls=balls,
        spacing=cfg["spacing"],basis=problem.B.dim,points=len(problem.rbase),
        physical_evaluations=problem.calls,previous_scalar_optimizations_repeated=0,
        old_negative_belt_pde_calls=0,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        seconds=time.perf_counter()-start,
        scope="New radial directions on one complete C2 upper cap with a single regular pole, the same initial g, true hard two-jets, and actual three-component Gram objective. Finite samples do not prove all-parameter reach.")
    dump("out/actual-global-radial-adjoint-summary.json",final)
    print("ACTUAL_GLOBAL_RADIAL_ADJOINT_FINAL",json.dumps(final),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()))
