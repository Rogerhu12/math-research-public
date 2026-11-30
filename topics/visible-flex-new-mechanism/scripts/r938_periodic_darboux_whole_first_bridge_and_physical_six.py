"""Full periodic Darboux shooting for the fixed R924 first bridge and its true end patches."""
from math import comb
import numpy as np
from scipy.interpolate import BSpline
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,LIMIT,START,RM,SCALE,C0,D0,hard,gram_radius,smooth,sinc_family,hat



def hard_state(s,phi,right):
    r=float(hard(s,right));phi=np.asarray(phi)
    a=SCALE if right else 1.
    c=np.cos(phi);v=np.sin(phi);c3=np.cos(3*phi);v3=np.sin(3*phi)
    p=a*np.column_stack((r*c-r**3*c3/3,r*v+r**3*v3/3,r*r*np.cos(2*phi)))
    T=np.column_stack((c-r*r*c3,v+r*r*v3,2*r*np.cos(2*phi)))/(1+r*r)
    b=np.column_stack((-v+r*r*v3,c+r*r*c3,-2*r*np.sin(2*phi)))/(1+r*r)
    if right:
        Q=np.array([[C0,0,D0],[0.,1.,0.],[-D0,0,C0]])
        p=p@Q.T+np.array([0.,0.,.16]);T=T@Q.T;b=b@Q.T
    N=np.cross(T,b)
    return p,np.stack((T,b,N),axis=-1)


def functions(m,phi):
    return np.array([np.ones_like(phi)]+[f(j*phi) for j in range(1,m+1) for f in (np.cos,np.sin)]).T


def angular(v):
    # Uniform full period, with the unresolvable real Nyquist derivative set to zero.
    n=v.shape[1];freq=np.fft.fftfreq(n,1/n)
    if n%2==0:freq[n//2]=0.
    coeff=np.fft.fft(v,axis=1)
    return np.fft.ifft(coeff*(1j*freq).reshape((1,n)+(1,)*(v.ndim-2)),axis=1).real


def blend(s):
    u=np.clip((s-EPS)/(L-2*EPS),0.,1.);d=L-2*EPS
    return smooth(u),30*u**2*(1-u)**2/d,60*u*(1-u)*(1-2*u)/d**2


def basis(s,n):
    knots=np.r_[np.zeros(4),np.linspace(0,1,n-2)[1:-1],np.ones(4)]
    window=smooth((s-EPS)/.055)*smooth((L-s-EPS)/.055)
    return BSpline.design_matrix(s/L,knots,3).toarray()*window[:,None]


class Model:
    def __init__(self,n,m,nr,na,sign,shift=0.):
        self.n,self.m,self.sign=n,m,sign
        self.edges=np.unique(np.r_[np.linspace(0.,L,nr+1),EPS,2*EPS,.018,.05,L-.05,L-.018,L-2*EPS,L-EPS])
        self.ds=np.diff(self.edges);self.s=(self.edges[1:]+self.edges[:-1])/2
        self.phi=2*np.pi*(np.arange(na)+shift)/na;self.H=functions(m,self.phi)
        self.meta={}
        for key,s in [('center',self.s),('edge',self.edges)]:
            D,U,j,K=gram_radius(s);floor=np.hypot(K,1.e-8)/LIMIT
            if np.any(floor>=LIMIT) or not np.isfinite(floor).all():raise ValueError('curvature exceeds principal bounds')
            offset=np.zeros_like(s)
            for right in (False,True):
                rr=hard(s,right);ab=2/((SCALE if right else 1.)*(1+rr*rr)**2)
                low=np.hypot(ab**2,1.e-8)/LIMIT
                v=(ab-low)/(LIMIT-low)
                offset+=(1-smooth(((L-s if right else s)-EPS)/.055))*np.log(v/(1-v))
            self.meta[key]=D,U,j,K,floor,offset,basis(s,n)
        self.p0,self.f0=hard_state(0.,self.phi,False);self.p1,self.f1=hard_state(L,self.phi,True)
        self.hard={}
        for i,(lo,hi) in enumerate(zip(self.edges[:-1],self.edges[1:])):
            side=lo>=L-EPS
            if hi<=EPS or side:
                xa,fa=hard_state(lo,self.phi,side);xb,fb=hard_state(hi,self.phi,side)
                fat=fa.transpose(0,2,1)
                self.hard[i]=(fat@fb,np.einsum('aij,aj->ai',fat,xb-xa))

    def fields(self,q,key):
        D,U,j,K,floor,offset,P=self.meta[key];n,m=self.n,self.m
        z,v=q.reshape(2,n,2*m+1)
        x=offset[:,None]+(P@z)@self.H.T
        val=floor[:,None]+(LIMIT-floor[:,None])/(1+np.exp(-x))
        p=self.sign*val;other=K[:,None]/p
        t=-self.phi[None,:]+(np.pi/2 if self.sign<0 else 0)+(P@v)@self.H.T
        c=np.cos(t);sn=np.sin(t)
        return p*c*c+other*sn*sn,(p-other)*c*sn,p*sn*sn+other*c*c,p,other

    def meridians(self,q):
        k,o,a,p,other=self.fields(q,'center');h=self.ds[:,None]
        S=hat(np.stack((o*h,-k*h,np.zeros_like(k)),axis=-1));ss=S@S
        qstep=(k*k+o*o)*h*h
        f=sinc_family(qstep,1)[0];g=sinc_family(qstep,2)[0];j=sinc_family(qstep,3)[0]
        R=np.eye(3)+f[:,:,None,None]*S+g[:,:,None,None]*ss
        uv=h[:,:,None]*(np.array([1.,0.,0.])+g[:,:,None]*S[:,:,:,0]+j[:,:,None]*ss[:,:,:,0])
        for i,(rr,uu) in self.hard.items():R[i]=rr;uv[i]=uu
        F=self.f0.copy();X=self.p0.copy();xs=[X.copy()];fs=[F.copy()]
        for rr,uu in zip(R,uv):
            X=X+np.einsum('aij,aj->ai',F,uu);F=F@rr;xs.append(X);fs.append(F)
        return np.array(xs),np.array(fs),(k,o,a,p,other)

    def field(self,q):
        X,F,cent=self.meridians(q)
        D,U,dd,K,*_=self.meta['edge'];k,o,a,p,other=self.fields(q,'edge')
        Q=self.f1@F[-1].transpose(0,2,1)
        rigid=np.einsum('aij,saj->sai',Q,X-X[-1])+self.p1-X
        shift=Q-np.eye(3);T=F[:,:,:,0];N=F[:,:,:,2];Ts=k[:,:,None]*N
        DT=np.einsum('aij,saj->sai',shift,T);DTs=np.einsum('aij,saj->sai',shift,Ts)
        w,wp,wpp=blend(self.edges)
        w,wp,wpp=[z[:,None,None] for z in (w,wp,wpp)]
        y=X+w*rigid;ys=T+wp*rigid+w*DT
        yss=Ts+wpp*rigid+2*wp*DT+w*DTs
        # Evaluate hard knots analytically, including the gluing value and both radial derivatives.
        for i,s in enumerate(self.edges):
            side=s>=L-EPS
            if s<=EPS or side:
                pp,ff=hard_state(s,self.phi,side);y[i]=pp;ys[i]=ff[:,:,0];yss[i]=k[i,:,None]*ff[:,:,2]
        kc,oc,ac,pc,bc=cent;Dc,Uc,ddc,Kc,*_=self.meta['center']
        C=np.stack((angular(oc)-Dc[:,None]*(np.diff(a,axis=0)/self.ds[:,None])+Uc[:,None]*(kc-ac),
                    -angular(kc)+Dc[:,None]*(np.diff(o,axis=0)/self.ds[:,None])+2*Uc[:,None]*oc,
                    -ddc[:,None]-Dc[:,None]*(kc*ac-oc**2)),axis=-1)
        return y,ys,yss,X,F,C


def contacts(P,N,edges,centers,phi):
    from scipy.spatial import cKDTree
    shape=P.shape;P=P.reshape(-1,3);N=N.reshape(-1,3)
    pairs=cKDTree(P).query_pairs(.24*(1+1.e-12),output_type='ndarray')
    labels=np.r_[edges,centers]
    def mark(i):
        ri,pi=divmod(int(i),len(phi));return [float(labels[ri]),float(phi[pi])]
    worst=0.;sign=0;marks=None
    for start in range(0,len(pairs),8192):
        i,j=pairs[start:start+8192].T;d=P[j]-P[i];rr=np.einsum('ij,ij->i',d,d)
        if (rr==0).any():
            ix=int(np.flatnonzero(rr==0)[0]);return dict(coincident=[mark(i[ix]),mark(j[ix])],max_absolute_ratio=float(worst),witness=marks)
        for src,v in ((i,d),(j,-d)):
            with np.errstate(divide='raise',invalid='raise'):
                z=.24*np.einsum('ij,ij->i',N[src],v)/rr
            ix=int(np.argmax(abs(z)))
            if abs(z[ix])>worst:
                worst=abs(float(z[ix]));sign=float(z[ix]);marks=[mark(src[ix]),mark(j[ix] if src is i else i[ix])]
    # For unenumerated distances >=2*tau the unit-normal Cauchy bound is <=1.
    return dict(coincident=None,enumerated_unordered=len(pairs),max_absolute_ratio=worst,signed_ratio=sign,witness=marks)


def hard_derivatives(s,phi,right,order):
    a=SCALE if right else 1.
    r=hard(float(s),right)
    v=1/(a*(1+r*r));vv=-2*r/(a*a*(1+r*r)**3)
    def cf(m):return m**order*np.cos(m*phi+order*np.pi/2)
    def sf(m):return m**order*np.sin(m*phi+order*np.pi/2)
    p=a*np.stack((r*cf(1)-r**3*cf(3)/3,r*sf(1)+r**3*sf(3)/3,r*r*cf(2)),axis=-1)
    dr=a*np.stack((cf(1)-r*r*cf(3),sf(1)+r*r*sf(3),2*r*cf(2)),axis=-1)
    ddr=a*np.stack((-2*r*cf(3),2*r*sf(3),2*cf(2)),axis=-1)
    if right:
        Q=np.array([[C0,0,D0],[0.,1.,0.],[-D0,0.,C0]])
        p=p@Q.T;dr=dr@Q.T;ddr=ddr@Q.T
        if order==0:p=p+np.array([0.,0.,.16])
    return np.array([p,dr*v,ddr*v*v+dr*vv])


class Atlas:
    """The actual fixed Fourier/quintic surface. Both grids and all angles observe these very coefficients."""
    def __init__(self,q,sign=1,nr=36,na=40):
        self.model=Model(6,1,nr,na,sign)
        self.q=np.asarray(q,dtype=float).reshape(36)
        y,t,tt,x,F,C=self.model.field(self.q)
        self.coeff=np.fft.rfft(np.stack((y,t,tt)),axis=2)/na
        self.freq=np.arange(self.coeff.shape[2]);self.mult=np.full(len(self.freq),2.)
        self.mult[[0,-1]]=1.
        self.edges=self.model.edges
        self.info=dict(maximum_right_raw_position=float(np.max(np.linalg.norm(x[-1]-self.model.p1,axis=1))),
                maximum_right_raw_frame=float(np.max(np.linalg.norm(F[-1]-self.model.f1,axis=(1,2)))),
                maximum_codazzi_gauss_samples=np.max(abs(C),axis=(0,1)).tolist(),
                weighted_codazzi_integrals=np.max(np.sum(self.model.ds[:,None,None]*abs(C),axis=0),axis=0).tolist())
        self.raw=dict(q=self.q,phi=self.model.phi,radial=self.edges,raw_position=x,raw_frame=F,curvature_equations=C)

    def six(self,s,phi):
        s=np.asarray(s,dtype=float);phi=np.asarray(phi,dtype=float)
        if not np.isfinite(s).all() or not np.isfinite(phi).all():raise ValueError('invalid registered marks')
        if s.min() < -5.e-14 or s.max()>L+5.e-14:raise ValueError('outside first material bridge')
        s=np.clip(s,0,L);idx=np.clip(np.searchsorted(self.edges,s,side='right')-1,0,len(self.edges)-2)
        h=self.edges[idx+1]-self.edges[idx];u=(s-self.edges[idx])/h
        phase=np.exp(1j*np.outer(self.freq,phi))
        out=[]
        for j in range(3):
            e=self.mult[:,None]*((1j*self.freq)**j)[:,None]*phase
            jets=np.einsum('dskc,kp->dspc',self.coeff,e,optimize=True).real
            for i,ss in enumerate(self.edges):
                if ss<=EPS or ss>=L-EPS:
                    jets[:,i]=hard_derivatives(ss,phi,ss>=L-EPS,j)
            l,r=jets[:,idx],jets[:,idx+1];hh=h[:,None,None]
            ctrl=np.stack((l[0],l[0]+hh*l[1]/5,l[0]+2*hh*l[1]/5+hh**2*l[2]/20,
                     r[0]-2*hh*r[1]/5+hh**2*r[2]/20,r[0]-hh*r[1]/5,r[0]),axis=1)
            arr=[]
            for d in range(3-j):
                n=5-d;w=np.column_stack([comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)])
                val=np.einsum('si,sipc->spc',w,ctrl,optimize=True)
                for ii in np.flatnonzero((s<=EPS)|(s>=L-EPS)):
                    val[ii]=hard_derivatives(s[ii],phi,s[ii]>=L-EPS,j)[d]
                arr.append(val)
                if d<2-j:ctrl=n*np.diff(ctrl,axis=1)/hh[:,None,:,:]
            out.append(arr)
        return np.stack((out[0][0],out[0][1],out[1][0],out[0][2],out[1][1],out[2][0]))


def initial():
    z=np.zeros((2,6,3))
    z[0,:,0]=[.5,1.4,1.,-.9,-1.6,-2.]
    z[1,:,0]=[-.45,-1.05,-.95,.35,.35,0.]
    z[1,:,2]=[.05,-.25,-.42,.28,.15,0.]
    return z.ravel()


def measure(atlas,s,p,marks=None):
    y,t,v,ss,sp,pp=atlas.six(s,p)
    D=gram_radius(s)[0][:,None];vn=v/D[:,:,None]
    E=np.sum(t*t,axis=2);F=np.sum(t*vn,axis=2);G=np.sum(vn*vn,axis=2)
    gram=np.stack((E-1,F,G-1),axis=-1)
    area=np.cross(t,v);det=np.sum(area*area,axis=2)
    if np.min(det)<1.e-18 or not np.isfinite(det).all():raise ValueError('surface has an unresolved material normal')
    N=area/np.sqrt(det)[:,:,None];l=np.sum(ss*N,axis=2);b=np.sum(sp*N,axis=2);c=np.sum(pp*N,axis=2)
    tr=(G*D**2*l-2*F*D*b+E*c)/det;ga=(l*c-b*b)/det
    curvature=np.abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-ga))
    eig=np.abs((E+G)/2-1)+np.hypot((E-G)/2,F)
    if marks is None:
        ball=contacts(y,N,s,np.array([]),p)
        ij=np.unravel_index(np.argmax(curvature),curvature.shape)
        marks=dict(curvature=[int(ij[0]),int(ij[1])],sphere=None)
        if ball['witness'] is not None:
            marks['sphere']=[[int(np.where(s==ss0)[0][0]),int(np.where(p==p0)[0][0])] for ss0,p0 in ball['witness']]
    else:ball=None
    idx=tuple(marks['curvature'])
    if marks['sphere'] is None:ratio=0.
    else:
        i,j=map(tuple,marks['sphere']);d=y[j]-y[i];rr=float(d@d)
        if rr==0:raise ValueError('distinct true curve labels coincide at a fixed contact')
        ratio=.24*float(N[i]@d)/rr
    rows=np.r_[gram.ravel()/np.sqrt(gram.size),.075*max(0,curvature[idx]*.12-1),.16*max(0,abs(ratio)-1)]
    raw=atlas.raw;model=atlas.model
    x=raw['raw_position'][-1]-model.p1;f=raw['raw_frame'][-1]-model.f1
    eq=raw['curvature_equations'][:,:,:2]
    mass=np.cumsum(model.ds[:,None,None]*eq,axis=0)
    rows=np.r_[rows,.28*x.ravel()/np.sqrt(x.size),.10*f.ravel()/np.sqrt(f.size),
               .018*mass.ravel()/np.sqrt(mass.size)]
    return rows,dict(merit=float(rows@rows),maximum_relative_gram=float(eig.max()),
               maximum_all_principal=float(curvature.max()),minimum_relative_area=float((np.sqrt(det)/D).min()),
               ordered_pairs=ball,labels=marks,raw=atlas.info)
