"""Directed whole-cell Fourier jets and natural fixed-material GC residuals.
All saved Fourier coefficients and depth nodes are exact binary data.
This computes new continuous enclosures, never repeats a PDE or finite table.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from flint import arb,acb,ctx
from direct_core_certificate import TrueWaist,interval,hull,upper,lower
from directed_waist_primitives import binary,jet

def emit(tag,**kw):print(tag,json.dumps(kw,allow_nan=False),flush=True)
def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def save(path,x):Path(path).write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
def dn(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)

class I:
    """Vector IEEE binary64 intervals; every arithmetic operation expands."""
    __array_priority__=1000
    def __init__(self,lo,hi=None):
        self.lo=np.asarray(lo,dtype=float);self.hi=np.asarray(lo if hi is None else hi,dtype=float)
        if np.any(self.lo>self.hi):raise ArithmeticError("Reversed interval")
    @staticmethod
    def of(x):return x if isinstance(x,I) else I(x)
    def __add__(self,v):
        v=I.of(v);return I(dn(self.lo+v.lo),up(self.hi+v.hi))
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,v):return self+-I.of(v)
    def __rsub__(self,v):return I.of(v)+-self
    def __mul__(self,v):
        v=I.of(v)
        p=[self.lo*v.lo,self.lo*v.hi,self.hi*v.lo,self.hi*v.hi]
        return I(dn(np.minimum.reduce(p)),up(np.maximum.reduce(p)))
    __rmul__=__mul__
    def reciprocal(self):
        if np.any((self.lo<=0)&(self.hi>=0)):raise ArithmeticError("Undecided interval denominator")
        return I(dn(1/self.hi),up(1/self.lo))
    def __truediv__(self,v):return self*I.of(v).reciprocal()
    def __rtruediv__(self,v):return I.of(v)*self.reciprocal()
    def square(self):
        a=self.lo*self.lo;b=self.hi*self.hi
        return I(np.where((self.lo<=0)&(self.hi>=0),0,dn(np.minimum(a,b))),up(np.maximum(a,b)))
    def __pow__(self,n):
        if not isinstance(n,int) or n<0:raise ValueError("Only nonnegative integer interval powers")
        if n==0:return I(np.ones(np.broadcast_shapes(self.lo.shape,self.hi.shape)))
        if n==1:return self
        if n==2:return self.square()
        x=I(1)
        for _ in range(n):x=x*self
        return x
    def sqrt(self):
        if np.any(self.lo<0):raise ArithmeticError("Undecided square root")
        return I(np.maximum(0,dn(np.sqrt(self.lo))),up(np.sqrt(self.hi)))
    def mag(self):return np.maximum(abs(self.lo),abs(self.hi))
    def __getitem__(self,k):return I(self.lo[k],self.hi[k])

def ai(v):return I(lower(v),upper(v))
def dot(a,b):
    v=I(0)
    for x,y in zip(a,b):v=v+x*y
    return v
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def scale(a,c):return [x*c for x in a]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def norm(a):
    v=I(0)
    for x in a:v=v+x.square()
    # This is an exact sum of squares; nonnegativity is an identity.
    return I(np.maximum(0,v.lo),v.hi).sqrt()
def vector(coeff):return [coeff[k] for k in range(3)]
def extrema(v):return dict(lower=float(np.min(v.lo)),upper=float(np.max(v.hi)))

def waist_box(curve,N,cell):
    q=cell//(N//4);a=arb(cell)/N;b=arb(cell+1)/N
    if q==0:la,lb=a,b
    elif q==1:la,lb=arb(1)/2-b,arb(1)/2-a
    elif q==2:la,lb=a-arb(1)/2,b-arb(1)/2
    else:la,lb=1-b,1-a
    local=curve.period*interval(la,lb)
    start=max(0,int(np.searchsorted(curve.high,lower(local),side="left"))-1)
    stop=min(len(curve.ends),int(np.searchsorted(curve.low,upper(local),side="right"))+1)
    values=[]
    for i in range(start,stop):
        aa,bb=curve.ends[i];left=max(local.lower(),aa.lower());right=min(local.upper(),bb.upper())
        if left>right:continue
        lo=max(arb(0),(left-aa).lower());hi=min((bb-aa).upper(),(right-aa).upper())
        if lo>hi:continue
        v=interval(lo,hi)
        values.append([[jet(curve.cf[i][k],curve.error[i][k],v,o) for k in range(2)] for o in range(4)])
    if not values:raise ArithmeticError("A full true-waist angular cell is uncovered")
    sx=-1 if q in (1,2) else 1;sz=-1 if q>=2 else 1;ds=1 if q in (0,2) else -1
    return [[ds**o*sx*hull(v[o][0] for v in values),arb(0),
             ds**o*sz*hull(v[o][1] for v in values)] for o in range(4)]

def all_waist(curve,N,out):
    low=np.empty((4,3,N));high=np.empty_like(low);began=time.perf_counter()
    for i in range(N):
        value=waist_box(curve,N,i)
        for o in range(4):
            for k in range(3):low[o,k,i]=lower(value[o][k]);high[o,k,i]=upper(value[o][k])
        if (i+1)%2048==0:emit("ACTUAL_WHOLE_CORE_WAIST_PROGRESS",cells=i+1,total=N,seconds=time.perf_counter()-began)
    np.savez_compressed(out/"actual-complete-angular-waist-jet-enclosures.npz",
        low=low,high=high,angular_cells=np.asarray(N),primitive_sha256=np.asarray(curve.source_sha))
    return [[I(low[o,k],high[o,k]) for k in range(3)] for o in range(4)]

def ac(value):return acb(binary(value.real),binary(value.imag))
def fft_controls(coeff,nodes,iz,N,q,out):
    """Enclose exact angular Taylor coefficients of every z Bernstein net."""
    began=time.perf_counter();K=coeff.shape[2]-1;h=binary(nodes[iz+1])-binary(nodes[iz])
    if N<2*K or N%4:raise ArithmeticError("The exact Fourier grid cannot represent this mode set")
    # Check the pinned runtime transform normalization on exact data.
    test=acb.dft([acb(1),acb(0)],inverse=True)
    if not all((v*2-1).contains(0) for v in test):raise ArithmeticError("Unexpected rigorous inverse DFT normalization")
    sign_test=acb.dft([acb(0),acb(1),acb(0),acb(0)],inverse=True)
    if not (sign_test[1]*4-acb(0,1)).contains(0):raise ArithmeticError("Unexpected rigorous inverse DFT phase sign")
    maxdu=q+3;net=[[[None for _ in range(3)] for m in range(K+1)] for j in range(6)]
    phase=[acb((arb.pi()*m/N).cos(),(arb.pi()*m/N).sin()) for m in range(K+1)]
    for m in range(K+1):
        for k in range(3):
            a,da,dda,b,db,ddb=[ac(coeff[side,o,m,k]) for side in (iz,iz+1) for o in range(3)]
            row=[a,a+h*da/5,a+2*h*da/5+h*h*dda/20,b-2*h*db/5+h*h*ddb/20,b-h*db/5,b]
            for j,v in enumerate(row):net[j][m][k]=v
    low=np.empty((6,maxdu+1,3,N));high=np.empty_like(low)
    # Each bound is for an exact derivative, globally in the angle.
    moments=np.zeros((6,maxdu+2,3))
    for j in range(6):
        for k in range(3):
            for power in range(maxdu+2):
                total=arb(0)
                for m in range(K+1):
                    factor=1 if m in (0,K) else 2
                    total+=factor*abs(net[j][m][k])*(m**power)
                moments[j,power,k]=upper(total)
            for du in range(maxdu+1):
                data=[acb(0) for _ in range(N)]
                for m in range(K+1):
                    c=net[j][m][k]
                    if m==0:
                        if du==0:data[0]+=c
                    else:
                        fac=arb(1)/2 if m==K else arb(1)
                        positive=c*phase[m]*acb(0,m)**du*fac
                        negative=c.conjugate()*phase[m].conjugate()*acb(0,-m)**du*fac
                        data[m%N]+=positive;data[(-m)%N]+=negative
                values=acb.dft(data,inverse=True)
                for i,v in enumerate(values):
                    value=v*N
                    if not value.imag.contains(0):raise ArithmeticError("A real Fourier transform lost its zero imaginary part")
                    low[j,du,k,i]=lower(value.real);high[j,du,k,i]=upper(value.real)
        emit("ACTUAL_WHOLE_CORE_FOURIER_PROGRESS",depth_cell=iz,completed_controls=j+1,
             total_controls=6,seconds=time.perf_counter()-began)
    np.savez_compressed(out/"actual-certified-angular-Fourier-Taylor-controls.npz",
        low=low,high=high,global_absolute_derivative_upper=moments,
        angular_cells=np.asarray(N),angular_taylor_degree=np.asarray(q),depth_cell=np.asarray(iz),
        exact_binary_depth_nodes=nodes[iz:iz+2])
    return low,high,moments,h

def angular_jet_controls(low,high,moments,h,R,N,q,oz,ou):
    # Differentiate depth controls before taking any angular interval.
    net=I(low[:,ou:ou+q+1],high[:,ou:ou+q+1]);mom=I(moments[:,ou+q+1])
    for order in range(oz):
        net=(net[1:]-net[:-1])*I(5-order)/ai(h)
        # Triangle inequality for the corresponding global derivative.
        mom=(mom[1:]+mom[:-1])*I(5-order)/ai(h)
    hu=ai(arb.pi()/N);value=net[:,q]*hu**q/I(math.factorial(q))
    u=I(-1,1)
    for power in range(q-1,-1,-1):
        value=value*u+net[:,power]*hu**power/I(math.factorial(power))
    rem=(mom*hu**(q+1)/I(math.factorial(q+1))).hi
    value=value+I(-rem[:,:,None],rem[:,:,None])
    return value/(ai(R)**ou)

def split_net(net,t):
    left=[net[0]];right=[net[-1]]
    while len(net.lo)>1:
        net=net[:-1]*(1-t)+net[1:]*t
        left.append(net[0]);right.append(net[-1])
    def stack(parts):return I(np.stack([v.lo for v in parts]),np.stack([v.hi for v in parts]))
    return stack(left),stack(right[::-1])

def restrict_net(net,lo,hi,den):
    # Exact rational normalized endpoints, outward rounded only at arithmetic.
    if hi<den:net,_=split_net(net,I(hi)/den)
    if lo>0:_,net=split_net(net,I(lo)/hi)
    return I(np.min(net.lo,axis=0),np.max(net.hi,axis=0))

def prices(jets,base,z,R):
    """Natural cross form and stable geometry; all operations enclose boxes."""
    G0,T0,TT0,TTT0=base;zero=I(0);one=I(1);ey=[zero,one,zero]
    lam=I(3)/25;c=lam.square()/6;J2=one+c*z**4;J=J2.sqrt()
    j=2*c*z**3;Jz=j/J;beta=j/J2;d=lam*z
    ellz=one/J;ellzz=-j/(J2*J)
    dx=vector(jets[(0,1)]);dz=vector(jets[(1,0)])
    dxx=vector(jets[(0,2)]);dxz=vector(jets[(1,1)]);dzz=vector(jets[(2,0)])
    dxxx=vector(jets[(0,3)]);dxxz=vector(jets[(1,2)]);dxzz=vector(jets[(2,1)])
    Xx=add(T0,dx);Xz=add(scale(ey,ellz),dz)
    Xxx=add(TT0,dxx);Xxz=dxz;Xzz=add(scale(ey,ellzz),dzz)
    # True arclength identities |T0|=1, T0_y=0 and TT0=kappa*N0
    # are proved for the retained waist, not inferred from samples.
    N0=cross(T0,ey)
    kappa=T0[0]*TT0[2]-T0[2]*TT0[0]
    kp=T0[0]*TTT0[2]-T0[2]*TTT0[0]
    e=2*dot(T0,dx)+dot(dx,dx)-c*z**4
    f=dot(T0,dz)+ellz*dx[1]+dot(dx,dz)
    h=2*ellz*dz[1]+dot(dz,dz)
    ex=2*dot(TT0,dx)+2*dot(Xx,dxx)
    ez=2*dot(Xx,dxz)-4*c*z**3
    fx=dot(TT0,dz)+dot(T0,dxz)+ellz*dxx[1]+dot(dxx,dz)+dot(dx,dxz)
    fz=dot(T0,dzz)+ellzz*dx[1]+ellz*dxz[1]+dot(dxz,dz)+dot(dx,dzz)
    hx=2*ellz*dxz[1]+2*dot(dz,dxz)
    hz=2*ellzz*dz[1]+2*ellz*dzz[1]+2*dot(dz,dzz)
    E=J2+e;F=f;GG=one/J2+h
    # Expand det around the exactly known cylindrical background.
    det_minus_base=(e+c*z**4)/J2+J2*h+e*h-f.square()
    det=one/J2+det_minus_base;sdet=det.sqrt();sE=E.sqrt()
    correction=add(add(cross(T0,dz),scale(cross(dx,ey),ellz)),cross(dx,dz))
    ellz_minus_sdet=-det_minus_base/(ellz+sdet)
    deltaN=scale(add(correction,scale(N0,ellz_minus_sdet)),one/sdet)
    N=add(N0,deltaN)
    L=kappa+dot(TT0,deltaN)+dot(dxx,N)
    m=dot(dxz,N)
    Nc=ellzz*deltaN[1]+dot(dzz,N)
    k=L/J2
    if np.any(k.lo<=0) or np.any(kappa.lo<=0):raise ArithmeticError("The true cell positive k or kappa is unresolved")
    n=(m.square()-d.square())/k
    Nx=scale(add(scale(Xx,GG*L-F*m),scale(Xz,E*m-F*L)),-one/det)
    Nz=scale(add(scale(Xx,GG*m-F*Nc),scale(Xz,E*Nc-F*m)),-one/det)
    small_xx=sub(dxx,scale(deltaN,kappa))
    kx=(kp+dot(TTT0,deltaN)+dot(dxxx,N)+dot(Nx,small_xx))/J2
    mx=dot(dxxz,N)+dot(dxz,Nx)
    mz=dot(dxzz,N)+dot(dxz,Nz)
    nx=2*m*mx/k-(m.square()-d.square())*kx/k.square()
    # Exact mixed-third-derivative cancellation, independently checked.
    R1=(dot(Nz,small_xx)-dot(Nx,dxz))/J2-beta*(k+n)
    R2=mz-nx/J2+2*beta*m
    # Independently identical true-Codazzi form in small metric defects.
    # 2*g_F*DeltaGamma is the g-covariant Koszul derivative of e.
    def raised(a,b):return ((GG*a-F*b)/det,(E*b-F*a)/det)
    dGxx=raised(ex/2+J2*j*F,fx-ez/2+J2*j*h)
    dGxz=raised(ez/2-beta*e,hx/2-beta*F)
    dGzz=raised(fz-hx/2+beta*F,hz/2+beta*h)
    delta_n=J2*Nc-n
    delta_nx=J2*(ellzz*Nx[1]+dot(dzz,Nx)+dot(dxzz,N))-nx
    R1_connection=beta*delta_n+(dGxz[0]*L+dGxz[1]*m-dGxx[0]*m-dGxx[1]*Nc)/J2
    R2_connection=delta_nx/J2+dGzz[0]*L+dGzz[1]*m-dGxz[0]*m-dGxz[1]*Nc
    def meet(a,b):return I(np.maximum(a.lo,b.lo),np.minimum(a.hi,b.hi))
    R1=meet(R1,R1_connection);R2=meet(R2,R2_connection)
    p=one/k;qoverd=m/(d*k);r=p+qoverd;s=p-qoverd
    px=-kx/k.square();qxoverd=(mx-m*kx/k)/(d*k)
    rx=px+qxoverd;sx=px-qxoverd
    weighted_factor=(kappa/k).square()
    wr=weighted_factor*(-(one+m/d)*R1+(k/d)*R2)
    ws=weighted_factor*(-(one-m/d)*R1-(k/d)*R2)
    invspeed_diff=-e/(J*sE*(J+sE))
    speed_det_diff=J2*(F.square()-E*h)/(sdet*(sE+J*sdet))
    delta_n=J2*Nc-n
    omega=(hx-F*(2*j+ez)/E)/(2*sdet)
    cm=m*invspeed_diff
    cn=Nc*speed_det_diff-F*m/(sE*sdet)+delta_n/J
    frame=norm([omega,cm,cn])*I(2).sqrt()
    bx=I(-e.mag(),e.mag())/(sE+J)
    bz=norm([F/sE,-(J2*(F.square()-E*h))/(J*sE*(J*sdet+sE))])
    bxx=norm([ex/(2*sE),sE*(fx-ez/2)/sdet-F*ex/(2*sE*sdet)-j*speed_det_diff])
    bxz=norm([j*invspeed_diff+ez/(2*sE),(E*hx-F*(2*j+ez))/(2*sE*sdet)])
    bzz=norm([(fz-hx/2)/sE,-j*speed_det_diff/J2.square()+sE*hz/(2*sdet)-F*(fz-hx/2)/(sE*sdet),delta_n/J2])
    row=(e/J2).mag()+f.mag()
    row=np.maximum(row,(h*J2).mag()+f.mag())
    # The row additions above also need a final outward rounding.
    row=up(row)
    return dict(weighted_source=np.maximum(wr.mag(),ws.mag()),B=np.maximum(rx.mag(),sx.mag()),
        minimum_reciprocal=np.minimum(r.lo,s.lo),maximum_reciprocal=np.maximum(r.hi,s.hi),
        p_lower=p.lo,k_abs=k.mag(),m_abs=m.mag(),n_abs=n.mag(),
        frame=frame.hi,first_x=bx.mag(),position_z=bz.hi,second_xx=bxx.hi,second_xz=bxz.hi,second_zz=bzz.hi,
        relative_Gram=row,kappa_lower=kappa.lo,kappa_upper=kappa.hi,
        determinant_lower=det.lo,natural_Gauss_defect=delta_n.mag())

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter();ctx.prec=int(cfg["precision_bits"])
    for key in ("primitive","position"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("Frozen input mismatch: "+key)
    parent=json.loads((root/"receipt.json").read_text())
    summary=json.loads((root/"actual-arclength-Gauss-short-core-summary.json").read_text())
    if parent["trigger"]!=cfg["parent_trigger"] or parent["source_blob"]!=cfg["parent_source_blob"] or parent["status"]!="completed":
        raise ArithmeticError("Actual parent identity mismatch")
    if summary["new_actual_position_defects"]["actual_new_position_sha256"]!=cfg["position_sha256"]:
        raise ArithmeticError("Actual summary does not bind the frozen position")
    with np.load(root/cfg["position_member"],allow_pickle=False) as data:
        coeff=data["shared_depth_Fourier_coefficients"].copy();nodes=data["exact_binary_z_nodes"].copy()
        if not bool(data["all_original_modes_retained"]) or not bool(data["exact_initial_correction_twojet_is_zero"]):
            raise ArithmeticError("Frozen series definition mismatch")
        if coeff.shape!=(81,3,8193,3) or np.any(coeff[0]!=0) or np.any(coeff[:,:,(0,-1),:].imag!=0):
            raise ArithmeticError("Frozen Fourier dimensions or endpoint convention mismatch")
    N=int(cfg["angular_cells"]);q=int(cfg["angular_taylor_degree"]);iz=int(cfg["depth_cell"])
    if iz==0:raise ArithmeticError("This first whole-ring task excludes the singular entrance; no zero-depth division is attempted")
    curve=TrueWaist(root/cfg["primitive_member"],N);curve.source_sha=cfg["primitive_sha256"]
    emit("ACTUAL_WHOLE_CORE_BEGIN",position=cfg["position_sha256"],depth_cell=iz,
         angular_cells=N,angular_taylor_degree=q,precision_bits=ctx.prec,
         no_PDE_or_finite_table_repeated=True)
    low,high,moments,hdepth=fft_controls(coeff,nodes,iz,N,q,out)
    base=all_waist(curve,N,out)
    orders=[(oz,ou) for oz in range(3) for ou in range(4-oz)]
    angular={order:angular_jet_controls(low,high,moments,hdepth,curve.R,N,q,*order) for order in orders}
    nz=int(cfg["depth_subdivisions"]);profiles=[];complete=True;unresolved=[];arrays={}
    for sz in range(nz):
        if time.perf_counter()-began>cfg["seconds_budget"]:
            complete=False;unresolved.extend(range(sz,nz));break
        zlo=binary(nodes[iz])+hdepth*sz/nz;zhi=binary(nodes[iz])+hdepth*(sz+1)/nz
        z=I(lower(zlo),upper(zhi))
        jets={order:restrict_net(net,sz,sz+1,nz) for order,net in angular.items()}
        try:
            values=prices(jets,base,z,curve.R)
            if any(not np.all(np.isfinite(v)) for v in values.values()):raise ArithmeticError("A nonfinite directed bound")
            for key,v in values.items():
                if key not in arrays:arrays[key]=np.empty((nz,N))
                arrays[key][sz]=v
            profile={key:float(np.min(v) if key in ("minimum_reciprocal","p_lower","kappa_lower","determinant_lower") else np.max(v))
                     for key,v in values.items()}
            profile.update(depth_subcell=sz,lower=lower(zlo),upper=upper(zhi),all_angular_cells_enclosed=True)
            profiles.append(profile)
            emit("ACTUAL_WHOLE_CORE_SUBRING",**profile)
        except ArithmeticError as error:
            complete=False;unresolved.append(sz)
            emit("ACTUAL_WHOLE_CORE_UNRESOLVED",depth_subcell=sz,reason=str(error))
    # Preserve only initialized entries, never treat an unvisited row as proved.
    done=[p["depth_subcell"] for p in profiles]
    np.savez_compressed(out/"actual-complete-depth-ring-natural-GC-enclosures.npz",
        **{key:v[done] for key,v in arrays.items()},depth_subcells=np.asarray(done),
        angular_cells=np.asarray(N),depth_cell=np.asarray(iz),total_depth_subdivisions=np.asarray(nz))
    save(out/"actual-complete-depth-ring-profiles.json",profiles)
    extrema_all={}
    for key,v in arrays.items():
        data=v[done]
        extrema_all[key]=float(np.min(data) if key in ("minimum_reciprocal","p_lower","kappa_lower","determinant_lower") else np.max(data)) if len(done) else None
    result=dict(status="whole_ring_enclosed" if complete and len(done)==nz else "unfinished",
        exact_position_sha256=cfg["position_sha256"],exact_waist_sha256=cfg["primitive_sha256"],
        depth_cell=iz,angular_cells=N,depth_subdivisions=nz,proved_rectangles=len(done)*N,
        unresolved_depth_subcells=unresolved,unvisited_depth_subcells=nz-len(done)-len(set(unresolved)),
        extrema=extrema_all,exact_modes_retained=8193,rigorous_complex_ball_DFT_used=True,
        independent_phase_enclosures_used=True,IEEE_operations_individually_expanded=True,
        exact_mixed_third_derivative_cancellation_used=True,
        no_first_depth_cell_or_full_core_certificate_claimed=True,
        no_discrete_weight_or_finite_profile_promoted_to_continuous=True,
        no_true_GC_error_or_closed_flex_completion_claimed=True,
        interval_table_sha256=sha(out/"actual-complete-depth-ring-natural-GC-enclosures.npz"),
        Fourier_Taylor_cache_sha256=sha(out/"actual-certified-angular-Fourier-Taylor-controls.npz"),
        true_waist_cache_sha256=sha(out/"actual-complete-angular-waist-jet-enclosures.npz"),
        profile_sha256=sha(out/"actual-complete-depth-ring-profiles.json"),
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-complete-depth-ring-summary.json",result)
    emit("ACTUAL_WHOLE_CORE_RESULT",**result)

if __name__=="__main__":main()
