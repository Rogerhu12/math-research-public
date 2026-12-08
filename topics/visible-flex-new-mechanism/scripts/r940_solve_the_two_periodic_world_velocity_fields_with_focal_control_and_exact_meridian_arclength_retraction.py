"""Complete scalar velocity and compulsory quadratic normal term on the inflected tube."""
import json
import numpy as np
from scipy.linalg import eigh
from r940_solve_the_full_doubly_periodic_linear_gauss_codazzi_equations_and_both_spatial_holonomies_of_the_inflected_tube import fundamental, rho
from r940_normalize_the_actual_whole_torus_bending_operator_by_spatial_work_and_test_true_quadratic_corrections import Surface, derivs

class Physical:
    def __init__(self,nt,nx):
        b=fundamental(nt);self.t=b[0][:,None];self.x=2*np.pi*np.arange(nx)[None,:]/nx
        X,E,N=b[1][:,None],b[5][:,None],b[4][:,None]
        self.J=b[6][:,None]
        co=np.cos(self.x)[...,None];si=np.sin(self.x)[...,None]
        self.U=E*co+N*si; self.N=N*co-E*si
        self.S=Surface(X+rho*(si*E+(1-co)*N))
        d=self.S.dX
        self.ddX=derivs2(self.S.X)
        self.B=self.normalize(np.einsum('...akj,...j->...ak',self.ddX,self.N))
        self.unit=self.S.invc@d
        self.H=b[9][:,None]*np.cos(self.x)+b[10][:,None]*np.sin(self.x)
        self.Hx=-b[9][:,None]*np.sin(self.x)+b[10][:,None]*np.cos(self.x)
        self.alpha=b[7][:,None];self.D=b[8][:,None]+self.H

    def normalize(self,S):
        return self.S.invc@S@self.S.invc.swapaxes(-1,-2)

    def spatial(self,m,n,trig,channel):
        z=m*self.t+n*self.x
        v=np.cos(z) if trig==0 else np.sin(z)
        vz=-np.sin(z) if trig==0 else np.cos(z)
        if channel==0:return v[...,None]*self.U+(n*vz)[...,None]*self.N
        return v[...,None]*self.J

    def evaluate(self,coef,meta):
        p=np.zeros(self.S.X.shape[:2]);q=p.copy();px=p.copy()
        for a,(m,n,trig,ch) in zip(coef,meta):
            z=m*self.t+n*self.x
            if trig==0:v=np.cos(z);vp=-np.sin(z)
            else:v=np.sin(z);vp=np.cos(z)
            if ch==0:p+=a*v;px+=n*a*vp
            else:q+=a*v
        return p[...,None]*self.U+q[...,None]*self.J+px[...,None]*self.N

    def strain_and_shape(self,V):
        S,_=self.S.tensors(V);dV=derivs(V)
        dn=-np.einsum('...ij,...jk,...k->...i',self.unit.swapaxes(-1,-2),self.S.invc,
                      np.einsum('...kj,...j->...k',dV,self.N))
        b=self.normalize(np.einsum('...akj,...j->...ak',derivs2(V),self.N)
                         +np.einsum('...akj,...j->...ak',self.ddX,dn))
        L=b-(S@self.B+self.B@S)/2
        return S,(L+L.swapaxes(-1,-2))/2

    def formula_error(self):
        p=np.sin(3*self.x+2*self.t);q=np.cos(2*self.x-self.t)
        px=3*np.cos(3*self.x+2*self.t);qx=-2*np.sin(2*self.x-self.t)
        V=p[...,None]*self.U+q[...,None]*self.J+px[...,None]*self.N
        d=derivs(V);K=np.stack((self.U,np.broadcast_to(self.J,self.U.shape)),axis=-2)
        dd=np.stack((d[...,1,:]/rho,(d[...,0,:]-self.alpha[...,None]*d[...,1,:]/rho)/self.D[...,None]),axis=-2)
        G=dd@K.swapaxes(-1,-2);G=G+G.swapaxes(-1,-2)
        eu=(rho*2*np.cos(3*self.x+2*self.t)-self.alpha*px+self.D*qx-self.Hx*q)/(rho*self.D)
        ej=2*(rho*np.sin(2*self.x-self.t)-self.alpha*qx+self.Hx*p-self.H*px)/(rho*self.D)
        return float(max(abs(G[...,0,0]).max(),abs(G[...,0,1]-eu).max(),abs(G[...,1,1]-ej).max()))

def derivs2(V):
    g=derivs(V)
    return np.stack((derivs(g[...,0,:]),derivs(g[...,1,:])),axis=-3)

def basis(M,N):
    out=[]
    for ch in range(2):
        out.append((0,0,0,ch))
        for m in range(1,M+1):
            for trig in (0,1):out.append((m,0,trig,ch))
        for n in range(1,N+1):
            for m in range(-M,M+1):
                for trig in (0,1):out.append((m,n,trig,ch))
    return out

def arclength_retract(Y):
    nt,n,_=Y.shape;k=np.fft.fftfreq(n)*n;l=3*n;freq=np.fft.fftfreq(l)*l
    mesh=2*np.pi*np.arange(l)/l; grid=2*np.pi*np.arange(n)/n
    forward=np.exp(1j*np.outer(k,mesh))
    out=np.empty_like(Y);err=0.;worst_scale=0.
    for i,row in enumerate(Y):
        co=np.fft.fft(row,axis=0)/n
        der=(forward.T@((1j*k[:,None])*co)).real
        speed=np.linalg.norm(der,axis=1)
        if speed.min()<1e-7:raise ArithmeticError('vanishing tested transverse derivative')
        sp=np.fft.fft(speed)/l;mean=sp[0].real; prim=sp.copy()
        prim[1:]/=(1j*freq[1:]);prim[0]=0
        uv=grid.copy()
        for j in range(12):
            E=np.exp(1j*uv[:,None]*freq[None,:])
            defect=(E@prim-prim.sum()).real+mean*(uv-grid)
            if abs(defect).max()<2e-13:break
            uv-=np.clip(defect/np.maximum((E@sp).real,1e-9),-.3,.3)
        err=max(err,float(abs(defect).max()))
        X=(np.exp(1j*uv[:,None]*k[None,:])@co).real;cent=row.mean(axis=0)
        out[i]=cent+(rho/mean)*(X-cent)
        worst_scale=max(worst_scale,abs(rho/mean-1))
    return out,err,float(worst_scale)

def level(M,N,nt,nx,store):
    G=Physical(nt,nx);Q=Physical(320,96);meta=basis(M,N);nr=len(meta);sz=3*nt*nx
    D=np.empty((sz,nr));B=np.empty_like(D);U=np.empty_like(D)
    for col,args in enumerate(meta):
        V,fit=G.S.gauge(G.spatial(*args))
        S,L=G.strain_and_shape(V)
        D[:,col]=G.S.pack(S);B[:,col]=G.S.pack(L);U[:,col]=(V*G.S.weight[...,None]).ravel()
    gram=U.T@U;ev,evec=eigh(gram,driver='evd');active=ev>ev[-1]*1e-9
    W=evec[:,active]/np.sqrt(ev[active])
    s1=D.T@D;b1=B.T@B
    cand=[];saved=[]
    for eta in (0.,.03,.18,.65):
        A=W.T@(s1+eta**2*b1)@W
        _,vv=eigh((A+A.T)/2,subset_by_index=(0,0),driver='evr')
        cc=W@vv[:,0]
        V,g1=G.S.gauge(G.evaluate(cc,meta))
        Vh=Q.evaluate(cc,meta)-Q.S.rigid@g1
        S,L=Q.strain_and_shape(Vh)
        val=Q.S.price(Vh)
        val.update(shape_rms=float(np.linalg.norm(Q.S.pack(L))),shape_peak=float(abs(np.linalg.eigvalsh(L)).max()),eta=eta)
        # h_2 is fixed inhomogeneously at this stage, leaving two periodic unknowns.
        forced=np.sum(derivs(V)[...,1,:]**2,axis=-1)[...,None]*G.N/rho
        forcedh=np.sum(derivs(Vh)[...,1,:]**2,axis=-1)[...,None]*Q.N/rho
        F,curv=G.strain_and_shape(forced);quad=G.S.tensors(V)[1]
        target=-G.S.pack(2*quad+F)
        ew,ek=eigh(s1+1e-5*b1,driver='evd');keep=ew>ew[-1]*1e-10
        c2=ek[:,keep]@((ek[:,keep].T@(D.T@target-1e-5*B.T@G.S.pack(curv)))/ew[keep])
        raw2=G.evaluate(c2,meta)+forced
        H2,g2=G.S.gauge(raw2)
        Q2=Q.evaluate(c2,meta)+forcedh-Q.S.rigid@g2
        R,Q1=Q.S.tensors(Vh);S2,_=Q.S.tensors(Q2);L2=S2+2*Q1
        z=Q.S.dX[...,1,:];dv=derivs(Vh)[...,1,:];da=derivs(Q2)[...,1,:]
        val.update(second_before=float(np.linalg.norm(Q.S.pack(2*Q1))),second_after=float(np.linalg.norm(Q.S.pack(L2))),
                   forced_meridian=float(abs(2*(np.sum(z*da,axis=-1)+np.sum(dv*dv,axis=-1))).max()/rho**2),
                   acceleration_rms=float(np.linalg.norm(Q2*Q.S.weight[...,None])))
        finite=[]
        for a in (.03,.18,1.2):
            Y=Q.S.X+a*Vh+.5*a*a*Q2
            row=dict(amplitude=a,raw=Q.S.finite(Y,1.715573))
            if eta in (.18,.65) and a==.18:
                P,error,scale=arclength_retract(Y)
                row.update(arc_inverse_residual=error,rescale=scale,retracted=Q.S.finite(P,1.715573),
                           meridian_speed_error=float(abs(np.linalg.norm(derivs(P)[...,1,:],axis=-1)/rho-1).max()))
            finite.append(row)
        val['finite']=finite;cand.append(val)
        saved.append(cc);saved.append(c2)
        if eta==.18:
            store[f'{M}_{N}_true_velocity']=Vh;store[f'{M}_{N}_true_acceleration']=Q2
    store[f'{M}_{N}_meta']=np.asarray(meta);store[f'{M}_{N}_coefficients']=np.array(saved)
    return dict(M=M,N=N,rank=int(sum(active)),formula_held=Q.formula_error(),candidates=cand)

def main():
    store={};out=[]
    for args in ((4,3,56,28),(7,5,72,36),(10,6,80,40)):
        o=level(*args,store);out.append(o)
        print('PHYSICAL '+json.dumps(o,separators=(',',':')),flush=True)
    np.savez_compressed('full-periodic-velocity-and-inhomogeneous-normal-acceleration.npz',**store)
    with open('direct-full-meridian-work-with-focal-and-quadratic-prices.json','w') as f:json.dump(out,f)
if __name__=='__main__':main()
