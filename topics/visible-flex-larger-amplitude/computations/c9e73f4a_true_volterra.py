"""Measure the exact source oval and cap, form a two-ended Codazzi field, and develop its physical C2 world."""
import numpy as np
from scipy.fft import dct,dst
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline,CubicSpline,CubicHermiteSpline,RectBivariateSpline,PchipInterpolator
from scipy.linalg import null_space
from scipy.signal import resample
from numpy.polynomial import Polynomial
from c9e73f4a_native_mixed_donor import NativeDonor,basis
from c9e73f4a_conformal_exchange import transfer

def integ(f,s):return cumulative_simpson(f,x=s,axis=0,initial=0.)
def dot(a,b):return np.sum(a*b,axis=-1)
def box(x):
    x=np.clip(x,0,1)
    return x**3*(10-15*x+6*x*x)
def parity(f):
    a=dct(f,type=1,axis=-1)/(f.shape[-1]-1);a[...,0]*=.5;a[...,-1]*=.5;return a
def odd(f):
    a=np.zeros_like(f);a[...,1:-1]=dst(f[...,1:-1],type=1,axis=-1)/(f.shape[-1]-1);return a

class Waist:
    def __init__(self,g,ellipse):
        self.g,self.ellipse=g,ellipse
        u=np.linspace(0,2*np.pi,8193);v,a=self.native(u,1),self.native(u,2);w=np.sqrt(dot(v,v))
        self.speed=CubicHermiteSpline(u,w,dot(v,a)/w);self.arc=self.speed.antiderivative()
        self.r0=float(self.arc(2*np.pi)/(2*np.pi));self.inv=PchipInterpolator(self.arc(u),u)
    def native(self,u,j):
        if not self.ellipse:return self.g.at([0.],u,0,j)[:,0].T
        u=u+j*np.pi/2
        return np.stack([0*u,-.594204*np.sin(u),1.112609*np.cos(u)],axis=1)
    def jets(self,q):
        ph=np.mod(q,2*np.pi);u=self.inv(self.r0*ph)
        for _ in range(3):u-=(self.arc(u)-self.r0*ph)/self.speed(u)
        X,V,W=[self.native(u,j) for j in range(3)];w=self.speed(u);d=self.r0/w;dd=-self.r0**2*self.speed(u,1)/w**3
        X[:,0]+=6.3e-7
        return X,V*d[:,None],W*d[:,None]**2+V*dd[:,None]
    def base(self,n):return self.jets(np.arange(n)*2*np.pi/n)

class Body:
    def __init__(self,source,shape,field,state,ellipse=False):
        _,self.g=transfer(source,shape);self.w=Waist(self.g,ellipse);self.r0=self.w.r0;self.rho=self.g.rho;self.cap=self.g.endcap;self.radial_extra=None
        self.mark=.518405 if ellipse else self.g.material_pair()[0]
        d=self.donor=NativeDonor(source,shape,field,state,nt=107,nq=97,levels=323)
        v=np.linspace(0,1,1001);prim=CubicSpline(v,np.exp(d.E(v)/2)).antiderivative();s=prim(1)-prim(v);self.S=s[0];self.inv=PchipInterpolator(s[::-1],v[::-1])
        r=np.exp(d.G(v)/2)/(1+basis(v,d.nr)[0]@d.hg)
        if ellipse:r+=(self.r0-r[-1])*(1-box(s/self.S))
        self.spline=CubicSpline(s[::-1],r[::-1],bc_type=((1,0.),(1,-1.)))
        t=np.unique(np.r_[np.linspace(0,1,205),self.g.conformal_breaks]);u=np.linspace(0,np.pi/2,137)
        T,U=np.meshgrid(t,u,indexing='ij');a=d.at(T,U)
        self.v=RectBivariateSpline(t,u,a['v']);self.th=RectBivariateSpline(t,u,a['theta']);ii=[]
        for k in range(0,len(t),6):
            _,T,U,TT,TU,UU=[j.transpose(1,2,0) for j in self.g.world_jets(t[k:k+6],u)]
            n=np.cross(T,U);n/=np.linalg.norm(n,axis=2)[...,None];ii.append([dot(n,j) for j in (TT,TU,UU)])
        self.II=[RectBivariateSpline(t,u,np.concatenate(c)) for c in zip(*ii)]
    def radial(self,s,order=0):
        s=np.asarray(s);S=self.S
        def blend(X,Y,lo,hi):
            z=np.clip((s-lo)/(hi-lo),0,1);a=box(z);b=30*z*z*(1-z)**2/(hi-lo);c=60*z*(1-z)*(1-2*z)/(hi-lo)**2
            v,p,pp=X;w,q,qq=Y
            return v+a*(w-v),p+a*(q-p)+b*(w-v),pp+a*(qq-pp)+2*b*(q-p)+c*(w-v)
        l=[self.r0*(1+.5*s**4),2*self.r0*s**3,6*self.r0*s*s];m=[self.spline(s,i) for i in range(3)];r=[self.rho+S-s,-np.ones_like(s),np.zeros_like(s)]
        v=blend(blend(l,m,.02,.075),r,S-.055,S-.02)[order]
        return v if self.radial_extra is None else v+self.radial_extra(s,order)
    def warm(self,s,q):
        S,Q=np.meshgrid(s,q,indexing='ij');vg=self.inv(S);t=1-vg;u=Q.copy()
        for _ in range(22):
            v=self.v.ev(t,u);h=self.th.ev(t,u);vt=self.v.ev(t,u,dx=1);vu=self.v.ev(t,u,dy=1);ht=self.th.ev(t,u,dx=1);hu=self.th.ev(t,u,dy=1);d=vt*hu-vu*ht
            dv=vg-v;dh=Q-h
            if max(abs(dv).max(),abs(dh).max())<2e-9:break
            t=np.clip(t+(hu*dv-vu*dh)/d,0,1);u=np.clip(u+(vt*dh-ht*dv)/d,0,np.pi/2)
        if max(abs(dv).max(),abs(dh).max())>1e-5:raise ValueError('warm guide inverse did not settle')
        vs=-np.exp(-self.donor.E(vg)/2);ts=hu*vs/d;us=-ht*vs/d;tq=-vu/d;uq=vt/d
        E,F,G=[a.ev(t,u) for a in self.II];r=self.radial(S)
        form=lambda a,b,c,e:E*a*c+F*(a*e+b*c)+G*b*e
        return r*form(ts,us,ts,us),r*form(ts,us,tq,uq),form(tq,uq,tq,uq)/r
    def ends(self,q):
        X,U,UU=self.w.jets(q);e=np.zeros_like(X);e[:,0]=1;v=U/self.r0;n=np.cross(e,v);p0=dot(n,UU)/self.r0;left=(np.stack([e,v,n],axis=-1),X)
        cc=base_cap(self,self.S,q);X,e,V=cc[:3];v=V/self.rho;n=np.cross(e,v);r=self.rho
        cap=(r*dot(n,cc[3]),r*dot(n,cc[4]),dot(n,cc[5])/r)
        return p0,cap,left,(np.stack((e,v,n),axis=-1),X)

def base_cap(body,s,q):
    r=body.rho+body.S-s;c=np.cos(q);sn=np.sin(q);z=r*c
    d,_,_,a,k=body.cap.values(z);v=np.stack([np.sin(a),0*z,np.cos(a)],axis=-1);b=k[:,None]*np.stack([np.cos(a),0*z,-np.sin(a)],axis=-1)
    ey=np.array([0.,1.,0.]);zs=-c;zq=-r*sn
    return [d.T+np.stack([0*z+body.g.p,-r*sn,z],axis=-1),zs[:,None]*v+sn[:,None]*ey,zq[:,None]*v-r*c[:,None]*ey,
            zs[:,None]**2*b,(zs*zq)[:,None]*b+sn[:,None]*v+c[:,None]*ey,zq[:,None]**2*b-r*c[:,None]*v+r*sn[:,None]*ey]

class Scalar:
    def __init__(self,body,ns=181,angles=96,tail=48,active=7,nrad=18):
        self.body=body;s=self.s=np.linspace(0,body.S,ns);r=self.r=body.radial(s);d=body.radial(s,1)/r;self.rpp=body.radial(s,2);x=s/s[-1]
        k=np.r_[[0.]*3,np.linspace(0,1,nrad),[1.]*3];K=BSpline(k,np.eye(len(k)-4)[:,1:-1],3)(x)
        q=np.linspace(0,np.pi/2,angles+1);p0,cap,*_=body.ends(q);self.endc=np.array([parity(cap[0]),odd(cap[1]),parity(cap[2])]);p0=parity(p0)
        a,b,c=body.warm(s,q);target=[parity(a),odd(b),parity(c)];self.ks=2*np.arange(tail+1);self.C=[];self.W=[];self.ix=[];self.length=0
        H=np.column_stack([box(x),K]);I=integ(H,s);M=integ(d[:,None]*H,s);V=integ(I/r[:,None]**2,s)
        for j,n in enumerate(self.ks):
            B=-n*I;P=M-n*n*V
            base=np.stack([H[:,0]*self.endc[0,j],B[:,0]*self.endc[0,j],P[:,0]*self.endc[0,j]+p0[j]]);D=np.stack([H[:,1:],B[:,1:],P[:,1:]])
            L=D[1+int(n==0):,-1];rhs=self.endc[1+int(n==0):,j]-base[1+int(n==0):,-1];scale=np.linalg.norm(L,axis=1);A=L/scale[:,None]
            part=np.linalg.lstsq(A,rhs/scale,rcond=1e-12)[0];W=D@null_space(A);base+=D@part
            wt=np.array([1/r,1/r**2,1/r]);J=(W*wt[:,:,None]).reshape(-1,W.shape[-1]);b=((np.array([v[:,j] for v in target])-base)*wt).ravel()
            z=np.linalg.lstsq(J,b,rcond=2e-8)[0];self.C.append(base+W@z)
            if j<=active:
                sc=np.maximum(np.linalg.norm(J,axis=0)/np.sqrt(len(s)),.5);self.W.append(W/sc);self.ix.append(slice(self.length,self.length+len(sc)));self.length+=len(sc)
        self.C=np.stack(self.C,axis=-1)
    def fields(self,z):
        f=self.C.copy()
        for n,(W,ix) in enumerate(zip(self.W,self.ix)):f[:,:,n]+=W@z[ix]
        return f
    def values(self,f,q):
        a=self.ks[:,None]*q[None];return f[0]@np.cos(a),f[1]@np.sin(a),f[2]@np.cos(a)
    def audit(self,z,n=321):
        f=self.fields(z);q=np.arange(n)*2*np.pi/n;h,b,p=self.values(f,q);r=self.r[:,None];F=(h*p-b*b/r**2+r*self.rpp[:,None])/r
        p0,cap,*_=self.body.ends(q)
        return dict(scalar_peak=float(abs(F).max()),integral_sup=float(integ(abs(F),self.s)[-1].max()),moments=[float(abs(f[i,-1]-self.endc[i,:len(self.ks)]).max()) for i in (1,2)],
                    real_waist_P_tail=float(abs(p[0]-p0).max()),actual_cap_angular_tail=[float(abs(v[-1]-c).max()) for v,c in zip((h,b,p),cap)]),None

def develop_world(model,z,angles=192,outangles=361,radial_samples=3,mesh_path=None):
    from c9e73f4a_volterra_physical_fit import Directional
    f=Directional(model,angles);o=f.build(z,False);s=model.s;b=model.body;q=f.q
    xl,xr=o['xl'],o['xr'];ol,orr=o['OL'],o['OR'];R=o['rot'];sm=o['mid'];offset=xl[sm,0]-R@xr[sm,0]
    xr=xr@R.T+offset;orr=R@orr;aa=o['h']/model.r[:,None];ex=np.array([1.,0.,0.])
    cl=np.stack([xl-f.Ls0[None]-s[:,None,None]*ex,ol[:,:,:,0]-ex,aa[:,:,None]*ol[:,:,:,2]],axis=1)
    cr=np.stack([xr-f.RX@R.T-offset,orr[:,:,:,0]-np.stack([t[1] for t in f.rc])@R.T,aa[:,:,None]*orr[:,:,:,2]-np.stack([t[3] for t in f.rc])@R.T],axis=1)
    weld=[float(abs(cl[0]).max()),float(abs(cr[-1]).max())];cl[0]=0;cr[-1]=0
    qs=np.arange(outangles)*2*np.pi/outangles;gam,u,uu=b.w.base(outangles);ez=np.broadcast_to(ex,gam.shape);zero=0*gam
    poly=Polynomial([0,1]);H=[1-10*poly**3+15*poly**4-6*poly**5,poly-6*poly**3+8*poly**4-3*poly**5,.5*poly**2*(1-poly)**3]
    def card(arr):
        X=resample(arr,outangles,axis=-2);fc=np.fft.rfft(X,axis=-2);k=np.fft.rfftfreq(outangles,d=1/outangles)[:,None]
        return [X,np.fft.irfft(1j*k*fc,n=outangles,axis=-2),np.fft.irfft(-k*k*fc,n=outangles,axis=-2)]
    lo=.32*s[-1];hi=.72*s[-1];last=[card(cl[0]),card(cr[0])];peak=0.;curv=0.;D=0.;mind=np.inf;supp=[np.inf,-np.inf];rings=[]
    for i in range(len(s)-1):
        dt=s[i+1]-s[i];nex=[card(cl[i+1]),card(cr[i+1])]
        for t in np.linspace(0,1,radial_samples):
            x=s[i]+dt*t;d=np.clip((x-lo)/(hi-lo),0,1);w=box(d);dw=30*d*d*(1-d)**2/(hi-lo);dd=60*d*(1-d)*(1-2*d)/(hi-lo)**2
            jl=[gam+x*ez,ez,u,zero,zero,uu];jr=[y@R.T for y in base_cap(b,x,qs)];jr[0]+=offset
            for n,jets in enumerate((jl,jr)):
                for j,(ds,du) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    jets[j]=jets[j]+sum(dt**(a-ds)*(H[a].deriv(ds)(t)*last[n][du][a]+(-1)**(a+ds)*H[a].deriv(ds)(1-t)*nex[n][du][a]) for a in range(3))
            X,T,U,TT,TU,UU=[a+w*(v-a) for a,v in zip(jl,jr)]
            if mesh_path is not None and (t==0 or (i==len(s)-2 and t==1)):rings.append(X.copy())
            T+=dw*(jr[0]-jl[0]);TT+=2*dw*(jr[1]-jl[1])+dd*(jr[0]-jl[0]);TU+=dw*(jr[2]-jl[2])
            E,F,G=dot(T,T),dot(T,U),dot(U,U);n=np.cross(T,U);det=dot(n,n)
            if np.any(det<=0) or not np.all(np.isfinite(det)):raise ArithmeticError('rank failed in full world')
            n/=np.sqrt(det[:,None]);a,bb,c=dot(n,TT),dot(n,TU),dot(n,UU);me=(G*a-2*F*bb+E*c)/(2*det)
            k=abs(me)+np.sqrt(np.maximum(0,me*me-(a*c-bb*bb)/det));rad=b.radial(x);e=E-1;g=G/rad**2-1;op=.5*(abs(e+g)+np.hypot(e-g,2*F/rad))
            peak=max(peak,float(op.max()));curv=max(curv,float(k.max()));D=max(D,float(2*np.max(np.linalg.norm(X,axis=1))));mind=min(mind,float(det.min()))
            h=dot(X,n);supp=[min(supp[0],float(h.min())),max(supp[1],float(h.max()))]
        last=nex
    cap,nn,ck=b.cap.polar(b.g.p,np.linspace(0,b.rho,65),qs);cap=cap.transpose(1,2,0)@R.T+offset
    D=max(D,2*np.linalg.norm(cap,axis=2).max());curv=max(curv,abs(ck).max())
    if mesh_path is not None:
        center=gam.copy();center[:,0]=0.;upper=np.concatenate(([center],rings,cap[-2::-1]),axis=0)
        lower=upper[:0:-1].copy();lower[:,:,0]*=-1
        np.savez_compressed(mesh_path,world=np.concatenate([lower,upper]),theta=qs,bridge_s=s,radii=model.r,cap_radii=np.linspace(0,b.rho,65),pose_R=R,pose_translation=offset)
    return dict(world_Gram=float(peak),kD=float(curv*D),D_bound_sample=float(D),waist_ratio=float(b.mark/D),support_range=supp,min_area_squared=mind,
                true_end_weld=weld,frame_position_return=float(np.linalg.norm(xr-xl,axis=2).max()),source_angles=angles,
                evaluation_angles=outangles,points_per_interval=radial_samples)
