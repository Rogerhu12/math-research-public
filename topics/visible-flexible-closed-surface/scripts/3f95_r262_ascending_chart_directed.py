"""Outward-rounded angular change of variables of a fixed crown on an original material box."""
import hashlib
import json
from fractions import Fraction as Q
import numpy as np
from mpmath import iv


class Chart:
    def __init__(self,core,path,digest,field,coefficient,base_sha,target,nu):
        self.c=core;self.F=core.F
        if core.F.sha(path)!=digest:raise ValueError("Different literal chart archive")
        with np.load(path,allow_pickle=False) as z:
            b=z["normalized_angular_coefficients"].copy()
            n,m=map(int,z["space"])
            if ((str(z["physical_field"]),str(z["physical_coefficient"]),str(z["base_field"]),str(z["target"]))
                    !=(field,coefficient,base_sha,target) or str(z["representation"])!="ascending-inverse-angle-v1"
                    or b.dtype!=np.dtype("float64") or b.shape!=(n-1,m) or n not in (8,16,32) or not 1<=m<=32
                    or not np.isfinite(b).all() or float(z["length"])!=float(core.L)):
                raise ValueError("Different complete physical field, target or chart space")
            csha=hashlib.sha256(np.asarray(b,dtype="<f8").tobytes()).hexdigest()
            if csha!=str(z["chart_coefficient"]):raise ValueError("Different chart coefficients")
        bound=max(sum((abs(Q.from_float(float(v))) for v in row),Q(0)) for row in b)
        if not bound<1:raise ArithmeticError("Global material Jacobian positivity was not established")
        self.n=n;self.m=m;self.jacobian_lower=core.base.box(1-bound)[0]
        self.identity=dict(archive=digest,coefficient=csha,underlying=field,base=base_sha,target=target,
                           shape=[n,m],normalized_row_l1=[bound.numerator,bound.denominator])
        # The radial slot holds just c_m, never its rotating-frame Cartesian derivatives.
        fake=np.zeros((n-1,3*m+2));fake[:,2::3]=b
        tables=core.spline_tables(fake.ravel(),(n,m))
        self.radial=[(lo[:,:,0,1:],hi[:,:,0,1:]) for lo,hi in tables]
        if len(self.radial)!=n:raise ValueError("Missing chart knot spans")
        k=np.arange(1,m+1,dtype=int);idx=(k[:,None]*(2*np.arange(nu)[None,:]+1))%(4*nu)
        a=[core.F.ivbox(iv.sin(iv.pi*j/(2*nu))) for j in range(4*nu)]
        sine=np.asarray(a);cosine=sine[(np.arange(4*nu)+nu)%(4*nu)]
        delta=np.asarray([core.F.ivbox(iv.pi*int(v)/(2*nu))[1] for v in k])[:,None]
        self.trig={}
        for j,v in enumerate((sine,cosine)):
            q=v[idx];center=(q[...,0],q[...,1])
            self.trig[j,True]=center
            lo,hi=core.base.grow(center,delta)
            self.trig[j,False]=(np.maximum(-1.,lo),np.minimum(1.,hi))

    def chart_bounds(self,l,h,center):
        c=self.c;F=c.F;n=self.n
        i=min(int(l*n),n-1);a=l*n-i;b=h*n
        if a<0 or a+b>1:raise ArithmeticError("Chart interval crossed a knot")
        control=self.radial[i]
        if not b:
            v=c.evaluate_control(control,a)
        else:
            level=b.denominator.bit_length()-1
            if b!=Q(1,1<<level) or (a/b).denominator!=1:raise ValueError("Expected a dyadic chart box")
            for j in range(level-1,-1,-1):control=c.split(control)[(int(a/b)>>j)&1]
            v=control
        coef=(np.min(v[0],axis=0),np.max(v[1],axis=0));sine=self.trig[0,center];cosine=self.trig[1,center]
        def jet(order,phase,multipliers):
            ans=F.pt(0.)
            for k,mul in enumerate(multipliers):
                bcoef=(coef[0][order,k],coef[1][order,k])
                trig=(phase[0][k],phase[1][k])
                ans=F.add(ans,F.mul(F.mul(bcoef,c.base.box(mul)),trig))
            return ans
        k=[Q(3*j) for j in range(1,self.m+1)]
        inv=[1/v for v in k];one=[Q(1)]*len(k)
        A=jet(1,sine,inv);B=F.add(F.pt(1.),jet(0,cosine,one))
        B=(np.maximum(B[0],self.jacobian_lower),B[1])
        if np.min(B[1]-B[0])<0 or np.min(B[0])<=0:raise ArithmeticError("Local interval division by an unverified angular Jacobian")
        return A,B,jet(2,sine,inv),jet(1,cosine,one),jet(0,sine,[-v for v in k])

    def transform(self,original,l,h,center=False):
        # The two mixed derivatives below are with respect to the ORIGINAL material
        # parameters of the closed proof cell. They are generally different.
        F=self.F;A,B,Ass,Asu,Buu=self.chart_bounds(l,h,center)
        beta=F.div(F.pt(1.),B);alpha=F.mul(A,beta)
        alpha_s=F.mul(beta,F.sub(Ass,F.mul(alpha,Asu)))
        alpha_u=F.mul(beta,F.sub(Asu,F.mul(alpha,Buu)))
        beta_s=F.mul(F.pt(-1.),F.mul(F.mul(beta,beta),Asu))
        beta_u=F.mul(F.pt(-1.),F.mul(F.mul(beta,beta),Buu))
        V,U,Pss,Psu,Puu=(original[k] for k in ((1,0),(0,1),(2,0),(1,1),(0,2)))
        def scale(a,v):return [F.mul(a,q) for q in v]
        def sub(a,b):return [F.sub(x,y) for x,y in zip(a,b,strict=True)]
        def add(a,b):return [F.add(x,y) for x,y in zip(a,b,strict=True)]
        return {(0,0):original[0,0],(1,0):sub(V,scale(alpha,U)),(0,1):scale(beta,U),
                (2,0):sub(sub(Pss,scale(alpha,Psu)),scale(alpha_s,U)),
                (1,1):add(scale(beta,Psu),scale(beta_s,U)),
                "angular_V":sub(sub(Psu,scale(alpha,Puu)),scale(alpha_u,U)),
                (0,2):add(scale(beta,Puu),scale(beta_u,U))}


def fixture(core,spans=8,nu=64):
    """Compare the exact radial/trigonometric enclosure with independent nonzero scalar jets."""
    import tempfile
    from pathlib import Path
    from scipy.interpolate import BSpline
    m=3
    coeff=np.array([[(-1.)**(i+j)*(i+2*j+1)/2048 for j in range(m)] for i in range(spans-1)])
    knots=np.r_[np.zeros(6),np.arange(1,spans)/spans,np.ones(6)]
    full=np.vstack((np.zeros((3,m)),coeff,np.zeros((3,m))))
    fun=BSpline(knots,full,5)
    k=3*np.arange(1,m+1);L=float(core.L)
    def chart_at(s,u):
        h=fun(s/L);hs=fun(s/L,nu=1)/L;hss=fun(s/L,nu=2)/L**2
        si=np.sin(k*u);co=np.cos(k*u)
        return np.array([hs@(si/k),1+h@co,hss@(si/k),hs@co,-h@(k*si)])
    def source_at(s,u):
        return {(0,0):np.array([s*s+.3*np.cos(u),s*np.sin(u),np.sin(2*u)+s**3]),
                (1,0):np.array([2*s,np.sin(u),3*s*s]),
                (0,1):np.array([-.3*np.sin(u),s*np.cos(u),2*np.cos(2*u)]),
                (2,0):np.array([2.,0.,6*s]),(1,1):np.array([0.,np.cos(u),0.]),
                (0,2):np.array([-.3*np.cos(u),-s*np.sin(u),-4*np.sin(2*u)])}
    def new_at(s,u):
        A,B,*_=chart_at(s,u);j=source_at(s,u);u1=j[0,1]/B
        return np.stack((j[1,0]-A*u1,u1))
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/"nonzero.npz";H=lambda v:hashlib.sha256(v).hexdigest()
        np.savez(f,normalized_angular_coefficients=coeff,space=[spans,m],length=L,
                 physical_field="f",base_field="b",physical_coefficient="c",target="g",
                 representation="ascending-inverse-angle-v1",chart_coefficient=H(coeff.astype("<f8").tobytes()))
        chart=Chart(core,f,core.F.sha(f),"f","c","b","g",nu)
        worst=gap=0.;checks=0
        for j in (1,8,29,47,62):
            t=Q(2*j+1,128);s=float(t)*L;w=chart.chart_bounds(Q(j,64),Q(1,64),False)
            for index in (0,5,21,47,63):
                u=np.pi*(2*index+1)/(6*nu)
                for offset in (-.9,0.,.9):
                    exact=chart_at(s+offset*L/128,u+offset*np.pi/(6*nu))
                    for (lo,hi),v in zip(w,exact,strict=True):
                        worst=max(worst,float(lo[index]-v),float(v-hi[index]));checks+=1
                old={a:[core.F.pt(x) for x in v] for a,v in source_at(s,u).items()}
                jn=chart.transform(old,t,Q(0),True);eps=2e-6
                ds=(new_at(s+eps,u)-new_at(s-eps,u))/(2*eps)
                du=(new_at(s,u+eps)-new_at(s,u-eps))/(2*eps)
                for key,want in zip(((2,0),(1,1),"angular_V",(0,2)),(*ds,*du),strict=True):
                    value=np.array([(a[index]+b[index])/2 for a,b in jn[key]])
                    gap=max(gap,float(np.max(abs(value-want))))
        if checks!=375 or worst>2e-13 or gap>2e-7:raise ArithmeticError(("Changed chart derivative fixture",checks,worst,gap))
        return dict(scalar_enclosure_comparisons=checks,maximum_escape=worst,nonzero_chain_rule_fd_error=gap)
