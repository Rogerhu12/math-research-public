"""Physical mirror rails, two-variable scalar jets, and the authentic moving cylinder chart for the new shallow cap."""
import numpy as np
from numpy.polynomial import Polynomial as P
from scipy.special import roots_legendre
from itertools import combinations
import r940_fit_a_complete_nonflat_polar_disk_to_the_actual_closed_rectifying_rim_with_exact_two_jet_sewing_and_joint_full_triangle_metric_updates as app

S=2.;alpha=.54;Rb=S*np.sin(alpha);dx=S*np.cos(alpha);ge=alpha-np.pi/2
K=1/.997;ramp=.008;nodes,weights=roots_legendre(20);nodes=(nodes+1)/2;weights/=2
vpoly=P([0,1]);prim=P([0,0,0,0,2.5,-3,1])
def pseg(a,b):
    if abs(a-b)<1e-14:return []
    k=np.sign(b-a)*K;w=min(ramp,abs(b-a)/K);q=abs(b-a)/K-w
    return [(w,P([a])+k*w*prim),(q,P([a+k*w/2])+q*k*vpoly),(w,P([b-k*w/2])+k*w*(vpoly-prim))]
def arc(T,p,z):
    z=np.asarray(z);ph=p(z[...,None]*nodes);return np.stack((np.cos(ph)@weights,np.sin(ph)@weights),axis=-1)*(z*T)[...,None]
class Rail:
    def __init__(self,rim,w):
        f=rim.jet([app.W],[w['plane']*np.pi/2])[:,0];er=np.array([0.,float(w['plane']),float(1-w['plane'])])
        self.pos=np.array([f[0,0],(f[0]-[0,0,app.native.disk.HEIGHT])@er]);g=np.arctan2(f[1]@er,f[1,0])
        a,b=w['angles'];h=np.array([g,a,(a+b)/2,b,ge+ramp/(2*S)]);dirs=np.stack([np.cos(h),np.sin(h)],axis=1)
        turns=[pseg(i,j) for i,j in zip(h[:-1],h[1:])]+[[(ramp,P([h[-1]])-ramp/S*prim)]]
        turns=[[v for v in q if v[0]>1e-15] for q in turns]
        X=sum((arc(T,p,1.) for q in turns for T,p in q),start=np.zeros(2))
        tt=sum(T for q in turns for T,p in q);C=np.array([w['center']+dx,Rb]);self.target=C
        tal=np.r_[w['length']-tt,C-self.pos-X];A=np.row_stack((np.ones(5),dirs.T));cand=[]
        for ids in combinations(range(5),3):
            kk=list(ids);oo=[j for j in range(5) if j not in ids];M=A[:,kk]
            if abs(np.linalg.det(M))<1e-8:continue
            du=np.array(w['duration']);du[kk]=np.linalg.solve(M,tal-A[:,oo]@du[oo]);cand.append((du.min(),du))
        _,du=max(cand,key=lambda x:x[0]);assert du.min()>0
        self.parts=[];self.cumulative=[self.pos.copy()]
        for j,q in enumerate(turns):
            for T,p in [(du[j],P([h[j]])),*q]:
                self.parts.append((T,p));self.cumulative.append(self.cumulative[-1]+arc(T,p,1.))
        self.cumulative=np.array(self.cumulative);assert abs(self.cumulative[-1]-C).max()<2e-12
    def at(self,t):
        t=np.asarray(t);x=self.pos[0]+t*(self.target[0]-self.pos[0]);idx=np.clip(np.searchsorted(self.cumulative[:,0],x,side='right')-1,0,len(self.parts)-1)
        y=np.empty_like(x);zp=y.copy();zpp=y.copy()
        for j in np.unique(idx):
            sel=idx==j;T,p=self.parts[j];goal=x[sel]-self.cumulative[j,0];lo=np.zeros_like(goal);hi=np.ones_like(lo)
            for _ in range(45):
                v=(lo+hi)/2;mask=arc(T,p,v)[:,0]<goal;lo=np.where(mask,v,lo);hi=np.where(mask,hi,v)
            v=(lo+hi)/2;ang=p(v);y[sel]=self.cumulative[j,1]+arc(T,p,v)[:,1]
            yp=np.tan(ang);Rpp=p.deriv()(v)/T/np.cos(ang)**3;D=self.target[0]-self.pos[0]
            zp[sel]=D*yp/y[sel];zpp[sel]=D**2*(Rpp/y[sel]-(yp/y[sel])**2)
        assert np.all(y>0)
        return np.log(y),zp,zpp

class J:
    __array_priority__=200
    def __init__(self,y):
        self.v=np.array(y);assert self.v.shape[0]==6
    @classmethod
    def param(cls,x,k):
        x=np.asarray(x);q=np.zeros((6,)+x.shape);q[0]=x
        if k:q[k]=1
        return cls(q)
    def __add__(self,b):
        if isinstance(b,J):return J(self.v+b.v)
        q=self.v.copy();q[0]+=b;return J(q)
    __radd__=__add__
    def __neg__(self):return J(-self.v)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,y):
        if not isinstance(y,J):return J(self.v*y)
        a=self.v;b=y.v;z=a*b[0]+b*a[0];z[0]=a[0]*b[0]
        z[3]+=2*a[1]*b[1];z[4]+=a[1]*b[2]+a[2]*b[1];z[5]+=2*a[2]*b[2];return J(z)
    __rmul__=__mul__
    def __truediv__(self,b):return self*(b.fn(1/b.v[0],-1/b.v[0]**2,2/b.v[0]**3) if isinstance(b,J) else 1/b)
    def fn(self,y,p,q):
        z=self.v*p;z[0]=y;z[3]+=q*self.v[1]**2;z[4]+=q*self.v[1]*self.v[2];z[5]+=q*self.v[2]**2;return J(z)
    def poly(self,p):
        x=self.v[0];return self.fn(p(x),p.deriv()(x),p.deriv(2)(x))
    def sin(self):return self.fn(np.sin(self.v[0]),np.cos(self.v[0]),-np.sin(self.v[0]))
    def cos(self):return self.fn(np.cos(self.v[0]),-np.sin(self.v[0]),-np.cos(self.v[0]))
    def log(self):
        x=self.v[0];return self.fn(np.log(x),1/x,-1/x**2)
    def exp(self):
        y=np.exp(self.v[0]);return self.fn(y,y,y)
def compose(f,a,b):
    A=a.v;B=b.v;z=A*f[1]+B*f[2];z[0]=f[0]
    z[3]+=f[3]*A[1]**2+2*f[4]*A[1]*B[1]+f[5]*B[1]**2
    z[4]+=f[3]*A[1]*A[2]+f[4]*(A[1]*B[2]+A[2]*B[1])+f[5]*B[1]*B[2]
    z[5]+=f[3]*A[2]**2+2*f[4]*A[2]*B[2]+f[5]*B[2]**2
    return J(z)
def charts(F):
    z=F[:,:,2]+1j*F[:,:,1];z[0]-=app.native.disk.HEIGHT
    q=z/z[0];q[0]=np.log(z[0]);q[3]-=q[1]**2;q[4]-=q[1]*q[2];q[5]-=q[2]**2
    return F[:,:,0],q.imag,q.real
def inv(f,A,B):
    n=f.shape[1];u=np.stack((A[1:3].T,B[1:3].T),axis=2);v=np.linalg.inv(u);p=np.einsum('nij,nj->ni',v,f[1:3].T)
    h=f[3:]-A[3:]*p[:,0]-B[3:]*p[:,1];h=h[[0,1,1,2]].T.reshape(n,2,2)
    m=v@h@v.swapaxes(1,2);return np.vstack((f[0],p.T,m[:,0,0],m[:,0,1],m[:,1,1]))
def sraw(n):
    s=np.zeros((6,n));s[1]=1;return s
class Chart:
    def __init__(self,rim):
        self.rim=rim
        theta=np.linspace(0,2*np.pi,8193);_,B,_=charts(rim.jet(np.full(len(theta),app.W),theta))
        self.bt=np.unwrap(B[0]);self.lt=theta
    def invert(self,s,b,theta=None):
        b=np.asarray(b);s=np.broadcast_to(s,b.shape);t=np.interp(b%(2*np.pi),self.bt,self.lt) if theta is None else theta.copy()
        for _ in range(5):
            F=self.rim.jet(s,t);X,B,L=charts(F);err=(B[0]-b+np.pi)%(2*np.pi)-np.pi
            if abs(err).max()<6e-14:break
            t-=err/B[2]
        return [X,B,L,t,s]
    def state(self,s,b):
        X,B,L,t,v=self.invert(s.v[0],b.v[0])
        SR=sraw(len(t));xx=inv(X,SR,B);ll=inv(L,SR,B)
        return compose(xx,s,b),compose(ll,s,b),t
    def source(self,x,b,t,s):
        for _ in range(8):
            X,B,L=charts(self.rim.jet(s,t));diff=np.stack((x.v[0]-X[0],(b.v[0]-B[0]+np.pi)%(2*np.pi)-np.pi),axis=1)
            if abs(diff).max()<8e-14:break
            jac=np.stack((X[1:3],B[1:3]),axis=0).transpose(2,0,1);d=np.linalg.solve(jac,diff[...,None])[...,0];s+=d[:,0];t+=d[:,1]
        return compose(inv(L,X,B),x,b)

class Fourier:
    def __init__(self,values,m):
        c=np.fft.rfft(values)/len(values);self.c=c[:m+1].copy();self.c[1:]*=2
        self.k=np.arange(len(self.c))
    def at(self,t):
        z=np.exp(1j*t.v[0][:,None]*self.k)
        return t.fn(*[(z@(self.c*(1j*self.k)**j)).real for j in range(3)])
def hfun(m):
    T=P([0,1]);V=1-T
    return V**m*(1+m*T+m*(m+1)*T**2/2),T*V**m*(1+m*T),T**2*V**m/2
step=P([0,0,0,10,-15,6])
def restrict(a,q):return J(a.v[:,q])
class Disk:
    def __init__(self,lam,witnesses,m=12,modes=160):
        self.r=app.Rim(lam);self.chart=Chart(self.r)
        self.rail=[Rail(self.r,w) for w in witnesses];self.c=witnesses[0]['center'];self.cx=self.c+dx
        self.values=[]
        for t in (0,1):
            self.values.append(np.array([[float(v[0]) for v in rail.at(np.array([float(t)]))] for rail in self.rail]))
        b=np.linspace(0,2*np.pi,2048,endpoint=False);X,B,L,t,tr=self.chart.invert(app.W,b);ls=inv(L,X,B)
        self.tr=[Fourier(ls[j],modes) for j in (1,3)]
        self.h=hfun(m)
        test=J.param(np.array([0.,np.pi/2]),2);self.side=[];self.fix=[]
        for j,q in enumerate(self.tr):
            true=ls[[1,3][j],[0,512]];self.fix.append(true-q.at(test).v[0])
        self.side=[(r.pos[1],np.tan(r.parts[0][1](0))) for r in self.rail]
        b1=S*alpha*np.sin(alpha);b2=-S*alpha**2*np.cos(alpha)
        self.g=(vpoly**3*(b1+(3*b1-b2)*(1-vpoly))).integ()
    def core(self,t,b):
        a=(2-t)*alpha;R=a.sin()*S
        return np.stack([(a.cos()*S+self.c).v,(R*b.sin()).v,(R*b.cos()+app.native.disk.HEIGHT).v],axis=2)
    def jet(self,t,theta):
        t,theta=np.broadcast_arrays(np.asarray(t),np.asarray(theta));t=t.ravel();theta=theta.ravel()
        W=np.empty((6,len(t),3));inner=t>=1
        if inner.any():W[:,inner]=self.core(J.param(t[inner],1),J.param(theta[inner],2))
        if np.all(inner):return W
        u=J.param(t[~inner],1);th=J.param(theta[~inner],2);n=len(u.v[0]);wid=.0003;span=.0006
        v=np.minimum(u.v[0]/span,1.);q=P([0,2,0,-2,1]);p=u.fn(wid*q(v),wid/span*q.deriv()(v)*(v<1),wid/span**2*q.deriv(2)(v)*(v<1))
        ss=p+app.W;d0=J.param(np.full(n,app.W),0);d1=d0+wid
        _,bo,_=charts(self.r.jet(ss.v[0],th.v[0]));bo[0]=th.v[0]+(bo[0]-th.v[0]+np.pi)%(2*np.pi)-np.pi
        bm=compose(bo,ss,th);g=u.poly(step);b=bm+g*(th-bm)
        xb,l0,theta0=self.chart.state(d0,b);xs,_,_=self.chart.state(ss,b);xf,_,_=self.chart.state(d1,b)
        x=xs+(self.cx-xf-self.g(1.))*g+u.poly(self.g);D=self.cx-xb;d=x-xb
        t0=d/D;v=t0.v[0]
        if v.min()< -1e-10 or v.max()>1+1e-10:raise ArithmeticError(('radial clock',float(v.min()),float(v.max())))
        v=np.clip(v,0,1);basis=b.sin()*b.sin();join=lambda a,z:a+(z-a)*basis
        H=join(*[t0.fn(*rr.at(v)) for rr in self.rail])
        a1,a2=[c.at(b)+join(*d) for c,d in zip(self.tr,self.fix)]
        ca1=np.tan(ge)/Rb;ca2=-1/(S*np.cos(ge)**3*Rb)-ca1**2
        end=[[l0,D*a1,D*D*a2],[np.log(Rb),D*ca1,D*D*ca2]]
        for j,z in enumerate(end):
            tloc=t0 if j==0 else 1-t0
            for k,h in enumerate(self.h):
                V=self.values[j][:,k];target=z[k]-join(V[0],V[1])
                H=H+((-1 if j and k==1 else 1)*tloc.poly(h))*target
        # Restore the actual physical C2 germ, including mixed and angular derivatives.
        eps=.00035;ix=d.v[0]<eps
        if ix.any():
            dl=restrict(d,ix);bl=restrict(b,ix);xl=restrict(xb,ix);s0=np.full(ix.sum(),app.W)
            old=J.param(np.zeros(ix.sum()),0)
            for j,wt in ((1,6),(2,-8),(3,3)):
                old=old+self.chart.source(xl-j*dl,bl,theta0[ix].copy(),s0.copy())*wt
            base=restrict(l0,ix)+restrict(a1,ix)*dl+.5*restrict(a2,ix)*dl*dl
            mirror=[]
            for radius,yp in self.side:
                line=J.param(np.zeros(ix.sum()),0)
                for j,wt in ((1,6),(2,-8),(3,3)):
                    line=line+wt*(radius-j*yp*dl).log()
                p=yp/radius;mirror.append(line-np.log(radius)-p*dl+.5*p**2*dl*dl)
            taper=restrict(basis,ix)
            corr=(1-(dl/eps).poly(step))*(old-base-mirror[0]-taper*(mirror[1]-mirror[0]))
            H.v[:,ix]+=corr.v
        R=H.exp()
        W[:,~inner]=np.stack([x.v,(R*b.sin()).v,(R*b.cos()+app.native.disk.HEIGHT).v],axis=2)
        return W
def grid(n,na,offset):
    t=np.unique(np.r_[np.linspace(.002,.998,n),[0,1],np.linspace(.000008,.0006,11),np.linspace(1.01,1.98,8)])
    t,angle=np.meshgrid(t,2*np.pi*(np.arange(na)+offset)/na,indexing='ij')
    return t.ravel(),angle.ravel()
def batch(movie,t,a):
    return np.concatenate([movie.jet(t[j:j+900],a[j:j+900]) for j in range(0,len(t),900)],axis=1)
def main(cfg,out):
    import json
    import time
    from pathlib import Path
    out.mkdir(exist_ok=True);start=time.perf_counter();phases=cfg['phases'];results=[]
    obstacle=[]
    for phase in phases:
        rim=app.Rim(phase);o=app.native.disk_obstacles(phase);q,ang=np.meshgrid(np.linspace(0,app.W,12),2*np.pi*(np.arange(487)+.13)/487,indexing='ij')
        F=rim.jet(q,ang);nn=np.cross(F[1],F[2]);nn/=np.linalg.norm(nn,axis=1)[:,None];o['incoming_annulus']=(F[0],nn);obstacle.append(o)
    for m in cfg['endpoint_powers']:
        films=[Disk(l,[w for w in cfg['witnesses'] if w['lam']==l],m) for l in phases];row=[]
        for j,D in enumerate(cfg['layouts']):
            t,a=grid(*D);W=[batch(f,t,a) for f in films];fields=[app.fundamental(w) for w in W];G=np.stack([x[1] for x in fields]);Gmean=G.mean(axis=0)
            Li=np.linalg.inv(np.linalg.cholesky(Gmean));ev=np.linalg.eigvalsh(Li@G@Li.swapaxes(1,2))-1
            st=[dict(k=float(abs(f[5]).max()),k_at=[float(t[np.unravel_index(np.argmax(abs(f[5])),f[5].shape)[0]]),float(a[np.unravel_index(np.argmax(abs(f[5])),f[5].shape)[0]])],max_rel=float(abs(e).max()),min_area=float(f[3].min())) for f,e in zip(fields,ev)]
            rim=[];core=[]
            for f in films:
                a0=np.linspace(0,2*np.pi,109,endpoint=False)
                ar=f.jet(np.zeros(len(a0)),a0);old=f.r.jet(np.full(len(a0),app.W),a0)
                maxerr=float(np.max(abs(ar-old)));rim.append(maxerr)
                ac=f.jet(np.ones(len(a0))-1e-8,a0);bc=f.core(J.param(np.ones(len(a0)),1),J.param(a0,2));core.append(float(np.max(abs(ac-bc))))
            signed,diam=app.cap_stats(W,obstacle,np.maximum(2-t,.0001))
            row.append(dict(layout=D,regular=len(t),max_rim_jet_error=max(rim),core_left_two_jet_at_1eminus8=max(core),spectra=st,signed=signed,initial_diameter_lower=diam))
            for i in range(len(phases)):
                np.savez_compressed(out/f'whole-true-rail-cap-{m}-{j}-{i}.npz',t=t,u=a,W=W[i],G=fields[i][1],N=fields[i][2],II=fields[i][4],K=fields[i][5],common_trial=Gmean,relative_eigen=ev[i])
            print('COMPLETE_RAIL_CAP_GEOMETRY',m,j,json.dumps(row[-1]),flush=True)
        results.append(row)
        (out/'summary.json').write_text(json.dumps(dict(rows=results,seconds=time.perf_counter()-start))+'\n')
if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
