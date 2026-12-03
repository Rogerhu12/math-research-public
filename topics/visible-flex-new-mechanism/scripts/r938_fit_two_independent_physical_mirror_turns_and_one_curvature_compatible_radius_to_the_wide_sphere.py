"""Fit two independently turning true mirror meridians and one common rotational radius."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from numpy.polynomial.legendre import leggauss, legvander, Legendre


def qnum(x):
    return Q.from_float(float(x))


def bern_product(a,b):
    n=len(a)-1;m=len(b)-1
    return [sum(Q(comb(n,i)*comb(m,k-i),comb(n+m,k))*a[i]*b[k-i]
                for i in range(max(0,k-m),min(n,k)+1)) for k in range(n+m+1)]


def primitive(a,v,dt):
    r=[v]
    for z in a:r.append(r[-1]+dt*z/len(a))
    return r


def elevate(a,n):
    return bern_product(a,[Q(1)]*(n+2-len(a)))


def split_half(c):
    q=c.copy();left=[q[0]];right=[q[-1]]
    while len(q)>1:
        q=[(a+b)/2 for a,b in zip(q[:-1],q[1:],strict=True)];left.append(q[0]);right.append(q[-1])
    return left,right[::-1]


def positive_circle(f,z,depth=10):
    # f=eps*f0*f1. The forbidden cell has f<0 and eps*z>0.
    if min(f)>=0 or max(z)<=0:return 'pass'
    if max(f)<0 and min(z)>0:return 'violated'
    if depth==0:return 'unresolved'
    codes=[positive_circle(a,b,depth-1) for a,b in zip(split_half(f),split_half(z),strict=True)]
    return 'violated' if 'violated' in codes else ('unresolved' if 'unresolved' in codes else 'pass')


def deBoor(x,k,c,n):
    from bisect import bisect_right
    j=min(len(c)-1,bisect_right(k,x)-1);d=c[j-n:j+1].copy()
    for r in range(1,n+1):
        for i in range(n,r-1,-1):
            s=j-n+i;h=(x-k[s])/(k[s+n+1-r]-k[s]);d[i]=(1-h)*d[i-1]+h*d[i]
    return d[-1]


def cubic_on(a,b,t,c):
    d0,d1,d2,d3=[deBoor(a+(b-a)*Q(i,3),t,c,3) for i in range(4)]
    v=27*d1-8*d0-d3;w=27*d2-d0-8*d3
    return [d0,(2*v-w)/18,(2*w-v)/18,d3]


def reoriented(J,quarter,height=0.):
    if not quarter:
        S=J.copy()
    else:
        if J.shape[1]%4:raise ValueError('The two spatial mirror axes require a multiple of four labels')
        S=np.roll(J,-J.shape[1]//4,axis=1).copy()
        x=S[...,0].copy();S[...,0]=S[...,1];S[...,1]=-x
    S[0,:,2]+=height
    return S


def physical_port(u,J):
    ix=[0,len(u)//4]
    if max(abs(u[ix]-np.array([0.,np.pi/2])))>1.e-10:raise ValueError('Incorrect quarter-phase endpoint labels')
    rec=[]
    for i,j in enumerate(ix):
        X=J[0,j,[i,2]];v=J[1,j,[i,2]];speed=np.linalg.norm(v)
        t=v/speed;n=np.array([t[1],-t[0]])
        acc=n@J[3,j,[i,2]]/speed**2;ell=n@J[5,j,[i,2]]/(J[2,j]@J[2,j])
        transverse=J[2,j,1-i]
        if abs(transverse)<.3:raise ArithmeticError('The hard angular direction is not transverse')
        rec.append(dict(X=X.tolist(),theta=float(np.arctan2(t[0],t[1])),f=float(acc),
                        ell=float(ell),angular_sign=float(np.sign(transverse)),radial_speed=float(speed)))
    return rec


class Spline:
    def __init__(self,n,order):
        self.n=n;self.x=np.linspace(0,1,n-2)
        self.k=np.r_[[0.]*3,self.x,[1.]*3]
        self.B=BSpline(self.k,np.eye(n),3,extrapolate=False);self.I=self.B.antiderivative()
        self.nodes,self.weights=leggauss(order);self.xq=np.concatenate([
            a+(b-a)*(1+self.nodes)/2 for a,b in zip(self.x[:-1],self.x[1:],strict=True)])
        self.wq=np.concatenate([(b-a)*self.weights/2 for a,b in zip(self.x[:-1],self.x[1:],strict=True)])
        self.b=self.B(self.xq);self.ib=self.I(self.xq)-self.I(0.);self.iend=self.I(1.)-self.I(0.)
        self.P,self.Q=self.integrals(self.xq);self.pe,self.qe=self.integrals(np.array([1.]))

    def integrals(self,X):
        # All products z*f0*f1 have degree nine on each common physical span.
        # The one extra degree integrates the linear moment for p. Use fixed Legendre scales.
        n=len(self.nodes);lam=np.linalg.inv(legvander(self.nodes,n-1))
        P=np.zeros((len(X),len(self.xq)));M=P.copy()
        v=np.polynomial.legendre.legvander
        for i,(a,b) in enumerate(zip(self.x[:-1],self.x[1:],strict=True)):
            y=np.clip((2*X-a-b)/(b-a),-1,1);idx=slice(i*n,(i+1)*n)
            im=np.stack([Legendre.basis(k).integ(lbnd=-1)(y) for k in range(n)],axis=1)
            ym=np.stack([(Legendre.basis(k)*Legendre.basis(1)).integ(lbnd=-1)(y) for k in range(n)],axis=1)
            P[:,idx]=(b-a)/2*(im@lam)
            M[:,idx]=(a+b)/2*P[:,idx]+(b-a)**2/4*(ym@lam)
        return P,X[:,None]*P-M


class Axes:
    def __init__(self,u,J0,J1,E,op,quarter,order):
        self.A=physical_port(u,J0);self.C=physical_port(u,reoriented(J1,quarter))
        self.quarter=quarter;self.E=np.array(E);self.b=op['b'];self.n=op['n'];self.op=op
        self.s=Spline(self.n,order);self.d=self.n-2
        self.frames=np.array([[r['theta'] for r in rows] for rows in (self.A,self.C)])
        self.delta=np.array([np.subtract(r['X'],l['X']) for l,r in zip(self.A,self.C,strict=True)])
        self.ends=np.array([[r['f'] for r in rows] for rows in (self.A,self.C)]).T
        if min(abs(self.ends.prod(axis=0)))<1.e-7:raise ArithmeticError('A vanishing terminal turn needs an independent curvature trace')
        self.zend=self.E[[2,5]]/self.ends.prod(axis=0)
        self.eps=-self.A[0]['angular_sign']*self.A[1]['angular_sign']
        end_eps=-self.C[0]['angular_sign']*self.C[1]['angular_sign']
        if any(a['angular_sign']!=c['angular_sign'] for a,c in zip(self.A,self.C,strict=True)) or self.eps!=end_eps:
            raise ValueError('The two hard traces impose inconsistent signed angular tangents')

    def decode(self,w):
        L,H=w[-2:];m=self.d
        f=np.column_stack((self.ends[:,0],w[:2*m].reshape(2,m),self.ends[:,1]))
        z=np.r_[self.zend[0],w[2*m:3*m],self.zend[1]]
        return L,H,f,z

    def measures(self,w):
        L,H,f,z=self.decode(w);s=self.s
        F=s.b@f.T;Z=s.b@z;q=F[:,0]*F[:,1]*Z
        p0,v0,_,p1,v1,_=self.E
        p=p0+L*s.xq*v0+L**2*(s.Q@q)
        a=self.frames[0]+L*s.ib@f.T;t=self.frames[0]+L*s.iend@f.T
        end=np.column_stack((s.wq@np.sin(a),s.wq@np.cos(a)))*L
        d=end-self.delta;d[:,1]-=H
        e=np.r_[t-self.frames[1],d.ravel(),v0+L*(s.pe@q)[0]-v1,
                p0+L*v0+L**2*(s.qe@q)[0]-p1]
        return e,p,F,Z,a

    def residual(self,w,mu):
        e,p,F,Z,_=self.measures(w)
        L,H,f,z=self.decode(w)
        # The degree-3 convex hull for each f is included explicitly by the optimizer bounds.
        # The next inequalities are samples until a rational Bernstein audit of the final state.
        bad_sign=np.minimum(-self.eps*F[:,0]*F[:,1],self.eps*Z)
        s=np.maximum(0,np.r_[self.op['p_floor']-p,(np.abs(Z[:,None]*F)-self.b*p[:,None]).ravel(),bad_sign])
        shape=np.r_[np.diff(f,2,axis=1).ravel(),.055*np.diff(z,2)]
        return np.r_[e,1.5*s/np.sqrt(len(p)),mu*shape,mu*.2*(L-self.op['preferred_length']),
                     mu*.15*H]

    def start(self,escape):
        d=self.d;L=self.op['preferred_length'];z=np.zeros(3*d+2)
        f=np.broadcast_to((self.frames[1]-self.frames[0])[:,None]/L,(2,d)).copy()
        x=np.arange(1,d+1)/(d+1);f+=escape*np.cos(np.pi*x)[None,:]*np.array([[1.],[-1.]])
        z[:2*d]=f.ravel();z[2*d:3*d]=np.linspace(self.zend[0],self.zend[1],d+2)[1:-1]
        z[-2:]=[L,-.1];return z

    def fit(self,op):
        m=self.d;lim=max(op['zlimit'],1.2*np.max(abs(self.zend)))
        lo=np.r_[np.full(2*m,-self.b),np.full(m,-lim),op['lengths'][0],op['heights'][0]]
        hi=np.r_[np.full(2*m,self.b),np.full(m,lim),op['lengths'][1],op['heights'][1]]
        best=None;cost=np.inf;rows=[];certified=False
        for initial in op['initial_turns']:
            w=np.clip(self.start(initial),lo+1.e-10,hi-1.e-10)
            for mu in op['continuation']:
                res=least_squares(lambda a:self.residual(a,mu),w,bounds=(lo,hi),jac='2-point',
                                  x_scale='jac',max_nfev=op['max_iter'],ftol=1.e-12,xtol=1.e-12,gtol=1.e-12)
                w=res.x;err,p,F,Z,_=self.measures(w)
                orientation=float(np.maximum(0,np.minimum(-self.eps*F[:,0]*F[:,1],self.eps*Z)).max())
                score=max(float(max(abs(err))),float(np.max(abs(Z[:,None]*F)-self.b*p[:,None])),op['p_floor']-min(p),orientation)
                rows.append(dict(start=initial,mu=mu,nfev=res.nfev,status=res.status,cost=float(res.cost),
                                 max_error=float(max(abs(err))),positive_circle_sign_violation=orientation,score=float(score),L=float(w[-2]),dH=float(w[-1])))
                check=False
                if score<op['certificate_window']:
                    trial=self.certificate(w);check=bool(trial['passed']);rows[-1]['rational_radius_and_circle_pass']=check
                if (check and not certified) or (check==certified and score<cost):
                    certified=check;cost=score;best=w.copy()
            if certified and cost<op['early_stop']:break
        return best,rows

    def certificate(self,w,correct=True):
        L,H,f,z=self.decode(w);L=qnum(L)
        K=list(map(qnum,self.s.k));xx=sorted(set(K));fr=[list(map(qnum,f[i])) for i in range(2)];zr=list(map(qnum,z))
        E=list(map(qnum,self.E));fend=[fr[i][0]*fr[1-i][0] for i in (0,1)]
        zr[0]=E[2]/fend[0];zr[-1]=E[5]/(fr[0][-1]*fr[1][-1])
        bp=[[cubic_on(a,b,K,row) for a,b in zip(xx[:-1],xx[1:],strict=True)] for row in fr]
        BB=qnum(self.b)
        def walk(coeff,check):
            p,v=E[:2];minimum=p;curv=Q(0);margins=[];pex=[];circle=[]
            for j,(l,r) in enumerate(zip(xx[:-1],xx[1:],strict=True)):
                dt=(r-l)*L;zc=cubic_on(l,r,K,coeff);f0,f1=bp[0][j],bp[1][j]
                acc=bern_product(bern_product(f0,f1),zc);vs=primitive(acc,v,dt);ps=primitive(vs,p,dt)
                if check:
                    minimum=min(minimum,*ps);pex.append([str(k) for k in ps])
                    sign=int(self.eps);circle.append(positive_circle([sign*k for k in bern_product(f0,f1)],[sign*k for k in zc]))
                    if min(ps)>0:curv=max(curv,max(map(abs,acc))/min(ps))
                    for ff in (f0,f1):
                        zz=elevate(bern_product(zc,ff),len(ps)-1)
                        margins.append(min(BB*pp-abs(q) for q,pp in zip(zz,ps,strict=True)))
                p,v=ps[-1],vs[-1]
            return p,v,minimum,curv,margins,pex,circle
        p,v,*_=walk(zr,False)
        if correct:
            cols=[]
            for i in range(1,self.n-1):
                z1=zr.copy();z1[i]+=1;q,dp,*_=walk(z1,False);cols.append((q-p,dp-v))
            j,k=max(((j,k) for j in range(len(cols)) for k in range(j)),key=lambda t:abs(cols[t[0]][0]*cols[t[1]][1]-cols[t[0]][1]*cols[t[1]][0]))
            a,b=cols[j];c,d=cols[k];det=a*d-b*c
            if not det:return dict(passed=False,reason='Radius moment directions have deficient rank')
            zr[j+1]+=((E[3]-p)*d-(E[4]-v)*c)/det
            zr[k+1]+=(a*(E[4]-v)-b*(E[3]-p))/det
        p,v,m,Kb,margin,pex,circle=walk(zr,True)
        ok=p==E[3] and v==E[4] and m>0 and min(margin)>0 and max(map(abs,fr[0]+fr[1]))<=BB and all(k=='pass' for k in circle)
        return dict(passed=bool(ok),positive_full_circle_sign_spans=circle,orientation_product=float(self.eps),minimum_p=float(m),minimum_ell_margin=float(min(margin)),abs_K_upper=float(Kb),
                    p_and_v_equal_exactly=bool(p==E[3] and v==E[4]),degree_eleven_p_controls=pex,
                    rational_z=list(map(str,zr)),rational_f=[list(map(str,row)) for row in fr],
                    exact_length=str(L),height_shift=float(H),numerical_endpoint_curvatures=self.ends.tolist())
