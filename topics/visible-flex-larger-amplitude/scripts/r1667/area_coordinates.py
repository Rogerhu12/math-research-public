"""Area-coordinate sphere development with a canonical Hamiltonian material map."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator, RectBivariateSpline
from scipy.optimize import least_squares
import d4 as phys

e=phys.e
B=phys.B
base_q=-np.pi/4
tau=2*np.pi

def bspline(theta,grid,values):
    n=len(grid)
    ext=np.r_[np.arange(-4,0),np.arange(n),np.arange(n,n+4)]
    return RectBivariateSpline(theta,tau*ext/n,values[:,ext%n],kx=3,ky=3,s=0)

class Design:
    def __init__(self,nt,nq,nrad,nharm,alpha):
        self.th=np.linspace(0,np.pi/2,nt)
        self.q=tau*np.arange(nq)/nq
        th=np.maximum(self.th,1e-6);s0=np.sin(th);z=np.cos(th)
        xx=-np.log(np.tan(th/2))/B
        self.raw=phys.world(xx,self.q+base_q,alpha)
        dx=(-1/(B*s0))[:,None,None]
        self.raw[3]=self.raw[3]*dx*dx+self.raw[1]*(z/(B*s0*s0))[:,None,None]
        self.raw[4]=self.raw[4]*dx
        self.raw[1]=self.raw[1]*dx
        self.raw[0][0,:,:2]=0.
        self.tags=[]
        wt=[];wx=[];wq=[];wxx=[];wxq=[];wqq=[]
        from numpy.polynomial import Chebyshev
        for j in range(nharm+1):
            k=2*j
            for i in range(nrad):
                if k==0 and i==0:continue
                p=Chebyshev.basis(i);val=p(2*z*z-1)
                vv=s0**k*val
                dv=-4*z*s0**(k+1)*p.deriv()(2*z*z-1)
                if k:dv+=k*z*s0**(k-1)*val
                dd=(4*s0**(k+2)-4*(2*k+1)*z*z*s0**k)*p.deriv()(2*z*z-1)
                dd+=16*z*z*s0**(k+2)*p.deriv(2)(2*z*z-1)
                if k:dd+=k*((k-1)*s0**(k-2)*z*z-s0**k)*val
                for parity in (['c','s'] if k else ['c']):
                    self.tags.append((i,k,parity))
                    if parity=='c':c=np.cos(k*self.q);d=-k*np.sin(k*self.q)
                    else:c=np.sin(k*self.q);d=k*np.cos(k*self.q)
                    wt.append(vv[:,None]*c);wx.append(dv[:,None]*c);wq.append(vv[:,None]*d)
                    wxx.append(dd[:,None]*c);wxq.append(dv[:,None]*d);wqq.append(-k*k*vv[:,None]*c)
        self.mat=np.asarray(wt);self.thmat=np.asarray(wx);self.qmat=np.asarray(wq)
        self.second=[np.asarray(t) for t in (wxx,wxq,wqq)]
    def field(self,coef):
        w,wx,wq=[np.tensordot(coef,m,axes=(0,0)) for m in (self.mat,self.thmat,self.qmat)]
        scale=np.exp(w)[...,None]
        f,x,q=self.raw[:3]
        y=scale*f;u=scale*(x+wx[...,None]*f);v=scale*(q+wq[...,None]*f)
        return y,u,v


    def physical_geometry(self,coef,sc):
        w,wx,wq,wxx,wxq,wqq=[np.tensordot(coef,m,axes=(0,0))[...,None]
                              for m in (self.mat,self.thmat,self.qmat,*self.second)]
        f,x,q,xx,xq,qq=self.raw;scale=sc*np.exp(w)
        y,u,v=self.field(coef);y,u,v=[sc*a for a in (y,u,v)]
        d2=[scale*(xx+2*wx*x+(wxx+wx*wx)*f),
            scale*(xq+wx*q+wq*x+(wxq+wx*wq)*f),
            scale*(qq+2*wq*q+(wqq+wq*wq)*f)]
        n=np.cross(u,v);dn=np.linalg.norm(n,axis=2);n=n/np.maximum(dn,1e-100)[...,None]
        E,F,G=[phys.dot(a,b) for a,b in ((u,u),(u,v),(v,v))]
        A,M,C=[-phys.dot(z,n) for z in d2];t=dn*dn
        tr=(A*G-2*M*F+C*E)/np.maximum(t,1e-100)
        kk=(A*C-M*M)/np.maximum(t,1e-100)
        kr=.5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr*tr-kk))
        weighted=y.copy();weighted[:,:,2]*=.12
        W=phys.dot(weighted,n)-.328*(n[:,:,0]**2+n[:,:,1]**2+.12*n[:,:,2]**2)
        return dict(sampled_curvature=float(np.max(kr[1:])),
                    sampled_328_weighted_margin=float(np.min(W[1:])),
                    sampled_support=float(np.min(phys.dot(y,n)[1:])),
                    sampled_twice_max_radius=2*float(np.max(np.linalg.norm(y,axis=2))))

class AreaChart:
    def __init__(self,design,coef,xyz=False):
        th=design.th;q=design.q
        y,u,v=design.field(coef)
        E,F,G=[phys.dot(a,b) for a,b in ((u,u),(u,v),(v,v))]
        den=np.linalg.norm(np.cross(u,v),axis=2)
        W=den.mean(axis=1);den[0]=0.;W[0]=0.
        if np.min(W[1:])<=0:raise ValueError('latitude collapse')
        p=cumulative_simpson(W,x=th,initial=0.);self.I=p[-1];p/=self.I
        if np.min(np.diff(p))<=0:raise ValueError('marginal area collapse')
        self.inv=PchipInterpolator(p,th)
        self.w=PchipInterpolator(th,W)
        aq=np.ones_like(den);aq[1:]=den[1:]/W[1:,None]
        freq=np.fft.fftfreq(len(q),1/len(q));freq[0]=1.
        ft=np.fft.fft(aq-1.,axis=1);ft[:,0]=0.
        correction=np.fft.ifft(ft/(1j*freq[None,:]),axis=1).real
        correction-=correction[:,0,None]
        self.spl=bspline(th,q,correction)
        self.tensors=[bspline(th,q,a) for a in (E,F,G)]
        self.position=None
        if xyz:
            co=np.cos(base_q+q);si=np.sin(base_q+q)
            self.position=[bspline(th,q,a) for a in
                           (y[:,:,0]*co-y[:,:,1]*si,y[:,:,0]*si+y[:,:,1]*co,y[:,:,2])]
    def sample(self,p,s,xyz=False):
        theta=self.inv(p)
        a=np.mod(s,tau);w=a.copy()
        for iteration in range(7):
            z=np.mod(w,tau)
            change=(w+self.spl.ev(theta,z)-a)/(1+self.spl.ev(theta,z,dy=1))
            w-=change
            if max(abs(change))<2e-12:break
        z=np.mod(w,tau);dq=1+self.spl.ev(theta,z,dy=1)
        if min(dq)<.03 or max(abs(w+self.spl.ev(theta,z)-a))>1e-7:raise ValueError('angular inversion')
        if xyz:return np.stack([sp.ev(theta,z) for sp in self.position],axis=1)
        dx=self.spl.ev(theta,z,dx=1);tt=dx/dq;dp=self.w(theta)/self.I
        E,F,G=[sp.ev(theta,z) for sp in self.tensors]
        return (E-2*tt*F+tt*tt*G)/dp**2,(F-tt*G)/(dp*dq),G/dq**2

def transports(p,s,values,tags):
    # Type-two generating function S(p,t)=p*t+H(p,t).
    # Interior controls are identically zero at the true pole and at the waist.
    from numpy.polynomial import Polynomial
    rr=Polynomial([0.,1.]);gates=[]
    cuts=[(.045,.58),(.28,.89),(.62,.985)]
    for i,(l,r) in enumerate(cuts):
        y=np.clip((p-l)/(r-l),0.,1.);kernel=(4*rr*(1-rr))**5
        active=(p>l)&(p<r)
        gates.append([kernel.deriv(k)(y)*active/(r-l)**k for k in (0,1,2)])
    t=s.copy()
    def jet(t):
        hp=np.zeros_like(s);ht=hp.copy();hpp=hp.copy();hpt=hp.copy();htt=hp.copy()
        for v,(i,k,par) in zip(values,tags):
            a,b,c=gates[i]
            if par=='s':f=np.sin(k*t);df=k*np.cos(k*t)
            else:f=np.cos(k*t);df=-k*np.sin(k*t)
            hp+=v*b*f;ht+=v*a*df;hpp+=v*c*f;hpt+=v*b*df;htt-=v*a*k*k*f
        return hp,ht,hpp,hpt,htt
    for i in range(9):
        hp,ht,hpp,hpt,htt=jet(t)
        if min(1+hpt)<.12:raise ValueError('canonical coordinate derivative')
        step=(t+hp-s)/(1+hpt);t-=step
        if np.max(abs(step))<3e-12:break
    hp,ht,hpp,hpt,htt=jet(t);pp=p+ht
    if min(pp)<=0 or max(pp)>1.+1e-11 or max(abs(t+hp-s))>2e-8:raise ValueError('canonical map domain')
    tq=1/(1+hpt);tp=-hpp*tq;rp=1+hpt+htt*tp;rs=htt*tq
    return pp,t,rp,rs,tp,tq

def gram(E,F,G,ref,ratio,rp,rs,tp,tq):
    a,b,c=ref
    aa=ratio*(E*rp**2+2*F*rp*tp+G*tp**2)
    bb=ratio*(E*rp*rs+F*(rp*tq+rs*tp)+G*tp*tq)
    cc=ratio*(E*rs**2+2*F*rs*tq+G*tq**2)
    det=a*c-b*b;z=cc/c;m=(bb-(b/c)*cc)/np.sqrt(det)
    xx=(c*aa-2*b*bb+b*b*cc/c)/det
    return xx,m,z

def evaluation_grid(n,m):
    z,w=np.polynomial.legendre.leggauss(n)
    p=np.repeat((z+1)/2,m);s=np.tile(tau*(np.arange(m)+.37)/m,n)
    return p,s,np.repeat(w/(2*m),m)

def main():
    word=os.environ['UNIFORM_WORD']
    nt,nq,nrad,nh,ng,ns,budget={'first':(65,64,2,2,12,24,14),
                                'second':(97,96,3,3,17,34,18)}[word]
    ht=[(i,k,z) for i in range(3) for k in [2,4] for z in ['c','s']]
    target=Design(nt,nq,nrad,nh,e)
    nr=len(target.tags);nx=nr+len(ht)
    ref=AreaChart(target,np.zeros(nr));p,s,weight=evaluation_grid(ng,ns)
    g0=ref.sample(p,s)
    nf=Design(2*nt-1,2*nq,nrad,nh,e);fine0=AreaChart(nf,np.zeros(nr),True)
    pp,ss,ww=evaluation_grid(33,72);pp=np.r_[pp,np.ones(72)];ss=np.r_[ss,tau*np.arange(72)/72]
    gf=fine0.sample(pp,ss);cache=np.zeros(nx);records=[];arrays={}
    for phase in range(5):
        alpha=0. if phase==4 else e*np.cos(phase*np.pi/8)
        raw=Design(nt,nq,nrad,nh,alpha)
        active=[i for i,tag in enumerate(raw.tags) if phase!=4 or tag[-1]=='c']
        active.extend(nr+i for i,tag in enumerate(ht) if phase!=4 or tag[-1]=='s')
        cache[~np.isin(np.arange(nx),active)]=0.
        def residual(v,full=False):
            c=cache.copy();c[active]=v
            try:
                rawc=AreaChart(raw,c[:nr]);u,z,rp,rs,tp,tq=transports(p,s,c[nr:],ht)
                ex,off,lat=gram(*rawc.sample(u,z),g0,ref.I/rawc.I,rp,rs,tp,tq)
                if min(lat)<=0:raise ValueError('positive metric')
                # At exact equal area this squared residual is trace minus two.
                f=np.r_[np.sqrt(weight/lat)*(lat-1),np.sqrt(weight/lat)*off]
                if word=='second':
                    geo=raw.physical_geometry(c[:nr],np.sqrt(ref.I/rawc.I))
                    f=np.r_[f,.35*max(0.,geo['sampled_curvature']-3.04),
                            3.*max(0.,-geo['sampled_328_weighted_margin'])]
                if not np.isfinite(f).all():raise ValueError('finite anisotropy')
                return f
            except (ValueError,FloatingPointError):
                return np.full(2*len(p)+(2 if word=='second' else 0),1e3+np.linalg.norm(v))
        start=cache[active].copy()
        if phase:
            bound=np.r_[np.full(nr,.32),np.full(len(ht),.011)][active]
            fit=least_squares(residual,start,bounds=(-bound,bound),max_nfev=budget,
                              diff_step=2e-5,xtol=2e-9,ftol=2e-9,gtol=2e-9)
            cache[active]=fit.x;nfev=fit.nfev
        else:nfev=0
        rawf=Design(2*nt-1,2*nq,nrad,nh,alpha);chart=AreaChart(rawf,cache[:nr],True)
        u,z,rp,rs,tp,tq=transports(pp,ss,cache[nr:],ht)
        xx,off,lat=gram(*chart.sample(u,z),gf,fine0.I/chart.I,rp,rs,tp,tq)
        density=xx*lat-off*off;oper=.5*abs(xx+lat-2)+np.hypot(.5*(xx-lat),off)
        energy=.5*np.sum(ww*(xx[:-72]+lat[:-72]-2))
        # Independently differentiate the actual developed XYZ in its two material area variables.
        def state(pa,qa,trial):
            if not trial:return fine0.sample(pa,qa,True)
            u,z,*_=transports(pa,qa,cache[nr:],ht)
            return np.sqrt(fine0.I/chart.I)*chart.sample(u,z,True)
        pa=pp[:-72];qa=ss[:-72];h=2e-5
        def rows(trial):
            du=(state(pa+h,qa,trial)-state(pa-h,qa,trial))/(2*h)
            dv=(state(pa,qa+h,trial)-state(pa,qa-h,trial))/(2*h)
            return phys.dot(du,du),phys.dot(du,dv),phys.dot(dv,dv)
        ro=rows(False);rw=rows(True);wx,wo,wz=gram(*rw,ro,1.,1.,0.,0.,1.)
        full=.5*abs(wx+wz-2)+np.hypot(.5*(wx-wz),wo)
        row=dict(alpha=alpha,phase=phase,evaluations=nfev,
                 training=float(np.linalg.norm(residual(cache[active]))),
                 mean_trace_excess=float(energy),max_geometric_gram=float(oper.max()),
                 max_developed_xyz_gram=float(full.max()),
                 xyz_area_squared_error=float(np.max(abs(wx*wz-wo*wo-1))),
                 area_squared_error=float(np.max(abs(density-1))),
                 scale=float(np.sqrt(fine0.I/chart.I)))
        row.update(rawf.physical_geometry(cache[:nr],row['scale']))
        records.append(row);arrays['phase_'+str(phase)]=cache.copy()
        print('PHYSICAL_EQUAL_AREA',json.dumps(row,allow_nan=False),flush=True)
        Path('equal_area.json').write_text(json.dumps(records,allow_nan=False)+'\n')
        np.savez_compressed('equal_area.npz',**arrays)
if __name__=='__main__':main()
