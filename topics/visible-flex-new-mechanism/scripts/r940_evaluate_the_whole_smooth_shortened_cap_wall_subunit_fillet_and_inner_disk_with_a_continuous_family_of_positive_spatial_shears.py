"""Continuous upper half of the shortened cap with a subunit fillet and compact positive coordinate shears."""
import numpy as np
from itertools import product
from scipy import sparse
from scipy.sparse.linalg import lsmr
import r940_compare_the_two_whole_physical_cap_disks_using_actual_scanline_steiner_points_even_in_the_terminal_thin_core as cap
p=cap.p;g=cap.g
H=p.H;R=.9932;ratio=R/p.prior.R;ey=np.array([0.,1.,0.]);guard=33/32
step=np.array([.75,.25,.75]);origin=np.array([-9.,guard+2*step[1],-3.75]);dims=(26,15,19)
def sm(t):
    u=np.clip(t,0.,1.);i=(t>0)&(t<1)
    return u**3*(10+u*(-15+6*u)),30*u*u*(1-u)**2*i,60*u*(1-u)*(1-2*u)*i
def scalar(w,k):
    return w*np.asarray(k)[:,None]
def raw(l,y,body):
    W=body.eval(l,y);soft=l>g.LH
    if not soft.any():return W
    ll=l[soft];yy=y[soft];C=body.eval(ll,ll*0);by,f,q=g.parent.new_transverse(yy,body.lam)
    qp=.036*np.maximum(abs(yy)-.5,0)**2;dy=np.sqrt(1-(q/body.lam)**2)
    phi=2*np.arcsin(body.h);v=np.array([body.h/body.lam-g.P*np.cos(phi),0.,body.c/body.lam+g.P*np.sin(phi)])
    h0,d0,e0=sm((ll-g.LH)/1.5);h1,d1,e1=sm((2*g.H-(ll-g.LH))/1.5)
    U=(1-h0)[:,None]*(v*g.M)+(1-h1)[:,None]*v
    Us=(-d0[:,None]*(v*g.M)+d1[:,None]*v)/1.5
    Uss=(-e0[:,None]*(v*g.M)-e1[:,None]*v)/1.5**2
    W[:,soft]=np.stack((C[0]+by[:,None]*ey+scalar(U,f),C[1]+scalar(Us,f),
        dy[:,None]*ey+scalar(U,q),C[3]+scalar(Uss,f),scalar(Us,q),
        -(q*qp/(body.lam**2*dy))[:,None]*ey+scalar(U,qp)))
    return W
def wall(l,y,b):
    C=b.eval(l,l*0);D=raw(l,y,b);Z=np.zeros_like(D);Z[0]=C[0]+y[:,None]*ey;Z[1]=C[1];Z[2]=ey;Z[3]=C[3];D-=Z
    w,wp,wpp=g.rim_width(l);d=H-w-.025;t=1+(y-H)/d
    ss,first,second=sm(t);h=1-ss;tl=(y-H)*wp/d**2;ty=1/d
    hl=-first*tl;hy=-first*ty
    hll=-second*tl**2-first*(y-H)*(wpp/d**2+2*wp**2/d**3)
    hly=-second*tl*ty-first*wp/d**2;hyy=-second*ty**2
    X=Z+D*h[None,:,None];X[1]+=scalar(D[0],hl);X[2]+=scalar(D[0],hy)
    X[3]+=2*scalar(D[1],hl)+scalar(D[0],hll)
    X[4]+=scalar(D[1],hy)+scalar(D[2],hl)+scalar(D[0],hly)
    X[5]+=2*scalar(D[2],hy)+scalar(D[0],hyy)
    return fromW(X)
def fromW(X):
    T=np.stack((X[1],X[2]),axis=1);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    B=-np.einsum('ij,nij->in',N,X[3:]);I=np.zeros((len(N),2,2));I[:,0,0]=B[:,0];I[:,0,1]=I[:,1,0]=B[:,1];I[:,1,1]=B[:,2]
    return X[0],T,N,I
def fillet(l,t,b):
    W=b.eval(l,l*0);V=W[1];U=np.cross(V,W[2]);kap=np.einsum('ij,ij->i',U,W[3])
    a,h,theta,kk=p.prior.profile(t);a=a*ratio;h=h*ratio;kk=kk/ratio
    L=R*np.pi/(2*(1-p.prior.EDGE));c=np.cos(theta);s=np.sin(theta);speed=1-a*kap
    X=W[0]+scalar(U,a)+(H+h)[:,None]*ey;T=np.stack((scalar(V,speed),L*(scalar(U,s)+c[:,None]*ey)),axis=1)
    N=scalar(U,c)-s[:,None]*ey;II=np.zeros((len(l),2,2));II[:,0,0]=-speed*kap*c;II[:,1,1]=-L*L*kk
    return X,T,N,II
def top(xz):
    a,b,*_=p.prior.profile(np.array([1.]));X=np.column_stack((xz[:,0],np.full(len(xz),H+ratio*b[0]),xz[:,1]))
    T=np.tile(np.eye(3)[[0,2]],(len(xz),1,1));N=np.tile(-ey,(len(xz),1))
    return X,T,N,np.zeros((len(xz),2,2))
def cub(t):
    u=abs(t);v=np.maximum(2-u,0);inner=u<1;sign=np.sign(t)
    return (np.where(inner,2/3-u*u+.5*u**3,v**3/6),sign*np.where(inner,-2*u+1.5*u*u,-.5*v*v),np.where(inner,-2+3*u,v))
def factors(X):
    t=(X-origin)/step;i=np.floor(t).astype(int)-1
    return i,[[cub(t[:,j]-i[:,j]-a) for a in range(4)] for j in range(3)]
def entries(X):
    i,B=factors(X)
    for a in product(range(4),repeat=3):
        q=i+np.array(a);use=np.all((q>=0)&(q<dims),axis=1);ids=np.flatnonzero(use)
        if len(ids):
            ix=np.ravel_multi_index(q[ids].T,dims);yield ids,ix,tuple(B[j][a[j]] for j in range(3))
def design(X):
    r=[];c=[];v=[]
    for ids,ix,g0 in entries(X):
        r.append(ids);c.append(ix);v.append(g0[0][0][ids]*g0[1][0][ids]*g0[2][0][ids])
    if not r:return sparse.csr_matrix((len(X),np.prod(dims)))
    return sparse.coo_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(len(X),np.prod(dims))).tocsr()
def deriv(X,coef):
    f=np.zeros(len(X));gr=np.zeros((len(X),3));hh=np.zeros((len(X),3,3))
    co=coef.ravel()
    for ids,ix,gs in entries(X):
        val=co[ix];a,b,c=[[v[ids] for v in s] for s in gs];f[ids]+=val*a[0]*b[0]*c[0]
        for j in range(3):
            h=[a[0],b[0],c[0]];h[j]=[a,b,c][j][1]/step[j];gr[ids,j]+=val*h[0]*h[1]*h[2]
            for k in range(j,3):
                order=[0,0,0];order[j]+=1;order[k]+=1
                vv=val*a[order[0]]*b[order[1]]*c[order[2]]/(step[j]*step[k]);hh[ids,j,k]+=vv
                if k!=j:hh[ids,k,j]+=vv
    return f,gr,hh
def speed_cost(c,j):
    pad=[(0,0)]*3;pad[j]=(1,1)
    return float(np.max(abs(np.diff(np.pad(c,pad),axis=j)))/step[j])
def fit(X,Y,cycles,orders):
    X=X.copy();layers=[];hist=[];fixed=X[:,1]<=guard
    for i in range(cycles):
        for j in orders:
            A=design(X);ok=np.unique(A.indices);S=A[:,ok].tocsc();c=np.zeros(np.prod(dims))
            if len(ok):c[ok]=lsmr(S,Y[:,j]-X[:,j],damp=.044,atol=3e-9,btol=3e-9,maxiter=120)[0]
            c=c.reshape(dims);cost=speed_cost(c,j);c*=min(.8,.66/max(1e-12,cost));X[:,j]+=A@c.ravel()
            assert speed_cost(c,j)<.67
            layers.append(c);hist.append(dict(axis=int(j),speed_cost=speed_cost(c,j),rms=float(np.sqrt(np.mean((X-Y)**2))),maximum=float(np.linalg.norm(X-Y,axis=1).max())))
    return X,layers,hist
def apply(frame,co,orders,factor=1.):
    X,T,N,II=[v.copy() for v in frame]
    for j,c in zip(orders,co):
        f,gr,h=deriv(X,c*factor);d=1+gr[:,j];nu=N[:,j]/d
        nn=N-nu[:,None]*gr;s=np.linalg.norm(nn,axis=1);hn=np.einsum('fai,fij,fbj->fab',T,h,T)
        II=(II-nu[:,None,None]*hn)/s[:,None,None];N=nn/s[:,None]
        T[:,:,j]+=np.einsum('fi,fai->fa',gr,T);X[:,j]+=f
    return X,T,N,II
def points(X,co,orders,factor=1.):
    X=X.copy()
    for j,c in zip(orders,co):X[:,j]+=factor*(design(X)@c.ravel())
    return X
def coeff_at(lam,saved):
    # Interpolate fields before their spatial composition, preserving every coordinate-speed bound.
    a=(1-lam)/.49 if lam>=.51 else (.51-lam)/.49;j=0 if lam>=.51 else 1
    h=float(sm(np.asarray(np.clip(a,0.,1.)))[0]);return (1-h)*saved[j]+h*saved[j+1]
