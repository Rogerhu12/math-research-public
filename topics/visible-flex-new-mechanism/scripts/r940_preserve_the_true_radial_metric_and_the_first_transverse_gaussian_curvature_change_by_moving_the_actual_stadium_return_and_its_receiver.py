"""Preserve the true radial metric and first transverse curvature coefficient.

The reference is a saved physical cap at time zero. Only the horizontal
coordinates of the chosen harder belt supply shape. A physical height
primitive restores G_yy exactly; its endpoint on the high cap can move.
"""
import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
import belt,cap
from qreturn import controlled_clock

def dot(a,b):return np.sum(a*b,axis=-1)
def diff(a,degree=1):
    n=a.shape[1];f=(2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n))**degree;f[n//2]=0.
    return np.fft.ifft(np.fft.fft(a,axis=1)*f.reshape((1,n)+(1,)*(a.ndim-2)),axis=1).real
def rotation(t,psi):
    c=np.cos(t);s=np.sin(t)
    a,b=psi[...,0],psi[...,1]
    return np.stack((c*a-s*b,s*a+c*b),axis=-1)
def J2(X):
    return np.stack((-X[...,1],X[...,0]),axis=-1)
def bump(y):
    t=y-.30;inside=(t>0)&(t<.10);z=1-t/.10
    f=t**4*z**6
    fd=4*t**3*z**6-60*t**4*z**5
    fdd=12*t*t*z**6-480*t**3*z**5+3000*t**4*z**4
    return [np.where(inside,a,0.) for a in (f,fd,fdd)]
def poly(y,i,k):
    # All lower derivatives up to fourth vanish; height and both upper derivatives stay free through the integral.
    z=(y-.30)/1.04
    p=np.polynomial.Polynomial([0.,1.])**5*np.polynomial.Polynomial([1.,-1.])**3
    q=np.polynomial.Chebyshev.basis(i,domain=[0.,1.]).convert(kind=np.polynomial.Polynomial)
    return (p*q).deriv(k)(z)/1.04**k*100.
class Source:
    def __init__(self,phase,n):
        self.n=n;self.phase=phase;self.s=np.arange(n)*cap.PERIOD/n
        t=self.s+.32*phase/.95
        x,z,c,s,k,ks=cap.circle(t,phase)
        zero=0*x;one=1+zero;R=1/k;aa=np.arctan(.18*R)
        state=np.column_stack((aa,aa,x,zero,z,c,zero,s,zero,one,zero,-s,zero,c))
        self.grid=np.linspace(0,.462,155)
        self.saved=[state.copy()];dt=self.grid[1]/6;belt.D=.18
        frequency=(2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n))[:,None]
        def ds(a):return np.fft.ifft(np.fft.fft(a,axis=0)*frequency,axis=0).real
        for t0 in self.grid[:-1]:
            for j in range(6):
                t=t0+j*dt;a=belt.rhs(t,state,ds);b=belt.rhs(t+dt/2,state+dt*a/2,ds)
                c=belt.rhs(t+dt/2,state+dt*b/2,ds);d=belt.rhs(t+dt,state+dt*c,ds)
                state=state+dt*(a+2*b+2*c+d)/6
            self.saved.append(state.copy())
        self.spline=CubicSpline(self.grid,np.array(self.saved),axis=0)
    def jets(self,j):
        if j.min()< -1.e-10 or j.max()>self.grid[-1]:raise ValueError('radial range')
        grid=self.grid;idx=np.clip(np.searchsorted(grid,j)-1,0,len(grid)-2)
        ix=np.broadcast_to(np.arange(self.n),idx.shape)
        c=self.spline.c;t=(j-grid[idx])[...,None]
        Y=((c[0,idx,ix]*t+c[1,idx,ix])*t+c[2,idx,ix])*t+c[3,idx,ix]
        a,b,X,E,V,N=Y[...,0],Y[...,1],Y[...,2:5],Y[...,5:8],Y[...,8:11],Y[...,11:14]
        p=np.tan(a);q=np.tan(b);k=.36/(p+q);m=.18*(p-q)/(p+q);nn=-.36*p*q/(p+q)
        P=np.cosh(.18*j);dp=.18*np.sinh(.18*j)
        return X,P[...,None]*E,V,(-(P*dp)[...,None]*V+(P*P*k)[...,None]*N),dp[...,None]*E+(P*m)[...,None]*N,nn[...,None]*N,k,N
class PhysicalReturn:
    def __init__(self,phase,n,fine):
        self.t=phase;self.S=Source(phase,n);self.n=n;s=self.S.s
        z=np.load('reference/d180-phase0-whole-upper.npz');native=z['s']
        keep=np.r_[True,np.diff(z['y'])>1.e-7]&(z['y']>=.30-1.e-9)
        self.y=z['y'][keep];self.y[0]=.30;self.y[-1]=1.34
        self.ref=z['jets'][keep][:,np.arange(n)*(len(native)//n)]
        assert len(native)%n==0
        if not fine:
            a=self.y
            keep=np.unique(np.r_[np.arange(0,len(a),2),[np.argmin(abs(a-h)) for h in (.30,.34,.94,.98,1.22,1.34)]])
            self.y=a[keep];self.ref=self.ref[keep]
        g=self.ref[:,:,1:3]@self.ref[:,:,1:3].swapaxes(2,3);self.target=g
        h=self.S.jets(np.full((1,n),.30));self.start=h[0][0,:,1]
        self.hard_s=h[1][0,:,1];self.hard_ss=h[3][0,:,1]
        JJ=self.ref[0]
        N0=np.cross(JJ[:,2],JJ[:,1]);N0/=np.linalg.norm(N0,axis=-1)[:,None]
        k0=dot(JJ[:,5],N0)/dot(JJ[:,2],JJ[:,2]);Vy0=JJ[:,1,1]
        kd=h[6][0]*h[7][0,:,1]
        if min(kd)<.001:raise ValueError('degenerate curvature jet')
        cr=(1/(2*.30*.04**2))*(1-Vy0+h[2][0,:,1]*k0*N0[:,1]/kd)
        self.price=(1/(2*.30*.04**2))-cr
        self.kprice=kd;self.s=s
        self.modes=[(i,k,tr) for i in range(3) for k in range(5) for tr in ([0] if k==0 else [0,1])]
        self.rad=np.array([[poly(self.y,i,d) for i,k,tr in self.modes] for d in range(3)])
        theta=2*np.pi*s/cap.PERIOD
        self.spec=np.array([np.sin(k*theta) if tr else np.cos(k*theta) for i,k,tr in self.modes])
        self.clocks=np.array([controlled_clock(float(y),.30,.04,.06) for y in self.y]).T
    def field(self,c):
        y,s=self.y,self.s;b=bump(y);p=self.price
        m=len(self.modes);cr=c[:m];cw=c[m:]
        j,jy,jyy=[q[:,None]+f[:,None]*p[None]+(rad.T*cr)@self.spec for f,q,rad in zip(b,self.clocks,self.rad)]
        theta,ty,tyy=[(rad.T*cw)@self.spec for rad in self.rad]
        js,jss,jsy=diff(j),diff(j,2),diff(jy)
        ts,tss,tsy=diff(theta),diff(theta,2),diff(ty)
        X,Ps,V,SS,SV,VV,k,N=self.S.jets(j)
        X,P,Q,PP,PQ,QQ=[t[:,:,[0,2]] for t in (X,Ps,V,SS,SV,VV)]
        A=P+Q*js[...,None];U=Q*jy[...,None]
        AA=PP+2*PQ*js[...,None]+QQ*(js*js)[...,None]+Q*jss[...,None]
        AU=PQ*jy[...,None]+QQ*(js*jy)[...,None]+Q*jsy[...,None]
        UU=QQ*(jy*jy)[...,None]+Q*jyy[...,None]
        # A genuine world yaw field supplies another independent horizontal variation.
        def rot(a):return rotation(theta,a)
        xx=rot(X); px=rot(A+J2(X)*ts[...,None]);qx=rot(U+J2(X)*ty[...,None])
        ppx=rot(AA+2*J2(A)*ts[...,None]+J2(X)*tss[...,None]-X*(ts*ts)[...,None])
        pqx=rot(AU+J2(A)*ty[...,None]+J2(U)*ts[...,None]+J2(X)*tsy[...,None]-X*(ts*ty)[...,None])
        qqx=rot(UU+2*J2(U)*ty[...,None]+J2(X)*tyy[...,None]-X*(ty*ty)[...,None])
        g=self.target;qq=g[:,:,0,0]-dot(qx,qx)
        if qq.min()<=0:raise ValueError('nonpositive vertical speed')
        hy=np.sqrt(qq)
        H=self.start[None]+cumulative_simpson(hy,x=y,axis=0,initial=0.)
        hs=self.hard_s[None]+diff(H-self.start[None]);hss=self.hard_ss[None]+diff(H-self.start[None],2)
        J=self.ref;hsy=(dot(J[:,:,1],J[:,:,4])-dot(qx,pqx))/hy
        hyy=(dot(J[:,:,1],J[:,:,3])-dot(qx,qqx))/hy
        def lift(xx,h):return np.stack((xx[...,0],h,xx[...,1]),axis=-1)
        J=np.stack((lift(xx,H),lift(qx,hy),lift(px,hs),lift(qqx,hyy),lift(pqx,hsy),lift(ppx,hss)),axis=2)
        F=J[:,:,1:3];actual=F@F.swapaxes(-1,-2);W=np.linalg.inv(np.linalg.cholesky(g))
        err=W@(actual-g)@W.swapaxes(-1,-2);base=np.linalg.eigvalsh(err)
        normal=np.cross(F[:,:,0],F[:,:,1]);normal/=np.linalg.norm(normal,axis=-1)[...,None]
        ii=J[:,:,[3,4,4,5]]@normal[:,:,:,None];ii=ii.reshape(*ii.shape[:2],2,2)
        H1=np.linalg.inv(np.linalg.cholesky(actual))
        curv=np.linalg.eigvalsh(H1@ii@H1.swapaxes(-1,-2))
        radial=float(np.max(abs(actual[:,:,0,0]-g[:,:,0,0])))
        seam=float(np.max(abs(J[0]-np.stack(self.S.jets(np.full((1,self.n),.30))[:6],axis=2)[0][:,[0,2,1,5,4,3]])))
        return J,normal,err,curv,dict(gram=float(np.max(abs(base))),radial_error=radial,
            curvature=float(np.max(abs(curv))),min_support=float(np.min(dot(J[:,:,0],normal))),
            min_vertical_speed=float(hy.min()),receiving_height=[float(H[-1].min()),float(H[-1].max())],
            original_hard_seam_jet_error=seam,entries=np.max(abs(err),axis=(0,1)).tolist(),
            new_quartic_coefficient=[float((1/(2*.30*.04**2)-self.price).min()),
            float((1/(2*.30*.04**2)-self.price).max())])
    def residual(self,c):
        J,N,e,k,out=self.field(c)
        # Keep all two independent metric entries and both focal signs in the search.
        return np.concatenate((e[::3,::4,1,1].ravel(),2**.5*e[::3,::4,1,0].ravel(),
            (.25*np.sign(k[::3,::4])*np.maximum(abs(k[::3,::4])-1.044,0.)).ravel()))
def main():
    t=float(sys.argv[1]);p=Path('out');p.mkdir(exist_ok=True)
    W=PhysicalReturn(t,192,False);H=PhysicalReturn(t,384,True)
    c=np.zeros(2*len(W.modes));rows=[]
    for it in range(4):
        rw=W.residual(c);jw=W.field(c)[-1];a,N,e,k,held=H.field(c)
        np.savez_compressed(p/f'actual-{it}.npz',s=H.s,y=H.y,coefficients=c,six=a,N=N,
            relative_gram=e,curvatures=k,quartic_price=H.price,hard_curvature_weight=H.kprice)
        print('PHYSICAL_RADIAL_HEIGHT',json.dumps(dict(it=it,phase=t,held=held,working=jw)),flush=True)
        rows.append(dict(it=it,held=held,working=jw));(p/'report.json').write_text(json.dumps(rows,indent=2))
        if it==3:break
        delta=1.e-6;eye=np.eye(len(c));mat=np.stack([(W.residual(c+delta*q)-W.residual(c-delta*q))/(2*delta) for q in eye],axis=1)
        d=-np.linalg.solve(mat.T@mat+np.eye(len(c))*.001,mat.T@rw)
        accepted=False
        for h in (1,.5,.25,.125,.0625,.03125,.015625):
            new=c+h*d
            try:
                a=W.residual(new);hh=H.field(new)[-1]
            except (ValueError,np.linalg.LinAlgError):continue
            if np.linalg.norm(a)<np.linalg.norm(rw) and hh['gram']<held['gram'] and hh['curvature']<max(1.049,held['curvature']+.0002):
                c=new;accepted=True;break
        if not accepted:break
if __name__=='__main__':main()
