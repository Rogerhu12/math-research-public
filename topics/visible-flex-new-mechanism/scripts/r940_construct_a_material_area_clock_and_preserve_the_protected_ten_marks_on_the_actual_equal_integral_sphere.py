"""Build an equiareal material correspondence of the measured spheres, and correct its traceless strain by genuine area-preserving twists."""
import json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev,Legendre
from scipy.fft import dct
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import linprog
from scipy.linalg import qr
import r940_connect_the_actual_spherical_curvature_regions_before_selecting_the_entire_physical_time_path as geo
joint,prev,pair,last=geo.joint,geo.prev,geo.pair,geo.last
tau=2*np.pi

def columns(x):
    return x.transpose(0,2,1)

def frame(c,f):
    r=np.sqrt(np.maximum(0.,1-c*c))
    return np.stack((np.column_stack((c*np.cos(f),c*np.sin(f),-r)),
                     np.column_stack((-np.sin(f),np.cos(f),0*f))),axis=2)

def point(c,f):
    r=np.sqrt(np.maximum(0.,1-c*c));return np.column_stack((r*np.cos(f),r*np.sin(f),c))

class Grid:
    def __init__(self,axes,n):
        self.n=n;i=np.arange(-5,n+6);f=np.arange(2*n)*np.pi/n
        self.x=i*np.pi/n;xx,ff=np.meshgrid(self.x,f,indexing='ij')
        p=np.stack((np.sin(xx)*np.cos(ff),np.sin(xx)*np.sin(ff),np.cos(xx)),axis=-1)
        self.raw=last.RawGeometry(axes,p.reshape(-1,3)).B

class Clock:
    def __init__(self,grid,sc):
        self.sc=sc;u,g,h,a,b,d=grid.raw@sc.c
        w=np.sqrt(u*u+g*g+h*h)
        tr=u/w*(a+d-(a*g*g+2*b*g*h+d*h*h)/w**2);det=u**4*(a*d-b*b)/w**4
        den=(w/u**3)*(sc.s**2+sc.s*sc.d*tr+sc.d**2*det)
        n=grid.n;den=den.reshape(-1,2*n);assert den.min()>0
        b=den.mean(axis=1);co=dct(b[5:n+6],type=1)/n;co[[0,-1]]/=2
        self.b=Chebyshev(co);self.I=self.b.integ(lbnd=-1);self.f=2/self.I(1.)
        self.area=2*np.pi*self.I(1.)
        cf=np.fft.rfft(den/b[:,None]-1.,axis=1);cf[:,0]=0;cf[:,-1]=0;cf[:,1:]/=(1j*np.arange(1,n+1))
        h=np.fft.irfft(cf,n=2*n,axis=1);ext=np.arange(-5,2*n+6)
        self.h=RectBivariateSpline(grid.x,ext*np.pi/n,h[:,ext%(2*n)],kx=5,ky=5,s=0)
        self.peak=np.max(abs(h))+.02
    def sh(self,x,f,dx=0,dy=0):
        return self.h.ev(x,f%tau,dx=dx,dy=dy)
    def differential(self,c,f,C,F):
        t=np.arccos(np.clip(c,-1,1));r=np.sqrt(np.maximum(0.,1-c*c));R=np.sqrt(np.maximum(0.,1-C*C))
        good=(r>5e-8)&(R>5e-8);s=np.sqrt(self.f*self.b(c));k=s.copy()
        np.divide(R,r,out=k,where=good)
        D=np.zeros((len(c),2,2));D[:,0,0]=self.f*self.b(c)/k
        D[:,1,1]=k*(1+self.sh(t,f,dy=1));D[:,1,0]=R*self.sh(t,f,dx=1)
        D[~good,1,1]=s[~good];D[~good,1,0]=0
        return D
    def forward(self,p):
        c=np.clip(p[:,2],-1,1);f=np.arctan2(p[:,1],p[:,0]);t=np.arccos(c)
        C=np.clip(self.f*self.I(c)-1,-1,1);F=f+self.sh(t,f);C[abs(c)==1]=c[abs(c)==1]
        q=point(C,F);D=self.differential(c,f,C,F)
        return q,frame(C,F)@D@columns(frame(c,f))
    def inverse(self,p):
        C=np.clip(p[:,2],-1,1);F=np.arctan2(p[:,1],p[:,0]);c=C.copy()
        lo=np.full_like(c,-1.);hi=-lo
        for _ in range(24):
            d=self.f*self.I(c)-1-C;lo=np.where(d<0,c,lo);hi=np.where(d>0,c,hi)
            zz=c-d/(self.f*self.b(c));c=np.where(abs(d)<3e-14,c,np.where((lo<=zz)&(zz<=hi),zz,(lo+hi)/2))
        c[abs(C)==1]=C[abs(C)==1];x=np.arccos(c);f=F.copy()
        lo=F-self.peak;hi=F+self.peak
        for _ in range(24):
            d=f+self.sh(x,f)-F;lo=np.where(d<0,f,lo);hi=np.where(d>0,f,hi)
            z=f-d/(1+self.sh(x,f,dy=1));f=np.where(abs(d)<3e-14,f,np.where((lo<=z)&(z<=hi),z,(lo+hi)/2))
        assert np.max(abs(self.f*self.I(c)-1-C))<1e-8 and np.max(abs(f+self.sh(x,f)-F))<1e-8
        q=point(c,f);D=self.differential(c,f,C,F)
        return q,frame(c,f)@np.linalg.inv(D)@columns(frame(C,F))
    def world(self,p):
        raw,A=self.inverse(p);g,y,_=self.sc.metric(raw);B=columns(joint.local_frame(raw))@A
        return columns(B)@g@B,y

def unit(a):
    return a/np.linalg.norm(a,axis=-1,keepdims=True)

def profiles(x,z,d):
    if d>=0:
        p=Legendre.basis(d);return p(x),p.deriv()(x)
    val=np.ones_like(x);der=np.zeros_like(x)
    for b in z:
        s=x-b;g=.16;h=(b/g)**2;L=s*s+h*x*x
        v=s*s/L;v1=2*b*h*x*s/L**2;der=der*v+val*v1;val*=v
    return val,der

def twist(p,D,a,amp,d,protected=()):
    x=p@a;w,dw=profiles(x,protected,d);th=amp*w;cs=np.cos(th);sn=np.sin(th)
    def rotate(v):
        return v*cs[:,None]+np.cross(a,v)*sn[:,None]+(v@a*(1-cs))[:,None]*a
    q=rotate(p)
    J=np.stack([rotate(D[:,:,i]) for i in range(D.shape[2])],axis=2)
    J+=np.cross(a,q)[:,:,None]*(amp*dw)[:,None,None]*(a@D)[:,None,:]
    return q,J

def chain(p,D,steps,factor=1.):
    for a,amp,d,frozen in steps:
        p,D=twist(p,D,a,amp*factor,d,frozen)
    return p,D

def fields(p,D,bank):
    VV=[];DD=[]
    for a,d in bank:
        s=p@a;v,w=profiles(s,(),d);v0=np.cross(a,p)
        V=v[:,None]*v0
        dV=np.stack([np.cross(a,D[:,:,i]) for i in range(D.shape[2])],axis=2)*v[:,None,None]
        dV+=v0[:,:,None]*w[:,None,None]*(a@D)[:,None,:]
        VV.append(V);DD.append(dV)
    return np.stack(VV,axis=1),np.stack(DD,axis=1)

def propose(n,D,steps,delta,bank):
    new=[(a,f,d,[]) for f,(a,d) in zip(delta,bank) if abs(f)>1e-11]
    p,J=chain(n,D,new);return p,J,steps+new

def exact_finish(start,target):
    n=start.copy();D=joint.local_frame(n);steps=[];old=[];errors=[]
    candidates=joint.sphere(2)[0]
    def leg(p,q,known):
        ax=np.cross(p,q);v=np.linalg.norm(ax)
        if v<1e-13:return 1e20,None
        a=ax/v;d=np.arctan2(v,np.clip(p@q,-1,1));h=np.array([g@a for g in known])
        score=d*(1+1/max(.000000001,min(abs(h),default=1.)))
        return (score,(a,d,-1,h.tolist())) if min(abs(h),default=1.)>.00001 else (1e20,None)
    for _ in range(len(n)):
        j=max(set(range(len(n)))-set(old),key=lambda i:np.linalg.norm(n[i]-target[i]))
        p=n[j];q=target[j];known=target[old]
        best,single=leg(p,q,known);ls=[single] if single else []
        if np.linalg.norm(p-q)<1e-13:ls=[];best=0.
        if best>.2:
            for z in candidates:
                c,l=leg(p,z,known);b,k=leg(z,q,known)
                if c+b<best:best=c+b;ls=[l,k]
        assert best<1e18
        for step in ls:
            n,D=chain(n,D,[step]);steps.append(step)
        old.append(j);errors.append(np.max(np.linalg.norm(n[old]-target[old],axis=1)))
    return steps,errors

def strain(clock,n,D):
    g,x=clock.world(n);A=columns(D)@g@D;v,P=np.linalg.eigh(A)
    return g,x,v,P

def fix_marks(p,T,bank):
    n=p.copy();D=joint.local_frame(n);steps=[]
    for _ in range(32):
        res=(n-T).ravel();old=max(np.linalg.norm(n-T,axis=1))
        if old<3e-7:break
        V,_=fields(n,D,bank);J=V.transpose(0,2,1).reshape(len(res),-1)
        ids=qr(J,pivoting=True,mode='economic')[2][:min(J.shape[0]+3,J.shape[1])]
        ds=np.zeros(len(bank));ds[ids]=np.linalg.lstsq(np.vstack([J[:,ids],np.eye(len(ids))*.014]),np.r_[-res,np.zeros(len(ids))],rcond=2e-10)[0]
        fac=min(1.,.75/max(1e-12,np.max(abs(ds))))
        for frac in fac*.5**np.arange(10):
            v,E,ts=propose(n,D,steps,frac*ds,bank)
            if max(np.linalg.norm(v-T,axis=1))<old-1e-11:n,D,steps=v,E,ts;break
        else:break
    fit=max(np.linalg.norm(n-T,axis=1));extra,errs=exact_finish(n,T)
    return steps+extra,fit,max(errs)

def reduce_shear(clock,p,D,bank,steps,max_steps):
    accepted=[]
    for it in range(max_steps):
        g,_,v,P=strain(clock,p,D);base=np.max(v[:,1])
        ids=np.argpartition(v[:,1],-min(180,len(p)))[-min(180,len(p)):]
        x=p[ids];F=joint.local_frame(x);h=2e-5;ds=[]
        for i in range(2):
            plus=clock.world(unit(x+h*F[:,:,i]))[0];minus=clock.world(unit(x-h*F[:,:,i]))[0];ds.append((plus-minus)/(2*h))
        # World tensor is evaluated on both deformed angular coordinates. The material columns move as well.
        V,JD=fields(x,D[ids],bank);proj=np.einsum('nik,nbi->nbk',F,V)
        z=np.einsum('nia,na->ni',D[ids],P[ids,:,1]);gz=np.einsum('nij,nj->ni',g[ids],z)
        Ji=2*np.einsum('ni,nbia,na->nb',gz,JD,P[ids,:,1])
        for i in range(2):Ji+=proj[:,:,i]*np.einsum('ni,nij,nj->n',z,ds[i],z)[:,None]
        cap=.08;A=np.column_stack((Ji,-Ji,-np.ones(len(x))));k=len(bank)
        lp=linprog(np.r_[np.full(2*k,.0004),1.],A_ub=np.vstack((A,np.r_[np.ones(2*k),0.])),b_ub=np.r_[-v[ids,1],cap],bounds=[(0,.045)]*(2*k)+[(1,None)],method='highs')
        if not lp.success:break
        dd=lp.x[:k]-lp.x[k:2*k]
        for a in .5**np.arange(9):
            q,V0,new=propose(p,D,steps,a*dd,bank);vv=strain(clock,q,V0)[2];score=vv[:,1].max()
            if score<base-1e-6:break
        else:break
        p,D,steps=q,V0,new;accepted.append([base,score,float(a)])
    return steps,accepted

def packed(steps):
    return [[np.asarray(a).tolist(),float(b),int(d),np.asarray(h).tolist()] for a,b,d,h in steps]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda s:np.load(next(root.rglob(s)));cur=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz');par=get('changed-complete-registered-three-integral-movie.npz')
    axes=get('analytic-reciprocal-sphere-6-0.npz')['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*j+1 for j in range(6)])))
    ang,wt=joint.quad(cfg['quadrature']);tab=m.tab(ang);basis=last.RawGeometry(axes,ang).B;v=cur['donor'];target=float(cur['target'])
    c0=cur['coeff'][0];delta=float(bal['offset'])
    p,dd,area,M,lo=geo.moments(basis@c0,0*basis[:,:,0],basis@v,wt,0.,0.,True);ref=np.array([M,M*M-4*np.pi*area])
    def section(t):
        c=prev.fit_mass(last.mix(t,cur['coeff']),v,tab,wt,target)[0];return prev.Section(m,c,delta,tab,wt,v,ref)
    grids=[Grid(axes,n) for n in cfg['grids']];ini=section(0.);fin=section(1.)
    ids=np.flatnonzero(np.max(bal['weights'],axis=0)>1e-13);marks=unit(bal['material'][ids]);rawend=pair.maps(par,cur,bal,marks,1.)[0]
    cand=joint.sphere(1)[0];bank=[(np.eye(3)[k],0) for k in range(3)]+[(a,k) for k in (1,2,3,4) for a in cand if a[np.argmax(abs(a))]>0]
    fix=Clock(grids[-1],ini);fm=fix.forward(marks)[0];tm=Clock(grids[-1],fin).forward(rawend)[0]
    base,approximated,err=fix_marks(fm,tm,bank)
    print('SAME TEN MATERIAL MARKS BY EXACT SPHERE-AREA TWISTS',len(marks),len(base),approximated,err,flush=True)
    (out/'end-twists-carrying-the-certified-original-marks.json').write_text(json.dumps(packed(base)))
    n=joint.sphere(cfg['work'])[0];g,x,_=ini.metric(n);L=columns(np.linalg.inv(np.linalg.cholesky(g)))
    c0=Clock(grids[0],ini);y,J=c0.forward(n);D=J@joint.local_frame(n)@L;table=[];record=[];st=np.linspace(0,1,cfg['stations'])
    for it,t in enumerate(st):
        sc=section(t);c=Clock(grids[0],sc);p,dp=chain(y,D,base,t)
        raw=strain(c,p,dp)[2];new,hist=([],[]) if it in (0,len(st)-1) else reduce_shear(c,p,dp,bank,[],cfg['steps'])
        table.append(new);record.append([t,len(hist),min(raw[:,0]),max(raw[:,1]),hist[-1][1] if hist else max(raw[:,1])])
        print('MEASURED AREA-PRESERVING HAMILTONIAN SECTION',record[-1],flush=True)
        (out/'shear-steps-on-the-exact-spherical-area-clock.json').write_text(json.dumps([packed(s) for s in table]))
    n=joint.sphere(cfg['test'])[0];g0,x0,_=ini.metric(n);P=joint.local_frame(n)@columns(np.linalg.inv(np.linalg.cholesky(g0)))
    nm=marks;weights=bal['weights'][:,ids].copy();weights/=weights.sum(axis=1)[:,None];xmark=ini.metric(nm)[1]
    evaluation=[]
    for k in range(len(grids)):
        c0=Clock(grids[k],ini);y,J=c0.forward(n);D=J@P
        for t in np.unique(np.r_[st,np.linspace(0,1,cfg['times'])]):
            j=min(len(st)-2,int(t*(len(st)-1)));h=(t-st[j])/(st[j+1]-st[j])
            c=Clock(grids[k],section(t));p,dp=chain(y,D,base,t)
            p,dp=chain(p,dp,table[j],1-h);p,dp=chain(p,dp,table[j+1],h)
            met,xx,e,vec=strain(c,p,dp);det=e.prod(axis=1)
            evaluation.append([k,t,float(min(e[:,0])),float(max(e[:,1])),float(min(det)),float(max(det)),c.area])
        yy,JJ=c0.forward(nm);yy,JJ=chain(yy,JJ,base)
        re,cj=c.inverse(yy);ym=fin.metric(re)[1];mm=[]
        for wi,sign in zip(weights,(1.,-1.)):
            a=xmark-wi@xmark;b=ym-wi@ym;U,s,V=np.linalg.svd((a*wi[:,None]).T@b)
            cap=s[0]+s[1]+sign*np.linalg.det(U@V)*s[2]
            mm.append(float(np.sqrt(max(0,wi@(np.sum(a*a+b*b,axis=1))-2*cap))))
        print('TRUE END MARKS AFTER SPHERICAL AREA TRANSPORT',k,float(np.max(np.linalg.norm(re-rawend,axis=1))),mm,flush=True)
    z=np.asarray(evaluation);print('FULL METRIC AFTER THE COMPLETE EQUAL-AREA SPHERICAL REGISTRATION',json.dumps([dict(grid=nn,spectrum=[z[z[:,0]==k,2].min(),z[z[:,0]==k,3].max()],det=[z[z[:,0]==k,4].min(),z[z[:,0]==k,5].max()]) for k,nn in enumerate(cfg['grids'])]),flush=True)
    np.savez_compressed(out/'true-spherical-area-clock-and-hamiltonian-shear-response.npz',registered=z,stations=record,material=nm,terminal=re,weights=weights)
if __name__=='__main__':main()
