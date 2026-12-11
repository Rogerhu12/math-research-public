"""Geometry of an even two/eight-mode sphere after an exact radial deformation."""
import numpy as np
from scipy.integrate import solve_ivp


def quantities(y, word):
    s, a, w, b, v = word
    y = np.asarray(y)
    T = np.tanh(np.sqrt(s) * y)
    h = 1 - T*T
    def bump(scale):
        z = y / scale
        E = np.exp(-z*z)
        return 1-E, 2*z*E/scale, 2*(1-2*z*z)*E/scale**2
    x, xp, xpp = bump(w)
    z, zp, zpp = bump(v)
    f, fp, fpp = a*x+b*z, a*xp+b*zp, a*xpp+b*zpp
    delta = fpp - 4*T/np.sqrt(s)*fp + fp*fp
    D = (16+12*s)/30*h + (64/60)*delta
    B = .5*h - T*T/s + (16+12*s)/120*h + delta/60
    lc = np.logaddexp(np.sqrt(s)*y, -np.sqrt(s)*y)-np.log(2)
    h2 = np.exp(f-2/s*lc)
    h2p = h2*(fp-2*T/np.sqrt(s))
    e8 = np.exp(-8/s*lc)
    pol = 1-(16/s+3)*T*T
    h8 = e8*pol
    h8p = e8*(-8/np.sqrt(s)*T*pol-2*(16/s+3)*np.sqrt(s)*T*h)
    return D,B,[(2,h2,h2p),(8,h8,h8p)]


def radial(word, n, signed=False):
    s = word[0]
    Ymax = 11+12*np.sqrt(s)
    zt = np.linspace(-1 if signed else 0,1,n)
    y = 2*np.sinh(zt*np.arcsinh(Ymax/2))
    def eq(y, X):
        H,Hp,G,Gp,I = X
        D,B,_ = quantities(y,word)
        return Hp,D*H,Gp,(D-B)*G,1/G**2
    def event(y, X):
        return min(X[0], X[2])-.12
    event.terminal = True
    event.direction = -1
    sol = solve_ivp(eq,(0,Ymax),[1.,0,1.,0,0],rtol=3e-10,atol=3e-12,
                    method='DOP853',dense_output=True,events=event)
    if not sol.success or sol.t[-1]<Ymax-.000001:
        raise ValueError('radial fundamental solution lost positivity')
    H,Hp,G,Gp,I=sol.sol(abs(y))
    for arr in (Hp,Gp,I): arr *= np.sign(y)
    if Hp[-1]<=0 or Gp[-1]/G[-1]<.8/np.sqrt(s):
        raise ValueError('wrong asymptotic order of radial fundamental solution')
    u, v = Gp/G, Hp/H
    D,B,fields = quantities(y,word)
    up, vp = D-B-u*u, D-v*v
    r = H/G
    rp = r*(v-u)
    rpp = r*((v-u)**2+vp-up)
    raw = [(r,rp,rpp,I,1/G**2,-2*u/G**2)]
    for m,h,hp in fields:
        hpp=(D-m**2*B)*h
        A=h/G
        Ap=(hp-u*h)/G
        App=(hpp-2*u*hp+(u*u-up)*h)/G
        J=H*((u-(1-1/m**2)*v)*h-hp/m**2)
        Jp=H*(u-v)*(hp-u*h)
        Jpp=H*((v*(u-v)+up-vp)*(hp-u*h)+(u-v)*(hpp-u*hp-up*h))
        raw.append((A,Ap,App,J,Jp,Jpp))
    return y,raw


def posjet(raw, nq, L, e, e8):
    q=2*np.pi*np.arange(nq)/nq
    r,rs,rss,z,zs,zss=(x[:,None] for x in raw[0])
    one=np.ones((1,nq))
    z0=np.zeros_like(r*one)
    def xyz(x,y,z):
        return np.stack([x+z0,y+z0,z+z0],axis=-1)
    X=np.stack([xyz(r,0,L*z),xyz(rs,0,L*zs),xyz(0,r,0),
                xyz(rss,0,L*zss),xyz(0,rs,0),xyz(-r,0,0)])
    Y=np.zeros_like(X)
    for m,amp,stuff in [(2,e,raw[1]),(8,e8,raw[2])]:
        a,ap,app,j,jp,jpp=(x[:,None] for x in stuff)
        j,jp,jpp=j/L,jp/L,jpp/L
        c=np.cos(m*q)
        h=np.sin(m*q)
        g=m-1/m
        Y+=amp*np.stack([xyz(a*c,-a/m*h,j*c),xyz(ap*c,-ap/m*h,jp*c),
                  xyz(-g*a*h,0,-m*j*h),xyz(app*c,-app/m*h,jpp*c),
                  xyz(-g*ap*h,0,-m*jp*h),xyz(-(m*m-1)*a*c,-g*a*h,-m*m*j*c)])
    return q,X,Y


def invariants(U):
    A,B=U[1:3]
    cr=np.cross(B,A)
    area=np.linalg.norm(cr,axis=-1)
    N=cr/area[...,None]
    d=lambda x,y: np.sum(x*y,axis=-1)
    e,f,g=d(A,A),d(A,B),d(B,B)
    l,m,n=[d(N,w) for w in U[3:]]
    H=(l*g+n*e-2*m*f)/(2*area*area)
    K=(l*n-m*m)/(area*area)
    radius=np.abs(H)+np.sqrt(np.maximum(0,H*H-K))
    return H,K,radius,N


def screen(raw,nq,L,e,e8):
    q,X,Y=posjet(raw,nq,L,e,e8)
    P,M=X+Y,X-Y
    D=float(2*np.max(np.linalg.norm(P[0],axis=-1)))
    hp,kp,cp,_=invariants(P)
    hm,km,cm,_=invariants(M)
    bad=np.minimum(kp,km)*((hp*hm)<0)
    cmax=float(max(cp.max(),cm.max()))
    gate=float(np.maximum(0,bad).max())
    # Eight labelled horizontal-axis points on two reflected latitudes.
    idx=np.arange(4)*nq//4
    def cloud(T):
        r=T[0][:,idx]
        u=np.cos(q[idx])
        v=np.sin(q[idx])
        cart=np.stack([r[:,:,0]*u-r[:,:,1]*v,r[:,:,0]*v+r[:,:,1]*u,r[:,:,2]],axis=2)
        both=np.concatenate([cart,cart*np.array([1,1,-1])],axis=1)
        return both-both.mean(axis=1,keepdims=True)
    A,B=cloud(P),cloud(M)
    cov=np.matmul(A.transpose(0,2,1),B)/8
    sv=np.linalg.svd(cov,compute_uv=False).sum(axis=-1)
    m=np.sqrt(np.maximum(0,((A*A+B*B).sum(axis=-1)).mean(axis=1)-2*sv))
    return dict(D=D,displacement=float(m.max()),ratio=float(m.max()/D),
                curvature_D=cmax*D,opposite_K=gate,
                K_agreement=float(np.max(abs(kp-km))))

FROZEN={"narrow323":[[0.12,0.6773437499999999,0.69234375,-0.62734375,2.5965625],0.78,0.323,0.000035],"narrow330":[[0.12,0.6773437499999999,0.69234375,-0.62734375,2.5965625],0.78,0.33,0.000035],"middle323":[[0.32,0.6773437499999999,0.69234375,-0.62734375,2.5965625],0.78,0.323,0.000035],"middle330":[[0.32,0.6773437499999999,0.69234375,-0.62734375,2.5965625],0.78,0.33,0.000035]}

import json
import os
from pathlib import Path
from scipy.integrate import cumulative_simpson
from scipy.optimize import minimize
import jax
jax.config.update('jax_enable_x64', True)
import jax.numpy as j


def cantor_field(X,dy,dq):
    r=X[2,:,:,1]
    ry=X[1,:,:,0]
    zy=X[1,:,:,2]
    return np.stack([dq[:,:,2]/r,
         (dy[:,:,0]*zy-dy[:,:,2]*ry)/(ry*ry+zy*zy),
         -dq[:,:,0]/r],axis=-1)


def cutoff(x):
    v=np.clip(x,0,1)
    return v**3*(10+v*(-15+6*v)),30*v*v*(1-v)**2


class MovingRotation:
    def __init__(self, settings, ny,nq,nt,nr,nf,nh):
        word,L,e,e8=settings
        y,raw=radial(word,ny,signed=True)
        q,X,Y=posjet(raw,nq,L,e,e8)
        r,rp=raw[0][:2]
        self.y,self.q,self.rad0=y,q,r
        self.shape=(nh,nr+1,2*nf+1,3)
        self.X,self.Y,self.F=j.array(X),j.array(Y),j.array(X+Y)
        W=cantor_field(X,Y[1],Y[2])
        Wy=cantor_field(X,Y[3]-np.cross(W,X[3]),Y[4]-np.cross(W,X[4]))
        Wq=cantor_field(X,Y[4]-np.cross(W,X[4]),Y[5]-np.cross(W,X[5]))
        self.W=j.array(np.stack([W,Wy,Wq]))
        # Relative body spin at the two exact frames, checked with true position jets.
        self.initial_check=float(np.max(abs(np.cross(W,X[1:3])-Y[1:3])/
                                         (np.linalg.norm(X[1:3],axis=-1)[...,None]+1e-300)))
        assert self.initial_check<2e-7,self.initial_check
        angle=np.linspace(0.,np.pi,nt)
        self.clock=j.array(np.sin(angle)[:,None]*np.cos(angle[:,None]*np.arange(nh)))
        self.lam=j.array((1-np.cos(angle))[:,None,None,None]/2)
        mer=np.tanh(y/2.1)
        k=np.arange(nr+1)[None,:]
        rad=np.cos(np.pi*(1+mer[:,None])*k/2)
        Dr=-np.sin(np.pi*(1+mer[:,None])*k/2)*np.pi*k/2*(1-mer[:,None]**2)/2.1
        env=r*r/(1+r*r)
        envp=2*r*rp/(1+r*r)**2
        self.R,self.Ry=j.array(env[:,None]*rad),j.array(envp[:,None]*rad+env[:,None]*Dr)
        vec,dvec=[np.ones_like(q)],[np.zeros_like(q)]
        for k in range(1,nf+1):
            vec.extend([np.cos(k*q),np.sin(k*q)])
            dvec.extend([-k*np.sin(k*q),k*np.cos(k*q)])
        self.A,self.Aq=map(j.array,(vec,dvec))
        south=cumulative_simpson(np.eye(ny),x=y,initial=0,axis=0)
        north=cumulative_simpson(np.eye(ny)[::-1],x=-y[::-1],initial=0,axis=0)[::-1]
        xi,xip=cutoff((y+2.5)/5)
        cut,_=cutoff((max(y)*.95-abs(y))/(.18*max(y)))
        self.cut=j.array(cut)[None,:,None,None]
        self.I=j.array((1-xi[:,None])*south-xi[:,None]*north)
        self.last=j.array(south[-1])
        self.xi,self.xip=map(lambda z:j.array(z)[None,:,None,None],(xi,xip/5))
        ct,st=np.cos(q),np.sin(q)
        self.ct,self.st=j.array(ct),j.array(st)
        metric=self.metric(self.F[1],self.F[2])
        self.target=metric
        self.den=j.stack([metric[:,:,0],j.sqrt(metric[:,:,0]*metric[:,:,2]),metric[:,:,2]],axis=-1)
        self.norm=j.sqrt(metric[:,:,0]+metric[:,:,2])
        self.weight=j.array((.12+1/(1+(y/4)**4)))[None,:,None,None]

    @staticmethod
    def metric(a,b):
        return j.stack([j.sum(a*a,axis=-1),j.sum(a*b,axis=-1),j.sum(b*b,axis=-1)],axis=-1)

    def angmean(self,A):
        x=j.mean(A[:,:,0]*self.ct-A[:,:,1]*self.st,axis=1)[:,None]
        y=j.mean(A[:,:,0]*self.st+A[:,:,1]*self.ct,axis=1)[:,None]
        z=j.mean(A[:,:,2],axis=1)[:,None]
        return j.stack([x*self.ct+y*self.st,-x*self.st+y*self.ct,z+0*self.ct],axis=-1)

    def frames(self,flat,report=False):
        pars=j.einsum('th,hkfc->tkfc',self.clock,flat.reshape(self.shape))
        def f(r,a):
            return j.einsum('yk,tkfc,fq->tyqc',r,pars,a)
        U=f(self.R,self.A)
        Uy=f(self.Ry,self.A)
        Uq=f(self.R,self.Aq)+j.stack([-U[:,:,:,1],U[:,:,:,0],0*U[:,:,:,2]],axis=-1)
        C,Cy,Cq=[s-self.lam*w for s,w in zip((U,Uy,Uq),self.W)]
        denom=1+j.sum(C*C,axis=-1,keepdims=True)
        def act(b):
            return b+2*j.cross(C,b+j.cross(C,b))/denom
        def body(cd):
            return 2*(cd-j.cross(C,cd))/denom
        ky,kq=body(Cy),body(Cq)
        wy,wq=act(self.F[1]),act(self.F[2])
        curl=act(j.cross(ky,self.F[2])-j.cross(kq,self.F[1]))
        scaled=curl/self.norm[None,:,:,None]
        lin=lambda i:self.X[i]+(1-2*self.lam)*self.Y[i]
        a=self.cut*(wy-lin(1))
        aq=self.cut*(act(self.F[4]+j.cross(kq,self.F[1]))-lin(4))
        tot=j.einsum('y,tyqc->tqc',self.last,a)
        mean=self.angmean(tot)
        def integ(w): return j.einsum('ij,tjqc->tiqc',self.I,w)
        S=lin(1)+a+self.xip*(mean-tot)[:,None]
        Q=lin(2)+integ(aq)
        err=(self.metric(S,Q)-self.target)/self.den
        tail=.09*j.mean(self.weight*scaled*scaled)
        loss=j.mean(self.weight*err**2)+.4*j.mean(self.weight*err**4)+tail
        loss+=1e-6*j.mean(flat**2)
        if not report:return loss
        P=lin(0)+integ(a)+self.xi*mean[:,None]
        area=j.linalg.norm(j.cross(S,Q),axis=-1)
        base=j.linalg.norm(j.cross(self.F[1],self.F[2]),axis=-1)
        return (loss,err,P,S,Q,scaled,area/base)


def summarize(model,p):
    loss,err,P,S,Q,curl,area=map(np.asarray,jax.jit(lambda x:model.frames(x,True))(j.array(p)))
    q,y=model.q,model.y
    cr=np.cross(Q,S)
    area0=np.linalg.norm(cr,axis=-1)
    n=cr/np.maximum(area0[...,None],1e-220)
    def dot(v,w):return (v*w).sum(axis=-1)
    def dq(V):
        modes=np.fft.fftfreq(len(q),1/len(q))
        modes[len(q)//2]=0
        v=np.fft.ifft(np.fft.fft(V,axis=2)*(1j*modes[None,None,:,None]),axis=2).real
        v[:,:,:,0]-=V[:,:,:,1]
        v[:,:,:,1]+=V[:,:,:,0]
        return v
    ss=dot(n,np.gradient(S,y,axis=1,edge_order=2))
    sq=dot(n,dq(S))
    qq=dot(n,dq(Q))
    e,f,g=dot(S,S),dot(S,Q),dot(Q,Q)
    den=np.maximum(area0**2,1e-275)
    H=(ss*g-2*sq*f+qq*e)/(2*den)
    K=(ss*qq-sq*sq)/den
    cu=np.abs(H)+np.sqrt(np.maximum(0,H*H-K))
    mask=model.rad0>.08
    rows=np.abs(err).max(axis=(1,2))
    center=len(rows)//2
    # Position derivative cross-check by independent angular differentiation.
    dqerr=np.linalg.norm(dq(P)-Q,axis=-1)/(np.linalg.norm(Q,axis=-1)+1e-250)
    return dict(loss=float(loss),phase_rows=rows.tolist(),all_rows=rows.max(axis=0).tolist(),
                midpoint_rows=rows[center].tolist(),min_area=float(area.min()),
                scaled_curl_peak=float(abs(curl).max()),frame_endpoint=float(rows[[0,-1]].max()),
                angle_check=float(dqerr[:,mask,:].max()),curvature_block=float(cu[:,mask,:].max()),
                start_end_countercheck=model.initial_check)


def main():
    name=os.environ['SO3_MOVIE']
    word,L,e,e8=FROZEN[name]
    settings=[word,L,e,e8]
    records=[]
    coefs={}
    old=None
    for z,(ny,nq,nt,nr,nf,nh,it) in enumerate([
            (43,40,5,3,5,2,160),(61,64,7,5,8,3,280),(81,80,9,7,10,4,380)]):
        model=MovingRotation(settings,ny,nq,nt,nr,nf,nh)
        c=np.zeros(model.shape)
        if old is not None:
            c[tuple(slice(0,n) for n in old.shape)]=old
        init=c.ravel()
        fg=jax.jit(jax.value_and_grad(lambda x:model.frames(x)))
        def obj(p):
            f,g=fg(j.array(p))
            return float(f),np.asarray(g)
        sol=minimize(obj,init,jac=True,method='L-BFGS-B',
                     options=dict(maxiter=it,maxcor=20,ftol=5e-14,gtol=2e-10,maxls=32))
        old=sol.x.reshape(model.shape)
        fine=MovingRotation(settings,ny*2-1,nq*2,17,nr,nf,nh)
        rec=summarize(fine,sol.x)
        rec.update(stage=z,iterations=int(sol.nit),fun_evals=int(sol.nfev),
                   termination=str(sol.message),settings=settings,training=[ny,nq,nt,nr,nf,nh],
                   verification=[2*ny-1,2*nq,17])
        print('SO3_RETURN',json.dumps(rec,allow_nan=False),flush=True)
        records.append(rec)
        coefs['stage'+str(z)]=sol.x
        np.savez('three_rotations.npz',**coefs)
        Path('three_rotations.json').write_text(json.dumps(records,allow_nan=False)+'\n')
        jax.clear_caches()

if __name__=='__main__':
    main()
