"""Fit an anchored positive material re-registration from the complete harmonic chart of the actual physical field."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_rebuild_every_intervening_time_and_an_independent_spatial_grid_on_the_true_inverse_shear_torus_world as fine
import r940_continue_the_selected_inverse_shear_torus_on_all_intervening_times_with_the_exact_old_metric_and_actual_harmonic_landmark_forces as physical

s=fine.s;one=physical.one;OUT="anchored-harmonic-transport-on-the-entire-registered-selected-expanded-torus";NT=13;NX=15;NY=9
def text(name):return json.loads(one(name+".json").read_text())
def tr(a):return np.swapaxes(a,-1,-2)
class HarmonicChart:
    def __init__(self,grid,T):
        G=T@tr(T);C=np.sqrt(np.linalg.det(G))[:,None,None]*np.linalg.inv(G)
        Cf=C[grid.face].mean(axis=1);B=grid.grad
        A=sparse.coo_matrix(((grid.a*B@Cf@tr(B)).ravel(),(grid.ii,grid.jj)),shape=(len(T),len(T))).tocsc()
        rhs=np.zeros((len(T),2));np.add.at(rhs,grid.face,-grid.a*B@Cf)
        lift=np.zeros_like(rhs);lift[1:]=splu(A[1:,1:]).solve(rhs[1:])
        self.res=float(abs(A@lift-rhs).max())
        x,y=[np.unique(grid.z[:,k]) for k in (0,1)];self.n,self.m=len(x),len(y);self.shift=np.array([x[0],y[0]])
        ii=np.searchsorted(x,grid.z[:,0]);jj=np.searchsorted(y,grid.z[:,1]);arr=np.zeros((self.n,self.m,2));arr[ii,jj]=lift
        self.co=np.fft.fft2(arr,axes=(0,1))/(self.n*self.m)
        self.kx=np.fft.fftfreq(self.n)*self.n;self.ky=np.fft.fftfreq(self.m)*self.m
        ell=tr(B)@lift[grid.face]+np.eye(2);self.H=grid.a*(tr(ell)@Cf@ell).sum(axis=0)
    def at(self,z,derivatives=True):
        pieces=[]
        for start in range(0,len(z),256):
            a=z[start:start+256];q=a-self.shift
            x=np.exp(2j*np.pi*q[:,0,None]*self.kx);y=np.exp(2j*np.pi*q[:,1,None]*self.ky)
            def ev(b,c):return np.einsum("pi,ijc,pj->pc",b,self.co,c,optimize=True).real
            v=a+ev(x,y)
            if derivatives:
                J=np.stack([ev(x*(2j*np.pi*self.kx),y),ev(x,y*(2j*np.pi*self.ky))],axis=1)+np.eye(2)
                pieces.append((v,J))
            else:pieces.append(v)
        if not derivatives:return np.concatenate(pieces)
        return np.concatenate([p[0] for p in pieces]),np.concatenate([p[1] for p in pieces])
def transport(target,current,z,marks):
    a,b=target.at(marks,False);u,v=current.at(marks,False)
    delta=(v-u)-(b-a);beta=u-a
    ks=[np.array([i,j]) for i in range(3) for j in range(-2,3) if (i>0 or j>0) and np.gcd(i,abs(j))==1]
    def margin(h):
        eta=float((h@(b-a))%1);zeta=eta+float(h@delta)
        if min(eta,zeta)<.01 or max(eta,zeta)>.99:return -1
        return min(np.sin(np.pi*eta),np.sin(np.pi*zeta))/np.linalg.norm(h)
    k=max(ks,key=margin)
    if margin(k)<=0:raise ArithmeticError("no retained primitive direction separates both pairs in the same lift")
    eta=float((k@(b-a))%1);gap=float(k@delta);zeta=eta+gap
    # cot(pi psi)=cot(pi theta)+c is an orientation-preserving circle
    # automorphism. The quotient below also has a regular limit at gap=0.
    ratio=-np.pi*np.sinc(gap)/(np.sin(np.pi*zeta)*np.sin(np.pi*eta))
    c=gap*ratio
    xi=target.at(z,False);arg=np.pi*((xi-a)@k);ss=np.sin(arg);cs=np.cos(arg)
    if abs(gap)>1e-9:
        chi=np.arctan2(-c*ss**2,1+c*ss*cs)/(np.pi*gap)
    else:
        den=1+c*ss*cs
        h=-c*ss**2/den
        quot=np.ones(len(h));use=abs(h)>1e-10;quot[use]=np.arctan(h[use])/h[use]
        chi=-(ratio/np.pi)*ss**2/den*quot
    dest=xi+beta+chi[:,None]*delta
    y=z.copy();lowest=np.inf;damped=0
    for count in range(22):
        f,J=current.at(y);e=f-dest
        error=np.linalg.norm(e,axis=1)
        if error.max()<2e-10:break
        det=np.linalg.det(J);lowest=min(lowest,float(det.min()))
        safe=det>.02;step=np.zeros_like(y)
        if safe.any():step[safe]=np.linalg.solve(tr(J[safe]),e[safe,:,None])[:,:,0]
        if (~safe).any():
            B=J[~safe];sq=B@tr(B)
            step[~safe]=np.linalg.solve(sq+2e-5*np.eye(2),(B@e[~safe,:,None]))[:,:,0]
            damped+=int((~safe).sum())
        fac=np.minimum(1,.07/np.maximum(np.linalg.norm(step,axis=1),1e-15));todo=np.flatnonzero(error>2e-10)
        for _ in range(7):
            if not len(todo):break
            moved=y[todo]-fac[todo,None]*step[todo]
            keep=np.linalg.norm(current.at(moved,False)-dest[todo],axis=1)<error[todo]
            y[todo[keep]]=moved[keep];todo=todo[~keep];fac[todo]*=.5
    residual=np.linalg.norm(current.at(y,False)-dest,axis=1);error=float(residual.max())
    if not np.all(np.isfinite(y)):raise ArithmeticError("nonfinite harmonic transport proposal")
    return y,dict(marked_displacement=delta.tolist(),harmonic_translation=beta.tolist(),cardinal_frequency=k.tolist(),
                analytic_harmonic_adjustment_Jacobian_lower=float(1/(np.hypot(1,c/2)+abs(c)/2)**2),
                inverse_residual=error,inverse_rms=float(np.sqrt(np.mean(residual**2))),nodes_above_one_millionth=int(np.sum(residual>1e-6)),
                lowest_sampled_inverse_jacobian=None if not np.isfinite(lowest) else lowest,damped_solver_sites=damped,peak_material_shift=float(np.linalg.norm(y-z,axis=1).max()),iterations=count+1)
def anchored_basis(marks):
    scope=dict(s.__dict__,NX=NX,NY=NY,NT=NT)
    exec(getsource(s.TwoAnchors),scope)
    return scope['TwoAnchors'](marks)
def prepare(z,T,H,t,marks):
    raw=fine.raw
    original=raw.surface.family.chart.grid(49,31,(.2717,.8179))
    lookup={tuple(x):i for i,x in enumerate(z)};ids=[lookup[tuple(x)] for x in original]
    registry=fine.marked.PeriodicMarkedGrid(original,marks);basis=anchored_basis(marks)
    HH=H[ids,0];target=HarmonicChart(registry,np.concatenate([np.linalg.cholesky(HH),np.zeros((len(ids),2,1))],axis=2))
    # The material controls use the same exact rational two-point kernel for both factors.
    F=basis.basis(original)[0];coeff=[];record=[]
    for k in range(NT):
        h=k/(NT-1);id=int(np.argmin(abs(t-h)))
        if abs(t[id]-h)>1e-14:raise ValueError("missing a genuine material time knot")
        chart=HarmonicChart(registry,T[id,ids]);y,data=transport(target,chart,original,marks);delta=y-original
        c=np.zeros((len(basis.free),2));res=[]
        for axis in (0,1):
            design=F if axis==0 else basis.basis(np.c_[(original[:,0]+F@c[:,0])%1,original[:,1]])[0]
            bb=design.T@design
            ridge=3e-6*np.trace(bb)/len(bb)
            c[:,axis]=np.linalg.solve(bb+ridge*np.eye(len(bb)),design.T@delta[:,axis])
            res.append(float(np.sqrt(np.mean((design@c[:,axis]-delta[:,axis])**2))))
        coeff.append(c);J=basis.map(original,c)[1]
        data.update(phase=h,chart_Poisson_residual=chart.res,fit_component_rms=res,
                    fitted_Jacobian_sample_minimum=float(np.linalg.det(J).min()),period_energy=chart.H.tolist())
        record.append(data)
    return basis,np.asarray(coeff),record
class Chosen:
    def __init__(self,z):
        j=np.load(one(physical.join.OUT+".npz"));c=np.load(one(physical.pre.OUT+".npz"))
        self.base=fine.SelectedWorld(j["physical_layers"],j["material_shear_coefficients"],z[:2],c["physical_material_coefficients"])
        x=text(physical.OUT)
        if not x["complete"] or x["physical_parent"]!=48234142864:raise ArithmeticError("complete expanded physical successor not found")
        self.updated=x["best"] is not None
        self.co=np.load(one(physical.OUT+".npz"))["physical_material_coefficients"] if self.updated else None
    def at(self,t,z):
        w=self.base(t,z)
        if self.co is None:return w
        a=fine.levels(t,self.co);bb=s.tensor.fit.spline_all(z,15,9)[:6]
        return w@(np.eye(3)+a[135:])+fine.additive(bb,a[:135])
def common_density(z,h,logs):
    import clarabel
    mat=[sparse.csr_matrix(b) for b in s.tensor.fit.spline_all(z,NX,NY)[:6]]
    b=mat[0];n=b.shape[1];nz=b.shape[0]
    I=np.linalg.inv(h[:,0]);drift=np.zeros((nz,2))
    for a in range(2):
        d=h[:,a+1]
        drift+=.5*np.einsum("pij,pji->p",I,d)[:,None]*I[:,a]-(I@d@I)[:,a]
    LB=mat[3].multiply(I[:,0,0,None])+mat[4].multiply(2*I[:,0,1,None])+mat[5].multiply(I[:,1,1,None])
    LB+=mat[1].multiply(drift[:,0,None])+mat[2].multiply(drift[:,1,None])
    K,_=fine.raw.surface.intrinsic_curvature(h)
    lim=max(1/.955**2,float(abs(K).max())+2e-10)
    lower=logs.min(axis=(0,2));upper=logs.max(axis=(0,2));mean=logs.mean(axis=(0,2))
    def row(B,epigraph):
        return sparse.hstack((B,np.full((B.shape[0],1),epigraph)),format="csc")
    R=sparse.vstack((row(b,-1),row(-b,-1),row(-.5*LB-lim*b,0),row(.5*LB-lim*b,0),
                     row(sparse.eye(n),0),row(-sparse.eye(n),0)),format="csc")
    rhs=np.r_[lower,-upper,lim-K,lim+K,np.zeros(2*n)+.20]
    P=sparse.block_diag(((.7/nz)*(b.T@b)+.0001*sparse.eye(n),sparse.csr_matrix((1,1))),format="csc")
    q=np.r_[-.7*(b.T@mean)/nz,1.]
    st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=90
    sol=clarabel.DefaultSolver(sparse.triu(P,format="csc"),q,R,rhs,[clarabel.NonnegativeConeT(len(rhs))],st).solve()
    c=np.asarray(sol.x)[:-1];err=float(np.max(R@np.asarray(sol.x)-rhs))
    # Zero coefficients always preserve the data. Reject a numerically infeasible candidate.
    if not np.all(np.isfinite(c)) or err>1e-6:c=np.zeros(n)
    sj=np.column_stack([a@c for a in mat]);e=np.zeros_like(sj);e[:,0]=np.exp(sj[:,0]);e[:,1:3]=e[:,:1]*sj[:,1:3]
    for a,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        e[:,a]=e[:,0]*(sj[:,a]+sj[:,i]*sj[:,j])
    new=np.stack([fine.raw.surface.real.mul(e,h[:,:,i,j]) for i,j in ((0,0),(0,1),(1,0),(1,1))],axis=-1).reshape(h.shape)
    nk,_=fine.raw.surface.intrinsic_curvature(new)
    if np.max(abs(nk-np.exp(-sj[:,0])*(K-.5*(LB@c))))>3e-7:raise ArithmeticError("conformal curvature identity on the returned metric jets")
    lr=logs-sj[None,:,0,None]
    return new,c,sj[:,0],dict(peak=float(abs(lr).max()),rms=float(np.sqrt(np.mean(lr**2))),status=str(sol.status),
          primal_residual_on_original_rows=err,parent_abs_K=float(abs(K).max()),new_abs_K=float(abs(nk).max()),
          curvature_reference_bound=lim,all_materials=nz,curvature_scope="actual evaluation at the held material table")
def main():
    d=np.load(one(fine.OUT+".npz"));z=d["material"];t=d["phase_numerator_384"]/384;current=Chosen(z)
    if current.updated:
        actual=np.load(one(physical.OUT+".npz"));w=actual['final_six'];h=actual['final_common_two']
    else:
        w=d["registered_six"];h=physical.full_target(z)
    if w.shape!=(241,2125,6,3):raise ValueError("incorrect tangent registry")
    marks=z[:2];basis,co,records=prepare(z,w[:,:,1:3],h,t,marks)
    # Price all amplitudes against one consistent first Lie approximation; two best
    # over the thirteen real time knots receive a fresh nonlinear world evaluation.
    natural=s.tensor.JetTensor(w,h[:,0],z,t);allfields=basis.basis(z);knots=s.tensor.times(t,NT)
    tube=natural.logs
    parh,parc,pars,pard=common_density(z,h,tube)
    weight=np.ones(tube.shape[:2])/tube.shape[0]/tube.shape[1]
    def proxy(alpha):
        cs=alpha*np.einsum("tk,kfc->tfc",knots,co,optimize=True)
        dv=np.stack([np.einsum("pf,tfc->tpc",a,cs,optimize=True) for a in allfields[:3]],axis=2)
        dT=s.tangent(w,dv[:,:,0],dv[:,:,1:3]);T=natural.L@w[:,:,1:3];v=natural.L@dT
        G=(T+v)@tr(T+v);rr=np.log(np.linalg.eigvalsh(G))
        return float(abs(rr).max()),float(np.sqrt(np.mean(rr*rr))),float(np.linalg.norm(dv[:,:,0],axis=-1).max())
    scales=[]
    for alpha in (1.,.75,.5,.375,.25,.125,.0625,.03125):
        low=basis.positive(alpha*co)
        if min(low)<=Q(2,5):continue
        mx,rm,shift=proxy(alpha);scales.append((mx+.7*rm,alpha,mx,rm,shift,list(map(str,low))))
    scales.sort()
    basepeak=float(abs(tube).max());baserms=float(np.sqrt(np.mean(tube*tube)))
    tests=[];chosen=None
    order=np.unique(np.array([np.argmin(abs(t-i/12)) for i in range(13)],int));full_ids=np.arange(len(z))
    ids=np.unique(np.r_[np.arange(0,len(z),3),0,1,538,1724,1829])
    def actual_slice(k,idx,c):
        phase=Q(int(d["phase_numerator_384"][k]),384);cnow=fine.levels(phase,c)
        zz,J,D=basis.map(z[idx],cnow);zz[:2]=marks
        y=s.pullback(current.at(phase,zz),J,D)
        rr=physical.join.logs(physical.join.gram(y[None]),h[idx,0])[0]
        return y,rr
    for _,alpha,*_ in scales[:2]:
        rr=[]
        for k in order:rr.append(actual_slice(k,ids,alpha*co)[1])
        rr=np.array(rr);origin=natural.logs[order][:,ids]
        def scored(a):
            q=a-pars[None,ids,None]
            point=.5*np.max(a.max(axis=(0,2))-a.min(axis=(0,2)))
            return float(.65*abs(q).max()+.35*point+.7*np.sqrt(np.mean(q**2)))
        old=scored(origin);score=scored(rr)
        tests.append(dict(alpha=alpha,new_proxy_holdout=score,parent_on_same_rows=old))
        if score<old and (chosen is None or score<chosen[0]):chosen=(score,alpha)
    out=dict(expanded_source=physical.OUT,source_selected_new_world=current.updated,source_full_peak=basepeak,
        source_equal_grid_rms=baserms,free_smooth_density_on_unmoved_parent=pard,knot_chart_records=records,positive_proposals=scales,actual_knot_trials=tests,accepted=False)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
    target_only=pard["peak"]<basepeak and pard["peak"]+.7*pard["rms"]<basepeak+.7*baserms
    def save_parent():
        np.savez_compressed(OUT+".npz",material=z,phases=t,final_six=w,final_common_two=parh,
            coefficients=np.zeros_like(co),log_density_coefficients=parc)
    if chosen is None:
        if target_only:save_parent()
        out.update(accepted=bool(target_only),accepted_mode="target_only" if target_only else "no_change")
        Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
        print("HARMONIC MATERIAL INPUT",json.dumps(dict(scales=scales,actual=tests,parent=pard,mode=out["accepted_mode"])),flush=True);return
    c=chosen[1]*co;world=[];alllog=[];peak=0.;ss=0.;maxf=0.;maxr=0.;markerr=0.
    for k in range(len(t)):
        y,rr=actual_slice(k,full_ids,c);world.append(y);alllog.append(rr);ss+=np.sum(rr**2);peak=max(peak,float(abs(rr).max()))
        markerr=max(markerr,float(abs(y[:2,0]-w[k,:2,0]).max()))
        geo=fine.raw.metrics(y,h[:,0]);maxf=max(maxf,geo["focal"]);maxr=max(maxr,geo["rolling"])
        if k%32==0:print("GENUINE HARMONIC MATERIAL TRIAL",k,peak,maxf,maxr,flush=True)
    if markerr>1e-7:raise ArithmeticError(("genuine material anchor positions",markerr))
    rm=float(np.sqrt(ss/(len(t)*len(z)*2)));hfinal,dc,_,fd=common_density(z,h,np.asarray(alllog))
    compare=pard if target_only else dict(peak=basepeak,rms=baserms)
    good=fd["peak"]+.7*fd["rms"]<compare["peak"]+.7*compare["rms"] and fd["peak"]<compare["peak"]
    mode="registration_and_free_density" if good else ("target_only" if target_only else "no_change")
    out.update(accepted=bool(good or target_only),accepted_mode=mode,registered_free_smooth_density=fd,
        selected_scale=chosen[1],actual_full_peak=peak,actual_equal_grid_rms=rm,
        same_mark_position_error=markerr,global_shear_derivative_lower=list(map(str,basis.positive(c))),
        sampled_focal=maxf,sampled_rolling=maxr,geometry_images_identical=True,material_chart_degree=[NX,NY],time_knots=NT)
    if good:
        np.savez_compressed(OUT+".npz",material=z,phases=t,final_six=np.array(world),final_common_two=hfinal,coefficients=c,log_density_coefficients=dc)
    elif target_only:save_parent()
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
    print("HARMONIC MATERIAL INPUT",json.dumps({k:v for k,v in out.items() if k!="knot_chart_records"}),flush=True)
if __name__=="__main__":main()
