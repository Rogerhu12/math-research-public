"""Joint Cartesian shoulders between the four-turn belt and an exact saddle disk family."""
import inspect
import json
import os
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import LinearOperator,lsmr
import four_turn_rim as turns

TAU=2*np.pi
D=6.54
HC=4*D/TAU
R0=.2
EZ=np.array([0.,0.,1.])
dot=lambda x,y:np.sum(x*y,axis=-1)
norm=lambda x:np.linalg.norm(x,axis=-1)


def extend_generator():
    s=inspect.getsource(turns.rim)
    line='q=np.arange(n)*TAU/n;X=q*(4*6.54)/TAU;Y=1.04;out=[]'
    assert s.count(line)==1 and s.count('NN=np.zeros(3);MY=np.zeros(3)')==2
    s=s.replace('def rim(t,n):','def ring(t,X,Y):').replace(line,'out=[]')
    s=s.replace('NN=np.zeros(3);MY=np.zeros(3)','NN=np.zeros(3);MY=np.zeros(3);XX=np.zeros(3)')
    s=s.replace('NN=s*s*curv*N;MY=-c*s*curv*N','NN=s*s*curv*N;MY=-c*s*curv*N;XX=c*c*curv*N')
    s=s.replace('[F,E,T,NN,MY]','[F,E,T,NN,MY,XX]')
    ns=dict(vars(turns));exec(s,ns)
    return ns['ring']
ring=extend_generator()


def substrate(t,s,q,L,H,sweep,par):
    u=s/L
    b=u**3*(10-15*u+6*u*u)
    bp=30*u**2*(1-u)**2/L
    bpp=60*u*(1-u)*(1-2*u)/L**2
    h=.065*np.tanh(s/.065);hp=1-(h/.065)**2;hpp=-2*h*hp/.065**2
    belt=[]
    for i,hv in enumerate(h):
        a=ring(t,q*HC,1.04+hv)
        belt.append([a[0],hp[i]*a[1],HC*a[2],hpp[i]*a[1]+hp[i]**2*a[3],HC*hp[i]*a[4],HC**2*a[5]])
    O=np.asarray(belt).transpose(1,0,2,3)
    v=L-s;ell=.20*np.tanh(v/.20);d1=1-(ell/.20)**2;d2=-2*ell*d1/.20**2
    g=(1-.5*R0*R0)**-.5;gg=.5*R0/(1-.5*R0**2)**2
    r=(R0+g*ell+.5*gg*ell**2)[:,None]
    rs=(-(g+gg*ell)*d1)[:,None,None];rss=(gg*d1*d1+(g+gg*ell)*d2)[:,None,None]
    er=np.column_stack([np.sin(q),-np.cos(q),np.zeros(len(q))])
    et=np.column_stack([np.cos(q),np.sin(q),np.zeros(len(q))])
    cx,cy=er[:,0],er[:,1];x,y=r*cx,r*cy
    a=.65+.12*(1-t if par else t);bb=-.5/a
    def data(x,a):
        f=.5+a*a;B=np.sqrt(1-f*x*x)
        return .5*(x*B+np.arcsin(np.sqrt(f)*x)/np.sqrt(f)),B,-f*x/B
    fx,A,Ax=data(x,a);fy,B,By=data(y,bb)
    zz=np.zeros_like(x);one=np.ones_like(x)
    stack=lambda a,b,c:np.stack(np.broadcast_arrays(a,b,c),axis=-1)
    pos=stack(fx,fy,(a*x*x+bb*y*y)/2)
    px=stack(A,zz,a*x);py=stack(zz,B,bb*y)
    pxx=stack(Ax,zz,a*one);pyy=stack(zz,By,bb*one)
    C=cx[None,:,None];S=cy[None,:,None];rv=r[:,:,None]
    pr=px*C+py*S;pqq=rv**2*(pxx*S*S+pyy*C*C)-rv*pr
    pq=rv*(-px*S+py*C);prq=-px*S+py*C+rv*(pyy-pxx)*S*C
    prr=pxx*C*C+pyy*S*S
    extra=(v-ell)[:,None,None];es=(-1+d1)[:,None,None];ess=-d2[:,None,None]
    I=np.stack([pos+extra*er,pr*rs+es*er,pq+extra*et,prr*rs**2+pr*rss+ess*er,
                prq*rs+es*et,pqq-extra*er])
    def scale(a):return a[:,None,None]
    b,bp,bpp=map(scale,[b,bp,bpp])
    U=np.stack([(1-b)*O[0],(1-b)*O[1]-bp*O[0],(1-b)*O[2],
                (1-b)*O[3]-2*bp*O[1]-bpp*O[0],(1-b)*O[4]-bp*O[2],(1-b)*O[5]])
    V=np.stack([b*I[0],b*I[1]+bp*I[0],b*I[2],b*I[3]+2*bp*I[1]+bpp*I[0],
                b*I[4]+bp*I[2],b*I[5]])
    Z=np.stack([b,bp,0*b,bpp,0*b,0*b])*EZ
    return tuple(z.reshape(6,-1,3) for z in (U,V,Z+np.zeros_like(V)))


def cubic(t):
    t=t[:,None]
    b=np.column_stack([(1-t)**3,3*t**3-6*t*t+4,-3*t**3+3*t*t+3*t+1,t**3])/6
    d=np.column_stack([-3*(1-t)**2,9*t*t-12*t,-9*t*t+6*t+3,3*t*t])/6
    dd=np.column_stack([1-t,3*t-2,1-3*t,t])
    return b,d,dd


class Basis:
    def __init__(self,s,q,L,nr,nm):
        self.L=L;self.s=s;self.q=q;self.n=len(s)*len(q)
        u=s/L;idx=np.minimum((u*nr).astype(int),nr-1);C,Cp,Cpp=cubic(nr*u-idx)
        Cp*=nr/L;Cpp*=(nr/L)**2
        b=64*u**3*(1-u)**3
        bp=192*u*u*(1-u)**2*(1-2*u)/L
        bpp=384*u*(1-u)*(1-5*u+5*u*u)/L**2
        r=[b[:,None]*C,bp[:,None]*C+b[:,None]*Cp,
           bpp[:,None]*C+2*bp[:,None]*Cp+b[:,None]*Cpp]
        self.A=[];self.sizes=[]
        for j in range(3):
            modes=np.arange(1 if j<2 else 2,2*nm+1,2)
            H=np.concatenate([np.cos(q[:,None]*modes),np.sin(q[:,None]*modes)],axis=1)
            Hq=np.concatenate([-np.sin(q[:,None]*modes)*modes,np.cos(q[:,None]*modes)*modes],axis=1)
            Hqq=-H*np.tile(modes,2)**2
            if j==2:
                H=np.column_stack([np.ones(len(q)),H]);Hq=np.column_stack([np.zeros(len(q)),Hq])
                Hqq=np.column_stack([np.zeros(len(q)),Hqq])
            n=H.shape[1];nc=(nr+3)*n;self.sizes.append(nc)
            cols=((idx[:,None,None,None]+np.arange(4)[None,None,:,None])*n+
                  np.arange(n)[None,None,None,:])+np.zeros((1,len(q),1,1),int)
            rows=np.broadcast_to(np.arange(self.n).reshape(len(s),len(q),1,1),cols.shape)
            def mk(rad,ang):
                a=rad[:,None,:,None]*ang[None,:,None,:]
                return sparse.coo_matrix((a.ravel(),(rows.ravel(),cols.ravel())),shape=(self.n,nc)).tocsr()
            self.A.append([mk(r[0],H),mk(r[1],H),mk(r[0],Hq),
                           mk(r[2],H),mk(r[1],Hq),mk(r[0],Hqq)])
        self.off=np.r_[0,np.cumsum(self.sizes)]
    def value(self,c):
        return np.stack([np.column_stack([self.A[j][k]@c[self.off[j]:self.off[j+1]] for j in range(3)])
                         for k in range(6)])
    def adjoint(self,z):
        return np.concatenate([sum(self.A[j][k].T@z[k,:,j] for k in range(6)) for j in range(3)])


def geometry(X):
    P,U,V,UU,UV,VV=X
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    cr=np.cross(U,V);area=norm(cr)
    if min(area)<1e-8:raise ValueError('lost rank')
    N=cr/area[:,None]
    a=1/np.sqrt(E);c=np.sqrt(E)/area;b=-F/E*c
    l,m,n=dot(N,UU),dot(N,UV),dot(N,VV)
    S=np.empty((len(E),2,2))
    S[:,0,0]=l*a*a;S[:,0,1]=S[:,1,0]=a*(l*b+m*c);S[:,1,1]=l*b*b+2*m*b*c+n*c*c
    kk,vr=np.linalg.eigh(S)
    h=a[:,None]*vr[:,0,:]+b[:,None]*vr[:,1,:];v=c[:,None]*vr[:,1,:]
    z=h[:,:,None]**2*UU[:,None]+2*(h*v)[:,:,None]*UV[:,None]+v[:,:,None]**2*VV[:,None]
    Uc=h[:,:,None]*U[:,None]+v[:,:,None]*V[:,None]
    cu=dot(z,U[:,None]);cv=dot(z,V[:,None])
    zu=(G[:,None]*cu-F[:,None]*cv)/area[:,None]**2
    zv=(E[:,None]*cv-F[:,None]*cu)/area[:,None]**2
    grad=np.stack([np.zeros_like(z),-zu[:,:,None]*N[:,None]-2*(kk*h)[:,:,None]*Uc,
                   -zv[:,:,None]*N[:,None]-2*(kk*v)[:,:,None]*Uc,h[:,:,None]**2*N[:,None],
                   2*(h*v)[:,:,None]*N[:,None],v[:,:,None]**2*N[:,None]])
    return E,F,G,area,kk,grad


class Problem:
    def __init__(self,L,H,reversed_disk,shape_weight,ts,s,q,nr,nm,nt):
        self.L=L;self.H=H;self.ts=ts;self.s=s;self.q=q;self.weight=shape_weight
        self.B=Basis(s,q,L,nr,nm);self.nc=self.B.off[-1]+2
        self.time=CubicSpline(np.linspace(0,1,nt),np.eye(nt),axis=0,bc_type='natural')(ts)
        self.surf=[substrate(t,s,q,L,H,0,reversed_disk) for t in ts]
        B,I,Z=self.surf[0];X=B+I+Z*H
        E,F,G,area,_,_=geometry(X)
        self.a=1/np.sqrt(E);self.c=np.sqrt(E)/area;self.b=-F/E*self.c
    def white(self,X):
        return np.stack([X[1]*self.a[:,None],X[1]*self.b[:,None]+X[2]*self.c[:,None]],axis=1)
    def unwhite(self,L):
        X=np.zeros((6,self.B.n,3))
        X[1]=self.a[:,None]*L[:,0]+self.b[:,None]*L[:,1];X[2]=self.c[:,None]*L[:,1]
        return X
    def evaluate(self,x,jac=False):
        coeff=self.time@x;states=[];der=[];curv=[];jacK=[];mats=[]
        for c,(B,I,Z) in zip(coeff,self.surf):
            u=c[-2];co,si=np.cos(u),np.sin(u)
            rot=np.array([[co,-si,0],[si,co,0],[0,0,1]])
            I=I@rot.T;P=B+I+(self.H+c[-1])*Z+self.B.value(c[:-2])
            E,F,G,area,K,D=geometry(P)
            curv.append(K);states.append(P);mats.append(self.white(P))
            der.append((np.cross(EZ,I),Z))
            active=(abs(K)>1.)
            jacK.append(D*(self.weight*np.sign(K)*active)[None,:,:,None])
        A0=mats[0];allr=[];rot=[];proj=[]
        for A in mats[1:]:
            prod=A.transpose(0,2,1)@A0
            uu,_,vv=np.linalg.svd(prod)
            uu[:,:,-1]*=np.sign(np.linalg.det(uu@vv))[:,None]
            O=uu@vv;B=A0@O.transpose(0,2,1);z=A-B
            cov=B.transpose(0,2,1)@B
            M=(np.trace(cov,axis1=1,axis2=2)[:,None,None]*np.eye(3)-cov)
            proj.append((B,np.linalg.inv(M)));rot.append(O)
            allr.append(z)
        rr=np.stack(allr)
        kc=self.weight*np.maximum(abs(np.asarray(curv))-1.,0.)
        return rr,kc,states,(der,rot,proj,jacK)
    def fwdjet(self,dx,der):
        return [self.B.value(c[:-2])+c[-2]*d[0]+c[-1]*d[1] for c,d in zip(self.time@dx,der)]
    def adjjet(self,z,der):
        return self.time.T@np.array([np.r_[self.B.adjoint(v),np.sum(v*a),np.sum(v*b)] for v,(a,b) in zip(z,der)])
    @staticmethod
    def project(z,p):
        B,M=p;rhs=np.sum(np.cross(B,z),axis=1)
        w=np.einsum('nij,nj->ni',M,rhs)
        return z-np.cross(w[:,None],B)
    def fit(self,x,nit):
        history=[];lm=.06
        for step in range(nit):
            r,ck,P,(der,rot,proj,jk)=self.evaluate(x,True)
            wt=(1+np.minimum(4.,norm(r)/(np.sqrt(np.mean(r*r))+1.e-9))**.55)[:,:,:,None]
            def mv(dx):
                Z=self.fwdjet(dx.reshape(x.shape),der);a=[self.white(z) for z in Z]
                g=np.stack([self.project(v-a[0]@o.transpose(0,2,1),p) for v,o,p in zip(a[1:],rot,proj)])
                c=np.stack([np.einsum('snc,snkc->nk',z,j) for z,j in zip(Z,jk)])
                return np.r_[(wt*g).ravel(),c.ravel()]
            def av(v):
                g=v[:r.size].reshape(r.shape)*wt;c=v[r.size:].reshape(ck.shape)
                vs=[np.zeros_like(r[0]) for _ in P]
                for i,(h,o,p) in enumerate(zip(g,rot,proj)):
                    z=self.project(h,p);vs[i+1]+=z;vs[0]-=z@o
                js=[self.unwhite(h)+np.einsum('nk,snkc->snc',k,j) for h,k,j in zip(vs,c,jk)]
                return self.adjjet(js,der).ravel()
            n=x.size
            op=LinearOperator((r.size+ck.size,n),matvec=mv,rmatvec=av,dtype=float)
            rhs=-np.r_[(wt*r).ravel(),ck.ravel()]
            it=lsmr(op,rhs,damp=lm,atol=5e-6,btol=5e-6,maxiter=80+4*step)
            dx=it[0].reshape(x.shape)
            merit=lambda z,c:np.mean(z*z)+.035*np.sqrt(np.mean(z**4))+np.sum(c*c)/z.size
            initial=merit(r,ck);best=initial;save=x;sel=0.
            for a in (1.,.5,.25,.125,.0625,.03125):
                trial=x+a*dx
                try:rr,k,PP,_=self.evaluate(trial)
                except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
                # Bound actual changes of both material tangents, not coefficients.
                d=max(float(np.max(norm(z[1]-zz[1])/(.1+norm(zz[1])))) for z,zz in zip(PP,P))
                dq=max(float(np.max(norm(z[2]-zz[2])/(.02+norm(zz[2])))) for z,zz in zip(PP,P))
                val=merit(rr,k)
                if d<.38 and dq<.38 and val<best:best=val;save=trial;sel=a
            x=save;history.append([step,float(initial),float(best),float(np.max(abs(r))),sel,lm,int(it[2])])
            lm=max(.0008,.76*lm) if sel>=.25 else min(1.,lm*1.8)
        return x,history
    def check(self,x):
        rr,ck,ss,_=self.evaluate(x)
        metrics=[];ks=[];areas=[];rads=[];gaps=[]
        for X in ss:
            E,F,G,a,k,_=geometry(X);metrics.append(np.stack([E,F,G]))
            ks.append(float(abs(k).max()));rads.append(float(norm(X[0]).max()));areas.append(float(a.min()))
            shape=X[0].reshape(len(self.s),len(self.q),3)
            sym=np.roll(shape,len(self.q)//2,axis=1)*np.array([-1,-1,1])
            gaps.append(float(norm(shape-sym).max()))
        met=np.array(metrics);E,F,G=met[0]
        err=abs((met-met[:1])/np.stack([E,np.sqrt(E*G),G])[None])
        z=err.reshape(len(ss),3,len(self.s),len(self.q))
        return dict(rows=np.max(z,axis=(0,2,3)).tolist(),phase=np.max(z,axis=(2,3)).tolist(),
                    boundary=[np.max(z[:,:,i],axis=(0,2)).tolist() for i in [0,-1]],
                    peak=list(map(int,np.unravel_index(np.argmax(z),z.shape))),
                    curv=ks,initial_radius=rads[0],peak_radius=max(rads),min_area=min(areas),
                    halfturn=max(gaps),so3_residual=float(np.max(abs(rr))))


def main():
    tag=os.environ['SADDLE_JOIN']
    L,H,rev,weight={'short_forward':(4.8,3.0,0,.11),'short_reverse':(4.8,3.0,1,.11),
                    'wide_forward':(5.6,3.45,0,.20),'wide_reverse':(5.6,3.45,1,.20)}[tag]
    nr,nm,nt=6,3,5;x=None;saved={};logs=[]
    # Calibrate the literal source against the original public rim at all material times.
    for t in np.linspace(0,1,9):
        q=np.arange(48)*TAU/48
        err=max(abs(ring(t,q*HC,1.04)[:5]-turns.rim(t,48)).ravel())
        assert err<1e-12,err
    for lev,(ny,nq,ntime,nit) in enumerate([(13,32,5,9),(19,48,9,13)]):
        s=np.linspace(0,L,ny);q=np.arange(nq)*TAU/nq
        p=Problem(L,H,rev,weight,np.linspace(0,1,ntime),s,q,nr,nm,nt)
        if x is None:x=np.zeros((nt,p.nc))
        x,hist=p.fit(x,nit)
        fine=Problem(L,H,rev,weight,np.linspace(0,1,2*ntime-1),
                     np.linspace(0,L,2*ny-1),np.arange(2*nq)*TAU/(2*nq),nr,nm,nt)
        out=fine.check(x);out.update(level=lev,L=L,H=H,reversed_disk=rev,curvature_weight=weight)
        print('SADDLE_JOIN_RETURN',json.dumps(out,allow_nan=False),flush=True)
        out['history']=hist;logs.append(out);saved['x'+str(lev)]=x.copy()
        np.savez_compressed('saddle_join.npz',**saved)
        Path('saddle_join.json').write_text(json.dumps(logs,allow_nan=False)+'\n')
if __name__=='__main__':main()
