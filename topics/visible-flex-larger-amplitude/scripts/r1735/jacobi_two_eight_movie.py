"""Continuous XYZ seek between the true equal-metric 2/8 endpoint spheres."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
import jax
jax.config.update('jax_enable_x64',True)
import jax.numpy as j

E2=.332
E8=.0015


def geometry(s,n,ang):
    d=(16+12*s)/30
    Y=17*np.sqrt(s)+10
    y=2.4*np.sinh(np.linspace(-1,1,n)*np.arcsinh(Y/2.4))
    v=np.sqrt(s)*y
    LC=np.logaddexp(v,-v)-np.log(2)
    t=np.tanh(v)
    sech=1-t*t
    def rhs(y,g):
        a,lh,b,lg,I=g
        t=np.tanh(np.sqrt(s)*y)
        ds=d*(1-t*t)
        Q=.5*(1-t*t)-t*t/s
        return ds-a*a,a,-Q+.75*ds-b*b,b,np.exp(-2*lg)
    sol=solve_ivp(rhs,(0.,Y),[0.,0.,0.,0.,0.],method='DOP853',
                  rtol=4e-13,atol=2e-15,dense_output=True)
    assert sol.success
    hp,lh,gp,lg,I=sol.sol(abs(y))
    hp*=np.sign(y)
    gp*=np.sign(y)
    I*=np.sign(y)
    H,G=np.exp(lh),np.exp(lg)
    r=H/G
    dv=hp-gp
    L=.60
    z=L*I
    P=np.stack([r,0*r,z],axis=-1)[:,None,:]+np.zeros((1,ang,3))
    SY=np.stack([dv,0*r,L*r/H**2],axis=-1)[:,None,:]+np.zeros((1,ang,3))
    QY=np.stack([0*r,r*0+1,0*r],axis=-1)[:,None,:]+np.zeros((1,ang,3))
    q=2*np.pi*np.arange(ang)/ang
    def field(m):
        k=m/s
        poly=1. if m==2 else 1-(2*k+3)*t*t
        dp=0. if m==2 else -2*(2*k+3)*np.sqrt(s)*t*sech
        exp=np.exp(-k*LC)
        f=exp*poly
        fp=exp*(dp-m*t*poly/np.sqrt(s))
        A=f/G
        Ap=(fp-gp*f)/G
        B=H*((gp-(1-1/m**2)*hp)*f-fp/m**2)/L
        Bp=H*(gp-hp)*(fp-gp*f)/L
        C,S=np.cos(m*q)[None,:],np.sin(m*q)[None,:]
        def vv(U,V,W,c,h):
            return np.stack([U[:,None]*c,V[:,None]*h,W[:,None]*c],axis=-1)
        Y=vv(A,-A/m,B,C,S)
        Yy=vv(Ap/r,-Ap/(m*r),Bp/r,C,S)
        Yq=vv((-m+1/m)*A/r,0*A,-m*B/r,S,C)
        Ys=vv(A,A/m,B,S,C)
        Yys=vv(Ap/r,Ap/(m*r),Bp/r,S,C)
        Yqs=vv((m-1/m)*A/r,0*A,m*B/r,C,S)
        return (Y,Yy,Yq),(Ys,Yys,Yqs)
    return y,q,r,dv,(P,SY,QY),field(2),field(8),L,d


def harmonics(q,K):
    v=[np.ones_like(q)]
    d=[q*0]
    for k in range(1,K+1):
        v.extend([np.cos(k*q),np.sin(k*q)])
        d.extend([-k*np.sin(k*q),k*np.cos(k*q)])
    return np.array(v),np.array(d)


class Model:
    def __init__(self,s,n,nq,nt,nr,nf,nh):
        y,q,r,p0,X,V2,V8,L,d=geometry(s,n,nq)
        self.y,self.q=y,q
        self.r,self.nr,self.nf,self.nh=r,nr,nf,nh
        self.shape=(nh,nr+1,2*nf+1,3)
        self.s,self.d,self.L=s,d,L
        self.angles=np.linspace(0.,np.pi,nt)
        self.clock=j.array(np.sin(self.angles)[:,None]*np.cos(self.angles[:,None]*np.arange(nh)))
        self.kt=j.array(np.cos(self.angles))
        self.X=[j.array(t) for t in X]
        self.Y=[j.array(E2*a+E8*b) for a,b in zip(V2[0],V8[0])]
        self.seed=[j.array(a) for a in V2[1]]
        self.target=j.array(self.metric(self.X[1]+self.Y[1],self.X[2]+self.Y[2]))
        coord=np.tanh(y/2.20)
        idx=np.arange(nr+1)
        radial=np.cos(np.pi*(coord[:,None]+1)*idx/2)
        radial_y=-np.sin(np.pi*(coord[:,None]+1)*idx/2)*np.pi*idx*(1-coord[:,None]**2)/(2*2.2)
        self.rad=j.array(r[:,None]**3*radial)
        self.rady=j.array(r[:,None]**2*(3*p0[:,None]*radial+radial_y))
        self.radq=j.array(r[:,None]**2*radial)
        self.f,self.fd=map(j.array,harmonics(q,nf))
        # This finite exact correction fixes the equatorial quadrupole clock.
        win=np.exp(-.65*y*y)
        cos=np.cos(2*q)
        sin=np.sin(2*q)
        h0=r**3*win
        hy=r*r*(3*p0-1.3*y)*win
        self.pin=[j.array(np.stack([a[:,None]*b[None,:],z[:,None]*b[None,:],z[:,None]*b[None,:]],axis=-1))
                  for a,b,z in [(h0,cos,0*r),(hy,cos,0*r)]]
        self.pin.append(j.array(np.stack([-2*r[:,None]**2*win[:,None]*sin[None,:],
                                               r[:,None]**2*win[:,None]*cos[None,:],
                                               np.zeros((n,nq))],axis=-1)))
        self.rigidmarks=[0,nq//4,nq//2,3*nq//4]
        self.sign=j.array([1.,-1.,1.,-1.])

    @staticmethod
    def metric(A,B):
        return j.stack([j.sum(A*A,axis=-1),j.sum(A*B,axis=-1),j.sum(B*B,axis=-1)],axis=-1)

    def evaluate(self,flat,ret=False):
        c=flat[:-self.nh].reshape(self.shape)
        params=j.einsum('th,hkfc->tkfc',self.clock,c)
        def calc(R,Q):
            return j.einsum('yk,tkfc,fq->tyqc',R,params,Q)
        U=calc(self.rad,self.f)
        Uy=calc(self.rady,self.f)
        Uq=calc(self.radq,self.fd)
        D=calc(self.radq,self.f)
        Uq=Uq+j.stack([-D[:,:,:,1],D[:,:,:,0],D[:,:,:,2]*0],axis=-1)
        phi=self.clock@flat[-self.nh:]
        obs=j.mean(j.take(U[:,len(self.y)//2,:,0],j.array(self.rigidmarks),axis=1)*self.sign[None,:],axis=1)
        def total(i,raw):
            return (self.X[i][None]+self.kt[:,None,None,None]*self.Y[i][None]+raw
                    +phi[:,None,None,None]*self.seed[i][None]-obs[:,None,None,None]*self.pin[i][None])
        U,Uy,Uq=total(0,U),total(1,Uy),total(2,Uq)
        metric=self.metric(Uy,Uq)
        den=j.stack([self.target[:,:,0],j.sqrt(self.target[:,:,0]*self.target[:,:,2]),self.target[:,:,2]],axis=-1)
        error=(metric-self.target[None])/den[None]
        area=j.linalg.norm(j.cross(Uy,Uq),axis=-1)
        basearea=j.sqrt(self.target[:,:,0]*self.target[:,:,2]-self.target[:,:,1]**2)
        weights=j.array(1/(1+(self.y/5)**4))[None,:,None,None]
        loss=j.mean(weights*error**2)+.40*j.mean(weights*error**4)+.10*j.mean(j.maximum(.55-area/basearea,0.)**2)
        loss+=2.e-5*j.sum(c*c)+1.e-6*j.sum(phi*phi)
        if not ret:return loss
        return loss,error,U,Uy,Uq,area/basearea


def report(model,flat):
    loss,err,P,S,Q,ar=map(np.asarray,jax.jit(lambda p:model.evaluate(p,True))(j.array(flat)))
    r=model.r
    q=model.q
    X=np.stack([P[:,:,:,0]*np.cos(q)-P[:,:,:,1]*np.sin(q),
                P[:,:,:,0]*np.sin(q)+P[:,:,:,1]*np.cos(q),P[:,:,:,2]],axis=-1)
    diam=2*np.max(np.linalg.norm(X[0],axis=-1))
    E,F,G=np.sum(S*S,axis=-1),np.sum(S*Q,axis=-1),np.sum(Q*Q,axis=-1)
    N=np.cross(S,Q)
    N=N/np.linalg.norm(N,axis=-1)[...,None]
    g=np.fft.fftfreq(len(q),1/len(q))
    g[len(q)//2]=0
    def qd(T):
        V=np.fft.ifft(np.fft.fft(T,axis=2)*(1j*g[None,None,:,None]),axis=2).real
        V[:,:,:,0]-=T[:,:,:,1]
        V[:,:,:,1]+=T[:,:,:,0]
        return V
    # Scaled second form, with the radial derivative of the frame scale
    # dropping out of N dot F_yy. The curvature diagnostic excludes tiny poles.
    ss=np.sum(N*np.gradient(S,model.y,axis=1,edge_order=2),axis=-1)/r[None,:,None]
    sq=np.sum(N*qd(S),axis=-1)/r[None,:,None]
    qq=np.sum(N*qd(Q),axis=-1)/r[None,:,None]
    den=E*G-F*F
    H=(ss*G-2*sq*F+qq*E)/(2*den)
    K=(ss*qq-sq*sq)/den
    cv=np.abs(H)+np.sqrt(np.maximum(0,H*H-K))
    mask=r>.10
    peaks=np.max(np.abs(err),axis=(1,2))
    quart=np.arange(4)*len(q)//4
    v0=X[0,:,quart,:]
    v1=X[-1,:,quart,:]
    marks=0.
    for i in range(len(r)//2+1):
        A=np.concatenate([v0[:,i,:],v0[:,-1-i,:]],axis=0)
        B=np.concatenate([v1[:,i,:],v1[:,-1-i,:]],axis=0)
        A-=np.mean(A,axis=0)
        B-=np.mean(B,axis=0)
        D=np.linalg.svd(A.T@B/len(A),compute_uv=False)
        val=np.mean(np.sum(A*A+B*B,axis=1))-2*np.sum(D)
        marks=max(marks,float(np.sqrt(max(0,val))))
    return dict(loss=float(loss),rows=np.max(peaks,axis=0).tolist(),midpoint_rows=peaks[len(peaks)//2].tolist(),
                endpoint_error=float(np.max(peaks[[0,-1]])),min_scaled_area=float(np.min(ar)),
                block_curvature=float(np.max(cv[:,mask,:])),endpoint_block_curvature=float(np.max(cv[[0,-1]][:,mask,:])),
                diameter=float(diam),eight_mark=float(marks),mark_ratio=float(marks/diam),phases=peaks.tolist())


def main():
    name=os.environ['JACOBI_MOVIE']
    s={'slow':.10,'medium':.20,'fast':.40}[name]
    old=None
    oldrad=None
    rows=[]
    stages={}
    for i,(n,nq,nt,nr,nf,nh,it) in enumerate(((45,48,5,3,4,2,200),(65,64,7,5,6,3,350),
                                                (83,96,9,7,8,4,460))):
        model=Model(s,n,nq,nt,nr,nf,nh)
        c=np.zeros(model.shape)
        rad=np.zeros(nh)
        if old is not None:
            c[tuple(slice(0,x) for x in old.shape)]=old
            rad[:len(oldrad)]=oldrad
        else:rad[0]=.025
        p=np.r_[c.ravel(),rad]
        fg=jax.jit(jax.value_and_grad(lambda pp:model.evaluate(pp)))
        def obj(pp):
            f,d=fg(j.array(pp))
            return float(f),np.asarray(d)
        fit=minimize(obj,p,jac=True,method='L-BFGS-B',
                     options={'maxiter':it,'maxcor':24,'maxls':30,'ftol':1e-14,'gtol':1e-9})
        old=fit.x[:-nh].reshape(model.shape)
        oldrad=fit.x[-nh:]
        fine=Model(s,2*n-1,2*nq,17,nr,nf,nh)
        row=report(fine,fit.x)
        row.update(stage=i,iterations=int(fit.nit),nfev=int(fit.nfev),termination=str(fit.message),
                   s=s,radial_d=model.d,L=model.L,e2=E2,e8=E8,mode_n=2,mode_m=8,
                   training=[n,nq,nt,nr,nf,nh],verification=[2*n-1,2*nq,17])
        rows.append(row)
        stages['stage'+str(i)]=fit.x
        print('JACOBI_MOVIE_RETURN',json.dumps(row,allow_nan=False),flush=True)
        np.savez('jacobi_movie.npz',s=s,**stages)
        Path('jacobi_movie.json').write_text(json.dumps(rows,allow_nan=False)+'\n')
        jax.clear_caches()
if __name__=='__main__':
    main()
