"""Solve a physical sphere on both sides of a helical flat strip, mapped by a roto-reflection."""
from pathlib import Path
import json,sys,hashlib,time
import numpy as np
from scipy.interpolate import BSpline
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from r940_build_the_exactly_closed_smooth_alternating_space_helix_and_sample_the_actual_two_sided_flat_strip import Arc,norm,proj,test,exposure

def log(tag,**kv):
    print(tag,json.dumps(kv,allow_nan=False),flush=True)
def hits(r,g):
    return np.unique(np.r_[r[1:-1],(r[:-1,None]+np.diff(r)[:,None]*np.array(g)).ravel()])
def piece(z,q,order=0):
    z=np.asarray(z)
    direct=[np.array([1.,0.,0.,-10.,15.,-6.]),
        np.array([0.,1.,0.,-6.,8.,-3.]),
        np.array([0.,0.,.5,-1.5,1.5,-.5])][q]
    reflected=[np.array([0.,0.,0.,10.,-15.,6.]),
        np.array([0.,0.,0.,4.,-7.,3.]),
        np.array([0.,0.,0.,.5,-1.,.5])][q]
    left=np.polynomial.polynomial.polyval(z,np.polynomial.polynomial.polyder(direct,order))
    right=(-1.)**order*np.polynomial.polynomial.polyval(1-z,np.polynomial.polynomial.polyder(reflected,order))
    return np.where(z<=.5,left,right)


class Rim:
    def __init__(self,cfg,w,eps):
        self.a=arc=Arc(w,eps);self.cfg=cfg
        n=cfg['nodes'];self.n=n;self.w=w;self.eps=eps
        x=np.arange(n)*8./n-1.
        X,T,N,V,c,p=arc.strip(x,cfg["edge"])
        self.k=(np.fft.rfftfreq(n)*n*np.pi/4)[:,None]
        self.f=f=np.fft.rfft(np.stack([X,V,(-c*p*p)[:,None]*N]),axis=1)
        self.s=(cfg['filter']*self.k)**2
        self.f[2]+=self.s*f[0]
        self.count=test(arc,cfg)
        exact=np.stack([T,(-c)[:,None]*N,(-p*c)[:,None]*N])
        fft=np.fft.irfft(np.stack([1j*self.k*f[0],-self.k**2*f[0],1j*self.k*f[1]]),n,axis=1)
        off=np.unique(np.r_[0:n//4:4,0:n//48,n//4-np.arange(n//48)])
        tail=np.max(abs(self.tail(off)),axis=(2,3))
        log("WAIST_SEAM",**self.count,physical_tail=tail.tolist(),spectral=np.max(abs(fft-exact),axis=(1,2)).tolist())
    def physical(self,ix):
        # Exact x-derivatives of strip data of orders 0,1,2. No differentiated
        # interpolation here, even in the tiny transition through a mirror.
        b=self.cfg['edge'];x=ix*8./self.n-1.
        s=x.copy()
        for step in range(9):
            p,dp=self.a.whole(s)[-2:]
            s-=(s-b*p-x)/(1-b*dp)
        G,T,N,V,p,dp=self.a.whole(s)
        X=G+b*(V-p[:,None]*T)
        a=(s+1)%2-1
        k=np.rint((s-a)*.5).astype(int)%4
        w=(1-abs(a))/self.eps
        u=np.clip(w,0.,1.)
        z=u*(1-u);h=1.-2.*u
        fac=self.a.lam*(1.-2.*(k%2))
        dd=-fac*2520*z**3*h/self.eps**2
        ddd=fac*np.sign(a)*2520*(3*z*z*h*h-2*z**3)/self.eps**3
        J=1.-b*dp
        l=self.a.c/J
        lx=self.a.c*b*dd/J**3
        lxx=self.a.c*b*(ddd/J**4+3*b*dd**2/J**5)
        px=dp/J;pxx=dd/J**3
        def mul(q,V):return q[:,None]*V
        Nx=mul(l,T+mul(p,V))
        Nxx=mul(lx,T+mul(p,V))+mul(l,-mul(l*(1+p*p),N)+mul(px,V))
        u=l*p;ux=lx*p+l*px
        v=l*p*p;vx=lx*p*p+2*l*p*px
        vxx=lxx*p*p+4*lx*p*px+2*l*(px*px+p*pxx)
        A=-mul(v,N)
        Ax=-mul(vx,N)-mul(v,Nx)
        Axx=-mul(vxx,N)-2*mul(vx,Nx)-mul(v,Nxx)
        return np.stack([[X,V,A],[T,-mul(u,N),Ax],[-mul(l,N),-mul(ux,N)-mul(u,Nx),Axx]])
    def tail(self,ix):
        f=self.f.copy();f[2]-=self.s*f[0]
        k=self.k
        z=self.physical(ix)
        for i in range(3):
            z[i]-=np.fft.irfft(f*(1j*k)**i,self.n,axis=1)[:,ix,:]
        return z
    def basis(self,y,ix):
        res=self.tail(ix)
        cutoff=self.cfg["literal"]
        L=self.cfg["scale"]
        k=self.k
        d=y[:,None,None]
        Z=(L**2*self.s)[None,:,:]
        pos=np.exp(-.5*Z*d*d)
        ein=[pos,-Z*d*pos,Z*(Z*d*d-1)*pos]
        n=len(y)*len(ix)
        Q=np.zeros((6,n,3));P=np.zeros((6,n,3,3))
        x=ix*8./self.n
        theta=x*np.pi/4
        for j in range(3):
            L0=piece(y,0,j)
            L1=piece(y,1,j)*L
            L2=piece(y,2,j)*L**2
            vals=L0[:,None,None]*self.f[0]+L1[:,None,None]*self.f[1]+L2[:,None,None]*self.f[2]
            if j==0:buf=vals;fft=vals*ein[0]
            elif j==1:buf1=vals;fft=vals*ein[0]+buf*ein[1]
            else:fft=vals*ein[0]+2*buf1*ein[1]+buf*ein[2]
            r0=(-1)**j*piece(1-y,0,j)
            r1=(-1)**j*piece(1-y,1,j)*L
            r2=-(-1)**j*piece(1-y,2,j)*L*L
            for i in range(3-j):
                z={(0,0):0,(1,0):1,(0,1):2,(2,0):3,(1,1):4,(0,2):5}[i,j]
                Q[z]=np.fft.irfft(fft*(1j*k)**i,self.n,axis=1)[:,ix,:].reshape(n,3)
                chi=piece(np.minimum(y/cutoff,1.),0,j)/cutoff**j
                correction=chi[:,None,None]*res[i,0]+(chi*L*y)[:,None,None]*res[i,1]+(.5*chi*(L*y)**2)[:,None,None]*res[i,2]
                if j>0:
                    f0=piece(np.minimum(y/cutoff,1.),0,j-1)/cutoff**(j-1)
                    correction+=(j*L*f0)[:,None,None]*res[i,1]+(j*L*L*y*f0)[:,None,None]*res[i,2]
                    if j==2:
                        correction+=(L*L*piece(np.minimum(y/cutoff,1.),0))[:,None,None]*res[i,2]
                Q[z]+=correction.reshape(n,3)
                W=np.pi/4
                Q[z,:,0]+=np.outer(r1,W**i*np.cos(theta+i*np.pi/2)).ravel()
                Q[z,:,1]+=np.outer(r1,W**i*np.sin(theta+i*np.pi/2)).ravel()
                if i==0:P[z,:,2,0]=r0.repeat(len(ix))
                cs=(2*W)**i*np.cos(2*theta+i*np.pi/2)
                P[z,:,2,1]=.5*np.outer(r2,(i==0)+cs).ravel()
                P[z,:,2,2]=.5*np.outer(r2,(i==0)-cs).ravel()
        return Q,P

def angular(x,num,component):
    cols=[]
    p=BSpline.basis_element(np.arange(-3.,4.),extrapolate=False)
    A=(1.,-1.,1.)[component];B=(-1.,1.,1.)[component]
    first=1 if A<0 else 0
    last=num-1 if B<0 else num
    for der in range(3):
        b=np.zeros((len(x),last-first+1))
        for j in range(-2,num+3):
            q=j if 0<=j<=num else -j if j<0 else 2*num-j
            if not first<=q<=last:continue
            f=A if j<0 else B if j>num else 1.
            b[:,q-first]+=f*(num/2)**der*np.nan_to_num(p(x*num/2-j,der))
        cols.append(sp.csr_matrix(b))
    return cols

def weighted(a,x):
    return a.multiply(np.asarray(x)[:,None]).tocsr()

class Grid:
    def __init__(self,rim,cfg,y,ix,jac):
        self.cfg=cfg;self.rim=rim;L=cfg['scale']
        self.ix=ix;self.y=y;self.n=n=len(y)*len(ix)
        self.Q,self.P=rim.basis(y,ix)
        r=np.array(cfg['knots'])
        S=BSpline(np.r_[[0.]*5,r,[1.]*5],np.eye(len(r)+4)[:,3:-3],5)
        self.B=B=S(y)
        self.k=k=B.shape[1]
        self.nu=3+2*k
        self.J0=piece(y,0)+L*np.pi/4*piece(1.-y,1)
        self.D0=np.full(len(y),L)
        self.ops=[];self.sizes=[];self.jac=jac
        self.BB=sp.csr_matrix(B.repeat(len(ix),axis=0))
        for d in range(3):
            h=angular(ix*8./rim.n,cfg['na'],d)
            m=[sp.kron(sp.csr_matrix(S(y,j)),h[i],format='csr') for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
            self.ops.append(m)
            self.sizes.append(m[0].shape[1])
        self.total=self.nu+sum(self.sizes)
    def jets(self,x):
        Y=self.Q+np.einsum('kgip,p->kgi',self.P,x[:3])
        J=self.J0+self.B@x[3:3+self.k]
        D=self.D0+self.B@x[3+self.k:self.nu]
        ptr=self.nu
        for j,l in enumerate(self.sizes):
            c=x[ptr:ptr+l];ptr+=l
            for i,m in enumerate(self.ops[j]):Y[i,:,j]+=m@c
        return Y,J.repeat(len(self.ix)),D.repeat(len(self.ix))
    def assemble(self,coeff,dJ,dD):
        cg=np.zeros((self.n,3))
        for i,q in coeff.items():
            cg+=np.einsum('ni,nip->np',q,self.P[i])
        out=[sp.csr_matrix(cg)]
        for q in [dJ,dD]:out.append(weighted(self.BB,q) if q is not None else sp.csr_matrix(self.BB.shape))
        for d in range(3):
            L=self.ops[d]
            out.append(sum(weighted(L[i],q[:,d]) for i,q in coeff.items()) if coeff else sp.csr_matrix(L[0].shape))
        return sp.hstack(out,format="csr")
    def evaluate(self,x,jac=False,info=False,points=False):
        cfg=self.cfg;L=cfg["scale"];n=self.n;R=cfg["R"]
        if not .45<x[0]<1.68:raise ValueError("height")
        Y,J,D=self.jets(x)
        if J.min()<=0 or D.min()<=0:raise ValueError("polar chart")
        X,Xx,Xy,H11,H12,H22=Y
        E=Xx/J[:,None];F=Xy/D[:,None]
        ca=proj(E,E);cb=proj(E,F);cc=proj(F,F);NN=np.cross(E,F)
        det=norm(NN)
        if det.min()<1.e-5:raise ValueError("degenerate")
        N=NN/det[:,None]
        if points:return X,N
        rad=norm(X)
        W=np.asarray(cfg.get("star_weights",[1.,1.,1.]))
        shift=R if "star_weights" in cfg else 0.
        flow=proj(W*(X-shift*N),N)
        # E/e and (e F - b E/e)/det are orthonormal.
        ee=np.sqrt(ca)
        lx=1./(J*ee);mx=-cb/(J*ee*det);my=ee/(D*det)
        k11=-R*proj(N,H11);k12=-R*proj(N,H12);k22=-R*proj(N,H22)
        u=k11*lx**2;v=lx*(k11*mx+k12*my);w=mx*mx*k11+2*mx*my*k12+my*my*k22
        lmax=.5*(u+w+np.hypot(u-w,2*v))
        lmin=u+w-lmax
        gr=.5*(abs(ca+cc-2)+np.hypot(ca-cc,2*cb))
        focus=np.maximum(abs(lmax),abs(lmin))
        if info:
            def hit(q):
                at=q.argmax();i,j=divmod(at,len(self.ix))
                return [float(q[at]),float(self.y[i]),float(8*self.ix[j]/self.rim.n),X[at].tolist()]
            return dict(spec=hit(gr),focal=hit(focus),radius=hit(rad),area=float(det.min()),
                 rms=float(np.mean(gr*gr)**.5),flow=float(flow.min()),n=n,pole=x[:3].tolist(),
                 pole_focal=float(R*np.max(abs(x[1:3]))),Jmin=float(J.min()),Dmin=float(D.min()),
                 high_D=float(D.max()),Jmax=float(J.max()),low_focus=float(lmin.min()),
                 vertical=float(N[:,2].min()))
        f=[];M=[]
        def push(val,coeff,dJ=None,dD=None,fac=None):
            f.append(val)
            if jac:
                A=self.assemble(coeff,dJ,dD)
                if fac is not None:A=weighted(A,fac)
                M.append(A)
        def soft(t,weight,s=.01):
            return weight*s*np.logaddexp(t/s,0.),weight*np.exp(-np.logaddexp(-t/s,0.))
        # Gram tensor in the diagonal material frame
        t=cfg['metric'];rt=np.sqrt(2.)
        push(t*(ca-1),{1:(2*E/J[:,None])},-2*ca/J,None,np.full(n,t))
        push(t*rt*cb,{1:F/J[:,None],2:E/D[:,None]},-cb/J,-cb/D,np.full(n,t*rt))
        push(t*(cc-1),{2:(2*F/D[:,None])},None,-2*cc/D,np.full(n,t))
        if cfg['excess']>0:
            q=.5*np.arctan2(2*cb,ca-cc)
            for sign in (1,-1):
                a,b=np.cos(q),np.sin(q)
                if sign<0:a,b=-b,a
                W=E*a[:,None]+F*b[:,None]
                dist=sign*(proj(W,W)-1)
                cost,scale=soft(dist-cfg['limit'],cfg['excess'],.02)
                push(cost,{1:2*(a/J)[:,None]*W,2:2*(b/D)[:,None]*W},
                        -2*proj(E,W)*a/J,-2*proj(F,W)*b/D,sign*scale)
        # Curvature differential from the physical generalized eigenproblem.
        dx=(lx*lx+mx*mx)[:,None]*Xx+(mx*my)[:,None]*Xy
        dy=(mx*my)[:,None]*Xx+(my*my)[:,None]*Xy
        q=.5*np.arctan2(2*v,u-w)
        for sign,ell in [(1,lmax),(-1,lmin)]:
            a,b=np.cos(q),np.sin(q)
            if sign<0:a,b=-b,a
            val,fac=soft(sign*ell-cfg['focus'],cfg['bend'],.012)
            if not jac:f.append(val);continue
            t1=lx*a+mx*b;t2=my*b
            T=Xx*t1[:,None]+Xy*t2[:,None]
            H=H11*(t1*t1)[:,None]+H12*(2*t1*t2)[:,None]+H22*(t2*t2)[:,None]
            coeff={1:(R*proj(H,dx))[:,None]*N-2*(ell*t1)[:,None]*T,
                   2:(R*proj(H,dy))[:,None]*N-2*(ell*t2)[:,None]*T,
                   3:-R*(t1*t1)[:,None]*N,4:-2*R*(t1*t2)[:,None]*N,5:-R*(t2*t2)[:,None]*N}
            push(val,coeff,fac=sign*fac)
        val,fac=soft(rad-cfg['radius'],cfg['outer'],.005)
        push(val,{0:X/rad[:,None]},fac=fac)
        val,fac=soft(cfg['flow']-flow,cfg['star'],.014)
        push(val,{0:N*W,1:-proj(W*(X-2*shift*N),dx)[:,None]*N,2:-proj(W*(X-2*shift*N),dy)[:,None]*N},fac=-fac)
        val,fac=soft(cfg['min_area']-det,cfg['area'],.018)
        push(val,{1:det[:,None]*dx,2:det[:,None]*dy},-det/J,-det/D,-fac)
        # Interior coordinate rates and height of the actual pole
        val,fac=soft(.58-D,2.5,.035)
        push(val,{},None,-np.ones(n),fac)
        val,fac=soft(self.J0.repeat(len(self.ix))*.38-J,2.5,.018)
        push(val,{},-np.ones(n),None,fac)
        val,fac=soft(np.array([cfg["min_height"]-x[0],R*abs(x[1])-.966,R*abs(x[2])-.966]),
                     np.sqrt(n)*np.array([4.,.16,.16]),.006)
        f.append(val)
        if jac:
            M.append(sp.hstack([sp.diags(fac*[-1.,R*np.sign(x[1]),R*np.sign(x[2])]),
                         sp.csr_matrix((3,self.total-3))],format='csr'))
        r=np.concatenate(f)
        if jac:
            A=sp.vstack(M,format='csr');A.eliminate_zeros()
            return r,A
        return r

def solve(obj,x,cfg):
    mu=cfg["mu"];n=obj.n
    start=time.monotonic()
    for step in range(cfg['steps']):
        f,A=obj.evaluate(x,jac=True)
        g=A.T@f;cost=float(f@f)
        if step==0:
            v=np.random.default_rng(23).standard_normal(len(x))
            v/=np.linalg.norm(v)
            h=1.5e-7
            fd=(obj.evaluate(x+h*v)-obj.evaluate(x-h*v))/(2*h)
            log("LINEARIZATION",unknowns=len(x),rows=len(f),nnz=A.nnz,
                error=float(np.linalg.norm(A@v-fd)/(1.e-16+np.linalg.norm(fd))),
                largest=float(np.max(abs(A@v-fd))))
        H=(A.T@A).tocsc()
        # Suppress almost null columns by a small isotropic rate.
        diag=np.maximum(H.diagonal(),n*1.e-4)
        accepted=False
        for attempt in range(5):
            d=splu(H+sp.diags(diag*mu,format="csc"),permc_spec="MMD_AT_PLUS_A",
                      diag_pivot_thresh=0.).solve(-g)
            pred=-(2*g+H@d)@d
            for j in range(10):
                l=2.**(-j);t=x+l*d
                try:
                    q=obj.evaluate(t)
                except (ValueError,FloatingPointError):continue
                u=float(q@q)
                if u<cost:
                    x=t
                    rel=(cost-u)/max(pred,1.e-24)
                    mu=min(300.,max(2.e-8,mu*(.5 if rel>.71 else 1.25 if rel>.21 else 3.9)))
                    accepted=True
                    break
            if accepted:break
            mu*=8.
        del A,H
        if not accepted:break
        if step<2 or step%7==6 or step==cfg['steps']-1:
            log("SCREW_UPDATE",step=step+1,rms=(u/n)**.5,ratio=rel,ls=l,damping=mu,seconds=time.monotonic()-start,
                actual=obj.evaluate(x,info=True))
    return x

def check(rim,cfg,x):
    n=rim.n
    y=hits(np.array(cfg['knots']),[.015,.158,.371,.528,.715,.873,.98])
    y=np.unique(np.r_[y,np.geomspace(2.e-6,.006,16),1.-np.geomspace(2.e-5,.012,15)])
    checks=[]
    for i,yy in enumerate(np.array_split(y,16)):
        ix=np.unique(np.r_[0,n//4,np.arange((3*i+1)%(n//2048),n//4,n//2048),np.arange(n//200),n//4-np.arange(n//200)])
        obj=Grid(rim,cfg,yy,ix,False)
        checks.append(obj.evaluate(x,info=True))
        del obj
    joint={}
    for key in checks[0]:
        a=[v[key] for v in checks]
        if key=='n':joint[key]=sum(a)
        elif key in ('area','flow','low_focus','Jmin','Dmin','vertical'):joint[key]=min(a)
        else:joint[key]=max(a)
    yy=np.linspace(.0001,.9999,57)
    obj=Grid(rim,cfg,yy,np.linspace(0,n//4,49).astype(int),False)
    X,N=obj.evaluate(x,points=True)
    del obj
    # Build a full separate grid by the spatial mirrors and the quarter roto-reflection.
    X=X.reshape(len(yy),49,3);N=N.reshape(len(yy),49,3)
    def mirror(Z):
        hemi=np.concatenate([Z[:,:-1],Z[:,1:][:,::-1]*[-1.,1.,1.]],axis=1)
        quad=np.concatenate([hemi,-hemi*[1.,1.,-1.]],axis=1)
        down=quad[:,:,[1,0,2]]*[-1.,1.,-1.]
        return np.concatenate([quad,down],axis=0).reshape(-1,3)
    X=mirror(X);N=mirror(N)
    X0,T,N0,V,_,_=rim.a.strip(np.arange(512)/64.,0.)
    Z=np.array([[0.,0.,1.],[0.,0.,-1.]])
    X=np.vstack([X[::3],X0,Z*x[0]])
    N=np.vstack([N[::3],N0,Z])
    joint["contacts"]=exposure(X,N,cfg["R"])
    joint["full_count"]=len(X)
    return joint

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    rim=Rim(cfg,cfg["w"],cfg["eps"])
    n=rim.n
    x=None;report=[]
    for k,level in enumerate(cfg["schedule"]):
        cfg.update(level)
        y=hits(np.array(cfg["knots"]),cfg["off"])
        y=np.unique(np.r_[y,cfg['ys']])
        ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
                 np.arange(0,n//100,n//2048),n//4-np.arange(0,n//100,n//2048)]).astype(int)
        obj=Grid(rim,cfg,y,ix,True)
        if x is None:x=np.r_[cfg['pole'],np.zeros(obj.total-3)]
        log("SCREW_INIT",stage=k,**obj.evaluate(x,info=True))
        x=solve(obj,x,cfg)
        training=obj.evaluate(x,info=True)
        del obj
        f=dest/f'physical-helical-sphere-{k}.npz'
        np.savez_compressed(f,x=x,angles=cfg['na'],knots=cfg['knots'],scale=cfg["scale"])
        sha=hashlib.sha256(f.read_bytes()).hexdigest()
        log("SCREW_SAVE",stage=k,sha=sha)
        test=check(rim,cfg,x)
        for key in ["spec","focal","radius"]:
            _,v,t,_=test[key]
            cfg["ys"].append(v);cfg["xs"].append(t)
        row=dict(stage=k,train=training,independent=test,sha=sha)
        report.append(row)
        (dest/'entire-tilted-strip-test.json').write_text(json.dumps(report,indent=2))
        log("SCREW_HOLDOUT",**row)
if __name__=='__main__':main()
