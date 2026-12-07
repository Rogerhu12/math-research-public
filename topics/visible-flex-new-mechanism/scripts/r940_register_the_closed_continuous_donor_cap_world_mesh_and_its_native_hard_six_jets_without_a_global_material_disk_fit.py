"""Return the true hard rim, complete registered world skin and independently enclosed continuous zero points."""
import hashlib,io,json,subprocess,sys,time,zipfile
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import resample
from scipy.spatial import cKDTree
from r940_extract_one_complete_coarse_free_cartesian_cap_from_the_physical_asymmetric_skin_and_register_its_genuine_nonradial_boundary import contour,cut_cap,RealRim,normalized
from r940_extract_the_entire_finite_nonradial_wells_surface_and_price_its_actual_marked_orbit_paths import PhysicalSkin
Q=25*2**18
def read(path,desc,key):
    data=Path(path).read_bytes()
    if len(data)!=desc[0] or hashlib.sha256(data).hexdigest()!=desc[1]:raise ArithmeticError(path)
    with zipfile.ZipFile(io.BytesIO(data)) as a:
        name=next(n for n in a.namelist() if n.endswith(key))
        with np.load(io.BytesIO(a.read(name))) as z:return {k:z[k] for k in z.files}
class Oracle(PhysicalSkin):
    def __init__(self,sites):
        nat=sites["nominal_native"];free=np.rint(sites["exact_free"]*Q).astype(np.int64)
        self.nn=len(nat);self.integer=np.vstack([nat,free]);self.A=self.integer/Q
        self.R=.905;self.sites=Path("native-world-sites.bin")
        h=np.asarray([len(self.A),self.nn,Q,1218,17443805625,159,5931008],np.int64)
        with self.sites.open("wb") as f:h.tofile(f);self.integer.tofile(f)
    def oracle(self,X):
        X=np.asarray(X);xx=np.rint(X*Q).astype(np.int64)
        if len(xx)==0:return np.empty((0,23))
        with open("world-queries.bin","wb") as f:np.array([len(xx)],np.int64).tofile(f);xx.tofile(f)
        subprocess.run(["./continuous-oracle",str(self.sites),"world-queries.bin","world-answer.bin"],check=True)
        ans=np.fromfile("world-answer.bin").reshape(len(X),23)
        if not np.isfinite(ans).all():raise ArithmeticError("nonfinite oracle")
        return ans
    def project(self,X):
        x=np.asarray(X).copy();hist=[]
        for i in range(5):
            val=self.oracle(x);g=val[:,1:4];den=np.einsum("ij,ij->i",g,g)
            if np.min(den)<.16:raise ArithmeticError("insufficient gradient at nominal level")
            step=val[:,0,None]*g/den[:,None]
            hist.append(dict(round=i,max_nominal_newton=float(np.linalg.norm(step,axis=1).max()),
                max_nominal_gap=float(val[:,5].max()),continuous_unbracketed=int(np.count_nonzero(val[:,16]<0))))
            if i==4 or np.max(abs(val[:,0]))<4e-7:break
            x-=step
        if np.any(val[:,16]<0):raise ArithmeticError("projected vertex lacks a continuous level bracket")
        x=np.rint(x*Q)/Q
        return x,val,val[:,16]/Q,hist
def donor_ring(z,P,n):
    base=z["six"][-1];nn=z["N"][-1];pp=float(z["P"][-1]);ps=float(z["P_s"][-1])
    b=complex(z["b"][-1]);kap=complex(*z["kappa"])
    fr=resample(np.stack([base[:,0],base[:,1],base[:,2]/pp,nn],axis=1),n,axis=0)
    u=2*np.pi*np.arange(n)/n;unit=np.exp(2j*u)
    y0=np.r_[ps,b.real,b.imag,fr.ravel()]
    def parts(P,y):
        p=y[0];bb=y[1]+1j*y[2];W=1/np.sqrt(1-kap*P*P)
        n0=-(bb*W*unit).real;m0=(bb*unit).imag;k0=(bb/W*unit).real;K=-abs(bb)**2*W.real**2/abs(W)**2
        X,T,E,N=y[3:].reshape(n,4,3).transpose(1,0,2)
        return p,bb,W,n0,m0,k0,K,X,T,E,N
    def rhs(P,y):
        p,bb,w,n0,m,k,K,X,T,E,N=parts(P,y);bp=2*bb*(w-p)/(P*p)
        return np.r_[-P*K/p,bp.real,bp.imag,np.stack([T,n0[:,None]*N,m[:,None]*N,
                     -n0[:,None]*T-m[:,None]*E],axis=1).ravel()/p]
    sol=solve_ivp(rhs,[pp,P],y0,t_eval=[P],method="DOP853",rtol=2e-13,atol=2e-15,max_step=(pp-P)/3)
    if not sol.success:raise ArithmeticError(sol.message)
    p,bb,w,n0,m,k,K,X,T,E,N=parts(P,sol.y[:,-1])
    W=np.stack([X,T,P*E,n0[:,None]*N,p*E+P*m[:,None]*N,-P*p*T+P*P*k[:,None]*N],axis=1)
    mode=np.fft.fftfreq(n,1/n);mod1=mode.copy();mod1[n//2]=0.
    du=np.fft.ifft(np.fft.fft(X,axis=0)*(1j*mod1[:,None]),axis=0).real
    duu=np.fft.ifft(np.fft.fft(X,axis=0)*(-mode[:,None]**2),axis=0).real
    tsu=np.fft.ifft(np.fft.fft(T,axis=0)*(1j*mod1[:,None]),axis=0).real
    info=dict(P=P,P_s=p,b=[bb.real,bb.imag],K=K,
              independent_Xu=float(np.linalg.norm(du-W[:,2],axis=1).max()),
              independent_Xuu=float(np.linalg.norm(duu-W[:,5],axis=1).max()),
              independent_Tu=float(np.linalg.norm(tsu-W[:,4],axis=1).max()))
    return W,N,info
def geometry_arrays(V,F,N,skin):
    v=skin.oracle(V);delta=v[:,16]/Q
    if np.min(delta)<0:raise ArithmeticError("missing true projection bracket")
    nom=np.rint(V*Q)/Q
    poserr=np.linalg.norm(nom-V,axis=1)+delta
    NN=normalized(v[:,1:4])
    nd=np.linalg.norm(NN-N,axis=1)+v[:,17]/Q
    # Nominal mixed-cell Hessian. At a cell switch only the gradient is continuous.
    act=v[:,8:16:2].astype(np.int64);wt=v[:,9:16:2];key=np.sort(np.where(wt>0,act,-1),axis=1)
    uniq,inv=np.unique(key,axis=0,return_inverse=True);hh=np.empty((len(uniq),3,3))
    for j,ids in enumerate(uniq):
        ids=ids[ids>=0];off=skin.A[ids[1:]]-skin.A[ids[0]]
        pi=np.zeros((3,3)) if not len(off) else np.linalg.pinv(off,rcond=2e-12)@off
        hh[j]=(np.eye(3)-pi)/.905-pi/.995
    tang1=normalized(np.cross(N,np.eye(3)[np.argmin(abs(N),axis=1)]));tang2=normalized(np.cross(N,tang1))
    gram=np.stack([tang1,tang2],axis=1)
    # Shape operator for the nominal model and the chosen frame. Its accuracy is distinct from the point/normal box.
    shape=-np.einsum("nai,nij,nbj->nab",gram,hh[inv],gram)/np.linalg.norm(v[:,1:4],axis=1)[:,None,None]
    tri=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    fa=np.linalg.norm(tri,axis=1)/2;ww=np.bincount(F.ravel(),weights=np.repeat(fa/3,3),minlength=len(V))
    return dict(continuous_zero_distance_upper=poserr,continuous_normal_error_upper=nd,nominal_gradient=v[:,1:4],
          nominal_active_sites=act,nominal_active_weights=wt,nominal_shape_operator=shape,
          local_frame=gram,area_weight=ww,face_area=fa),dict(max_true_position=float(poserr.max()),
          max_true_normal=float(nd.max()),p99_position=float(np.quantile(poserr,.99)),
          p99_normal=float(np.quantile(nd,.99)),distinct_nominal_active=len(uniq),area=float(fa.sum()))
def main(cfg,out):
    start=time.perf_counter()
    data=read("continuous.zip",cfg["continuous"],"genuine-native-analytic-center-family-and-retained-free-sites.npz");skin=Oracle(data)
    z=read("donor.zip",cfg["donor"],"held-complete-twisted-donor-1.npz")
    bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    n=1024;phase=np.arange(9)*np.pi/32;u=np.arange(n)*2*np.pi/n
    rings=[];normals=[];rr=[]
    for p in (3.999,3.9995):
        W,N,res=donor_ring(z,p,n);rr.append(res)
        rings.append(np.stack([np.roll(W,-j*(n//64),axis=0) for j in range(9)]))
        normals.append(np.stack([np.roll(N,-j*(n//64),axis=0) for j in range(9)]))
    W=np.stack(rings,axis=1)
    supported=np.array([1,9,17,25,33,41,49,57])*n//64
    np.savez_compressed(out/"whole-nine-phase-genuine-native-hard-rim-and-open-smooth-buffer.npz",W=W,
          N=np.stack(normals,axis=1),material_u=u,native_P=[3.999,3.9995],phase=phase,
          marked_angular_index=supported,marked_X=W[:,0,supported,0,:],
          saved_native_P=z["P"],saved_initial_hard_six=z["six"],saved_initial_hard_N=z["N"])
    rim=RealRim(W[0,0]);native_x=(bank["X"]/1e8).reshape(-1,3);native_n=(bank["N"]/1e8).reshape(-1,3)
    tree=cKDTree(native_x); small_x=native_x.reshape(257,1024,3)[::4,::4].reshape(-1,3);small_n=native_n.reshape(257,1024,3)[::4,::4].reshape(-1,3)
    reports=[]
    for j,(h,shift) in enumerate(cfg["grids"]):
        raw,V,N,F,rec=contour(skin,h,np.asarray(shift))
        extra,acc=geometry_arrays(V,F,N,skin);rec["physical_enclosures"]=acc
        dist,ii=tree.query(V);Pindex,uindex=np.divmod(ii,1024)
        np.savez_compressed(out/f"complete-world-mesh-of-the-continuous-source-cap-{j}.npz",
           V=V,normal=N,faces=F,nearest_native_P=Pindex/64,nearest_native_u=2*np.pi*uindex/1024,
           nearest_native_distance=dist,**extra)
        try:
            cap,reset=cut_cap(V,N,F,small_x,small_n,rim)
            ext,errs=geometry_arrays(cap["V"],cap["faces"],cap["normal"],skin)
            dist,ii=tree.query(cap["V"]);pi,ui=np.divmod(ii,1024)
            np.savez_compressed(out/f"complete-free-world-cap-and-true-native-circle-{j}.npz",**cap,**ext,
                         nearest_native_P=pi/64,nearest_native_u=2*np.pi*ui/1024,nearest_native_distance=dist)
            rec["free_cap"]=reset;rec["free_cap_enclosures"]=errs
        except ArithmeticError as e:rec["cut_error"]=str(e)
        reports.append(rec);print("TRUE_NATIVE_SMOOTH_BUFFER_CAP_MESH",j,json.dumps(rec),flush=True)
        if rec.get("free_cap",{}).get("world_orientation_failures")==0 and rec["projected_local_reversals"]==0:break
    result=dict(rim=rr,grids=reports,time=time.perf_counter()-start,
        scope="Physical triangles approximate the genuine unsmoothed C1,1 level. Every retired nominal mesh vertex has an outward-enclosed true level point and normal. The Cartesian frames and mixed-cell Hessians are nominal first-variation inputs. The compact protected donor and the collar are smooth exactly; the subsequent free-face smoothing is independent.")
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("FULL_NONREAL_DONOR_FREE_CAP_RECEIPT",json.dumps(dict(rim=rr,seconds=result["time"],grids=len(reports))),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
