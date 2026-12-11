"""Joined wide saddle ports, one moving metric, and sampled two-sided rolling gaps."""
import inspect
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import LinearOperator, lsmr
from scipy.spatial import cKDTree
import physical_word as old

K0=1/36
R0=1.2
TAU=2*np.pi
J=np.array([[0.,-1,0],[1.,0,0],[0,0,-1.]])
EZ=np.array([0.,0.,1.])
dot=old.dot
norm=old.norm


def smooth_tangent_extension(t,s,q,h,hp,hpp):
    mesh=96
    ang=TAU*np.arange(mesh)/mesh
    E=old.ring(t,old.HC*ang,1.04)[1]
    A=np.fft.fft(E,axis=0)/mesh
    n=np.fft.fftfreq(mesh,1/mesh)
    # Resolve the broad tangent direction independently of the sharp curvature taper.
    A*=np.maximum(0,1-(abs(n)/10)**2)[:,None]**3
    exp=np.exp(1j*q[:,None]*n)
    C,Cq,Cqq=[np.real(exp@((1j*n[:,None])**r*A)) for r in range(3)]
    def mul(v,T):return v[:,None,None]*T[None]
    return np.stack([mul(s-h,C),mul(1-hp,C),mul(s-h,Cq),
                     mul(-hpp,C),mul(1-hp,Cq),mul(s-h,Cqq)])


def make_base():
    s=inspect.getsource(old.substrate)
    for before,after in [
        ('.065*np.tanh(s/.065)', '.12*np.tanh(s/.12)'),
        ('(h/.065)**2','(h/.12)**2'),
        ('/ .065**2','/ .12**2'),
        ('/.065**2','/.12**2'),
        ('O=np.asarray(belt).transpose(1,0,2,3)',
         'O=np.asarray(belt).transpose(1,0,2,3)+smooth_tangent_extension(t,s,q,h,hp,hpp)'),
        ('1-.5*R0*R0','1-K0*R0*R0'),
        ('.5*R0/(1-.5*R0**2)**2','K0*R0/(1-K0*R0**2)**2'),
        ('a=.65+.12*(1-t if par else t);bb=-.5/a',
         'a=1/8+(2/9-1/8)*t;bb=-K0/a'),
        ('f=.5+a*a','f=K0+a*a')]:
        if before=='/ .065**2':continue
        assert s.count(before)==1,before
        s=s.replace(before,after)
    ns=dict(vars(old))
    ns.update(R0=R0,K0=K0,smooth_tangent_extension=smooth_tangent_extension)
    exec(s,ns)
    return ns['substrate']
substrate=make_base()


def normal(U,V):
    z=np.cross(U,V)
    area=norm(z)
    if area.min()<1e-8:raise ValueError('singular shoulder')
    return z/area[:,None],area


def hard(t,nq):
    ang=TAU*np.arange(nq)/nq
    belt=[old.ring(t,old.HC*ang,Y) for Y in np.linspace(-1.04,1.04,5)]
    P=np.concatenate([b[0] for b in belt])
    N=np.concatenate([normal(b[2],b[1])[0] for b in belt])
    r,theta=np.meshgrid(np.linspace(0,R0,8),ang,indexing='ij')
    x,y=(r*np.cos(theta)).ravel(),(r*np.sin(theta)).ravel()
    a=1/8+(2/9-1/8)*t;b=-K0/a
    def coord(v,m):
        d=K0+m*m
        A=np.sqrt(1-d*v*v)
        return (v*A+np.arcsin(np.sqrt(d)*v)/np.sqrt(d))/2,A
    u,A=coord(x,a);v,B=coord(y,b)
    cap=np.column_stack([u,v,(a*x*x+b*y*y)/2])
    nc=np.column_stack([-a*x*B,-b*y*A,A*B])
    return P,N,cap,nc/norm(nc)[:,None]


class Rolling:
    def __init__(self,X,cloud,t,rot,tau):
        self.X=X;self.N,self.area=normal(X[1],X[2]);self.tau=tau
        pb,nb,pc,nc=cloud
        C=pc@rot.T
        self.dC=np.cross(EZ,C)
        C=C+(4.35+.77*t)*EZ
        nc=nc@rot.T
        self.dN=np.cross(EZ,nc)
        P=np.concatenate([X[0],X[0]@J.T,C,C@J.T,pb])
        N=np.concatenate([self.N,self.N@J.T,nc,nc@J.T,nb])
        self.n,self.m=len(X[0]),len(C);self.total=len(P)
        tree=cKDTree(P)
        orders=[];directions=[];gaps=[]
        for sg in (-1,1):
            Y=P+sg*tau*N
            dist,idx=tree.query(Y,k=1,workers=1)
            active=np.flatnonzero(dist<tau-1.e-10)
            n=idx[active]
            wd=(P[n]-Y[active])/np.maximum(dist[active,None],1.e-12)
            orders.append(np.column_stack([active,n,np.full(len(n),sg)]))
            directions.append(wd)
            gaps.extend(tau-dist[active])
        self.idx=np.concatenate(orders);self.w=np.concatenate(directions);self.g=np.array(gaps)

    def fwd(self,Z,angle):
        U,V=self.X[1],self.X[2]
        D=np.cross(Z[1],V)+np.cross(U,Z[2])
        D=(D-self.N*dot(self.N,D)[:,None])/self.area[:,None]
        c,n=self.dC*angle,self.dN*angle
        tail=np.zeros((self.total-2*(self.n+self.m),3))
        dP=np.concatenate([Z[0],Z[0]@J.T,c,c@J.T,tail])
        dN=np.concatenate([D,D@J.T,n,n@J.T,tail])
        p,q,sg=self.idx.T
        return dot(self.w,dP[p]+(sg*self.tau)[:,None]*dN[p]-dP[q])

    def adj(self,h):
        n,m=self.n,self.m
        gP=np.zeros((self.total,3));gN=np.zeros_like(gP)
        p,q,sg=self.idx.T
        v=h[:,None]*self.w
        np.add.at(gP,p,v);np.add.at(gP,q,-v)
        np.add.at(gN,p,(sg*self.tau)[:,None]*v)
        cp=gP[2*n:2*n+m]+gP[2*n+m:2*n+2*m]@J
        cn=gN[2*n:2*n+m]+gN[2*n+m:2*n+2*m]@J
        a=np.sum(cp*self.dC)+np.sum(cn*self.dN)
        z=np.zeros_like(self.X);z[0]=gP[:n]+gP[n:2*n]@J
        D=gN[:n]+gN[n:2*n]@J;D=(D-self.N*dot(D,self.N)[:,None])/self.area[:,None]
        z[1]=np.cross(self.X[2],D);z[2]=np.cross(D,self.X[1])
        return z,a


def tr(A):return A.swapaxes(-1,-2)


def phi(A):
    H=np.tril(A)
    H[...,0,0]*=.5;H[...,1,1]*=.5
    return H


class Problem:
    def __init__(self,L,nr,nm,nt,ts,s,q,wroll,wcurv):
        self.L=L;self.s=s;self.q=q;self.ts=ts;self.wr=wroll;self.wc=wcurv
        self.B=old.Basis(s,q,L,nr,nm)
        self.time=CubicSpline(np.linspace(0,1,nt),np.eye(nt),axis=0,bc_type='natural')(ts)
        self.surf=[substrate(t,s,q,L,4.35+.77*t,0,0) for t in ts]
        self.hard=[hard(t,len(q)) for t in ts]
        self.nc=self.B.off[-1]+1

    def state(self,x):
        X=[];angles=[];roll=[];K=[];Kj=[]
        for i,(c,(B,I,Z)) in enumerate(zip(self.time@x,self.surf)):
            a=c[-1];co,si=np.cos(a),np.sin(a)
            rot=np.array([[co,-si,0],[si,co,0],[0,0,1]])
            I=I@rot.T
            F=B+I+(4.35+.77*self.ts[i])*Z+self.B.value(c[:-1])
            E,Fc,G,area,k,D=old.geometry(F)
            X.append(F);angles.append(np.cross(EZ,I))
            roll.append(Rolling(F,self.hard[i],self.ts[i],rot,1.))
            K.append(k);Kj.append(self.wc*(np.sign(k)*(abs(k)>1.))[None,:,:,None]*D)
        X=np.stack(X);A=X[:,1:3].transpose(0,2,1,3)
        G=A@tr(A);C=np.linalg.inv(np.linalg.cholesky(G.mean(axis=0)))
        L=C@G@tr(C)
        R=L-np.eye(2)
        k=self.wc*np.maximum(abs(np.stack(K))-1.,0.)
        lengths=norm(X[0,0]);r0=np.maximum(lengths-4.981,0.)
        rj=(lengths>4.981)[:,None]*X[0,0]/np.maximum(lengths[:,None],1.e-14)
        scale=.8
        sr=np.concatenate([self.wr*z.g for z in roll])
        return dict(X=X,A=A,G=G,L=L,C=C,R=R,K=np.array(K),k=k,Kj=Kj,angles=angles,
                    roll=roll,r0=scale*r0,rj=scale*rj,sr=sr)

    def op(self,x,D):
        R,k,r0,sr=D['R'],D['k'],D['r0'],D['sr']
        A,C,L=D['A'],D['C'],D['L'];T=len(A)
        weights=np.clip(1+np.sqrt(abs(R)/(np.sqrt(np.mean(R**2))+1.e-8)),1,3)
        sizes=np.cumsum([R.size,k.size,r0.size,sr.size])
        def mv(v):
            c=self.time@v.reshape(x.shape)
            Z=np.stack([self.B.value(p[:-1])+p[-1]*a for p,a in zip(c,D['angles'])])
            da=Z[:,1:3].transpose(0,2,1,3)
            dg=da@tr(A)+A@tr(da);H=C@dg@tr(C);p=phi(H.mean(axis=0))
            dr=H-p@L-L@tr(p)
            dk=np.stack([np.einsum('snc,snkc->nk',y,j) for y,j in zip(Z,D['Kj'])])
            ds=np.concatenate([self.wr*z.fwd(y,v[-1]) for y,v,z in zip(Z,c,D['roll'])])
            return np.r_[(dr*weights).ravel(),dk.ravel(),dot(D['rj'],Z[0,0]),ds]
        def av(v):
            h=v[:sizes[0]].reshape(R.shape)*weights
            h=.5*(h+tr(h))
            # Adjoint of the actual mean-metric Cholesky derivative.
            raw=-2*(h@L).sum(axis=0)
            c=np.zeros_like(raw)
            c[:,0,0]=.5*raw[:,0,0];c[:,1,1]=.5*raw[:,1,1]
            c[:,0,1]=c[:,1,0]=.5*raw[:,1,0]
            gg=tr(C)@(h+c/T)@C
            aa=2*gg@A
            z=np.zeros_like(D['X']);z[:,1:3]=aa.transpose(0,2,1,3)
            arg=v[sizes[0]:sizes[1]].reshape(k.shape)
            for i,j in enumerate(D['Kj']):z[i]+=np.einsum('nk,snkc->snc',arg[i],j)
            z[0,0]+=v[sizes[1]:sizes[2],None]*D['rj']
            rem=v[sizes[2]:];p=0;ext=[]
            for i,rc in enumerate(D['roll']):
                l=len(rc.g);zz,a=rc.adj(self.wr*rem[p:p+l]);p+=l;z[i]+=zz;ext.append(a)
            v=np.stack([np.r_[self.B.adjoint(zz),np.sum(zz*a)+g] for zz,a,g in zip(z,D['angles'],ext)])
            return (self.time.T@v).ravel()
        op=LinearOperator((sizes[-1],x.size),matvec=mv,rmatvec=av,dtype=float)
        return op,np.r_[(weights*R).ravel(),k.ravel(),r0.ravel(),sr]

    @staticmethod
    def merit(D):
        R=D['R']
        return (np.sum(R**2)+.15*np.sqrt(np.mean(R**4))*R.size+
                np.sum(D['k']**2)+np.sum(D['sr']**2)+np.sum(D['r0']**2))/R.size

    def fit(self,x,nit):
        rec=[];lm=.08
        for i in range(nit):
            D=self.state(x);op,res=self.op(x,D)
            if i==0:
                rng=np.random.default_rng(715)
                a=rng.normal(size=x.size);b=rng.normal(size=op.shape[0])
                l=np.dot(op@a,b);r=np.dot(a,op.rmatvec(b))
                print('ADJOINT_DEFECT',abs(l-r)/(1+abs(r)+abs(l)),flush=True)
                assert abs(l-r)<1.e-7*(1+abs(l)+abs(r))
            sol=lsmr(op,-res,damp=lm,maxiter=65+3*i,atol=5e-6,btol=5e-6)
            v=sol[0].reshape(x.shape);initial=self.merit(D);best=initial;pick=0.
            for h in (1.,.5,.25,.125,.0625,.03125,.015625):
                try:N=self.state(x+h*v)
                except (ValueError,np.linalg.LinAlgError):continue
                change=norm(N['A']-D['A'])/(.12+norm(D['A']))
                if change.max()>.45:continue
                score=self.merit(N)
                if score<best:best=score;pick=h
            x=x+pick*v
            rec.append([i,float(initial),float(best),pick,lm,int(sol[2])])
            lm=max(.002,lm*.76) if pick>=.125 else min(1.5,1.6*lm)
        return x,rec

    def check(self,x):
        D=self.state(x);G=D['G'];E=G[0,:,0,0];Q=G[0,:,1,1];f=np.sqrt(E*Q)
        ref=np.stack([E,f,f,Q],axis=-1).reshape(len(E),2,2)
        err=abs((G-G[:1])/ref[None])
        Y=D['X'][:,0];r=norm(Y)
        gaps=[z.g.max(initial=0.) for z in D['roll']]
        return dict(rows=[float(err[:,:,0,0].max()),float(err[:,:,0,1].max()),float(err[:,:,1,1].max())],
                    phase=err.reshape(len(G),-1).max(axis=-1).tolist(),curv=abs(D['K']).max(axis=(1,2)).tolist(),
                    rolling_debt=list(map(float,gaps)),initial_radius=float(r[0].max()),terminal_height=5.12,
                    min_relative_eigen=float(np.linalg.eigvalsh(D['L']).min()),
                    mean_metric_error=float(abs(D['R']).max()),
                    boundary=err.reshape(len(G),len(self.s),len(self.q),2,2)[:,[0,-1]].max(axis=(0,2,3,4)).tolist())


def main():
    tag=os.environ['WIDE_SADDLES']
    L,wr,wc={'short':(5.2,.42,.26),'long':(6.4,.42,.26),
             'short_metric':(5.2,.16,.12),'long_metric':(6.4,.16,.12)}[tag]
    x=None;out=[];arrays={}
    for lev,(ns,nq,tt,steps) in enumerate([(13,32,5,10),(19,48,9,14)]):
        def make(ns,nq,tt):return Problem(L,7,4,5,np.linspace(0,1,tt),
                                          np.linspace(0,L,ns),TAU*np.arange(nq)/nq,wr,wc)
        p=make(ns,nq,tt)
        if x is None:x=np.zeros((5,p.nc))
        x,hist=p.fit(x,steps)
        a=make(2*ns-1,2*nq,2*tt-1).check(x);a.update(L=L,level=lev,roll_weight=wr,curv_weight=wc)
        print('WIDE_SADDLE_RETURN',json.dumps(a,allow_nan=False),flush=True)
        a['iterations']=hist;out.append(a);arrays['controls'+str(lev)]=x.copy()
        np.savez_compressed('wide_saddles.npz',**arrays)
        Path('wide_saddles.json').write_text(json.dumps(out,allow_nan=False)+'\n')
if __name__=='__main__':main()
