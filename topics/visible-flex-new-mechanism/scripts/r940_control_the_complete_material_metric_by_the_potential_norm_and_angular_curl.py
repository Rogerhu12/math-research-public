"""Actual material-angle curl and relative potential norm on a physical cap."""
import numpy as np
from scipy import sparse as sp
import r940_solve_the_full_cartesian_area_potential_with_two_implicit_global_invariants as c
p=c.a.p
mul=p.mul
proj=p.proj
old_evaluate=None

def fields(self,x):
    cfg=self.cfg
    B,h,b=self.split(x)
    A=B[0]
    jet=np.stack([O@b for O in self.ops])+self.base+A*self.unit
    z,zx,zy,zxx,zxy,zyy=jet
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
    W0=self.profile(A,B[1:],v)
    W1=self.profile(A,B[1:],v,1)/A
    W2=self.profile(A,B[1:],v,2)/(A*A)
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

def evaluate(self,x,jac=False,info=False):
    d=fields(self,x)
    cfg=self.cfg;n=self.n;k=self.k
    B=d["B"];h=d["h"];A=d["A"];v=d["v"]
    if A<=0:raise ValueError("positive cap area")
    if not 0<v.min() or not v.max()<1 or not d["zy"].min()>0:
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
        if hasattr(self,"profile_A"):
            dW0=self.profile_A(A,v,0)-v*W1
            dW1=self.profile_A(A,v,1)/A-W1/A-v*W2
        else:
            dW0=-4*cfg["start_K"]*A*p.cap.parent.piece(v,2)+2*p.cap.parent.piece(1-v,1)-v*W1
            dW1=(-4*cfg["start_K"]*A*p.cap.parent.piece(v,2,1)-2*p.cap.parent.piece(1-v,1,1))/A-W1/A-v*W2
        beta_f=(W2*W0-W1*W1)/(W0*W0)
        beta_A=(dW1*W0-W1*dW0)/(W0*W0)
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
        first=coeff0*self.unit[0]+coeff1*self.unit[1]+coeff2*self.unit[2]
        first+=ia*self.unit[3]+2*ib*self.unit[4]+ic*self.unit[5]-Q*beta_A-R*dW0/W0
        common=-(Q/W0)[:,None]*(self.spline(v,1)/A-beta[:,None]*self.spline(v))
        common-=(R/W0)[:,None]*self.spline(v)
        C=sp.hstack([sp.csr_matrix(first[:,None]),sp.csr_matrix(common),M,scalar],format="csr")
        matrices.append(p.weighted(C,-rate*scale))
    rate=cfg["norm"]
    values.append(rate*(Q/W0-1))
    if jac:
        M=self.g.assemble({1:mul(-2*q1/W0,grad),2:mul(-2*q2/W0,grad)},None,None)[:,self.ids]
        scalar=p.weighted(self.ops[1],2*q1/W0)+p.weighted(self.ops[2],2*q2/W0)
        scalar-=p.weighted(self.ops[0],Q*W1/(W0*W0))
        first=(2*q1*self.unit[1]+2*q2*self.unit[2])/W0-Q*(dW0+W1*self.unit[0])/(W0*W0)
        common=-(Q/(W0*W0))[:,None]*self.spline(v)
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
    p.log("CURL_NORM_DERIVATIVE",rows=rows)
    good=[r for r in rows if "curl" in r]
    if not good or min(r["curl"] for r in good)>2.e-5 or min(r["relative_norm"] for r in good)>2.e-5:
        raise ValueError("actual curl derivative audit failed")
