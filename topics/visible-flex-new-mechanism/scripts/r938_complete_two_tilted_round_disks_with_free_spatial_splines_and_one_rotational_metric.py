"""Complete two-tilted-disk annuli with free spatial Fourier splines and one positive rotational reference.
All six position derivatives are analytic. The optimization changes a candidate metric; it is not a fixed-g refinement.
"""
import hashlib,json
import numpy as np
from scipy.interpolate import BPoly,BSpline
from scipy.sparse.linalg import LinearOperator
from scipy.optimize import least_squares

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
def norm(v):return np.linalg.norm(v,axis=-1)
def dot(a,b):return np.sum(a*b,axis=-1)
def plain(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,dict):return {k:plain(a) for k,a in v.items()}
    if isinstance(v,(list,tuple)):return [plain(a) for a in v]
    return v
def info(p):return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def profile(x,val,d,dd=None,ddd=None):
    if dd is None:dd=np.zeros(len(x))
    if ddd is None:ddd=np.zeros(len(x))
    return BPoly.from_derivatives(x,[[val[i],d[i],dd[i],ddd[i]] for i in range(len(x))])
def radial_basis(q,n,w,degree=5):
    knots=np.r_[np.full(degree+1,w),np.linspace(w,1-w,n+2)[1:-1],np.full(degree+1,1-w)]
    total=len(knots)-degree-1
    if total-6!=n:raise ValueError('Unexpected compact spline count')
    sp=BSpline(knots,np.eye(total),degree,extrapolate=False);inside=(q>=w)&(q<=1-w);qc=np.clip(q,w,1-w)
    return [np.where(inside[:,None],sp(qc,nu=j)[:,3:-3],0.) for j in range(3)],knots
def angular_basis(u,kmax):
    out=[]
    for d in range(3):
        cols=[np.ones_like(u) if d==0 else np.zeros_like(u)]
        for k in range(1,kmax+1):
            cols.extend((k**d*np.cos(k*u+d*np.pi/2),k**d*np.sin(k*u+d*np.pi/2)))
        out.append(np.stack(cols,axis=1))
    return out

class Carrier:
    def __init__(self,c):
        self.c=c;w=c['hard_coordinate_width'];L=c['end_radial_rate'];a=c['hard_radius'];h=c['pole_separation']/2
        x=[0,w,.18,.5,.82,1-w,1]
        self.radius=profile(x,[a,a+L*w,c['seed_peak_radius'],c['seed_middle_radius'],c['seed_peak_radius'],a+L*w,a],
                            [L,L,0,0,0,-L,-L])
        self.height=profile([0,w,.5,1-w,1],[h,h,0,-h,-h],[0,0,-c['seed_middle_height_rate'],0,0])
        self.tilt=profile([0,w,1-w,1],[-np.pi/4,-np.pi/4,np.pi/4,np.pi/4],[0,0,0,0])
        phase=c['south_phase']
        self.phase=profile([0,w,1-w,1],[0,0,phase,phase],[0,0,0,0])
        self.nr=c['radial_controls'];self.ng=c['metric_controls'];self.na=2*c['angular_modes']+1
        self.nshape=self.nr*self.na*3;self.size=self.nshape+3*self.ng
        self.center=np.array(c['bounding_center']);self.bound=c['bounding_radius']
    def base(self,q,u):
        r=[self.radius(q,nu=j) for j in range(4)];z=[self.height(q,nu=j) for j in range(4)]
        th=[self.tilt(q,nu=j) for j in range(4)];ph=[self.phase(q,nu=j) for j in range(3)]
        E=np.stack((np.cos(th[0]),np.zeros_like(q),np.sin(th[0])),axis=-1)
        J=np.stack((-np.sin(th[0]),np.zeros_like(q),np.cos(th[0])),axis=-1)
        E1=th[1][:,None]*J;E2=th[2][:,None]*J-th[1][:,None]**2*E
        v=ph[0][:,None]+u[None,:];co=np.cos(v)[...,None];si=np.sin(v)[...,None]
        f=np.array([0.,1.,0.]);er=E[:,None]*co+f*si;et=-E[:,None]*si+f*co
        V=E1[:,None]*co+ph[1][:,None,None]*et
        QQ=E2[:,None]*co-2*ph[1][:,None,None]*E1[:,None]*si+ph[2][:,None,None]*et-ph[1][:,None,None]**2*er
        C=[np.stack((np.zeros_like(q),np.zeros_like(q),a),axis=-1)[:,None] for a in z[:3]]
        W=np.stack((C[0]+r[0][:,None,None]*er,
                    C[1]+r[1][:,None,None]*er+r[0][:,None,None]*V,
                    r[0][:,None,None]*et,
                    C[2]+r[2][:,None,None]*er+2*r[1][:,None,None]*V+r[0][:,None,None]*QQ,
                    r[1][:,None,None]*et+r[0][:,None,None]*(-E1[:,None]*si-ph[1][:,None,None]*er),
                    -r[0][:,None,None]*er))
        a0=z[1]**2+r[1]**2+.5*r[0]**2*th[1]**2
        a1=2*z[1]*z[2]+2*r[1]*r[2]+r[0]*r[1]*th[1]**2+r[0]**2*th[1]*th[2]
        if min(a0)<=0 or min(r[0])<=0:raise ValueError('Degenerate seed radial reference')
        return W,dict(lapse=np.sqrt(a0),radius=r[0],connection=ph[1],
            log_lapse_derivative=a1/(2*a0),radius_ratio=r[1]/r[0],radius_second_ratio=r[2]/r[0])
    def split(self,x):return x[:self.nshape].reshape(self.nr,self.na,3),x[self.nshape:].reshape(self.ng,3)
    def grid(self,q,u):return Grid(self,np.asarray(q),np.asarray(u))
    def initial(self):
        x=np.zeros(self.size);C,G=self.split(x)
        # These new low modes release the spatial reflection of the seed. They are true position changes.
        C[self.nr//2,4,0]=self.c['seed_asymmetry']
        C[max(0,self.nr//2-1),2,2]=-.6*self.c['seed_asymmetry']
        return x
    def caps(self,angles,radial):
        u=2*np.pi*np.arange(angles)/angles;X=[];N=[]
        for side in [0,1]:
            sign=1 if side==0 else -1;phase=0 if side==0 else self.c['south_phase']
            n=np.array([1.,0.,sign])/np.sqrt(2);e=np.array([1.,0.,-sign])/np.sqrt(2);f=np.array([0.,1.,0.])
            C=np.array([0.,0.,sign*self.c['pole_separation']/2])
            for a in radial:
                X.extend(C+a*(e*np.cos(u+phase)[:,None]+f*np.sin(u+phase)[:,None]));N.extend(np.broadcast_to(n,(len(u),3)))
        return np.asarray(X),np.asarray(N)

class Grid:
    def __init__(self,model,q,u):
        self.model=model;self.q=q;self.u=u;self.shape=(len(q),len(u));self.n=len(q)*len(u)
        self.R,self.knots=radial_basis(q,model.nr,model.c['hard_coordinate_width'])
        self.S,self.metric_knots=radial_basis(q,model.ng,model.c['hard_coordinate_width'])
        self.U=angular_basis(u,model.c['angular_modes'])
        W,base=model.base(q,u);self.W0=W.reshape(6,self.n,3)
        self.base={k:np.broadcast_to(v[:,None],self.shape).ravel() for k,v in base.items()}
        cr=np.cross(self.W0[1],self.W0[2]);self.area0=norm(cr);self.normal0=cr/np.maximum(self.area0[:,None],1e-15)
    def geometry(self,C):
        return np.stack([np.einsum('ir,rkc,jk->ijc',self.R[a],C,self.U[b],optimize=True).reshape(self.n,3) for a,b in ORD])
    def geometry_adjoint(self,A):
        z=np.zeros((self.model.nr,self.model.na,3))
        for k,(a,b) in enumerate(ORD):
            z+=np.einsum('ir,ijc,jk->rkc',self.R[a],A[k].reshape(*self.shape,3),self.U[b],optimize=True)
        return z
    def metric(self,G):
        return np.stack([np.broadcast_to((B@G)[:,None,:],(*self.shape,3)).reshape(self.n,3) for B in self.S])
    def metric_adjoint(self,A):
        return sum(self.S[j].T@A[j].reshape(*self.shape,3).sum(axis=1) for j in range(3))
    def state(self,x):
        C,G=self.model.split(x);W=self.W0+self.geometry(C);v=self.metric(G)
        lam=self.base['lapse']*np.exp(v[0,:,0]);p=self.base['radius']*np.exp(v[0,:,1]);a=self.base['connection']+v[0,:,2]
        U=(W[1]-a[:,None]*W[2])/lam[:,None];V=W[2]/p[:,None]
        cross=np.cross(W[1],W[2]);area=norm(cross);N=cross/np.maximum(area[:,None],1e-14)
        I=np.empty((self.n,2,2));I[:,0,0]=dot(W[1],W[1]);I[:,0,1]=I[:,1,0]=dot(W[1],W[2]);I[:,1,1]=dot(W[2],W[2])
        # Negative sign makes the outward convex principal curvatures positive.
        II=-np.stack((dot(N,W[3]),dot(N,W[4]),dot(N,W[4]),dot(N,W[5])),axis=1).reshape(self.n,2,2)
        floor=1e-12*np.eye(2)[None]
        Cinv=np.linalg.inv(np.linalg.cholesky(I+floor));J=np.einsum('nai,nij,nbj->nab',Cinv,II,Cinv)
        k,Y=np.linalg.eigh(J);ev=np.einsum('nia,naj->nij',Cinv.swapaxes(1,2),Y)
        f=self.base['radius_ratio']+v[1,:,1];dl=self.base['log_lapse_derivative']+v[1,:,0]
        h=self.base['radius_second_ratio']+2*self.base['radius_ratio']*v[1,:,1]+v[2,:,1]+v[1,:,1]**2
        K=-(h-f*dl)/lam**2
        return dict(W=W,g=v,lam=lam,p=p,a=a,U=U,V=V,N=N,area=area,I=I,k=k,ev=ev,K=K,f=f,dl=dl)
    def summary(self,x):
        s=self.state(x);U,V=s['U'],s['V'];A=dot(U,U);F=dot(U,V);G=dot(V,V)
        e=np.linalg.eigvalsh(np.stack((A,F,F,G),axis=1).reshape(self.n,2,2))
        idx=np.unravel_index(np.abs(e-1).argmax(),e.shape);j=idx[0]
        kidx=np.unravel_index(np.abs(s['k']).argmax(),s['k'].shape)
        return dict(maximum_relative_metric_error=float(abs(e-1).max()),rms_metric_error=float(np.sqrt(np.mean((e-1)**2))),
            metric_eigenvalue_range=[float(e.min()),float(e.max())],metric_worst_material=[float(self.q[j//len(self.u)]),float(self.u[j%len(self.u)])],
            maximum_principal_curvature=float(abs(s['k']).max()),curvature_worst_material=[float(self.q[kidx[0]//len(self.u)]),float(self.u[kidx[0]%len(self.u)])],
            minimum_area=float(s['area'].min()),maximum_reference_gauss=float(abs(s['K']).max()),
            maximum_bounding_radius=float(norm(s['W'][0]-self.model.center).max()),
            minimum_seed_orientation=float(dot(np.cross(s['W'][1],s['W'][2]),self.normal0).min()),
            minimum_reference_radius=float(s['p'].min()),minimum_reference_lapse=float(s['lam'].min()),
            reference_meridian_length=float(np.trapezoid(s['lam'].reshape(self.shape)[:,0],self.q)))

def ball_pairs(X,N,r,limit=700,minimum_distance=.035):
    best=[];maximum=[-1e30,-1e30];pairs=[None,None];diam=0.
    for first in range(0,len(X),128):
        d=X[None]-X[first:first+128,None];d2=np.sum(d*d,axis=2);diam=max(diam,float(np.sqrt(d2.max())))
        nd=np.einsum('ik,ijk->ij',N[first:first+128],d)
        for j,sg in enumerate((1.,-1.)):
            defect=np.where(d2>1e-12,2*r*sg*nd-d2,-1e30);ix=np.unravel_index(np.argmax(defect),defect.shape)
            if defect[ix]>maximum[j]:maximum[j]=float(defect[ix]);pairs[j]=[first+int(ix[0]),int(ix[1])]
            score=np.where(d2>minimum_distance**2,defect/np.maximum(d2,1e-15),-1e30)
            take=min(limit,score.size);ids=np.argpartition(score.ravel(),-take)[-take:]
            for pos in ids:
                i,k=divmod(int(pos),len(X));v=float(score[i,k])
                if v>0:best.append((v,first+i,k,sg))
    best.sort(reverse=True);best=best[:limit]
    return np.asarray([[i,j,sg] for _,i,j,sg in best],dtype=float).reshape(-1,3),dict(
        diameter_lower=diam,required_radius_lower=diam/10,
        maximum_signed_ball_defect=maximum,pairs=pairs,points=len(X),active_pairs=len(best))

class Objective:
    def __init__(self,grid,hard,pairs,weights,reg,checkpoint=None):
        self.grid=grid;self.model=grid.model;self.hard=hard;self.pairs=pairs;self.weights=weights
        self.reg=reg;self.checkpoint=checkpoint;self.cache=None;self.calls=0
    def prepare(self,x):
        if self.cache is not None and np.array_equal(x,self.cache['x']):return self.cache
        s=self.grid.state(x);W=s['W'];n=self.grid.n;scale=np.sqrt(n)
        rs=[];ws=[];gs=[]
        def add(value,w,g,weight):
            rs.append(value*weight/scale);ws.append(w*weight/scale);gs.append(g*weight/scale)
        def empty():return np.zeros((6,n,3)),np.zeros((3,n,3))
        U,V,lam,p,a=s['U'],s['V'],s['lam'],s['p'],s['a']
        w,g=empty();w[1]=2*U/lam[:,None];w[2]=-a[:,None]*w[1]
        g[0,:,0]=-2*dot(U,U);g[0,:,2]=-2*dot(U,W[2])/lam
        add(dot(U,U)-1,w,g,self.weights['metric'])
        w,g=empty();w[1]=np.sqrt(2)*V/lam[:,None];w[2]=np.sqrt(2)*(U/p[:,None]-a[:,None]*V/lam[:,None])
        value=np.sqrt(2)*dot(U,V);g[0,:,0]=-value;g[0,:,1]=-value;g[0,:,2]=-np.sqrt(2)*dot(W[2],V)/lam
        add(value,w,g,self.weights['metric'])
        w,g=empty();w[2]=2*V/p[:,None];g[0,:,1]=-2*dot(V,V)
        add(dot(V,V)-1,w,g,self.weights['metric'])
        def normal_gradient(w,h):
            z=(h-s['N']*dot(s['N'],h)[:,None])/np.maximum(s['area'][:,None],1e-14)
            w[1]+=np.cross(W[2],z);w[2]+=np.cross(z,W[1])
        B=1/self.model.c['test_radius']
        for kcol in [0,1]:
            k=s['k'][:,kcol];v=s['ev'][:,:,kcol];v0,v1=v.T;active=abs(k)>B
            w,g=empty()
            w[3]=-v0[:,None]**2*s['N'];w[4]=-2*(v0*v1)[:,None]*s['N'];w[5]=-v1[:,None]**2*s['N']
            h=-v0[:,None]**2*W[3]-2*(v0*v1)[:,None]*W[4]-v1[:,None]**2*W[5]
            normal_gradient(w,h)
            w[1]-=2*k[:,None]*(v0[:,None]**2*W[1]+(v0*v1)[:,None]*W[2])
            w[2]-=2*k[:,None]*((v0*v1)[:,None]*W[1]+v1[:,None]**2*W[2])
            w*=np.where(active,np.sign(k)/B,0)[None,:,None]
            add(np.maximum(abs(k)/B-1,0),w,g,self.weights['curvature'])
        w,g=empty();d=W[0]-self.model.center;rr=dot(d,d)/self.model.bound**2-1;active=rr>0
        w[0]=np.where(active[:,None],2*d/self.model.bound**2,0)
        add(np.maximum(rr,0),w,g,self.weights['radius'])
        w,g=empty();cr=np.cross(W[1],W[2]);value=dot(cr,self.grid.normal0)/np.maximum(self.grid.area0,1e-12)
        active=value<self.model.c['minimum_seed_area_ratio'];v=self.grid.normal0/np.maximum(self.grid.area0[:,None],1e-12)
        w[1]=np.where(active[:,None],-np.cross(W[2],v),0);w[2]=np.where(active[:,None],-np.cross(v,W[1]),0)
        add(np.maximum(self.model.c['minimum_seed_area_ratio']-value,0),w,g,self.weights['orientation'])
        w,g=empty();K=s['K'];active=abs(K)>B*B;fac=np.where(active,np.sign(K)/(B*B),0)
        g[0,:,0]=-2*K*fac;g[1,:,0]=s['f']/lam**2*fac
        g[1,:,1]=-(2*s['f']-s['dl'])/lam**2*fac;g[2,:,1]=-fac/lam**2
        add(np.maximum(abs(K)/(B*B)-1,0),w,g,self.weights['gauss'])
        X=np.vstack((W[0],self.hard[0]));N=np.vstack((s['N'],self.hard[1]))
        ids=self.pairs[:,:2].astype(int);sign=self.pairs[:,2]
        D=X[ids[:,1]]-X[ids[:,0]];d2=np.maximum(dot(D,D),1e-14);nu=N[ids[:,0]]
        ratio=2*self.model.c['test_radius']*sign*dot(nu,D)/d2;active=ratio>1
        ball_scale=self.weights['balls']/np.sqrt(max(1,len(ids)))
        rb=np.maximum(ratio-1,0)*ball_scale
        dD=(2*self.model.c['test_radius']*sign[:,None]*nu-2*ratio[:,None]*D)/d2[:,None]
        dN=2*self.model.c['test_radius']*sign[:,None]*D/d2[:,None]
        dD*=active[:,None]*ball_scale;dN*=active[:,None]*ball_scale
        residual=np.r_[np.stack(rs).ravel(),rb,self.reg*x]
        self.calls+=1
        self.cache=dict(x=x.copy(),state=s,residual=residual,w=np.stack(ws),g=np.stack(gs),ids=ids,dD=dD,dN=dN,
            local_count=len(rs)*n,ball_count=len(rb))
        if self.checkpoint is not None:self.checkpoint(x,self.calls,float(np.linalg.norm(residual)))
        return self.cache
    def fun(self,x):return self.prepare(x)['residual']
    def jac(self,x):
        z=self.prepare(x);grid=self.grid;n=grid.n;W=z['state']['W'];N=z['state']['N'];area=z['state']['area'];local=z['local_count'];nb=z['ball_count']
        def mv(dx):
            dx=np.asarray(dx).reshape(-1)
            C,G=self.model.split(dx);A=grid.geometry(C);H=grid.metric(G)
            part=np.einsum('tknc,knc->tn',z['w'],A)+np.einsum('tknc,knc->tn',z['g'],H)
            cross=np.cross(A[1],W[2])+np.cross(W[1],A[2]);dnormal=(cross-N*dot(N,cross)[:,None])/np.maximum(area[:,None],1e-14)
            XX=np.vstack((A[0],np.zeros_like(self.hard[0])));NN=np.vstack((dnormal,np.zeros_like(self.hard[1])))
            i,j=z['ids'].T
            ball=dot(z['dD'],XX[j]-XX[i])+dot(z['dN'],NN[i])
            return np.r_[part.ravel(),ball,self.reg*dx]
        def rmv(y):
            y=np.asarray(y).reshape(-1)
            yl=y[:local].reshape(-1,n);A=np.einsum('tn,tknc->knc',yl,z['w']);H=np.einsum('tn,tknc->knc',yl,z['g'])
            yb=y[local:local+nb];i,j=z['ids'].T;point=np.zeros((n+len(self.hard[0]),3));normal=np.zeros_like(point)
            np.add.at(point,j,yb[:,None]*z['dD']);np.add.at(point,i,-yb[:,None]*z['dD']);np.add.at(normal,i,yb[:,None]*z['dN'])
            A[0]+=point[:n];h=normal[:n];v=(h-N*dot(N,h)[:,None])/np.maximum(area[:,None],1e-14)
            A[1]+=np.cross(W[2],v);A[2]+=np.cross(v,W[1])
            out=np.r_[grid.geometry_adjoint(A).ravel(),grid.metric_adjoint(H).ravel()]
            return out+self.reg*y[local+nb:]
        return LinearOperator((len(z['residual']),self.model.size),matvec=mv,rmatvec=rmv,dtype=float)
