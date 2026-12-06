"""Differentiate the real negative belt, then create actual new hard boundaries.

Replays the existing 2048 x 360 mother trajectory only to retain the four
stages needed by its exact discrete adjoint, and verifies it against the saved
state. No old cap solve is repeated. New outputs are full waist gradients,
independent differential checks and actual normalized, chord-corrected curves.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import belt

D=.18
WIDTH=.30

def norm(x):return np.linalg.norm(x,axis=-1)
def per(a,b):return np.sum(a*b,axis=-1)
def shift(x,eta):
    n=len(x);w=2j*np.pi*np.arange(n//2+1)/belt.PERIOD
    return np.fft.irfft(np.fft.rfft(x,axis=0)*np.exp(eta*w).reshape((-1,)+(1,)*(x.ndim-1)),n=n,axis=0)

def rhs_pullback(v,y,z,ds):
    P=np.cosh(D*v);alpha=D*np.tanh(D*v)
    p=np.tan(y[:,0]);q=np.tan(y[:,1]);den=p+q
    m=D*(p-q)/den;nn=-2*D*p*q/den
    mp=2*D*q/den**2;mq=-2*D*p/den**2
    np_= -2*D*q*q/den**2;nq= -2*D*p*p/den**2
    da,db=ds(y[:,:2]).T
    E,V,N=y[:,5:8],y[:,8:11],y[:,11:14]
    mu=per(z[:,5:8],N)-per(z[:,11:14],E)
    nu=per(z[:,8:11],N)-per(z[:,11:14],V)
    out=np.zeros_like(y)
    out[:,0]=(1+p*p)*(z[:,1]*(alpha+db/P)+mp*mu+np_*nu)+ds((z[:,0]*q/P)[:,None])[:,0]
    out[:,1]=(1+q*q)*(z[:,0]*(alpha-da/P)+mq*mu+nq*nu)-ds((z[:,1]*p/P)[:,None])[:,0]
    out[:,5:8]=-m[:,None]*z[:,11:14]
    out[:,8:11]=z[:,2:5]-nn[:,None]*z[:,11:14]
    out[:,11:14]=m[:,None]*z[:,5:8]+nn[:,None]*z[:,8:11]
    return out

def march(initial,steps,ds,keep=False,monitor=False):
    y=initial.copy();h=WIDTH/steps;history=[];snap=[]
    for j in range(steps+1):
        v=j*h
        if monitor and (j%(steps//8)==0 or j==steps):
            jets,N,k,err=belt.output(v,y,ds)
            Ps=ds(y[:,2:5]);Q=y[:,8:11]
            PP=ds(Ps);PQ=ds(Q);QQ=jets[:,3]
            area=norm(np.cross(Ps,Q));normal=np.cross(Ps,Q)/area[:,None]
            g11=per(Ps,Ps);g12=per(Ps,Q);g22=per(Q,Q)
            l=per(PP,normal);m=per(PQ,normal);nn=per(QQ,normal)
            H=(l*g22+nn*g11-2*m*g12)/(2*area*area)
            K=(l*nn-m*m)/(area*area)
            kap=abs(H)+np.sqrt(np.maximum(0,H*H-K))
            pe=np.cosh(D*v);a=g11/(pe*pe)-1;b=g22-1;c=g12/pe
            gram=abs((a+b)/2)+np.hypot((a-b)/2,c)
            actual=np.stack((y[:,2:5],Q,Ps,QQ,PQ,PP),axis=1)
            snap.append(dict(v=v,jets=jets.copy(),actual_six=actual,normal=normal.copy(),
                state=y.copy(),summary=dict(v=v,gram=float(max(gram)),peak=float(max(kap)),
                  support=float(min(-per(y[:,2:5],normal))),frame_and_jet_residual=err)))
        if j==steps:break
        k1=belt.rhs(v,y,ds);y2=y+h*k1/2
        k2=belt.rhs(v+h/2,y2,ds);y3=y+h*k2/2
        k3=belt.rhs(v+h/2,y3,ds);y4=y+h*k3
        k4=belt.rhs(v+h,y4,ds)
        if keep:history.append((y.copy(),y2,y3,y4))
        y+=h*(k1+2*k2+2*k3+k4)/6
        if not np.isfinite(y).all():raise ArithmeticError(("nonfinite real belt",j))
    return y,history,snap

def reverse(history,end,ds):
    z=end.copy();h=WIDTH/len(history)
    for j in range(len(history)-1,-1,-1):
        v=j*h;y1,y2,y3,y4=history[j]
        base=z.copy();k1=h*z/6;k2=h*z/3;k3=h*z/3;k4=h*z/6
        t=rhs_pullback(v+h,y4,k4,ds);base+=t;k3+=h*t
        t=rhs_pullback(v+h/2,y3,k3,ds);base+=t;k2+=h*t/2
        t=rhs_pullback(v+h/2,y2,k2,ds);base+=t;k1+=h*t/2
        z=base+rhs_pullback(v,y1,k1,ds)
    return z

def end_traces(y,eta,nout):
    p=np.tan(y[:,0]);q=np.tan(y[:,1]);nn=-2*D*p*q/(p+q)
    ratio=len(y)//nout
    return np.stack([shift(a,eta)[::ratio] for a in (y[:,2:5],y[:,8:11],nn[:,None]*y[:,11:14])])

def end_pullback(y,weights,eta):
    n=len(y);ratio=n//weights.shape[1]
    full=np.zeros((3,n,3));full[:,::ratio]=weights
    full=np.stack([shift(a,-eta) for a in full])
    p=np.tan(y[:,0]);q=np.tan(y[:,1]);den=p+q
    nn=-2*D*p*q/den
    qa=-2*D*q*q/den**2*(1+p*p);qb=-2*D*p*p/den**2*(1+q*q)
    coeff=per(full[2],y[:,11:14])
    z=np.zeros_like(y);z[:,0]=qa*coeff;z[:,1]=qb*coeff
    z[:,2:5]=full[0];z[:,8:11]=full[1];z[:,11:14]=nn[:,None]*full[2]
    return z

def initial_variation(initial,xi,w,ds):
    E,V,N=initial[:,5:8],initial[:,8:11],initial[:,11:14]
    k=D/np.tan(initial[:,0])
    d=lambda x:ds(x[:,None])[:,0]
    eta=d(xi)/k;a=k*xi+d(eta);f=d(w);g=d(f)/k
    dk=d(a);dm=-k*f-d(g)
    out=np.zeros_like(initial)
    out[:,0]=(k*dm-D*dk)/(k*k+D*D)
    out[:,1]=(-k*dm-D*dk)/(k*k+D*D)
    out[:,2:5]=xi[:,None]*E+eta[:,None]*N+w[:,None]*V
    out[:,5:8]=a[:,None]*N+f[:,None]*V
    out[:,8:11]=-f[:,None]*E-g[:,None]*N
    out[:,11:14]=-a[:,None]*E+g[:,None]*V
    return out,dk,dm

def waist_gradients(initial,z,ds):
    E,V,N=initial[:,5:8],initial[:,8:11],initial[:,11:14]
    k=D/np.tan(initial[:,0]);d=lambda x:ds(x[:,None])[:,0]
    rK=-D*(z[:,0]+z[:,1])/(k*k+D*D)
    rM=k*(z[:,0]-z[:,1])/(k*k+D*D)
    ra=per(z[:,5:8],N)-per(z[:,11:14],E)
    rf=per(z[:,5:8],V)-per(z[:,8:11],E)
    rg=per(z[:,11:14],V)-per(z[:,8:11],N)
    u=ra-d(rK)
    gx=per(z[:,2:5],E)-d(per(z[:,2:5],N)/k)+k*u+d(d(u)/k)
    gw=per(z[:,2:5],V)-d(rf)+d(d((rg+d(rM))/k))+d(k*rM)
    return gx,gw

def lowpass(x,degree):
    n=len(x);co=np.fft.rfft(x)
    co[np.arange(len(co))>degree]=0
    return np.fft.irfft(co,n=n)

def normalized_direction(initial,s,gx,gw,eta,degree,kind,ds):
    n=len(s);half=n//2
    x=(gx+np.roll(gx,half))/2
    w=(gw-np.roll(gw,half))/2
    mask=np.sin(4*np.pi*(s-eta)/belt.PERIOD)**4
    xx=-mask*lowpass(mask*x,degree) if kind!="vertical" else np.zeros(n)
    ww=-mask*lowpass(mask*w,degree) if kind!="planar" else np.zeros(n)
    variation,dk,dm=initial_variation(initial,xx,ww,ds)
    k=D/np.tan(initial[:,0])
    scale=max(float(np.max(abs(dk)/k)),float(np.max(abs(dm)/D)),
      float(norm(variation[:,2:5]).max()),float(norm(variation[:,5:8]).max()),
      float(norm(variation[:,8:11]).max()),float(norm(variation[:,11:14]).max()),1.e-30)
    xx/=scale;ww/=scale;variation/=scale
    return xx,ww,variation,dict(degree=degree,kind=kind,scale=scale,
      predicted_derivative=float(gx@xx+gw@ww),delta_k_relative=float(np.max(abs(dk)/k)/scale),
      delta_torsion_over_d=float(np.max(abs(dm)/D)/scale),
      maximum_waist_displacement_derivative=float(norm(variation[:,2:5]).max()))

class FourMarks:
    def __init__(self,initial,s,eta,ds):
        self.y=initial;self.s=s;self.eta=eta;self.ds=ds;self.n=len(s);self.half=self.n//2
        L=belt.PERIOD;omega=2*np.pi*np.arange(self.n//2+1)/L
        self.trans=[]
        for j in range(2):
            a=eta+j*L/4;b=a+L/4
            z=np.zeros(len(omega),complex);z[0]=b-a
            z[1:]=2*(np.exp(1j*omega[1:]*b)-np.exp(1j*omega[1:]*a))/(1j*omega[1:])
            z[-1]/=2;z[-1]=z[-1].real
            self.trans.append(z/self.n)
        self.trans=np.asarray(self.trans)
        E,V,N=initial[:,5:8],initial[:,8:11],initial[:,11:14]
        u=(s-eta)%L;Q=[]
        for j in range(2):
            for frac,vertical in ((.15,False),(.85,False),(.5,True)):
                center=(j+frac)*L/4;width=.07*L/4
                z=(u-center)/width;opp=(u-(center+L/2))/width
                def bump(z):
                    out=np.zeros_like(z);ok=abs(z)<1
                    out[ok]=np.exp(1-1/(1-z[ok]**2))
                    return out
                weight=bump(z)+(-1 if vertical else 1)*bump(opp)
                Q.append(weight[:,None]*(V if vertical else N))
        self.Q=np.asarray(Q)
        self.Q[:,self.half:]=-self.Q[:,:self.half]
        self.target=self.chords(E)
    def chords(self,T):
        return np.einsum("ak,ki->ai",self.trans,np.fft.rfft(T,axis=0)).real
    def make(self,variation,amplitude):
        E=self.y[:,5:8];a=np.zeros(6)
        def one(coeff):
            raw=E+amplitude*variation[:,5:8]+np.einsum("k,kni->ni",coeff,self.Q)
            raw[self.half:]=-raw[:self.half]
            length=norm(raw);T=raw/length[:,None]
            r=self.chords(T)-self.target
            return T,length,r
        for it in range(16):
            T,length,res=one(a)
            if np.max(abs(res))<2.e-13:break
            J=[]
            for q in self.Q:
                q=(q-T*per(T,q)[:,None])/length[:,None]
                J.append(self.chords(q).reshape(-1))
            J=np.column_stack(J)
            step=np.linalg.solve(J,-res.reshape(-1))
            found=False
            for alpha in (1.,.5,.25,.125,.0625):
                if norm(one(a+alpha*step)[2].reshape(1,-1))[0]<norm(res.reshape(1,-1))[0]:
                    a+=alpha*step;found=True;break
            if not found:raise ArithmeticError(("four-mark correction stalled",amplitude,it))
        else:raise ArithmeticError(("four-mark correction did not converge",amplitude))
        T,length,res=one(a)
        diff=T-E;fr=2j*np.pi*np.fft.fftfreq(self.n,d=belt.PERIOD/self.n)
        coeff=np.fft.fft(diff,axis=0);out=np.zeros_like(coeff);ok=abs(fr)>0;ok[self.half]=False
        out[ok]=coeff[ok]/fr[ok,None]
        inc=np.fft.ifft(out,axis=0).real;inc-=shift(inc,self.eta)[0]
        C=self.y[:,2:5]+inc
        Ts=self.ds(T);tangent_defect=float(max(abs(per(T,Ts))))
        Ts-=T*per(T,Ts)[:,None];k=norm(Ts);N=Ts/k[:,None];V=np.cross(N,T)
        m=per(self.ds(V),N)
        if min(k)<=0 or min(D-abs(m))<=0:raise ArithmeticError(("nonhyperbolic new waist",float(min(k)),float(max(abs(m)))))
        angles=np.c_[np.arctan((D+m)/k),np.arctan((D-m)/k)]
        state=np.c_[angles,C,T,V,N]
        mark=shift(inc,self.eta)[::self.n//4]
        diagnostics=dict(amplitude=amplitude,newton_iterations=it,correction=a.tolist(),
            chord_residual=float(max(abs(res).reshape(-1))),four_material_mark_error=float(norm(mark).max()),
            raw_tangent_min_length=float(min(length)),minimum_k=float(min(k)),maximum_k=float(max(k)),
            maximum_abs_torsion=float(max(abs(m))),unit_tangent_derivative_defect=tangent_defect,
            position_derivative_defect=float(norm(self.ds(C)-T).max()),
            central_curve_defect=float(norm(C[:self.half]+C[self.half:]).max()),
            mean_tangent=diff.mean(axis=0).tolist())
        return state,diagnostics

def main(cfg,case,out):
    started=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    item=cfg["cases"][case];phase=float(item["phase"]);eta=.32*phase/.95
    saved=np.load(item["hard"]);n=len(saved["s"]);steps=360
    belt.D=D;belt.WIDTH=WIDTH
    s,theta,initial,ds=belt.prepare(phase,n)
    final,history,_=march(initial,steps,ds,keep=True)
    discrepancy=float(np.max(abs(final-saved["state"])))
    if discrepancy>3.e-11:raise ArithmeticError(("saved mother state mismatch",discrepancy))
    objectives={};gradients={};weights_all={}
    for name in ("membrane","membrane-and-focal"):
        data=np.load(Path(item["loads"])/(name+"-full-material-rim-loads.npz"))
        weights=data["discrete_weight"];weights_all[name]=weights
        if weights.shape!=(3,1024,3):raise ValueError(("load layout",weights.shape))
        terminal=end_pullback(final,weights,eta);start=reverse(history,terminal,ds)
        gx,gw=waist_gradients(initial,start,ds);gradients[name]=(gx,gw,start)
        x0=np.sin(4*np.pi*(s-eta)/belt.PERIOD)**4*np.cos(8*np.pi*s/belt.PERIOD)
        w0=np.sin(4*np.pi*(s-eta)/belt.PERIOD)**4*np.sin(6*np.pi*s/belt.PERIOD)
        variation,_,_=initial_variation(initial,x0,w0,ds)
        direct=float(np.sum(start*variation));reduced=float(gx@x0+gw@w0)
        objectives[name]=dict(direct_waist_pairing=direct,reduced_control_pairing=reduced,
            reduction_absolute_error=abs(direct-reduced),maximum_state_cotangent=float(max(abs(start).reshape(-1))),
            gradient_planar_even_norm=float(norm(((gx+np.roll(gx,n//2))/2)[None])[0]),
            gradient_vertical_odd_norm=float(norm(((gw-np.roll(gw,n//2))/2)[None])[0]))
        np.savez_compressed(out/(name+"-complete-waist-adjoint.npz"),s=s,initial_state=initial,
            initial_state_cotangent=start,planar_scalar_gradient=gx,vertical_scalar_gradient=gw,
            terminal_shifted_three_trace_weights=weights,phase=phase,material_shift=eta)
    del history
    directions=[];actual=[];maker=FourMarks(initial,s,eta,ds)
    gx,gw,_=gradients["membrane"]
    choices=[("planar",16),("vertical",16),("combined",16),("combined-low",8)]
    for index,(kind,degree) in enumerate(choices):
        xi,w,variation,meta=normalized_direction(initial,s,gx,gw,eta,degree,kind,ds)
        name=str(index)+"-"+kind
        np.savez_compressed(out/(name+"-actual-waist-control.npz"),s=s,xi=xi,w=w,first_variation=variation,**meta)
        slopes={o:float(np.sum(g[2]*variation)) for o,g in gradients.items()}
        eps=1.e-5
        yp,mp=maker.make(variation,eps);ym,mm=maker.make(variation,-eps)
        fp,_,_=march(yp,steps,ds);fm,_,_=march(ym,steps,ds)
        difference=(end_traces(fp,eta,1024)-end_traces(fm,eta,1024))/(2*eps)
        independent={o:float(np.sum(weights_all[o]*difference)) for o in weights_all}
        meta.update(name=name,predicted=slopes,independent_actual_curves=independent,
                    differential_errors={o:abs(slopes[o]-independent[o]) for o in slopes},
                    finite_difference_amplitude=eps)
        directions.append(meta)
        (out/"differential-checks-so-far.json").write_text(json.dumps(dict(phase=phase,objectives=objectives,directions=directions),indent=2)+"\n")
        accepted=all(meta["differential_errors"][o] <= 2.e-4*max(1.e-6,abs(slopes[o]),abs(independent[o])) for o in slopes)
        meta["independent_differential_gate"]=accepted
        if not accepted:
            print("WAIST_ADJOINT_DIRECTION_NOT_ACCEPTED",json.dumps(meta),flush=True)
            continue
        for amplitude in cfg["new_control_amplitudes"]:
            y0,check=maker.make(variation,float(amplitude));end,_,snaps=march(y0,steps,ds,monitor=True)
            tag=name+"-eps"+str(amplitude).replace(".","p")
            np.savez_compressed(out/(tag+"-complete-real-negative-belt.npz"),
                s=s,v=np.array([a["v"] for a in snaps]),phase=phase,material_shift=eta,
                initial_state=y0,state=end,jets=np.asarray([a["jets"] for a in snaps]),
                actual_six=np.asarray([a["actual_six"] for a in snaps]),N=np.asarray([a["normal"] for a in snaps]),
                initial_xi=xi,initial_w=w)
            samples=[a["summary"] for a in snaps]
            real_work={o:float(np.sum(weights_all[o]*(end_traces(end,eta,1024)-end_traces(final,eta,1024)))) for o in weights_all}
            row=dict(control=name,curve=check,diagnostics=samples,actual_boundary_linear_work=real_work,
               maximum_sampled_gram=max(a["gram"] for a in samples),
               maximum_sampled_curvature=max(a["peak"] for a in samples),
               minimum_sampled_support=min(a["support"] for a in samples))
            actual.append(row)
            (out/"actual-new-waists-so-far.json").write_text(json.dumps(actual,indent=2)+"\n")
            print("ACTUAL_MATCHED_WAIST_CONTROL",json.dumps(dict(phase=phase,control=name,curve=check,
                max_gram=row["maximum_sampled_gram"],max_k=row["maximum_sampled_curvature"],
                support=row["minimum_sampled_support"],boundary_work=real_work)),flush=True)
    result=dict(phase=phase,material_shift=eta,n=n,steps=steps,
        saved_mother_state_difference=discrepancy,objectives=objectives,directions=directions,
        actual=actual,seconds=time.perf_counter()-started,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="New exact discrete-RK4 gradients and new physically normalized, four-chord-corrected waist inputs. The finite full-band samples are not continuous interval certificates. Boundary work is the saved cap objective derivative, not a rerun or a solution of the full cap.")
    (out/"complete-adjoint-and-new-hard-boundaries.json").write_text(json.dumps(result,indent=2)+"\n")
    print("WHOLE_WAIST_ADJOINT_COMPLETE",json.dumps(dict(phase=phase,source_sha256=result["source_sha256"],
        saved_mother_state_difference=discrepancy,objectives=objectives,directions=directions,
        seconds=result["seconds"],new_real_belts=len(actual))),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    p.add_argument("--case",required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.case,a.out)
