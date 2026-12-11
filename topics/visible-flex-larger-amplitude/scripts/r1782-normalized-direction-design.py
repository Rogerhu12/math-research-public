"""Ring phase, full inverse meridian design. HIGHER_POWER=0..5.
Only one unknown shell, shifted by all angles after design.
"""
import numpy as np, os, hashlib, time
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import spsolve
from math import pi
case=int(os.environ["HIGHER_POWER"])
height,k0,d,N,J,head,reg=[
 (.94,.57,1.4,16,8,.512,.025),
 (.88,.68,1.7,17,8,.513,.038),
 (1.01,.57,2.2,20,9,.537,.045),
 (.92,.48,2.8,21,10,.514,.014),
 (.97,.44,1.6,18,8,.518,.075),
 (.86,.73,3.1,19,8,.53,.022)][case]
B=.5704;L=.2415;eps=.332
from numpy.polynomial import Polynomial
u=Polynomial([0.,1.])
poly=B*u**3*sum(p*m*(u*u)**i*(1-u*u)**(4-i) for i,(p,m) in enumerate(zip([1.4375,.546,.502,.565,1.],[1,4,6,4,1])))
def pq(x):
    s=np.tanh(x)
    p=poly(s)
    return p,.5*poly.deriv()(s)*(1-s*s)-p*p
def ode(x,y):
    U,lr,lh,z=y
    p,Q=pq(x);return [-Q-U*U,-U,-2*p,L*np.exp(2*lr)]
ref=solve_ivp(ode,[0.,19.],[0.]*4,method="DOP853",atol=7e-15,rtol=6e-14,max_step=.022,dense_output=True).sol
knots=np.r_[np.zeros(5),np.linspace(0,1,N+1),np.ones(5)]
M=len(knots)-6
spline=BSpline(knots,np.eye(M),5)
P=2*J+1
def col(a):return a[:,None,None]
def dot(a,b):return np.sum(a*b,axis=-1)
def av(a):return np.mean(a,axis=1,keepdims=True)
def vec(z,h):return np.stack([z.real,z.imag,h],axis=-1)
def pack(z):return np.stack(z,0)
class Jet:
    def __init__(f,a,b=0.,c=0.,q=0.):f.a,f.b,f.c,f.q=a,b,c,q
    def __add__(f,g):
        if not isinstance(g,Jet):g=Jet(g)
        return Jet(f.a+g.a,f.b+g.b,f.c+g.c,f.q+g.q)
    __radd__=__add__
    def __mul__(f,g):
        if not isinstance(g,Jet):g=Jet(g)
        return Jet(f.a*g.a,f.b*g.a+f.a*g.b,f.c*g.a+2*f.b*g.b+f.a*g.c,f.q*g.a+f.a*g.q)
    __rmul__=__mul__
    def power(f,h):
        a=f.a**h
        d=h*a/f.a
        return Jet(a,d*f.b,d*(f.c+(h-1)*f.b*f.b/f.a),d*f.q)
    def exp(f):
        p=np.exp(f.a)
        return Jet(p,f.b*p,(f.c+f.b*f.b)*p,f.q*p)
    def parts(f):
        return Jet(*[z.real for z in (f.a,f.b,f.c,f.q)]),Jet(*[z.imag for z in (f.a,f.b,f.c,f.q)])
class Grid:
    def __init__(self,x,nq,do=True):
        self.x=x;self.do=do;self.nq=nq
        z=np.tanh(k0*x);s=1/np.cosh(k0*x)
        v=1-s;vx=k0*s*z;vxx=k0*k0*s*(1-2*z*z)
        self.B=pack([spline(v),spline(v,1)*vx[:,None],spline(v,2)*vx[:,None]**2+spline(v,1)*vxx[:,None]])
        self.u=2*pi*np.arange(nq)/nq/2
        freq=2*np.fft.fftfreq(nq,d=1/nq)
        self.ih=(1/(1j*(1+freq)))[None,:,None]
        self.iv=np.zeros_like(self.ih);self.iv[:,1:,0]=1/(1j*freq[1:])
        self.eiq=np.exp(1j*self.u)[None,:,None]
        q=self.u[None,:,None]
        u,lr,lh,z=ref(x)
        g,Q=pq(x);ux=-Q-u*u;gx=2*(Q+g*g)
        r=np.exp(lr);h=np.exp(lh)
        self.Y0=col(height*z)
        self.Y1=col(height*L*r*r)
        self.Y2=col(-2*height*L*r*r*u)
        self.r=Jet(col(r),col(-u*r),col(r*(Q+2*u*u)))
        self.lh=Jet(col(h),col(-2*g*h),col((4*g*g-2*gx)*h))
        b=h*(u+.5*g)/L
        bx=-h*u*(u+2*g)/L;bxx=-2*g*bx-h/L*(ux*(u+2*g)+u*(ux+2*gx))
        v0=-2*eps*Jet(col(b/r),col((bx+u*b)/r),col((bxx+2*u*bx+(ux+u*u)*b)/r))
        ang=Jet(np.sin(2*q),0.,0.,2*np.cos(2*q))
        self.h0=self.lh*head*ang
        self.t0=v0*ang
        # All additional directions are zero at the physical poles.
        t=np.tanh(d*x);tx=d*(1-t*t)
        g=Jet(col(t),col(tx),col(-2*d*t*tx))
        order=2*np.arange(1,J+1)
        base=Jet(np.sin(q*order),0.,0.,np.cos(q*order)*order)
        self.hh=self.r*self.r*base
        sel=np.zeros(J);sel[0]=1.
        self.tt=(self.r*sel+self.r*self.r*(1-sel))*g*g*g*base
        self.now=col(1+.28*np.exp(-((x-1.45)/.95)**2))
        self.mark=np.where(x==0)[0]
    def op(self,v,pen=.02,request=.665,collect=False):
        y=self.B@v
        def val(j,g):
            return Jet(*[np.sum(p,axis=2,keepdims=True) for p in gparts(Jet(*(a[:,None,j] for a in y))*g)])
        def gparts(g):return g.a,g.b,g.c,g.q
        logR=Jet(*(a[:,None,-1:] for a in y))
        R=self.r*logR.exp()
        h=self.h0+val(slice(0,J),self.hh)
        w=self.t0+val(slice(J,2*J),self.tt)
        Z=1+h*h+w*w
        R1=R*Z.power(-.5)
        I=1j+h*(-1)
        horiz=R1*I;vert=R1*w
        if self.do:
            # First column is the jet itself, remaining columns are its local variations.
            def cat(lst):
                return Jet(*[np.concatenate([getattr(l,k)+np.zeros_like(l.a) for l in lst],axis=2) for k in "abcq"])
            P1=h*Z.power(-1)*(-1)
            P2=w*Z.power(-1)*(-1)
            horiz=cat([horiz,(horiz*P1+R1*(-1))*self.hh,horiz*P2*self.tt,horiz])
            vert=cat([vert,vert*P1*self.hh,(vert*P2+R1)*self.tt,vert])
        def primitive(l,h):
            return vec(np.fft.ifft(np.fft.fft(l,axis=1)*self.ih,axis=1)*self.eiq,np.fft.ifft(np.fft.fft(h,axis=1)*self.iv,axis=1).real)
        Q=vec(horiz.a*self.eiq,vert.a)
        XQ=vec(horiz.b*self.eiq,vert.b)
        QQ=vec((1j*horiz.a+horiz.q)*self.eiq,vert.q)
        F=primitive(horiz.a,vert.a)
        X=primitive(horiz.b,vert.b)
        XX=primitive(horiz.c,vert.c)
        F[:,:,0:1,2]+=self.Y0
        X[:,:,0:1,2]+=self.Y1
        XX[:,:,0:1,2]+=self.Y2
        if self.do:
            def split(a,b=None,c=None):
                z=a[:,:,1:];zero=np.zeros_like(z)
                return a[:,:,:1],np.concatenate([z,zero if b is None else b[:,:,1:],zero if c is None else c[:,:,1:]],2)
            XX,dXX=split(XX,2*X,F)
            X,dX=split(X,F)
            XQ,dXQ=split(XQ,Q)
            Q,dQ=split(Q)
            QQ,dQQ=split(QQ)
            F,dF=split(F)
        E=dot(X,X);H=dot(X,Q);G=dot(Q,Q)
        E0=av(E);G0=R.a**2
        det=E*G-H*H
        n=np.cross(Q,X)/np.sqrt(det)[...,None]
        l,m,a=[dot(z,n) for z in [XX,XQ,QQ]]
        tr=(G*l+E*a-2*H*m)/(2*det)
        K=(l*a-m*m)/det
        root=np.sqrt(np.maximum(0,tr*tr-K)+1.e-18)
        sign=np.where(tr<0.,-1.,1.)
        k=abs(tr)+root
        radius=np.sqrt(dot(F,F))
        W=np.array([1,1,.12])
        sup=dot((F-.332*n)*W,n)
        gap=F[self.mark,0,0,0]-F[self.mark,self.nq//2,0,1]
        e=E/E0-1;f=H/np.sqrt(E0*G0)
        if collect:
            g=G/G0-1
            # True material shift, compared against the one stationary mean metric
            a0=0.5*(abs(e+g)+np.sqrt((e-g)**2+4*f*f))
            ix,iq,_=np.unravel_index(a0.argmax(),a0.shape)
            return np.array([a0.max(),abs(e).max(),abs(f).max(),abs(g).max(),k.max(),radius.max(),sup.min(),gap[0] if len(gap) else -1.,self.x[ix],self.u[iq],np.sqrt(E0/G0).min(),(det/(E0*G0)).min()])
        assert len(gap)==1
        weights=self.now
        # Residual matrices for each meridional station
        terms=[];jac=[]
        def add(y,j=None):
            terms.append(y[...,0])
            if self.do:jac.append(j)
        if self.do:
            dE=2*dot(X,dX);dH=dot(X,dQ)+dot(dX,Q);dG=2*dot(Q,dQ)
            dE0=av(dE)
            de=(dE-(1+e)*dE0)/E0
            df=dH/np.sqrt(E0*G0)-.5*f*(dE0/E0+dG/G0)
            dn0=np.cross(dQ,X)+np.cross(Q,dX)
            dn=(dn0-n*dot(n,dn0)[...,None])/np.sqrt(det)[...,None]
            dl=dot(n,dXX)+dot(dn,XX)
            dm=dot(n,dXQ)+dot(dn,XQ)
            da=dot(n,dQQ)+dot(dn,QQ)
            dd=(G*dE+E*dG-2*H*dH)/det
            dt=(G*dl+a*dE+E*da+l*dG-2*H*dm-2*m*dH)/(2*det)-tr*dd
            dK=(l*da+a*dl-2*m*dm)/det-K*dd
            dk=sign*dt+(tr*dt-.5*dK)/root
            dr=dot(F,dF)/radius
            ds=dot(dF*W,n)+dot((F-.664*n)*W,dn)
            dgap=dF[0,0,:,0]-dF[0,self.nq//2,:,1]
        add(weights*e,weights*de if self.do else None)
        add(1.4*weights*f,1.4*weights*df if self.do else None)
        # Geometry is charged against a fixed outer radius as well as true principal curvature
        add(pen*np.maximum(k-3.01,0),pen*(k>3.01)*dk if self.do else None)
        add(2.3*np.maximum(radius-1.623,0),2.3*(radius>1.623)*dr if self.do else None)
        add(1.4*np.minimum(sup-.024,0),1.4*(sup<.024)*ds if self.do else None)
        # Keep the centered angular chart in its ordinary length range
        S=R.a/self.r.a
        add(.42*(np.minimum(S-.72,0)+np.maximum(S-1.27,0)),
            .21*((S<.72)|(S>1.27))*S*dG[:,:1]/G0 if self.do else None)
        # One honest chord observation.
        A=np.zeros((len(self.x),1,1))
        A[0,0,0]=10*(gap[0]-request)
        if self.do:
            B0=np.zeros((len(self.x),1,3*P));B0[0,0]=10*dgap
        add(A,B0 if self.do else None)
        res=np.concatenate(terms,1)
        if not self.do:return (res*res).sum(),res
        J0=np.concatenate(jac,1)
        # local [values, first derivatives, second derivatives] to global coefficients
        mat=coo_matrix(self.B.transpose(1,0,2).reshape(len(self.x)*3,M)).tocsr()
        from scipy.sparse import kron
        if not hasattr(self,"pullback"):
            self.pullback=kron(mat,eye(P),format="csr")
        L0=self.pullback
        nx,nr,nu=J0.shape
        from scipy.sparse import bsr_matrix
        diag=np.arange(nx)
        blocks=bsr_matrix((J0,diag,np.arange(nx+1)),shape=(nx*nr,nx*nu))
        if len(self.x)<=10:
            return res,blocks@L0
        normals=bsr_matrix((J0.transpose(0,2,1)@J0,diag,np.arange(nx+1)),shape=(nx*nu,nx*nu))
        g=L0.T@((J0.transpose(0,2,1)@res[...,None]).ravel())
        return (res*res).sum(),g,(L0.T@normals@L0).tocsc()
v=np.zeros((M,P))
v[:,-1]=.035
# the original vertical harmonic in each ring has been retained
rng=np.random.default_rng(1782)
a=np.array([0.,.077,.25,.559,.90,1.5,2.4,3.7,6.8])
d0=Grid(a,68);d1=Grid(a,68,False)
w=rng.normal(size=v.shape);w/=np.linalg.norm(w)
vp=v+0.003*rng.normal(size=v.shape)
res,delta=d0.op(vp,reg)
tau=1e-6
rp=d1.op(vp+tau*w,reg)[1];rm=d1.op(vp-tau*w,reg)[1]
ad=delta@w.ravel();fd=((rp-rm)*(.5/tau)).ravel()
err=np.max(abs(ad-fd))/max(1.,abs(fd).max())
print("DIFF",case,abs(res-d1.op(vp,reg)[1]).max(),err,abs(ad-fd).max(),flush=True)
assert err<1.e-5 and np.max(abs(res-d1.op(vp,reg)[1]))<1.e-10
def inspect(v,fine):
    xx=np.r_[np.linspace(0.,4.,241 if fine else 141),np.linspace(4.01,10.,125 if fine else 90),12.,14.,16.]
    rows=np.vstack([Grid(z,160 if fine else 100,False).op(v,collect=True) for z in np.array_split(xx,5)])
    A=rows.max(0)
    A[6]=rows[:,6].min()
    A[8:10]=rows[rows[:,0].argmax(),8:10]
    A[10:]=rows[:,10:].min(0)
    return np.r_[A,A[7]/(2*A[5]),2*A[4]*A[5]]
# clamped quintic collocation in every nonempty cell plus a physical grid at both ends
grid=np.linspace(0.,1.,N*5+1)[:-1]
x=np.unique(np.r_[np.arccosh(1/(1-grid))/k0,np.arange(.025,3.99,.071),6.1,7.1,9.1,11.1])
fit=Grid(x,8*J+12)
trial=Grid(x,8*J+12,False)
history=[];audits=[];states=[]
before=time.time()
targets=[(.445,.53,.60,.641,.665),(.57,.603,.625,.652,.665),(.665,.665,.665,.665,.665)][case%3]
for request,(budget,pen,lam) in zip(targets,[(51,reg*.50,.002),(72,reg*.38,.00004),(104,reg*.61,.00005),(141,reg*.93,2e-7),(220,reg*1.6,2e-7)]):
    accepted=0
    for it in range(budget):
        value,g,H=fit.op(v,pen,request)
        diag=np.maximum(H.diagonal(),2e-5)
        for attempt in range(16):
            delta=-spsolve(H+eye(v.size,format='csc').multiply(lam*diag),g)
            delta/=max(1.,abs(delta.reshape(v.shape)[:,-1]).max()/.19,abs(delta).max()/4)
            proposed=v+delta.reshape(v.shape)
            val,_=trial.op(proposed,pen,request)
            rho=(value-val)/max(1.e-30,-2*delta@g-delta@(H@delta))
            if rho>1.e-4:
                v=proposed;accepted+=1
                lam=max(2.e-13,lam*(.34 if rho>.8 else 2.25 if rho<.23 else .99))
                break
            lam*=4
        else:break
        if it%25==0:print('FOLLOW',case,it,value,val,lam,abs(g).max(),flush=True)
        if value-val<max(value*1e-13,1e-22):break
    a=inspect(v,False);b=inspect(v,True);states.append(v.copy());audits.append([a,b])
    history.append([accepted,value,lam,abs(g).max(),abs(v).max()])
    print("LEVEL",case,budget,*history[-1],time.time()-before,flush=True)
    for j,z in enumerate([a,b]):print("METRIC",case,budget,j,*z,flush=True)
name="projective-tangent-ring-design.npz"
np.savez_compressed(name,case=case,states=states,x=x,knots=knots,history=history,audits=audits)
raw=open(name,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest())
