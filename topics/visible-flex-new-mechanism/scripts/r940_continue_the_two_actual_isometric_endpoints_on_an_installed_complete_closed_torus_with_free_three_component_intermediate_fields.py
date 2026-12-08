"""Two genuine equal-metric endpoints and a relative whole-surface middle solve.
Outside a material collar the complete torus is unchanged; that component of the
relative trial is a specified restriction. Every supported field has zero 2-jets
on the cut. The explicit finite-width base is tested numerically, separately
from the sufficiently-thin installed torus theorem."""
import json,math
import numpy as np
from numpy.polynomial import Polynomial,Legendre
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh
from scipy.spatial import cKDTree
from r940_solve_the_full_doubly_periodic_linear_gauss_codazzi_equations_and_both_spatial_holonomies_of_the_inflected_tube import fundamental,derivative,rho
from r940_normalize_the_actual_whole_torus_bending_operator_by_spatial_work_and_test_true_quadratic_corrections import symvec
TWOPI=2*np.pi

class Spine:
    def __init__(self):
        t,X,T,e,N,E,J,alpha,speed,hc,hs,wa,wb,ww=fundamental(1024)
        ds=np.linalg.norm(derivative(X),axis=-1)
        tau=-np.sum(derivative(N)*e,axis=1)/ds
        k=np.sum(derivative(T)*e,axis=1)/ds
        v=-1/tau;kap=k*v
        op=derivative(kap)/(2*np.sqrt(v))
        ff=np.fft.fftfreq(len(t))*len(t);ff[0]=1
        omega=np.fft.ifft(np.fft.fft(op)/(1j*ff)).real;omega-=omega[len(t)//4]
        data=np.column_stack((X,T,e,N,E,tau,v,kap,omega,ds))
        self.spl=CubicSpline(np.r_[t,TWOPI],np.vstack((data,data[0])),axis=0,bc_type='periodic')
    def val(self,t,j=0):return self.spl(np.remainder(t,TWOPI),j)

def Gwindow(z):
    # Primitive of the primitive of P: one on [0,.5], quintic smooth to zero at 1.
    u=np.clip(2*z-1,0.,1.)
    trans=Polynomial([1,0,0,-10,15,-6])
    I=trans.integ();K=(trans*Polynomial([0,1])).integ()
    first=.5+.5*I(u);second=.125+.25*(I(u)+K(u))
    return np.where(z<=.5,.5*z*z,z*first-second)

def coefficient(x,a,h):
    scales=np.array([a,.5*h,h])
    w=np.linalg.solve(np.stack([np.ones(3),scales,scales**2]),[1.,0.,0.])
    z=np.abs(x);g=sum(m*b*b*Gwindow(z/b) for m,b in zip(w,scales))
    return np.where(z<=a/2,1.,np.where(z>=h,0.,2*g/np.maximum(z*z,1e-150)))

def section(sp,t,x,a,h):
    A=sp.val(t);X,T,e,N,E=np.split(A[...,:15],5,axis=-1)
    tau=A[...,15];speed=A[...,19];w=np.sqrt(1+(rho*tau)**2)
    Y=X+rho*(np.sin(x)[...,None]*E+(1-np.cos(x))[...,None]*N)
    u=rho*x/w;j=t+rho*rho*tau*x/(w*speed)
    B=sp.val(j);R=B[...,:3]+u[...,None]*B[...,6:9]
    return Y+coefficient(x,a,h)[...,None]*(R-Y)

def physical_mesh(sp,a,h,nt=96):
    t=TWOPI*np.arange(nt)/nt
    # The small physical collar is resolved independently of the large torus.
    x=np.unique(np.r_[np.linspace(-np.pi,np.pi,161)[:-1],np.linspace(-3*a,3*a,107),np.linspace(-h,h,111)])
    A,B=np.meshgrid(t,x,indexing='ij')
    ht=.00023;hx=min(.00009,a/200)
    F=lambda dt,du:section(sp,np.remainder(A+dt,TWOPI),np.remainder(B+du+np.pi,TWOPI)-np.pi,a,h)
    X=F(0,0);x1=(F(ht,0)-F(-ht,0))/(2*ht);x2=(F(0,hx)-F(0,-hx))/(2*hx)
    tt=(F(ht,0)+F(-ht,0)-2*X)/ht**2;uu=(F(0,hx)+F(0,-hx)-2*X)/hx**2
    tu=(F(ht,hx)-F(-ht,hx)-F(ht,-hx)+F(-ht,-hx))/(4*ht*hx)
    normal=np.cross(x1,x2);normal/=np.linalg.norm(normal,axis=-1)[...,None]
    D=np.stack([x1,x2],axis=-2);iC=np.linalg.inv(np.linalg.cholesky(D@D.swapaxes(-1,-2)))
    dot=lambda v:np.sum(normal*v,axis=-1)
    shape=np.stack((dot(tt),dot(tu),dot(tu),dot(uu)),axis=-1).reshape(X.shape[:2]+(2,2))
    K=np.linalg.eigvalsh(iC@shape@iC.swapaxes(-1,-2));R=1.716
    XX=X.reshape(-1,3);NN=normal.reshape(-1,3);out=XX+R*NN;inn=XX-R*NN
    pt=cKDTree(XX);it=cKDTree(inn);edges=X[::4,::3].reshape(-1,3)
    from scipy.spatial.distance import pdist
    summary=dict(a=a,h=h,curvature=float(abs(K).max()),diameter_lower=float(pdist(edges).max()),
                ordinary=float(min(pt.query(out)[0].min(),pt.query(inn)[0].min())-R),
                opposite=float(it.query(out)[0].min()-2*R),N=len(XX))
    f=sp.val(A);tau=f[...,15];w=np.sqrt(1+(rho*tau)**2)
    u=rho*B/w;j=A+rho*rho*tau*B/(w*f[...,19]);ff=sp.val(j)
    xi=np.sqrt(ff[...,16])/np.where(abs(u)>1e-15,u,1e-15)-ff[...,18]
    return summary,(XX,NN,xi.ravel(),B.ravel())

def profile(z,j):
    # A polynomial supported in [-1,1], with enough exact zero jets to extend by zero.
    f=(Polynomial([1,0,-1])**8)*Legendre.basis(j).convert(kind=Polynomial)
    return f(z),f.deriv(1)(z),f.deriv(2)(z)

class Collar:
    def __init__(self,sp,C,nt,nz,mode,order):
        self.C=C;t=TWOPI*np.arange(nt)/nt
        z,weights=np.polynomial.legendre.leggauss(nz)
        self.z=z;self.t=t
        f=sp.val(t);d=sp.val(t,1)
        self.zeta=np.broadcast_to(z[None,:],(nt,nz))
        T,e,N=np.split(f[:,3:12],3,axis=-1)
        Dv=f[:,16,None];kp=f[:,17,None];om=f[:,18,None]
        vt=d[:,16,None];kpt=d[:,17,None];omt=d[:,18,None]
        xi=C*(1.8+.65*z[None,:]); xiz=.65*C;u=np.sqrt(Dv)/(xi+om)
        ut=u*(vt/(2*Dv)-omt/(xi+om));uz=-u*xiz/(xi+om)
        w=Dv-kp*u;wt=vt-kpt*u-kp*ut;wz=-kp*uz
        self.u=u
        X=f[:,None,:3]+u[...,None]*e[:,None,:]
        Dt=d[:,None,:3]+ut[...,None]*e[:,None,:]+u[...,None]*d[:,None,6:9]
        Dz=uz[...,None]*e[:,None,:]
        self.X=X;self.initial=np.stack((Dt,Dz),axis=-2)
        self.normal_base=np.cross(Dt,Dz);self.normal_base/=np.linalg.norm(self.normal_base,axis=-1)[...,None]
        self.V=[];self.der=[]
        for j in range(5):
            val,fp,fpp=profile(z,j);fp=fp/xiz;fpp=fpp/(xiz*xiz)
            P=-u*fp/(2*np.sqrt(Dv));Q=u*val-w*fp/(2*np.sqrt(Dv))
            Pt=-ut*fp/(2*np.sqrt(Dv))-P*vt/(2*Dv)
            Qt=ut*val-wt*fp/(2*np.sqrt(Dv))+w*fp*vt/(4*Dv**1.5)
            Pz=-(uz*fp+u*fpp*xiz)/(2*np.sqrt(Dv))
            Qz=uz*val+u*fp*xiz-(wz*fp+w*fpp*xiz)/(2*np.sqrt(Dv))
            vec=P[...,None]*T[:,None,:]+Q[...,None]*N[:,None,:]
            dt=Pt[...,None]*T[:,None,:]+Qt[...,None]*N[:,None,:]+P[...,None]*d[:,None,3:6]+Q[...,None]*d[:,None,9:12]
            dz=Pz[...,None]*T[:,None,:]+Qz[...,None]*N[:,None,:]
            self.V.append(vec);self.der.append(np.stack((dt,dz),axis=-2))
        self.weights=(weights[None,:]*np.linalg.norm(np.cross(Dt,Dz),axis=-1))
        self.weights=np.sqrt(self.weights/self.weights.sum())
        frame=[T,e,N];frame_t=[d[:,3:6],d[:,6:9],d[:,9:12]]
        for ch in range(3):
            for m in range(mode+1):
                for trig in range(1 if m==0 else 2):
                    g=np.cos(m*t) if trig==0 else np.sin(m*t)
                    gt=-m*np.sin(m*t) if trig==0 else m*np.cos(m*t)
                    f0=g[:,None]*frame[ch];df=gt[:,None]*frame[ch]+g[:,None]*frame_t[ch]
                    for j in range(order):
                        f1,fz,_=profile(z,j)
                        self.V.append(f0[:,None,:]*f1[None,:,None])
                        self.der.append(np.stack((df[:,None,:]*f1[None,:,None],f0[:,None,:]*fz[None,:,None]),axis=-2))
        self.V=np.stack(self.V,axis=-1);self.der=np.stack(self.der,axis=-1)

    def independent_position_derivatives(self):
        z=self.z;at=np.polynomial.legendre.legvander(z,len(z)-1)
        dat=np.stack([Legendre.basis(j).deriv()(z) for j in range(len(z))],axis=1)
        mat=np.linalg.solve(at.T,dat.T).T
        y=self.V[...,:5];d=self.der[...,:5]
        computed=np.einsum('jk,tkah->tjah',mat,y)
        zerr=float(np.max(abs(computed-d[...,1,:,:]))/np.max(abs(d[...,1,:,:])))
        terr=float(np.max(abs(derivative(y)-d[...,0,:,:]))/np.max(abs(d[...,0,:,:])))
        xz=float(np.max(abs(np.einsum('jk,tkh->tjh',mat,self.X)-self.initial[...,1,:]))/np.max(abs(self.initial[...,1,:])))
        if zerr>2e-7 or xz>2e-6:raise ArithmeticError(('independent position versus declared z derivative',zerr,xz))
        return dict(relative_dz=zerr,relative_dt=terr,base_dz=xz)

    def geometry(self,c,static):
        X=self.X+self.V@c;D=self.initial+self.der@c
        TT=derivative(D[...,0,:]);TZ=derivative(D[...,1,:])
        zz=self.z;I=np.eye(len(zz))
        at=np.polynomial.legendre.legvander(zz,len(zz)-1)
        dat=np.stack([Legendre.basis(j).deriv()(zz) for j in range(len(zz))],axis=1)
        mat=np.linalg.solve(at.T,dat.T).T
        ZZ=np.einsum('jk,tkh->tjh',mat,D[...,1,:])
        normal=-np.cross(D[...,0,:],D[...,1,:]);normal/=np.linalg.norm(normal,axis=-1)[...,None]
        dot=lambda a:np.sum(normal*a,axis=-1)
        B=np.stack((dot(TT),dot(TZ),dot(TZ),dot(ZZ)),axis=-1).reshape(X.shape[:2]+(2,2))
        ci=np.linalg.inv(np.linalg.cholesky(D@D.swapaxes(-1,-2)))
        k=np.linalg.eigvalsh(ci@B@ci.swapaxes(-1,-2))
        if static is None:return float(abs(k).max())
        x0,n0=static;xx=np.vstack((x0,X.reshape(-1,3)));nn=np.vstack((n0,normal.reshape(-1,3)))
        rr=1.716;out=xx+rr*nn;inn=xx-rr*nn;tree=cKDTree(xx)
        return dict(collark=float(abs(k).max()),ordinary=float(min(tree.query(out)[0].min(),tree.query(inn)[0].min())-rr),
                    opposite=float(cKDTree(out).query(inn)[0].min()-2*rr))
    
    def coordinates(self,eps,norms=None):
        total=self.V.shape[-1]
        if norms is None:
            norms=np.sqrt(np.sum((self.V*self.weights[...,None,None])**2,axis=(0,1,2)))
        if not getattr(self,'normalized',False):
            self.V/=norms;self.der/=norms;self.normalized=True
        ref=self.initial+eps*self.der[...,0]
        self.G=ref@ref.swapaxes(-1,-2)
        self.Ci=np.linalg.inv(np.linalg.cholesky(self.G))
        self.cols=np.einsum('...ij,...jak->...iak',self.Ci,self.der)
        self.init=np.einsum('...ij,...ja->...ia',self.Ci,self.initial)
        self.I=np.eye(2)
        return norms

    def price(self,c,want=False):
        D=self.init+np.einsum('...iak,k->...ia',self.cols,c)
        G=D@D.swapaxes(-1,-2)-self.I
        row=(symvec(G)*self.weights[...,None]).ravel()
        data=dict(rms=float(np.linalg.norm(row)),peak=float(abs(np.linalg.eigvalsh(G)).max()))
        if not want:return data
        J=np.einsum('...iak,...ja->...ijk',self.cols,D);J+=J.swapaxes(-2,-3).copy()
        rows=np.stack((J[...,0,0,:],np.sqrt(2)*J[...,0,1,:],J[...,1,1,:]),axis=-2)
        return data,row,(rows*self.weights[...,None,None]).reshape(-1,len(c))

def main():
    sp=Spine()
    pairs=[physical_mesh(sp,a,h) for a,h in ((.006,.8),(.018,1.0),(.045,1.2))]
    meshes=[v[0] for v in pairs]
    print('MESH '+json.dumps(meshes),flush=True)
    choice=max([m for m in meshes if m['curvature']<1/1.716],key=lambda m:m['a'],default=meshes[0])
    C=10/choice['a']
    x0,n0,xi,x=pairs[meshes.index(choice)][1];outside=(abs((xi/C-1.8)/.65)>=1)|(abs(x)>choice['a']/2)
    static=(x0[outside],n0[outside])
    trains=Collar(sp,C,48,36,3,5);held=Collar(sp,C,128,80,3,5)
    verification=held.independent_position_derivatives()
    # Set one absolute nonzero amplitude and keep it at all subsequent phases.
    W=trains.initial;I=np.linalg.inv(np.linalg.cholesky(W@W.swapaxes(-1,-2)))
    DY=I@trains.der[...,0];p=float(np.linalg.eigvalsh(DY@DY.swapaxes(-1,-2)).max())**.5
    eraw=.013/p;eps=eraw*np.linalg.norm(trains.V[...,0]*trains.weights[...,None])
    norm=trains.coordinates(eps);held.coordinates(eps,norm)
    nr=len(norm);unit=np.zeros(nr);unit[0]=1.
    # Reprice the original nonzero slope setting before choosing a different
    # working amplitude that leaves focal margin on this explicit changed input.
    probe=[held.geometry(sign*eps*unit,None) for sign in (-1,1)]
    initial_eps=eps;choices=[]
    for exponent in range(28):
        candidate=initial_eps*2.0**(-exponent)
        kappas=[held.geometry(sign*candidate*unit,None) for sign in (-1,1)]
        choices.append([exponent,candidate,kappas])
        if max(kappas)<.56:
            eps=candidate
            break
    else:raise ArithmeticError('no curved-collar focal allowance')
    eraw*=eps/initial_eps
    trains.coordinates(eps,norm);held.coordinates(eps,norm)
    V=(trains.V*trains.weights[...,None,None]).reshape(-1,nr)
    # Keep one actual material projection on the chord between the known endpoints.
    A=V[:,0]@V;A=A/float(A@unit)
    from scipy.linalg import null_space
    K=null_space(A[None,:]);scales=[];coefs=[];prices=[]
    for h in np.linspace(0,1,7):
        target=np.cos(np.pi*h)*eps;v=target*unit
        val0=held.price(v)
        if h not in (0.,1.):
            for step in range(10):
                z,err,J=trains.price(v,True);P=J@K
                dual,sing,rt=np.linalg.svd(P,full_matrices=False)
                dx=-K@(rt.T@((dual.T@err)*sing/(sing**2+1e-10*sing[0]**2)))
                moved=False
                for rate in (1.,.5,.25,.125,.0625,.03125):
                    trial=v+rate*dx
                    if trains.price(trial)['rms']<z['rms']*(1-1e-9):
                        v=trial;moved=True;break
                if not moved:break
        prices.append(dict(h=float(h),start=val0,fit=trains.price(v),held=held.price(v),projection=float(A@v/eps),
                           physical_rms=float(np.linalg.norm(V@v)),free_coefficients=float(np.linalg.norm(v-target*unit)),geometry=held.geometry(v,static)))
        coefs.append(v)
    out=dict(physical_surface=meshes,C=C,raw_amplitude=eraw,amplitude_in_world_rms=eps,relative_peak_gradient=.013,
             true_inner_width=float(held.u.max()),true_outer_width=float(held.u.min()),rows=prices,independent=verification,
             original_fixed_slope_focal=probe,actual_chosen_gradient=.013*eps/initial_eps,working_trials=choices)
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
    with open('actual-fixed-sign-metric-seven-phase-whole-surface-relative-collar.json','w') as f:json.dump(out,f)
    np.savez_compressed('relative-whole-torus-seven-actual-states-and-changed-metric.npz',z=held.z,t=held.t,
        center=held.X,relative_metric=held.G,world=np.stack([held.X+held.V@v for v in coefs]),
        coefficient=np.array(coefs),norm=norm,parameters=[choice['a'],choice['h'],C,eraw])
if __name__=='__main__':main()
