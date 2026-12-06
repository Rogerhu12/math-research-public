"""Jointly move the real nonplanar four-mark waist and solve its entire cap.

Every new waist is a unit-speed, six-chord-corrected actual curve. Its full
360-step RK4 belt, six terminal traces, fixed material C2 lift, both harmonic
responses, and the actual ten-component world residual are differentiated.
The same 301 interior scalar functions and the same initial metric are kept.
"""
from pathlib import Path
import argparse,hashlib,json,time,gc
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
import convex_newton as cb
import boundary as bd
import focal as fc
import waist as wa
import belt
h=fc.h
old=fc.old

def derivative_operator(n):
    omega=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n)
    def ds(x):
        return np.fft.ifft(np.fft.fft(x,axis=0)*omega.reshape((-1,)+(1,)*(x.ndim-1)),axis=0).real
    return ds

def integrate_tangent(x,eta):
    n=len(x);omega=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n)
    omega[n//2]=0;ok=abs(omega)>0
    fourier=np.fft.fft(x,axis=0);out=np.zeros_like(fourier)
    out[ok]=fourier[ok]/omega[ok].reshape((-1,)+(1,)*(x.ndim-1))
    result=np.fft.ifft(out,axis=0).real
    return result-wa.shift(result,eta)[0]

def curve_forward(initial,dT,ds,eta):
    T=initial[:,5:8];Ts=ds(T);along=np.einsum("ni,ni->n",T,Ts)
    K=Ts-T*along[:,None];k=wa.norm(K);N=K/k[:,None]
    V=np.cross(N,T);Vs=ds(V);m=np.einsum("ni,ni->n",Vs,N)
    dTs=ds(dT)
    da=np.einsum("nim,ni->nm",dT,Ts)+np.einsum("ni,nim->nm",T,dTs)
    dK=dTs-dT*along[:,None,None]-T[:,:,None]*da[:,None]
    dk=np.einsum("ni,nim->nm",N,dK)
    dN=(dK-N[:,:,None]*dk[:,None])/k[:,None,None]
    dV=(np.cross(dN.transpose(0,2,1),T[:,None])+np.cross(N[:,None],dT.transpose(0,2,1))).transpose(0,2,1)
    dm=np.einsum("nim,ni->nm",ds(dV),N)+np.einsum("ni,nim->nm",Vs,dN)
    out=np.zeros((len(T),14,dT.shape[-1]))
    out[:,0]=(k[:,None]*dm-(wa.D+m)[:,None]*dk)/(k*k+(wa.D+m)**2)[:,None]
    out[:,1]=(-k[:,None]*dm-(wa.D-m)[:,None]*dk)/(k*k+(wa.D-m)**2)[:,None]
    out[:,2:5]=integrate_tangent(dT,eta)
    out[:,5:8]=dT;out[:,8:11]=dV;out[:,11:14]=dN
    return out,dk/k[:,None],dm/wa.D

def raw_controls(maker,ds):
    y=maker.y;T=y[:,5:8];Ts=ds(T)
    K=Ts-T*np.einsum("ni,ni->n",T,Ts)[:,None]
    N=K/wa.norm(K)[:,None];V=np.cross(N,T)
    angle=2*np.pi*(maker.s-maker.eta)/belt.PERIOD
    mask=np.sin(2*angle)**4
    controls=[];reports=[]
    for name,frequencies,frame in (("normal",(2,4,6,8),N),("binormal",(1,3,5,7),V)):
        for frequency in frequencies:
            for trig in ("cos","sin"):
                raw=(mask*(np.cos(frequency*angle) if trig=="cos" else np.sin(frequency*angle)))[:,None]*frame
                raw[maker.half:]=-raw[:maker.half]
                dT=bd.corrected_tangent_variation(maker,raw)
                dy,dk,dm=curve_forward(y,dT[:,:,None],ds,maker.eta)
                scale=max(float(np.max(abs(dk))),float(np.max(abs(dm))),
                    float(np.max(wa.norm(dy[:,2:5,0]))),float(np.max(wa.norm(dy[:,5:8,0]))),
                    float(np.max(wa.norm(dy[:,8:11,0]))),float(np.max(wa.norm(dy[:,11:14,0]))),1.e-20)
                controls.append(raw/scale)
                reports.append(dict(kind=name,frequency=frequency,trig=trig,scale=scale))
    return np.stack(controls,axis=2),reports

def corrected_curve_columns(maker,state,theta,controls,curve,ds):
    T=state[:,5:8]
    raw=maker.y[:,5:8]+np.einsum("nim,m->ni",controls,theta)
    raw+=np.einsum("k,kni->ni",np.asarray(curve["correction"]),maker.Q)
    length=wa.norm(raw)
    def project(v):
        return (v-T[:,:,None]*np.einsum("ni,nim->nm",T,v)[:,None])/length[:,None,None]
    Q=project(maker.Q.transpose(1,2,0))
    V=project(controls)
    matrix=np.column_stack([maker.chords(Q[:,:,j]).ravel() for j in range(6)])
    rhs=np.column_stack([maker.chords(V[:,:,j]).ravel() for j in range(V.shape[-1])])
    correction=np.linalg.solve(matrix,-rhs)
    dT=V+np.einsum("nik,km->nim",Q,correction)
    dy,dk,dm=curve_forward(state,dT,ds,maker.eta)
    return dy,dk,dm,dict(chord_jacobian_condition=float(np.linalg.cond(matrix)),
        differentiated_chord_residual=float(np.max(abs(matrix@correction+rhs))))

def rhs_forward(v,y,dy,ds):
    P=np.cosh(wa.D*v);alpha=wa.D*np.tanh(wa.D*v)
    p=np.tan(y[:,0]);q=np.tan(y[:,1]);den=p+q
    dp=(1+p*p)[:,None]*dy[:,0];dq=(1+q*q)[:,None]*dy[:,1]
    m=wa.D*(p-q)/den;nn=-2*wa.D*p*q/den
    dm=2*wa.D*(q[:,None]*dp-p[:,None]*dq)/den[:,None]**2
    dn=-2*wa.D*(q[:,None]**2*dp+p[:,None]**2*dq)/den[:,None]**2
    da,db=ds(y[:,:2]).T;dangles=ds(dy[:,:2])
    E,V,N=y[:,5:8],y[:,8:11],y[:,11:14]
    out=np.zeros_like(dy)
    out[:,0]=dq*(alpha-da/P)[:,None]-q[:,None]*dangles[:,0]/P
    out[:,1]=dp*(alpha+db/P)[:,None]+p[:,None]*dangles[:,1]/P
    out[:,2:5]=dy[:,8:11]
    out[:,5:8]=dm[:,None]*N[:,:,None]+m[:,None,None]*dy[:,11:14]
    out[:,8:11]=dn[:,None]*N[:,:,None]+nn[:,None,None]*dy[:,11:14]
    out[:,11:14]=-dm[:,None]*E[:,:,None]-m[:,None,None]*dy[:,5:8]
    out[:,11:14]-=dn[:,None]*V[:,:,None]+nn[:,None,None]*dy[:,8:11]
    return out

def march_columns(history,dy,ds):
    dt=wa.WIDTH/len(history)
    for j,(y1,y2,y3,y4) in enumerate(history):
        v=j*dt
        k1=rhs_forward(v,y1,dy,ds)
        k2=rhs_forward(v+dt/2,y2,dy+dt*k1/2,ds)
        k3=rhs_forward(v+dt/2,y3,dy+dt*k2/2,ds)
        k4=rhs_forward(v+dt,y4,dy+dt*k3,ds)
        dy=dy+dt*(k1+2*k2+2*k3+k4)/6
    return dy

def output_columns(y,dy):
    P=np.cosh(wa.D*wa.WIDTH);dP=wa.D*np.sinh(wa.D*wa.WIDTH)
    p=np.tan(y[:,0]);q=np.tan(y[:,1]);den=p+q
    dp=(1+p*p)[:,None]*dy[:,0];dq=(1+q*q)[:,None]*dy[:,1]
    k=2*wa.D/den;m=wa.D*(p-q)/den;nn=-2*wa.D*p*q/den
    dk=-2*wa.D*(dp+dq)/den[:,None]**2
    dm=2*wa.D*(q[:,None]*dp-p[:,None]*dq)/den[:,None]**2
    dn=-2*wa.D*(q[:,None]**2*dp+p[:,None]**2*dq)/den[:,None]**2
    N=y[:,11:14];dN=dy[:,11:14]
    return np.stack((dy[:,2:5],dy[:,8:11],P*dy[:,5:8],
        dn[:,None]*N[:,:,None]+nn[:,None,None]*dN,
        dP*dy[:,5:8]+P*(dm[:,None]*N[:,:,None]+m[:,None,None]*dN),
        -P*dP*dy[:,8:11]+P*P*(dk[:,None]*N[:,:,None]+k[:,None,None]*dN)),axis=1)

def stereographic_columns(J,dJ):
    r,z=h.stereographic(J)
    dr=cb.product_variation(h.inv(r),sum(cb.product_variation(J[:,:,k],dJ[:,:,k]) for k in range(3)))
    v=h.inv(r+J[:,:,1])
    dv=-cb.product_variation(h.mul(v,v),dr+dJ[:,:,1])
    dz=np.stack([cb.product_variation(v,dJ[:,:,k])+cb.product_variation(J[:,:,k],dv) for k in (0,2)],axis=2)
    return dr,dz

class JointProblem:
    def __init__(self,cfg):
        self.cfg=cfg;self.cap=cb.ConvexBranchProblem(cfg)
        saved=np.load("focal_previous/actual-focal-cap-current.npz")
        self.c=saved["radial_increment_coefficients"].copy()
        self.current=self.cap.solve(self.c)
        self.restoration=dict(radial=float(np.max(abs(self.current["r"]-saved["radial_two_jet"]))),
            sphere=float(np.max(abs(self.current["Z"]-saved["sphere_chart_two_jets"]))))
        if max(self.restoration.values())>2.e-9:raise ArithmeticError(("Changed retained whole cap",self.restoration))
        self.lift=bd.LiftTranspose(self.cap.bound,self.cap.xi)
        self.rbase=self.cap.rbase.copy();self.zbase=self.cap.base.copy()
        self.hard0=self.cap.ref.hard.j.copy()
        self.hr0,self.hz0=h.stereographic(self.hard0)
        self.original=np.load("actual-hard.npz");self.initial=self.original["initial_state"]
        self.s=self.original["s"];self.eta=.32*.025/.95
        belt.D=wa.D;belt.WIDTH=wa.WIDTH
        self.ds=derivative_operator(len(self.s))
        self.maker=wa.FourMarks(self.initial,self.s,self.eta,self.ds)
        self.controls,self.control_reports=raw_controls(self.maker,self.ds)
        self.theta=np.zeros(self.controls.shape[-1])
        self.belt_calls=0

    def evaluate(self,c,theta):
        try:
            if np.max(abs(theta))==0:
                initial=self.initial.copy()
                curve=dict(correction=[0.]*6,four_material_mark_error=0.,chord_residual=0.)
            else:
                variation=np.zeros_like(self.initial)
                variation[:,5:8]=np.einsum("nim,m->ni",self.controls,theta)
                initial,curve=self.maker.make(variation,1.)
            end,history,snaps=wa.march(initial,int(self.cfg["belt_steps"]),self.ds,keep=True,monitor=True)
            self.belt_calls+=1
            if max(a["summary"]["gram"] for a in snaps)>float(self.cfg["maximum_hard_gram"]):
                return None,"actual_hard_metric"
            if max(a["summary"]["peak"] for a in snaps)>1/self.cap.rho:
                return None,"actual_hard_curvature"
            if min(a["summary"]["support"] for a in snaps)<self.cap.rho:
                return None,"actual_hard_support"
            hard=wa.shift(belt.output(wa.WIDTH,end,self.ds)[0],self.eta)
            rh,zh=h.stereographic(hard)
            self.cap.rbase=self.rbase+self.lift.forward(rh-self.hr0)
            self.cap.base=self.zbase+np.stack([self.lift.forward(zh[:,:,j]-self.hz0[:,:,j]) for j in range(2)],axis=2)
            self.cap.ref.hard.j=hard
            value=self.cap.solve(c)
            if value is None:return None,"radial_support"
            determinant=np.linalg.det(value["Z"][:,1:3])*np.sign(np.linalg.det(self.cap.xi[:,1:3]))
            if min(determinant)<=0:return None,"angle_fold"
            state=dict(initial=initial,terminal=end,history=history,snaps=snaps,hard=hard,curve=curve,
                c=c.copy(),theta=theta.copy(),cap=value)
            return state,"valid"
        except (ArithmeticError,ValueError,np.linalg.LinAlgError,FloatingPointError) as error:
            return None,"actual_curve_or_belt:"+str(error)[:500]

    def restore(self,state):
        rh,zh=h.stereographic(state["hard"])
        self.cap.rbase=self.rbase+self.lift.forward(rh-self.hr0)
        self.cap.base=self.zbase+np.stack([self.lift.forward(zh[:,:,j]-self.hz0[:,:,j]) for j in range(2)],axis=2)
        self.cap.ref.hard.j=state["hard"]

    def boundary_columns(self,state):
        started=time.perf_counter()
        dy,dk,dm,checks=corrected_curve_columns(self.maker,state["initial"],state["theta"],
            self.controls,state["curve"],self.ds)
        dend=march_columns(state["history"],dy,self.ds)
        dJ=wa.shift(output_columns(state["terminal"],dend),self.eta)
        dr,dz=stereographic_columns(state["hard"],dJ)
        drh=np.stack([self.lift.forward(dr[:,:,j]) for j in range(dr.shape[-1])],axis=2)
        dzh=np.stack([np.stack([self.lift.forward(dz[:,:,a,j]) for j in range(dr.shape[-1])],axis=2) for a in range(2)],axis=2)
        qJ,_=bd.full_boundary_cotangent(self.cap,state["cap"],self.lift)
        forward=np.einsum("nka,nkam->m",qJ,dJ)
        terminal_load=bd.terminal_pullback(state["terminal"],qJ,self.eta)
        initial_load=wa.reverse(state["history"],terminal_load,self.ds)
        reverse=np.einsum("ni,nim->m",initial_load,dy)
        checks.update(belt_forward_reverse_relative_error=float(np.linalg.norm(forward-reverse)/
            max(np.linalg.norm(forward),np.linalg.norm(reverse),1.e-14)),
            boundary_column_seconds=time.perf_counter()-started,independent_waist_gradient=reverse.tolist())
        if checks["belt_forward_reverse_relative_error"]>2.e-7:
            raise ArithmeticError(("Full discrete belt tangent and reverse disagree",checks))
        state["cap"]["joint_gradient"]=np.r_[state["cap"]["gradient"],reverse]
        return drh,dzh,dy,dk,dm,checks

    def save(self,state,fields,iteration):
        self.cap.checkpoint(state["c"],state["cap"],fields,iteration)
        np.savez_compressed("out/actual-joint-waist-cap-state.npz",s=self.s,
            initial_state=state["initial"],state=state["terminal"],hard_six=state["hard"],
            radial_coefficients=state["c"],waist_coefficients=state["theta"],raw_tangent_controls=self.controls,
            quarter_correction=np.asarray(state["curve"]["correction"]),phase=.025,material_shift=self.eta,
            v=np.asarray([a["v"] for a in state["snaps"]]),
            jets=np.asarray([a["jets"] for a in state["snaps"]]),
            actual_six=np.asarray([a["actual_six"] for a in state["snaps"]]),
            N=np.asarray([a["normal"] for a in state["snaps"]]),iteration=iteration)
        fc.dump("out/actual-joint-waist-cap-belt-diagnostics.json",
            dict(curve=state["curve"],samples=[a["summary"] for a in state["snaps"]]))

def joint_state_jacobian(problem,current,drh,dzh):
    interior,info=cb.state_jacobian(problem,current)
    u=current["r"][:,1:3];a=np.sqrt(1-np.sum(u*u,axis=1))
    p,q=u.T;D=(problem.U,problem.V);dA=problem.dA
    conductivity=a[:,None,None]*np.eye(2)[None]+u[:,:,None]*u[:,None,:]/a[:,None,None]
    A=sum(D[i].T@old.mulrows(D[j],dA*conductivity[:,i,j]) for i in range(2) for j in range(2))
    diagonal=A.diagonal();active=int(np.argmax(diagonal))
    K=(A+problem.reg_factor*diagonal[active]*sp.eye(problem.B.dim)).tocsc()
    factor=splu(K)
    ga=np.column_stack([Dj[:,active].toarray().ravel() for Dj in D])
    uga=np.sum(u*ga,axis=1);ga2=np.sum(ga*ga,axis=1)
    reg_load=-ga2[:,None]*u/a[:,None]+2*uga[:,None]*ga/a[:,None]+uga[:,None]**2*u/a[:,None]**3
    dreg=problem.reg_factor*np.einsum("n,ni,nim->m",dA,reg_load,drh[:,1:3])
    result=[];errors=[]
    for alpha in range(2):
        z=current["Z"][:,1:3,alpha];uz=np.sum(u*z,axis=1)
        S=(uz/a)[:,None,None]*np.eye(2)[None]
        S+=(u[:,:,None]*z[:,None,:]-z[:,:,None]*u[:,None,:])/a[:,None,None]
        S+=u[:,:,None]*u[:,None,:]*(uz/a**3)[:,None,None]
        forcing=np.einsum("nij,njm->nim",S,drh[:,1:3])
        forcing+=np.einsum("nij,njm->nim",conductivity,dzh[:,1:3,alpha])
        rhs=-sum(D[i].T@(dA[:,None]*forcing[:,i]) for i in range(2))
        rhs-=current["coeff"][:,alpha,None]*dreg[None]
        derivative=factor.solve(rhs)
        errors.append(float(np.max(abs(K@derivative-rhs))))
        result.append(np.column_stack((interior[alpha],derivative)))
    info["waist_implicit_linear_residual"]=errors
    return result,info

def joint_normal_equations(problem,current,drh,dzh,chunk):
    started=time.perf_counter()
    dc,state_info=joint_state_jacobian(problem,current,drh,dzh)
    m0=problem.B.dim;m=m0+drh.shape[-1];H=np.zeros((m,m));g=np.zeros(m);cost=0.
    total=len(problem.rbase);rho=problem.rho
    for begin in range(0,total,chunk):
        end=min(begin+chunk,total);ids=slice(begin,end);n=end-begin
        r,Z=current["r"][ids],current["Z"][ids]
        dr=np.concatenate((np.stack([B[ids].toarray() for B in problem.B.op],axis=1),drh[ids]),axis=2)
        dZ=np.stack([np.stack([B[ids]@d for B in problem.B.op],axis=1) for d in dc],axis=2)
        dZ[:,:,:,m0:]+=dzh[ids]
        F=h.inverse_map(Z.transpose(2,0,1),r)
        dF=cb.world_variation(r,Z,dr,dZ)
        tang=F[:,1:3];G=tang@tang.swapaxes(1,2)
        cross=np.cross(tang[:,0],tang[:,1]);area=np.linalg.norm(cross,axis=1)
        N=cross/area[:,None]
        delta_cross=np.cross(dF[:,1].transpose(0,2,1),tang[:,1,None,:])
        delta_cross+=np.cross(tang[:,0,None,:],dF[:,2].transpose(0,2,1))
        dN=delta_cross.transpose(0,2,1)
        dN=(dN-N[:,:,None]*np.einsum("ni,nim->nm",N,dN)[:,None,:])/area[:,None,None]
        dG=np.einsum("niam,nja->nijm",dF[:,1:3],tang)
        dG+=dG.swapaxes(1,2).copy()
        second=np.einsum("nka,na->nk",F[:,3:],N)
        II=second[:,[0,1,1,2]].reshape(n,2,2)
        dsecond=np.einsum("nkam,na->nkm",dF[:,3:],N)
        dsecond+=np.einsum("nka,nam->nkm",F[:,3:],dN)
        dII=dsecond[:,[0,1,1,2]].reshape(n,2,2,m)
        residual=np.zeros((n,10));jac=np.zeros((n,10,m))
        rootw=np.sqrt(problem.W[ids])
        residual[:,:3]=np.column_stack((G[:,0,0]-1,np.sqrt(2)*G[:,0,1],G[:,1,1]-1))*rootw[:,None]
        jac[:,:3]=np.stack((dG[:,0,0],np.sqrt(2)*dG[:,0,1],dG[:,1,1]),axis=1)*rootw[:,None,None]
        for start,sign in ((3,1),(5,-1)):
            eigen,vectors=np.linalg.eigh(G+sign*rho*II)
            delta=dG+sign*rho*dII
            deigen=np.einsum("nik,nijm,njk->nkm",vectors,delta,vectors,optimize=True)
            scale=np.sqrt(problem.focal_weight)*rootw
            residual[:,start:start+2]=np.minimum(eigen,0)*scale[:,None]
            jac[:,start:start+2]=deigen*(eigen<0)[:,:,None]*scale[:,None,None]
        support=np.einsum("ni,ni->n",F[:,0],N)
        delta_support=np.einsum("nim,ni->nm",dF[:,0],N)
        delta_support+=np.einsum("ni,nim->nm",F[:,0],dN)
        scale=np.sqrt(problem.support_weight)*rootw
        residual[:,7]=np.minimum(support-rho,0)*scale
        jac[:,7]=delta_support*(support<rho)[:,None]*scale[:,None]
        eigen,vectors=np.linalg.eigh(II)
        deigen=np.einsum("nik,nijm,njk->nkm",vectors,dII,vectors,optimize=True)
        branch_scale=np.sqrt(problem.convex_weight)*rho*rootw*(problem.ref.labels[ids]>0)
        residual[:,8:10]=np.maximum(eigen,0)*branch_scale[:,None]
        jac[:,8:10]=deigen*(eigen>0)[:,:,None]*branch_scale[:,None,None]
        J=jac.reshape(-1,m);R=residual.ravel()
        H+=J.T@J;g+=J.T@R;cost+=.5*float(R@R)
    H=.5*(H+H.T)
    gradient_error=float(np.linalg.norm(g-current["joint_gradient"])/max(np.linalg.norm(g),np.linalg.norm(current["joint_gradient"]),1.e-14))
    objective_error=float(abs(cost-current["objective"])/max(cost,current["objective"],1.e-14))
    interior_gradient_error=float(np.linalg.norm(g[:m0]-current["gradient"])/max(np.linalg.norm(g[:m0]),np.linalg.norm(current["gradient"]),1.e-14))
    waist_gradient_error=float(np.linalg.norm(g[m0:]-current["joint_gradient"][m0:])/max(np.linalg.norm(g[m0:]),np.linalg.norm(current["joint_gradient"][m0:]),1.e-14))
    scale=np.sqrt(np.maximum(H.diagonal(),max(H.diagonal())*1.e-13))
    scaled=H/scale[:,None]/scale[None,:];sg=g/scale
    eigen,vectors=np.linalg.eigh(scaled)
    keep=eigen>max(eigen[-1]*1.e-9,1.e-12)
    reduction=.5*float(np.sum((vectors[:,keep].T@sg)**2/eigen[keep]))
    interior_eigen,interior_vectors=np.linalg.eigh(scaled[:m0,:m0])
    interior_keep=interior_eigen>max(interior_eigen[-1]*1.e-9,1.e-12)
    interior_reduction=.5*float(np.sum((interior_vectors[:,interior_keep].T@sg[:m0])**2/interior_eigen[interior_keep]))
    info=dict(**state_info,jacobian_adjoint_relative_error=gradient_error,
        interior_adjoint_relative_error=interior_gradient_error,waist_adjoint_relative_error=waist_gradient_error,
        interior_only_linearized_fraction_removable=interior_reduction/max(cost,1.e-30),
        added_waist_linearized_fraction_removable=(reduction-interior_reduction)/max(cost,1.e-30),
        exact_objective_relative_error=objective_error,
        normalized_eigenvalue_range=[float(eigen[0]),float(eigen[-1])],
        numerical_rank=int(sum(keep)),dimension=m,
        linearized_minimum_cost=max(0.,cost-reduction),
        linearized_fraction_removable=min(1.,max(0.,reduction/max(cost,1.e-30))),
        assembly_seconds=time.perf_counter()-started)
    if max(gradient_error,interior_gradient_error,waist_gradient_error)>3.e-7 or objective_error>3.e-10:
        raise ArithmeticError(("The complete actual Jacobian disagrees with the validated reverse adjoint",info))
    return H,g,scale,info


def main(cfg):
    started=time.perf_counter();Path("out").mkdir(exist_ok=True)
    joint=JointProblem(cfg);problem=joint.cap
    current,reason=joint.evaluate(joint.c,joint.theta)
    if current is None:raise ArithmeticError(("The retained actual waist-cap pair was rejected",reason))
    replay=float(np.max(abs(current["terminal"]-joint.original["state"])))
    actual_restore=dict(radial=float(np.max(abs(current["cap"]["r"]-joint.current["r"]))),
        sphere=float(np.max(abs(current["cap"]["Z"]-joint.current["Z"]))),
        actual_hard=float(np.max(abs(current["hard"]-joint.hard0))),waist_replay=replay)
    if max(actual_restore.values())>2.e-8:raise ArithmeticError(("Baseline actual hard lift changed retained field",actual_restore))
    diag,fields=problem.diagnostics(current["cap"])
    def belt_summary(state):
        return dict(maximum_hard_gram=max(a["summary"]["gram"] for a in state["snaps"]),
            maximum_hard_curvature=max(a["summary"]["peak"] for a in state["snaps"]),
            minimum_hard_support=min(a["summary"]["support"] for a in state["snaps"]),
            four_material_mark_error=state["curve"]["four_material_mark_error"])
    rows=[dict(iteration=0,**diag,**belt_summary(current))]
    checks=[];linear=[];mu=float(cfg["initial_damping"])
    joint.save(current,fields,0)
    print("ACTUAL_JOINT_WAIST_CAP_RESTORED",json.dumps(dict(
        saved_cap=joint.restoration,actual_pair=actual_restore,controls=joint.control_reports,initial=rows[0])),flush=True)
    for iteration in range(1,int(cfg["iterations"])+1):
        joint.restore(current)
        drh,dzh,dy,dk,dm,check=joint.boundary_columns(current)
        checks.append(dict(iteration=iteration,**check))
        np.savez_compressed("out/actual-joint-boundary-columns-current.npz",
            initial_state_columns=dy,relative_curvature_columns=dk,torsion_over_d_columns=dm,
            independent_waist_gradient=np.asarray(check["independent_waist_gradient"]),
            radial_coefficients=current["c"],waist_coefficients=current["theta"],iteration=iteration)
        H,g,scale,info=joint_normal_equations(problem,current["cap"],drh,dzh,int(cfg["chunk"]))
        linear.append(dict(iteration=iteration,**info))
        print("ACTUAL_JOINT_WAIST_CAP_FULL_JACOBIAN",json.dumps(dict(linear=linear[-1],chain=checks[-1])),flush=True)
        np.savez_compressed("out/actual-joint-normal-equations-current.npz",
            H=H,gradient=g,scale=scale,radial_coefficients=current["c"],waist_coefficients=current["theta"],
            damping=mu,iteration=iteration)
        accepted=None;trials=[];m0=problem.B.dim
        for damping_trial in range(4):
            d=-np.linalg.solve(H/scale[:,None]/scale[None,:]+mu*np.eye(len(g)),g/scale)/scale
            dr=problem.B.apply(d[:m0])+np.einsum("nkm,m->nk",drh,d[m0:])
            dki=dk@d[m0:];dmi=dm@d[m0:]
            limiter=max(float(max(abs(dr[:,0])))/float(cfg["maximum_radius_step"]),
                float(max(np.linalg.norm(dr[:,1:3],axis=1)))/float(cfg["maximum_gradient_step"]),
                float(np.max(abs(dki)))/float(cfg["maximum_waist_curvature_fraction"]),
                float(np.max(abs(dmi)))/float(cfg["maximum_waist_torsion_fraction"]),1.)
            d/=limiter;prediction=float(g@d)
            if prediction>=0:raise ArithmeticError("Nonnegative joint full physical direction")
            step=1.
            for trial in range(12):
                candidate,reason=joint.evaluate(current["c"]+step*d[:m0],current["theta"]+step*d[m0:])
                if candidate is not None:
                    reason="actual_objective"
                    if candidate["cap"]["objective"]<=current["cap"]["objective"]+1.e-4*step*prediction:
                        accepted=candidate;break
                trials.append(dict(damping=mu,step=step,reason=reason,
                    objective=None if candidate is None else candidate["cap"]["objective"]))
                del candidate
                step*=.5
            if accepted is not None:break
            mu*=10
        del drh,dzh,dy,dk,dm
        if accepted is None:
            fc.dump("out/actual-joint-no-step.json",dict(iteration=iteration,trials=trials))
            print("ACTUAL_JOINT_WAIST_CAP_NO_STEP",json.dumps(dict(iteration=iteration,trials=trials)),flush=True)
            joint.restore(current);break
        decrease=-step*float(g@d)-.5*step**2*float(d@H@d)
        ratio=(current["cap"]["objective"]-accepted["cap"]["objective"])/max(decrease,1.e-30)
        current=accepted;gc.collect()
        diag,fields=problem.diagnostics(current["cap"])
        row=dict(iteration=iteration,step=step,damping=mu,failed_trials=len(trials),
            actual_to_model_decrease=float(ratio),waist_coefficient_norm=float(np.linalg.norm(current["theta"])),
            **diag,**belt_summary(current))
        rows.append(row);joint.save(current,fields,iteration)
        np.savez_compressed(Path("out")/("accepted-actual-joint-"+str(iteration)+".npz"),
            six=fields[0],N=fields[1],labels=problem.ref.labels,
            radial_two_jet=current["cap"]["r"],sphere_chart_two_jets=current["cap"]["Z"],
            radial_coefficients=current["c"],waist_coefficients=current["theta"],
            initial_state=current["initial"],state=current["terminal"],hard_six=current["hard"],
            jets=np.asarray([a["jets"] for a in current["snaps"]]),
            actual_six=np.asarray([a["actual_six"] for a in current["snaps"]]))
        fc.dump("out/actual-joint-waist-cap-progress.json",dict(steps=rows,linearizations=linear,chain_checks=checks))
        print("ACTUAL_JOINT_WAIST_CAP_ACCEPTED",json.dumps(row),flush=True)
        mu=max(mu*.4,1.e-9) if ratio>.75 else min(mu*4,1.e4) if ratio<.25 else mu
        if diag["gram"]<=1.e-6 and diag["curvature"]<=1/problem.rho and diag["support"]>=problem.rho and diag["upper_positive_B_max"]<=1.e-8:break
    F,N,err,k,support,edge=fields
    samples=np.r_[np.flatnonzero(problem.ref.labels==0)[::6],
        np.flatnonzero(problem.ref.labels==1)[::3],np.flatnonzero(problem.ref.labels==2)[::2],
        np.flatnonzero(problem.ref.labels==3)]
    bf=np.asarray([wa.shift(a["actual_six"],joint.eta)[::max(1,len(joint.s)//192)] for a in current["snaps"]])
    balls=h.surf.pair_gates(np.vstack((F[samples,0],bf[:,:,0].reshape(-1,3))),
        np.vstack((N[samples],h.surf.unpack(bf.reshape(-1,6,3)))),.946346)
    summary=dict(restoration=joint.restoration,actual_pair_restoration=actual_restore,
        controls=joint.control_reports,steps=rows,linearizations=linear,chain_checks=checks,
        balls=balls,physical_cap_evaluations=problem.calls,actual_belt_evaluations=joint.belt_calls,
        seconds=time.perf_counter()-started,previous_scalar_optimization_steps_repeated=0,
        previous_positive_amplitude_trials_repeated=0,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="A joint actual 317-column full-cap Jacobian and new physically reconstructed nonplanar hard belts. The initial metric and material labels are fixed; finite fields are not yet an all-time closed embedding or a continuous normal-tube proof.")
    fc.dump("out/actual-joint-waist-cap-summary.json",summary)
    print("ACTUAL_JOINT_WAIST_CAP_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()))
