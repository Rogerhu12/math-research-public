"""Evaluate one smooth spherical support and its parabolic traces on one continuous spatial curve."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline,BPoly
from scipy.integrate import trapezoid
import r940_develop_the_long_chiral_terminal_curve_and_its_free_waist_variations_before_filling_the_complete_polar_cap as hard
from r940_build_a_complete_smooth_positive_cap_from_the_actual_chiral_parabolic_support_cauchy_data import smooth,cutoff,sphere,dot,normalize

PI=np.pi;TAU=2*PI
def mul(a,b):return np.stack([sum(a[i]*b[j-i] for i in range(j+1)) for j in range(len(a))])
def jd(a,b):return mul(a,b).sum(axis=-1,keepdims=True)
def inv(a):
    v=[1/a[0]]
    for j in range(1,len(a)):v.append(-v[0]*sum(a[i]*v[j-i] for i in range(1,j+1)))
    return np.array(v)
def sq(a):
    v=[np.sqrt(a[0])]
    for j in range(1,len(a)):v.append((a[j]-sum(v[i]*v[j-i] for i in range(1,j)))/(2*v[0]))
    return np.array(v)
def norm(a):return sq(jd(a,a))
def unit(a):return mul(a,inv(norm(a)))
def cross(a,b):return np.stack([sum(np.cross(a[i],b[j-i]) for i in range(j+1)) for j in range(len(a))])
def one(a):
    o=np.zeros_like(a);o[0]=1;return o
def dx(a):return np.concatenate((np.arange(1,len(a)).reshape((-1,1,1))*a[1:],np.zeros_like(a[:1])),axis=0)
def turn(a,t):
    x=np.asarray(t);return np.stack([a(x,j)/np.prod(np.arange(1,j+1),initial=1) for j in range(5)])
def lift(u,data):return make_interp_spline(np.r_[u,u[0]+TAU],np.concatenate((data,data[:1])),k=5,bc_type="periodic")
def angular(a,vu):
    d=mul(dx(a),inv(vu));dd=mul(dx(d),inv(vu))
    return np.stack([a[0],d[0],dd[0]])

class Support:
    def __init__(self,pa,saved,cfg):
        self.u=pa["u"];self.X=lift(self.u,pa["terminal_six"][:,0]);self.raw=lift(self.u,-pa["terminal_frame"][:,2])
        self.r0=float(saved["r0"]);self.temp=float(saved["temperature"]);self.width=float(saved["width"])
        self.delta=float(saved["layer"]);self.Kprime=cfg["Kprime"]
        x,t,n,*_=self.curve(self.u);self.Y=x[0]-self.r0*n[0]
        self.ph0=np.unwrap(np.arctan2(n[0,:,1],n[0,:,0]));self.azmin=np.min(np.diff(self.ph0))
        self.inv0=lift(self.ph0,(self.u-self.ph0)[:,None])
    def curve(self,u):
        x=turn(self.X,u);d=dx(x);tt=unit(d);nr=turn(self.raw,u);n=unit(nr-mul(jd(nr,tt),tt));v=cross(n,tt)
        nz=n[:,:,2:3];co=sq(one(nz)-mul(nz,nz));nu=dx(n)
        vu=mul(n[:,:,0:1],nu[:,:,1:2])-mul(n[:,:,1:2],nu[:,:,0:1]);vu=mul(vu,inv(mul(co,co)))
        ev=np.concatenate((-mul(mul(nz,n[:,:,:2]),inv(co)),co),axis=2)
        k=mul(jd(nu,tt),inv(norm(d)));m=mul(jd(nu,v),inv(norm(d)));q=mul(m,inv(k));M=one(k)+mul(q,q)
        slope=mul(norm(nu),inv(mul(vu,co)))
        C=mul(sq(8/(9*self.Kprime)*mul(k,mul(M,sq(M)))),inv(mul(slope,sq(slope))))
        return x,tt,n,v,vu,ev,k,q,C
    def boundary(self,phi,from_u=None):
        if from_u is None:
            u=phi+self.inv0(phi)[:,0]
            for _ in range(4):
                data=self.curve(u);n=data[2][0];speed=data[4][0,:,0]
                angle=np.arctan2(n[:,1],n[:,0])-phi
                u-=np.arctan2(np.sin(angle),np.cos(angle))/speed
        else:u=from_u
        x,tt,n,v,vu,ev,k,q,C=self.curve(u);nv=n[0];xx=x[0]
        nz=n[:,:,2:3];co=sq(one(nz)-mul(nz,nz))
        b0=np.arcsin(nv[:,2]);bv=mul(dx(nz),inv(co));bp=mul(bv,inv(vu));bpp=mul(dx(bp),inv(vu))
        # Support and its barycenter along the boundary, differentiated twice in the actual donor parameter.
        h=[];bars=[]
        for i in range(0,len(u),96):
            sl=slice(i,i+96);p0=nv[sl]@self.Y.T;ma=p0.max(axis=1,keepdims=True)
            w=np.exp((p0-ma)/self.temp);hh=ma[:,0]+self.temp*np.log(w.mean(axis=1))
            w/=w.sum(axis=1,keepdims=True);bar=w@self.Y
            p1=n[1,sl]@self.Y.T;p2=2*n[2,sl]@self.Y.T;mean=np.sum(w*p1,axis=1)
            c1=p1-mean[:,None];second=p2/self.temp+c1**2/self.temp**2
            bar1=(w*c1)@self.Y/self.temp;bar2=(w*(second-np.sum(w*second,axis=1)[:,None]))@self.Y
            h.append(np.array([hh+self.r0,mean,.5*np.sum(w*(p2+c1**2/self.temp),axis=1)]))
            bars.append(np.stack([bar,bar1,.5*bar2]))
        hh=np.concatenate(h,axis=1)[:,:,None];bar=np.concatenate(bars,axis=1)
        H=angular(jd(x[:3],n[:3])-hh,vu[:3])[:,:,0]
        B=angular(jd(x[:3]-bar,ev[:3]),vu[:3])[:,:,0]
        cp=angular(C[:3],vu[:3])[:,:,0]
        # The exact horizontal azimuth, its speed, and the support slope all arise from the same curve.
        return dict(b=b0,bp=bp[0,:,0],bpp=bpp[0,:,0],A=H,B=B,C=cp,
            X=xx,T=tt[0],V=v[0],N=nv,k=k[0,:,0],q=q[0,:,0],Xphi=angular(x[:3],vu[:3]),
            azimuth=phi,parameter=u,azspeed=vu[0,:,0],
            angular_root_error=float(np.max(abs(np.angle(np.exp(1j*(np.arctan2(nv[:,1],nv[:,0])-phi)))))))
    def world(self,phi,y,bdy=None,regular=False):
        a=bdy if bdy is not None else self.boundary(phi);b=a["b"];bp=a["bp"];bpp=a["bpp"]
        v=b+y;c=np.cos(v);t=np.tan(v);n,ev,ep=sphere(phi,v)
        pos=[];rad=[]
        for i in range(0,len(y),128):
            j=slice(i,i+128);h,x,R=smooth(self.Y,n[j],ev[j],ep[j],self.temp,self.r0);pos.append(x);rad.append(R)
        pos=np.concatenate(pos);R=np.concatenate(rad);dd=self.delta
        w,w1,w2=cutoff(y,self.width)
        ey=1.5*np.sqrt(dd)*(np.sqrt(y*(y+dd))-dd*np.arcsinh(np.sqrt(y/dd)))
        dy=1.5*np.sqrt(y/(1+y/dd));ddy=np.zeros_like(y)
        positive=y>0;ddy[positive]=.75/(np.sqrt(y[positive])*(1+y[positive]/dd)**1.5)
        if regular:ey[:]=0.;dy[:]=0.;ddy[:]=0.
        A,A1,A2=a["A"];B,B1,B2=a["B"];C,C1,C2=a["C"]
        f=A+y*B+ey*C;fy=B+dy*C;fyy=ddy*C
        fp=A1+y*B1+ey*C1;fpy=B1+dy*C1;fpp=A2+y*B2+ey*C2
        h=w*f;hy=w1*f+w*fy;hyy=w2*f+2*w1*fy+w*fyy
        hp=w*fp-bp*hy;hyp=w1*fp+w*fpy-bp*hyy
        hpp=w*fpp-2*bp*(w1*fp+w*fpy)+bp**2*hyy-bpp*hy
        pos+=h[:,None]*n+hy[:,None]*ev+(hp/c)[:,None]*ep
        R[:,0]+=h+hyy;R[:,1]+=(hyp+t*hp)/c;R[:,2]+=h+hpp/c**2-t*hy
        return pos,n,R,ev,ep
    def chart(self,u):
        data=self.curve(u);n=data[2][0];ph=np.unwrap(np.arctan2(n[:,1],n[:,0]))
        ph+=TAU*np.rint((np.mean(u)-np.mean(ph))/TAU)
        b=self.boundary(ph,from_u=u);x,n,R,ev,ep=self.world(ph,np.zeros_like(u),b,regular=True)
        alpha=b["C"][0];ap=b["C"][1];bp=b["bp"];bpp=b["bpp"];vc=np.cos(b["b"]);vs=np.sin(b["b"])
        W=1.5*alpha[:,None]*(ev-(bp/vc)[:,None]*ep)
        evph=-bp[:,None]*n-vs[:,None]*ep
        epph=np.stack((-np.cos(ph),-np.sin(ph),0*ph),axis=1)
        Wp=1.5*ap[:,None]*(ev-(bp/vc)[:,None]*ep)+1.5*alpha[:,None]*(evph-(bpp/vc+bp**2*vs/vc**2)[:,None]*ep-(bp/vc)[:,None]*epph)
        Xww=2*(R[:,0,None]*ev+R[:,1,None]*ep);Xu=b["Xphi"][1];Xuu=b["Xphi"][2]
        T,V=b["T"],b["V"]
        mat=np.stack((np.stack((dot(Xu,T),dot(W,T)),axis=1),np.stack((dot(Xu,V),dot(W,V)),axis=1)),axis=1)
        d=np.linalg.solve(mat,np.stack((0*u,np.ones(len(u))),axis=1)[:,:,None])[:,:,0]
        i,j=d.T;H=Xuu*i[:,None]**2+2*Wp*(i*j)[:,None]+Xww*j[:,None]**2
        e=np.linalg.solve(mat,-np.stack((dot(H,T),dot(H,V)),axis=1)[:,:,None])[:,:,0]
        AA=H+Xu*e[:,0,None]+W*e[:,1,None]
        audit=dict(position=float(np.max(np.linalg.norm(x-b["X"],axis=1))),normal=float(np.max(np.linalg.norm(n-b["N"],axis=1))),
            velocity=float(np.max(np.linalg.norm(Xu*i[:,None]+W*j[:,None]-V,axis=1))),
            acceleration=float(np.max(np.linalg.norm(AA+(b["k"]*b["q"]**2)[:,None]*n,axis=1))),
            normal_speed=float(np.min(j)),azimuth_root=b["angular_root_error"])
        return ph,b,d,e,audit

def cardinal(row,u,der):
    n=len(row);h=TAU/n;q=u/h;i=np.floor(q).astype(int);t=q-i;i%=n
    polys=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
           [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]
    out=np.zeros((len(u),3))
    for j,c in enumerate(polys):
        w=np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder(c,der))*h**(j%3-der)
        out+=w[:,None]*row[(i+j//3)%n,j%3]
    return out
def axial(c,g,x,d):
    pol=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
        [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]
    return sum(np.polynomial.polynomial.polyval(x,np.polynomial.polynomial.polyder(p,d))*g**(j%3-d)*c[j] for j,p in enumerate(pol))
def ranges(X,F,G,uu,uv,vv):
    n=normalize(np.cross(G,F));metric=np.stack((np.stack((dot(F,F),dot(F,G)),axis=1),np.stack((dot(F,G),dot(G,G)),axis=1)),axis=1)
    II=-np.stack((np.stack((dot(n,uu),dot(n,uv)),axis=1),np.stack((dot(n,uv),dot(n,vv)),axis=1)),axis=1)
    W=np.linalg.inv(np.linalg.cholesky(metric));kv=np.linalg.eigvalsh(W@II@W.transpose(0,2,1))
    return metric,float(.284*abs(kv).max()),float((2*np.linalg.norm(X,axis=1)).max()),float(np.min(np.sum(n*(X-.284*n)*[1.,1.,.01],axis=1)))
def relative(m):
    H=m.mean(axis=0);W=np.linalg.inv(np.linalg.cholesky(H))
    return float(abs(np.linalg.eigvalsh(W@m@W.T)-1).max()),H
def collar(sup,core,u,index):
    ell=core["ell"];a=ell[index];j0=ell[-1]+1/625000.;h=j0-a
    mat=core["shared_deviation_jet"][index];wa=hard.Waist(core["control_coefficients"])
    x,t,k=wa.jets(u);NN=np.c_[-t[:,1],t[:,0],0*k];P=[np.c_[x,0*k+.025+a],np.c_[t,0*k],k[:,None]*NN]
    E=[np.tile([0.,0.,1.],(len(u),1)),np.zeros_like(P[0]),np.zeros_like(P[0])]
    bx,T,n,V,vu,ev,kk,q,C=sup.curve(u);B2=-mul(mul(kk,mul(q,q)),n);ends=[]
    for deriv in range(3):
        fac=2 if deriv==2 else 1
        ends.append([P[deriv]+cardinal(mat[:,0],u,deriv),E[deriv]+cardinal(mat[:,1],u,deriv),cardinal(mat[:,2],u,deriv),
                     fac*bx[deriv],fac*V[deriv],fac*B2[deriv]])
    worst=[0.,0.,-1e10];err=0.;mer=0.
    for z in np.linspace(0,1,65):
        X=axial(ends[0],h,z,0);F=axial(ends[0],h,z,1);G=axial(ends[1],h,z,0)
        matri,fc,dm,su=ranges(X,F,G,axial(ends[0],h,z,2),axial(ends[1],h,z,1),axial(ends[2],h,z,0))
        eps,_=relative(matri);err=max(err,eps);worst=np.maximum(worst,[fc,dm,-su])
    return dict(cell=index,start=float(a),width=float(h),relative_ring_mean=err,focal=worst[0],D=worst[1],P_support=-worst[2])
def cutoff1(x):
    z=np.clip(x,0,1);return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2
def upper(sup,u,nr,policy):
    L,blend,clock=policy
    ph0,edge,d,e,sj=sup.chart(u);p=d[:,0];w=d[:,1];pp=e[:,0];ww=e[:,1]
    # The two finite differences are on the same exact boundary functions and have fixed material labels.
    h=1.7e-5
    m=sup.chart(u-h);n=sup.chart(u+h)
    dp=(n[2]-m[2])/(2*h);dep=(n[3]-m[3])/(2*h)
    pu,wu=dp.T; ppu,wwu=dep.T;ph0u=edge["azspeed"]
    ss=np.unique(np.r_[0.,np.geomspace(4e-9,.09,26),L*np.linspace(0.,1.,nr+1)[:-1],L-1e-5,L-1e-7])
    ms=[];speeds=[];fcs=[];ds=[];su=[];jmin=[];wmin=[];grams=[];saved=[]
    for v in ss:
        t=v/L;r=1-t;pph,pph1=cutoff1(t/.84);pph1/=(L*.84)
        bump,dbump=cutoff1((t-.29)/.51);dbump/=(L*.51);damp=np.exp(-(v/clock)**2)
        E=(1-bump)*damp;dE=-dbump*damp-E*(2*v/clock**2)
        ph=ph0+(u-ph0)*pph+(p*v+.5*pp*v*v)*E
        phs=(u-ph0)*pph1+(p+pp*v)*E+(p*v+.5*pp*v*v)*dE
        phu=ph0u+(1-ph0u)*pph+(pu*v+.5*ppu*v*v)*E
        b=sup.boundary(ph);lat=b["b"];lb=b["bp"]
        # A radially smooth normal polar chart in the inner disk gives one physical pole.
        z,dz=cutoff1(t/blend);dz/=(L*blend)
        theta=1.43;wh=np.sqrt(np.maximum(1e-16,PI/2-lat-r*theta))
        whs=(-lb*phs+theta/L)/(2*wh);whu=-lb*phu/(2*wh)
        ep=np.exp(-(v/.015)**2);low=w*v+.5*ww*v*v*ep
        dl=w+ww*v*ep-ww*v**3*ep/.015**2;du=wu*v+.5*wwu*v*v*ep
        W=(1-z)*low+z*wh;Ws=(1-z)*dl+z*whs+dz*(wh-low);Wu=(1-z)*du+z*whu
        y=W**2
        if v==0:
            X=edge["X"];N=edge["N"];F=edge["V"];G=edge["Xphi"][1]*ph0u[:,None]
            rad=1/(edge["k"]*(1+edge["q"]**2));detmin=1.;D=2*np.linalg.norm(X,axis=1)
        else:
            X,N,R,ev,ea=sup.world(ph,y,b);cv=np.cos(lat+y)
            # Combine the rank-one singular term analytically when multiplying by a near-tangent normal derivative.
            def dev(dy,dphi):
                vs=lb*dphi+dy;az=cv*dphi
                return (R[:,0]*vs+R[:,1]*az)[:,None]*ev+(R[:,1]*vs+R[:,2]*az)[:,None]*ea
            F=dev(2*W*Ws,phs);G=dev(2*W*Wu,phu)
            aa,bb,dd=R.T;rad=.5*(aa+dd-np.hypot(aa-dd,2*bb));D=2*np.linalg.norm(X,axis=1)
            detmin=np.min(2*W*(Ws*phu-Wu*phs)*cv/max(r,1e-12))
        M=np.stack((np.stack((dot(F,F),dot(F,G)/r),axis=1),np.stack((dot(F,G)/r,dot(G,G)/r**2),axis=1)),axis=1)
        eps,H=relative(M);grams.append(eps);ms.append(H);jmin.append(detmin);wmin.append(W.min())
        speeds.append(np.linalg.norm(F,axis=1));fcs.append(rad.min());ds.append(D.max())
        su.append(np.min(np.sum(N*(X-.284*N)*[1,1,.01],axis=1)))
        saved.append(X)
    mer=trapezoid(np.array(speeds),x=ss,axis=0);im=int(np.argmax(grams));ii=int(np.argmin(fcs))
    return dict(policy=policy,true_seam=sj,max_relative_gram=float(np.max(grams)),gram_at=float(ss[im]),rmin=float(np.min(fcs)),
                radius_at=float(ss[ii]),D=float(max(ds)),support=float(min(su)),normal_chart_min=float(min(jmin)),
                W_min=float(min(wmin)),meridians=[float(mer.min()),float(mer.max())]),dict(ring_mean=np.array(ms),meridians=mer,
                material_ell=ss,material_u=u,world=np.array(saved))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    files=[next(inp.rglob(n)) for n in ("actual-chiral-parabolic-port-for-the-positive-disk.npz",
        "actual-complete-spherical-support-cap-and-parabolic-boundary.npz","angular-primitive-single-position-chiral-shoulder.npz")]
    ids=[hashlib.sha256(f.read_bytes()).hexdigest() for f in files];assert ids[0].startswith("924e27") and ids[2].startswith("604788")
    pa,old,core=map(np.load,files);sup=Support(pa,old,cfg);summ=[];final=None
    for nr,nu,shift in cfg["grids"]:
        u=(np.arange(nu)+shift)*TAU/nu
        col=collar(sup,core,u,cfg["hard_cut_row"]);price,mem=upper(sup,u,nr,cfg["clock"])
        pr=dict(grid=[nr,nu,shift],connector=col,whole_positive=price);summ.append(pr)
        print(json.dumps(pr),flush=True);final=mem
        (out/"exact-single-curve-and-parabolic-physical-disk-prices.json").write_text(json.dumps(dict(members=ids,grids=summ),indent=2))
    np.savez_compressed(out/"exact-single-periodic-curve-parabolic-support-cap-and-positive-disk-clock.npz",port=ids[0],parent=ids[1],hard=ids[2],
        hard_cut_row=cfg["hard_cut_row"],clock=cfg["clock"],**final)
if __name__=="__main__":main()
