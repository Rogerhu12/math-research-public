"""Moving-seat disk in Cartesian positions: free rotational metric, C² common pole, prescribed entry.
The port comes from a separate physical development. All numbers here are finite diagnostics.
"""
import numpy as np
from scipy.interpolate import BSpline
from scipy.special import betainc, betaln, softmax
from scipy.linalg import helmert
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from pathlib import Path
import json, sys, time, hashlib

pi=np.pi
def dot(a,b):return np.einsum('ij,ij->i',a,b)
def length(a):return np.sqrt(dot(a,a))
def mul(x,a):return x[:,None]*a
def out(**k):print('TRUE_DISK',json.dumps(k),flush=True)
def dens(a):return np.asarray(a).ravel()
pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]

class Density:
    # Distribution in the squared radius, with unconstrained weights and a simple zero at y=1.
    def __init__(self,q,cfg):
        n=cfg['order'];i=np.arange(n+1)
        self.q=q['initial_slope'];self.j=q['L'];self.a=1+i;self.b=2+n-i
        self.m=np.exp(betaln(self.a+.5,self.b)-betaln(self.a,self.b))
        p=cfg['old_order'];nold=p+3
        z=np.load(cfg["seed"]["input"],allow_pickle=False)['level2'][:nold]
        w=(1+self.q)*softmax(np.r_[0.,z[3:]])
        while p<n:
            j=np.arange(p+1)
            w=np.r_[w*(2+p-j)/(3+p),0.]+np.r_[0.,w*(1+j)/(3+p)]
            p+=1
        self.w0=w;self.dw=helmert(n+1).T
        self.start=np.r_[z[:3],np.zeros(n)]
    def matrix(self,y):
        z=y[:,None]**2
        return y[:,None]*betainc(self.a,self.b,z)-self.m*betainc(self.a+.5,self.b,z)
    def values(self,x,M,y):
        w=self.w0+self.dw@x[3:];dw=self.dw
        v=w@self.m-self.q
        if v<.38:raise ValueError("too long")
        L=self.j/v
        lip=np.r_[np.zeros(3),-(self.m@dw)/v]
        F=y-M@w
        if np.min(F/y)<.10:raise ValueError("bad profile")
        return L,L*F,lip,lip[None,:]-np.pad((M@dw)/F[:,None],((0,0),(3,0))),w

def grids(q,part,na):
    # Equidistribute a mixture of uniform and total-variation measure.
    k,m=part.T[:2]
    v=np.linspace(0,pi/2,len(k))
    d=np.hypot(np.diff(k),2*np.diff(m))
    a=.56*v/(pi/2)+.44*np.r_[0.,np.cumsum(d)]/d.sum()
    return np.interp(np.linspace(0,1,na+1),a,v)
def radial(n):
    # More material knots at the true port. Reserve a minimum fractional spacing at both ends.
    u=np.linspace(0.,1.,n+1)
    return .23*u+.77*(1-(1-u)**1.65)
def samples(t,offs,axes):
    v=(t[:-1,None]+np.diff(t)[:,None]*np.asarray(offs)).ravel()
    return np.r_[t[0],v,t[-1]] if axes else v

class Layer:
    def __init__(self,rows,nr,na):
        self.r=radial(nr);self.a=grids(None,rows[:len(rows)//4+1],na)
        self.rad=BSpline(np.r_[[0.]*5,self.r,[1.]*5],np.eye(nr+5)[:,3:-3],5)
        self.ang=[];self.sizes=[]
        for left,right in [(1,-1),(-1,1),(1,1)]:
            z=self.a
            t=np.r_[-z[3:0:-1],z,pi-z[-2:-5:-1]]
            W=np.eye(na+1)
            E=np.vstack([left*W[1],W,right*W[-2]])
            E=E[:,int(left<0):na+1-int(right<0)]
            self.ang.append(BSpline(t,E,3))
            self.sizes.append((nr-1)*E.shape[1])
        self.coef=np.zeros(sum(self.sizes))
    def ops(self,y,a):
        R=[sp.csr_matrix(self.rad(y,nu=i)) for i in range(3)]
        A=[[sp.csr_matrix(b(a,nu=i)) for i in range(3)] for b in self.ang]
        return [[sp.kron(R[i],h[j],format='csr') for h in A] for i,j in pairs]
    def jets(self,ops,v=None):
        coeff=self.coef if v is None else v
        blocks=np.split(coeff,np.cumsum(self.sizes)[:2])
        return np.array([np.column_stack([op@b for op,b in zip(group,blocks)]) for group in ops])

# Hermite continuation of rim data. Low harmonics lift with power 3 and the higher
# harmonics with their frequency, suppressing spurious bulk extension of sharp local jets.
def outer(y,p,dy):
    y=y[:,None];u=1-y;f=y**p;g=p*y**(p-1);h=p*(p-1)*y**(p-2)
    a=1+p*u+.5*p*(p+1)*u*u;b=-u-p*u*u;c=.5*u*u
    if dy==0:return f*a,f*b,f*c
    d=-p-p*(p+1)*u;e=1+2*p*u
    if dy==1:return g*a+f*d,g*b+f*e,g*c-f*u
    return h*a+2*g*d+f*p*(p+1),h*b+2*g*e-2*p*f,h*c-2*g*u+f

def entry(rows):
    k,m=rows.T[:2];X=rows[:,2:5];V=rows[:,8:11];N=rows[:,11:14]
    v=np.array([X,-V,-mul(m**2/k,N)])
    n=len(k);c=np.fft.rfft(v,axis=1)/n
    f=np.arange(len(c[0]))
    # Orthogonal projection on both exact reflection parities of the physical input
    c[:,::2,:2]=0;c[:,1::2,2]=0
    c[:,:,0]=c[:,:,0].real;c[:,:,1]=1j*c[:,:,1].imag;c[:,:,2]=c[:,:,2].real
    v0=np.fft.irfft(c*n,n=n,axis=1)
    xp=np.fft.irfft(c[0]*(1j*f*n)[:,None],n=n,axis=0)
    c[:,1:-1]*=2
    return c,float(np.max(abs(v0-v))),xp

def lift(c,y,a):
    # columns: fixed, L, L², H, Cx, Cy. Pole part is a Cartesian polynomial in y cos(a),y sin(a).
    f=np.arange(c.shape[1]);p=np.maximum(3,f)
    A=np.exp(1j*np.outer(f,a));t=y[:,None]
    B=np.zeros((6,len(y),len(a),3,6))
    for i,(dr,da) in enumerate(pairs):
        R=outer(y,p,dr);D=(1j*f[:,None])**da*A
        for j,W in enumerate(R):
            for l in range(3):B[i,:,:,l,j]=((W*c[j,:,l])@D).real
        r0,r1,r2=[w[:,0,None] for w in R]
        if da==0:B[i,:,:,2,3]=float(dr==0)-r0
        t1=(t if dr==0 else float(dr==1))-r0-r1
        B[i,:,:,0,1]+=t1*np.cos(a+da*pi/2)
        B[i,:,:,1,1]+=t1*np.sin(a+da*pi/2)
        t2=(.5*t*t if dr==0 else t if dr==1 else 1)-.5*r0-r1-r2
        cs=2**da*np.cos(2*a+da*pi/2)
        B[i,:,:,2,4]=-.5*t2*(float(da==0)+cs)
        B[i,:,:,2,5]=-.5*t2*(float(da==0)-cs)
    return B.reshape(6,-1,3,6)

class SavedLayer(Layer):
    def __init__(self,rows,nr,na):
        self.r,self.a=rows
        assert len(self.r)==nr+1 and len(self.a)==na+1
        assert np.all(np.diff(self.r)>0) and np.all(np.diff(self.a)>0)
        self.rad=BSpline(np.r_[[0.]*5,self.r,[1.]*5],np.eye(nr+5)[:,3:-3],5)
        self.ang=[];self.sizes=[]
        for left,right in [(1,-1),(-1,1),(1,1)]:
            z=self.a
            t=np.r_[-z[3:0:-1],z,pi-z[-2:-5:-1]]
            W=np.eye(na+1)
            E=np.vstack([left*W[1],W,right*W[-2]])
            E=E[:,int(left<0):na+1-int(right<0)]
            self.ang.append(BSpline(t,E,3))
            self.sizes.append((nr-1)*E.shape[1])
        self.coef=np.zeros(sum(self.sizes))

class Family:
    def __init__(self,layers):
        self.all=layers
        self.sizes=np.sum(np.array([b.sizes for b in layers]),axis=0).tolist()
        self.coef=self.pack()
    def pack(self):
        a=[np.split(b.coef,np.cumsum(b.sizes)[:2]) for b in self.all]
        return np.concatenate([col for group in zip(*a) for col in group])
    def ops(self,y,a):
        operators=[b.ops(y,a) for b in self.all]
        return [[sp.hstack([L[k][i] for L in operators],format='csr') for i in range(3)] for k in range(6)]
    def jets(self,ops,v):return Layer.jets(self,ops,v)
    def unpack(self,v):
        blocks=np.split(v,np.cumsum(self.sizes)[:2])
        cols=[np.split(c,np.cumsum([b.sizes[i] for b in self.all])[:-1]) for i,c in enumerate(blocks)]
        for i,b in enumerate(self.all):b.coef=np.concatenate([s[i] for s in cols])

class Grid:
    def __init__(self,cfg,rho,c,layers,y,a):
        self.M=rho.matrix(y);self.rho=rho;self.y=y;self.a=a;self.cfg=cfg
        self.C=lift(c,y,a);self.layer=layers[-1]
        self.fixed=np.zeros(self.C.shape[:-1])
        for b in layers[:-1]:
            self.fixed+=b.jets(b.ops(y,a))
        self.ops=self.layer.ops(y,a)
        self.nu=len(rho.start)
    def eval(self,x,jac=False,detail=False):
        h,cx,cy=x[:3];L,J,dL,dJ,w=self.rho.values(x[:self.nu],self.M,self.y)
        J=J.repeat(len(self.a));dJ=dJ.repeat(len(self.a),axis=0)
        basis=np.r_[1,L,L*L,h,cx,cy]
        comb=np.zeros((6,self.nu));comb[1]=L*dL;comb[2]=2*L*L*dL;comb[3:,:3]=np.eye(3)
        jets=self.C@basis+self.fixed+self.layer.jets(self.ops,x[self.nu:])
        X,S,T,P,Q,Z=jets
        U=S/L;V=T/J[:,None];A=P/L**2;B=Q/(L*J[:,None]);C=Z/J[:,None]**2
        cr=np.cross(U,V);area=length(cr)
        if area.min()<1e-7:raise ValueError('singular')
        N=cr/area[:,None]
        E=dot(U,U);F=dot(U,V);G=dot(V,V);D=area**2
        b0=-dot(N,A);b1=-dot(N,B);b2=-dot(N,C)
        r=self.cfg['R'];axis=np.array(self.cfg['axis'])
        rad=length(X);flow=dot(N*axis,X-r*N)
        outv=[];blocks=[]
        def add(value,deriv,idx=None,scale=1.,smooth=0.):
            if idx is None:idx=slice(None)
            if not smooth:g=value[idx]*scale
            else:
                idx=value/smooth > -12
                v=value[idx]/smooth
                g=np.logaddexp(0.,v)*(smooth*scale)
                scale=scale/(1+np.exp(-v))
            if not len(g):return
            outv.append(g)
            if not jac:return
            # Partials w.r.t. X,U,V,A,B,C,N. Missing slots are identically zero.
            grad=deriv(idx)
            if 6 in grad:
                d=grad.pop(6);n=N[idx];q=(d-mul(dot(d,n),n))/area[idx,None]
                grad[1]=grad.get(1,0)+np.cross(V[idx],q)
                grad[2]=grad.get(2,0)+np.cross(q,U[idx])

            dd=np.zeros((len(g),6));col=[None]*3
            logL=np.zeros(len(g));logJ=logL.copy()
            for t,z in grad.items():
                a,b=pairs[t]
                zz=z/((L**a)*(J[idx,None]**b))
                df=dot(zz,jets[t,idx])
                logL-=a*df;logJ-=b*df
                dd+=np.einsum('ik,ikj->ij',zz,self.C[t,idx])
                for l in range(3):
                    tmp=self.ops[t][l][idx].multiply(zz[:,l,None]).tocsr()
                    col[l]=tmp if col[l] is None else col[l]+tmp
            dense=dd@comb+logL[:,None]*dL+logJ[:,None]*dJ[idx]
            tab=sp.hstack([sp.csr_matrix(dense),*col],format="csr")
            blocks.append(tab.multiply(scale[:,None]).tocsr() if smooth else tab*scale)

        add(E-1,lambda i:{1:2*U[i]})
        add(F,lambda i:{1:V[i],2:U[i]},scale=np.sqrt(2.))
        add(G-1,lambda i:{2:2*V[i]})
        focus,convex,flowweight,sizeweight=self.cfg['gate']
        add(flow-.03,lambda i:{0:N[i]*axis,6:(X[i]-2*r*N[i])*axis},None,flowweight,-.004)
        add(rad-self.cfg['radius_target'],lambda i:{0:X[i]/rad[i,None]},None,sizeweight,.002)

        slack=self.cfg['slack']
        for alpha,beta,margin,weight in [(1.,-r,slack,focus),(1.,r,slack,focus),(0.,r,0.,convex)]:
            # Require the actual generalized radii, not principal values in the unachieved target.
            a=alpha*E+beta*b0;d=alpha*G+beta*b2;b=alpha*F+beta*b1
            low=.5*(a+d-np.hypot(a-d,2*b))
            def mineig(i):
                th=.5*np.arctan2(2*b[i],a[i]-d[i]);p=-np.sin(th);q=np.cos(th)
                v=mul(p,U[i])+mul(q,V[i])
                t=-beta*N[i];pp=p*p;pq=2*p*q;qq=q*q
                return {1:mul(2*alpha*p,v),2:mul(2*alpha*q,v),
                        3:mul(pp,t),4:mul(pq,t),5:mul(qq,t),
                        6:-beta*(mul(pp,A[i])+mul(pq,B[i])+mul(qq,C[i]))}
            if weight:add(low-margin,mineig,None,weight,-self.cfg['soft_focus'])
        # Both extremal eigenvalues of G-I; the two signed hinge costs
        # are continuous through a repeated eigenvalue.
        cap=self.cfg['gram_cap'];wg=self.cfg['gram_weight']
        mag=np.hypot(E-G,2*F)
        for sign in (-1,1):
            val=.5*(sign*(E+G-2)+mag)
            def active(i):
                th=.5*np.arctan2(2*F[i],E[i]-G[i])
                p=np.cos(th);q=np.sin(th)
                if sign<0:p,q=-q,p
                direction=mul(p,U[i])+mul(q,V[i])
                return {1:mul(2*sign*p,direction),2:mul(2*sign*q,direction)}
            add(val-cap,active,None,wg,.004)
        yy=self.y[:,None]
        coeff=2*yy*np.exp((self.rho.a-1)*np.log(yy*yy)+(self.rho.b-1)*np.log1p(-yy*yy)-betaln(self.rho.a,self.rho.b))
        coeff=coeff.repeat(len(self.a),axis=0)
        dw=self.rho.dw
        K=coeff@w/(L*J)
        KK=(b0*b2-b1*b1)/D
        gw=r*r*self.cfg['gauss']
        def dgauss(i):
            return {1:-2*mul(K[i],mul(G[i],U[i])-mul(F[i],V[i])),
                    2:-2*mul(K[i],mul(E[i],V[i])-mul(F[i],U[i])),
                    3:-mul(b2[i],N[i]),4:mul(2*b1[i],N[i]),5:-mul(b0[i],N[i]),
                    6:-mul(b2[i],A[i])+mul(2*b1[i],B[i])-mul(b0[i],C[i])}
        add(b0*b2-b1*b1-K*D,dgauss,scale=gw)
        if jac:
            dK=np.pad((coeff@dw)/(L*J[:,None]),((0,0),(3,0)))-K[:,None]*(dL+dJ)
            correction=sp.csr_matrix((-gw*D[:,None])*dK)
            blocks[-1]+=sp.hstack([correction,sp.csr_matrix((len(J),len(x)-self.nu))],format='csr')
        # Match physical pole determinant against the true leading radial density.
        pole_actual=cx*cy/L**4
        pole_target=2*(self.rho.b[0])*w[0]/L**2
        zscale=self.cfg['pole_weight']*np.sqrt(len(J))*r*r
        outv.append(np.array([zscale*(pole_actual-pole_target)]))
        if jac:
            dp=np.r_[0.,cy/L**4,cx/L**4,-2*self.rho.b[0]*dw[0]/L**2]
            dp+=dL*(2*pole_target-4*pole_actual)
            blocks.append(sp.csr_matrix(np.r_[dp*zscale,np.zeros(len(x)-self.nu)][None,:]))
        f=np.hstack(outv)
        if jac:
            M=sp.vstack(blocks,format='csr');M.eliminate_zeros()
            return f,M
        if not detail:return f
        spec=.5*(abs(E+G-2)+np.hypot(E-G,2*F))
        mu=(G*b0-2*F*b1+E*b2)/(2*D)
        dev=np.sqrt(np.maximum(0.,mu*mu-(b0*b2-b1*b1)/D))
        def peak(v):
            i,j=np.unravel_index(v.argmax(),(len(self.y),len(self.a)))
            return [float(v.max()),float(self.y[i]),float(self.a[j])]
        return dict(min_target=float(K.min()),max_target=float(K.max()),gauss=peak(r*r*abs(KK-K)),pole_gap=float(r*r*(pole_actual-pole_target)),
            n=len(J),L=float(L),H=float(h),Cx=float(cx),Cy=float(cy),
            pole_focal=float(r*max(abs(cx),abs(cy))/L**2),
            spec=peak(spec),rms=float(np.mean(spec**2)**.5),
            cost=float(np.dot(f,f)/len(J)),area=float(area.min()),radius=float(rad.max()),
            mixed=float(abs(F).max()),flow=float(flow.min()),focal=peak(r*(abs(mu)+dev)),
            smallest=float(np.min(mu-dev)),weights=w.tolist())

def solve(obj,x,niter,eta):
    # Shift the sparse spatial block and use a Schur complement for global parameters.
    hist=[];nu=obj.nu
    for step in range(niter):
        f,M=obj.eval(x,jac=True);sq=f@f
        b=dens(M.T@f);G=(M.T@M).tocsc()
        geom=M[:3*len(obj.y)*len(obj.a)]
        diag0=np.asarray(geom.power(2).sum(axis=0)).reshape(-1)+1.e-5*G.diagonal()
        if not step:
            rnd=np.random.default_rng(3211)
            v=rnd.normal(size=len(x))/np.maximum(1,np.sqrt(G.diagonal()))
            h=1e-6
            hi=obj.eval(x+h*v);lo=obj.eval(x-h*v)
            fd=(hi@hi-lo@lo)/(4*h);adj=b@v
            out(finite_difference=fd,adjoint=adj,variables=len(x),nonzeros=M.nnz)
            assert abs(fd-adj)<2e-5*(1+abs(fd)+abs(adj))
        accept=False
        for trial in range(7):
            damp=np.maximum(diag0,1.e-5)
            W=G+sp.diags(eta*damp,format='csc')
            dense=W[:nu,:nu].toarray();cross=W[nu:,:nu].toarray()
            lu=splu(W[nu:,nu:].tocsc(),permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0.)
            Z=lu.solve(np.column_stack((cross,b[nu:])))
            dg=np.linalg.solve(dense-cross.T@Z[:,:nu],cross.T@Z[:,nu]-b[:nu])
            dx=np.r_[dg,-Z[:,nu]-Z[:,:nu]@dg]
            if not np.isfinite(dx).all():raise ValueError("direction")
            for j in range(10):
                alpha=.5**j;t=x+alpha*dx
                try:q=obj.eval(t)
                except ValueError:continue
                q2=q@q
                if q2<=sq+2.e-4*alpha*(b@dx) and q2<sq:
                    accept=True;break
            if accept:break
            eta*=20.
        if not accept:break
        model=f+alpha*(M@dx)
        ratio=(sq-q2)/max(1e-28,sq-model@model)
        x=t;eta=np.clip(eta*(.4 if ratio>.72 and alpha==1 else .85 if alpha>=.5 and ratio>.36 else 1.35 if alpha>=.125 else 3.2),1e-10,300.)
        hist.append([float(q2),alpha,float(eta)])
        if step in (0,4) or (step+1)%10==0:out(step=step+1,ls=alpha,eta=eta,work=obj.eval(x,detail=True))
    return x,hist

def main():
    start=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    raw=Path(cfg["input"]).read_bytes();assert hashlib.sha256(raw).hexdigest()==cfg['sha']
    z=np.load(cfg['input'],allow_pickle=False)
    J,Jp=float(z['J']),float(z['Jp'])
    q=dict(L=J,initial_slope=Jp)
    X,E,V,N=np.split(z['spatial'],4,axis=1)
    k=z['field'][:,0]/J;m=z['field'][:,1]/J**2
    rows=np.column_stack([k,m,X,E,V,-N])
    assert rows.shape==(4096,14) and k.min()>.14
    assert hashlib.sha256(Path(cfg['seed']['input']).read_bytes()).hexdigest()==cfg['seed']['sha']
    rho=Density(q,cfg);c,sym,xp=entry(rows);x=rho.start
    residual=length(xp-rho.j*rows[:,5:8]);out(rim_Xphi_JT=float(residual.max()),symmetry_projection=sym)
    old=np.load(cfg['seed']['input'],allow_pickle=False)
    layers=[];records=[];saved={}
    for j,(nr,na,_) in enumerate(cfg['grids']):
        b=SavedLayer((old[f'radial{j}'],old[f'angular{j}']),nr,na)
        b.coef=old[f'level{j}'][3+cfg['old_order']:]
        assert len(b.coef)==sum(b.sizes)
        layers.append(b)
    family=Family(layers);x=np.r_[x,family.coef]
    for level,d in enumerate(cfg['schedule']):
        cfg.update(d)
        z=[.142,.497,.858] if not level else [.009,.31,.66,.954]
        y=np.unique(np.r_[samples(b.r,z,False),.899965472,.99317883536,.99971])
        a=np.unique(np.r_[samples(b.a,z,True),.16202432,.068955045])
        obj=Grid(cfg,rho,c,[family],y,a)
        out(level=level,start=obj.eval(x,detail=True))
        x,hist=solve(obj,x,cfg['iterations'],cfg['eta'])
        family.unpack(x[obj.nu:])
        train=obj.eval(x,detail=True);del obj
        z=[.001,.054,.298,.611,.779,.944,.999]
        yt=np.unique(np.concatenate([samples(b.r,z,False)]+[v.r[1:-1] for v in layers]))
        at=np.unique(np.concatenate([samples(b.a,z,True)]+[v.a for v in layers]))
        checks=[]
        for ys in np.array_split(yt,6):
            test=Grid(cfg,rho,c,[family],ys,at)
            checks.append(test.eval(x,detail=True));del test
        independent={}
        for k0,v in checks[0].items():
            vv=[one[k0] for one in checks]
            if k0=='n':u=sum(vv)
            elif k0 in ('min_target','area','flow','smallest'):u=min(vv)
            elif k0 in ('cost','rms'):u=max(vv)
            else:u=max(vv)
            independent[k0]=u
        record=dict(level=level,steps=len(hist),train=train,independent=independent,seconds=time.monotonic()-start)
        out(**record);records.append(record)
        saved.update({f'level{j}':np.r_[x[:len(rho.start)],b0.coef] for j,b0 in enumerate(layers)})
        for j,v in enumerate(layers):
            saved[f'radial{j}']=v.r;saved[f'angular{j}']=v.a
        fn=dest/f'released-rim-cap-{level}.npz'
        np.savez_compressed(fn,**saved,w0=rho.w0,weights=np.array(train['weights']),steps=np.array(hist))
        print('JOINT_CAP_ARRAY',hashlib.sha256(fn.read_bytes()).hexdigest(),flush=True)
        (dest/'release-tests.json').write_text(json.dumps(dict(cfg=cfg,records=records),indent=2))
if __name__=='__main__':main()
