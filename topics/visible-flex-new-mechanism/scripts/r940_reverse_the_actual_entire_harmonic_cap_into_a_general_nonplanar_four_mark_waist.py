"""Transpose the complete actual cap through its C2 hard lift and moving waist.

The old interior field is restored exactly. The C2 lift, two elliptic solves,
stereographic two-jets, all six terminal belt traces, discrete RK4 stages and
the general nonplanar Frenet/chord correction are differentiated explicitly.
"""
from pathlib import Path
import argparse,hashlib,json,time
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
import focal as fc
import waist as wa
import belt
h=fc.h
dot=fc.old.dot

class LiftTranspose:
    def __init__(self,bound,xi):
        self.bound=bound;self.xi=xi
        self.theta,level=bound.geometry(xi)
        one=h.const(np.ones(len(xi)));self.t=level-one
        self.chi=h.smoother(level,.10,.88)
        self.grid=bound.ang;self.n=len(self.grid)-1
        self.index=np.clip(np.searchsorted(self.grid,self.theta[:,0],side="right")-1,0,self.n-1)
        self.next=(self.index+1)%self.n
        self.width=np.diff(self.grid)
        self.hs=self.width[self.index]
        self.x=(self.theta[:,0]-self.grid[self.index])/self.hs
        i=np.arange(self.n);before=(i-1)%self.n;after=(i+1)%self.n
        hp=np.roll(self.width,1);hn=self.width
        row=np.repeat(i,3);col=np.column_stack((before,i,after)).ravel()
        A=sp.coo_matrix((np.column_stack((hp,2*(hp+hn),hn)).ravel(),(row,col)),shape=(self.n,self.n)).tocsc()
        self.cubic_factor=splu(A)
        self.cubic_rhs=sp.coo_matrix((6*np.column_stack((1/hp,-1/hp-1/hn,1/hn)).ravel(),(row,col)),shape=(self.n,self.n)).tocsr()
        self.polynomials=[
            [1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
            [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]

    def compose_pullback(self,load):
        t=self.theta
        return np.column_stack((load[:,0],
            load[:,1]*t[:,1]+load[:,2]*t[:,2]+np.sum(load[:,3:]*t[:,3:],axis=1),
            load[:,3]*t[:,1]**2+load[:,4]*t[:,1]*t[:,2]+load[:,5]*t[:,2]**2))

    def quintic(self,load):
        out=np.zeros((self.n,3))
        for endpoint,index in ((0,self.index),(1,self.next)):
            for order in range(3):
                polynomial=np.asarray(self.polynomials[3*endpoint+order])
                value=np.zeros(len(self.x))
                for derivative in range(3):
                    coef=np.polynomial.polynomial.polyder(polynomial,m=derivative)
                    value+=load[:,derivative]*np.polynomial.polynomial.polyval(self.x,coef)*self.hs**(order-derivative)
                out[:,order]+=np.bincount(index,weights=value,minlength=self.n)
        return out

    def cubic(self,load):
        t=self.x;om=1-t;hh=self.hs
        direct=np.bincount(self.index,weights=load[:,0]*om-load[:,1]/hh,minlength=self.n)
        direct+=np.bincount(self.next,weights=load[:,0]*t+load[:,1]/hh,minlength=self.n)
        q0=load[:,0]*hh**2*(om**3-om)/6+load[:,1]*hh*(-3*om**2+1)/6+load[:,2]*om
        q1=load[:,0]*hh**2*(t**3-t)/6+load[:,1]*hh*(3*t**2-1)/6+load[:,2]*t
        second=np.bincount(self.index,weights=q0,minlength=self.n)
        second+=np.bincount(self.next,weights=q1,minlength=self.n)
        return direct+self.cubic_rhs.T@self.cubic_factor.solve(second,trans="T")

    def forward(self,jet):
        return self.bound.lifts(self.xi,[self.bound.rim_decomposition(jet)],True)[1][0]

    def reverse(self,load):
        q=fc.multiply_pullback(self.chi,load)
        value=self.quintic(self.compose_pullback(q))
        radial=self.cubic(self.compose_pullback(fc.multiply_pullback(self.t,q)))
        radial2=self.cubic(self.compose_pullback(.5*fc.multiply_pullback(h.mul(self.t,self.t),q)))
        result=np.zeros((self.n,6))
        t=self.bound.theta
        result[:,0]=value[:,0]
        result[:,2]=value[:,1]/t[:,2]-value[:,2]*t[:,5]/t[:,2]**3
        result[:,5]=value[:,2]/t[:,2]**2
        A=self.bound.x0[:,1:3];xi=self.bound.x0[:,0]
        direction=np.linalg.solve(A.swapaxes(1,2),xi[:,:,None])[:,:,0]
        beta=np.einsum("ni,nj,nija->na",direction,direction,
            self.bound.x0[:,[3,4,4,5]].reshape(-1,2,2,2))
        subtract=np.linalg.solve(A.swapaxes(1,2),beta[:,:,None])[:,:,0]
        result[:,1:3]+=radial[:,None]*direction-radial2[:,None]*subtract
        result[:,3]+=radial2*direction[:,0]**2
        result[:,4]+=2*radial2*direction[:,0]*direction[:,1]
        result[:,5]+=radial2*direction[:,1]**2
        return result

def stereographic_pullback(J,qr,qz):
    x,y,z=J.transpose(2,0,1)
    r,Z=h.stereographic(J);v=h.inv(r+y)
    result=np.zeros_like(J)
    result[:,:,0]=fc.multiply_pullback(v,qz[:,:,0])
    result[:,:,2]=fc.multiply_pullback(v,qz[:,:,1])
    qv=fc.multiply_pullback(x,qz[:,:,0])+fc.multiply_pullback(z,qz[:,:,1])
    qden=-fc.multiply_pullback(h.mul(v,v),qv)
    result[:,:,1]+=qden
    qnorm=fc.multiply_pullback(.5*h.inv(r),qr+qden)
    for axis in range(3):
        result[:,:,axis]+=2*fc.multiply_pullback(J[:,:,axis],qnorm)
    return result

def full_boundary_cotangent(problem,current,lift):
    qr=current["radial_six_cotangent"]
    qz=current["sphere_six_direct_cotangent"].copy()
    u=current["r"][:,1:3];a=np.sqrt(1-np.sum(u*u,axis=1))
    adj=np.stack((problem.U@current["adjoint"],problem.V@current["adjoint"]),axis=1)
    conductivity=a[:,None,None]*np.eye(2)[None]+u[:,:,None]*u[:,None,:]/a[:,None,None]
    qz[:,1:3]-=problem.dA[:,None,None]*(conductivity@adj)
    lr=lift.reverse(qr)
    lz=np.stack([lift.reverse(qz[:,:,j]) for j in range(2)],axis=2)
    qJ=stereographic_pullback(problem.ref.hard.j,lr,lz)
    return qJ,dict(radial=lr,sphere=lz,base_sphere=qz)

def terminal_pullback(state,qJ,eta):
    qJ=wa.shift(qJ,-eta)
    P=np.cosh(wa.D*wa.WIDTH);dp=wa.D*np.sinh(wa.D*wa.WIDTH)
    p=np.tan(state[:,0]);q=np.tan(state[:,1]);den=p+q
    k=2*wa.D/den;m=wa.D*(p-q)/den;n=-2*wa.D*p*q/den
    N=state[:,11:14];out=np.zeros_like(state)
    out[:,2:5]=qJ[:,0]
    out[:,5:8]=P*qJ[:,2]+dp*qJ[:,4]
    out[:,8:11]=qJ[:,1]-P*dp*qJ[:,5]
    out[:,11:14]=n[:,None]*qJ[:,3]+P*m[:,None]*qJ[:,4]+P*P*k[:,None]*qJ[:,5]
    lk=P*P*dot(qJ[:,5],N);lm=P*dot(qJ[:,4],N);ln=dot(qJ[:,3],N)
    out[:,0]=(1+p*p)*(-2*wa.D*lk+2*wa.D*q*lm-2*wa.D*q*q*ln)/den**2
    out[:,1]=(1+q*q)*(-2*wa.D*lk-2*wa.D*p*lm-2*wa.D*p*p*ln)/den**2
    return out

def antiderivative(x):
    n=len(x);frequency=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n)
    frequency[n//2]=0;ok=abs(frequency)>0
    fourier=np.fft.fft(x,axis=0);out=np.zeros_like(fourier)
    out[ok]=fourier[ok]/frequency[ok,None]
    return np.fft.ifft(out,axis=0).real

def quarter_weights(maker):
    t=maker.trans.conj().copy()
    t[:,1:-1]*=.5
    return maker.n*np.fft.irfft(t,n=maker.n,axis=1)

def general_curve_pullback(initial,load,maker,ds):
    T=initial[:,5:8];Ts=ds(T);along=dot(T,Ts)
    K=Ts-T*along[:,None];k=wa.norm(K);N=K/k[:,None]
    V=np.cross(N,T);Vs=ds(V);m=dot(Vs,N)
    qp,qm=load[:,0],load[:,1]
    qk=-(wa.D+m)*qp/(k*k+(wa.D+m)**2)-(wa.D-m)*qm/(k*k+(wa.D-m)**2)
    qt=k*qp/(k*k+(wa.D+m)**2)-k*qm/(k*k+(wa.D-m)**2)
    qT=load[:,5:8].copy()
    qV=load[:,8:11]-ds(qt[:,None]*N)
    qN=load[:,11:14]+qt[:,None]*Vs
    qN+=np.cross(T,qV);qT+=np.cross(qV,N)
    qK=(qN-N*dot(qN,N)[:,None])/k[:,None]+qk[:,None]*N
    projected=dot(qK,T)
    qTs=qK-T*projected[:,None]
    qT-=along[:,None]*qK+Ts*projected[:,None]+ds(qTs)
    e=np.zeros(maker.n);e[0]=1
    anchored=load[:,2:5]-wa.shift(e,-maker.eta)[:,None]*np.sum(load[:,2:5],axis=0)[None,:]
    qT-=antiderivative(anchored)
    qraw=qT-T*dot(T,qT)[:,None]
    matrix=[]
    for v in maker.Q:
        matrix.append(maker.chords(v-T*dot(T,v)[:,None]).ravel())
    matrix=np.column_stack(matrix)
    qcorrection=np.einsum("ni,kni->k",qraw,maker.Q)
    lagrange=np.linalg.solve(matrix.T,qcorrection).reshape(2,3)
    qT-=quarter_weights(maker).T@lagrange
    return qT-T*dot(T,qT)[:,None]

def corrected_tangent_variation(maker,raw):
    T=maker.y[:,5:8]
    v=raw-T*dot(T,raw)[:,None]
    Q=maker.Q-T[None]*np.einsum("ni,kni->kn",T,maker.Q)[:,:,None]
    matrix=np.column_stack([maker.chords(q).ravel() for q in Q])
    coeff=np.linalg.solve(matrix,-maker.chords(v).ravel())
    return v+np.einsum("k,kni->ni",coeff,Q)

def choose_direction(initial,qraw,maker,ds,degree,kind):
    T=initial[:,5:8];Ts=ds(T);k=wa.norm(Ts)
    N=Ts/k[:,None];V=np.cross(N,T);m=dot(ds(V),N)
    qa=dot(qraw,N);qb=dot(qraw,V)
    qa=(qa+np.roll(qa,maker.half))*.5
    qb=(qb-np.roll(qb,maker.half))*.5
    mask=np.sin(4*np.pi*(maker.s-maker.eta)/belt.PERIOD)**4
    a=-mask*wa.lowpass(mask*qa,degree) if kind!="binormal" else np.zeros(maker.n)
    b=-mask*wa.lowpass(mask*qb,degree) if kind!="normal" else np.zeros(maker.n)
    raw=a[:,None]*N+b[:,None]*V
    raw[maker.half:]=-raw[:maker.half]
    v=corrected_tangent_variation(maker,raw)
    dTs=ds(v);dk=dot(dTs,N)
    dN=(dTs-N*dk[:,None])/k[:,None]
    dV=np.cross(dN,T)+np.cross(N,v)
    dm=dot(ds(dV),N)+dot(ds(V),dN)
    dC=antiderivative(v);dC-=wa.shift(dC,maker.eta)[0]
    scale=max(float(max(abs(dk)/k)),float(max(abs(dm))/wa.D),
        float(max(wa.norm(dN))),float(max(wa.norm(dV))),
        float(max(wa.norm(v))),float(max(wa.norm(dC))),1.e-30)
    raw/=scale
    variation=np.zeros_like(initial);variation[:,5:8]=raw
    return variation,dict(degree=degree,kind=kind,scale=scale,
        predicted_derivative=float(np.sum(qraw*raw)),
        delta_relative_curvature=float(max(abs(dk)/k))/scale,
        delta_torsion_over_d=float(max(abs(dm)))/wa.D/scale)

class MovingHardCap:
    def __init__(self,problem,lift,current_coeff):
        self.problem=problem;self.lift=lift;self.c=current_coeff
        self.rbase=problem.rbase.copy();self.base=problem.base.copy()
        self.hard=problem.ref.hard.j.copy()
        self.rh,self.zh=h.stereographic(self.hard)
    def solve(self,hard,gradient=True):
        r,z=h.stereographic(hard)
        self.problem.rbase=self.rbase+self.lift.forward(r-self.rh)
        self.problem.base=self.base+np.stack([self.lift.forward(z[:,:,j]-self.zh[:,:,j]) for j in range(2)],axis=2)
        self.problem.ref.hard.j=hard
        return self.problem.solve(self.c,gradient=gradient)

def main(cfg):
    started=time.perf_counter();Path("out").mkdir(exist_ok=True)
    problem=fc.FocalProblem(cfg)
    saved=np.load("newton_previous/actual-focal-cap-current.npz")
    c=saved["radial_increment_coefficients"].copy()
    current=problem.solve(c)
    match=dict(radial=float(np.max(abs(current["r"]-saved["radial_two_jet"]))),
        sphere=float(np.max(abs(current["Z"]-saved["sphere_chart_two_jets"]))))
    if max(match.values())>2.e-9:raise ArithmeticError(("Saved Newton field changed",match))
    lift=LiftTranspose(problem.bound,problem.xi);moving=MovingHardCap(problem,lift,c)
    qJ,loads=full_boundary_cotangent(problem,current,lift)
    baseline_diag,baseline_fields=problem.diagnostics(current)
    baseline_F,baseline_N=baseline_fields[:2]
    baseline_B=np.einsum("nka,na->nk",baseline_F[:,3:],baseline_N)[:,[0,1,1,2]].reshape(-1,2,2)
    baseline_diag["upper_positive_B_max"]=float(max(np.linalg.eigvalsh(baseline_B[problem.ref.labels>0])[:,-1]))
    fc.dump("out/hard-lift-restoration.json",match)
    baseline=np.load("actual-hard.npz");initial=baseline["initial_state"]
    s=baseline["s"];n=len(s);eta=.32*.025/.95
    belt.D=wa.D;belt.WIDTH=wa.WIDTH
    frequency=(2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n))[:,None]
    def ds(a):return np.fft.ifft(frequency*np.fft.fft(a,axis=0),axis=0).real
    checks=[]
    rng=np.random.default_rng(94020261208)
    # This checks the new exact transpose of the full C2 material lift.
    test=np.zeros((n,6))
    for j in range(6):
        for k in range(1,5):
            test[:,j]+=rng.normal()*np.cos(2*np.pi*k*s/belt.PERIOD)+rng.normal()*np.sin(2*np.pi*k*s/belt.PERIOD)
    for name,load in (("radial",current["radial_six_cotangent"]),("sphere",loads["base_sphere"][:,:,0])):
        forward=float(np.sum(lift.forward(test)*load))
        reverse=float(np.sum(test*lift.reverse(load)))
        relative=abs(forward-reverse)/max(abs(forward),abs(reverse),1.e-12)
        row=dict(stage="C2_lift",field=name,forward=forward,reverse=reverse,relative_error=relative)
        checks.append(row)
        if relative>3.e-8:raise ArithmeticError(("New hard lift transpose failed",row))
    # Use an actual six-jet perturbation of the three traces to verify the
    # full cap boundary derivative, with both harmonic solves recomputed.
    perturb=np.zeros_like(moving.hard)
    for axis in range(3):
        x=np.cos(2*np.pi*(axis+1)*s/belt.PERIOD+.2*axis)
        v=np.sin(2*np.pi*(axis+2)*s/belt.PERIOD+.3*axis)
        vv=np.cos(2*np.pi*(axis+3)*s/belt.PERIOD+.4*axis)
        perturb[:,0,axis]=x;perturb[:,1,axis]=v;perturb[:,3,axis]=vv
        perturb[:,2,axis]=ds(x[:,None])[:,0]
        perturb[:,4,axis]=ds(v[:,None])[:,0]
        perturb[:,5,axis]=ds(ds(x[:,None]))[:,0]
    perturb/=max(wa.norm(perturb.reshape(-1,3)))
    prediction=float(np.sum(qJ*perturb))
    for epsilon in (2.e-5,1.e-5):
        plus=moving.solve(moving.hard+epsilon*perturb,False)
        minus=moving.solve(moving.hard-epsilon*perturb,False)
        if plus is None or minus is None:raise ArithmeticError("Boundary check left scalar support")
        actual=(plus["objective"]-minus["objective"])/(2*epsilon)
        relative=abs(actual-prediction)/max(abs(actual),abs(prediction),1.e-10)
        row=dict(stage="entire_solved_cap",epsilon=epsilon,predicted=prediction,actual=actual,relative_error=relative)
        checks.append(row)
        if relative>5.e-4:raise ArithmeticError(("New complete boundary derivative failed",row))
    moving.solve(moving.hard)
    # Reconstruct only the retained new waist's RK stages, needed for its
    # new boundary objective; this is not a rerun of the old optimization.
    terminal,history,_=wa.march(initial,int(cfg["belt_steps"]),ds,keep=True)
    replay=float(np.max(abs(terminal-baseline["state"])))
    if replay>3.e-10:raise ArithmeticError(("Changed actual retained waist",replay))
    terminal_load=terminal_pullback(terminal,qJ,eta)
    initial_load=wa.reverse(history,terminal_load,ds)
    del history
    maker=wa.FourMarks(initial,s,eta,ds)
    qraw=general_curve_pullback(initial,initial_load,maker,ds)
    np.savez_compressed("out/complete-physical-hard-and-waist-cotangents.npz",
        hard_six_cotangent=qJ,hard_radius_cotangent=loads["radial"],
        hard_sphere_cotangent=loads["sphere"],waist_state_cotangent=initial_load,
        corrected_raw_unit_tangent_cotangent=qraw,initial_state=initial,s=s,
        baseline_radial_coefficients=c,phase=.025,material_shift=eta)
    print("ACTUAL_HARD_BOUNDARY_ADJOINT_VALIDATED",json.dumps(dict(restored=match,
        retained_waist_replay=replay,checks=checks,baseline=baseline_diag)),flush=True)
    fc.dump("out/hard-boundary-adjoint-checks.json",dict(checks=checks,replay=replay))
    rows=[];best=dict(objective=current["objective"],tag="baseline")
    for index,(kind,degree) in enumerate((("normal",8),("binormal",8),("combined",12))):
        variation,meta=choose_direction(initial,qraw,maker,ds,degree,kind)
        eps=1.e-5;solutions=[]
        for sign in (1,-1):
            y0,curve=maker.make(variation,sign*eps)
            end,_,_=wa.march(y0,int(cfg["belt_steps"]),ds)
            jets=belt.output(wa.WIDTH,end,ds)[0]
            candidate=moving.solve(wa.shift(jets,eta),False)
            if candidate is None:raise ArithmeticError("New true-curve derivative left scalar support")
            solutions.append(candidate["objective"])
        actual=(solutions[0]-solutions[1])/(2*eps)
        relative=abs(actual-meta["predicted_derivative"])/max(abs(actual),abs(meta["predicted_derivative"]),1.e-10)
        meta.update(full_actual_derivative=actual,full_actual_relative_error=relative)
        print("ACTUAL_FULL_WORLD_WAIST_DERIVATIVE",json.dumps(meta),flush=True)
        if relative>8.e-4:raise ArithmeticError(("General nonplanar complete derivative failed",meta))
        for amplitude in cfg["new_amplitudes"]:
            y0,curve=maker.make(variation,float(amplitude))
            end,_,snaps=wa.march(y0,int(cfg["belt_steps"]),ds,monitor=True)
            jets=belt.output(wa.WIDTH,end,ds)[0];hard=wa.shift(jets,eta)
            candidate=moving.solve(hard)
            tag=str(index)+"-"+kind+"-"+str(amplitude).replace(".","p")
            row=dict(direction=meta,amplitude=amplitude,curve=curve,tag=tag,
                belt_gram=max(a["summary"]["gram"] for a in snaps),
                belt_curvature=max(a["summary"]["peak"] for a in snaps),
                belt_support=min(a["summary"]["support"] for a in snaps))
            if candidate is None:
                row["admissible"]=False
            else:
                physical,fields=problem.diagnostics(candidate)
                row.update(admissible=True,physical=physical)
                F,N,err,k,support,edge=fields
                B=np.einsum("nka,na->nk",F[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
                physical["upper_positive_B_max"]=float(max(np.linalg.eigvalsh(B[problem.ref.labels>0])[:,-1]))
                samples=np.r_[np.flatnonzero(problem.ref.labels==0)[::6],np.flatnonzero(problem.ref.labels==1)[::3],np.flatnonzero(problem.ref.labels==2)[::2],np.flatnonzero(problem.ref.labels==3)]
                bj=np.asarray([wa.shift(a["jets"],eta)[::max(1,n//192)] for a in snaps]).reshape(-1,6,3)
                physical["sample_balls"]=h.surf.pair_gates(np.vstack((F[samples,0],bj[:,0])),np.vstack((N[samples],h.surf.unpack(bj))),.946346)
                np.savez_compressed("out/"+tag+"-entire-cap-and-hard-belt.npz",
                    s=s,initial_state=y0,state=end,hard_six=hard,
                    belt_v=np.array([a["v"] for a in snaps]),
                    belt_jets=np.asarray([a["jets"] for a in snaps]),
                    belt_actual_six=np.asarray([a["actual_six"] for a in snaps]),
                    six=F,N=N,labels=problem.ref.labels,gram_error=err,curvature=k,support=support,
                    radial_two_jet=candidate["r"],sphere_chart_two_jets=candidate["Z"],
                    harmonic_coefficients=candidate["coeff"],radial_coefficients=c,
                    edge_six=edge,waist_tangent_direction=variation[:,5:8],phase=.025)
                if candidate["objective"]<best["objective"]:
                    best=dict(objective=candidate["objective"],tag=tag,physical=physical)
            rows.append(row);fc.dump("out/new-actual-complete-boundary-fields.json",rows)
            print("ACTUAL_MOVED_WAIST_ENTIRE_CAP",json.dumps(row),flush=True)
    summary=dict(restoration=match,baseline=baseline_diag,replayed_new_waist_state_difference=replay,checks=checks,
        fields=rows,best=best,physical_evaluations=problem.calls,
        old_optimizations_repeated=0,old_mother_belt_replayed=0,
        one_retained_new_waist_stage_replay=1,seconds=time.perf_counter()-started,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="A complete actual boundary derivative and new full physical caps from true normalized nonplanar four-mark-preserving waist controls; finite samples and lower objective do not certify an exact whole closed family.")
    fc.dump("out/complete-physical-boundary-adjoint-summary.json",summary)
    print("ACTUAL_COMPLETE_PHYSICAL_BOUNDARY_ADJOINT_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()))
