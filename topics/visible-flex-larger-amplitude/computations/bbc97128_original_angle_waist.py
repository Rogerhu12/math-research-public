"""Fit a whole closed surface using exact waist data in the original angular coordinate."""
import argparse,json
from copy import copy
from fractions import Fraction as F
from pathlib import Path
from types import MethodType,SimpleNamespace
import numpy as np
from scipy import sparse
from scipy.integrate import cumulative_simpson
from bbc97128_arclength_clock import clock
from bbc97128_curvature_constrained import convex_step
from bbc97128_free_polar_audit import Raw
from bbc97128_free_support_waist import Waist
from bbc97128_weak_cylindrical import CurvedRaw,CurvedModel,SLOTS
from bbc97128_weak_free_cap import FreeCap
from bbc97128_weak_orbit_pool import OrbitModel,sha

CLOCK_CACHE={}
DRIFT_CACHE={}
HERMITE=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]]
def hs(rad,width):
    widths=np.broadcast_to(np.asarray(width,dtype=float),(3,));vals=np.zeros((3,3,len(rad)))
    for j,coef in enumerate(HERMITE):
        z=np.minimum(rad/widths[j],1.)
        for a in range(3):
            p=np.polynomial.polynomial.polyder(coef,a)
            vals[j,a]=widths[j]**(j-a)*np.polynomial.polynomial.polyval(z,p)
        vals[j,:,rad>=widths[j]]=0.
    return vals

class Lift:
    def __init__(self,raw,initial,params,width,signs,old_clock=True,keep_tangent=True,groups=(1,1,1),mix=0.,free_mix=False):
        self.raw=raw;self.h0=np.asarray(initial);self.v=np.array(params);self.width=np.broadcast_to(width,(3,)).copy()
        self.signs=signs;self.cache={};self.keep_tangent=keep_tangent;self.groups=np.array(groups)
        self.mix=float(mix);self.free_mix=free_mix
        self.clock=None
        if old_clock:
            token=raw.cf[:,:,0].tobytes()
            if token not in CLOCK_CACHE:
                def table(size,order):
                    nodes,weights=np.polynomial.legendre.leggauss(order);du=2*np.pi/size
                    q=du*(np.arange(size)[:,None]+.5*(nodes+1))
                    w=np.linalg.norm(Raw.at(raw,[0.],q.ravel(),0,1)[:,0],axis=0).reshape(q.shape)
                    return nodes,weights,du,np.r_[0.,np.cumsum(.5*du*(w@weights))]
                nodes,weights,du,cdf=table(1024,10);_,_,_,other=table(512,16)
                if len(CLOCK_CACHE)>6:CLOCK_CACHE.clear()
                CLOCK_CACHE[token]=(nodes,weights,du,cdf,float(np.max(abs(cdf[::2]-other))))
            self.clock=CLOCK_CACHE[token];self.mean=self.clock[3][-1]/(2*np.pi)
    def old_angle(self,u):
        if self.clock is None:return u,np.ones_like(u),np.zeros_like(u)
        nodes,weights,du,cdf,_=self.clock;uq=u%(2*np.pi);cycles=np.floor(u/(2*np.pi))
        idx=np.minimum(np.floor(uq/du).astype(int),len(cdf)-2);start=idx*du;part=uq-start
        q=start[:,None]+.5*part[:,None]*(nodes+1)
        wq=np.linalg.norm(Raw.at(self.raw,[0.],q.ravel(),0,1)[:,0],axis=0).reshape(q.shape)
        total=cdf[idx]+.5*part*(wq@weights)
        U=Raw.at(self.raw,[0.],u,0,1)[:,0];UU=Raw.at(self.raw,[0.],u,0,2)[:,0];w=np.linalg.norm(U,axis=0)
        return 2*np.pi*cycles+total/self.mean,w/self.mean,np.sum(U*UU,axis=0)/(w*self.mean)
    def old_drift(self,u):
        raw=self.raw;L=raw.l
        def second(q,angular=False):
            at=lambda a,b:Raw.at(raw,[0.],q,a,b)[:,0]/L**a
            V,S,B=at(0,1),at(1,1),at(2,1);w=np.linalg.norm(V,axis=0)
            dot=lambda a,b:np.sum(a*b,axis=0)
            ws=dot(V,S)/w
            wss=(dot(S,S)+dot(V,B)-ws*ws)/w
            if not angular:return wss
            V1,S1,B1=at(0,2),at(1,2),at(2,2);wu=dot(V,V1)/w
            wsu=(dot(V1,S)+dot(V,S1)-ws*wu)/w
            return wss,(2*dot(S,S1)+dot(V1,B)+dot(V,B1)-2*ws*wsu-wss*wu)/w
        key=(L,raw.cf[:,:,:3].tobytes())
        if key not in DRIFT_CACHE:
            def table(size,order):
                nodes,ww=np.polynomial.legendre.leggauss(order);du=2*np.pi/size
                q=du*(np.arange(size)[:,None]+.5*(nodes+1))
                return nodes,ww,du,np.r_[0.,np.cumsum(.5*du*(second(q.ravel()).reshape(q.shape)@ww))]
            nodes,ww,du,cdf=table(1024,12);_,_,_,verification=table(512,16)
            if len(DRIFT_CACHE)>6:DRIFT_CACHE.clear()
            DRIFT_CACHE[key]=(nodes,ww,du,cdf,float(abs(cdf[::2]-verification).max()))
        nodes,ww,du,cdf,err=DRIFT_CACHE[key];self.drift_quadrature=err
        uq=u%(2*np.pi);n=np.minimum(np.floor(uq/du).astype(int),len(cdf)-2)
        part=uq-n*du;q=(n*du)[:,None]+.5*part[:,None]*(nodes+1)
        integ=np.floor(u/(2*np.pi))*cdf[-1]+cdf[n]+.5*part*(second(q.ravel()).reshape(q.shape)@ww)
        r2=cdf[-1]/(2*np.pi);alpha,a1,a2=self.old_angle(u);wss,wssu=second(u,True)
        return (integ-r2*alpha)/self.mean,(wss-r2*a1)/self.mean,(wssu-r2*a2)/self.mean
    def fields(self,u,derivative=False):
        u=np.asarray(u,dtype=float);key=(u.tobytes(),derivative)
        if key in self.cache:return self.cache[key]
        h=self.h0;k=2*np.arange(len(h));r=h*(1-k*k)
        # Both sides use one material arclength coordinate; the outside chart still uses original raw u.
        goal,theta1,theta2=self.old_angle(u)
        lo=goal-np.pi;hi=goal+np.pi
        for _ in range(56):
            ph=(lo+hi)/2
            phase=ph+(r[1:]/(k[1:]*h[0]))@np.sin(k[1:,None]*ph)
            lower=phase<goal;lo=np.where(lower,ph,lo);hi=np.where(lower,hi,ph)
        ph=(lo+hi)/2;cp=np.cos(k[:,None]*ph);sp=np.sin(k[:,None]*ph)
        r0=r@cp;r1=-(r*k)@sp;p1=h[0]*theta1/r0;p2=(h[0]*theta2-r1*p1**2)/r0
        sy,sz=self.signs
        n=np.stack((0*u,sy*np.sin(ph),sz*np.cos(ph)))
        tang=np.stack((0*u,sy*np.cos(ph),-sz*np.sin(ph)))
        original=np.array([[Raw.at(self.raw,[0.],u,j,a)[:,0]/self.raw.l**j for a in range(3)] for j in range(3)])
        oldU=original[0,1];oldUU=original[0,2];oldUUU=Raw.at(self.raw,[0.],u,0,3)[:,0]
        oldW=np.linalg.norm(oldU,axis=0);oldT=oldU/oldW;wp=np.sum(oldT*oldUU,axis=0)
        Tp=(oldUU-wp*oldT)/oldW
        wpp=np.sum(Tp*oldUU+oldT*oldUUU,axis=0);Tpp=(oldUUU-wpp*oldT-2*wp*Tp)/oldW
        B,Bp,Bpp=original[2]
        tau=np.sum(B*oldT,axis=0);taup=np.sum(Bp*oldT+B*Tp,axis=0)
        taupp=np.sum(Bpp*oldT+2*Bp*Tp+B*Tpp,axis=0)
        if not self.keep_tangent:tau,taup,taupp=0*tau,0*taup,0*taupp
        drift=self.old_drift(u) if self.mix!=0 or (derivative and self.free_mix) else (0*tau,0*tau,0*tau)
        def head(v,mix):
            h,speed,lam=v[:-2],v[-2],v[-1];rad=h*(1-k*k)
            a=h@cp;b=-(h*k)@sp;c=rad@cp;d=-(rad*k)@sp;e=-(rad*k*k)@cp
            out=np.zeros((3,3,3,len(u)))
            out[0,0]=a*n+b*tang;out[0,1]=c*tang*p1
            out[0,2]=(d*tang-c*n)*p1**2+c*tang*p2
            out[1,0,0]=speed
            out[2,0]=lam*c*n;out[2,1]=lam*(d*n+c*tang)*p1
            out[2,2]=lam*(((e-c)*n+2*d*tang)*p1**2+(d*n+c*tang)*p2)
            b,bp,bpp=[(1-mix)*old+mix*h[0]*new for old,new in zip((tau,taup,taupp),drift)]
            out[2,0]+=b*tang
            out[2,1]+=bp*tang-b*p1*n
            out[2,2]+=(bpp-b*p1*p1)*tang-(2*bp*p1+b*p2)*n
            return out
        target=head(self.v,self.mix)
        if derivative:
            columns=[head(self.v+e,self.mix)-target for e in np.eye(len(self.v))]
            if self.free_mix:columns.append(head(self.v,self.mix+1.)-target)
            result=np.stack(columns,axis=-1)
        else:
            result=target-original
        result*=self.groups.reshape((3,)+(1,)*(result.ndim-1))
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
        width=[float(F(x)) for x in d['widths']] if 'widths' in d else float(F(d['width']))
        self.lift=Lift(self,np.array([float(F(x)) for x in d['initial_h']]),pars,width,d['signs'],
            old_clock=d.get('old_clock',False),keep_tangent=d.get('keep_tangent',False),groups=d.get('groups',(1,1,1)),mix=float(F(d.get('clock_drift_mix','0'))))
    def at(self,t,u,ds=0,du=0):
        t=np.atleast_1d(t);x=super().at(t,u,ds,du)
        mask=self.l*t<self.lift.width.max()
        if mask.any():
            p=hs(self.l*t[mask],self.lift.width)[:,ds]
            f=self.lift.fields(u)[:,du]
            x[:,mask]+=np.einsum('jt,jcu->ctu',p,f)*self.l**ds
        return x
    def witness2(self):
        if self.tw==0 and np.all(self.lift.groups):return self.gap2()
        raise ValueError('use the complete lift at this ring')
    def gap2(self):
        if not self.lift.groups[0]:
            saved=self.tw;self.tw=F(0)
            try:return Raw.witness2(self)
            finally:self.tw=saved
        h=list(map(F,self.d['original_angle_waist']['params'][:-2]))
        return (2*sum(h[1::2]))**2

def waist_drift_read(path):
    raw=LocalRaw(path);n=1536;u=np.arange(n)*2*np.pi/n;L=raw.l
    V=raw.at([0.],u,0,1)[:,0];S=raw.at([0.],u,1,1)[:,0]/L
    B=Raw.at(raw,[0.],u,2,1)[:,0]/L**2+raw.lift.fields(u)[2,1]
    dot=lambda a,b:np.sum(a*b,axis=0)
    w=np.linalg.norm(V,axis=0);ws=dot(V,S)/w;wss=(dot(S,S)+dot(V,B)-ws*ws)/w
    grid=np.r_[u,2*np.pi]
    prim=lambda a:cumulative_simpson(np.r_[a,a[0]],x=grid,initial=0.)
    I,Is,Iss=prim(w),prim(ws),prim(wss);r=I[-1]/(2*np.pi);r1=Is[-1]/(2*np.pi);r2=Iss[-1]/(2*np.pi)
    alpha=I[:-1]/r;a1=(Is[:-1]-r1*alpha)/r;a2=(Iss[:-1]-r2*alpha-2*r1*a1)/r
    goal=raw.lift.old_drift(u)[0];gap=a2-goal
    return dict(actual_clock_ss_peak=float(abs(a2).max()),original_clock_ss_peak=float(abs(goal).max()),
                difference_peak=float(abs(gap).max()),difference_RMS=float(np.mean(gap*gap)**.5),
                old_drift_cumulative_check=raw.lift.drift_quadrature)
def audit(path,per,nu,pairs=False):
    raw=LocalRaw(path);t=np.unique(np.r_[np.linspace(0,1,per*raw.j+1),1-np.linspace(0,raw.endcap.width,41)/raw.l,
                                      np.linspace(0,raw.lift.width.max()/raw.l,35)])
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
             arc_station=[float(t[ig//nu]),float(u[ig%nu])],arc_components=[float(abs(e).max()),float(abs(f).max())],
             peak_components=[float(e[ig]),float(f[ig])],clock_drift_mix=raw.lift.mix,
             kappa_station=[float(t[ik//nu]),float(u[ik%nu])],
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
        self.initial=np.array([.9,.26,-.02,0,0,0]);self.groups=(1,1,1)
        self.old_clock=True;self.keep_tangent=True;self.clock_drift_mix=0.;self.free_mix=False;self.mix_scale=4.
        self.scale=np.r_[1,.7,.23,.1,.055,.035,.7,2.]
    def write(self,z,p,path):
        zz=self.native.copy();zz[self.free]=z;OrbitModel.write(self.m,zz,path)
        d=json.loads(Path(path).read_text());small=lambda y:str(F(round(y*2**45),2**45))
        d['original_angle_waist']=dict(initial_h=list(map(small,self.initial)),params=list(map(small,p)),
                                       widths=[small(x) for x in np.broadcast_to(self.width,(3,))],signs=self.signs,reader='LocalRaw',
                                       groups=list(self.groups),old_clock=self.old_clock,keep_tangent=self.keep_tangent)
        if self.free_mix or self.clock_drift_mix!=0.:d['original_angle_waist']['clock_drift_mix']=small(self.clock_drift_mix)
        d['witness_t']='0'
        Path(path).write_text(json.dumps(d,separators=(',',':'))+'\n')
    def chart(self,z,p):
        b=self.m;q=copy(b);zz=self.native.copy();zz[self.free]=z
        n=len(p)+int(self.free_mix);q.xp=np.r_[b.xp+b.T@zz,np.zeros(n)]
        scale=np.r_[self.scale,self.mix_scale] if self.free_mix else self.scale
        q.T=sparse.block_diag((b.T[:,self.free],sparse.diags(scale)),format='csr')
        q.prow=np.r_[b.prow,np.zeros(n)]
        lift=Lift(self.raw,self.initial,p,self.width,self.signs,self.old_clock,self.keep_tangent,self.groups,self.clock_drift_mix,self.free_mix)
        def ring(inst,t,settings):
            r,ids=CurvedModel.ring(inst,t,settings)
            if inst.l*t>=max(self.width):return r,ids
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
        rng=np.random.default_rng(7129);d=rng.normal(size=len(z)+len(p)+int(self.free_mix));d*=.003/abs(d).max()
        q=self.chart(z,p);ep=3e-5
        vals=[];mix0=self.clock_drift_mix
        for sign in (1,-1):
            self.clock_drift_mix=mix0+(sign*ep*d[-1]*self.mix_scale if self.free_mix else 0.)
            self.write(z+sign*ep*d[:len(z)],p+sign*ep*self.scale*d[len(z):len(z)+len(p)],path);vals.append(LocalRaw(path))
        self.clock_drift_mix=mix0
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

def screen(family,z,p,dest,raw):
    def tiny(g):
        return dict(gram=g['arc_spectral'],kD=g['kappa_times_D'],D=g['D_sample'],delta=g['delta8_over_Dsample'],
                    W_D=g['support_sample']/g['D_sample'],area=g['min_area'],peak=g['kappa_station'])
    def rank(g):
        bad=g['support_sample']<=0 or g['min_area']<.02
        return (bad,g['arc_spectral']+.025*max(0.,g['kappa_times_D']-10.)+3*max(0.,.2-g['delta8_over_Dsample']))
    u=np.arange(1024)*2*np.pi/1024;test=Lift(raw,family.initial,p,[.79]*3,family.signs)
    uo,duo,_=test.old_angle(u);d=test.fields(u)
    old=np.array([Raw.at(raw,[0.],u,j,0)[:,0]/raw.l**j for j in range(3)])
    gu=Raw.at(raw,[0.],u,0,1)[:,0];gu/=np.linalg.norm(gu,axis=0)
    print(json.dumps(dict(stage='true_waist_data',max_old_material_minus_raw=float(abs(uo-u).max()),independent_cumulative_arclength_difference=test.clock[-1],
        old_clock_speed=[float(duo.min()),float(duo.max())],old_jet_norms=[float(np.linalg.norm(v,axis=0).max()) for v in old],
        old_tangent_acceleration=float(abs(np.sum(old[2]*gu,axis=0)).max()),
        corrected_jet_change=[float(np.linalg.norm(v,axis=0).max()) for v in d[:,0]])),flush=True)
    tmp=dest/'screen.tmp'
    for ck,tan in ((False,False),(True,False),(False,True),(True,True)):
        family.width=(.79,.79,.79);family.old_clock=ck;family.keep_tangent=tan
        groups=[(1,1,1)] if not (ck and tan) else [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
        for gr in groups:
            family.groups=gr;family.write(z,p,tmp);g=audit(tmp,4,144)
            print(json.dumps(dict(stage='ablation',old_clock=ck,keep_tangent=tan,groups=gr,**tiny(g))),flush=True)
    family.groups=(1,1,1);family.old_clock=True;family.keep_tangent=True
    pool=[]
    for w0 in (.4,.64,.88,1.12,1.34):
        for w1 in (.16,.40):
            for w2 in (.07,.15,.30):
                w=(w0,w1,w2);family.width=w;family.write(z,p,tmp);g=audit(tmp,4,144)
                pool.append((rank(g),w))
                print(json.dumps(dict(stage='width_screen',widths=w,**tiny(g))),flush=True)
    held=[]
    for _,w in sorted(pool)[:5]:
        family.width=w;family.write(z,p,tmp);g=audit(tmp,10,256)
        held.append((rank(g),w));print(json.dumps(dict(stage='held',widths=w,**tiny(g))),flush=True)
    _,widths=min(held);family.width=widths;family.write(z,p,dest/'seed.json');tmp.unlink()
    g=audit(dest/'seed.json',12,280);pair=audit(dest/'seed.json',3,104,True)
    print(json.dumps(dict(stage='screen_final',widths=widths,sha=sha(dest/'seed.json'),whole=g,
        sampled_positive_support=g['support_sample']>0,area=g['min_area'],finite_pair_upper=pair['pair_upper'])),flush=True)
    return g

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('source');a.add_argument('out')
    a.add_argument('--source-sha',required=True);a.add_argument('--steps',type=int,default=6)
    a.add_argument('--width',type=float,default=.79);a.add_argument('--screen-only',action='store_true')
    a.add_argument('--resume-widths',help='three physical widths from an audited seed screen')
    a.add_argument('--match-radial-speed',action='store_true');a.add_argument('--free-clock-acceleration',action='store_true')
    args=a.parse_args()
    if sha(args.source)!=args.source_sha:raise ValueError('wrong complete input')
    raw=CurvedRaw(args.source);dest=Path(args.out);dest.mkdir(parents=True,exist_ok=True)
    m=FreeCap(raw,SimpleNamespace(k=raw.k,j=raw.j,orbits=80,dsamp=85,usamp=32,ratio=.2,weight=0.),
        dict(stream=True,peak=0.,arc=True,rel=True,exactk=True,cw=0.,rw=0.,kr=3.84,rb=1.28,gauge=0.,
             arc_fair=0.,ball_weight=0.,mirror_ball=.255,support=.255,support_weight=0.,collar_points=20))
    family=Family(raw,m,(args.width,)*3);z=family.native[family.free].copy();p=np.r_[family.initial,1.,.6]
    retained=raw.d.get('original_angle_waist')
    if retained:
        family.initial=np.array([float(F(x)) for x in retained['initial_h']])
        family.width=tuple(float(F(x)) for x in retained['widths'])
        family.old_clock=retained.get('old_clock',False);family.keep_tangent=retained.get('keep_tangent',False)
        p=np.array([float(F(x)) for x in retained['params']])
        family.clock_drift_mix=float(F(retained.get('clock_drift_mix','0')))
    if args.resume_widths:family.width=tuple(map(float,args.resume_widths.split(',')))
    if args.screen_only:screen(family,z,p,dest,raw)
    path=dest/'seed.json';family.write(z,p,path)
    if retained:
        original=LocalRaw(args.source);reproduced=LocalRaw(path)
        tc=np.unique(np.r_[np.linspace(0,1,23),np.array(family.width)/raw.l]);uc=np.linspace(.037,2*np.pi+.037,125,endpoint=False)
        delta=[float(abs(original.at(tc,uc,a,b)-reproduced.at(tc,uc,a,b)).max()/raw.l**a) for a,b in SLOTS]
        print(json.dumps(dict(stage='restore_complete_screen_map',source=sha(args.source),restored=sha(path),six_fields=delta)),flush=True)
        if max(delta)>2e-8:raise RuntimeError('the actual screened state was not restored')
    if args.match_radial_speed:
        u=np.arange(3072)*2*np.pi/3072
        S=Raw.at(raw,[0.],u,1,0)[:,0]/raw.l;U=Raw.at(raw,[0.],u,0,1)[:,0];wgt=np.linalg.norm(U,axis=0)
        vs=np.linalg.norm(S,axis=0);vbar=float((np.sum(wgt*vs**2)/np.sum(wgt))**.5)
        kseed=-p[-1]/p[-2]**2;ww=family.width;best=None;tmp=dest/'speed.tmp'
        for mix,w2 in ((0.,ww[2]),(.5,ww[2]),(1.,ww[2]),(1.,.09),(1.,.22),(1.,.34)):
            v=(1-mix)*p[-2]+mix*vbar;pp=p.copy();pp[-2:]=[v,-kseed*v*v]
            family.width=(ww[0],ww[1],w2);family.write(z,pp,tmp);g=audit(tmp,10,256)
            valid=g['min_area']>=.02 and g['support_sample']>0
            merit=g['arc_spectral']+.04*max(0.,g['kappa_times_D']-9.99)+1.5*max(0.,.2001-g['delta8_over_Dsample'])
            print(json.dumps(dict(stage='radial_speed',old_min=float(vs.min()),old_max=float(vs.max()),old_RMS=vbar,
                speed=v,widths=family.width,chart_eligible=valid,whole=g)),flush=True)
            if valid and (best is None or merit<best[0]):best=(merit,pp.copy(),family.width,tmp.read_bytes())
        tmp.unlink(missing_ok=True)
        if best is None:raise RuntimeError('no screened map has positive sampled support and regular area')
        _,p,family.width,data=best;path.write_bytes(data)
        print(json.dumps(dict(stage='selected_radial_speed',speed=p[-2],K0=-p[-1]/p[-2]**2,widths=family.width,sha=sha(path))),flush=True)
    if args.free_clock_acceleration:
        family.free_mix=True;mix0=family.clock_drift_mix;tmp=dest/'clock.tmp'
        for mix in (mix0,.25,.5,1.):
            family.clock_drift_mix=mix;family.write(z,p,tmp);g=audit(tmp,10,256)
            print(json.dumps(dict(stage='clock_gauge_on_actual_step',mix=mix,whole=g,waist_drift=waist_drift_read(tmp))),flush=True)
        family.clock_drift_mix=mix0;tmp.unlink()
    family.check_chart(z,p,dest/'check.tmp')
    seed=LocalRaw(path);uu=np.linspace(.017,2*np.pi-.017,73)
    edge=max(family.width)/raw.l;far=np.unique(np.r_[edge,np.linspace(edge+.001,1,9)])
    far_error=[float(np.max(abs(seed.at(far,uu,a,b)-raw.at(far,uu,a,b)))/raw.l**a) for a,b in SLOTS]
    ts=np.array([.0813,.2137,.3607,.5143,.8317]);eps=3e-6;spatial=[]
    for aa,bb,axis in ((1,0,0),(0,1,1),(2,0,0),(1,1,0),(0,2,1)):
        if axis==0:fd=(seed.at(ts+eps,uu,aa-1,bb)-seed.at(ts-eps,uu,aa-1,bb))/(2*eps)
        else:fd=(seed.at(ts,uu+eps,aa,bb-1)-seed.at(ts,uu-eps,aa,bb-1))/(2*eps)
        exact=seed.at(ts,uu,aa,bb);spatial.append(float(np.max(abs(fd-exact))/max(1.,np.max(abs(exact)))))
    print(json.dumps(dict(stage='unchanged_outer_shoulder_and_spatial_jets',far_errors=far_error,spatial_scaled=spatial)),flush=True)
    if max(far_error)>2.e-8 or max(spatial)>2.e-5:raise RuntimeError('incorrect true outer shoulder or lift spatial jets')
    if args.screen_only:return
    nu=max(208,8*raw.k);geom=audit(path,8,nu)
    if geom['support_sample']<=0 or geom['min_area']<.02:
        print(json.dumps(dict(stage='initial_chart_rejected',whole=geom)),flush=True);return
    print(json.dumps(dict(stage='source',sha=sha(path),whole=geom)),flush=True)
    def score(g):return g['arc_spectral']+.04*max(0.,g['kappa_times_D']-9.99)+1.5*max(0.,.2001-g['delta8_over_Dsample'])
    for it in range(args.steps):
        q=family.chart(z,p);obj=SimpleNamespace(curvature=max(9.96,.88*geom['kappa_times_D']),diameter_allow=.0005,
            support_rise=0.,damp=.013,trust=.009,metric_scale=.006,exchange=12)
        d=convex_step(q,np.zeros(q.T.shape[1]),raw,geom,obj)
        if d is None:break
        if not np.isfinite(d).all() or max(abs(d))>1.003*obj.trust*geom['D_sample']:
            print(json.dumps(dict(stage='infeasible_qp_trust_box',peak=float(max(abs(d))))),flush=True);break
        best=score(geom);pick=None;trials=[];current_mix=family.clock_drift_mix
        for alpha in (.08,.2,.4,.65,1.):
            zz=z+alpha*d[:len(z)];pp=p+alpha*family.scale*d[len(z):len(z)+len(p)]
            family.clock_drift_mix=current_mix+(alpha*family.mix_scale*d[-1] if family.free_mix else 0.)
            K0=-pp[-1]/pp[-2]**2
            if pp[-2]<.65 or not (-1.05<=K0<=0.):continue
            f=dest/'trial.tmp';family.write(zz,pp,f);g=audit(f,8,nu)
            trials.append(dict(alpha=alpha,gram=g['arc_spectral'],delta=g['delta8_over_Dsample'],kD=g['kappa_times_D'],
                               supportD=g['support_sample']/g['D_sample'],K0=K0,rho_min=g['rho_min'],rho_lower=g['rho_lower'],
                               mix=family.clock_drift_mix,EF=g['arc_components'],peak_EF=g['peak_components']))
            if g['rho_lower']>=.1*g['D_sample'] and g['delta8_over_Dsample']>=.2 and score(g)<best-1e-8:
                best=score(g);pick=(alpha,zz,pp,g,f.read_bytes(),family.clock_drift_mix)
        (dest/'trial.tmp').unlink(missing_ok=True)
        print(json.dumps(dict(stage='trials',step=it+1,rows=trials,accepted=pick[0] if pick else None)),flush=True)
        family.clock_drift_mix=current_mix
        if not pick:break
        _,z,p,geom,data,family.clock_drift_mix=pick;path=dest/f'step{it+1}.json';path.write_bytes(data)
    whole=audit(path,12,max(240,10*raw.k));pair=audit(path,3,max(96,4*raw.k),True)
    print(json.dumps(dict(stage='final',selected=path.name,sha=sha(path),whole=whole,pair_upper=pair['pair_upper'],
                          waist_drift=waist_drift_read(path) if args.free_clock_acceleration else None)),flush=True)
if __name__=='__main__':main()
