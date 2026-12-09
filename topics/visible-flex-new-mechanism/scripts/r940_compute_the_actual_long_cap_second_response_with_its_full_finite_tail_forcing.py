"""Second physical response of the actual long cap and its entire finite tail.

This uses the actual returned cap, repairs only its single j=2 equality,
and retains every physical finite layer and the positive Morse7 germ.
The forced j=4 boundary problem and the exact mean are computed together.
No finite-amplitude isometric family, continuous norm certificate, or
replacement for the infinite forced inverse is inferred from this run.
"""
import hashlib,importlib.util,json,math,sys,time,gc
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

def module(name,filename):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(filename))
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj);return obj
cap=module("actual_nonlinear_cap","r940_build_and_match_a_genuinely_longer_regular_cap_platform_and_price_its_interior_fields.py")
tail=module("actual_nonlinear_tail","r940_build_and_price_a_compact_physical_filter_for_a_genuinely_longer_cap_platform.py")
def emit(tag,x):print("ACTUAL_SECOND_RESPONSE_"+tag,json.dumps(x,allow_nan=False),flush=True)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ns(x):return x.tolist() if isinstance(x,np.ndarray) else x

def exponential_small_diagonal(O):
    # The only large entries are the upper triangular quadratic-forcing
    # blocks. Scaling by their norm would destroy the homogeneous blocks.
    # Every diagonal block has small eigenvalues on this physical mesh.
    value=np.eye(len(O));term=value.copy()
    for k in range(1,19):
        term=term@O/k;value+=term
    error=float(np.max(abs(term)/(1+abs(value))))
    assert error<2e-13,("Unresolved exponential series",error)
    return value,error

def homogeneous(r,w,Q,j):
    m=float(j*j)
    return np.array([[m/r,Q/w],[-m*(m-1)*w/(Q*r*r),-m/r]])

def second_coefficients(r,w,wr,Q):
    # Coefficients of f^2, f*b, b^2, with g=Q*b and f'=4f/r+g/w.
    m=4.;E=1+w*w;alpha=m/r;beta=Q/w
    fr2=np.array([alpha*alpha,2*alpha*beta,beta*beta])
    Qc=np.array([m*w*wr/E*alpha,
        -wr*Q/(w*w)*(-m+r*alpha/E)+m*w*wr/E*beta,
        -wr*Q/(w*w)*r*beta/E])
    Qs=-m*np.array([(alpha-1/r)**2,2*(alpha-1/r)*beta,beta*beta])
    Qs[0]+=m*w*wr/(E*r)
    source4=E/(2*r)*(Qc-Qs)
    aa=-r*Q/3
    Pprime=np.array([1/r**2-2*alpha/r,
        -9*aa*w*alpha/(8*r)-2*beta/r,
        -9*aa*w*beta/(8*r)+9*aa*aa/(16*r*r)])
    mean=(Pprime+(5*w*w/16+1/4)*fr2)/w
    radial4=-(3*w*w/16+1/4)*fr2
    return source4,mean,radial4

def augmented(r,w,wr,Q):
    A=np.zeros((7,7));M2=homogeneous(r,w,Q,2)
    A[:2,:2]=homogeneous(r,w,Q,4)
    a,b,c=M2[0,0],M2[0,1],M2[1,0]
    A[4:,4:]=np.array([[2*a,2*b,0],[c,0,b],[0,2*c,-2*a]])
    source,mean,radial=second_coefficients(r,w,wr,Q)
    A[1,4:]=source/Q
    A[2,0]=16*w/r;A[2,1]=Q;A[2,4:]=radial
    A[3,4:]=mean
    return A

def panel_matrices(panel):
    dr,x,y,left,right=panel
    Q=math.sqrt(left[1]*right[1])
    X=dr*homogeneous(x[0],x[1],Q,2);Y=dr*homogeneous(y[0],y[1],Q,2)
    O=(X+Y)/2-math.sqrt(3)*(X@Y-Y@X)/12
    T,e=exponential_small_diagonal(O)
    T[:,1]*=left[1]/Q;T[1,:]*=Q/right[1]
    return T

def forcing_panel(panel,f,b):
    dr,x,y,left,right=panel;Q=math.sqrt(left[1]*right[1])
    X=dr*augmented(*x,Q);Y=dr*augmented(*y,Q)
    O=(X+Y)/2-math.sqrt(3)*(X@Y-Y@X)/12
    E,error=exponential_small_diagonal(O)
    t=np.array([f*f,f*b*left[1]/Q,(b*left[1]/Q)**2])
    U=E[:4,4:]@t
    T=E[:2,:2].copy();T[:,1]*=left[1]/Q;T[1,:]*=Q/right[1]
    U[1]*=Q/right[1]
    B=E[2,:2].copy();B[1]*=left[1]/Q
    return T,U,B,error

def cap_panels(s,a,count,contrast):
    def value(r):
        n,d=s.nu(float(r),a);den=math.sqrt(1-n*n)
        return float(r),n/den,d/den**3
    points=np.unique(np.r_[np.linspace(s.start,s.cut,count+1),
        .02,.03,.04,s.l,s.u,[x for x in s.base.breakpoints if s.start<x<s.cut]])
    result=[]
    def split(l,r,depth):
        mid=(l+r)/2;L=value(l);R=value(r);M=value(mid)
        if math.log(max(L[1],M[1],R[1])/min(L[1],M[1],R[1]))>contrast:
            assert depth<50;split(l,mid,depth+1);split(mid,r,depth+1);return
        shift=(r-l)/(2*math.sqrt(3))
        result.append((r-l,value(mid-shift),value(mid+shift),L,R))
    for l,r in zip(points[:-1],points[1:]):split(float(l),float(r),0)
    return result

def tail_panels(world,count):
    prepared=world.prepare(count);result=[]
    for leg,data in prepared:
        for dt,x,y,left,right in data:
            result.append((dt*leg["length"],x,y,left,right))
    return result

def matrix_solution(T,force,r0,last_robin):
    N=len(T);size=2*(N+1);rows=[];cols=[];vals=[];rhs=np.zeros(size)
    # In the exact polar paraboloid the forced fourth harmonic is C*r^4.
    rows.extend([0,0]);cols.extend([0,1]);vals.extend([12/r0,1.])
    for k in range(N):
        for j in range(2):
            row=1+2*k+j
            rows.extend([row,row,row]);cols.extend([2*k,2*k+1,2*k+2+j])
            vals.extend([-T[k,j,0],-T[k,j,1],1.])
            rhs[row]=force[k,j]
    rows.extend([size-1,size-1]);cols.extend([size-2,size-1]);vals.extend([-last_robin,1.])
    A=coo_matrix((vals,(rows,cols)),shape=(size,size)).tocsc()
    factor=splu(A,permc_spec="NATURAL")
    value=factor.solve(rhs)
    assert np.all(np.isfinite(value))
    resid=A@value-rhs
    for iteration in range(2):
        correction=factor.solve(-resid);value+=correction;resid=A@value-rhs
    relative=float(np.max(abs(resid)/(1+abs(rhs)+np.asarray(abs(A)@abs(value)))))
    return value.reshape(N+1,2),dict(dimension=size,nonzeros=int(A.nnz),
        scaled_linear_residual=relative,absolute_linear_residual=float(np.max(abs(resid))))

def physical_prices(r,w,wr,kernel,quartic,B,v0,qvalues,coarse_stride):
    f=kernel[:,0];b=kernel[:,1];fp=4*f/r+b;A=-r*w*b/3;Ap=w*fp
    v=quartic[:,0];vp=16*v/r+quartic[:,1]
    P=-9*A*A/(16*r)-f*f/r
    Pp=-9*A*Ap/(8*r)-2*f*fp/r+9*A*A/(16*r*r)+f*f/(r*r)
    Bp=w*vp-3*Ap*Ap/16-fp*fp/4
    C=(-P-B)/4;Cp=(-Pp-Bp)/4
    v0p=(Pp+5*Ap*Ap/16+fp*fp/4)/w
    # This compares the actually integrated radial field with the independent
    # algebraic cross equation, rather than assigning its derivative by fiat.
    cross=r*Cp-4*B-C+4*w*v-.75*A*Ap-f*fp
    scaled_cross=abs(cross)/(r*np.sqrt(1+w*w))
    picks=np.unique(np.r_[np.arange(0,len(r),coarse_stride),len(r)-1,
        np.argmax(abs(v)),np.argmax(abs(B)),np.argmax(abs(v0)),np.argmax(scaled_cross)])
    rr=r[picks];ww=w[picks];out=[]
    angles=np.arange(64)*2*math.pi/64
    sample_fields=np.sqrt(f*f+A*A);index=int(np.argmax(sample_fields))
    secondmax=0.;secondwhere=None
    for theta in angles:
        t=math.cos(4*theta);st=math.sin(4*theta)
        Y=(P+B*t)**2+(C*st)**2+(v0+v*t)**2
        k=int(np.argmax(Y))
        if Y[k]>secondmax:secondmax=float(Y[k]);secondwhere=dict(radius=float(r[k]),angle=float(theta))
    for q in qvalues:
        largest=0.;minimum=1.;where=None
        for theta in angles:
            c=math.cos(2*theta);sn=math.sin(2*theta);c4=math.cos(4*theta);s4=math.sin(4*theta)
            Vr=np.stack([Ap[picks]*c,-Ap[picks]*sn/2,fp[picks]*c],axis=1)
            Vt=np.stack([-1.5*A[picks]*sn,np.zeros(len(picks)),-2*f[picks]*sn],axis=1)
            Wr=np.stack([Pp[picks]+Bp[picks]*c4,Cp[picks]*s4,v0p[picks]+vp[picks]*c4],axis=1)
            Wt=np.stack([-(4*B[picks]+C[picks])*s4,P[picks]+(B[picks]+4*C[picks])*c4,-4*v[picks]*s4],axis=1)
            Fr=np.stack([np.ones(len(picks)),np.zeros(len(picks)),-ww],axis=1)+q*Vr+q*q*Wr
            Ft=np.stack([np.zeros(len(picks)),rr,np.zeros(len(picks))],axis=1)+q*Vt+q*q*Wt
            e=np.sum(Fr*Fr,axis=1)/(1+ww*ww);g=np.sum(Ft*Ft,axis=1)/(rr*rr)
            h=np.sum(Fr*Ft,axis=1)/(rr*np.sqrt(1+ww*ww))
            disc=np.sqrt((e-g)**2+4*h*h);lo=(e+g-disc)/2;hi=(e+g+disc)/2
            errors=np.maximum(abs(lo-1),abs(hi-1));k=int(np.argmax(errors))
            if errors[k]>largest:largest=float(errors[k]);where=dict(radius=float(rr[k]),angle=float(theta))
            minimum=min(minimum,float(lo.min()))
        out.append(dict(cut_height_parameter=q,relative_gram_error_sample=largest,
            minimum_gram_eigenvalue_sample=minimum,maximum_location=where,
            raw_material_phase_difference_at_a_sampled_point=2*abs(q)*float(sample_fields[index])))
    return dict(first_field_maximum=float(sample_fields[index]),first_field_maximum_radius=float(r[index]),
        second_field_maximum_sample=math.sqrt(secondmax),second_field_maximum_location=secondwhere,
        mean_height_maximum=float(np.max(abs(v0))),fourth_height_maximum=float(np.max(abs(v))),
        second_cross_equation_scaled_maximum=float(scaled_cross.max()),
        cross_maximum_radius=float(r[np.argmax(scaled_cross)]),finite_polynomial_checks=out)

def one_mesh(s,a,world,cap_count,tail_count,cfg,out):
    began=time.perf_counter();left=cap_panels(s,a,cap_count,cfg["maximum_log_contrast"])
    split=len(left);right=tail_panels(world,tail_count);panels=left+right;del left,right
    N=len(panels);T2=np.empty((N,2,2))
    for k,p in enumerate(panels):T2[k]=panel_matrices(p)
    r=np.array([p[3][0] for p in panels]+[panels[-1][4][0]])
    w=np.array([p[3][1] for p in panels]+[panels[-1][4][1]])
    wr=np.array([p[3][2] for p in panels]+[panels[-1][4][2]])
    kernel=np.zeros((N+1,2));kernel[0]=[1.,-2/s.start]
    for k in range(split):kernel[k+1]=T2[k]@kernel[k]
    cap_cut=kernel[split].copy();kernel[:split+1]/=cap_cut[0]
    # Normalize the true-end solution at every step; only the log scale spans
    # the hundreds of decimal orders of this actual finite installation.
    j=2;Lam=12.;cone=float(cfg["morse_cone_center"])
    terminal=Lam*float(world.cell.A)*cone/r[-1]
    state=np.array([1.,terminal]);scale=0.;saved=[];scales=[]
    for k in range(N-1,split-1,-1):
        saved.append(state.copy());scales.append(scale)
        state=np.linalg.solve(T2[k],state)
        norm=np.linalg.norm(state);assert norm>0 and np.isfinite(norm)
        state/=norm;scale+=math.log(norm)
    saved.append(state.copy());scales.append(scale)
    saved=np.array(saved[::-1]);scales=np.array(scales[::-1])
    logcut=scales[0]+math.log(abs(saved[0,0]));sign=math.copysign(1,saved[0,0])
    tail_kernel=saved*(sign*np.exp(np.maximum(scales-logcut,-745)))[:,None]
    tail_kernel[scales-logcut<-745]=0.
    mismatch=float(kernel[split,1]-tail_kernel[0,1]);kernel[split:]=tail_kernel
    emit("LINEAR_MESH",dict(cap_panels=cap_count,tail_panels=tail_count,
        actual_panels=N,cap_panels_after_contrast_split=split,
        cap_cut_p_over_f=float(4+s.cut*cap_cut[1]/cap_cut[0]),
        tail_cut_p_over_f=float(4+s.cut*kernel[split,1]),
        cut_derivative_mismatch=mismatch,
        log10_cut_height_over_morse_height=logcut/math.log(10),
        numerical_terminal_underflows=int(np.count_nonzero(kernel[split:,0]==0))))
    T=np.empty_like(T2);force=np.empty((N,4));Bc=np.empty((N,2));maxerr=0.
    for k,p in enumerate(panels):
        T[k],force[k],Bc[k],err=forcing_panel(p,*kernel[k]);maxerr=max(maxerr,err)
    del T2;gc.collect()
    robin=240*float(world.cell.A)*cone/r[-1]
    quartic,linear=matrix_solution(T,force[:,:2],s.start,robin)
    v0=np.zeros(N+1);B=np.zeros(N+1);B[-1]=-r[-1]*w[-1]*quartic[-1,1]/15
    for k in range(N-1,-1,-1):
        v0[k]=v0[k+1]-force[k,3]
        B[k]=B[k+1]-float(Bc[k]@quartic[k])-force[k,2]
    prices=physical_prices(r,w,wr,kernel,quartic,B,v0,cfg["actual_polynomial_parameters"],cfg["pricing_stride"])
    # The same augmented construction can be checked on a known exact pole.
    pole_indices=np.flatnonzero(r<min(s.base.left,.03)-1e-12)
    C=kernel[0,0]/s.start**2
    v0_diff=v0[pole_indices]-v0[0]+C*C*(r[pole_indices]**2-s.start**2)/s.eps
    v4_ratio=quartic[pole_indices,0]/r[pole_indices]**4
    pole=dict(mean_analytic_difference_max=float(np.max(abs(v0_diff))),
        fourth_regular_ratio_spread=float(np.max(v4_ratio)-np.min(v4_ratio)),
        physical_kernel_polar_coefficient=float(C))
    summary=dict(cap_panels=cap_count,tail_panels=tail_count,actual_panels=N,
        cut_derivative_mismatch=mismatch,linear_system=linear,
        local_series_last_term_relative=maxerr,exact_polar_comparison=pole,
        physical_prices=prices,wall_seconds=time.perf_counter()-began,
        infinite_forced_tail_enclosed=False,finite_nonlinear_family=False,
        scope="All actual finite slopes and their quadratic forcing; numerical natural homogeneous end for mode four. The forced infinite continuation beyond Morse7 is not certified by this calculation.")
    path=out/("actual-second-response-"+str(cap_count)+"-"+str(tail_count)+".npz")
    np.savez_compressed(path,r=r,w=w,wr=wr,kernel=kernel,fourth=quartic,
        mean_height=v0,mean_radial=-9*(-r*w*kernel[:,1]/3)**2/(16*r)-kernel[:,0]**2/r,
        fourth_radial=B,profile_coefficients=a)
    summary.update(array_sha256=digest(path),array_bytes=path.stat().st_size)
    common=np.linspace(s.start,s.cut,4097)
    summary["comparison_samples"]={name:np.interp(common,r[:split+1],value[:split+1]).tolist()
        for name,value in [("mean_height",v0),("fourth_height",quartic[:,0]),("fourth_radial",B)]}
    emit("MESH_RESULT",{k:v for k,v in summary.items() if k!="comparison_samples"})
    return summary

def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    began=time.perf_counter();ccfg=json.loads((path.parent/cfg["actual_cap_config"]).read_bytes())
    ccfg["actual_wide_tail_cut_lines"]=cfg["true_tail_cut_centers"]
    s,definition=cap.configure(ccfg,path.parent);a=np.array(cfg["actual_cap_coefficients"])
    bm=cap.BalancedMatch(s);corrections=[]
    for k in range(4):
        residual,J=bm.true(a,1536)
        if abs(residual[0])<cfg["single_true_kernel_tolerance"]:break
        delta=-residual[0]*J[0]/float(J[0]@J[0]);b=a+delta
        geo=cap.local.physical(s,b,ccfg);assert geo["feasible"]
        after,_=bm.true(b,1536);assert abs(after[0])<abs(residual[0])
        corrections.append(dict(before=residual.tolist(),after=after.tolist(),delta=delta.tolist()));a=b
    geo=cap.local.physical(s,a,ccfg);assert geo["feasible"]
    residual,_=bm.true(a,2048);assert abs(residual[0])<2e-10
    emit("ACTUAL_INPUT",dict(parent_run=cfg["actual_cap_parent_run"],coefficients=a.tolist(),
        geometry=geo,both_phase_residuals=residual.tolist(),single_kernel_corrections=corrections,
        actual_positive_cut=s.cut,definition=definition))
    # Independent polar formula: Q4 vanishes and the mean derivative is exact.
    eps=1e-5;r=.02;C=.7;w=eps*r;Q=w;f=C*r*r;b=-2*C*r
    source,mean,_=second_coefficients(r,w,eps,Q)
    t=np.array([f*f,f*b,b*b])
    roundoff=128*np.finfo(float).eps*float(abs(source)@abs(t))
    emit("POLAR_QUADRATIC_IDENTITY",dict(source4=float(source@t),roundoff_budget=roundoff,mean=float(mean@t)))
    assert abs(float(source@t))<=roundoff
    assert abs(float(mean@t)+2*C*C*r/eps)<1e-9
    tcfg=json.loads((path.parent/cfg["actual_tail_config"]).read_bytes())
    tcfg["maximum_adjacent_log_contrast"]=cfg["maximum_log_contrast"]
    world=tail.Installation(tcfg)
    rows=[];comparison=None
    for nc,nt in cfg["meshes"]:
        row=one_mesh(s,a,world,nc,nt,cfg,out);rows.append(row)
        (out/"actual-second-response-partial.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
        if len(rows)>1:
            p=rows[-2]["comparison_samples"];q=row["comparison_samples"]
            comparison={name:dict(maximum_absolute_difference=float(np.max(abs(np.array(q[name])-np.array(p[name])))),
                difference_relative_to_maximum=float(np.max(abs(np.array(q[name])-np.array(p[name])))/(1+np.max(abs(np.array(q[name])))))) for name in q}
            emit("INDEPENDENT_MESH_COMPARISON",comparison)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),definition=definition,
        actual_coefficients=a.tolist(),single_kernel_corrections=corrections,rows=rows,
        mesh_comparison=comparison,wall_seconds=time.perf_counter()-began)
    target=out/"actual-complete-finite-tail-second-response.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    emit("SUMMARY",dict(report_sha256=digest(target),config_sha256=report["config_sha256"],
        wall_seconds=report["wall_seconds"],meshes=len(rows),finite_nonlinear_family=False))
if __name__=="__main__":main()
