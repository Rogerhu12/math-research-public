"""The complete intersection-core cap, its true material interfaces and new complete spatial deformation.
Jets are ordered X, X_s, X_t, X_ss, X_st, X_tt (s is arclength on the circular input).
"""
from pathlib import Path
import json,sys
import numpy as np
from numpy.polynomial.legendre import leggauss
import cycle
R=cycle.ROUND
B0=3.42
a=.18
width=1.50
amplitude=.00018
n40,w40=leggauss(40)

def bump(y):
    y=np.asarray(y,dtype=float)
    active=(abs(y)>a)&(abs(y)<a+width)
    z=np.clip(2*(abs(y)-a)/width-1.,-1.,1.)
    d=np.maximum(0.,1-z*z)
    q=amplitude*d**3*active
    p=-12*amplitude/width*z*d**2*np.sign(y)*active
    k=-24*amplitude/width**2*d*(1-5*z*z)*active
    return q,p,k

def move(J,lam):
    x=J[0];y=x[...,1];q,p,k=bump(y)
    m=np.broadcast_to(np.eye(3),x.shape[:-1]+(3,3)).copy()
    fy=np.sqrt(1-(p/lam)**2);m[...,1,1]=fy;m[...,2,1]=p/lam
    def load_position(z):
        end=np.clip(abs(z)-a,0.,width)/2
        _,dp,_=bump(a+end[...,None]*(1+n40))
        # Stable 1-sqrt(1-dp^2/lambda^2) for the compact horizontal lag.
        v=(dp/lam)**2
        return z-np.sign(z)*end*np.sum(w40*v/(1+np.sqrt(1-v)),axis=-1)
    Y=np.einsum('...ij,k...j->k...i',m,J)
    Y[0]=x.copy();Y[0,...,1]=load_position(y);Y[0,...,2]+=q/lam
    h=np.stack((0*y,-p*k/(lam*lam*fy),k/lam),axis=-1)
    for t,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        Y[t]+=h*J[i,...,1,None]*J[j,...,1,None]
    return Y

def evec(x,z,y=None):
    return np.stack((x,np.zeros_like(x) if y is None else y,z),axis=-1)
def scale(a,v):
    return a[...,None]*v
def mixed_normal(F):
    n=np.cross(F[1],F[2]);d=np.linalg.norm(n,axis=-1)
    return n/np.maximum(d,1e-200)[...,None],d
def metric(F):
    return np.einsum('i...a,j...a->...ij',F[1:3],F[1:3])
def curvature(F):
    n,d=mixed_normal(F);g=metric(F)
    h=np.einsum('i...a,...a->...i',F[3:6],n)
    b=(h[:,0]*g[:,1,1]+h[:,2]*g[:,0,0]-2*h[:,1]*g[:,0,1])/d**2
    K=(h[:,0]*h[:,2]-h[:,1]**2)/d**2
    g=np.sqrt(np.maximum(0.,b*b/4-K));return b/2-g,b/2+g,K

def curvej(s,lam):
    s=np.asarray(s,dtype=float)
    q=np.remainder(s,cycle.PERIMETER)
    idx=np.clip(np.floor(q/cycle.QUARTER).astype(int),0,3)
    flip=np.where(idx%2==0,1.,-1.)
    u=np.where(idx%2==0,q-idx*cycle.QUARTER,(1+idx)*cycle.QUARTER-q)
    X,T,k=cycle.curve(s*(2*np.pi/cycle.PERIMETER),lam)
    normal=np.stack((-T[:,1],T[:,0]),axis=1)
    b,ap=cycle.angle0(u);t=np.clip((u-cycle.BASE_START)/cycle.RAMP0,0.,1.)
    app=-30*t*t*(1-t)**2/(cycle.RAMP0*cycle.R0)
    v=np.sin(b);c=np.maximum(0.,np.cos(b));den=np.sqrt(np.maximum(1e-200,1-(lam*v)**2))
    if lam==1.:dk=app
    else:dk=lam*app*c/den-lam*(1-lam**2)*v*ap*ap/den**3
    args=cycle.lengths(float(lam));arc,before=args[3],args[4]
    l=u-cycle.S-before;t=np.clip(l/cycle.RAMP1,0.,1.);e=np.clip((arc-l)/cycle.RAMP1,0.,1.)
    dk2=(-30*t*t*(1-t)**2*cycle.step(e)+30*e*e*(1-e)**2*cycle.step(t))/(cycle.RAMP1*cycle.R1)
    dk=np.where(u<=cycle.S,dk,np.where((l>=0)&(l<=arc),dk2,0.))*flip
    V=1+R*k
    n=evec(normal[:,0],normal[:,1]);tt=evec(T[:,0],T[:,1])
    X=evec(X[:,0],X[:,1]);C=X-R*n
    return X,tt,n,k,dk,C,scale(V,tt),scale(R*dk,tt)+scale(V*k,n)

def rootjet(h,j,k,B):
    y=np.sqrt(B*B-h*h);yp=-h*j/y;ypp=-(j*j+h*k+yp*yp)/y
    return y,yp,ypp

def normalize(J):
    A=J[0];r=np.linalg.norm(A,axis=1);n=A/r[:,None]
    a=np.einsum('ij,ij->i',n,J[1]);b=np.einsum('ij,ij->i',n,J[2])
    nu=(J[1]-scale(a,n))/r[:,None];nv=(J[2]-scale(b,n))/r[:,None]
    Y=[n,nu,nv]
    for i,j,U,V,du,dv in ((3,1,nu,nu,a,a),(4,1,nu,nv,a,b),(5,2,nv,nv,b,b)):
        rij=np.einsum('ij,ij->i',V,J[j])+np.einsum('ij,ij->i',n,J[i])
        Y.append((J[i]-scale(rij,n)-scale(dv,U)-scale(du,V))/r[:,None])
    return np.array(Y)

def boundary(s,t,phase,B,fan=True,side=1):
    s,t=np.broadcast_arrays(s,t);s=s.ravel();t=t.ravel()
    X,T,N,k,dk,C,Cu,Cuu=curvej(s,phase);y,yp,ypp=rootjet(C[:,2],Cu[:,2],Cuu[:,2],B)
    z=np.zeros_like(y);O=0*X
    if not fan:
        Y=np.array([X+evec(z,z,side*t*y),T+evec(z,z,side*t*yp),evec(z,z,side*y),
                    scale(k,N)+evec(z,z,side*t*ypp),evec(z,z,side*yp),O])
        return move(Y,phase)
    c=C+evec(z,z,side*y);dc=Cu+evec(z,z,side*yp);dd=Cuu+evec(z,z,side*ypp)
    k0=evec(z,C[:,2]/B,side*y/B);du=evec(z,Cu[:,2]/B,side*yp/B);ddu=evec(z,Cuu[:,2]/B,side*ypp/B)
    Nu=-scale(k,T);Nuu=-scale(dk,T)-scale(k*k,N)
    K=normalize(np.array([scale(1-t,N)+scale(t,k0),scale(1-t,Nu)+scale(t,du),k0-N,
                          scale(1-t,Nuu)+scale(t,ddu),du-Nu,O]))
    return move(np.array([c,dc,O,dd,O,O])+R*K,phase)

def roof(x,angle,lam,B,side=1):
    x,angle=np.broadcast_arrays(x,angle);x=x.ravel();angle=angle.ravel();z=x*0
    S=np.sin(angle);C=np.cos(angle);p=B+R;O=evec(z,z)
    Y=np.array([evec(x,p*S,side*p*C),evec(1+z,z),evec(z,p*C,-side*p*S),O,O,evec(z,-p*S,-side*p*C)])
    return move(Y,lam)
def true_tongue(s,y,lam,quadrant=0):
    s,y=np.broadcast_arrays(s,y);s=s.ravel();y=y.ravel()
    a0=np.array([s,2*cycle.QUARTER-s,2*cycle.QUARTER+s,4*cycle.QUARTER-s])[quadrant]
    X,T,N,k,*_=curvej(a0,lam);sign=1 if quadrant%2==0 else -1
    z=s*0
    return move(np.array([X+evec(z,z,y),sign*T,evec(z,z,1+z),scale(k,N),0*X,0*X]),lam)

def run(out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    s=np.linspace(0,cycle.PERIMETER,1544,endpoint=False)
    B=B0;q,r,t=np.meshgrid(np.arange(4),np.linspace(.001,1.2,71),np.linspace(.16,1.71,63),indexing='ij')
    frames={}
    # These are new physical patches on both entire caps. The prescribed original extreme phase is retained solely to display its known failure.
    for phase in (1.,.98,.75,.50,.21,.02):
        fc=[];mm=[];kk=[]
        for i in range(4):
            y=np.r_[t[i].ravel(),-t[i].ravel()];u=np.tile(r[i].ravel(),2)
            j=true_tongue(u,y,phase,i);fc.append(j);mm.append(metric(j));kk.append(curvature(j)[2])
        m=np.concatenate(mm);k=np.concatenate(kk)
        if phase==1.:base=m.copy()
        err=float(abs(m-base).max())
        frames[phase]={'tongue_metric':err,'Kmin':float(k.min()),'Kmax':float(k.max()),'points':len(m)}
        np.savez_compressed(out/f'actual-common-metric-material-tongues-{phase:.2f}.npz',six=np.concatenate(fc,axis=1),G=m,K=k)
    X,T,N,k,dk,C,Cu,Cuu=curvej(s,1.);
    reports={}
    for fan,name in ((False,'two_walls'),(True,'two_edge_fans')):
        S,V=np.meshgrid(s,np.linspace(.0001,.9999,33),indexing='ij')
        vals=[];jets=[]
        for side in (-1,1):
            J=boundary(S,V,1.,B0,fan,side);jets.append(J)
            kl,kh,_=curvature(J);vals.extend((float(kl.min()),float(kh.max())))
        J=np.concatenate(jets,axis=1);reports[name]=[len(J[0]),min(vals),max(vals)]
        np.savez_compressed(out/(name+'.npz'),six=J,S=S.ravel(),V=V.ravel())
    # Every roof point is given in the physical Cartesian projection. The complete boundary comes separately from the true curve evaluator.
    sp=np.linspace(0.,cycle.QUARTER,913)
    X,T,N,k,dk,C,*_=curvej(sp,1.)
    g=np.linspace(-1,1,79)
    x=np.broadcast_to(C[:,0,None],(len(C),len(g)));z=C[:,2,None]*g[None,:]
    vals=[];jets=[]
    for sx in (-1,1):
        for side in (-1,1):
            J=roof(sx*x,np.arcsin(z/B0),1.,B0,side);jets.append(J);kl,kh,_=curvature(J);vals.extend((kl.min(),kh.max()))
    J=np.concatenate(jets,axis=1);reports['two_roofs']=[len(J[0]),float(min(vals)),float(max(vals))]
    np.savez_compressed(out/'actual-roof-in-its-own-isometric-chart.npz',six=J,x=x,z=z)
    data={'phase_read':frames,'initial_geometry_read':reports}
    print('WHOLE_NONPLANAR_ROOF',json.dumps(data,separators=(',',':')),flush=True)
    (out/'whole-new-roof-and-eight-tongues.json').write_text(json.dumps(data,separators=(',',':')))
if __name__=='__main__':run(sys.argv[1])
