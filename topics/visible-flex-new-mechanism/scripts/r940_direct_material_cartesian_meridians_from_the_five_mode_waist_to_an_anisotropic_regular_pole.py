
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from math import comb
from pathlib import Path
import hashlib,sys,json,time

def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def dot(X,Y):
    return np.sum(X*Y,axis=0)
def cross(X,Y):
    return np.cross(X,Y,axis=0)
def gram(Y):
    F,V,W=Y[:3]
    return np.stack([dot(V,V),dot(V,W),dot(W,W)])
def pencil(X,P):
    a,b,c=X
    p,q,r=P
    D=a*c-b*b
    e=p/a;f=(q-e*b)/np.sqrt(D)
    m=(r*a-2*q*b+p*c)/(2*D)
    gap=np.sqrt((m-e)**2+f*f+1.e-28)
    return e,np.sqrt(2.)*f,2*m-e,m+gap,m-gap


import resource
from scipy.linalg import null_space
from scipy.integrate import cumulative_trapezoid
def memory():return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)

# A nearly cylindrical polar patch, followed by a meridian return to
# the horizontal mirror. This only initializes the free physical fields.
def reference(cfg):
    a,b,H,X,Y,width,weight=cfg["arch"]
    L=cfg["length"];C=cfg["unit"]
    v=np.linspace(0.,1.,501)
    theta=np.linspace(0.,np.pi/2.,209)
    ca,sa=np.cos(theta),np.sin(theta)
    def tangent(t):
        z=t/b
        return np.minimum(np.pi/2,z)-.5*np.maximum(0.,width-np.abs(z-np.pi/2))**2/(2*width)
    t=np.linspace(0.,a+.05,4801)
    f=CubicSpline(t,cumulative_trapezoid(np.cos(tangent(t)),t,initial=0))
    z=CubicSpline(t,cumulative_trapezoid(np.sin(tangent(t)),t,initial=0))
    def start(s):
        x=s*ca
        return np.stack([f(x),s*sa,H-z(x)],axis=1)
    F=start(a)
    V=np.stack([ca*np.cos(tangent(a*ca)),sa,-ca*np.sin(tangent(a*ca))],axis=1)
    end=np.stack([X*ca,Y*sa,0.*sa],axis=1)
    W=np.zeros_like(V);W[:,2]=-1.
    n=L*C-a
    P=F+(weight+(.035-weight*.16)*sa**2)[:,None]*n*V
    Q=end-(.275+.128*sa**2)[:,None]*n*W
    grid=np.zeros((len(v),len(ca),6))
    grid[:,:,2]=theta
    for i,s in enumerate(L*C*(1.-v)):
        if s<=a:A=start(s)
        else:
            t=(s-a)/n
            A=F*(1.-t)**3+3.*t*(1.-t)**2*P+3.*t*t*(1.-t)*Q+t**3*end
        grid[i,:,3:]=A/C
    return v,grid

class Design:
    def __init__(self,cfg):
        self.cfg=cfg;self.L=cfg["length"]
        self.m=cfg["modes"]
        self.freq=np.array([2*j+1 for j in range(self.m+1)]+[-2*j-1 for j in range(self.m+1)]+[2*j for j in range(self.m+1)])
        self.nz=self.nh=2*(self.m+1)
        self.harm=len(self.freq)
        a=np.array(cfg["knots"])
        self.breaks=a
        knots=np.r_[np.zeros(5),a,np.ones(5)]
        p=len(knots)-6
        self.raw=B=BSpline(knots,np.eye(p),5)
        self.fields=[]
        self.gap=None
        self.affine=[]
        self.rel=np.zeros((p,self.harm))
        self.summaries=[]
        self.loc=[]
        for j,n in enumerate(self.freq):
            # The parity at the geodesic waist is imposed on the actual
            # Cartesian coordinates, not the shape operator.
            if cfg.get("glide",False):
                assert cfg["angular"]==0.
                sign=(-1)**int((n-1)//2) if j<self.nh else -(-1)**int(n//2)
            else:sign=1 if j<self.nh else -1
            left=np.stack([B(0.,k)[:3] for k in ([1] if sign==1 else [0,2])])
            left=null_space(left/np.linalg.norm(left,axis=1)[:,None])
            if j==0:
                orders=[0,2]
            elif j==self.nh:orders=[1]
            elif j==self.nh+1:orders=[0,1]
            else:orders=[0,1,2]
            right=np.stack([B(1.,k)[-3:] for k in orders])
            right=null_space(right/np.linalg.norm(right,axis=1)[:,None])
            for block,k0 in [(left,0),(np.eye(p-6),3),(right,p-3)]:
                for r in block.T:
                    z=np.zeros(p)
                    z[k0:k0+len(r)]=r
                    self.fields.append(z);self.loc.append(j)
        self.loc=np.array(self.loc)
        self.fields=np.stack(self.fields).T
        idx=np.argsort(np.argmax(abs(self.fields),axis=0))
        self.fields=self.fields[:,idx];self.loc=self.loc[idx]
        self.size=len(idx)
        self.T=np.eye(self.harm)[self.loc]
    def angles(self,u):
        # theta(u) is the fixed, monotone angular coordinate of the
        # rotational metric. u clusters the nodes near narrow turns.
        return u+.5*self.cfg["angular"]*np.sin(2*u)
    def fourier(self,u):
        n=self.freq[:,None]
        t=self.angles(u)
        dt=1+self.cfg["angular"]*np.cos(2*u)
        dd=-2*self.cfg["angular"]*np.sin(2*u)
        modes=n*u[None,:]
        first=n+np.zeros_like(u)
        second=np.zeros_like(first)
        for j in [0,self.nh+1]:
            modes[j]=n[j]*t
            first[j]=n[j]*dt
            second[j]=n[j]*dd
        def basis(r):
            wave=np.exp(1j*modes)
            if r==1:wave*=1j*first
            if r==2:wave*=1j*second-first*first
            a=np.zeros((3,self.harm,len(u)))
            a[0,:self.nh]=wave.real[:self.nh]
            a[1,:self.nh]=wave.imag[:self.nh]
            a[2,self.nh:]=wave.real[self.nh:]
            return a
        a,b,c=[basis(r) for r in range(3)]
        return [a,b/dt,(c-b*(dd/dt))/dt**2]
    def coeff(self,v,i=0):return (self.raw(v,i)@self.fields)/self.L**i
    def seed(self,raw):
        v,table=raw
        u=np.linspace(0.,np.pi/2,5*self.m+26)
        A=self.fourier(u)[0].transpose(0,2,1).reshape(-1,self.harm)
        P=np.linalg.pinv(A)
        U=[]
        for row in table:
            x=row[:,2].copy()
            x[0]=0.;x[-1]=np.pi/2
            y=row[:,3:].copy()
            c=np.array([-1.,1.,1.])
            d=np.array([1.,-1.,1.])
            interp=CubicSpline(np.r_[-x[1:][::-1],x,np.pi-x[:-1][::-1]],np.vstack([d*y[1:][::-1],y,c*y[:-1][::-1]]))
            U.append(P@interp(self.angles(u)).T.ravel())
        U=np.array(U)
        x=np.zeros(self.size)
        B=self.coeff(v)
        for j in range(self.harm):
            mask=self.loc==j
            x[mask]=np.linalg.lstsq(B[:,mask],U[:,j],rcond=2.e-12)[0]
        return x

def project_radial(Y):
    a,b,c=gram(Y)
    d=a.mean(axis=1)[:,None]
    f=c.mean(axis=1)[:,None]
    X=np.stack([a/d-1.,np.sqrt(2.)*b/np.sqrt(d*f),c/f-1.])
    return X,(d,f)
class Controller:
    def __init__(self,cfg,design,stage):
        self.cfg=cfg;self.st=stage
        D=self.D=design
        self.phi=np.linspace(0.,np.pi/2,stage['az']+1)
        self.theta=D.angles(self.phi)
        self.ang=D.fourier(self.phi)
        a=D.breaks
        n=self.nv=len(stage['off'])
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),stage['off'])).ravel()
        self.radial=(1.-v[:,None])
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        self.basis=[D.coeff(v,i)/self.radial**j for i,j in self.pairs]
        self.blocks=[]
        for r in range(len(a)-1):
            rr=slice(n*r,n*r+n)
            ids=np.flatnonzero(np.any(self.basis[0][rr]!=0.,axis=0))
            self.blocks.append((rr,ids))

        self.tolerance=stage["rms"]
    def body(self,x):
        return np.stack([np.einsum("vk,ckp->cvp",(b*x)@self.D.T,self.ang[j],optimize=True) for b,(_,j) in zip(self.basis,self.pairs)])
    def penalty(self,Y,detail=False):
        F,V,W,B,C,D=Y
        a,b,c=dot(V,V),dot(V,W),dot(W,W)
        det=a*c-b*b
        if not np.iscomplexobj(Y) and np.min(det)<.0003:raise ValueError("immersion")
        N=cross(W,V)/np.sqrt(det);R=self.cfg["R"]
        L=[-R*dot(N,S) for S in [B,C,D]]
        _,_,_,kh,kl=pencil((a,b,c),L)
        vert=V[2]/self.radial
        rad=np.sqrt(dot(F,F))
        cyl=(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2
        if detail:
            def worst(w):
                i,j=np.unravel_index(np.argmax(w),w.shape)
                return [float(w[i,j]),float(self.v[i]),float(self.theta[j])]
            return dict(focus=worst(np.maximum(kh,-kl)),height=worst(-vert),cylinder=worst(-cyl),radius=worst(rad),
                area=float(np.min(np.sqrt(det))),speeds=[float(np.sqrt(a.min())),float(np.sqrt(a.max()))])
        def pos(z):return np.where(z.real>0.,z,0.)
        g=self.st['cap'];w=self.st['weight']
        return np.stack([w*pos(kh-g),w*pos(-kl-g),.7*pos(.001-vert),.3*pos(.001-cyl),
            4.*pos(rad-self.cfg["outer"]),.12*pos(a-1.53),.12*pos(.53-a),.08*pos(.19-c)])
    def deriv(self,Y):
        r=self.penalty(Y)
        g=np.zeros((len(r),*Y.shape))
        Z=Y.astype(complex)
        for j,k in np.ndindex(6,3):
            Z[j,k]+=1.e-21j
            g[:,j,k]=self.penalty(Z).imag*1.e21
            Z[j,k]=Y[j,k]
        return r,g
    def evaluate(self,x,der=False,report=False):
        N=self
        Y=self.body(x)
        # Use opposite mirror axes of one polar latitude.
        X=Y[0,0,:,0];U=Y[0,1,:,-1];P=Y[0,2,:,0];Q=Y[0,2,:,-1]
        dist=np.hypot(X-U,P-Q)
        mask=(P*Q>0.)&(X*U>0.)
        idx=np.argmax(np.where(mask,dist,0.))
        gap=dist[idx]
        if gap<=1.e-10:raise ValueError('gap')
        hx=self.ang[0][0,self.D.loc,0]-self.ang[0][1,self.D.loc,-1]
        hz=self.ang[0][2,self.D.loc,0]-self.ang[0][2,self.D.loc,-1]
        self.Jgap=self.basis[0][idx]*((X[idx]-U[idx])*hx+(P[idx]-Q[idx])*hz)/gap
        z=self.st.get('wp',120.)
        h=np.array([min(0.,gap-self.st['gap'])*z])
        if der:
            D=(z*float(h[0]<0.)*self.Jgap)[None,:]
            r,grad=self.deriv(Y)
        else:r=self.penalty(Y)
        X,(p,q)=project_radial(Y)
        Q=X/self.tolerance
        radial=1.+self.st['rimfactor']*np.exp(-N.v[:,None]/.052)
        weights=np.sqrt(radial*(1.+np.sum(Q*Q,axis=0)))
        strain=(X*X*radial).sum()+.5*((X*X).sum(axis=0)**2*radial).sum()/self.tolerance**2
        barrier=(h@h)+(r*r).sum()
        loss=float(strain+barrier)
        if not np.isfinite(loss):raise ValueError('objective')
        if report:
            def peak(w):
                i,j=np.unravel_index(np.argmax(w),w.shape)
                return [float(w[i,j]),float(N.v[i]),float(N.phi[j])]
            u,v,w=X
            price=np.abs(u+w)*.5+np.sqrt(.25*(u-w)**2+.5*v**2)
            info=self.penalty(Y,True)
            info.update(peak=peak(price),rms=float(np.sqrt((price**2).mean())),
                waist=[float(Y[0,0,0,0]),float(P[0])],winner=[float(self.v[idx]),float(Y[0,0,idx,0]),float(U[idx]),float(P[idx]),float(Y[0,2,idx,-1])],weight=self.tolerance,score=loss,obstacle=float(barrier),opposite=float(gap),
                terms=[peak(abs(a)) for a in X],ratio=float(gap/(2*info["radius"][0])),station=peak(np.sqrt((Y[0,0,:,0]-Y[0,1,:,-1])**2+(Y[0,2,:,0]-Y[0,2,:,-1])**2)[:,None]))
            return info
        if not der:return loss
        H=D.T@D;g=D.T@h;reg=np.zeros_like(H)
        for rr,ids in self.blocks:
            J=np.empty((*Y[:,:,rr].shape,len(ids)))
            for i,(_,order) in enumerate(self.pairs):
                A=self.ang[order][:,self.D.loc[ids]].transpose(0,2,1)
                J[i]=self.basis[i][rr][:,ids][None,:,None,:]*A[:,None]
            # Differential of the diagonal radial mean at all angles.
            a,b=Y[1:3,:,rr]
            U,V=J[1:3]
            def pair(A,B):return np.einsum("crp,crpk->rpk",A,B)
            E=2.*pair(a,U)/p[rr,:,None]
            G=2.*pair(b,V)/q[rr,:,None]
            B12=np.sqrt(2.)*(pair(a,V)+pair(b,U))/np.sqrt(p[rr,:,None]*q[rr,:,None])
            P=E.mean(axis=1,keepdims=True);Q=G.mean(axis=1,keepdims=True)
            R=np.stack((E-(1.+X[0,rr,:,None])*P,
                B12-.5*X[1,rr,:,None]*(P+Q),G-(1.+X[2,rr,:,None])*Q))
            C=(R*weights[rr,:,None]).reshape(-1,len(ids))
            d=(X[:,rr]*weights[rr]).ravel()
            # The barrier derivative is local. Omit numerically zero rows.
            active=np.nonzero(r[:,rr]>1.e-12)
            ix,ii,jj=active
            if len(ix):
                gradients=grad[ix,:,:,ii+rr.start,jj].reshape(len(ix),-1)
                J0=J[:,:,ii,jj].transpose(2,0,1,3).reshape(len(ix),18,len(ids))
                W=np.einsum("ic,ick->ik",gradients,J0)
                C=np.vstack((C,W));d=np.r_[d,r[:,rr][active]]
            u=np.ix_(ids,ids)
            H[u]+=C.T@C
            g[ids]+=C.T@d
            Breg=J[:3].copy()
            Breg[0]*=.04
            T=Breg.reshape(-1,len(ids))
            reg[u]+=T.T@T
        return loss,H,g,reg

def direction(H,g,B,mu):
    L=H+mu*B
    d=np.sqrt(np.maximum(np.diag(L),1.e-18));L/=d;L/=d[:,None]
    for extra in [2.e-13,1.e-11,1.e-9,1.e-7]:
        L.flat[::len(g)+1]+=extra
        try:
            v=cho_solve(cho_factor(L,check_finite=False),-g/d,check_finite=False)/d
            if np.isfinite(v).all():return v
        except np.linalg.LinAlgError:pass
    raise ValueError("singular")
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    raw=Design(cfg)
    probe=Controller(cfg,raw,cfg['independent'])
    init=raw.seed(reference(cfg))
    x=init.copy()
    clock=time.monotonic()
    log("REVOLUTION_START",size=len(x),report=probe.evaluate(x,report=True))
    for level,st in enumerate(cfg["fitradial"]):
        if st.get("reset",False):x=init.copy()
        sim=Controller(cfg,raw,st)
        start=sim.evaluate(x,report=True)
        log("REVOLUTION_PASS",level=level,report=start)
        mu=st['mu']
        for i in range(st['steps']):
            value,H,g,B=sim.evaluate(x,True)
            if i==0:
                p=direction(H,g,B,max(.001,mu))
                w=min(1.e-4,.000001/(np.max(abs(p))+1.e-12))
                for test in range(40):
                    try:
                        chk=(sim.evaluate(x+w*p)-sim.evaluate(x-w*p))/(2.*w)
                        break
                    except ValueError:w*=.25
                else:chk=0.
                log("REVOLUTION_CHECK",diff=float(chk),analytic=float(2*g@p),step=float(w))
            gain=0.
            for trial in range(6):
                p=direction(H,g,B,mu)
                pred=-2.*g@p-p@H@p
                if pred<=0.:mu*=16.;continue
                for alpha in (1.,.61,.31,.16,.072,.032,.014):
                    try:loss=sim.evaluate(x+alpha*p)
                    except (ValueError,FloatingPointError):continue
                    if loss<value:
                        gain=(value-loss)/value
                        actual=(value-loss)/(-2*alpha*g@p-alpha**2*p@H@p)
                        x+=alpha*p
                        if alpha==1. and actual>.53:mu=max(st['floor'],mu*.42)
                        elif alpha<=.31 or actual<.1:mu*=3.
                        break
                if gain>0.:break
                mu*=11.
            del H,B,g
            if (i+1)%5==0 or i<3 or gain<1.e-10:
                log("REVOLUTION_ITER",level=level,k=i,rho=float(mu),gain=float(gain),
                    report=sim.evaluate(x,report=True),seconds=time.monotonic()-clock,memory=memory())
            if mu>1.e5 or gain<1.e-10 or time.monotonic()-clock>15800:break
        dest=out/f"radial-{level}.npz"
        np.savez_compressed(dest,x=x)
        log("REVOLUTION_END",level=level,report=probe.evaluate(x,report=True),sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-clock)
        if time.monotonic()-clock>15800:break
if __name__=="__main__":main()
