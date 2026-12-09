"""Measure new fixed-material GC and frame defects on the actual frozen core.

This is a finite floating-point diagnostic of NEW third-jet/PDE quantities.
It neither repeats the old Gram certificate nor integrates the Cauchy PDE.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np

def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**v):print(tag,json.dumps(v,allow_nan=False),flush=True)
def norm(v):return np.linalg.norm(v,axis=-1)
def dot(a,b):return np.sum(a*b,axis=-1)
def blend(values,h):
    a,da,dda,b,db,ddb=values
    return np.stack((a,a+h*da/5,a+2*h*da/5+h*h*dda/20,
                     b-2*h*db/5+h*h*ddb/20,b-h*db/5,b),axis=1)
def cell_controls(shared,iz,hz,hu):
    rows=[]
    for side in (0,1):
        for oz in range(3):
            v=shared[iz+side,:,oz]
            rows.append(blend((v[:,0],v[:,1],v[:,2],
                               np.roll(v[:,0],-1,axis=0),np.roll(v[:,1],-1,axis=0),
                               np.roll(v[:,2],-1,axis=0)),hu))
    return blend(rows,hz)
def bernstein(n,t):
    return np.array([math.comb(n,k)*t**k*(1-t)**(n-k) for k in range(n+1)])
def derivative(C,oz,ou,hz,hu):
    result=C
    for k in range(oz):result=np.diff(result,axis=1)*(5-k)/hz
    for k in range(ou):result=np.diff(result,axis=2)*(5-k)/hu
    return result
def evaluate(C,tz,tu):
    return np.einsum("i,nijc,j->nc",bernstein(C.shape[1]-1,tz),C,bernstein(C.shape[2]-1,tu))

class MidpointPrimitive:
    def __init__(self,path):
        with np.load(path,allow_pickle=False) as f:
            self.ends=np.mean(f["endpoints"],axis=-1)
            self.coefficients=np.mean(f["coefficients"],axis=-1)
            self.remainders=f["remainder"].copy()
            self.period=4*float(np.mean(f["quarter"]))
        self.R=self.period/(2*np.pi)
        if self.remainders.shape[-1]<4:raise ArithmeticError("The saved true primitive lacks its third-jet remainder")
    def evaluate(self,u):
        phase=np.asarray(u)/(2*np.pi);q=np.minimum(3,np.floor(4*phase).astype(int))
        local=np.where(q==0,phase,np.where(q==1,.5-phase,np.where(q==2,phase-.5,1-phase)))
        s=self.period*local
        cell=np.clip(np.searchsorted(self.ends[:,0],s,side="right")-1,0,len(self.ends)-1)
        t=s-self.ends[cell,0];cf=self.coefficients[cell]
        sx=np.where((q==1)|(q==2),-1.,1.);sz=np.where(q>=2,-1.,1.)
        ds=np.where((q==0)|(q==2),1.,-1.)
        result=[]
        for order in range(4):
            val=np.zeros((len(u),2))
            for k in range(cf.shape[2]-1,order-1,-1):
                val=val*t[:,None]+cf[:,:,k]*(math.factorial(k)//math.factorial(k-order))
            sign=ds**order
            result.append(np.column_stack((sign*sx*val[:,0],np.zeros(len(u)),sign*sz*val[:,1])))
        return result

def point_defects(delta,base,z,R,lam):
    G,T0,TT0,TTT0=base
    dx=delta[(0,1)]/R;dz=delta[(1,0)]
    dxx=delta[(0,2)]/R**2;dxz=delta[(1,1)]/R;dzz=delta[(2,0)]
    dxxx=delta[(0,3)]/R**3;dxxz=delta[(1,2)]/R**2;dxzz=delta[(2,1)]/R
    c=lam*lam/6;J=np.sqrt(1+c*z**4);Jz=2*c*z**3/J;j=J*Jz
    ellz=1/J;ellzz=-2*c*z**3/J**3;d=lam*z;beta=Jz/J
    ey=np.array([0.,1.,0.])
    Xx=T0+dx;Xz=ellz*ey+dz;Xxx=TT0+dxx;Xxz=dxz;Xzz=ellzz*ey+dzz
    Xxxx=TTT0+dxxx;Xxxz=dxxz;Xxzz=dxzz
    raw=np.cross(Xx,Xz);length=norm(raw);N=raw/length[:,None]
    rawx=np.cross(Xxx,Xz)+np.cross(Xx,Xxz)
    rawz=np.cross(Xxz,Xz)+np.cross(Xx,Xzz)
    Nx=(rawx-N*dot(N,rawx)[:,None])/length[:,None]
    Nz=(rawz-N*dot(N,rawz)[:,None])/length[:,None]
    speed=norm(Xx);T=Xx/speed[:,None]
    Tz=(Xxz-T*dot(T,Xxz)[:,None])/speed[:,None]
    V=np.cross(N,T);Vz=np.cross(Nz,T)+np.cross(N,Tz)
    k=dot(Xxx,N)/J**2;m=dot(Xxz,N)/J
    kx=(dot(Xxxx,N)+dot(Xxx,Nx))/J**2
    kz=(dot(Xxxz,N)+dot(Xxx,Nz))/J**2-2*Jz*k/J
    mx=(dot(Xxxz,N)+dot(Xxz,Nx))/J
    mz=(dot(Xxzz,N)+dot(Xxz,Nz))/J-Jz*m/J
    if np.min(k)<=0:raise ArithmeticError(("The actual approximate k is not positive",float(np.min(k))))
    p=1/k;px=-kx/k**2;pz=-kz/k**2
    t=m*p/d;tx=(mx*p+m*px)/d
    rr=p+t;ss=p-t;rx=px+tx;sx=px-tx
    common=(mz*p+m*pz)/(lam*z)
    rhop=pz+common+(d/J**2)*ss*rx-beta*ss*(1+d*d*rr*rr)
    rhom=pz-common-(d/J**2)*rr*sx-beta*rr*(1+d*d*ss*ss)
    tz=common-t/z
    directp=pz+tz+(d/J**2)*ss*rx-(ss-rr)/(2*z)-beta*ss*(1+d*d*rr*rr)
    directm=pz-tz-(d/J**2)*rr*sx-(rr-ss)/(2*z)-beta*rr*(1+d*d*ss*ss)
    cancellation=max(float(np.max(abs(rhop-directp)/(1+abs(rhop)+abs(common)))),
                     float(np.max(abs(rhom-directm)/(1+abs(rhom)+abs(common)))))
    nn=(m*m-d*d)/k
    RT=Tz-(m/J)[:,None]*N
    RV=Vz-(nn/J)[:,None]*N
    RN=Nz+(m/J)[:,None]*T+(nn/J)[:,None]*V
    bu=np.sqrt(dot(RT,RT)+dot(RV,RV)+dot(RN,RN))
    bx=norm(Xx-J*T);bz=norm(Xz-V/J)
    bxx=norm(Xxx-(J*J*k)[:,None]*N+J*j*V)
    bxz=norm(Xxz-Jz*T-m[:,None]*N)
    bzz=norm(Xzz-(nn/J**2)[:,None]*N+j/J**3*V)
    return dict(r=rr,s=ss,k=k,m=m,n=nn,r_x=rx,s_x=sx,
                residual_r=rhop,residual_s=rhom,frame_residual=bu,
                position_z_residual=bz,first_x_residual=bx,
                second_xx_residual=bxx,second_xz_residual=bxz,second_zz_residual=bzz),cancellation

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("primitive","shared"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("A retained actual input changed")
    with np.load(root/cfg["shared_member"],allow_pickle=False) as f:
        shared=f["shared_correction_jets"].copy();nodes=f["exact_binary_z_nodes"].copy()
        N=int(f["angular_node_count"])
        if not bool(f["angular_nodes_are_exact_two_pi_k_over_N"]):raise ArithmeticError("The exact angular grid changed")
        if str(f["exact_waist_primitive_sha256"])!=cfg["primitive_sha256"]:raise ArithmeticError("The core uses a different actual waist")
    if np.any(shared[0]!=0):raise ArithmeticError("The literal initial correction is not zero through its shared two-jet")
    curve=MidpointPrimitive(root/cfg["primitive_member"]);R=curve.R;hu=2*np.pi/N
    lam=cfg["lambda_numerator"]/cfg["lambda_denominator"]
    angular=[(off,(np.arange(N)+off)*hu) for off in cfg["angular_offsets"]]
    bases=[curve.evaluate(u) for _,u in angular]
    records=[];collected={};coords=[];maxaudit=0.
    orders=[(oz,ou) for oz in range(4) for ou in range(4-oz)]
    for iz in range(len(nodes)-1):
        hz=nodes[iz+1]-nodes[iz];C=cell_controls(shared,iz,hz,hu)
        controls={p:derivative(C,*p,hz,hu) for p in orders}
        for tz in cfg["depth_offsets"]:
            z=float(nodes[iz]+hz*tz);part=[]
            for (tu,u),base in zip(angular,bases):
                delta={p:evaluate(net,tz,tu) for p,net in controls.items()}
                values,audit=point_defects(delta,base,z,R,lam);maxaudit=max(maxaudit,audit)
                for key,v in values.items():collected.setdefault(key,[]).append(v)
                coords.append(np.column_stack((np.full(N,iz),np.arange(N),u,np.full(N,z))))
                part.append(values)
            joined={key:np.concatenate([v[key] for v in part]) for key in part[0]}
            record=dict(depth=z,depth_cell=iz,points=len(joined["r"]),
                reciprocal_min=float(min(np.min(joined["r"]),np.min(joined["s"]))),
                reciprocal_max=float(max(np.max(joined["r"]),np.max(joined["s"]))),
                maximum_material_angular_derivative=float(max(np.max(abs(joined["r_x"])),np.max(abs(joined["s_x"])))),
                maximum_GC_PDE_residual=float(max(np.max(abs(joined["residual_r"])),np.max(abs(joined["residual_s"])))),
                maximum_frame_residual=float(np.max(joined["frame_residual"])),
                first_derivative_defects=[float(np.max(joined[k])) for k in ("first_x_residual","position_z_residual")],
                second_derivative_defects=[float(np.max(joined[k])) for k in ("second_xx_residual","second_xz_residual","second_zz_residual")])
            records.append(record)
        emit("ACTUAL_SHARED_CORE_NEW_GC_DEFECT_DEPTH",depth_cell=iz,profiles=records[-len(cfg["depth_offsets"]):])
    values={key:np.concatenate(v) for key,v in collected.items()}
    material=np.concatenate(coords)
    p=out/"actual-shared-core-fixed-material-GC-and-frame-defects.npz"
    np.savez_compressed(p,material_addresses=material,**values)
    zmax=float(nodes[-1]);d=lam*zmax;J2=1+lam*lam*zmax**4/6
    B=max(np.max(abs(values["r_x"])),np.max(abs(values["s_x"])))
    rho=max(np.max(abs(values["residual_r"])),np.max(abs(values["residual_s"])))
    measured_min=min(np.min(values["r"]),np.min(values["s"]))
    M=max(303.,np.max(abs(values["r"])),np.max(abs(values["s"])))
    beta=lam*lam*zmax**3/(3*J2);C=d*B+beta*(1+3*d*d*M*M)
    A=C*zmax
    indicator=float(rho*np.expm1(A)/C) if C>0 and A<700 else None
    result=dict(status="measured",actual_same_shared_input_sha256=cfg["shared_sha256"],
        actual_same_waist_sha256=cfg["primitive_sha256"],material_points=len(material),
        complete_original_angular_cells=N,original_depth_cells=len(nodes)-1,depth_end=zmax,
        minimum_measured_reciprocal=float(measured_min),maximum_measured_reciprocal=float(max(np.max(values["r"]),np.max(values["s"]))),
        value_envelope_used_only_for_finite_indicator=float(M),
        maximum_measured_material_angular_derivative=float(B),maximum_measured_GC_residual=float(rho),
        maximum_measured_frame_residual=float(np.max(values["frame_residual"])),
        measured_first_derivative_defects=[float(np.max(values[k])) for k in ("first_x_residual","position_z_residual")],
        measured_second_derivative_defects=[float(np.max(values[k])) for k in ("second_xx_residual","second_xz_residual","second_zz_residual")],
        finite_grid_constant_majorant_indicator=indicator,finite_grid_constant_exponent=float(A),
        that_indicator_is_not_a_certified_error_bound=True,
        maximum_normalized_exact_singular_cancellation_audit=maxaudit,
        primitive_saved_third_jet_remainder_max=float(np.max(curve.remainders[:,:,3])),
        primitive_and_shared_functions_evaluated_in_floating_point=True,
        no_new_Cauchy_PDE_integration=True,no_old_full_Gram_certificate_repeated=True,
        no_full_cell_residual_or_true_GC_distance_bound_claimed=True,
        no_change_to_any_running_physical_world=True,no_completion_claimed=True,
        pointwise_defect_member_sha256=sha(p),profiles=records,wall_seconds=time.perf_counter()-began)
    (out/"actual-shared-core-new-GC-defects-summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    emit("ACTUAL_SHARED_CORE_NEW_GC_DEFECT_RESULT",**result)

if __name__=="__main__":main()
