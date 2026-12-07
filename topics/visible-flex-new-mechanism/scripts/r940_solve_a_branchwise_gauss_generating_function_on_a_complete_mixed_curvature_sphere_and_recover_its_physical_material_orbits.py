"""Whole-sphere canonical Gauss map and real Cartesian reconstruction.

Meridian arclength is s, material azimuth is u, and v is a Gauss longitude.
No initial or final free-cap site enters this experiment.
"""
import json
import os
from functools import lru_cache
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull, cKDTree
from scipy.spatial.distance import pdist

OUT = Path(os.environ.get("RESULTS_DIR", "gauss-sphere-results"))
OUT.mkdir(parents=True, exist_ok=True)
HALF = np.pi / 2
LN, LW = leggauss(16)


def profile(s, length):
    x = np.maximum(0., (s - HALF) / length)
    belt = s > HALF
    angle = np.where(belt, HALF + length / np.pi * np.sin(np.pi*x), s)
    angs = np.where(belt, np.cos(np.pi*x), 1.)
    p = np.cos(angle)
    d = np.sin(angle)
    P = np.sin(np.minimum(s, HALF))
    v = x[belt, None] * ((LN+1)/2)
    P[belt] = 1 + length * x[belt] * (np.cos(HALF+length/np.pi*np.sin(np.pi*v)) @ LW) / 2
    return P, p, -d*angs, d


class Model:
    def __init__(self, nc, nb, nm, ns, nu):
        self.nc, self.nb, self.nm = nc, nb, nm
        self.ns, self.nu = ns, nu
        self.t = (np.arange(ns)+.5) / ns
        self.v = 2*np.pi*np.arange(nu) / nu
        self.n = 3*np.arange(1, nm+1)
        self.sn = np.sin(self.v[:, None]*self.n)
        self.cs = np.cos(self.v[:, None]*self.n)
        self.nbvar = nc + nb + 1
        self.size = nm*self.nbvar

    @lru_cache(maxsize=8)
    def layout(self, L):
        knots = np.r_[np.zeros(3), np.linspace(0, HALF, self.nc+1),
                      HALF+np.linspace(0, L, self.nb+1)[1:], np.full(3, HALF+L)]
        count = len(knots)-4
        spline = BSpline(knots, np.eye(count)[:,1:], 3, axis=0)
        return knots, spline

    def matrices(self, s, L):
        knots, spline = self.layout(L)
        bounds = np.unique(knots)
        def integrate(a, b):
            y = (a[:,None]+b[:,None])/2 + (b-a)[:,None]*LN/2
            pp = profile(y.ravel(), L)[2].reshape(y.shape)
            return np.einsum('ijd,ij,j,i->id', spline(y), pp, LW, (b-a)/2)
        full = integrate(bounds[:-1], bounds[1:])
        prefix = np.vstack([np.zeros(full.shape[1]), np.cumsum(full,axis=0)])
        ix = np.clip(np.searchsorted(bounds,s,side='right')-1, 0, len(bounds)-2)
        h = prefix[ix] + integrate(bounds[ix],s)
        T = np.vstack([np.eye(full.shape[1]-1), -prefix[-1,:-1]/prefix[-1,-1]])
        return spline(s)@T, spline(s,nu=1)@T, h@T

    @lru_cache(maxsize=8)
    def working(self,L):
        s = (HALF+L)*self.t
        return (self.matrices(s,L),profile(s,L),
                self.matrices(np.array([HALF]),L)[0][0])

    def equations(self, c, L, amp, jac=False):
        (B,Bs,H),(P,p,ps,d),eq = self.working(float(L))
        P,p,ps,d = [x[:,None] for x in (P,p,ps,d)]
        coef = c.reshape(self.nm,-1).T
        b0,bs0,h0 = B@coef, Bs@coef, H@coef
        S,C,n=self.sn,self.cs,self.n
        b,bs,h = b0@S.T, bs0@S.T, h0@S.T
        bv,hv,hvv = b0@(C*n).T, h0@(C*n).T, -h0@(S*n**2).T
        a,j,g = 1+bv,p+hv,p*b-h
        rr = d*d-2*p*hv-hv*hv
        A = P*ps*a*a-rr-P*bs*hvv
        D = hvv-P*bs*rr
        sg,cg=np.sin(g),np.cos(g)
        weight=1/(P*d*d*np.sqrt(self.ns*self.nu))
        val=(A*sg+D*cg)*weight
        # Angle and Gauss-latitude charts must remain regular.
        guard=4/np.sqrt(self.ns*self.nu)
        inv=np.minimum(a-.15,0.)*guard
        hemi=np.minimum(rr/(d*d)-.12,0.)*guard
        norm=5*(eq@coef[:,0]-amp)
        res=np.r_[val.ravel(),inv.ravel(),hemi.ravel(),norm]
        if not jac:
            return res
        cgload=(A*cg-D*sg)*weight
        loads=[p*cgload, 2*P*ps*a*sg*weight,
               -P*(hvv*sg+rr*cg)*weight, -cgload,
               2*j*(sg+P*bs*cg)*weight,(cg-P*bs*sg)*weight]
        def outer(x, angle, mat):
            return (x[:,:,None,None]*angle[None,:,:,None]*mat[:,None,None,:]).reshape(self.ns*self.nu,-1)
        J=outer(loads[0],S,B)+outer(loads[1],C*n,B)+outer(loads[2],S,Bs)
        J+=outer(loads[3],S,H)+outer(loads[4],C*n,H)+outer(loads[5],-S*n**2,H)
        invj=outer((a<.15)*guard,C*n,B)
        hemij=outer((rr/(d*d)<.12)*(-2*j/(d*d))*guard,C*n,H)
        last=np.zeros(self.size)
        last[:self.nbvar]=5*eq
        return np.vstack([J,invj,hemij,last])

    def fields(self, c, L, s, u):
        B,Bs,H=self.matrices(s,L)
        bc,bsc,hc=[m@c.reshape(self.nm,-1).T for m in (B,Bs,H)]
        P,p,ps,d=[x[:,None] for x in profile(s,L)]
        # Newton on the circle is bracketed in the lifted interval [-pi,3pi].
        ugrid=np.broadcast_to(u[None,:],(len(s),len(u)))
        lo=ugrid-np.pi; hi=ugrid+np.pi; v=ugrid.copy()
        for step in range(28):
            cv,sv=np.cos(v[:,:,None]*self.n),np.sin(v[:,:,None]*self.n)
            fun=v+np.einsum('sk,suk->su',bc,sv)-ugrid
            a=1+np.einsum('sk,suk->su',bc,cv*self.n)
            if np.max(np.abs(fun))<3e-14: break
            new=v-fun/a
            lo=np.where(fun<0,v,lo);hi=np.where(fun>0,v,hi)
            v=np.where(np.abs(fun)<3e-14,v,np.where((new>lo)&(new<hi),new,(lo+hi)/2))
        cv,sv=np.cos(v[:,:,None]*self.n),np.sin(v[:,:,None]*self.n)
        def dot(co,ang):
            return np.einsum('sk,suk->su',co,ang)
        b=dot(bc,sv); bs=dot(bsc,sv); bv=dot(bc,cv*self.n)
        h=dot(hc,sv); hv=dot(hc,cv*self.n); hvv=dot(hc,-sv*self.n**2)
        a=1+bv; j=p+hv; rr=d*d-2*p*hv-hv*hv
        if np.max(np.abs(v+b-ugrid))>2e-12:
            raise ValueError('complete material inverse failed its angular residual')
        if rr[1:].min()<=0 or a.min()<=0:
            raise ValueError('Gauss coordinate lost regularity')
        r=np.sqrt(np.maximum(0,rr)); cg,sg=np.cos(p*b-h),np.sin(p*b-h)
        co,si=np.cos(v),np.sin(v)
        N=np.stack([r*co,r*si,j],axis=-1)
        ea=np.stack([j*co,j*si,-r],axis=-1)
        ev=np.stack([-si,co,np.zeros_like(co)],axis=-1)
        E1=cg[:,:,None]*ea+sg[:,:,None]*ev; E2=np.cross(N,E1)
        vs=-bs/a; js=ps*a+hvv*vs
        avoid=np.where(r>1e-14,r,1)
        E1s=(js*cg/avoid-r*vs*sg)[:,:,None]*N
        E1u=p[:,:,None]*E2+(hvv*cg/(a*avoid)-r*sg/a)[:,:,None]*N
        D=(P*ps*a*a*sg + hvv*cg-rr*sg-P*bs*(hvv*sg+rr*cg))/(a*avoid)
        return E1,E1s,E1u,D,N,a,rr


def periodic_derivative(x,order):
    nu=x.shape[1]; k=np.fft.rfftfreq(nu)*nu
    return np.fft.irfft(np.fft.rfft(x,axis=1)*(1j*k[None,:,None])**order,n=nu,axis=1)


def physical(model,c,L,tag,amp,ns,nu):
    S=HALF+L; s=np.r_[np.linspace(0,HALF,ns+1),HALF+np.linspace(0,L,ns+1)[1:]]
    u=2*np.pi*np.arange(nu)/nu
    E,Es,Eu,D,N,a,r2=model.fields(c,L,s,u)
    X=cumulative_simpson(E,x=s,axis=0,initial=0.)
    Xu=np.array(cumulative_simpson(Eu,x=s,axis=0,initial=0.))
    e=X[-1,:,2]-np.mean(X[-1,:,2]); zmid=float(np.mean(X[-1,:,2]))
    eu=periodic_derivative(e[None,:,None],1)[0,:,0]
    t=np.clip((s/S-.32)/.50,0.,1.)
    K=t**3*(10-15*t+6*t*t); Ks=30*t*t*(1-t)**2/(.50*S); Kss=60*t*(1-t)*(1-2*t)/(.50*S)**2
    X[:,:,2]-=K[:,None]*e[None,:]+zmid
    Xu[:,:,2]-=K[:,None]*eu[None,:]
    Xs=E.copy();Xs[:,:,2]-=Ks[:,None]*e[None,:]
    Xss=Es.copy();Xss[:,:,2]-=Kss[:,None]*e[None,:]
    Xsu=Eu.copy();Xsu[:,:,2]-=Ks[:,None]*eu[None,:]
    Xuu=periodic_derivative(Xu,1)
    P=profile(s,L)[0]
    P2=P[:,None]; R=np.where(P2>1e-14,P2,1.)
    V=Xu/R[:,:,None]; cross=np.cross(Xs,V); area=np.linalg.norm(cross,axis=-1)
    n=cross/np.maximum(area[:,:,None],1e-20)
    dot=lambda x,y:np.einsum('sui,sui->su',x,y)
    g00=dot(Xs,Xs);g01=dot(Xs,V);g11=dot(V,V)
    delta=(g00-g11)**2+4*g01*g01
    gram=(np.abs(g00+g11-2)+np.sqrt(delta))/2
    b00=dot(Xss,n);b01=dot(Xsu,n)/R;b11=dot(Xuu,n)/(R*R)
    det=np.maximum(g00*g11-g01*g01,1e-25)
    tr=(b00*g11+b11*g00-2*b01*g01)/det; dg=(b00*b11-b01*b01)/det
    kap=(np.abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*dg)))/2
    ii=slice(1,None)
    pick=X[::max(1,len(s)//65),::max(1,nu//96)]
    whole=np.concatenate([pick.reshape(-1,3), (pick*np.array([1,1,-1])).reshape(-1,3)])
    hull=ConvexHull(whole)
    diameter=pdist(whole[hull.vertices]).max()
    # Three-wave initial shape: a sixth-turn maximally exchanges lobes.
    final=np.roll(X,nu//6,axis=1)
    q0=X[::4,::4].reshape(-1,3)
    q1=final[::4,::4].reshape(-1,3)
    q0=np.vstack([q0,q0*[1,1,-1]]);q1=np.vstack([q1,q1*[1,1,-1]])
    q0-=q0.mean(axis=0);q1-=q1.mean(axis=0)
    rms=np.sqrt(max(0.,(np.sum(q0*q0)+np.sum(q1*q1)-2*np.linalg.svd(q0.T@q1,compute_uv=False).sum())/len(q0)))
    support=dot(X,n)
    posSphere=(np.abs(X[-1,:,2]).max(),np.linalg.norm(X[0]-X[0,0],axis=1).max())
    Xsave=np.stack([X,Xs,Xu,Xss,Xsu,Xuu],axis=2)
    np.savez_compressed(OUT/(tag+'.npz'),s=s,u=u,L=L,amplitude=amp,coeff=c,upper_six=Xsave,actual_normal=n,
                        actual_gram=np.stack([g00,g01,g11],axis=-1),actual_max_curvature=kap,
                        canonical_normal=N,normalized_torsion=D,reflection=np.diag([1.,1.,-1.]))
    return dict(case=tag,L=float(L),amplitude=float(amp),area_factor_min=float(area[ii].min()),
                maximum_metric=float(gram[ii].max()),rms_metric=float(np.sqrt(np.mean(gram[ii]**2))),
                curvature_max=float(kap[ii].max()),min_support=float(support[ii].min()),diameter_lower=float(diameter),
                marked_RMS_lower=float(rms),torsion_max=float(np.abs(D[ii]).max()),
                raw_mid_z_mismatch=float(np.abs(e).max()),actual_mid_and_pole=list(map(float,posSphere)))


def search(model, previous, amp, max_eval):
    nm=model.nm
    if previous is None:
        L=.610874488332284
        eq=model.working(L)[2]
        c=np.zeros((nm,model.nbvar)); c[0]=amp*eq/(eq@eq)
    else:
        old, oc, L, oldamp=previous
        sample=np.linspace(.002,.998,150)*(HALF+L)
        bnew=model.matrices(sample,L)[0]
        bold=old.matrices(sample,L)[0]@oc.reshape(old.nm,-1).T
        c=np.zeros((nm,model.nbvar))
        for i in range(min(old.nm,nm)):
            c[i]=np.linalg.lstsq(bnew,bold[:,i],rcond=None)[0]*(amp/oldamp)**(i+1)
    def fun(x): return model.equations(x[:-1],x[-1],amp)
    def jac(x):
        L=x[-1];dx=2e-6
        j=model.equations(x[:-1],L,amp,True)
        dl=(model.equations(x[:-1],L+dx,amp)-model.equations(x[:-1],L-dx,amp))/(2*dx)
        return np.column_stack([j,dl])
    x=np.r_[c.ravel(),L]
    sol=least_squares(fun,x,jac=jac,bounds=(np.r_[np.full(model.size,-np.inf),.42],np.r_[np.full(model.size,np.inf),.90]),
                      max_nfev=max_eval,ftol=1e-12,xtol=1e-12,gtol=3e-12,x_scale='jac')
    rng=np.random.default_rng(143)
    direction=rng.normal(size=len(x));direction/=np.linalg.norm(direction)
    x=sol.x;h=2e-7
    err=np.linalg.norm((fun(x+h*direction)-fun(x-h*direction))/(2*h)-jac(x)@direction)
    return (model,x[:-1],float(x[-1]),amp), dict(cost=float(sol.cost),nfev=sol.nfev,derivative_error=float(err))


def main():
    previous=None; report=[]
    for nc,nb,nm,amp,name in [(8,6,3,.04,'atlas040-coarse'),(14,10,5,.04,'atlas040-fine'),
                              (14,10,5,.14,'atlas140-fine'),(18,14,7,.14,'atlas140-refined'),
                              (18,14,7,.28,'atlas280-refined'),(18,14,7,.42,'atlas420-refined')]:
        model=Model(nc,nb,nm,3*(nc+nb),4*3*nm+6)
        previous,info=search(model,previous,amp,35)
        model,c,L,amp=previous
        row=physical(model,c,L,name,amp,128,192)
        row.update(info);report.append(row)
        print(json.dumps(row),flush=True)
        (OUT/'summary.json').write_text(json.dumps(report,indent=2))
    print('GAUSS_ATLAS_COMPLETE',len(report),flush=True)


if __name__=='__main__':
    main()
