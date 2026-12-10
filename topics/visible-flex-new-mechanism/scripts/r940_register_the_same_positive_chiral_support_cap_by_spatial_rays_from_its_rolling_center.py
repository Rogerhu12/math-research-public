"""Price a positive physical cap by its actual spatial ray normal and the common marked boundary."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator,LinearNDInterpolator
from scipy.spatial import cKDTree
from scipy.integrate import trapezoid
from r940_fill_the_actual_chiral_gauss_domain_from_its_moving_spherical_contact_point_and_an_ordered_material_chart import ContactSupport,cutoff,cutoff1,PI,TAU,dot,lift,sphere
from r940_join_one_continuous_spatial_curve_to_the_entire_positive_support_cap_and_price_its_material_metric import mul,jd,inv,sq,norm,one,dx,unit,angular

def columns(x):return x[:,:,None] if x.ndim==2 else x
def rim(S,O,u):
    X,T,N,V,_,_,k,q,_=S.curve(u);Y=X.copy();Y[0]-=O
    radius=norm(Y);z=unit(Y);sl=jd(z,V);zl=mul(V-mul(sl,z),inv(radius))
    acc=-mul(mul(k,mul(q,q)),N)
    rll=jd(z,acc)+mul(jd(V,V)-mul(sl,sl),inv(radius))
    zll=mul(acc-mul(rll,z)-2*mul(sl,zl),inv(radius))
    x,y,nz=z[:,:,0:1],z[:,:,1:2],z[:,:,2:3]
    co=sq(one(nz)-mul(nz,nz));ic=inv(co);ic2=mul(ic,ic)
    def az1(v):return mul(mul(x,v[:,:,1:2])-mul(y,v[:,:,0:1]),ic2)
    ua=az1(dx(z));pl=az1(zl);pll=az1(zll)+2*mul(mul(pl,mul(nz,zl[:,:,2:3])),ic2)
    bu=mul(dx(nz),ic);ba=mul(bu,inv(ua));baa=mul(dx(ba),inv(ua));bl=mul(zl[:,:,2:3],ic)
    bll=mul(zll[:,:,2:3]+mul(nz,mul(bl,bl)),ic)
    A=bl-mul(ba,pl);Af=mul(dx(A),inv(ua));B=bll-mul(baa,mul(pl,pl))-mul(ba,pll)-2*mul(Af,pl)
    a=np.unwrap(np.arctan2(z[0,:,1],z[0,:,0]));a+=TAU*np.rint((u.mean()-a.mean())/TAU)
    c=np.stack([f[0,:,0] for f in (pl,pll,A,B)],axis=1)
    return a,np.arcsin(nz[0,:,0]),c,ua[0,:,0],ba[0,:,0],z[0],zl[0],zll[0]

class RayClock:
    def __init__(self,S,cfg):
        self.S=S;self.O=S.Y.mean(axis=0);self.L=cfg["length"];self.sig=.14
        u=np.arange(cfg["ray_clock_nodes"])*TAU/cfg["ray_clock_nodes"]
        a,b,g,ap,bp,*_=rim(S,self.O,u);self.az0=a[0]
        self.lift=lift(u,a-u);self.beta=lift(a,b);self.arc=lift(a,g[:,2:]);self.az=lift(u,g[:,:2])
        self.inv=lift(a,u-a);self.min_speed=float(ap.min());self.min_entry=float(g[:,2].min())
        if min(self.min_speed,self.min_entry)<=0:raise ValueError(f"spatial boundary clock {self.min_speed} {self.min_entry}")
        self.a1=min(.19,.12*min(1.,ap.min())/max(1.,abs(self.az(u,1)[:,0]).max()))
        self.a2=min(.12,np.sqrt(.12*min(1.,ap.min())/max(1.,abs(self.az(u,1)[:,1]).max())))
        maxcol=float(g[:,2].max());self.th=min(1.40,float((PI/2-b).min())-.10)
        self.s0=min(.10,.045/maxcol)
        self.rho_floor=float(np.linalg.norm(S.Y-self.O,axis=1).max()+S.r0)
        normal=S.curve(u)[2][0];difference=np.angle(np.exp(1j*(np.arctan2(normal[:,1],normal[:,0])-a)))
        self.ranges=[float(b.min()),float(b.max()),float(difference.min()),float(difference.max())]
    def angles(self,s,u):
        t=s/self.L;c,cd=cutoff1(t/.84);cd/=(.84*self.L);f,fd,_=cutoff(s,.7*self.L)
        p,pp=self.az(u).T;pu,ppu=self.az(u,1).T
        e1=np.exp(-(s/self.a1)**2);e2=np.exp(-(s/self.a2)**2)
        h1=s*e1;h2=.5*s*s*e2
        e=p*h1+pp*h2;a=u+(1-c)*self.lift(u)+f*e
        al=-cd*self.lift(u)+fd*e+f*(p*e1*(1-2*(s/self.a1)**2)+pp*s*e2*(1-(s/self.a2)**2))
        au=1+(1-c)*self.lift(u,1)+f*(pu*h1+ppu*h2)
        return a,al,au
    def latitude(self,s,a):
        t=s/self.L;b=self.beta(a);bp=self.beta(a,1);A,B=self.arc(a).T;Ap,Bp=self.arc(a,1).T
        z=s/(1+s/self.s0);zl=(1+s/self.s0)**-2;c=B/(2*A)+1/self.s0;cp=(Bp*A-B*Ap)/(2*A*A)
        ta=np.tanh(c*z/self.sig);sech=1-ta*ta;e=np.exp(self.sig*ta)
        low=A*z*e;low_l=A*zl*e*(1+c*z*sech);low_a=z*e*(Ap+A*z*sech*cp)
        hi=PI/2-b-self.th*(1-t);mix,md=cutoff1(t/.61);md/=(self.L*.61)
        lat=b+(1-mix)*low+mix*hi
        return lat,(1-mix)*low_l+mix*self.th/self.L+md*(hi-low),(1-mix)*(bp+low_a)
    def metric(self,X,N):
        Z=X-self.O;R=np.linalg.norm(Z,axis=1);om=Z/R[:,None]
        a=np.arctan2(om[:,1],om[:,0]);v=np.arcsin(np.clip(om[:,2],-1,1));bc=self.beta(a)
        above=v>=bc-2e-9;lo=0.*a;hi=lo+self.L
        for _ in range(33):
            mid=.5*(lo+hi);z=self.latitude(mid,a)[0];sg=z<v;lo=np.where(sg,mid,lo);hi=np.where(sg,hi,mid)
        s=(lo+hi)/2;u0=a+self.inv(a);lo=np.minimum(a,u0)-1.;hi=np.maximum(a,u0)+1.
        for _ in range(32):
            mid=.5*(lo+hi);z=self.angles(s,mid)[0];sg=z<a;lo=np.where(sg,mid,lo);hi=np.where(sg,hi,mid)
        u=(lo+hi)/2;aa,al,au=self.angles(s,u);vv,vl,va=self.latitude(s,a)
        _,ev,ep=sphere(a,v);cv=np.cos(v)
        wl=(vl+va*al)[:,None]*ev+(cv*al)[:,None]*ep;wu=(va*au)[:,None]*ev+(cv*au)[:,None]*ep
        incidence=dot(N,om)
        def world(d):return R[:,None]*(d-(dot(N,d)/incidence)[:,None]*om)
        F=world(wl);G=world(wu);rem=np.maximum(1-s/self.L,1e-8);G/=rem[:,None]
        M=np.stack((dot(F,F),dot(F,G),dot(G,G)),axis=1)
        err=np.maximum(abs(aa-a),abs(vv-v))
        return s,u%TAU,M,np.stack((incidence*R,au,vl,err,above.astype(float)),axis=1)
def mean_fit(st,u,M,L,ns,nu):
    # Reconstruct the angular mean on uniform material rings. The independent normal grid receives this identical radial SPD field.
    mesh=np.stack((st/L,u/TAU),axis=1);pts=np.concatenate((mesh-[0,1],mesh,mesh+[0,1]));tri=LinearNDInterpolator(pts,np.tile(M,(3,1)),rescale=False)
    rr=np.linspace(.0,.99998,ns);tt=(np.arange(nu)+.347)/nu;r,t=np.meshgrid(rr,tt,indexing="ij")
    val=tri(np.stack((r.ravel(),t.ravel()),axis=1)).reshape(ns,nu,3)
    count=np.isfinite(val[:,:,0]).sum(axis=1);good=count>nu*.65
    if good.sum()<3:raise ValueError("insufficient ordered spherical coverage")
    means=np.nanmean(val[good],axis=1);V=val[good,:,0].copy()
    for row in V:
        finite=np.isfinite(row)
        if not np.all(finite):row[~finite]=np.interp(tt[~finite],tt[finite],row[finite],period=1.)
    mer=trapezoid(np.sqrt(np.maximum(0,V)),x=rr[good]*L,axis=0)
    return rr[good]*L,means,count,mer

def quad(m):
    return np.stack((m[:,[0,1]],m[:,[1,2]]),axis=1)
def evaluate(S,C,cfg):
    sets=[];summary={};ind=None;surface=[]
    for j,(nv,np_,off) in enumerate(cfg["ray_grids"]):
        u=(np.arange(np_)+off)*TAU/np_;b=S.boundary(u)
        ts=np.unique(np.r_[0.,np.geomspace(1e-17,.025,13),np.linspace(.0001,.9987,nv),1-1e-5])
        allX=[];allN=[]
        for v in ts:
            if v==0:X,N=b["X"],b["N"]
            else:X,N,*_=S.world(u,(PI/2-b["b"])*v,b)
            allX.append(X);allN.append(N)
        XX=np.concatenate(allX);NN=np.concatenate(allN);ss,uu,M,aud=C.metric(XX,NN)
        valid=(aud[:,4]>0)&(ss<C.L*(1-1e-5))&(aud[:,3]<2e-6)&(aud[:,0]>.1)
        st,th,Q=ss[valid],uu[valid],M[valid];surface.append([st,th,Q]);T,H,counts,mer=mean_fit(st,th,Q,C.L,83,191)
        if j==0:ind=(T,H)
        prev,HH=ind;G=np.stack([np.interp(st,prev,HH[:,i]) for i in range(3)],axis=1)
        W=np.linalg.inv(np.linalg.cholesky(quad(G)));ev=np.linalg.eigvalsh(W@quad(Q)@W.transpose(0,2,1))
        e=abs(ev-1).max(axis=1);idx=e.argmax()
        summary[str(j)]=dict(grid=[nv,np_,off],min_centered_support=float(aud[:,0].min()),min_clock_derivative=aud[:,1:3].min(axis=0).tolist(),
            angular_inverse_residue=float(aud[:,3].max()),skipped=int((~valid).sum()),sphere_nodes=len(ss),relative=float(e[idx]),
            eigenvalue_interval=list(map(float,[ev.min(),ev.max()])),worst_material=[float(st[idx]),float(th[idx])],active_ring_depths=[float(T.min()),float(T.max())],
            angular_coverage=[int(counts.min()),int(counts.max())],meridians=[float(np.nanmin(mer)),float(np.nanmax(mer))],
            max_D=float(np.linalg.norm(XX,axis=1).max()*2))
        print(json.dumps(summary[str(j)]),flush=True)
    return summary,dict(training_depths=ind[0],training_radial_spd=ind[1],test_depths=surface[-1][0],test_angles=surface[-1][1],test_gram=surface[-1][2])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    files=[next(p.rglob(n)) for n in ("actual-chiral-parabolic-port-for-the-positive-disk.npz","actual-complete-spherical-support-cap-and-parabolic-boundary.npz")]
    ids=[hashlib.sha256(f.read_bytes()).hexdigest() for f in files];assert ids[0].startswith("924e27")
    pa,old=map(np.load,files);S=ContactSupport(pa,old,cfg);C=RayClock(S,cfg)
    print(json.dumps(dict(center=C.O.tolist(),edge_latitudes=C.ranges,angular_speed=C.min_speed,inward_speed=C.min_entry,scales=[C.a1,C.a2,C.s0])),flush=True)
    summary,mem=evaluate(S,C,cfg);np.savez_compressed(out/"spatial-ray-material-clock-and-full-radial-spd-for-the-actual-positive-chiral-cap.npz",center=C.O,donor=ids[0],**mem)
    (out/"complete-spatial-ray-register-of-the-support-cap.json").write_text(json.dumps(dict(members=ids,summary=summary),indent=2))
if __name__=="__main__":main()
