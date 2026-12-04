"""Select both physical mirror curves and the complete polar donor with their world radius and normal balls."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree

TAU=2*np.pi
PORT=np.array([[1.6221782916025782,.2999988224539288,.0050221730450031,.017942316476684116],
               [.4695464905081128,.29879991231655606,.1607086394642047,.579139677116589]])

def tangent(a):return np.stack((np.sin(a),np.cos(a)),axis=-1)
def normal(a):return np.stack((np.cos(a),-np.sin(a)),axis=-1)

def elliptic(angle,h):
    y=angle[...,None]*(EG+1)/2
    return angle*(np.sqrt(1-(h*np.sin(y))**2)@EW)/2
EG,EW=np.polynomial.legendre.leggauss(20)

def right(cap,flip):
    b,q,h,H=cap;S=b/h;alpha=h*q
    a=np.array([S*elliptic(alpha,h),H-b+b*np.cos(alpha),-np.arccos(h*np.sin(alpha)),
                -h*np.cos(alpha)/(S*np.sqrt(1-(h*np.sin(alpha))**2))])
    c=np.array([b*np.sin(q),H-b+b*np.cos(q),q-np.pi/2,-1/b])
    return np.array([c,a] if flip else [a,c])

def disk(c,rad,u,flip):
    b,q,h,H=c;beta=h*q*rad
    eta=np.arcsin(np.sin(beta)*np.cos(u))
    psi=np.arctan(np.tan(beta)*np.sin(u))/h
    dy=np.sqrt(1-(h*np.sin(eta))**2)
    X=np.stack((b/h*elliptic(eta,h),b*np.cos(eta)*np.sin(psi),H-b+b*np.cos(eta)*np.cos(psi)),-1)
    N=np.stack((h*np.sin(eta),dy*np.sin(psi),dy*np.cos(psi)),-1)
    if flip:X=X[:,[1,0,2]];N=N[:,[1,0,2]]
    return X,N

class Pair:
    def __init__(self,o,spec,hard,flip,left=PORT):
        self.o=o;self.left=left;self.flip=flip
        spans,n,order,capn,capu=spec
        self.knots=np.r_[np.zeros(3),np.linspace(0,1,spans+1),np.ones(3)]
        self.nc=len(self.knots)-4;self.free=self.nc-4;self.dim=5+2*self.free
        self.x=np.unique(np.r_[np.linspace(0,1,n),np.linspace(0,1,spans+1)])
        G,W=np.polynomial.legendre.leggauss(order)
        a=self.x[:-1,None];length=np.diff(self.x)[:,None];nodes=a+(1+G)*length/2
        B=BSpline(self.knots,np.eye(self.nc),3)
        self.B=B(self.x);self.dB=B(self.x,1)
        self.quad=B(nodes);self.w=length*W/2
        self.fact=3/(self.knots[4:self.nc+3]-self.knots[1:self.nc])
        self.rx,self.u=np.meshgrid(np.unique(np.r_[0.,np.arange(1,capn+1)/capn]),TAU*(np.arange(capu)+.371)/capu,indexing='ij')
        self.rx=self.rx.ravel();self.u=self.u.ravel()
        self.hard=hard;self.r=o['reach'];self.roof=5*self.r
    def initial(self,raw):
        c=np.array(raw[:5]);L=c[4];rec=right(c[:4],self.flip)
        z=np.linspace(0,1,self.nc)[2:-2]
        # Independent interior headings may overshoot either endpoint and may reverse height.
        offsets=np.asarray(raw[5:7]);bend=np.sin(np.pi*z)
        return np.r_[c,*[(1-z)*self.left[j,2]+z*rec[j,2]+bend*offsets[j] for j in range(2)]]
    def state(self,p):
        b,q,h,H,L=p[:5];R=right(p[:4],self.flip)
        dt=(self.knots[4]-self.knots[3])/3
        c=np.column_stack((self.left[:,2],self.left[:,2]+L*dt*self.left[:,3],
                          p[5:].reshape(2,self.free),R[:,2]-L*dt*R[:,3],R[:,2]))
        heads=c@self.B.T;T=tangent(heads);N=normal(heads)
        inside=tangent(np.einsum('ngc,ac->ang',self.quad,c))
        dX=L*np.einsum('ng,angj->anj',self.w,inside)
        X=self.left[:,None,:2]+np.concatenate((np.zeros((2,1,2)),dX.cumsum(axis=1)),axis=1)
        K=(c@self.dB.T)/L;kc=np.diff(c,axis=1)*self.fact/L
        shell=np.sqrt(np.sum(X*X,axis=-1))
        support=np.sum(X*N,axis=-1)
        cap_safe=np.array([self.r+.002-b*np.cos(h*q)/np.sqrt(1-(h*np.sin(h*q))**2),
           .30+2*self.r+.002-(H-b+b*np.cos(h*q)*np.cos(q)),
           H-self.roof+.001,
           (b*q)**2+(H-b+b*np.cos(h*q))**2-(self.roof-.001)**2])
        return dict(c=c,T=T,N=N,X=X,K=K,kc=kc,shell=shell,support=support,end=(X[:,-1]-R[:,:2]).ravel(),hard=cap_safe,tip=R)
    def cloud(self,p,d):
        def lift(A,i):
            Y=np.zeros((len(A),3),dtype=A.dtype);Y[:,i]=A[:,0];Y[:,2]=A[:,1];return Y
        cx,cn=disk(p[:4],self.rx,self.u,self.flip)
        X=[];N=[];part=[]
        for i in range(2):
            for sign in (1,-1):
                v=np.ones(3);v[i]=sign
                X.append(lift(d['X'][i],i)*v);N.append(lift(d['N'][i],i)*v)
                part.extend([i]*len(X[-1]))
        X.extend((cx,self.hard[0]));N.extend((cn,self.hard[1]));part.extend([2]*len(cx)+[3]*len(self.hard[0]))
        X=np.vstack(X);N=np.vstack(N);ref=np.array([1.,1.,-1.])
        return np.vstack((X,X*ref)),np.vstack((N,N*ref)),np.tile(part,2)
    def contact_set(self,X,N,part):
        tree=cKDTree(X);sel=[];report=[]
        for s in (-1,1):
            dd,j=tree.query(X+s*self.r*N,k=10);idx=np.broadcast_to(np.arange(len(X))[:,None],j.shape)
            chord=np.linalg.norm(X[j]-X[idx],axis=2)
            raw=self.r-dd
            for key,m in [('axes',(part[idx]<2)|(part[j]<2)),('hard',(part[idx]>=2)&(part[j]>=2))]:
                good=m&(chord>1e-6)
                r=np.where(good,raw,-np.inf);flat=np.argmax(r);i0,j0=np.unravel_index(flat,r.shape)
                if np.isfinite(r[i0,j0]):
                    report.append(dict(sign=s,group=key,penetration=float(r[i0,j0]),i=int(i0),j=int(j[i0,j0]),chord=float(chord[i0,j0])))
                if key=='axes':
                    # Angles from both mirrors, both contact orders and each source block participate.
                    row=np.where(good&(chord>.025),raw,-np.inf)
                    jrow=np.argmax(row,axis=1);worst=row[np.arange(len(X)),jrow]
                    for m0 in range(4):
                        ids=np.where((part==m0)&np.isfinite(worst))[0]
                        for ii in ids[np.argsort(-worst[ids])[:self.o['contact_rows']]]:
                            sel.append((int(ii),int(j[ii,jrow[ii]]),s))
        return sel,report
    def values(self,p,active,soft):
        z=self.state(p);X,N,_=self.cloud(p,z)
        a,b,s=active.T;delta=X[b]-X[a]
        # Squared two-sided ball slack, in units of distance at a grazing contact.
        balls=(2*self.r*s*np.sum(delta*N[a],axis=1)-np.sum(delta**2,axis=1))/(2*self.r)
        groups=[np.r_[z['kc'].ravel()*self.r-1,-z['kc'].ravel()*self.r-1],
                np.r_[z['shell'].ravel()-self.roof,.05-z['X'][:,:,0].ravel(),z['hard']],balls]
        if soft:groups.append((self.r-z['support']).ravel())
        return z['end'],groups
    def read(self,p):
        d=self.state(p);X,N,part=self.cloud(p,d);a,c=self.contact_set(X,N,part)
        return dict(parameters=p[:5].tolist(),end_residual=d['end'].tolist(),absolute_position_error=float(abs(d['end']).max()),
           curvature_control=float(abs(d['kc']).max()),measured_curvature=float(abs(d['K']).max()),roof=float(d['shell'].max()),
           hard_gates=d['hard'].tolist(),support=d['support'].min(axis=1).tolist(),min_horizontal=d['X'][:,:,0].min(axis=1).tolist(),
           min_vertical_speed=d['T'][:,:,1].min(axis=1).tolist(),balls=c),d
    def solve(self,init,soft):
        p=self.initial(init);o=self.o;log=[];trust=1.;best=None
        boxes=np.array(o['bounds']+[[-2.70,1.62]]*(len(p)-5));units=np.array([.17,.16,.11,.13,.23]+[.36]*(len(p)-5))
        weights=np.array([5.,12.,18.]+([.22] if soft else []))
        def merit(e,g):return 180*np.linalg.norm(e,ord=1)+sum(w*max(0.,float(a.max())) for w,a in zip(weights,g))
        for it in range(o['iterations']):
            d=self.state(p);X,N,part=self.cloud(p,d);ac,_=self.contact_set(X,N,part);ac=np.array(ac,int)
            end,gs=self.values(p,ac,soft);val=merit(end,gs)
            if best is None or val<best[0]:best=(val,p.copy())
            eps=1e-23;columns=[]
            for i in range(len(p)):
                v=p.astype(complex);v[i]+=eps*1j
                e,a=self.values(v,ac,soft);columns.append(np.r_[e,*a].imag/eps)
            J=np.asarray(columns).T;m=len(gs);nv=len(p);off=4
            E=np.zeros((4,nv+4+m));E[:,:nv]=J[:4];E[:,nv:nv+4]=-np.eye(4)
            F=E.copy();F[:,:nv]*=-1;M=[E,F];rhs=[-end,end]
            for j,f in enumerate(gs):
                A=np.zeros((len(f),nv+4+m));A[:,:nv]=J[off:off+len(f)];off+=len(f);A[:,nv+4+j]=-1
                M.append(A);rhs.append(-f)
            bounds=list(zip(np.maximum(boxes[:,0]-p,-units*trust),np.minimum(boxes[:,1]-p,units*trust)))+[(0,None)]*(4+m)
            sol=linprog(np.r_[np.zeros(nv),np.full(4,180.),weights],A_ub=np.vstack(M),b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
            if not sol.success:log.append(dict(iteration=it,lp=sol.message));break
            step=sol.x[:nv];wins=[]
            for f in (1.,.65,.36,.16,.07):
                trial=p+f*step
                # The actual nearest contacts may change at every amplitude.
                dd=self.state(trial);XX,NN,pp=self.cloud(trial,dd);aa,_=self.contact_set(XX,NN,pp)
                te,tg=self.values(trial,np.array(aa,int),soft);wins.append((merit(te,tg),f,trial))
            score,f,q=min(wins,key=lambda a:a[0])
            log.append(dict(iteration=it,merit=val,returned=score,step=f,trust=trust,end=float(abs(end).max()),groups=[float(a.max()) for a in gs]))
            if score<val-1e-10:
                p=q;trust=min(1.5,trust*1.18);best=(score,p.copy()) if score<best[0] else best
            else:
                trust*=.40
                if trust<.012:break
        p=best[1];return p,log

def close_positions(pair,p):
    """Independently correct the two physical displacement equations at fixed cap and length."""
    q=p.copy();errors=[];amplitudes=[]
    for step in range(12):
        e=pair.state(q)['end'];errors.append(float(abs(e).max()))
        if errors[-1]<3e-13:break
        J=[]
        for j in range(5,len(p)):
            v=q.astype(complex);v[j]+=1e-23j;J.append(pair.state(v)['end'].imag/1e-23)
        d=np.linalg.lstsq(np.asarray(J).T,-e,rcond=1e-12)[0]
        if np.linalg.norm(d)>1.:break
        trials=[]
        for t in (1.,.65,.35,.15):
            y=q.copy();y[5:]+=t*d;trials.append((np.linalg.norm(pair.state(y)['end']),t,y))
        val,fac,y=min(trials,key=lambda r:r[0])
        if val>=np.linalg.norm(e):break
        q=y;amplitudes.append(fac)
    return q,dict(errors=errors,amplitudes=amplitudes,control_displacement=float(abs(q-p).max()))
