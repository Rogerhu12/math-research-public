"""Read saved whole-return BVP fields using derivatives of their actual interpolation.
No solve, no belt development, no tangent-ball scan. The new quantities are
off-grid Gauss/Codazzi defects and the SO(3) connection curvature actually
responsible for the discrepancy between integrated positions and virtual II.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import resample
import belt,curved

def fft_derivative(values,period,order=1,axis=0):
    n=values.shape[axis]
    freq=2j*np.pi*np.fft.fftfreq(n,d=period/n)
    shape=[1]*values.ndim;shape[axis]=n
    return np.fft.ifft(np.fft.fft(values,axis=axis)*freq.reshape(shape)**order,axis=axis).real

def triple_rows(v):
    return np.sqrt(np.sum(v*v,axis=-1))

def statistics(value,s,y):
    a=np.asarray(value)
    norms=np.linalg.norm(a,axis=-1) if a.ndim>1 else np.abs(a)
    j=int(np.argmax(norms))
    return dict(maximum=float(norms[j]),rms=float(np.sqrt(np.mean(norms*norms))),
                s=float(s[j]),y=float(y),value=np.atleast_1d(a[j]).tolist())

def reference_time(A,t):
    piece=np.searchsorted(A.knots[1:-1],t,side='right')
    base=A.at(float(t))
    X,P,Q,N,p,q,D,G,PP,PQ,QQ,area=base
    dX,dP,dQ,*_=A.splines[piece](float(t),nu=1).transpose(1,0,2)
    cdot=np.cross(dP,Q)+np.cross(P,dQ)
    adot=np.einsum("ij,ij->i",N,cdot)
    ndot=(cdot-adot[:,None]*N)/area[:,None]
    pdot=(np.cross(dQ,N)+np.cross(Q,ndot))/area[:,None]-p*(adot/area)[:,None]
    qdot=(np.cross(ndot,P)+np.cross(N,dP))/area[:,None]-q*(adot/area)[:,None]
    return base,(dX,dP,dQ,ndot,pdot,qdot)

def inspect(cfg,reference,folder,out):
    z=np.load(folder/"independent-twelve-substep-physical-shape.npz")
    data=json.loads((folder/"full-boundary-value-result.json").read_text())
    coarse=np.load(folder/"entire-actual-material-surface-and-target-fields.npz")
    step_difference=np.max(np.linalg.norm(coarse["actual_six"]-z["actual_six"],axis=-1),axis=(0,1))
    y=z["y"];small=z["delta"];n=len(z["s"]);large=4*n
    A=curved.Return(str(reference),large,max(8,large//4))
    # scipy.signal.resample preserves the real even-N Nyquist cosine correctly.
    dense=resample(small,large,axis=1)
    field=CubicSpline(y,dense,axis=0)
    checks=np.unique(np.r_[y,np.concatenate([a+(b-a)*np.array([.25,.5,.75])
                                            for a,b in zip(y[:-1],y[1:])])])
    reports=[];compact=[];maxima={};node_gauss=[];native_gauss=[];interior_gauss=[]
    b0=None;compatibility=[]
    for v in checks:
        base,der=reference_time(A,float(v))
        X,P,Q,N,p,q,D,G,PP,PQ,QQ,area=base
        Xv,Pv,Qv,Nv,pv,qv=der
        d=field(v);dy=field(v,1)
        ds=fft_derivative(d,belt.PERIOD)
        dl,dm,dn=d.T;l,m,nn=np.asarray(D)
        ga=(nn*dl+l*dn-2*m*dm+dl*dn-dm*dm)/(area*area)
        gc=G.transpose(2,0,1)
        r0=dy[:,0]-ds[:,1]-gc[:,1,0]*dl-(gc[:,1,1]-gc[:,0,0])*dm+gc[:,0,1]*dn
        r1=dy[:,1]-ds[:,2]-gc[:,2,0]*dl-(gc[:,2,1]-gc[:,1,0])*dm+gc[:,1,1]*dn
        cod=np.c_[r0,r1]
        us=dl[:,None]*p+dm[:,None]*q
        uy=dm[:,None]*p+dn[:,None]*q
        omega_s=np.cross(us,N);omega_y=np.cross(uy,N)
        usv=dy[:,0,None]*p+dy[:,1,None]*q+dl[:,None]*pv+dm[:,None]*qv
        omega_sv=np.cross(usv,N)+np.cross(us,Nv)
        omega_ys=fft_derivative(omega_y,belt.PERIOD)
        curl=omega_ys-omega_sv+np.cross(omega_s,omega_y)
        from_gc=area[:,None]*ga[:,None]*N-np.cross(cod[:,0,None]*p+cod[:,1,None]*q,N)
        identity_defect=curl-from_gc
        tangential=fft_derivative(Q,belt.PERIOD)-Pv
        source_defects=np.stack((fft_derivative(X,belt.PERIOD)-P,
                                 Xv-Q,fft_derivative(P,belt.PERIOD)-PP,
                                 fft_derivative(Q,belt.PERIOD)-PQ,Pv-PQ,Qv-QQ),axis=1)
        row=dict(y=float(v),is_original_node=bool(np.min(abs(y-v))<1e-12))
        for name,arr in (("gauss",ga),("codazzi",cod),("rotation_curvature",curl),("continuous_gc_connection_identity_defect",identity_defect),
                         ("reference_coordinate_curl",tangential)):
            st=statistics(arr,A.s,v);row[name]=st
            if name not in maxima or st["maximum"]>maxima[name]["maximum"]:maxima[name]=st
        row["reference_six_jet_consistency"]=np.max(np.linalg.norm(source_defects,axis=-1),axis=0).tolist()
        if row["is_original_node"]:
            node_gauss.append(row["gauss"]["maximum"]);native_gauss.append(float(np.max(abs(ga[::4]))))
        else:interior_gauss.append(row["gauss"]["maximum"])
        if v==checks[0]:
            R=resample(z["states"][0,:,2:11].reshape(n,3,3),large,axis=0)
            dR=fft_derivative(R,belt.PERIOD)
            # (R [omega_s]) has columns R(omega_s cross e_i).
            right=np.swapaxes(np.cross(omega_s[:,None,:],np.eye(3)[None,:,:]),1,2)
            defect=dR-R@right
            b0=dict(maximum_frobenius=float(np.linalg.norm(defect,axis=(1,2)).max()),
                    interpolated_rotation_orthogonality=float(np.max(abs(R@R.transpose(0,2,1)-np.eye(3)))),
                    scope="Fourier interpolant of the saved native frame samples; not a fresh evaluation of the analytic hard frame.")
        compact.append([v,row["gauss"]["maximum"],row["codazzi"]["maximum"],
                        row["rotation_curvature"]["maximum"],row["reference_coordinate_curl"]["maximum"],
                        float(np.linalg.norm(Q,axis=1).max()),float(np.linalg.norm(p,axis=1).max())])
        reports.append(row)
    compact=np.asarray(compact)
    delta_y=np.diff(small,axis=0)/np.diff(y)[:,None,None]
    nyq=np.abs(np.fft.rfft(small,axis=1)[:,-1]).max(axis=0)/n
    checker=small[1:-1]-.5*(small[:-2]+small[2:])
    saved=dict(phase=data["phase"],native_angular=n,analysis_angular=large,
               radial_nodes=len(y),independent_radial_positions=len(checks),
               native_virtual_last=data["shape_iterations"][-1],
               native_actual_gram=data["max_gram"],native_actual_peak=data["actual_peak"],
               maxima=maxima,interpolated_initial_frame_compatibility=b0,
               stored_six_vs_twelve_substep_six_jet_difference=step_difference.tolist(),
               stored_six_substep_gram_max=max(r["gram"] for r in data["coarse_actual"]),
               stored_twelve_substep_gram_max=max(r["gram"] for r in data["fine_actual"]),
               maximum_gauss_at_original_radial_nodes=max(node_gauss),
               maximum_gauss_at_original_radial_and_angular_nodes=max(native_gauss),
               maximum_gauss_at_new_interior_radial_stations=max(interior_gauss),
               nyquist_amplitudes=nyq.tolist(),
               maximum_adjacent_radial_derivative=np.max(abs(delta_y),axis=(0,1)).tolist(),
               maximum_radial_second_difference=np.max(abs(checker),axis=(0,1)).tolist(),
               reference_six_jet_consistency=np.max(np.array([r["reference_six_jet_consistency"] for r in reports]),axis=0).tolist(),
               scope="Numerical derivatives of the entire represented spline/Fourier field, sampled at new angular and interior radial stations. This is a diagnostic, not an interval enclosure or an existence/nonexistence certificate.")
    (out/(cfg["tag"]+"-diagnostic.json")).write_text(json.dumps(saved,indent=2)+"\n")
    (out/(cfg["tag"]+"-all-independent-stations.json")).write_text(json.dumps(reports,indent=2)+"\n")
    np.savez_compressed(out/(cfg["tag"]+"-independent-defect-slices.npz"),
                        columns=np.array(["y","gauss","codazzi","rotation_curvature","reference_coordinate_curl","Qnorm","dual_Pnorm"]),
                        statistics=compact)
    print("SAVED_BVP_TRUE_INTERPOLATION_DEFECT",json.dumps(saved),flush=True)
    return saved

def main(cfg,out):
    started=time.perf_counter();out.mkdir(parents=True,exist_ok=True)
    rows=[inspect(c,Path(cfg["reference"]),Path(c["folder"]),out) for c in cfg["cases"]]
    result=dict(actual=rows,seconds=time.perf_counter()-started,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                old_pde_or_optimization_calls=0)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("BVP_CONNECTION_AUDIT_COMPLETE",json.dumps(dict(seconds=result["seconds"],old_pde_or_optimization_calls=0,cases=len(rows))),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.out)
