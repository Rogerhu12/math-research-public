"""Polar continuation on the balanced Jacobi inputs. Keep both imported
modules with this program. HIGHER_POWER 0..3. BLAS single thread.
"""
import os, hashlib, time
import numpy as np
from scipy.sparse import kron,eye,csr_matrix,bsr_matrix
from scipy.sparse.linalg import spsolve
from scipy.interpolate import BSpline
from balanced_nonplanar_waist import Model, E as ampl, dot
from deformed_two_eight_geometry import quantities
i=int(os.environ["HIGHER_POWER"])
eps,root=(.001,.785921669176776) if i%2==0 else (.00025,.7855356978366621)
n,j,na,budget=(18,6,42,45) if i<2 else (30,9,64,62)
m=Model(eps)
end=7.;start=2.;dof=2*j+1
# Splines on the actual polar meridian, clustered at the rim.
edges=start+(end-start)*np.expm1(1.62*np.linspace(0,1,n+1))/np.expm1(1.62)
knots=np.r_[np.repeat(start,5),edges,np.repeat(end,5)]
M=len(knots)-6-3
sp=BSpline(knots,np.eye(M+3)[:,:M],5,extrapolate=False)
def column(a):return a[:,None]
def base(y,q,t,X,Y,raw):
    c=1-2*t
    ans=X[...,2]+c*Y[...,2]
    phi=np.arctan2(np.sin(t*np.pi)*(y/start)**2,np.full_like(y,np.cos(t*np.pi)))
    ph=np.sin(2*phi)/y
    ph2=(2*np.cos(2*phi)-1)*ph/y
    J,Jy,Jyy=raw[1][3:]
    for scale,u,v,w in [(1.,phi,ph,ph2),(-c,0*y,0*y,0*y)]:
        C=scale*ampl*np.exp(1j*(2*(q+root)-column(u)))
        A=column(J)*C
        B=column(Jy-1j*v*J)*C
        D=column(Jyy-2j*v*Jy-(1j*w+v*v)*J)*C
        ans+=np.stack([A,B,2j*A,D,2j*B,-4*A]).real
    return ans
class Ring:
    def __init__(self,y,nq,fit=False):
        self.y=y;self.q=q=np.arange(nq)*2*np.pi/nq
        X,Y=m.jets(y,q,root);self.X=X;self.Y=Y
        self.raw=raw=m.raw(y)
        A,B,C,D,F,H=m.data(y,q,root).transpose(2,0,1)[:6]
        p=self.X+self.Y
        a,b=p[1:3]
        self.g1=dot(a,a);self.g2=dot(a,b);self.g3=dot(b,b)
        self.det=self.g1*self.g3-self.g2**2
        normal=np.cross(b,a)/np.sqrt(self.det)[...,None]
        self.K=(dot(normal,p[3])*dot(normal,p[5])-dot(normal,p[4])**2)/self.det
        self.gam=[A,B,C,D,F,H]
        r,ry,ryy=map(column,raw[0][:3]);R=r*r;Rx=2*r*ry;Rxx=2*(ry*ry+r*ryy)
        self.r=r
        self.R=[R,Rx,Rxx]
        nu=2*np.arange(1,j+1)
        V=np.exp(1j*q[:,None]*nu)
        def trig(d):
            z=V*(1j*nu)**d
            return np.c_[np.ones(nq)*(d==0),z.real,z.imag]
        self.tr=[trig(d) for d in range(3)]
        self.B=np.stack([np.nan_to_num(sp(y,d)) for d in range(3)],1)
        self.Z=base(y,q,0.,X,Y,raw)
        if fit:
            self.L=kron(csr_matrix(self.B.reshape(-1,M)),eye(dof),format="csr")
            O=np.zeros_like(R)
            def vec(a,b,c,k):
                v=self.tr[k][None]
                return np.concatenate([v*w[:,:,None] for w in (a,b,c)],axis=2)
            self.Jet=[vec(Rx,R,O,0),vec(R,O,O,1),vec(Rxx,2*Rx,R,0),vec(Rx,R,O,1),vec(R,O,O,2)]
    def field(self,v):
        b,b1,b2=(self.B@v).transpose(1,0,2)
        R,Rx,Rxx=self.R
        T,D,H=self.tr
        U=b@T.T
        return self.Z+np.stack([R*U,Rx*U+R*(b1@T.T),R*(b@D.T),
                Rxx*U+2*Rx*(b1@T.T)+R*(b2@T.T),Rx*(b@D.T)+R*(b1@D.T),R*(b@H.T)])
    def set(self,t):self.Z=base(self.y,self.q,t,self.X,self.Y,self.raw)
    def system(self,v,jac=True):
        z,p,q,b,c,d=self.field(v)
        E,F,G=self.g1,self.g2,self.g3
        a,o,g=G/self.det,-F/self.det,E/self.det
        W=1-(a*p*p+2*o*p*q+g*q*q)
        A,B,C,D,U,V=self.gam
        b=b-A*p-B*q;c=c-C*p-D*q;d=d-U*p-V*q
        res=(b*d-c*c)/self.det-self.K*W
        tr=.5*(a*b+2*o*c+g*d)
        # W is the squared normal projection, without sign choice.
        nx=len(p)
        weight=self.r/self.r[0]+.004
        floor=.022
        cost=.18
        terms=[weight*res,2*weight*np.minimum(W-floor,0)]
        # Equivalent to the principal curvature limit when the determinant agrees.
        fact=np.maximum(.05,(3.09+self.K/3.09)*.5)
        margin=tr*tr-fact**2*W
        terms.append(cost*weight*np.maximum(margin,0))
        r0=np.stack(terms,2).reshape(nx,-1)
        if not jac:return (r0*r0).sum(),res,W,tr,r0
        ext=lambda x:x[...,None]
        dp,dq,bb,cc,dd=self.Jet
        db=bb-ext(A)*dp-ext(B)*dq
        dc=cc-ext(C)*dp-ext(D)*dq
        dd=dd-ext(U)*dp-ext(V)*dq
        dw=-2*(ext(a*p+o*q)*dp+ext(o*p+g*q)*dq)
        dr=(ext(d)*db+ext(b)*dd-2*ext(c)*dc)/ext(self.det)-ext(self.K)*dw
        dt=.5*(ext(a)*db+2*ext(o)*dc+ext(g)*dd)
        J=np.stack([ext(weight)*dr,2*ext(weight*(W<floor))*dw,
            cost*ext(weight*(margin>0))*(2*ext(tr)*dt-ext(fact*fact)*dw)],2).reshape(nx,-1,3*dof)
        L=self.L
        if nx<=8:
            return r0,bsr_matrix((J,np.arange(nx),np.arange(nx+1)),shape=(nx*r0.shape[1],nx*3*dof))@L
        K=J.transpose(0,2,1)
        H=bsr_matrix((K@J,np.arange(nx),np.arange(nx+1)),shape=(nx*3*dof,nx*3*dof))
        return (r0*r0).sum(),L.T@((K@r0[...,None]).ravel()),(L.T@H@L).tocsc()

class Development:
    def __init__(self,num,nq):
        # Reversed indefinite integral in separate subintervals of every cell.
        boundary=np.r_[edges,np.arange(7.125,15.01,.125)]
        u=np.linspace(0.,1.,num+1)
        y=(boundary[:-1,None]+np.diff(boundary)[:,None]*u[:-1]).ravel()
        self.R=Ring(np.r_[y,15.],nq)
        from numpy.polynomial.legendre import Legendre
        X=np.stack([Legendre.basis(m)(2*u-1) for m in range(num+1)],1)
        V=np.stack([(p.integ()(2*u-1)-p.integ()(1))/2 for p in map(Legendre.basis,range(num+1))],1)
        self.B=V@np.linalg.inv(X)
        self.num=num;self.dx=np.diff(boundary)[:,None,None]
        self.ind=np.arange(len(edges))*num
    def anti(self,f):
        n=self.num
        v=self.B@f[np.arange(len(self.dx))[:,None]*n+np.arange(n+1)]*self.dx
        prefix=np.cumsum(v[::-1,0],0)[::-1]-v[:,0]
        return np.vstack([(v[:,:-1]+prefix[:,None]).reshape(-1,f.shape[1]),np.zeros(f.shape[1],dtype=f.dtype)])
    def assess(self,t,v):
        R=self.R;R.set(t)
        w=R.field(v)
        z,p,q,b,c,d=w
        g1,g2,g3=R.g1,R.g2,R.g3
        target=R.X+R.Y
        E,F,G=g1-p*p,g2-p*q,g3-q*q
        W=(E*G-F*F)/R.det
        if np.min(W)<1.e-6:
            return np.r_[np.min(W),np.min(E/g1),np.full(13,np.nan)],np.zeros((len(R.q),3))
        a=-np.sqrt(E);u=F/a;h=np.sqrt(G-u*u)
        ay=(dot(target[3],target[1])-b*p)/a
        fy=(dot(target[3],target[2])-b*q-u*ay)/(a*h)
        ei=(1+eps)*np.cos(R.q)+1j*np.sin(R.q)
        rot=ei/abs(ei)*np.exp(1j*self.anti(fy))
        hor=self.anti(a*rot)+R.r[-1]*ei
        wave=1j*np.fft.fftfreq(len(R.q),d=1/len(R.q))
        wave[len(R.q)//2]=0
        dq=lambda f:np.fft.ifft(np.fft.fft(f,axis=1)*wave,axis=1)
        xq=dq(hor);xy=a*rot
        A=(abs(xy)**2+p*p-g1)/g1
        B=((np.conj(xy)*xq).real+p*q-g2)/np.sqrt(g1*g3)
        C=(abs(xq)**2+q*q-g3)/g3
        sl=R.y<=end
        ad=np.maximum.reduce([abs(A),abs(B),abs(C)])
        ang=np.unravel_index(ad[sl].argmax(),ad[sl].shape)
        if t==0 or t==1:
            orig=R.X+(1.-2*t)*R.Y
            test=((orig[0,...,0]-R.X[-1,:,0].mean())+1j*(orig[0,...,1]-R.X[-1,:,1].mean()))
            diff=np.max(abs(test[sl]-hor[sl]))
        else:diff=-1.
        # True curvature of this developed graph in physical coordinates.
        def vec(x,y):return np.stack([x.real,x.imag,y],axis=-1)
        U=vec(xy,p);V=vec(xq,q)
        nrm=np.cross(V,U);det=dot(nrm,nrm);nrm/=np.sqrt(det)[...,None]
        l=dot(nrm,vec(rot*(ay+1j*a*fy),b))
        m0=dot(nrm,vec(dq(xy),c));nn=dot(nrm,vec(dq(xq),d))
        H=(dot(V,V)*l+dot(U,U)*nn-2*dot(U,V)*m0)/(2*det)
        K=(l*nn-m0*m0)/det
        k=abs(H)+np.sqrt(np.maximum(H*H-K,0))
        data=np.array([W.min(),(E/g1).min(),abs(A[sl]).max(),abs(B[sl]).max(),abs(C[sl]).max(),
            ad[sl].max(),R.y[ang[0]],R.q[ang[1]],diff,k[sl].max(),ad[0].max(),
            ad[(R.y>=2.45)&sl].max(),ad[(R.y>=3.25)&sl].max(),ad[(R.y>=5.)&sl].max(),ad[~sl].max()])
        return data,vec(hor[0],z[0])
N=np.unique(np.r_[np.concatenate([a+(b-a)*np.arange(5)/5 for a,b in zip(edges,edges[1:])]),end])
fit=Ring(N,na,True)
devs=[Development(6,96),Development(10,144)]
w=np.zeros((M,dof))
test=Ring(np.array([2.,2.092,2.4,3.31,4.9,6.72]),48,True)
test.set(.375)
gen=np.random.default_rng(1802);vec=gen.normal(size=w.shape);vec/=np.linalg.norm(vec)
a=gen.normal(size=w.shape)*.000047
B,J=test.system(a);tau=1.e-7
d1=(test.system(a+tau*vec,False)[-1]-test.system(a-tau*vec,False)[-1])/(2*tau)
error=np.max(abs(d1.ravel()-J@vec.ravel()))/max(1.,abs(d1).max())
print("DERIVATIVE",i,error,flush=True);assert error<2e-6
states=[];readings=[];rims=[];history=[]
for frame in [0,8,4,2,6,1,3,5,7]:
    t=frame/8
    fit.set(t)
    v=w.copy()
    lam=1.e-4
    if frame not in (0,8):
        for step in range(budget):
            f,grad,H=fit.system(v)
            diag=np.maximum(1.e-9,H.diagonal())
            for trial in range(13):
                dv=-spsolve(H+eye(len(grad),format="csc").multiply(lam*diag),grad)
                dv/=max(1.,abs(dv).max()/.045)
                vn=v+dv.reshape(v.shape)
                new=fit.system(vn,False)[0]
                rate=(f-new)/max(1.e-30,-2*grad@dv-dv@(H@dv))
                if rate>1.e-4:
                    lam=max(1.e-12,lam*(.31 if rate>.72 else 1.9 if rate<.27 else .99));v=vn
                    history.append([frame,step,f,new,lam])
                    break
                lam*=4
            else:break
            if f-new<max(1.e-25,f*1.e-11):break
    states.append(v)
    for it,u in enumerate([w,v] if frame not in (0,8) else [w]):
        f,res,W,tr,_=fit.system(u,False)
        for grid,dev in enumerate(devs):
            if grid==0 and not it and frame not in (0,8):continue
            vals,rim=dev.assess(t,u)
            row=np.r_[frame,it,grid,f,abs(res).max(),W.min(),abs(u).max(),vals]
            readings.append(row)
            if grid:rims.append(rim)
            print("DISK",i,*row,flush=True)
file="balanced-polar-heights.npz"
np.savez_compressed(file,case=i,y=N,knots=knots,states=states,readings=readings,rims=rims,history=history)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
