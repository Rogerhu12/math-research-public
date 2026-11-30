"""Direct rational periodic curvature and direct Cartesian angular jets at every requested material angle."""
from collections import OrderedDict
from functools import lru_cache
from math import comb,factorial
from pathlib import Path
import hashlib
import json

import numpy as np
import r938_adaptive_positive_axis_and_complete_period_moment_correction as axis
import r938_lifted_ray_axis_and_correctly_oriented_material_arrays as lift
import r938_integrated_polar_codazzi_with_two_endpoint_moments as single
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,gram_radius,hard,SCALE,hat
from r938_periodic_darboux_whole_first_bridge_and_physical_six import hard_derivatives,blend,angular

VERSION='R938-resolved-axis-and-moving-angular-poles-with-division-free-ordered-contacts-v2'
DIMS=37
# (left modulus, radial change, left angle, angular change, radial basis, column, amplitude)
POLES=[(.60,.08,np.pi/11,.31,2,0,.035),
       (.28,.04,np.pi/7,-.27,0,25,.065),(.35,.04,3*np.pi/7,.21,0,28,.065),
       (.42,.04,5*np.pi/7,-.19,1,31,.065),(.49,.04,2*np.pi/7,.24,1,34,.065)]


def mul(a,b):
    return np.stack([sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))])


def tail_jets(phi,r,offset):
    """Ordinary derivatives through order four of (1-cos(y))² times the Poisson kernel."""
    y=phi-lift.ANGLE
    cos=np.stack([np.cos(y+k*np.pi/2)/factorial(k) for k in range(5)])
    c2=np.stack([np.cos(y-offset+k*np.pi/2)/factorial(k) for k in range(5)])
    z=-cos;z[0]+=1.;den=-2*r*c2;den[0]+=1+r*r
    inv=np.zeros_like(den);inv[0]=1/den[0]
    for k in range(1,5):inv[k]=-sum(den[j]*inv[k-j] for j in range(1,k+1))/den[0]
    out=(1-r*r)*mul(mul(z,z),inv)
    return out*np.asarray([factorial(i) for i in range(5)]).reshape((5,)+(1,)*(out.ndim-1))


@lru_cache(maxsize=6)
def table_tail(edges):
    e=np.array(edges);s=np.unique(np.r_[e,(e[:-1]+e[1:])/2]);x,w=np.polynomial.legendre.leggauss(12)
    half=np.diff(s)/2;p2=s[:-1,None]+half[:,None]*(1+x);ws=half[:,None]*w;p=p2.ravel();ds=ws.ravel()
    D,U,*_=gram_radius(p);d,u,*_=gram_radius(s)
    hh=np.r_[np.cumsum(np.sum(ws/D.reshape(p2.shape)**2,axis=1)[::-1])[::-1],0.]
    part=(s[1:,None]-p2)/2;sub=p2[:,:,None]+part[:,:,None]*(1+x)
    d2=gram_radius(sub.ravel())[0].reshape(sub.shape)
    H=(hh[1:,None]+part*np.sum(w/d2**2,axis=2)).ravel()
    def basis(t,d,u,H):
        f=np.stack((d,u,d*H),axis=1)
        win=lift.turn((t-.09)/.12)[0]*lift.turn((L-.09-t)/.12)[0]
        return f,win[:,None]*f,lift.profiles(t,8)[0][:,[2,5,3]]
    f,wf,v=basis(p,D,U,H);_,wn,vn=basis(s,d,u,hh)
    matrix=(f.T*ds)@wf
    return s,p,ws,D,U,H,d,hh,f,wf,wn,v,vn,matrix


@lru_cache(maxsize=4)
def tail_angular(edges,pbytes):
    """Evaluate the full radial projection separately at every real material angle."""
    s,p,weights,D,U,H,d,hs,f,wf,wn,bp,bs,matrix=table_tail(edges)
    phi=np.frombuffer(pbytes,dtype='<f8')
    nphi=len(phi)
    if nphi>30:
        chunks=[tail_angular(edges,np.ascontiguousarray(phi[k:k+30],dtype='<f8').tobytes()) for k in range(0,nphi,30)]
        return np.concatenate([a for a,b in chunks],axis=3),max(b for a,b in chunks)
    out=np.empty((3,3,len(s),nphi,len(POLES)))
    worst=0.
    weighted=f.T*weights.ravel()
    def prefix(x):
        rows=x.reshape(5,len(s)-1,weights.shape[1],nphi)
        integrals=(rows*weights[None,:,:,None]).sum(axis=2)
        return np.concatenate([np.zeros((5,1,nphi)),integrals.cumsum(axis=1)],axis=1)
    def raw(t,basis,pars):
        p0,dp,b,db,j,_,_=pars
        v=t[:,None]/L
        return tail_jets(phi[None,:],p0+dp*v,b+db*v)*basis[None,:,j,None]
    for slot,pars in enumerate(POLES):
        z=raw(p,bp,pars)
        z2=z.transpose(1,0,2).reshape(len(p),-1)
        alpha=np.linalg.solve(matrix,weighted@z2)
        projected=z2-wf@alpha
        residual=weighted@projected
        if not np.isfinite(residual).all():raise ArithmeticError('nonfinite moving-pole terminal moment')
        worst=max(worst,float(np.max(abs(residual))))
        v=projected.reshape(len(p),5,nphi).transpose(1,0,2)
        vn=raw(s,bs,pars)-(wn@alpha).reshape(len(s),5,nphi).transpose(1,0,2)
        I=prefix(D[None,:,None]*v)
        J=prefix(U[None,:,None]*v)
        B=prefix((D*H)[None,:,None]*v)
        for j in range(3):
            out[j,0,:,:,slot]=pars[-1]*vn[j]
            out[j,1,:,:,slot]=pars[-1]*I[j+1]/d[:,None]**2
            out[j,2,:,:,slot]=pars[-1]*(J[j]+B[j+2]-hs[:,None]*I[j+2])/d[:,None]
    if worst>1.e-8:raise ArithmeticError('angularly resolved terminal moment debit: '+str(worst))
    return out,worst


@lru_cache(maxsize=6)
def angular_ops(edges,key,pbytes,ord):
    phi=np.frombuffer(pbytes,dtype='<f8');arr=lift.transfer(edges);en=np.array(edges)
    s=en if key=='edge' else (en[:-1]+en[1:])/2
    ix=np.searchsorted(arr.nodes,s);nf=np.arange(lift.FREQ+1)
    phase=np.exp(1j*np.outer(nf,phi))*(1j*nf[:,None])**ord;phase[1:]*=2
    op=np.einsum('bsnc,np->bspc',arr.values[:,ix],phase,optimize=True).real
    tails=tail_angular(edges,pbytes)[0][ord]
    for slot,pars in enumerate(POLES):
        op[:,:,:,pars[-2]]+=tails[:,:,:,slot][:,ix,:]
    op[:,:,:,0]+=axis.evaluation(edges,phi,ord)[:,ix,:]
    hard_pts=np.flatnonzero((s<=EPS)|(s>=L-EPS))
    for i in hard_pts:
        right=s[i]>=L-EPS;rad=hard(s[i],right)
        mag=2/((SCALE if right else 1.)*(1+rad*rad)**2)
        c=2**ord*np.cos(2*phi+ord*np.pi/2);t=2**ord*np.sin(2*phi+ord*np.pi/2)
        op[:,i]=0.;op[:,i,:,0]=np.stack((mag*c,-mag*t,-mag*c))
    return op


def jproduct(a,b,func=np.matmul):
    return np.stack((func(a[0],b[0]),func(a[1],b[0])+func(a[0],b[1]),
               func(a[2],b[0])+func(a[1],b[1])+func(a[0],b[2])))


def scl(s,a,n):return jproduct(s.reshape(s.shape+(1,)*n),a,np.multiply)
def cross(a,b):return jproduct(a,b,np.cross)
def mv(a,b):return jproduct(a,b,lambda m,v:np.einsum('...ij,...j->...i',m,v))
def trans(a):return a.swapaxes(-1,-2)


def sine_jet(z,n):
    """Normalized angular Taylor coefficients, holomorphic also in the shape controls."""
    t=z[0];mask=abs(t)<=1.;f=np.empty_like(t);d=f.copy();dd=f.copy()
    cf=np.array([(-1.)**j/factorial(2*j+n) for j in range(14)])
    for i,out in ((0,f),(1,d),(2,dd)):
        out[mask]=np.polynomial.polynomial.polyval(t[mask],np.polynomial.polynomial.polyder(cf,i))
    b=t[~mask];x=np.sqrt(b);sf=np.sin(x)/x;gf=2*np.sin(x/2)**2/b;jf=(1-sf)/b
    fp=(np.cos(x)-sf)/(2*b);gp=(sf-2*gf)/(2*b);jp=(gf-3*jf)/(2*b)
    f[~mask],d[~mask],dd[~mask]=((sf,fp,-sf/(4*b)-3*fp/(2*b)),(gf,gp,(fp-4*gp)/(2*b)),
                         (jf,jp,(gp-5*jp)/(2*b)))[n-1]
    return np.stack((f,d*z[1],d*z[2]+.5*dd*z[1]**2))


def hard_frame(s,phi,side):
    zz=np.stack([hard_derivatives(s,phi,side,j)/factorial(j) for j in range(4)])
    p=zz[:3,0];t=zz[:3,1];D=gram_radius(np.array([s]))[0][0]
    b=zz[1:,0]*np.arange(1,4)[:,None,None]/D
    return p,np.stack((t,b,cross(t,b)),axis=-1)


class Model(lift.Model):
    def __init__(self,n,m,nr,na,sign):
        self.n,self.m,self.sign=n,m,sign
        # Splitting at all source knots keeps the quadrature and the two physical meshes on one field.
        e=np.sort(np.r_[np.linspace(0,L,nr+1),EPS,2*EPS,.018,.05,EPS+.065,EPS+lift.BAND,.09,.21,
                    L-.21,L-.09,L-EPS-lift.BAND,L-EPS-.065,L-.05,L-.018,L-2*EPS,L-EPS,lift.knots(22)*L,lift.knots(8)*L,axis.correction()[0]])
        self.edges=e[np.r_[True,np.diff(e)>8*np.finfo(float).eps]];self.ds=np.diff(self.edges);self.s=(self.edges[:-1]+self.edges[1:])/2
        self.phi=2*np.pi*np.arange(na)/na;self.meta={key:gram_radius(x) for key,x in (('edge',self.edges),('center',self.s))}
        self.p0,self.f0=lift.hard_state(0.,self.phi,False);self.p1,self.f1=lift.hard_state(L,self.phi,True)
        self.hard={}
        for i,(a,b) in enumerate(zip(self.edges[:-1],self.edges[1:],strict=True)):
            if a<L-EPS and b>EPS:continue
            side=a>=L-EPS;p,f=lift.hard_state(a,self.phi,side);q,g=lift.hard_state(b,self.phi,side)
            ft=f.transpose(0,2,1);self.hard[i]=(ft@g,np.einsum('aij,aj->ai',ft,q-p))
        self.table=lift.transfer(tuple(self.edges))
        self.vec=np.exp(1j*np.outer(np.arange(lift.FREQ+1),self.phi));self.vec[1:]*=2
        self.index={key:np.searchsorted(self.table.nodes,x) for key,x in (('center',self.s),('edge',self.edges))}


    def operators(self,key,phi,j=0):
        return angular_ops(tuple(self.edges),key,np.ascontiguousarray(phi,dtype='<f8').tobytes(),j)
    def fields_at(self,q,key,phi,j):
        op=self.operators(key,phi,j)
        return np.einsum('bspc,c->bsp',op,np.r_[1.,q],optimize=True)
    def fields(self,q,key):
        k,o,a=self.fields_at(q,key,self.phi,0);t=(k+a)/2;v=np.hypot((k-a)/2,o)
        return k,o,a,t+v,t-v
    def field(self,q):
        y,t,tt,X,F,C=super().field(q)
        k,o,*_=self.fields(q,'center')
        kp,op,_=self.fields_at(q,'center',self.phi,1)
        C[:,:,0]+=op-angular(o);C[:,:,1]+=angular(k)-kp
        return y,t,tt,X,F,C


def direct_jets(m,q,phi):
    phi=np.asarray(phi,float);edges=m.edges
    angular_values=np.stack([m.fields_at(q,'center',phi,j)/factorial(j) for j in range(3)])
    k,o=angular_values[:,0],angular_values[:,1];ds=m.ds[None,:,None]
    twist=np.stack((o,-k,np.zeros_like(k)),axis=-1)*ds[:,:,:,None]
    S=hat(twist);S2=jproduct(S,S)
    norm=jproduct(twist,twist,np.multiply).sum(axis=-1)
    f,g,j=[sine_jet(norm,n) for n in (1,2,3)]
    R=scl(f,S,2)+scl(g,S2,2);R[0]+=np.eye(3)
    v=scl(g,S[...,0],1)+scl(j,S2[...,0],1);v[0,...,0]+=1.;v*=ds[:,:,:,None]
    x,F=hard_frame(0.,phi,False);xs=[x];fs=[F];xr,Fr=hard_frame(L,phi,True)
    for i,(lo,hi) in enumerate(zip(edges[:-1],edges[1:],strict=True)):
        r=R[:,i];u=v[:,i]
        if hi<=EPS or lo>=L-EPS:
            side=lo>=L-EPS;xa,fa=hard_frame(lo,phi,side);xb,fb=hard_frame(hi,phi,side)
            r=jproduct(trans(fa),fb);u=mv(trans(fa),xb-xa)
        x=x+mv(F,u);F=jproduct(F,r);xs.append(x);fs.append(F)
    X=np.stack(xs,axis=1);Fs=np.stack(fs,axis=1);Q=jproduct(Fr,trans(F))
    Q=Q[:,None];dr=mv(Q,X-X[:,-1:])+xr[:,None]-X
    T=Fs[...,0];N=Fs[...,2]
    ke=np.stack([m.fields_at(q,'edge',phi,j)[0]/factorial(j) for j in range(3)])
    Ts=scl(ke,N,1);dT=mv(Q,T)-T;dTs=mv(Q,Ts)-Ts
    w,wp,wpp=[x[None,:,None,None] for x in blend(edges)]
    out=np.stack((X+w*dr,T+wp*dr+w*dT,Ts+wpp*dr+2*wp*dT+w*dTs),axis=1)
    for i,t in enumerate(edges):
        if t<=EPS or t>=L-EPS:
            for j in range(3):out[j,:,i]=hard_derivatives(t,phi,t>=L-EPS,j)/factorial(j)
    return out


def registered_surface(m,q,s,p):
    s=np.asarray(s,float);p=np.asarray(p,float)
    if not np.isfinite(s).all() or not np.isfinite(p).all() or np.any((s< -5.e-14)|(s>L+5.e-14)):
        raise ValueError('invalid registered surface labels')
    s=np.clip(s,0,L);ix=np.clip(np.searchsorted(m.edges,s,side='right')-1,0,len(m.edges)-2)
    h=m.edges[ix+1]-m.edges[ix];u=(s-m.edges[ix])/h;hh=h[:,None,None];data=direct_jets(m,q,p)
    out=[]
    for j in range(3):
        v=data[j]*factorial(j);l,r=v[:,ix],v[:,ix+1]
        c=np.stack((l[0],l[0]+hh*l[1]/5,l[0]+2*hh*l[1]/5+hh**2*l[2]/20,
                   r[0]-2*hh*r[1]/5+hh**2*r[2]/20,r[0]-hh*r[1]/5,r[0]),axis=1);a=[]
        for d in range(3-j):
            n=5-d;w=np.stack([comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)],axis=1)
            v=np.einsum('si,sipc->spc',w,c,optimize=True)
            for i in np.flatnonzero((s<=EPS)|(s>=L-EPS)):v[i]=hard_derivatives(s[i],p,s[i]>=L-EPS,j)[d]
            a.append(v)
            if d<2-j:c=n*np.diff(c,axis=1)/hh[:,None]
        out.append(a)
    return np.stack((out[0][0],out[0][1],out[1][0],out[0][2],out[1][1],out[2][0]))


class Atlas:
    def __init__(self,q,sign=1,nr=36,na=40):
        self.q=np.asarray(q,float).copy();self.model=m=Model(6,1,nr,na,sign);self.edges=m.edges
        _,_,_,X,F,C=m.field(self.q)
        self.raw=dict(q=self.q,phi=m.phi,radial=m.edges,raw_position=X,raw_frame=F,curvature_equations=C)
        self.info=dict(m.table.details,resolved_axis=axis.correction()[3],tail_terminal_three_moment_debit=tail_angular(tuple(m.edges),np.ascontiguousarray(m.phi,dtype='<f8').tobytes())[1],
                  peak_raw_endpoint_position=float(np.max(np.linalg.norm(X[-1]-m.p1,axis=1))),
                  peak_raw_endpoint_frame=float(np.max(np.linalg.norm(F[-1]-m.f1,axis=(1,2)))),
                  maximum_codazzi_gauss_samples=np.max(abs(C),axis=(0,1)).tolist(),angular_truncation_of_cartesian_position=False,
                  exact_continuous_isometry=False)
        if np.all(self.q==0) and len(m.phi)%4==0:
            ia=len(m.phi)//4;true=axis.operands(np.asarray(json.loads(Path('selected-actual-ray.json').read_bytes())['q']),m.s)
            tk,to,_,large,other=true;ta=large+other-tk
            actual=m.fields(self.q,'center')
            self.info['actual_integrated_axis_component_errors']=[float(np.max(abs(actual[j][:,ia]-v))) for j,v in enumerate((tk,to,ta))]
            self.info['actual_integrated_axis_endpoint_position_error']=float(np.linalg.norm(X[-1,ia]-m.p1[ia]))
            self.info['actual_integrated_axis_endpoint_frame_error']=float(np.linalg.norm(F[-1,ia]-m.f1[ia]))
        self.cache=OrderedDict()
    def six(self,s,p):
        key=(np.ascontiguousarray(s,dtype='<f8').tobytes(),np.ascontiguousarray(p,dtype='<f8').tobytes())
        if key not in self.cache:
            self.cache[key]=registered_surface(self.model,self.q,s,p)
            if len(self.cache)>18:self.cache.popitem(last=False)
        return self.cache[key]
    def derivative(self,d):
        parent=self
        class Variation:
            def six(self,s,p):
                # The transfer, three hard lifts, and true angular jets are holomorphic in the real shape coefficients.
                return registered_surface(parent.model,parent.q+1j*2.**-65*np.asarray(d),s,p).imag/2.**-65
        return Variation()


class World(lift.World):
    def cached(self,q):
        key=np.asarray(q,dtype='<f8').tobytes()
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        at=Atlas(q);self.cache[key]=at
        if len(self.cache)>32:self.cache.popitem(last=False)
        return at


class Candidate(lift.Candidate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);old=self.world
        self.world=World.__new__(World);self.world.__dict__.update(vars(old));self.port_id=[VERSION,self.port_id,POLES]
