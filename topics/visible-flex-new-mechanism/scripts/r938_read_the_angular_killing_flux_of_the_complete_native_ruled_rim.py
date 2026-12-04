"""Read the hard-rim angular Killing flux on one restored native ruler without developing any surface."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from r938_continue_the_complete_native_shoulder_spectrum_and_evaluate_all_mixed_ruling_jets_at_original_labels import NativeRuling
from r938_develop_the_physical_short_negative_taper_and_continue_its_actual_normal_rulings_across_a_flat_metric import Jet

TAU=2*np.pi
def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)
def plain(a):
    if isinstance(a,np.ndarray):return a.tolist()
    if isinstance(a,np.generic):return a.item()
    if isinstance(a,dict):return {k:plain(v) for k,v in a.items()}
    if isinstance(a,(tuple,list)):return [plain(v) for v in a]
    return a
def info(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=h)
def deriv(a):
    n=len(a);k=np.arange(n//2+1,dtype=float);k[-1]=0
    return np.fft.irfft(np.fft.rfft(a,axis=0)*(1j*k).reshape((-1,)+(1,)*(a.ndim-1)),n=n,axis=0)
def series_jets(c,n,degree):
    if n<2*(len(c)-1):raise ValueError('New evaluation must retain the full saved trigonometric function')
    theta=TAU*np.arange(n)/n;k=np.arange(len(c));ans=[]
    for order in range(degree+1):
        q=c*(1j*k[:,None])**order;q=q.copy();q[1:]/=2
        if n==2*(len(c)-1):q[-1]*=2
        a=np.fft.irfft(q,n=n,axis=0)*n
        if order==0:a[:,-1]+=theta
        elif order==1:a[:,-1]+=1
        ans.append(a)
    return np.array(ans)
def finite_frame(D,distance,n):
    A=series_jets(D.tr.c,n,2)
    def J(column):return Jet(A[0,:,column],da=A[1,:,column],daa=A[2,:,column])
    beta=J(0);p=D.p0+D.v*distance;a=D.p0/p;delta=(1-a)*(1+a)
    rad=(1+delta*beta*beta).sqrt();b=delta/(rad+a);sigma=p*b/D.v
    mat=J(10)+(-beta*b/(a+b)).atan()/D.v
    V=[J(4+k)-beta*J(7+k) for k in range(3)]
    Y=[J(1+k)+sigma*V[k] for k in range(3)]
    X=np.stack([z.val for z in Y],axis=-1)
    Xth=np.stack([z.da for z in Y],axis=-1);Xthth=np.stack([z.daa for z in Y],axis=-1)
    V0=np.stack([z.val for z in V],axis=-1);V1=np.stack([z.da for z in V],axis=-1)
    cross=np.cross(Xth,V0);cross1=np.cross(Xthth,V0)+np.cross(Xth,V1)
    N=cross/norm(cross)[:,None]
    N1=(cross1-N*dot(N,cross1)[:,None])/norm(cross)[:,None]
    e=Xth/norm(Xth)[:,None]
    e1=(Xthth-e*dot(e,Xthth)[:,None])/norm(Xth)[:,None]
    T=np.cross(N,e);T1=np.cross(N1,e)+np.cross(N,e1)
    if min(mat.da)<=0:raise ValueError('The native registered ruling folds')
    omega=(np.cross(e,e1)+np.cross(T,T1)+np.cross(N,N1))/(2*mat.da[:,None])
    omega_rot=omega-(dot(omega,N)+D.v)[:,None]*N
    Yuth=Xthth/mat.da[:,None]-Xth*(mat.daa/mat.da**2)[:,None]
    skew=norm(Yuth-np.cross(omega,Xth))
    return dict(X=X,e=e,T=T,N=N,u=mat.val,j=mat.da,P=p,v=D.v,omega=omega,omega_rot=omega_rot,
        checks=dict(minimum_u_theta=float(mat.da.min()),maximum_tangent_metric_error=float(np.max(abs(norm(Xth)/(p*mat.da)-1))),
            maximum_rotational_connection_error=float(np.max(abs(dot(omega,N)+D.v))),
            maximum_killing_boundary_skew_error=float(np.max(skew)),
            omega_peak=float(np.max(norm(omega)))))
def flux(X,omega,center):
    dom=deriv(omega);cross=np.cross(omega,dom)
    scalar=TAU*float(np.mean(dot(X,cross)));vector=TAU*np.mean(cross,axis=0)
    vals=scalar-X@vector;i=int(np.argmax(vals));j=int(np.argmin(vals))
    coeff=np.fft.rfft(omega,axis=0)/len(omega)
    return dict(origin_flux=scalar,translation_coefficient=vector,
        center=center,center_flux=scalar-float(center@vector),
        maximum_over_rim_centers=float(vals[i]),maximizing_center_index=i,maximizing_center=X[i],
        minimum_over_rim_centers=float(vals[j]),minimizing_center_index=j,
        absolute_integrand_integral=TAU*float(np.mean(abs(dot(X-center,cross)))),
        omega_derivative_peak=float(np.max(norm(dom))),
        omega_last_quarter_l1=float(2*np.sum(abs(coeff[len(coeff)*3//4:]))))
def finite_phases(F,phases,center):
    X=F['X'];u=F['u'];e=F['e'];N=F['N'];T=F['T'];n=len(u)
    up=np.r_[u,u[0]+TAU];E=np.stack((e,T,N),axis=-1)
    XS=CubicSpline(up,np.vstack((X,X[:1])),axis=0,bc_type='periodic')
    ES=CubicSpline(up,np.concatenate((E,E[:1]),axis=0),axis=0,bc_type='periodic')
    rows=[]
    for phase in phases:
        target=(u+phase-u[0])%TAU+u[0];Xh=XS(target);raw=ES(target)
        eh=raw[:,:,0];eh/=norm(eh)[:,None]
        Nh=raw[:,:,2]-dot(raw[:,:,2],eh)[:,None]*eh;Nh/=norm(Nh)[:,None]
        Th=np.cross(Nh,eh);Eh=np.stack((eh,Th,Nh),axis=-1)
        R=Eh@E.swapaxes(-2,-1);eye=np.broadcast_to(np.eye(3),R.shape)
        C=(R-eye)@np.linalg.inv(R+eye)
        q=np.stack((C[:,2,1]-C[:,1,2],C[:,0,2]-C[:,2,0],C[:,1,0]-C[:,0,1]),axis=-1)
        # C=[q/2]_cross; q is the finite Omega_h=2*cayley_vector.
        B=(X+Xh)/2;rec=flux(B,q,center)
        rec.update(phase=phase,center_flux_over_phase_squared=rec['center_flux']/phase**2,
                   cayley_skew_defect=float(np.max(abs(C+C.swapaxes(-2,-1)))),
                   maximum_rotation_defect=float(np.max(abs(R@R.swapaxes(-2,-1)-eye))))
        rows.append(rec)
    return rows
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',levels=[],old_shoulder_developments=0,
        old_core_support_scans=0,old_radial_clocks=0,old_Gauss_fits=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        path=tmp/'native'/cfg['paid_native_state']['name']
        if info(path)!=cfg['paid_native_state']:raise ValueError('Changed paid fine ruler')
        with np.load(path,allow_pickle=False) as z:D=NativeRuling.restore(z)
        for n in cfg['new_native_evaluations']:
            F=finite_frame(D,cfg['flat_distance'],n)
            center=np.sum(F['X']*F['j'][:,None],axis=0)/np.sum(F['j'])
            rec=dict(angles=n,checks=F['checks'],frame_flux=flux(F['X'],F['omega'],center),
                forced_rotational_connection_flux=flux(F['X'],F['omega_rot'],center))
            rec['finite_phase_fluxes']=finite_phases(F,cfg['new_phase_increments'],center)
            p=out/('hard-rim-killing-flux-fields-'+str(n)+'.npz')
            np.savez_compressed(p,**{k:F[k] for k in ('X','e','T','N','u','j','P','v','omega','omega_rot')})
            rec['object']=info(p);doc['levels'].append(rec);save()
        doc['status']='complete_hard_rim_killing_flux_on_one_saved_native_function'
        doc['scope']='The two angular layouts evaluate the same saved finite ruling, with no PDE or cap reconstruction. '
        doc['scope']+='The flux criterion for a genuine convex positive completion is a theorem, but these values and finite-phase spline interpolations are numerical diagnostics. '
        doc['scope']+='A sign on this approximate donor is not yet a directed sign for the exact original smooth shoulder.'
    finally:
        save();print('HARD_RIM_KILLING_FLUX_RESULT',json.dumps(plain(doc),allow_nan=False),flush=True)
if __name__=='__main__':main()
