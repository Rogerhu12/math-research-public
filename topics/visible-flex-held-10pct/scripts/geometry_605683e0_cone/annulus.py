"""Enclose the q20 ruled collar for all angles and all radii of an annulus."""
import argparse,hashlib,json,sys
from pathlib import Path
import numpy as np
import mpmath as mp
from laurent import run as cancellations
from cauchy import FIXED, TENSOR, physical_material
import gzip

def prove(tensor,material,N,radii,base):
    sys.path.insert(0,str(base/'resume_closed'))
    from interval_tail_metric import exact,add,sub,neg,mul,scale,div,square,sqrt,dn,up
    from interval_geometry_kernel import hermite_bernstein
    def point(x,err=0): return dn(float(x)-err),up(float(x)+err)
    def lm(a):return float(np.min(a[0]))
    def um(a):return float(np.max(a[1]))
    def ab(a):return float(max(np.max(np.abs(a[0])),np.max(np.abs(a[1]))))
    def dot(x,y):return add(add(mul(x[0],y[0]),mul(x[1],y[1])),mul(x[2],y[2]))
    def length(x):
        sq=add(add(square(x[0]),square(x[1])),square(x[2]));return sqrt((np.maximum(0,sq[0]),sq[1]))
    def cross(x,y):return [sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3]))for i in range(3)]
    def vadd(x,y):return [add(a,b)for a,b in zip(x,y)]
    def vsub(x,y):return [sub(a,b)for a,b in zip(x,y)]
    def mult(x,k):return [mul(a,k)for a in x]
    def divide(x,k):return [div(a,k)for a in x]
    def unit(x,xp):
        l=length(x);z=divide(x,l)
        return z,divide(vsub(xp,mult(z,dot(z,xp))),l)
    f=tensor['jets'];odd=tensor['odd'];even=np.r_[0,tensor['even']]
    mp.iv.dps=50
    # Use the pi/4 symmetries to reduce the interval-trig table and exact
    # modular midpoint arithmetic. Every closed interval lies within halfstep
    # of that midpoint; sin and cos are 1-Lipschitz.
    den=4*N; full=2*den
    cosine={};lower=np.empty(full);upper=np.empty(full)
    for j in range(full):
        p=min(j,full-j)
        sg=1
        if p>den//2:p=den-p;sg=-1
        if p not in cosine:
            z=mp.iv.cos(mp.iv.pi*p/den);cosine[p]=(dn(float(z.a)),up(float(z.b)))
        a,b=cosine[p];lower[j],upper[j]=(a,b)if sg==1 else(-b,-a)
    idx=2*np.arange(N,dtype=int)+1
    half=point(float(mp.pi),1e-15)
    half=div(half,exact(den))
    def harmonic(k,t,sine):
        indices=(idx*k+den//2*(t-int(sine)))%full
        rad=scale(half,k)[1]
        return dn(lower[indices]-rad),up(upper[indices]+rad)
    def series(c,ks,p,sine):
        z=exact(np.zeros(N))
        for a,k in zip(c,ks):
            k=int(k);b=scale(exact(a),k**p)
            z=add(z,mul(b,harmonic(k,p,sine)))
        return z
    def jet(m,k):
        co=f[m,:,1591]
        return [series(co[:32],odd,k,False),series(co[32:64],odd,k,True),series(co[64:],even,k,False)]
    q,qp,qpp,q3=[jet(0,k)for k in range(4)]
    v,vp,vpp=[jet(1,k)for k in range(3)]
    T,Tp=unit(qp,qpp);raw=cross(qp,v);rawp=vadd(cross(qpp,v),cross(qp,vp))
    rawpp=vadd(vadd(cross(q3,v),mult(cross(qpp,vp),exact(2))),cross(qp,vpp))
    n,np1=unit(raw,rawp);m=cross(n,T);mp1=vadd(cross(np1,T),cross(n,Tp))
    j=cross(raw,rawp);jp=cross(raw,rawpp)
    d,dp=unit(j,jp)
    c=dot(m,d)
    if um(c)<0:d=[neg(z)for z in d];dp=[neg(z)for z in dp];c=dot(m,d)
    assert lm(c)>0
    t=dot(T,d);tp=add(dot(Tp,d),dot(T,dp));cp=add(dot(mp1,d),dot(m,dp))
    omega=sub(mul(c,tp),mul(t,cp))
    w=point(material['w'],1e-14);r0=point(material['r0'],1e-14);e=point(material['E0'],1e-14)
    strip=sqrt(add(exact(1),square(w)));R0=mul(r0,strip)
    rho=sub(exact(1),mul(e,harmonic(2,0,False)))
    a=mul(r0,rho);ap=div(rho,strip)
    err=cancellations(tensor,material)
    lens=point(err['speed_abs'],1e-19)
    turn=point(err['kg_scaled_abs'],1e-19)
    result={'boxes_first_quadrant':N,'physical_material':material,'exact_cancellation':err,
       'axis_support_lower_bound':lm(dot(q,n)),'nz_lower':lm(n[2]),'rays':{}}
    for r in radii:
        R=mul(point(r),strip);disc=sub(square(R),square(mul(R0,t)))
        if lm(disc)<=0:result['rays'][r]={'error':'disc boxes'};continue
        vmax=sub(mul(R0,c),sqrt(disc))[1]
        vbox=(np.zeros(N),vmax);assert np.all(vmax>=0)
        # dyadic source endpoint, signed chart area; along each ray it is affine.
        By=add(mul(a,c),mul(vbox,sub(omega,ap)))
        db=add(lens,mul(vbox,turn))
        Bx=sub(By,db)
        if lm(Bx)<=0:result['rays'][r]={'error':'area boxes','min_by':lm(By)};continue
        # |F_s·d-P_s·d|<=|speed-a|, |B_X-B_Y|<=|speed-a|+v|k-ap|.
        Berr=div(sqrt(add(square(lens),square(db))),By)
        strain=add(scale(Berr,2),square(Berr))
        curv=div(length(np1),Bx)
        result['rays'][r]=dict(max_travel=um(vbox),target_area_min=lm(By),spatial_area_min=lm(Bx),
              metric_relative_upper=um(strain),abs_principal_curvature_upper=um(curv),
              projected_radius_cut_min=lm(sqrt(add(square(q[0]),square(q[1])))),
              cut_height_lower=lm(q[2]),cut_height_upper=um(q[2]))
    # Taylor coefficients in the original source angle; stores f, f', f''/2.
    class JJ:
        def __init__(self,x):self.c=x
        def __add__(self,z):
            z=cv(z);return JJ([add(x,y) for x,y in zip(self.c,z.c)])
        __radd__=__add__
        def __neg__(self):return JJ([neg(x) for x in self.c])
        def __sub__(self,z):return self+-cv(z)
        def __rsub__(self,z):return cv(z)+-self
        def __mul__(self,z):
            z=cv(z);a=self.c;b=z.c
            return JJ([mul(a[0],b[0]),add(mul(a[0],b[1]),mul(a[1],b[0])),
                   add(add(mul(a[0],b[2]),mul(a[1],b[1])),mul(a[2],b[0]))])
        __rmul__=__mul__
        def __truediv__(self,z):
            a=self.c;b=cv(z).c;y0=div(a[0],b[0]);y1=div(sub(a[1],mul(y0,b[1])),b[0])
            return JJ([y0,y1,div(sub(sub(a[2],mul(y0,b[2])),mul(y1,b[1])),b[0])])
        def root(self):
            a,b,g=self.c;y=sqrt(a);v=div(b,scale(y,2))
            return JJ([y,v,div(sub(g,square(v)),scale(y,2))])
    zero=exact(np.zeros(N))
    def cv(z):
        if isinstance(z,JJ):return z
        return JJ([z if isinstance(z,tuple) else exact(z),zero,zero])
    def jd(x,y):return sum((a*b for a,b in zip(x,y)),cv(0))
    def jc(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3]for i in range(3)]
    def jv(x,y):return [a+b for a,b in zip(x,y)]
    def jscale(x,f):return [a*f for a in x]
    def dif(x,y):return [a-b for a,b in zip(x,y)]
    def jetangle(p,k):
        j,l,b=[jet(p,k+i)for i in range(3)]
        return [JJ([a,u,scale(v,.5)]) for a,u,v in zip(j,l,b)]
    def junit(x,xp):
        ll=jd(x,x).root();d=[a/ll for a in x];lp=jd(d,xp)
        return d,[(b-a*lp)/ll for a,b in zip(d,xp)]
    U,U2,U3=[jetangle(0,k)for k in [1,2,3]]
    V,Vp,Vpp=[jetangle(1,k)for k in [0,1,2]]
    Vss=jetangle(2,0)
    Tj,Tpj=junit(U,U2)
    R=jc(U,V);Rp=jv(jc(U2,V),jc(U,Vp));Rpp=jv(jv(jc(U3,V),jscale(jc(U2,Vp),2)),jc(U,Vpp))
    nj,npj=junit(R,Rp);mj=jc(nj,Tj);mpj=jv(jc(npj,Tj),jc(nj,Tpj))
    dj,dpj=junit(jc(R,Rp),jc(R,Rpp))
    if um(jd(mj,dj).c[0])<0:dj=jscale(dj,-1);dpj=jscale(dpj,-1)
    cj=jd(mj,dj);tj=jd(Tj,dj)
    assert lm(cj.c[0])>.7
    cpj=jd(mpj,dj)+jd(mj,dpj);tpj=jd(Tpj,dj)+jd(Tj,dpj)
    def trigj(p,sine):
        return JJ([scale(harmonic(2,p+i,sine),2**(p+i)/(2 if i==2 else 1)) for i in range(3)])
    cj2=trigj(0,False);sj2=trigj(0,True)
    ej=cv(e);rj=cv(r0);sj=cv(strip);rhoj=1-ej*cj2;aj=rj*rhoj;apj=rhoj/sj
    appj=2*ej*sj2/sj;Rj=rj*sj
    ts=-.5*cv(point(material['E1'],1e-14))*sj2;tss=-.5*cv(point(material['E2'],1e-14))*sj2
    rsj=cv(point(material['rs'],1e-14));vsj=-sj*rsj/cj;usj=(rj*ts-vsj*tj)/aj
    assert ab(usj.c[0])<5 and ab((rj*ts).c[0])<.01
    Fsj=jv(jscale(U,usj),jscale(dj,vsj))
    y0=-rj*ts*ts/sj # r_ss vanishes identically on the plateau
    y1=2*rsj*ts+rj*tss
    p0=-Rj*apj*apj;p1=Rj*appj
    d0=-cpj-tj*apj;d1=tpj-cj*apj
    b0=y0-p0*usj*usj-2*d0*usj*vsj;b1=y1-p1*usj*usj-2*d1*usj*vsj
    vssj=-b0/cj;ussj=(b1-vssj*tj)/aj
    Fssj=jv(jv(jscale(U2,usj*usj),jscale(dpj,2*usj*vsj)),jv(jscale(U,ussj),jscale(dj,vssj)))
    err1=dif(Fsj,V);err2=dif(Fssj,Vss)
    def jabs(z,k):return um(length([scale(a.c[k],2 if k==2 else 1) for a in z]))
    d1=[err['seam_D1_abs'],jabs(err1,1),jabs(err1,2)];d2=[jabs(err2,i)for i in range(3)]
    halfwidth=2**-20
    # Bernstein bounds for the endpoint-vanishing cardinal derivative and
    # acceleration functions. Native |C_s|, |C_psi|, |C_ss|, |C_spsi|, |C_psipsi|.
    gamma=[2*d1[0]+.25*halfwidth*d2[0], .4*halfwidth*d1[1]+.05*halfwidth**2*d2[1],
           12/halfwidth*d1[0]+2*d2[0], 2*d1[1]+.25*halfwidth*d2[1],
           .4*halfwidth*d1[2]+.05*halfwidth**2*d2[2]]
    # The width lies in one original tensor span and on the plateau. R126
    # supplies the full old surface's strain, R11 its support, K and radius.
    # Cheap coefficient triangle bounds enclose the Cartesian Hessian on
    # that genuine span and do not differentiate ambient normal fields.
    assert tensor['knots'][1591]-tensor['knots'][1590]>halfwidth
    coords=[(0,32,odd),(32,64,odd),(64,89,even)]
    def hessian_bound(radial,angular):
        lo,hi=hermite_bernstein(tensor['knots'][1590:1592],tensor['jets'][:,:,1590:1592],radial)
        coeff=np.max(np.maximum(abs(lo),abs(hi)),axis=(0,2))
        per=[]
        for l,h,fr in coords:
            per.append(sum(float(np.nextafter(coeff[i],np.inf))*int(k)**angular for i,k in zip(range(l,h),fr)))
        return float(up(np.linalg.norm(per)*(1+1e-12)+1e-12))
    old_native_hessian=[hessian_bound(2,0),hessian_bound(1,1),hessian_bound(0,2)]
    # rho>.999, |theta_s|<.001, r>.346, lambda>.999. The unique physical
    # g-orthonormal meridian/longitude frame is (d_s-theta_s/rho*d_psi)/lambda,
    # d_psi/(r*rho). Using slightly larger coefficients absorbs rounding.
    # Theta_s and rho over this tiny width are independently bounded in main.
    a,b,t0=1.002,.0011,2.90
    deriv_norm=up(np.hypot(a*gamma[0]+b*gamma[1],t0*gamma[1])*(1+1e-12)+1e-15)
    def normh(v):
        ss,st,tt=v
        Hss=a*a*ss+2*a*b*st+b*b*tt;Hst=t0*(a*st+b*tt);Htt=t0*t0*tt
        return up(max(Hss+Hst,Hst+Htt)*(1+1e-12)+1e-12)
    hess_err=normh(gamma[2:]);old_hess=normh(old_native_hessian)
    ng=4.1*deriv_norm;sg=4.645e-8+2.001*deriv_norm+deriv_norm**2
    curvature=(8*(1+4.645e-8)+ng*old_hess+hess_err)/(1-sg)
    pos=.4*halfwidth*d1[0]+.05*halfwidth**2*d2[0]
    result['seam_repair']={'width':halfwidth,'D1_angular_012':d1,'D2_angular_012':d2,
      'native_correction_derivatives':gamma,'old_native_hessian':old_native_hessian,
      'coordinate_differential_correction':float(deriv_norm),'relative_metric_upper':float(up(sg+1e-14)),
      'curvature_upper':float(up(curvature+1e-10)),
      'support_lower':float(dn(.349-1.509*ng-pos-1e-12)),'position_change_upper':float(up(pos+1e-20))}
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ['tensor','fixed','scripts','output']:p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--boxes',type=int,default=16384);p.add_argument('--radii',nargs='+',type=float,default=[.24,.22,.21])
    a=p.parse_args()
    assert hashlib.sha256(a.tensor.read_bytes()).hexdigest()==TENSOR
    assert hashlib.sha256(a.fixed.read_bytes()).hexdigest()==FIXED
    with np.load(a.tensor) as t:
        material=physical_material(json.load(gzip.open(a.fixed,'rt')),float(t['knots'][1591]),float(t['knots'][-1]),a.scripts)
        ans=prove(t,material,a.boxes,a.radii,a.scripts)
    a.output.write_text(json.dumps(ans,indent=2)+'\n')
