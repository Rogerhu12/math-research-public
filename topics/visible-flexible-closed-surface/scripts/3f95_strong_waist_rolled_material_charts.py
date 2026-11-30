"""Two complete annular material markings on the rolled R395 parent."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import lsqr, LinearOperator

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
M=load('3f95_strong_waist_complete_rolled_shoulder')
R,S=M.R,M.S

def native_radial(p,r):
    """Canonical upper chart with radius r on the unique monotone branch."""
    shape=r.shape;r=np.asarray(r).ravel()
    out=np.zeros((5,3,len(r)));target=np.zeros((2,len(r)))
    for j,active in ((1,(r>=1)&(r<=p.rf)),(2,r<1),(0,r>p.rf)):
        if not active.any():continue
        rr=r[active]
        if j==1:
            t=np.clip((p.rf-rr)/p.flat,0.,1.);dr=-p.flat;dd=0.
        else:
            outer=j==0;b=p.bs[int(not outer)];r0=p.rf if outer else 1.
            y=(rr-r0)/.75
            for _ in range(10):
                y-=(r0+.75*y+b*y**6-rr)/(.75+6*b*y**5)
            if np.max(abs(r0+.75*y+b*y**6-rr))>2e-14:raise ArithmeticError('nonmonotone radial evaluation')
            v=abs(y)/np.sqrt(1+np.sqrt(1-y*y))
            _,drv,dd,*_=S.H.terms(v,b,1 if outer else -1,r0,p.width)
            t=1-v if outer else v
            dr=-drv if outer else drv
        coeff=np.array(S.coefs(p,j,t))
        coeff[:,2]=coeff[:,2]/dr**2-coeff[:,1]*dd/dr**3
        coeff[:,1]/=dr
        out[:,:,active]=coeff
        e,g=p.target(j,t);target[:,active]=np.stack((e/dr**2,g))
    return out.reshape((5,3)+shape),target.reshape((2,)+shape)

def native_xyz(p,r,u):
    rr,gg=native_radial(p,r);rad,z,a,b,k=rr
    co,si=np.cos(u),np.sin(u);cn,sn=np.cos(3*u),np.sin(3*u)
    def world(R,T,Z):return np.stack((R*co-T*si,R*si+T*co,Z),axis=-1)
    def dx(i):return world(rad[i]+a[i]*cn,b[i]*sn,z[i]+k[i]*cn)
    def du(i):return world((-3*a[i]-b[i])*sn,rad[i]+(a[i]+3*b[i])*cn,-3*k[i]*sn)
    return [dx(0),dx(1),du(0),dx(2),du(1),
            world(-rad[0]-(10*a[0]+6*b[0])*cn,-(10*b[0]+6*a[0])*sn,-9*k[0]*cn)],gg

def edge_coefficients(p,edge,angles):
    # The scalar inverse spherical arclength is monotone. Vectorized Newton
    # evaluates the same defining function as Rolled.xi.
    roll=p.shoulder.roll
    U=np.mod(angles-p.relative,2*np.pi);x=U.copy()
    for _ in range(4):
        z=(1/64)*np.sin(3*x);v=(3/64)*np.cos(3*x)
        x-=(roll.ode.sol(x)[0]-U)*roll.k/np.hypot(np.cos(z),v)
    if np.max(abs(roll.ode.sol(x)[0]-U))>8e-14:raise ArithmeticError('inverse arclength')
    b=R.Jet(x,1.,0.);v=(3*b).sin()/64;d=(3*b).cos()*(3/64)
    h,c=v.sin(),v.cos();w=(c*c+d*d).sqrt()
    t=[-c*b.sin(),c*b.cos(),h]
    normal=[(-c*b.cos()+d*h*b.sin())/w,(-c*b.sin()-d*h*b.cos())/w,d*c/w]
    ax=R.cross(t,normal);e=[(-n+roll.lam*a)/roll.k for n,a in zip(normal,ax,strict=True)]
    n=R.cross(e,t)
    beta=(-roll.k/roll.lam)*((c*c+2*d*d)*h-9*c*v)/(w*w*w)
    acc=[roll.lam/1.02*beta*beta*a for a in n];rate=roll.k/w.x
    def comps(a):
        return [np.stack([b.x for b in a],axis=-1),np.stack([b.d*rate for b in a],axis=-1),
                np.stack([(b.dd-b.d*w.d/w.x)*rate**2 for b in a],axis=-1)]
    T=comps(t);V=comps(e);A=comps(acc)
    P=[roll.ode.sol(x)[1:].T-roll.center,1.02*T[0],1.02*T[1]]
    delta=edge-p.ra
    index=0 if edge==p.ra else -1
    coeff=p.shoulder.co[index];k=np.arange(coeff.shape[1]);E=np.exp(1j*U[:,None]*k);E[:,1:]*=2
    out=np.empty((3,3,len(U),3))
    for j in range(3):
        basis=E*(1j*k)**j
        raw=(P[j]+delta*V[j]+.5*delta**2*A[j],V[j]+delta*A[j],A[j])
        for i in range(3):out[i,j]=raw[i]+(basis@coeff[i]).real
    out=p.rigid(out);out[0,0,:,2]+=p.h+p.lift
    return out-M.flat_table(p,edge,angles)

def paired(p,r,u,which):
    shape=r.shape
    rp=r.ravel();up=u.ravel()
    edge,scale=(p.ra,p.inside-p.ra) if which==0 else (p.rb,p.outside-p.rb)
    v,g=native_xyz(p,r,u)
    for start in range(0,len(rp),2048):
        stop=min(start+2048,len(rp));sl=slice(start,stop)
        angles=up[sl]
        unique,ids=np.unique(angles,return_inverse=True)
        c=edge_coefficients(p,edge,unique)
        d=(rp[sl]-edge)/scale
        basis=[M.hermite(d,scale,i) for i in range(3)]
        for k,(i,j) in enumerate(M.ORDERS):
            add=np.einsum('mf,mfc->fc',basis[i],c[:,j][:,ids])
            v[k].reshape((-1,3))[sl]+=add
    return v,g

class Ring:
    def __init__(self,p,which,n,m):
        self.parent,self.which,self.n,self.m=p,which,n,m
        self.left,self.right=(p.inside,1.0) if which==0 else (p.rb,p.outside)
        # Scales are physical radii, so the near-isometric material shoulder
        # and all four original marked patches are exactly unchanged.
        self.tx=np.r_[np.full(5,self.left),np.linspace(self.left,self.right,n+1),np.full(5,self.right)]
        self.bs=BSpline(self.tx,np.eye(n+5)[:,3:-3],5,extrapolate=False)
        self.shape=(2,n-1,2*m+1);self.c=np.zeros(self.shape)
    def basis(self,r,u):
        R=[self.bs(r,j) for j in range(3)];k=3*np.arange(1,self.m+1)
        A=[np.column_stack((np.full(len(u),float(b==0)),
                            (k**b)*np.cos(u[:,None]*k+b*np.pi/2),
                            (k**b)*np.sin(u[:,None]*k+b*np.pi/2))) for b in range(3)]
        return R,A
    def jets(self,c,r,u):
        R,A=self.basis(r,u)
        return [np.einsum('ti,kij,uj->ktu',R[i],c,A[j],optimize=True) for i,j in M.ORDERS]
    def diffeo(self,c):
        # Sup bounds entrywise from all Fourier coefficients and convex
        # radial B-splines and their first derivative control polygons.
        z=np.pad(c,((0,0),(3,3),(0,0)))
        k=3*np.r_[0,np.arange(1,self.m+1),np.arange(1,self.m+1)]
        d=5*np.diff(z,axis=1)/(self.tx[6:-1]-self.tx[1:-6])[None,:,None]
        dr=np.max(np.sum(abs(d),axis=-1),axis=1)
        du=np.max(np.sum(abs(z)*k,axis=-1),axis=1)
        return float(np.linalg.norm(np.stack((dr,du),axis=-1),ord='fro'))
    def actual(self,c,r,u,derivative=False):
        j=self.jets(c,r,u);a,b=j[0];ar,br=j[1];au,bu=j[2]
        x=r[:,None]+a;y=u[None,:]+b
        q,_=paired(self.parent,x,y,self.which)
        E,G=native_radial(self.parent,r)[1]
        se,sg=np.sqrt(E)[:,None,None],np.sqrt(G)[:,None,None]
        _,vr,vu,rr,ru,uu=q
        cv=(vr*(1+ar[...,None])+vu*br[...,None])/se
        cu=(vr*au[...,None]+vu*(1+bu[...,None]))/sg
        dot=lambda a,b:np.sum(a*b,axis=-1)
        X=dot(cv,cv)-1;F=dot(cv,cu);Z=dot(cu,cu)-1
        resid=np.stack((X,np.sqrt(2)*F,Z))
        peak=.5*(abs(X+Z)+np.hypot(X-Z,2*F))
        if not derivative:return peak
        cov=np.zeros((3,2,3,*X.shape))
        for i,(dq0,dq1,y0) in enumerate(((rr,ru,vr),(ru,uu,vu))):
            vs=(dq0*(1+ar[...,None])+dq1*br[...,None])/se
            us=(dq0*au[...,None]+dq1*(1+bu[...,None]))/sg
            ps=y0/se;pu=y0/sg
            cov[:,i,0]=[2*dot(cv,vs),np.sqrt(2)*(dot(cu,vs)+dot(cv,us)),2*dot(cu,us)]
            cov[:,i,1]=[2*dot(cv,ps),np.sqrt(2)*dot(cu,ps),0*X]
            cov[:,i,2]=[0*X,np.sqrt(2)*dot(cv,pu),2*dot(cu,pu)]
        return peak,resid,cov
    def solve(self,steps):
        r=np.linspace(self.left,self.right,5*self.n+1)
        u=2*np.pi*np.arange(12*self.m+7)/(3*(12*self.m+7))
        rs=np.unique(np.r_[r,self.left+(self.right-self.left)*(np.arange(7*self.n)+.413)/(7*self.n)])
        us=2*np.pi*(np.arange(16*self.m+7)+.137)/(3*(16*self.m+7))
        R,A=self.basis(r,u);nvar=self.c.size
        def obs(c):
            return [float(np.max(self.actual(c,r,u))),float(np.max(self.actual(c,rs,us)))]
        before=obs(self.c);print(json.dumps(dict(ring=self.which,baseline=before)),flush=True)
        for i in range(steps):
            pk,res,cov=self.actual(self.c,r,u,True)
            winner=None
            for power in (4.,18.,60.):
                scale=np.sqrt(1+power*(pk/pk.max())**5)
                H=cov*scale[None,None,None,:,:]
                def mv(v):
                    vv=v.reshape(self.shape)
                    vals=[np.einsum('ti,kij,uj->ktu',R[x],vv,A[y],optimize=True)
                          for x,y in ((0,0),(1,0),(0,1))]
                    return np.einsum('dklxy,lkxy->dxy',H,vals,optimize=True).ravel()
                def rmv(w):
                    s=np.einsum('dklxy,dxy->klxy',H,w.reshape(res.shape),optimize=True)
                    grad=sum(np.einsum('ti,kty,yj->kij',R[x],s[:,j],A[y],optimize=True)
                             for j,(x,y) in enumerate(((0,0),(1,0),(0,1))))
                    return grad.ravel()
                op=LinearOperator((res.size,nvar),matvec=mv,rmatvec=rmv,dtype=float)
                dx=lsqr(op,(-res*scale).ravel(),damp=.01,iter_lim=220,atol=1e-11,btol=1e-11)[0].reshape(self.shape)
                for al in (1.,.7,.4,.2,.08,.035):
                    candidate=self.c+al*dx
                    if self.diffeo(candidate)>.85:continue
                    scores=obs(candidate)
                    if all(y<x*(1-1e-8) for x,y in zip(before,scores)) and (winner is None or max(scores)<max(winner[0])):
                        winner=scores,candidate,al,power
            if winner is None:break
            before,self.c,alpha,power=winner
            print(json.dumps(dict(ring=self.which,step=i+1,peaks=before,alpha=alpha,power=power,
                                 derivative_bound=self.diffeo(self.c))),flush=True)

def exact_diffeo(ring):
    from fractions import Fraction as Q
    n,m=ring.n,ring.m
    low,high=((Q(12,25),Q(1)) if ring.which==0 else (Q(267,250),Q(36,25)))
    if not (abs(float(low)-ring.left)<1e-14 and abs(float(high)-ring.right)<1e-14):
        raise ValueError('certificate bound to the default complete annuli')
    knots=[low]*5+[low+(high-low)*i/n for i in range(n+1)]+[high]*5
    c=np.pad(ring.c,((0,0),(3,3),(0,0)));frequency=[0,*range(3,3*m+1,3),*range(3,3*m+1,3)]
    bounds=[]
    for v in c:
        x=[[Q(float(w)) for w in row] for row in v]
        xr=max(sum(5*abs(b-a)/(knots[i+6]-knots[i+1]) for a,b in zip(x[i],x[i+1]))
               for i in range(len(x)-1))
        xu=max(sum(k*abs(w) for k,w in zip(frequency,row)) for row in x)
        bounds.extend((xr,xu))
    value=sum(w*w for w in bounds)
    if value>=1:raise ArithmeticError('mark does not pass global derivative gate')
    return {'derivative_frobenius_squared_upper':float(np.nextafter(float(value),np.inf)),
            'strictly_below_one':True}

class Marked(M.Outer):
    def __init__(self,shoulder,marking):
        super().__init__(shoulder)
        self.rings=[]
        for which in (0,1):
            with np.load(Path(marking)/('ring%d.npz'%which),allow_pickle=False) as z:
                c=z['c']
                if str(z['shoulder'])!=M.EXPECTED or int(z['which'])!=which:raise ValueError('foreign mark')
            if c.ndim!=3 or c.shape[0]!=2 or c.shape[2]%2!=1:raise ValueError('mark layout')
            ring=Ring(self,which,c.shape[1]+1,(c.shape[2]-1)//2);ring.c=c
            exact_diffeo(ring);self.rings.append(ring)
    def six(self,j,t,u,theta=0.,mark=True):
        t=np.atleast_1d(np.asarray(t,float));u=np.atleast_1d(np.asarray(u,float))
        base=super().six(j,t,u,theta,mark)
        if j in (1,4):
            r=self.rf-self.flat*t if j==1 else 1+self.flat*t
            dr=np.full_like(t,(-1 if j==1 else 1)*self.flat);dd=np.zeros_like(t)
        else:
            outer=j in (0,5);sign=1 if j in (2,5) else -1
            v=t if sign==1 else 1-t
            r,dr,dd,*_=S.H.terms(v,self.bs[int(not outer)],1 if outer else -1,self.rf if outer else 1,self.width)
            dr=dr*sign
        co,si=np.cos(theta),np.sin(theta)
        def frame(z):
            return np.stack((co*z[...,0]-si*z[...,1],si*z[...,0]+co*z[...,1],(1 if j<3 else -1)*z[...,2]),axis=-1)
        for ring in self.rings:
            on=(r>ring.left)&(r<ring.right)
            if not on.any():continue
            theta0=u-theta;dx=r[on]
            a,ar,au,arr,aru,auu=ring.jets(ring.c,dx,theta0)
            q,_=paired(self,dx[:,None]+a[0],theta0[None,:]+a[1],ring.which)
            P,V,U,A,B,C=q
            ir,iu=(1+ar[0])[...,None],ar[1][...,None]
            jr,ju=au[0][...,None],(1+au[1])[...,None]
            rv,uv=V*ir+U*iu,V*jr+U*ju
            def second(i,u0,j0,v,d):
                return A*i*j0+B*(i*v+u0*j0)+C*u0*v+V*d[0][...,None]+U*d[1][...,None]
            dt=dr[on,None,None]
            mapped=[P,rv*dt,uv,second(ir,iu,ir,iu,arr)*dt**2+rv*dd[on,None,None],
                    second(ir,iu,jr,ju,aru)*dt,second(jr,ju,jr,ju,auu)]
            for source,entry in zip(mapped,base,strict=True):entry[on]=frame(source)
        return base

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('shoulder');a.add_argument('--n',type=int,default=14)
    a.add_argument('--observe',action='store_true');a.add_argument('--radial',type=int,default=96);a.add_argument('--angles',type=int,default=144);a.add_argument('--phases',type=int,default=5)
    a.add_argument('--m',type=int,default=4);a.add_argument('--steps',type=int,default=4);a.add_argument('--out',type=Path,required=True)
    o=a.parse_args()
    if o.observe:
        p=Marked(o.shoulder,o.out)
        print(json.dumps(dict(marks=[exact_diffeo(r) for r in p.rings],checks=M.checks(p))),flush=True)
        print(json.dumps(M.observe(p,o.radial,o.angles,o.phases)),flush=True);raise SystemExit(0)
    p=M.Outer(o.shoulder);rings=[Ring(p,i,o.n,o.m) for i in (0,1)];o.out.mkdir(exist_ok=True)
    for ring in rings:
        ring.solve(o.steps)
        np.savez(o.out/('ring%d.npz'%ring.which),c=ring.c,which=ring.which,shoulder=M.EXPECTED)
