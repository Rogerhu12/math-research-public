"""Finite Cartesian single-resonance static continuation on a whole sphere.
The design control changes one actual reference at each stroke; each solved
state is independently evaluated against its own frozen full metric.
"""
import json,os
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebvander,chebder,chebval
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares


def bump(x):
    y=np.clip(x-3,0,1)
    return (4*y*(1-y))**4

class Physical:
    def __init__(self,B,L):
        self.B,self.L=B,L;self.cache={}
    def build(self,alpha):
        if alpha in self.cache:return self.cache[alpha]
        B,L=self.B,self.L;A=B*B+B/2
        def rhs(x,v):
            Q=A/np.cosh(x)**2-B*B+alpha*bump(x)
            g,gp,gc,gcp=v
            return gp,-Q*g,gcp,-Q*gc-bump(x)*g
        vals=[1.,0.,0.,0.];segs=[]
        for lo,hi in ((0.,3.),(3.,4.),(4.,120.)):
            o=solve_ivp(rhs,(lo,hi),vals,dense_output=True,method="DOP853",
                        rtol=1.5e-11,atol=3e-13)
            if not o.success:raise ValueError(o.message)
            segs.append(o.sol);vals=o.y[:,-1]
        if len(self.cache)>16:self.cache.clear()
        self.cache[alpha]=segs;return segs
    def values(self,alpha,theta):
        x=np.arctanh(np.sin(theta))/self.B;rhos=np.cos(theta)
        mats=np.zeros((4,len(x)))
        for sol,mask in zip(self.build(alpha),(x<3,(x>=3)&(x<4),x>=4)):
            if np.any(mask):mats[:,mask]=sol(x[mask])
        g,gp,gc,gcp=mats
        if np.min(g)<=.25:raise ValueError("actual radius guard")
        xt=1/(self.B*rhos)
        r=1/g;rc=-gc/g**2
        rt=-gp*xt/g**2
        rtc=(-gcp/g**2+2*gp*gc/g**3)*xt
        zt=self.L*r*r*xt;ztc=2*self.L*r*rc*xt
        return x,r,rc,rt,rtc,zt,ztc


class Space:
    def __init__(self,physical,nrad,nharm,nt,nq,hold=False):
        self.geo=physical
        u=(np.arange(nt)+(.277 if hold else .5))/nt
        self.theta=u*np.pi/2
        self.q=(np.arange(nq)+(.387 if hold else .172))*2*np.pi/nq
        theta=self.theta;co=np.cos(theta);sn=np.sin(theta);y=2*sn**2-1
        pol=chebvander(y,nrad-1)
        dpol=np.stack([chebval(y,chebder(np.eye(nrad)[i])) for i in range(nrad)],axis=1)
        dpol*= (4*sn*co)[:,None]
        self.coefficients=[];self.labels=[]
        for m in range(0,2*nharm+1,2):
            specs=[("h",1+m)]
            if m:specs.append(("h",1-m))
            specs.append(("z",m))
            for kind,j in specs:
                a=abs(j)
                if kind=="h":
                    weight=co**a;dw=-a*sn*co**(a-1)
                else:
                    weight=sn*co**a
                    dw=co**(a+1)-(a*sn**2*co**(a-1) if a else 0)
                for i in range(nrad):
                    self.labels.append((kind,j,i))
                    self.coefficients.append((weight*pol[:,i],dw*pol[:,i]+weight*dpol[:,i]))
        K=len(self.labels);nv=nt*nq
        self.Dt=np.zeros((nv,3,K));self.Dq=np.zeros((nv,3,K));self.waist=np.zeros(K)
        self.at0=np.zeros(K);self.atquarter=np.zeros(K)
        for k,((kind,j,i),(v,vt)) in enumerate(zip(self.labels,self.coefficients)):
            ang=j-1 if kind=="h" else j
            c=np.cos(ang*self.q);t=np.sin(ang*self.q)
            if kind=="h":
                self.Dt[:,0,k]=(vt[:,None]*c).ravel();self.Dt[:,1,k]=(vt[:,None]*t).ravel()
                self.Dq[:,0,k]=(-j*v[:,None]*t).ravel();self.Dq[:,1,k]=(j*v[:,None]*c).ravel()
                self.at0[k]=(-1)**i
                self.atquarter[k]=(-1)**i*np.cos(ang*np.pi/2)
                if j in (3,-1):self.waist[k]=(-1)**i
            else:
                self.Dt[:,2,k]=(vt[:,None]*c).ravel()
                self.Dq[:,2,k]=(-j*v[:,None]*t).ravel()
        self.nt,self.nq,self.K=nt,nq,K
    def first(self):
        geo=self.geo;B=geo.B
        x,r,rc,rt,rtc,zt,ztc=geo.values(0.,self.theta)
        f=(1/np.cosh(x))**(2*B)
        a=r*f
        at=rt*f-2*r*f*np.tanh(x)/np.cos(self.theta)
        v=(-r*at/zt-3*rt*a/zt)/4
        ret=np.zeros(self.K)
        for spec,target in ((("h",3),a/4),(("h",-1),3*a/4),(("z",2),v)):
            ix=[k for k,lab in enumerate(self.labels) if lab[:2]==spec]
            basis=np.stack([self.coefficients[k][0] for k in ix],axis=1)
            ret[ix]=np.linalg.lstsq(basis,target,rcond=1e-13)[0]
        return ret/(self.waist@ret)
    def raw(self,b,alpha,jac=False):
        _,r,rc,rt,rtc,zt,ztc=self.geo.values(alpha,self.theta)
        Q=self.nq
        def wide(a):return np.repeat(a,Q)
        x=wide(rt);z=wide(zt);r=wide(r);xc=wide(rtc);zc=wide(ztc);rc=wide(rc)
        e=x*x+z*z;ep=2*(x*xc+z*zc);d=np.sqrt(e)*r
        ut=self.Dt@b;uq=self.Dq@b
        S,T=ut.copy(),uq.copy();S[:,0]+=x;S[:,2]+=z;T[:,1]+=r
        E=(np.sum(ut*ut,axis=1)+2*(x*ut[:,0]+z*ut[:,2]))/e
        M=(np.sum(ut*uq,axis=1)+x*uq[:,0]+z*uq[:,2]+r*ut[:,1])/d
        G=(np.sum(uq*uq,axis=1)+2*r*uq[:,1])/(r*r)
        if not jac:return np.stack((E,M,G))
        apply=lambda f,u:np.einsum("vi,vik->vk",f,u)
        JE=2*apply(S,self.Dt)/e[:,None]
        JM=(apply(S,self.Dq)+apply(T,self.Dt))/d[:,None]
        JG=2*apply(T,self.Dq)/(r*r)[:,None]
        rest=np.stack((2*(xc*ut[:,0]+zc*ut[:,2])/e-E*ep/e,
                       (xc*uq[:,0]+zc*uq[:,2]+rc*ut[:,1])/d-M*(ep/(2*e)+rc/r),
                       2*rc*uq[:,1]/(r*r)-2*rc*G/r))
        return np.column_stack((np.concatenate((JE,JM,JG)),rest.ravel()))


def main():
    name=os.environ["SCIENCE_INPUT"]
    B,L=(1/6,.23) if name=="analytic" else (.4,.32)
    geo=Physical(B,L)
    settings=((5,2,22,20),(7,3,30,28),(9,4,38,36))
    times=(.005,.02,.06,.12,.2,.3,.45,.60)
    result=dict(input=name,B=B,L=L,stages=[])
    previous=None
    for n,h,nt,nq in settings:
        fit=Space(geo,n,h,nt,nq)
        check=Space(geo,n,h,2*nt+1,2*nq+3,True)
        first=fit.first();start=np.r_[times[0]*first,0.]
        prev_e=times[0];rows=[]
        for j,eps in enumerate(times):
            if previous is not None:
                old=previous[j]
                mapped={tuple(key):v for key,v in zip(old["labels"],old["coeff"])}
                start=np.r_[[mapped.get(l,0.) for l in fit.labels],old["alpha"]]
            elif j:start[:-1]+=(eps-prev_e)*first
            w=np.sqrt(nt*nq)*2
            def fun(v):return np.r_[fit.raw(v[:-1],v[-1]).ravel(),w*(fit.waist@v[:-1]-eps)]
            def jac(v):return np.vstack((fit.raw(v[:-1],v[-1],True),np.r_[w*fit.waist,0]))
            bounds=(np.r_[np.full(fit.K,-4.),-.10],np.r_[np.full(fit.K,4.),.10])
            try:
                s=least_squares(fun,start,jac=jac,bounds=bounds,xtol=2e-11,
                                ftol=2e-11,gtol=1e-12,max_nfev=65,x_scale="jac")
                start=s.x
                g=check.raw(start[:-1],start[-1]);hold=np.max(abs(g),axis=1)
                row=dict(eps=eps,alpha=start[-1],gram=hold.tolist(),
                         training=float(np.max(abs(fit.raw(start[:-1],start[-1])))),
                         waist=float(fit.waist@start[:-1]),
                         phase_mark=float(abs((fit.at0-fit.atquarter)@start[:-1])),
                         nfev=s.nfev,status=s.status,
                         coeff=start[:-1].tolist(),labels=fit.labels)
                print("STATIC_PHYSICAL",name,n,h,eps,start[-1],hold.tolist(),
                      row["waist"],row["phase_mark"],s.nfev,s.status,flush=True)
            except (ValueError,RuntimeError,ArithmeticError,np.linalg.LinAlgError) as exc:
                row=dict(eps=eps,alpha=float(start[-1]),guard=repr(exc),
                         coeff=start[:-1].tolist(),labels=fit.labels)
                print("STATIC_GUARD",name,n,eps,repr(exc),flush=True)
            rows.append(row);prev_e=eps
            Path("static.json").write_text(json.dumps({**result,"partial":rows},allow_nan=False)+"\n")
        result["stages"].append(rows);previous=rows
    # Freeze each actual third-stage alpha, including its residual. This
    # last higher-dimensional solve cannot redesign the metric or stroke.
    fit=Space(geo,11,5,45,44);check=Space(geo,11,5,84,87,True)
    audit=[]
    for old in previous:
        eps,alpha=old["eps"],old["alpha"]
        mapped={tuple(key):v for key,v in zip(old["labels"],old["coeff"])}
        init=np.array([mapped.get(l,0.) for l in fit.labels])
        w=2*np.sqrt(45*44)
        def fun(v):return np.r_[fit.raw(v,alpha).ravel(),w*(fit.waist@v-eps)]
        def jac(v):return np.vstack((fit.raw(v,alpha,True)[:,:-1],w*fit.waist))
        try:
            sol=least_squares(fun,init,jac=jac,xtol=3e-11,ftol=3e-11,
                              gtol=1e-12,max_nfev=55,x_scale="jac")
            g=check.raw(sol.x,alpha)
            row=dict(eps=eps,alpha=alpha,gram=np.max(abs(g),axis=1).tolist(),
                     waist=float(fit.waist@sol.x),
                     phase_mark=float(abs((fit.at0-fit.atquarter)@sol.x)),
                     coeff=sol.x.tolist(),labels=fit.labels,
                     nfev=sol.nfev,status=sol.status)
            print("STATIC_FIXED_METRIC",name,eps,alpha,row["gram"],row["waist"],
                  row["phase_mark"],sol.nfev,flush=True)
        except (ValueError,RuntimeError,ArithmeticError,np.linalg.LinAlgError) as exc:
            row=dict(eps=eps,alpha=alpha,guard=repr(exc))
        audit.append(row)
        result["frozen"]=audit
        Path("static.json").write_text(json.dumps(result,allow_nan=False)+"\n")
if __name__=="__main__":main()
