"""A proper cap pose, two global material coordinates and a free Cartesian annulus with registered two-jets."""
from fractions import Fraction as F
import numpy as np
from scipy.spatial import cKDTree
import r938_exchange_the_actual_metric_curvature_and_moving_normal_ball_extrema_of_the_frozen_spindle_world as ex

sp=ex.sp
ij=sp.ORD
dot=sp.dot


def rotation(w,chi):
    """Cayley rotation along a scalar interpolation, with two derivatives in that scalar."""
    a,b,c=w
    K=np.array([[0,-c,b],[c,0,-a],[-b,a,0]]);K2=K@K;r=np.dot(w,w)
    t=chi;d=1+r*t*t
    g,j=2*t/d,2*t*t/d
    gp,jp=2*(1-r*t*t)/d**2,4*t/d**2
    gpp,jpp=4*r*t*(r*t*t-3)/d**3,4*(1-3*r*t*t)/d**3
    return [g[:,None,None]*K+j[:,None,None]*K2+np.eye(3),
            gp[:,None,None]*K+jp[:,None,None]*K2,gpp[:,None,None]*K+jpp[:,None,None]*K2]


def apply(O,v):return np.einsum('nij,nj->ni',O,v)


def inverse_six(Y,t,u):
    """Pull one six-jet back under the true inverse of a pair of material labels."""
    J=np.stack((np.stack(t[1:3],axis=1),np.stack(u[1:3],axis=1)),axis=1)
    if np.any(np.linalg.det(J)<=0):raise ValueError('Sampled material Jacobian lost orientation')
    C=np.linalg.inv(J);first=np.stack((Y[1],Y[2]),axis=2)@C
    X=Y.copy();X[1]=first[:,:,0];X[2]=first[:,:,1]
    a,b,c=[Y[k]-X[1]*t[k][:,None]-X[2]*u[k][:,None] for k in (3,4,5)]
    for k,(i,j) in zip((3,4,5),((0,0),(0,1),(1,1)),strict=True):
        X[k]=(C[:,0,i]*C[:,0,j])[:,None]*a+(C[:,0,i]*C[:,1,j]+C[:,1,i]*C[:,0,j])[:,None]*b+(C[:,1,i]*C[:,1,j])[:,None]*c
    return X,J


class Model:
    def __init__(self,M,knobs,basis,modes,H):
        self.M,self.knobs,self.basis,self.freq,self.H=M,knobs,basis,np.asarray(modes),H
        self.L=M.L;self.nr=basis.nr;self.nm=len(modes);self.block=self.nr*self.nm
        self.n=7+5*self.block;self.q=np.array([0.,0.,H])

    def slice(self,k):return slice(7+k*self.block,7+(k+1)*self.block)

    def guard(self,x):
        # Clamped radial splines form a partition of unity. Their derivative
        # coefficients give a global bound on each component of the Jacobian.
        L=F(float(self.L));knot=list(map(F,self.basis.spline.t.tolist()))
        nr=self.nr;nm=self.nm
        bounds=[]
        for kind in (0,1):
            c=x[self.slice(kind)].reshape(nr,nm)
            c=[[F(float(z)) for z in row] for row in c]
            c=[[F(0)]*nm]*3+c+[[F(0)]*nm]*3
            dv=max(sum(abs(z)*int(m) for z,m in zip(row,self.freq+kind,strict=True)) for row in c)
            dt=max(5*L*sum(abs(a-b) for a,b in zip(c[j+1],c[j],strict=True))/(knot[j+6]-knot[j+1]) for j in range(len(c)-1))
            bounds.append((dt,dv))
        # chi is the quintic smoothstep of t/L; sup L*chi' = 15/8.
        A,B=bounds[0];C,D=bounds[1];C+=F(15,8)*abs(F(float(x[6])))
        if 1-A<=0 or 1-D<=0 or (1-A)*(1-D)<=B*C:return False,dict(jacobian=False)
        # The two true hard pieces have this admissible pose range. Rotating
        # around the old pole keeps the new pole exactly at (dx,dy,H+dz).
        v=list(map(lambda y:F(float(y)),x[:6]));h=F(float(self.H))+v[5]
        if not F('1.205')<=h<=F('1.22') or v[3]**2+v[4]**2>F('0.005')**2:return False,dict(position=False)
        # cos(tilt)=1-2(wx^2+wy^2)/(1+|w|^2). This rational bound implies tilt<.13.
        loss=2*(v[0]**2+v[1]**2)/(1+sum(y*y for y in v[:3]))
        if loss>F('0.0084'):return False,dict(tilt=False)
        return True,dict(jacobian_lower=str((1-A)*(1-D)-B*C),cosine_tilt_lower=str(1-loss),
                         horizontal_squared=str(v[3]**2+v[4]**2),pole_height=str(h))

    def hard(self,hard,x):
        (a,b),(c,d)=hard;O=rotation(x[:3],np.ones(1))[0][0]
        return np.vstack((a,(c-self.q)@O.T+self.q+x[3:6])),np.vstack((b,d@O.T))


class Layout:
    def __init__(self,model,t,u,W,hard):
        self.m=model;self.t=t;self.u=u;self.X=W;self.hard=hard
        w=t/model.L
        self.chi=[w**3*(10+w*(-15+6*w)),30*w**2*(1-w)**2/model.L,60*w*(1-w)*(1-2*w)/model.L**2]
        for j in (0,-1):
            val=0 if j==0 else 1
            side=t==(0 if j==0 else model.L)
            self.chi[0][side]=val
            for q in self.chi[1:]:q[side]=0
        ut,self.ir=np.unique(t,return_inverse=True);self.R=[model.basis.spline(ut,nu=i) for i in range(3)]
        freq=model.freq
        # Cosine and sine blocks cover both material labels. The Cartesian
        # blocks use cos, sin, cos in the x,y,z physical coordinates.
        self.A=[[(freq+par)**k*fn(u[:,None]*(freq+par)+k*np.pi/2) for k in range(3)] for par,fn in enumerate((np.cos,np.sin))]
        self.p0=model.M.values(t)[0];self.lam0=model.M.speed(t,model.knobs)[0]

    def basis(self,I,i,j,par):
        return (self.R[i][self.ir[I],:,None]*self.A[par][j][I,None,:]).reshape(len(I),self.m.block)

    def column(self,c,par):
        C=c.reshape(self.m.nr,self.m.nm)
        return [np.sum(((self.R[i]@C)[self.ir])*self.A[par][j],axis=1) for i,j in ij]

    def posed(self,w,trans):
        m=self.m;R,Rp,Rpp=rotation(w,self.chi[0])
        Rt=self.chi[1][:,None,None]*Rp;Rtt=self.chi[2][:,None,None]*Rp+self.chi[1][:,None,None]**2*Rpp
        D=self.X[0]-m.q;Y=np.stack([m.q+apply(R,D),apply(R,self.X[1])+apply(Rt,D),apply(R,self.X[2]),
            apply(R,self.X[3])+2*apply(Rt,self.X[1])+apply(Rtt,D),apply(R,self.X[4])+apply(Rt,self.X[2]),apply(R,self.X[5])])
        for k,i in ((0,0),(1,1),(3,2)):Y[k]+=self.chi[i][:,None]*trans
        return Y

    def state(self,x):
        m=self.m;Y=self.posed(x[:3],x[3:6])
        t=m.L*np.stack(self.column(x[m.slice(0)],0));u=np.stack(self.column(x[m.slice(1)],1))
        t[0]+=self.t;t[1]+=1;u[0]+=self.u;u[2]+=1
        for k,i in ((0,0),(1,1),(3,2)):u[k]+=x[6]*self.chi[i]
        for xyz,par in enumerate((0,1,0)):
            Y[:,:,xyz]+=np.stack(self.column(x[m.slice(2+xyz)],par))
        W,J=inverse_six(Y,t,u);p,v,a=m.M.values(t[0]);lam,lp=m.M.speed(t[0],m.knobs)
        return dict(Y=Y,W=W,t=t,u=u,p=p,pt=v,lam=lam,lp=lp,J=J,K=(v*lp-a*lam)/(lam**3*p),
                    hard=m.hard(self.hard,x),pole=m.H+x[5])

    def moments(self,g):
        t,u=g['t'],g['u'];Y=g['Y'];p,lam=g['p'],g['lam']
        ans=[]
        for a,b,den in ((1,1,self.lam0**2),(1,2,self.p0*self.lam0),(2,2,self.p0**2)):
            ans.append((dot(Y[a],Y[b])-lam**2*t[a]*t[b]-p**2*u[a]*u[b])/den)
        return ans

    def shape_rows(self,I,vec,rot):
        ans=np.zeros((len(I),self.m.n))
        for k,v in enumerate(vec):
            if v is None:continue
            i,j=ij[k]
            for l in range(3):
                ans[:,l]+=dot(v,rot[l][k,I])
                if j==0:ans[:,3+l]+=self.chi[i][I]*v[:,l]
                ans[:,self.m.slice(2+l)]+=v[:,l,None]*self.basis(I,i,j,int(l==1))
        return ans

    def derivative_rows(self,x,opt):
        m=self.m;g=self.state(x);Y=g['Y'];p,lam=g['p'],g['lam'];t,u=g['t'],g['u']
        rot=[];eps=1e-21
        for i in range(3):
            w=x[:3].astype(complex);w[i]+=1j*eps
            rot.append(self.posed(w,np.zeros(3)).imag/eps)
        Q=np.arange(len(self.t));D=[];val=[];fam=[]
        def put(z,r,f):
            if len(r):D.append(z);val.append(r);fam.extend([f]*len(r))
        for j,(a,b,den) in enumerate(((1,1,self.lam0**2),(1,2,self.p0*self.lam0),(2,2,self.p0**2))):
            v=[None]*6;v[a]=Y[b]/den[:,None];v[b]=Y[a]/den[:,None] if b!=a else 2*v[a]
            z=self.shape_rows(Q,v,rot)
            qt=(2*lam*g['lp']*t[a]*t[b]+2*p*g['pt']*u[a]*u[b])/den
            t0=self.basis(Q,0,0,0);ta=self.basis(Q,*ij[a],0);tb=self.basis(Q,*ij[b],0)
            ua=self.basis(Q,*ij[a],1);ub=self.basis(Q,*ij[b],1)
            z[:,m.slice(0)]-=m.L*(qt[:,None]*t0+(lam**2/den)[:,None]*(t[b][:,None]*ta+t[a][:,None]*tb))
            z[:,m.slice(1)]-=(p**2/den)[:,None]*(u[b][:,None]*ua+u[a][:,None]*ub)
            z[:,6]-=p**2/den*((self.chi[1] if a==1 else 0)*u[b]+(self.chi[1] if b==1 else 0)*u[a])
            put(z,self.moments(g)[j],j)
        # World curvature is independent of the new coordinates. All radii of
        # the normal-ball test use the actual reflected pole separation.
        pole=g['pole'];rad=pole/5;one=np.ones(len(Q));_,_,N,area,_,_,cur,axes=ex.features(Y,one,one)
        for k,sg in ((0,-1),(1,1)):
            err=sg*rad*cur[:,k]-1
            ids=np.argsort(-err)[:opt['shape_sites']];ids=ids[err[ids]>-opt['shape_pad']]
            a,b=axes[ids,:,k].T;T,U=Y[1,ids],Y[2,ids]
            tan=a[:,None]*T+b[:,None]*U
            raw=a[:,None]**2*Y[3,ids]+(2*a*b)[:,None]*Y[4,ids]+b[:,None]**2*Y[5,ids]
            n=N[ids];q=(raw-n*dot(n,raw)[:,None])/area[ids,None];z=-2*cur[ids,k,None]*tan
            dr=self.shape_rows(ids,[None,np.cross(q,U)+a[:,None]*z,np.cross(T,q)+b[:,None]*z,a[:,None]**2*n,
                                   (2*a*b)[:,None]*n,b[:,None]**2*n],rot)*sg*rad
            dr[:,5]+=sg*cur[ids,k]/5
            put(dr,np.maximum(err[ids],0),3)
        sx,sn=sp.half_cloud(Y[0],N,g['hard']);half=len(sx)//2;tree=cKDTree(sx);ref=np.array([1.,1.,-1.])
        nwork=len(Q);nleft=len(self.hard[0][0]);O=rotation(x[:3],np.ones(1))[0][0]
        dO=[]
        for i in range(3):
            w=x[:3].astype(complex);w[i]+=1j*eps;dO.append(rotation(w,np.ones(1))[0][0].imag/eps)
        def cov(j,vec,nvec):
            if j>=half:vec=ref*vec;nvec=ref*nvec
            j=j%half
            if j<nwork:
                n=N[j];cv=(nvec-n*(n@nvec))/area[j]
                return self.shape_rows(np.array([j]),[vec[None],np.cross(cv,Y[2,j])[None],np.cross(Y[1,j],cv)[None],None,None,None],rot)[0]
            z=np.zeros(m.n);q=j-nwork-nleft
            if q>=0:
                X0=self.hard[1][0][q]-m.q;N0=self.hard[1][1][q]
                for i in range(3):z[i]=vec@(dO[i]@X0)+nvec@(dO[i]@N0)
                z[3:6]=vec
            return z
        for sg in (-1,1):
            d,jj=tree.query(sx+sg*rad*sn,k=6);distinct=np.sum((sx[jj]-sx[:,None])**2,axis=2)>1e-19
            gaps=np.where(distinct,d-rad,np.inf);ic=np.argmin(gaps,axis=1);v=gaps[np.arange(len(sx)),ic]
            rows=[];rv=[]
            for j in np.argsort(v):
                if v[j]>-opt['ball_pad'] or len(rows)>=opt['ball_sites']:break
                tar=jj[j,ic[j]];q=sx[tar]-sx[j]-sg*rad*sn[j];ds=np.linalg.norm(q)
                if ds<1e-12:continue
                e=q/ds;z=cov(j,e,sg*rad*e)-cov(tar,e,np.zeros(3));z[5]+=(1+sg*(e@sn[j]))/5
                # Normalize the real penetration by the moving radius.
                z=z/rad+(v[j]/rad**2/5)*np.eye(1,m.n,5)[0]
                rows.append(z);rv.append(-v[j]/rad)
            if rows:put(np.stack(rows),np.array(rv),4 if sg<0 else 5)
        return np.vstack(D),np.concatenate(val),np.array(fam,dtype=int)

    def read(self,x):
        g=self.state(x);W,p,lam=g['W'],g['p'],g['lam'];B=5/g['pole']
        met,k,N,area,r=sp.geometry(W,lam,p);balls,pairs=sp.balls(W[0],N,g['hard'],1/B)
        T,U=W[1]/lam[:,None],W[2]/p[:,None];err=[max(abs(dot(T,T)-1)),max(abs(dot(T,U))),max(abs(dot(U,U)-1))]
        _,_,_,_,_,_,cur,_=ex.features(W,p,lam)
        ids=[np.argmax(z) for z in (met,k)]
        return dict(gram=float(max(met)),curvature=float(max(k)),pole_height=float(g['pole']),k_diameter_lower=float(2*g['pole']*max(k)),
            target_gauss_gap=float(max(abs(cur[:,0]*cur[:,1]-g['K']))),penetration=balls,ball_pairs=pairs,
            maximum_center_radius=float(max(np.linalg.norm(np.vstack((W[0],g['hard'][0])),axis=1))),min_area=float(min(area)),
            column_errors=list(map(float,err)),sites=[[float(g['t'][0,j]),float(g['u'][0,j]),float(self.t[j]),float(self.u[j])] for j in ids])
