"""Fit a whole closed surface using exact waist data in the original angular coordinate."""
import argparse,json
from copy import copy
from fractions import Fraction as F
from pathlib import Path
from types import MethodType,SimpleNamespace
import numpy as np
from scipy import sparse
from bbc97128_arclength_clock import clock
from bbc97128_curvature_constrained import convex_step
from bbc97128_free_polar_audit import Raw
from bbc97128_free_support_waist import Waist
from bbc97128_weak_cylindrical import CurvedRaw,CurvedModel,SLOTS
from bbc97128_weak_free_cap import FreeCap
from bbc97128_weak_orbit_pool import OrbitModel,sha

HERMITE=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]]
def hs(rad,width):
    z=np.minimum(rad/width,1.);vals=np.zeros((3,3,len(rad)))
    for j,coef in enumerate(HERMITE):
        for a in range(3):
            p=np.polynomial.polynomial.polyder(coef,a)
            vals[j,a]=width**(j-a)*np.polynomial.polynomial.polyval(z,p)
    vals[:,:,rad>=width]=0.
    return vals

class Lift:
    def __init__(self,raw,initial,params,width,signs):
        self.raw=raw;self.h0=np.asarray(initial);self.v=np.array(params);self.width=width
        self.signs=signs;self.cache={}
    def fields(self,u,derivative=False):
        u=np.asarray(u,dtype=float);key=(u.tobytes(),derivative)
        if key in self.cache:return self.cache[key]
        h=self.h0;k=2*np.arange(len(h));r=h*(1-k*k)
        # Bisection brackets the increasing normalized material angle on the real line.
        lo=u-np.pi;hi=u+np.pi
        for _ in range(56):
            ph=(lo+hi)/2
            phase=ph+(r[1:]/(k[1:]*h[0]))@np.sin(k[1:,None]*ph)
            lower=phase<u;lo=np.where(lower,ph,lo);hi=np.where(lower,hi,ph)
        ph=(lo+hi)/2;cp=np.cos(k[:,None]*ph);sp=np.sin(k[:,None]*ph)
        r0=r@cp;r1=-(r*k)@sp;p1=h[0]/r0;p2=-h[0]**2*r1/r0**3
        sy,sz=self.signs
        n=np.stack((0*u,sy*np.sin(ph),sz*np.cos(ph)))
        tang=np.stack((0*u,sy*np.cos(ph),-sz*np.sin(ph)))
        def head(v):
            h,speed,lam=v[:-2],v[-2],v[-1];rad=h*(1-k*k)
            a=h@cp;b=-(h*k)@sp;c=rad@cp;d=-(rad*k)@sp;e=-(rad*k*k)@cp
            out=np.zeros((3,3,3,len(u)))
            out[0,0]=a*n+b*tang;out[0,1]=c*tang*p1
            out[0,2]=(d*tang-c*n)*p1**2+c*tang*p2
            out[1,0,0]=speed
            out[2,0]=lam*c*n;out[2,1]=lam*(d*n+c*tang)*p1
            out[2,2]=lam*(((e-c)*n+2*d*tang)*p1**2+(d*n+c*tang)*p2)
            return out
        target=head(self.v)
        if derivative:
            result=np.stack([head(self.v+e)-target for e in np.eye(len(self.v))],axis=-1)
        else:
            original=np.array([[Raw.at(self.raw,[0.],u,j,a)[:,0]/self.raw.l**j for a in range(3)] for j in range(3)])
            result=target-original
        if len(self.cache)>15:self.cache.clear()
        self.cache[key]=result
        return result
    def jets(self,t,u,derivative=False):
        t=np.atleast_1d(t);p=hs(self.raw.l*t,self.width);f=self.fields(u,derivative)
        return np.stack([np.einsum('jt,jcu...->ctu...',p[:,a],f[:,b]) for a,b in SLOTS])

class LocalRaw(CurvedRaw):
    def __init__(self,path):
        super().__init__(path);d=self.d['original_angle_waist']
        pars=np.array([float(F(x)) for x in d['params']]);self.params=pars
        self.lift=Lift(self,np.array([float(F(x)) for x in d['initial_h']]),pars,float(F(d['width'])),d['signs'])
    def at(self,t,u,ds=0,du=0):
        t=np.atleast_1d(t);x=super().at(t,u,ds,du)
        mask=self.l*t<self.lift.width
        if mask.any():
            p=hs(self.l*t[mask],self.lift.width)[:,ds]
            f=self.lift.fields(u)[:,du]
            x[:,mask]+=np.einsum('jt,jcu->ctu',p,f)*self.l**ds
        return x
    def gap2(self):
        h=list(map(F,self.d['original_angle_waist']['params'][:-2]))
        return (2*sum(h[1::2]))**2

def audit(path,per,nu,pairs=False):
    raw=LocalRaw(path);t=np.unique(np.r_[np.linspace(0,1,per*raw.j+1),1-np.linspace(0,raw.endcap.width,41)/raw.l,
                                      np.linspace(0,raw.lift.width/raw.l,35)])
    u=np.arange(nu)*2*np.pi/nu
    X,S,U,SS,SU,UU=[raw.at(t,u,a,b).reshape(3,-1) for a,b in SLOTS]
    N=np.cross(U.T,S.T).T;area=np.linalg.norm(N,axis=0);N/=area
    dot=lambda a,b:np.sum(a*b,axis=0)
    E,Fg,G=dot(S,S),dot(S,U),dot(U,U);l,m,n=dot(N,SS),dot(N,SU),dot(N,UU)
    K=(l*n-m*m)/area**2;H=(l*G-2*m*Fg+n*E)/(2*area**2)
    curve=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    e,f,_,_=clock(S,U,SU,len(t),nu);g=abs(e)/2+np.hypot(e/2,f)
    p,np0,kcap=raw.endcap.polar(raw.p,np.linspace(0,raw.rho,15),u)
    P=np.column_stack((X,p.reshape(3,-1)));N=np.column_stack((N,np0.reshape(3,-1)))
    D=2*np.linalg.norm(P,axis=0).max();gap=float(raw.gap2())**.5
    ik,ig=np.argmax(curve),np.argmax(g);h,v,lam=raw.params[:-2],raw.params[-2],raw.params[-1]
    kk=2*np.arange(len(h));rho=(h*(1-kk*kk))@np.cos(kk[:,None]*np.linspace(0,np.pi/2,1025))
    out=dict(D_sample=D,delta8_over_Dsample=gap/D,delta8=gap,exact_gap2=str(raw.gap2()),arc_spectral=float(g[ig]),
             kappa_times_D=float(max(curve.max(),abs(kcap).max())*D),support_sample=float(dot(P,N).min()),
             arc_station=[float(t[ig//nu]),float(u[ig%nu])],kappa_station=[float(t[ik//nu]),float(u[ik%nu])],
             waist_K_error=float(np.max(abs(K[:nu]+lam/(v*v)))),waist_speed_error=float(np.max(abs(np.sqrt(E[:nu])/raw.l-v))),
             K0=-lam/(v*v),h=h.tolist(),v=v,lambda_out=lam,rho_min=float(rho.min()),rho_max=float(rho.max()),
             rho_lower=float(rho.min()-np.pi/4096*np.sum(abs(kk*h*(1-kk*kk)))),
             min_area=float(area.min()/raw.l))
    if pairs:
        allp=np.column_stack((P,np.array([-1,1,1])[:,None]*P));src=np.flatnonzero((P[1]>=-1e-12)&(P[2]>=-1e-12))
        best=np.inf
        for j in range(0,len(src),16):
            si=src[j:j+16];d=allp[:,None,:]-P[:,si,None];ds=np.sum(d*d,axis=0);dn=2*abs(np.einsum('cij,ci->ij',d,N[:,si]))
            rr=np.divide(ds,dn,out=np.full_like(ds,np.inf),where=(ds>1e-10)&(dn>1e-12));best=min(best,rr.min())
        out['pair_upper']=float(best)
    return out

class Family:
    def __init__(self,raw,model,width):
        self.raw=raw;self.m=model;self.width=width
        w=Waist(model,raw,5)
        self.free=w.f;self.signs=w.signs[1:];self.native=model.initial(raw)
        self.initial=np.array([.9,.26,-.02,0,0,0])
        self.scale=np.r_[1,.7,.23,.1,.055,.035,.7,2.]
    def write(self,z,p,path):
        zz=self.native.copy();zz[self.free]=z;OrbitModel.write(self.m,zz,path)
        d=json.loads(Path(path).read_text());small=lambda y:str(F(round(y*2**45),2**45))
        d['original_angle_waist']=dict(initial_h=list(map(small,self.initial)),params=list(map(small,p)),
                                       width=small(self.width),signs=self.signs,reader='LocalRaw')
        d['witness_t']='0'
        Path(path).write_text(json.dumps(d,separators=(',',':'))+'\n')
    def chart(self,z,p):
        b=self.m;q=copy(b);zz=self.native.copy();zz[self.free]=z
        n=len(p);q.xp=np.r_[b.xp+b.T@zz,np.zeros(n)]
        q.T=sparse.block_diag((b.T[:,self.free],sparse.diags(self.scale)),format='csr')
        q.prow=np.r_[b.prow,np.zeros(n)]
        lift=Lift(self.raw,self.initial,p,self.width,self.signs)
        def ring(inst,t,settings):
            r,ids=CurvedModel.ring(inst,t,settings)
            if inst.l*t>=self.width:return r,ids
            r.base+=lift.jets([t],inst.u)[:,:,0]
            dj=lift.jets([t],inst.u,True)[:,:,0]
            glob=np.arange(b.next,b.next+n);old=np.split(ids,np.cumsum(r.nc)[:-1])
            for c in range(3):
                r.b[c]=np.concatenate((r.b[c],dj[:,c]),axis=2);r.nc[c]+=n
            r.proj=[v[0] for v in r.b];r.OM=[np.zeros(s) for s in r.nc];r.basedisp=r.base[0]
            return r,np.concatenate([np.r_[v,glob] for v in old])
        q.ring=MethodType(ring,q);h=p[:-2];sy,sz=self.signs;sgn=(-1.)**np.arange(len(h))
        q.apos=np.array([[[0.,0.,sz*sum(h),sy*(sgn@h)]]]).reshape(1,4)
        q.amap=np.zeros((1,4,q.T.shape[1]));q.amap[0,2,len(z):len(z)+len(h)]=sz*self.scale[:-2]
        q.amap[0,3,len(z):len(z)+len(h)]=sy*sgn*self.scale[:-2]
        return q
    def check_chart(self,z,p,path):
        rng=np.random.default_rng(7129);d=rng.normal(size=len(z)+len(p));d*=.003/abs(d).max()
        q=self.chart(z,p);ep=3e-5
        vals=[]
        for sign in (1,-1):
            self.write(z+sign*ep*d[:len(z)],p+sign*ep*self.scale*d[len(z):],path);vals.append(LocalRaw(path))
        _,u=vals[0],q.u;report=[]
        for t in (0.,.08,.23,.6,1.):
            ring,ids=q.ring(t,q.settings);bmat=q.T[ids,:]@d;parts=np.split(bmat,np.cumsum(ring.nc)[:-1])
            pred=np.stack([mat@vv for mat,vv in zip(ring.b,parts)],axis=1)
            errs=[]
            for j,(a,k) in enumerate(SLOTS):
                fd=(vals[0].at([t],u,a,k)[:,0]-vals[1].at([t],u,a,k)[:,0])/(2*ep*q.l**a)
                errs.append(float(np.max(abs(fd-pred[j]))/max(1,np.max(abs(pred[j])))))
            report.append([t,errs])
        Path(path).unlink();print(json.dumps(dict(stage='whole_lift_derivative',stations=report)),flush=True)
        if max(max(x) for t,x in report)>2.e-5:raise RuntimeError('incorrect true lift derivative')

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('source');a.add_argument('out')
    a.add_argument('--source-sha',required=True);a.add_argument('--steps',type=int,default=6)
    a.add_argument('--width',type=float,default=.79);args=a.parse_args()
    if sha(args.source)!=args.source_sha:raise ValueError('wrong complete input')
    raw=CurvedRaw(args.source);dest=Path(args.out);dest.mkdir(parents=True,exist_ok=True)
    m=FreeCap(raw,SimpleNamespace(k=raw.k,j=raw.j,orbits=80,dsamp=85,usamp=32,ratio=.2,weight=0.),
        dict(stream=True,peak=0.,arc=True,rel=True,exactk=True,cw=0.,rw=0.,kr=3.84,rb=1.28,gauge=0.,
             arc_fair=0.,ball_weight=0.,mirror_ball=.255,support=.255,support_weight=0.,collar_points=20))
    family=Family(raw,m,args.width);z=family.native[family.free].copy();p=np.r_[family.initial,1.,.6]
    path=dest/'seed.json';family.write(z,p,path)
    family.check_chart(z,p,dest/'check.tmp')
    seed=LocalRaw(path);uu=np.linspace(.017,2*np.pi-.017,73)
    far=np.unique(np.r_[args.width/raw.l,np.linspace(args.width/raw.l+.001,1,9)])
    far_error=[float(np.max(abs(seed.at(far,uu,a,b)-raw.at(far,uu,a,b)))/raw.l**a) for a,b in SLOTS]
    ts=np.array([.0813,.2137,.3607,.5143,.8317]);eps=3e-6;spatial=[]
    for aa,bb,axis in ((1,0,0),(0,1,1),(2,0,0),(1,1,0),(0,2,1)):
        if axis==0:fd=(seed.at(ts+eps,uu,aa-1,bb)-seed.at(ts-eps,uu,aa-1,bb))/(2*eps)
        else:fd=(seed.at(ts,uu+eps,aa,bb-1)-seed.at(ts,uu-eps,aa,bb-1))/(2*eps)
        exact=seed.at(ts,uu,aa,bb);spatial.append(float(np.max(abs(fd-exact))/max(1.,np.max(abs(exact)))))
    print(json.dumps(dict(stage='unchanged_outer_shoulder_and_spatial_jets',far_errors=far_error,spatial_scaled=spatial)),flush=True)
    if max(far_error)>2.e-8 or max(spatial)>2.e-5:raise RuntimeError('incorrect true outer shoulder or lift spatial jets')
    nu=max(208,8*raw.k);geom=audit(path,8,nu)
    print(json.dumps(dict(stage='source',sha=sha(path),whole=geom)),flush=True)
    def score(g):return g['arc_spectral']+.04*max(0.,g['kappa_times_D']-9.99)+1.5*max(0.,.2001-g['delta8_over_Dsample'])
    for it in range(args.steps):
        q=family.chart(z,p);obj=SimpleNamespace(curvature=max(9.96,.88*geom['kappa_times_D']),diameter_allow=.0005,
            support_rise=0.,damp=.013,trust=.009,metric_scale=.006,exchange=12)
        d=convex_step(q,np.zeros(q.T.shape[1]),raw,geom,obj)
        if d is None:break
        best=score(geom);pick=None;trials=[]
        for alpha in (.08,.2,.4,.65,1.):
            zz=z+alpha*d[:len(z)];pp=p+alpha*family.scale*d[len(z):];K0=-pp[-1]/pp[-2]**2
            if pp[-2]<.65 or not (-1.05<=K0<=0.):continue
            f=dest/'trial.tmp';family.write(zz,pp,f);g=audit(f,8,nu)
            trials.append(dict(alpha=alpha,gram=g['arc_spectral'],delta=g['delta8_over_Dsample'],kD=g['kappa_times_D'],
                               supportD=g['support_sample']/g['D_sample'],K0=K0,rho_min=g['rho_min']))
            if g['rho_lower']>.27 and score(g)<best-1e-8:
                best=score(g);pick=(alpha,zz,pp,g,f.read_bytes())
        (dest/'trial.tmp').unlink(missing_ok=True)
        print(json.dumps(dict(stage='trials',step=it+1,rows=trials,accepted=pick[0] if pick else None)),flush=True)
        if not pick:break
        _,z,p,geom,data=pick;path=dest/f'step{it+1}.json';path.write_bytes(data)
    whole=audit(path,12,max(240,10*raw.k));pair=audit(path,3,max(96,4*raw.k),True)
    print(json.dumps(dict(stage='final',selected=path.name,sha=sha(path),whole=whole,pair_upper=pair['pair_upper'])),flush=True)
if __name__=='__main__':main()
