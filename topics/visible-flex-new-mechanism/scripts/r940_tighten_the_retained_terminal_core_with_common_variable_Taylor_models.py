"""Common-variable Taylor models for the already frozen terminal GC ring.
The coefficient balls and Fourier remainder bounds are restored, not recomputed.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
from direct_core_certificate import TrueWaist,interval,hull,upper,lower
from directed_waist_primitives import binary
from directed_core_ring import I,ai,dn,up,sha,save,emit
Q=6
IND=[(i,n-i) for n in range(Q+1) for i in range(n+1)]
INDEX={a:k for k,a in enumerate(IND)}
DEG=[sum(a) for a in IND]
PRODUCT=[[(INDEX[(i,j)],INDEX[(a-i,b-j)]) for i in range(a+1) for j in range(b+1)]
         for a,b in IND]
def scalar_zero(v):
    return np.ndim(v)==0 and float(v)==0.
def exact_zero(v):
    return v.lo.ndim==0 and v.hi.ndim==0 and float(v.lo)==0. and float(v.hi)==0.
def uadd(a,b):
    if scalar_zero(a):return b
    if scalar_zero(b):return a
    return up(a+b)
def umul(a,b):
    if scalar_zero(a) or scalar_zero(b):return 0.
    return up(a*b)
def iadd(a,b):
    if exact_zero(a):return b
    if exact_zero(b):return a
    return a+b
def usum(values):
    result=0.
    for value in values:result=uadd(result,value)
    return result

class T:
    """Bivariate total-degree-six polynomial with interval coefficients and a uniform absolute remainder."""
    __array_priority__=2000
    def __init__(self,lo=0.,hi=None):
        value=lo if isinstance(lo,I) and hi is None else I(lo,hi)
        self.c=[value]+[I(0) for _ in range(len(IND)-1)];self.rem=0.;self.constant=True
    @classmethod
    def poly(cls,coeff,rem=0.):
        value=cls.__new__(cls);value.c=coeff;value.rem=np.asarray(rem,dtype=float);value.constant=False
        if np.any(value.rem<0):raise ArithmeticError("Negative Taylor remainder")
        return value
    @staticmethod
    def of(value):return value if isinstance(value,T) else T(value)
    def range(self):
        if self.constant:return self.c[0]
        radius=usum([self.c[k].mag() for k in range(1,len(IND))]+[self.rem])
        return self.c[0]+I(-radius,radius)
    @property
    def lo(self):return self.range().lo
    @property
    def hi(self):return self.range().hi
    def mag(self):return self.range().mag()
    def bound(self):
        if self.constant:return self.c[0].mag()
        return usum([c.mag() for c in self.c]+[self.rem])
    def __add__(self,v):
        v=T.of(v)
        if self.constant and v.constant:return T(iadd(self.c[0],v.c[0]))
        return T.poly([iadd(a,b) for a,b in zip(self.c,v.c)],uadd(self.rem,v.rem))
    __radd__=__add__
    def __neg__(self):
        return T(-self.c[0]) if self.constant else T.poly([-a for a in self.c],self.rem)
    def __sub__(self,v):return self+-T.of(v)
    def __rsub__(self,v):return T.of(v)+-self
    def __mul__(self,v):
        v=T.of(v)
        if self.constant and exact_zero(self.c[0]):return T(0)
        if v.constant and exact_zero(v.c[0]):return T(0)
        if self.constant and v.constant:return T(self.c[0]*v.c[0])
        if self.constant:
            if exact_zero(self.c[0]):return T(0)
            return T.poly([self.c[0]*c if not exact_zero(c) else I(0) for c in v.c],umul(self.c[0].mag(),v.rem))
        if v.constant:
            if exact_zero(v.c[0]):return T(0)
            return T.poly([c*v.c[0] if not exact_zero(c) else I(0) for c in self.c],umul(v.c[0].mag(),self.rem))
        coeff=[]
        for pairs in PRODUCT:
            value=I(0)
            for i,j in pairs:
                if not exact_zero(self.c[i]) and not exact_zero(v.c[j]):value=iadd(value,self.c[i]*v.c[j])
            coeff.append(value)
        sa=[usum(self.c[k].mag() for k,d in enumerate(DEG) if d==j) for j in range(Q+1)]
        sb=[usum(v.c[k].mag() for k,d in enumerate(DEG) if d==j) for j in range(Q+1)]
        tail=usum(umul(sa[i],sb[j]) for i in range(Q+1) for j in range(Q+1) if i+j>Q)
        rem=usum([tail,umul(usum(sa),v.rem),umul(usum(sb),self.rem),umul(self.rem,v.rem)])
        return T.poly(coeff,rem)
    __rmul__=__mul__
    def reciprocal(self):
        if self.constant:return T(self.c[0].reciprocal())
        rr=self.range()
        if np.any((rr.lo<=0)&(rr.hi>=0)):raise ArithmeticError("Taylor denominator is unresolved")
        coeff=[self.c[0].reciprocal()]
        for k,pairs in enumerate(PRODUCT[1:],1):
            value=I(0)
            for i,j in pairs:
                if i!=0 and not exact_zero(self.c[i]) and not exact_zero(coeff[j]):value=iadd(value,self.c[i]*coeff[j])
            coeff.append(-value/self.c[0])
        polynomial=T.poly(coeff)
        defect=(T(1)-self*polynomial).bound()
        minimum=np.minimum(abs(rr.lo),abs(rr.hi))
        return T.poly(coeff,up(defect/minimum))
    def __truediv__(self,v):return self*T.of(v).reciprocal()
    def __rtruediv__(self,v):return T.of(v)*self.reciprocal()
    def square(self):return self*self
    def __pow__(self,n):
        if not isinstance(n,int) or n<0:raise ValueError("Only nonnegative integer powers")
        if n==0:return T(1)
        if n==1:return self
        if n==2:return self*self
        value=T(1)
        for _ in range(n):value=value*self
        return value
    def sqrt(self):
        if self.constant:return T(self.c[0].sqrt())
        rr=self.range()
        if np.any(rr.lo<=0):raise ArithmeticError("Positive Taylor square root is unresolved")
        coeff=[self.c[0].sqrt()]
        for k,pairs in enumerate(PRODUCT[1:],1):
            value=I(0)
            for i,j in pairs:
                if i!=0 and j!=0 and not exact_zero(coeff[i]) and not exact_zero(coeff[j]):value=iadd(value,coeff[i]*coeff[j])
            coeff.append((self.c[k]-value)/(2*coeff[0]))
        polynomial=T.poly(coeff)
        denominator=I(rr.lo).sqrt().lo+polynomial.range().lo
        denominator=dn(denominator)
        if np.any(denominator<=0):raise ArithmeticError("Taylor square-root correction denominator is unresolved")
        defect=(self-polynomial.square()).bound()
        return T.poly(coeff,up(defect/denominator))

def dot(a,b):
    value=T(0)
    for x,y in zip(a,b):value=value+x*y
    return value
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def scale(a,c):return [x*c for x in a]
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def norm(a):
    value=I(0)
    for x in a:value=value+x.range().square()
    value=I(np.maximum(0,value.lo),value.hi).sqrt()
    # Norms are taken only after the actual scalar/vector defects are formed.
    return T(I(np.zeros_like(value.hi),value.hi))
def vector(a):return list(a)

def polynomial_derivative(coeff,h,order):
    value=arb(0)
    for j in range(len(coeff)-1,order-1,-1):
        value=value*h+coeff[j]*math.prod(range(j-order+1,j+1))
    return value

def waist_taylor_cell(curve,N,cell):
    q=cell//(N//4);a=arb(cell)/N;b=arb(cell+1)/N;mid=(a+b)/2
    if q==0:la,lb,mc=a,b,mid
    elif q==1:la,lb,mc=arb(1)/2-b,arb(1)/2-a,arb(1)/2-mid
    elif q==2:la,lb,mc=a-arb(1)/2,b-arb(1)/2,mid-arb(1)/2
    else:la,lb,mc=1-b,1-a,1-mid
    local=curve.period*interval(la,lb);center=curve.period*mc
    start=max(0,int(np.searchsorted(curve.high,lower(local),side="left"))-1)
    stop=min(len(curve.ends),int(np.searchsorted(curve.low,upper(local),side="right"))+1)
    ds=1 if q in (0,2) else -1;sx=-1 if q in (1,2) else 1;sz=-1 if q>=2 else 1
    rad=curve.period*ds/(2*N);polys=[];remainders=[]
    for i in range(start,stop):
        aa,bb=curve.ends[i]
        if max(local.lower(),aa.lower())>min(local.upper(),bb.upper()):continue
        hh=center-aa;part=[];errs=[]
        for order in range(4):
            row=[];er=[]
            for component,sign in ((0,sx),(1,sz)):
                coeff=curve.cf[i][component]
                full=[polynomial_derivative(coeff,hh,order+j)*rad**j/math.factorial(j)
                      for j in range(max(0,len(coeff)-order))]
                row.append([sign*ds**order*(full[j] if j<len(full) else arb(0)) for j in range(Q+1)])
                er.append(sum((abs(v) for v in full[Q+1:]),arb(0))+curve.error[i][component][order])
            part.append(row);errs.append(er)
        polys.append(part);remainders.append(errs)
    if not polys:raise ArithmeticError("True waist Taylor cell is uncovered")
    coefficient=[[[hull(v[o][k][j] for v in polys) for j in range(Q+1)] for k in range(2)] for o in range(4)]
    errors=[[max(v[o][k].upper() for v in remainders) for k in range(2)] for o in range(4)]
    return coefficient,errors

def all_waist_taylor(curve,N,out):
    lo=np.zeros((4,3,Q+1,N));hi=np.zeros_like(lo);rem=np.zeros((4,3,N));began=time.perf_counter()
    for cell in range(N):
        c,e=waist_taylor_cell(curve,N,cell)
        for order in range(4):
            for old,k in ((0,0),(1,2)):
                for j in range(Q+1):lo[order,k,j,cell]=lower(c[order][old][j]);hi[order,k,j,cell]=upper(c[order][old][j])
                rem[order,k,cell]=upper(arb(e[order][old]))
        if (cell+1)%2048==0:emit("ACTUAL_COMMON_VARIABLE_WAIST_PROGRESS",cells=cell+1,total=N,seconds=time.perf_counter()-began)
    np.savez_compressed(out/"actual-true-waist-common-variable-Taylor-models.npz",
        low=lo,high=hi,remainder=rem,angular_cells=np.asarray(N),total_degree=np.asarray(Q))
    return lo,hi,rem

def evaluate_net(net,t):
    while len(net.lo)>1:net=net[:-1]*(1-t)+net[1:]*t
    return net[0]

def prepare_depth_derivatives(low,high,h):
    nets=[I(low,high)]
    for order in range(1,len(low)):nets.append((nets[-1][1:]-nets[-1][:-1])*(len(low)-order)/ai(h))
    return nets

def correction_models(nets,moments,h,R,N,nz,izpart,sl,depth_moments=None):
    t=I(2*izpart+1)/(2*nz);hu=ai(arb.pi()/N);hz=ai(h)/(2*nz)
    orders=[(oz,ou) for oz in range(3) for ou in range(4-oz)]
    evaluated={j:evaluate_net(net[:,:,:,sl],t) for j,net in enumerate(nets)}
    result={};tails={}
    for oz,ou in orders:
        lu=min(Q,7-ou);coefficients=[[I(0) for _ in IND] for _ in range(3)]
        omitted=[np.zeros(sl.stop-sl.start) for _ in range(3)]
        for i in range(lu+1):
            for j in range(len(nets)-oz):
                factor=hu**i*hz**j/(I(math.factorial(i))*math.factorial(j))/(ai(R)**ou)
                value=evaluated[oz+j][ou+i]*factor
                for k in range(3):
                    if i+j<=Q:coefficients[k][INDEX[(i,j)]]=value[k]
                    else:omitted[k]=uadd(omitted[k],value[k].mag())
        if depth_moments is None:
            bounds=I(moments[:,ou+lu+1,:])
            for order in range(oz):bounds=(bounds[1:]+bounds[:-1])*(len(moments)-1-order)/ai(h)
        else:
            # Exact Fourier depth differences are formed before absolute moments.
            bounds=I(depth_moments[oz,:len(nets)-oz,ou+lu+1,:])
        rem=(I(np.max(bounds.hi,axis=0))*hu**(lu+1)/math.factorial(lu+1)/(ai(R)**ou)).hi
        result[(oz,ou)]=[T.poly(coefficients[k],uadd(omitted[k],rem[k])) for k in range(3)]
        tails[str((oz,ou))]=max(float(uadd(np.max(omitted[k]),rem[k])) for k in range(3))
    return result,tails

def actual_waist_models(lo,hi,rem,sl):
    result=[]
    for order in range(4):
        row=[]
        for k in range(3):
            coeff=[I(0) for _ in IND]
            for i in range(Q+1):coeff[INDEX[(i,0)]]=I(lo[order,k,i,sl],hi[order,k,i,sl])
            row.append(T(0) if k==1 else T.poly(coeff,rem[order,k,sl]))
        result.append(row)
    return result


def materialize_entry_jets(F,z):
    """Exact X-Gamma-ell*ey=z^3 F; no division by z."""
    f=vector(F[(0,0)]);fx=vector(F[(0,1)]);fxx=vector(F[(0,2)]);fxxx=vector(F[(0,3)])
    fz=vector(F[(1,0)]);fxz=vector(F[(1,1)]);fxxz=vector(F[(1,2)])
    fzz=vector(F[(2,0)]);fxzz=vector(F[(2,1)])
    D=add(scale(fx,T(3)),scale(fxz,z))
    Dx=add(scale(fxx,T(3)),scale(fxxz,z))
    Dz=add(scale(fxz,T(4)),scale(fxzz,z))
    jets={(0,0):scale(f,z**3),(0,1):scale(fx,z**3),(0,2):scale(fxx,z**3),(0,3):scale(fxxx,z**3),
        (1,0):scale(add(scale(f,T(3)),scale(fz,z)),z.square()),
        (1,1):scale(D,z.square()),(1,2):scale(Dx,z.square()),
        (2,0):scale(add(add(scale(f,T(6)),scale(fz,6*z)),scale(fzz,z.square())),z),
        (2,1):scale(add(add(scale(fx,T(6)),scale(fxz,6*z)),scale(fxzz,z.square())),z)}
    return jets,(D,Dx,Dz)

def entry_reciprocals_and_weighted_sources(entry,N,Nx,Nz,k,kx,kappa,R1,z,lam,J2,beta,inverse_k=None,inverse_J2=None):
    D,Dx,Dz=entry
    p=T(1)/k if inverse_k is None else inverse_k
    invJ2=T(1)/J2 if inverse_J2 is None else inverse_J2
    m2=dot(D,N);m2x=dot(Dx,N)+dot(D,Nx);m2z=dot(Dz,N)+dot(D,Nz)
    numerator=z.square()*m2.square()-lam.square()
    n2x=2*z.square()*m2*m2x*p-numerator*kx*p.square()
    R2d=(2*m2+z*m2z-z*n2x*invJ2+2*beta*z*m2)/lam
    ratio=z*m2/lam
    r=(T(1)+ratio)*p;s=(T(1)-ratio)*p
    px=-kx*p.square();qx=(z/lam)*(m2x-m2*kx*p)*p
    weighted=(kappa*p).square()
    wr=weighted*(-(T(1)+ratio)*R1+k*R2d)
    ws=weighted*(-(T(1)-ratio)*R1-k*R2d)
    return p,r,s,px+qx,px-qx,wr,ws


def prices(jets,base,z,R,entry_mode=False):
    """Natural cross form and stable geometry, with identical denominators reused."""
    entry=None
    if entry_mode:jets,entry=materialize_entry_jets(jets,z)
    G0,T0,TT0,TTT0=base;zero=T(0);one=T(1);ey=[zero,one,zero]
    lam=T(3)/25;c=lam.square()/6;z2=z.square();z3=z2*z;z4=z2.square()
    J2=one+c*z4;J=J2.sqrt();invJ=one/J;invJ2=one/J2
    j=2*c*z3;beta=j*invJ2;d=lam*z
    ellz=invJ;ellzz=-j*invJ2*invJ
    dx=vector(jets[(0,1)]);dz=vector(jets[(1,0)])
    dxx=vector(jets[(0,2)]);dxz=vector(jets[(1,1)]);dzz=vector(jets[(2,0)])
    dxxx=vector(jets[(0,3)]);dxxz=vector(jets[(1,2)]);dxzz=vector(jets[(2,1)])
    Xx=add(T0,dx);Xz=add(scale(ey,ellz),dz)
    # Exact arclength identities are inherited from the retained true waist.
    N0=cross(T0,ey)
    kappa=T0[0]*TT0[2]-T0[2]*TT0[0]
    kp=T0[0]*TTT0[2]-T0[2]*TTT0[0]
    e=2*dot(T0,dx)+dot(dx,dx)-c*z4
    f=dot(T0,dz)+ellz*dx[1]+dot(dx,dz)
    h=2*ellz*dz[1]+dot(dz,dz)
    ex=2*dot(TT0,dx)+2*dot(Xx,dxx)
    ez=2*dot(Xx,dxz)-4*c*z3
    fx=dot(TT0,dz)+dot(T0,dxz)+ellz*dxx[1]+dot(dxx,dz)+dot(dx,dxz)
    fz=dot(T0,dzz)+ellzz*dx[1]+ellz*dxz[1]+dot(dxz,dz)+dot(dx,dzz)
    hx=2*ellz*dxz[1]+2*dot(dz,dxz)
    hz=2*ellzz*dz[1]+2*ellz*dzz[1]+2*dot(dz,dzz)
    E=J2+e;F=f;GG=invJ2+h
    det_minus_base=(e+c*z4)*invJ2+J2*h+e*h-f.square()
    det=invJ2+det_minus_base;sdet=det.sqrt();sE=E.sqrt()
    invsdet=one/sdet;invdet=invsdet.square()
    invsE=one/sE;invE=invsE.square()
    correction=add(add(cross(T0,dz),scale(cross(dx,ey),ellz)),cross(dx,dz))
    ellz_minus_sdet=-det_minus_base/(ellz+sdet)
    deltaN=scale(add(correction,scale(N0,ellz_minus_sdet)),invsdet)
    N=add(N0,deltaN)
    L=kappa+dot(TT0,deltaN)+dot(dxx,N)
    m=dot(dxz,N);Nc=ellzz*deltaN[1]+dot(dzz,N);k=L*invJ2
    if np.any(k.lo<=0) or np.any(kappa.lo<=0):raise ArithmeticError("The true cell positive k or kappa is unresolved")
    inverse_k=one/k;inverse_k2=inverse_k.square();m2_minus_d2=m.square()-d.square()
    n=m2_minus_d2*inverse_k
    Nx=scale(add(scale(Xx,GG*L-F*m),scale(Xz,E*m-F*L)),-invdet)
    if entry_mode:Nz=scale(add(scale(Xx,GG*m-F*Nc),scale(Xz,E*Nc-F*m)),-invdet)
    small_xx=sub(dxx,scale(deltaN,kappa))
    kx=(kp+dot(TTT0,deltaN)+dot(dxxx,N)+dot(Nx,small_xx))*invJ2
    def raised(a,b):return ((GG*a-F*b)*invdet,(E*b-F*a)*invdet)
    dGxx=raised(ex/2+J2*j*F,fx-ez/2+J2*j*h)
    dGxz=raised(ez/2-beta*e,hx/2-beta*F)
    delta_n=J2*Nc-n
    R1=beta*delta_n+(dGxz[0]*L+dGxz[1]*m-dGxx[0]*m-dGxx[1]*Nc)*invJ2
    if entry_mode:
        p,r,s,rx,sx,wr,ws=entry_reciprocals_and_weighted_sources(entry,N,Nx,Nz,k,kx,kappa,R1,z,lam,J2,beta,inverse_k,invJ2)
    else:
        mx=dot(dxxz,N)+dot(dxz,Nx)
        nx=2*m*mx*inverse_k-m2_minus_d2*kx*inverse_k2
        delta_nx=J2*(ellzz*Nx[1]+dot(dzz,Nx)+dot(dxzz,N))-nx
        dGzz=raised(fz-hx/2+beta*F,hz/2+beta*h)
        R2=delta_nx*invJ2+dGzz[0]*L+dGzz[1]*m-dGxz[0]*m-dGxz[1]*Nc
        invd=one/d;p=inverse_k;qoverd=m*invd*p;r=p+qoverd;s=p-qoverd
        px=-kx*inverse_k2;qxoverd=(mx-m*kx*p)*invd*p
        rx=px+qxoverd;sx=px-qxoverd
        weighted_factor=(kappa*p).square();ratio=m*invd
        wr=weighted_factor*(-(one+ratio)*R1+k*invd*R2)
        ws=weighted_factor*(-(one-ratio)*R1-k*invd*R2)
    inv_sum_speed=one/(sE+J)
    inv_sum_det_speed=one/(sE+J*sdet)
    defect_det=F.square()-E*h
    invspeed_diff=-e*invJ*invsE*inv_sum_speed
    speed_det_diff=J2*defect_det*invsdet*inv_sum_det_speed
    omega=(hx-F*(2*j+ez)*invE)*invsdet/2
    cm=m*invspeed_diff
    cn=Nc*speed_det_diff-F*m*invsE*invsdet+delta_n*invJ
    frame=norm([omega,cm,cn])*T(2).sqrt()
    bx=T(-e.mag(),e.mag())*inv_sum_speed
    bz=norm([F*invsE,-J*defect_det*invsE*inv_sum_det_speed])
    bxx=norm([ex*invsE/2,sE*(fx-ez/2)*invsdet-F*ex*invsE*invsdet/2-j*speed_det_diff])
    bxz=norm([j*invspeed_diff+ez*invsE/2,(E*hx-F*(2*j+ez))*invsE*invsdet/2])
    bzz=norm([(fz-hx/2)*invsE,-j*speed_det_diff*invJ2.square()+sE*hz*invsdet/2-F*(fz-hx/2)*invsE*invsdet,delta_n*invJ2])
    row=up(np.maximum((e*invJ2).mag()+f.mag(),(h*J2).mag()+f.mag()))
    return dict(weighted_source=np.maximum(wr.mag(),ws.mag()),B=np.maximum(rx.mag(),sx.mag()),
        minimum_reciprocal=np.minimum(r.lo,s.lo),maximum_reciprocal=np.maximum(r.hi,s.hi),
        p_lower=p.lo,k_abs=k.mag(),m_abs=m.mag(),n_abs=n.mag(),
        frame=frame.hi,first_x=bx.mag(),position_z=bz.hi,second_xx=bxx.hi,second_xz=bxz.hi,second_zz=bzz.hi,
        relative_Gram=row,kappa_lower=kappa.lo,kappa_upper=kappa.hi,
        determinant_lower=det.lo,natural_Gauss_defect=delta_n.mag())


def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter();ctx.prec=int(cfg["precision_bits"])
    for key in ("primitive","Fourier_cache"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:raise ArithmeticError("Retained directed data changed: "+key)
    receipt=json.loads((root/"receipt.json").read_text())
    parent=json.loads((root/cfg["parent_summary_member"]).read_text())
    if receipt["trigger"]!=cfg["parent_trigger"] or receipt["source_blob"]!=cfg["parent_source_blob"] or receipt["status"]!="completed":
        raise ArithmeticError("The actual complete-ring receipt changed")
    if parent["exact_position_sha256"]!=cfg["position_sha256"] or parent["Fourier_Taylor_cache_sha256"]!=cfg["Fourier_cache_sha256"]:
        raise ArithmeticError("The actual frozen object/cache binding changed")
    if parent["status"]!="whole_ring_enclosed" or parent["depth_cell"]!=79:
        raise ArithmeticError("Only the actual completed terminal ring is the parent")
    with np.load(root/cfg["Fourier_cache_member"],allow_pickle=False) as data:
        low=data["low"].copy();high=data["high"].copy();moments=data["global_absolute_derivative_upper"].copy()
        N=int(data["angular_cells"]);nodes=data["exact_binary_depth_nodes"].copy()
        if int(data["angular_taylor_degree"])!=4 or int(data["depth_cell"])!=79 or low.shape!=(6,8,3,N):
            raise ArithmeticError("The actual Fourier derivative cache layout changed")
    if N!=16384 or Q!=cfg["total_Taylor_degree"]:raise ArithmeticError("The new common-variable dimension changed")
    curve=TrueWaist(root/cfg["primitive_member"],N);h=binary(nodes[1])-binary(nodes[0])
    emit("ACTUAL_COMMON_VARIABLE_CORE_BEGIN",position=cfg["position_sha256"],parent_run=cfg["parent_run"],
         reused_Fourier_cache=cfg["Fourier_cache_sha256"],total_Taylor_degree=Q,
         angular_cells=N,no_PDE_point_table_or_DFT_repeated=True)
    wlo,whi,wrem=all_waist_taylor(curve,N,out)
    nets=prepare_depth_derivatives(low,high,h)
    nz=int(cfg["depth_subdivisions"]);batch=int(cfg["angular_batch"]);done=np.zeros((nz,N),dtype=bool)
    arrays={};failures=[];profiles=[];max_tails={};budget_stop=False
    for izpart in range(nz):
        for left in range(0,N,batch):
            if time.perf_counter()-began>cfg["seconds_budget"]:
                budget_stop=True;break
            right=min(left+batch,N);sl=slice(left,right)
            models,tails=correction_models(nets,moments,h,curve.R,N,nz,izpart,sl)
            for key,value in tails.items():max_tails[key]=max(max_tails.get(key,0.),value)
            base=actual_waist_models(wlo,whi,wrem,sl)
            zcoeff=[I(0) for _ in IND]
            zcoeff[0]=ai(binary(nodes[0])+h*arb(2*izpart+1)/(2*nz))
            zcoeff[INDEX[(0,1)]]=ai(h/(2*nz));z=T.poly(zcoeff)
            try:
                values=prices(models,base,z,curve.R)
                if any(not np.all(np.isfinite(v)) for v in values.values()):raise ArithmeticError("A nonfinite common-variable bound")
                for key,value in values.items():
                    if key not in arrays:arrays[key]=np.full((nz,N),np.nan)
                    arrays[key][izpart,sl]=value
                done[izpart,sl]=True
            except ArithmeticError as error:
                failures.append(dict(depth_subcell=izpart,angular_start=left,angular_stop=right,reason=str(error)))
            if right%2048==0:
                valid=done[izpart,:right]
                mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
                maxima={key:float(np.min(v[izpart,:right][valid]) if key in mini else np.max(v[izpart,:right][valid]))
                        for key,v in arrays.items()} if np.any(valid) else {}
                emit("ACTUAL_COMMON_VARIABLE_CORE_PROGRESS",depth_subcell=izpart,angular_completed=right,
                     proved_rectangles=int(np.sum(done)),failures=len(failures),bounds=maxima,seconds=time.perf_counter()-began)
        if budget_stop:break
        valid=done[izpart]
        mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
        profile={key:float(np.min(v[izpart][valid]) if key in mini else np.max(v[izpart][valid]))
                 for key,v in arrays.items()} if np.any(valid) else {}
        profile.update(depth_subcell=izpart,angular_rectangles_enclosed=int(np.sum(valid)),
            all_angles_enclosed=bool(np.all(valid)))
        profiles.append(profile);emit("ACTUAL_COMMON_VARIABLE_CORE_SUBRING",**profile)
    np.savez_compressed(out/"actual-common-variable-terminal-ring-GC-bounds.npz",
        **arrays,proved_mask=done,angular_cells=np.asarray(N),depth_subdivisions=np.asarray(nz),
        exact_binary_depth_nodes=nodes,total_Taylor_degree=np.asarray(Q))
    save(out/"actual-common-variable-terminal-ring-profiles.json",profiles)
    save(out/"actual-common-variable-terminal-ring-unresolved.json",failures)
    mini=("minimum_reciprocal","p_lower","kappa_lower","determinant_lower")
    extrema={key:float(np.min(v[done]) if key in mini else np.max(v[done])) for key,v in arrays.items()} if np.any(done) else {}
    result=dict(status="complete_continuous_bounds" if np.all(done) else "unfinished",
        actual_position_sha256=cfg["position_sha256"],parent_run=cfg["parent_run"],
        retained_Fourier_cache_sha256=cfg["Fourier_cache_sha256"],
        depth_cell=79,depth_subdivisions=nz,angular_cells=N,total_degree=Q,
        proved_rectangles=int(np.sum(done)),total_rectangles=N*nz,
        unresolved_batches=failures,unproved_rectangles=int(np.sum(~done)),budget_stop=budget_stop,
        extrema=extrema,maximum_input_Taylor_remainders=max_tails,
        coefficient_intervals_and_uniform_remainders_propagated=True,
        nonlinear_inverse_and_square_root_checked_by_their_actual_residuals=True,
        no_PDE_finite_table_or_Fourier_transform_repeated=True,
        no_first_cell_or_other_depth_ring_certificate_claimed=True,
        no_whole_true_GC_distance_or_closed_flex_claimed=True,
        bounds_sha256=sha(out/"actual-common-variable-terminal-ring-GC-bounds.npz"),
        true_waist_Taylor_sha256=sha(out/"actual-true-waist-common-variable-Taylor-models.npz"),
        profile_sha256=sha(out/"actual-common-variable-terminal-ring-profiles.json"),
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-common-variable-terminal-ring-summary.json",result)
    emit("ACTUAL_COMMON_VARIABLE_CORE_RESULT",**result)

if __name__=="__main__":main()
