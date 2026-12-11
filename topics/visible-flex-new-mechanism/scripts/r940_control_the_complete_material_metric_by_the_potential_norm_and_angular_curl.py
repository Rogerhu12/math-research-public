"""Actual material-angle curl and relative potential norm on a physical cap."""
import numpy as np
from scipy import sparse as sp
import r940_solve_the_full_cartesian_area_potential_with_two_implicit_global_invariants as c
p=c.a.p
mul=p.mul
proj=p.proj
old_evaluate=None


def stabilize_potential(self):
    if hasattr(self,"unit_delta"):return
    from scipy.interpolate import BSpline
    cfg=self.cfg;y=self.g.y;a=self.g.ix
    r=1-y;mask=np.repeat(y>.5,len(a))
    C=self.z
    horizontal=not hasattr(self,"rim")
    D=cfg["height"]*np.pi/2 if horizontal else cfg["scale"]
    P=cfg["pole"]*np.pi/2 if horizontal else cfg["scale"]
    cd=C*D
    up=np.array([1.,0.,0.,0.,-15.,24.,-10.,0.,0.])
    bp=np.array([0.,0.,-.5*P*P,0.,5*cd+3*P*P,-9*cd-4*P*P,4*cd+1.5*P*P,0.,0.])
    poly=np.array([0.,0.,0.,0.,0.,1/6,-.5,.5,-1/6])
    offset=[np.zeros(len(a)) for _ in range(3)]
    if horizontal:
        import r940_horizontally_convex_sections_with_the_exact_same_moving_oval_waist_and_one_intrinsic_chart as support
        _,_,_,rho=support.oval(cfg,self.domain.body.time,a)
        K=cfg["start_K"];l=np.pi/2
        offset=[C*D**3*(K*K*rho[0]**2-K)-C*D*l*l+60*cd+12*P*P,
            2*C*D**3*K*K*rho[0]*rho[1],
            2*C*D**3*K*K*(rho[1]**2+rho[0]*rho[2])]
        up-=120*poly
    before_base=self.base.copy();before_unit=self.unit.copy()
    for pos,(i,j) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
        sign=(-1.)**j
        bv=np.repeat(sign*np.polynomial.polynomial.polyval(r,np.polynomial.polynomial.polyder(bp,j)),len(a))*(i==0)
        bv+=np.outer(sign*np.polynomial.polynomial.polyval(r,np.polynomial.polynomial.polyder(poly,j)),offset[i]).ravel()
        uv=np.repeat(sign*np.polynomial.polynomial.polyval(r,np.polynomial.polynomial.polyder(up,j)),len(a))*(i==0)
        self.base[pos,mask]=bv[mask];self.unit[pos,mask]=uv[mask]
    self.unit_delta=self.unit[0]-1
    up[0]=0.
    ud=np.repeat(np.polynomial.polynomial.polyval(r,up),len(a))
    self.unit_delta[mask]=ud[mask]
    self.pole_mask=mask
    self.polar_base_difference=float(np.max(abs(self.base-before_base)))
    self.polar_unit_difference=float(np.max(abs(self.unit-before_unit)))
    b=self.spline
    self.reverse_spline=BSpline(1-b.t[::-1],b.c[::-1],b.k)

def stable_profile(self,A,coeff,delta):
    r=delta/A;C=self.z;K=self.cfg["start_K"]
    pole=self.K if hasattr(self,"K") else 0.
    P=[10*C*C-K*A*A-12*A+3*pole*A*A,
        -15*C*C+2*K*A*A+16*A-3*pole*A*A,
        6*C*C-K*A*A-6*A+pole*A*A]
    PA=[-2*K*A-12+6*pole*A,4*K*A+16-6*pole*A,-2*K*A-6+2*pole*A]
    Z0=self.reverse_spline(r);Zr=self.reverse_spline(r,1);Zrr=self.reverse_spline(r,2)
    s0=Z0@coeff;s1=Zr@coeff;s2=Zrr@coeff
    W0=2*delta-pole*delta*delta+s0
    W1=-2+2*pole*delta-s1/A
    W2=-2*pole+s2/(A*A)
    A0=-r*s1/A
    A1=(s1+r*s2)/(A*A)
    for j,p0,pa in zip([3,4,5],P,PA):
        W0+=p0*r**j
        W1-=j*p0/A*r**(j-1)
        W2+=j*(j-1)*p0/(A*A)*r**(j-2)
        A0+=(pa-j*p0/A)*r**j
        A1-=(j*pa/A-j*j*p0/(A*A))*r**(j-1)
    total0=A0+W1*self.unit_delta
    total1=A1+W2*self.unit_delta
    return W0,W1,W2,total0,total1,Z0,-Zr/A

def fields(self,x):
    stabilize_potential(self)
    cfg=self.cfg
    B,h,b=self.split(x)
    A=B[0]
    free_jet=np.stack([O@b for O in self.ops])
    jet=free_jet+self.base+A*self.unit
    z,zx,zy,zxx,zxy,zyy=jet
    delta=A-z
    mask=self.pole_mask
    delta[mask]=-(free_jet[0]+self.base[0]+A*self.unit_delta)[mask]
    z[mask]=A-delta[mask]
    v=z/A
    X,U,V,Uu,Uv,Vv=self.g.jets(h)[0]
    E=proj(U,U);F=proj(U,V);G=proj(V,V)
    det=E*G-F*F
    if np.min(det)<=0:raise ValueError("Gram")
    area=np.sqrt(det)
    ia=G/det;ib=-F/det;ic=E/det
    N=np.cross(U,V)/area[:,None]
    D1=mul(ia,U)+mul(ib,V);D2=mul(ib,U)+mul(ic,V)
    q1=ia*zx+ib*zy;q2=ib*zx+ic*zy
    grad=mul(q1,U)+mul(q2,V);Q=proj(grad,grad)
    W0,W1,W2,total0,total1,Z0,Z1=stable_profile(self,A,B[1:],delta)
    if np.min(W0)<=0:raise ValueError("profile")
    L=mul(ia,Uu)+mul(2*ib,Uv)+mul(ic,Vv)
    H11=zxx-proj(grad,Uu);H12=zxy-proj(grad,Uv);H22=zyy-proj(grad,Vv)
    lap=ia*H11+2*ib*H12+ic*H22
    beta=W1/W0
    residual=lap-beta*Q
    scale=area/W0
    curl=-scale*residual
    wa=(E*zy-F*zx)/(W0*area)
    wu=(F*zy-G*zx)/(W0*area)
    return locals()

def evaluate(self,x,jac=False,info=False,data=None):
    d=fields(self,x) if data is None else data
    cfg=self.cfg;n=self.n;k=self.k
    B=d["B"];h=d["h"];A=d["A"];v=d["v"]
    if A<=0:raise ValueError("positive cap area")
    if not d["z"].min()>0 or not d["delta"].min()>0 or not d["zy"].min()>0:
        raise ValueError("potential coordinate")
    if info:
        raw=old_evaluate(self,x,info=True)
        for key,values in [("angle_curl",d["curl"]),("relative_norm",d["Q"]/d["W0"]-1)]:
            i=int(np.argmax(abs(values)));iy,ix=divmod(i,len(self.g.ix))
            angle=float(8*self.g.ix[ix]/self.rim.n) if hasattr(self,"rim") else float(self.g.ix[ix])
            raw[key]=float(np.max(abs(values)))
            raw[key+"_at"]=[float(self.g.y[iy]),angle]
        return raw
    raw=self.domain.evaluate(h,jac,False)
    values=[raw[0] if jac else raw]
    matrices=[]
    if jac:
        M=raw[1][:,self.ids]
        matrices.append(sp.hstack([sp.csr_matrix((len(raw[0]),k+1)),M,
            sp.csr_matrix((len(raw[0]),self.q))],format="csr"))
    W0=d["W0"];W1=d["W1"];W2=d["W2"]
    ia=d["ia"];ib=d["ib"];ic=d["ic"];Q=d["Q"];grad=d["grad"]
    q1=d["q1"];q2=d["q2"];D1=d["D1"];D2=d["D2"]
    L=d["L"];N=d["N"];U=d["U"];V=d["V"]
    beta=d["beta"];R=d["residual"];scale=d["scale"]
    rate=cfg["curl"]
    values.append(-rate*scale*R)
    if jac:
        total0=d["total0"];total1=d["total1"]
        beta_f=(W2*W0-W1*W1)/(W0*W0)
        raised11=ia*ia*d["H11"]+2*ia*ib*d["H12"]+ib*ib*d["H22"]
        raised12=ia*ib*d["H11"]+(ia*ic+ib*ib)*d["H12"]+ib*ic*d["H22"]
        raised22=ib*ib*d["H11"]+2*ib*ic*d["H12"]+ic*ic*d["H22"]
        dot1=proj(D1,L);dot2=proj(D2,L);normal=proj(N,L)
        C1=mul(dot1+2*beta*q1,grad)-mul(q1*normal,N)-2*mul(raised11,U)-2*mul(raised12,V)+mul(R,D1)
        C2=mul(dot2+2*beta*q2,grad)-mul(q2*normal,N)-2*mul(raised12,U)-2*mul(raised22,V)+mul(R,D2)
        M=self.g.assemble({1:C1,2:C2,3:mul(-ia,grad),4:mul(-2*ib,grad),
            5:mul(-ic,grad)},None,None)[:,self.ids]
        coeff0=-Q*beta_f-R*W1/W0
        coeff1=-dot1-2*beta*q1
        coeff2=-dot2-2*beta*q2
        scalar=p.weighted(self.ops[0],coeff0)+p.weighted(self.ops[1],coeff1)+p.weighted(self.ops[2],coeff2)
        scalar+=p.weighted(self.ops[3],ia)+p.weighted(self.ops[4],2*ib)+p.weighted(self.ops[5],ic)
        Qunit=2*q1*self.unit[1]+2*q2*self.unit[2]
        Lapunit=ia*self.unit[3]+2*ib*self.unit[4]+ic*self.unit[5]-dot1*self.unit[1]-dot2*self.unit[2]
        first=Lapunit-beta*Qunit-Q*(total1-beta*total0)/W0-R*total0/W0
        common=-(Q/W0)[:,None]*(d["Z1"]-beta[:,None]*d["Z0"])
        common-=(R/W0)[:,None]*d["Z0"]
        C=sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(common),M,scalar],format="csr")
        matrices.append(p.weighted(C,-rate*scale))
    rate=cfg["norm"]
    values.append(rate*(Q/W0-1))
    if jac:
        M=self.g.assemble({1:mul(-2*q1/W0,grad),2:mul(-2*q2/W0,grad)},None,None)[:,self.ids]
        scalar=p.weighted(self.ops[1],2*q1/W0)+p.weighted(self.ops[2],2*q2/W0)
        scalar-=p.weighted(self.ops[0],Q*W1/(W0*W0))
        first=(2*q1*self.unit[1]+2*q2*self.unit[2])/W0-Q*total0/(W0*W0)
        common=-(Q/(W0*W0))[:,None]*d["Z0"]
        matrices.append(rate*sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(common),M,scalar],format="csr"))
        J=sp.vstack(matrices,format="csr");J.eliminate_zeros()
        return np.concatenate(values),J
    return np.concatenate(values)

def derivative_audit(o,x):
    f,J=o.evaluate(x,True)
    v=np.random.default_rng(81).normal(size=len(x));v/=np.linalg.norm(v)
    dv=J@v;n=o.n;base=len(f)-2*n;rows=[]
    for h in [1.e-5,1.e-6,1.e-7,1.e-8]:
        try:
            fd=(o.evaluate(x+h*v)-o.evaluate(x-h*v))/(2*h)
            rows.append(dict(h=h,curl=float(np.linalg.norm((fd-dv)[base:base+n])/np.linalg.norm(dv[base:base+n])),
                relative_norm=float(np.linalg.norm((fd-dv)[base+n:])/np.linalg.norm(dv[base+n:])),
                full=float(np.linalg.norm(fd-dv)/np.linalg.norm(dv))))
        except ValueError as e:rows.append(dict(h=h,error=str(e)))
    p.log("CURL_NORM_DERIVATIVE",rows=rows,polar_base_difference=o.polar_base_difference,polar_unit_difference=o.polar_unit_difference)
    good=[r for r in rows if "curl" in r]
    if not good or min(r["curl"] for r in good)>2.e-5 or min(r["relative_norm"] for r in good)>2.e-5:
        raise ValueError("actual curl derivative audit failed")
