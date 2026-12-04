"""Rotating-frame positive convolution and actual longitude-dependent bends of a clamped Cartesian latitude."""
import numpy as np
from scipy.interpolate import BSpline
import r938_fit_the_true_radial_speed_and_the_curvature_vector_of_every_spatial_latitude_on_a_registered_wide_annulus as rings
geom=rings.geom
orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def gen(W):
    V=np.zeros_like(W);V[...,0]=-W[...,1];V[...,1]=W[...,0];return V

def rot(W,q):
    f=np.cos(q);g=np.sin(q);V=W.copy()
    V[...,0]=f*W[...,0]-g*W[...,1];V[...,1]=g*W[...,0]+f*W[...,1]
    return V

def parent_data(field,y,u,p):
    left=geom.left_traces(field.source,1/512,u,1.);right=geom.right_traces(field.cap,1.,u)
    H=geom.controls(left,right,field.L)
    alpha=p.reshape(field.cols,len(field.labels));n=len(y);m=len(u)
    out=[];split=[]
    for i,j in orders:
        B=geom.basis(y,5,i)/field.L**i
        # The six terms are the two endpoint position, tangent and acceleration functions.
        Bs=B*0
        def component(source,side,radial):
            width=field.L
            if side==1:
                V=B[:,::-1]
                sign=(-1)**radial
            else:
                V=B;sign=1
            f=[V[:,:3].sum(axis=1),width*(V[:,1]+2*V[:,2])/5,width**2*V[:,2]/20][radial]*sign
            return f[:,None,None]*source[radial,j][None]
        parts=[component(source,side,k) for side,source in enumerate((left,right)) for k in range(3)]
        D=field.B(y,nu=i)@alpha/field.L**i
        vv=np.zeros((n,m,3))
        for a,(axis,f) in enumerate(field.labels):
            v=np.sin(f*u+j*np.pi/2) if axis==1 else np.cos(f*u+j*np.pi/2)
            vv[:,:,axis]+=D[:,a,None]*(v*f**j)
        parts.append(vv);out.append(sum(parts));split.append(parts if (i,j)==(0,2) else [])
    return np.stack(out),split[-1]

def weight(W,b):
    d0,d1,d2=[v[:,None,None] for v in b]
    C=W*d0[None];C[1]+=d1*W[0];C[3]+=2*d1*W[1]+d2*W[0];C[4]+=d1*W[2]
    return C

def twist(W,t):
    a,d,h=[v[:,None] for v in t]
    X=rot(W,a);J=gen(X);K=gen(J)
    X[1]+=d[:,:,None]*J[0]
    X[3]+=2*d[:,:,None]*J[1]+h[:,:,None]*J[0]+d[:,:,None]**2*K[0]
    X[4]+=d[:,:,None]*J[2]
    return X

class Swirl:
    def __init__(self,parent,co,y,u,knots,orders0,shifts):
        self.L=parent.L;self.y=y;self.u=u;self.P=parent;self.co=co
        self.base,self.parts=parent_data(parent,y,u,co)
        t=np.r_[np.zeros(6),knots,np.ones(6)]
        self.b=BSpline(t,np.eye(len(t)-6)[:,3:-3],5)
        self.basis=np.stack([self.b(y,nu=i)/self.L**i for i in range(3)])
        self.nr=self.basis.shape[-1];self.ns=len(orders0);self.nang=len(u);self.shape=len(y),len(u)
        self.O=len(orders0)+4;self.n=self.nr*self.O
        delta=2*np.pi*np.arange(shifts)/shifts
        filters=[]
        for m in orders0:
            h=np.ones(shifts)*(m+1)
            h[1:]=np.sin((m+1)*delta[1:]/2)**2/((m+1)*np.sin(delta[1:]/2)**2)
            filters.append(h/h.sum())
        ff=np.array(filters);band=np.zeros((len(orders0),)+self.base.shape)
        for j,v in enumerate(delta):
            if j==0:W=self.base
            else:W=rot(parent_data(parent,y,u+v,co)[0],-v)
            band+=ff[:,j,None,None,None,None]*W[None]
        self.filtered=band-self.base
        zero=np.zeros_like(self.base)
        form=[]
        for mode,axis in ((0,'radial'),(2,'radial'),(2,'vertical')):
            angular=np.cos(mode*u)
            vals=[angular,-mode*np.sin(mode*u),-mode**2*angular]
            radial=np.column_stack((np.cos(u),np.sin(u),0*u));angular=np.column_stack((-radial[:,1],radial[:,0],0*u))
            group=zero.copy()
            if axis=='radial':
                g0=vals[0][:,None]*radial;g1=vals[1][:,None]*radial+vals[0][:,None]*angular
                g2=(vals[2]-vals[0])[:,None]*radial+2*vals[1][:,None]*angular
            else:
                g0,g1,g2=(np.column_stack((0*u,0*u,a)) for a in vals)
            for slot,g in ((0,g0),(2,g1),(5,g2)):group[slot]=g[None]
            form.append(group)
        self.templates=[*self.filtered,*form]
        self.linear=[weight(g,self.basis[:,:,i]) for i in range(self.nr) for g in self.templates]
    def field(self,p,jac=False):
        co=p.reshape(self.nr,self.O);linear=co[:,:-1].ravel()
        W=self.base+sum((a*d for a,d in zip(linear,self.linear)),np.zeros_like(self.base))
        angle=np.einsum('ari,i->ar',self.basis,co[:,-1])
        X=twist(W,angle)
        if not jac:return X
        arr=[];i=0;ZX=gen(X)
        for j in range(self.nr):
            for _ in self.templates:
                arr.append(twist(self.linear[i],angle));i+=1
            arr.append(weight(ZX,self.basis[:,:,j]))
        D=[np.stack([v[k].reshape(-1,3) for v in arr],axis=1) for k in range(6)]
        return X,D

def phase_values(W,u):
    # Positive composite trapezoidal measures and a common phase origin on every leaf.
    X,T,U,A,M,C=W;v=np.linalg.norm(U,axis=2);e=U/v[:,:,None]
    a=rings.inner(T,e);m=np.linalg.norm(T-a[:,:,None]*e,axis=2);vs=rings.inner(M,e)
    du=2*np.pi/len(u)
    def primitive(arr):
        return np.column_stack((np.zeros(len(arr)),np.cumsum((arr[:,:-1]+arr[:,1:])*(du/2),axis=1)))
    p=v.mean(axis=1);ps=vs.mean(axis=1)
    J=primitive(v);Js=primitive(vs)
    return m,p,a-Js+J*(ps/p)[:,None]

def phase_threshold(W,y,u,P,L):
    m,p,A=phase_values(W,u);a=m*m;g=(p/P)**2
    def allowed(eps):
        l,r=1-eps,1+eps
        if max(a.max(),g.max())>r or min(a.min(),g.min())<l:return False,None
        w=(r-a)*(r-g[:,None])/r
        if l>0:w=np.minimum(w,(a-l)*(g[:,None]-l)/l)
        w=np.sqrt(np.maximum(0.,w))
        low=((A-w)/p[:,None]).max(axis=1);high=((A+w)/p[:,None]).min(axis=1)
        lo=np.trapezoid(low,y*L);hi=np.trapezoid(high,y*L)
        return bool(np.all(low<=high) and lo<=0<=hi),[float(lo),float(hi)]
    a0,b=0.,2.
    while not allowed(b)[0] and b<1e7:b*=2
    for _ in range(36):
        c=(a0+b)/2
        if allowed(c)[0]:b=c
        else:a0=c
    return dict(best_fixed_g=float(b),limiting_phase_integrals=allowed(b)[1],intrinsic_transverse_min=float(m.min()),
        transverse_max=float(m.max()),circumference_ratio=[float((p/P).min()),float((p/P).max())],maximum_phase_free_oscillation=float(np.ptp(A,axis=1).max()),
        any_angular_relabel_lower=float(np.max((a.max(axis=1)-a.min(axis=1))/(a.max(axis=1)+a.min(axis=1)))))
