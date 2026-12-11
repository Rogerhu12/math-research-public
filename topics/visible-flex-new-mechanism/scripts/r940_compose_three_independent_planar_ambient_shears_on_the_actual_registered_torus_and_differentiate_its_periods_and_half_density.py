"""Three exact ambient volume-preserving planar shears and their complete physical derivatives at the inherited world."""
import numpy as np
from flint import arb
import planar_shear_full_gram as op
import signed_planar_gain_windows as win
from complete_unmarked_flat_density_thresholds import Distribution
from signed_directed_quaternion_support import quadratic


def frames(frame):
    A,den=frame
    return [(np.roll(A,-i,axis=0),den) for i in range(3)]


def move(X,T,axes,coef):
    for a,c in zip(axes,coef):
        g=win.local_values(X,a,c,1)
        T=T+(((T@a[1:].T)@g[...,1:3,None])*a[0])
        X=X+g[...,0,None]*a[0]
    return X,T


def jets(F,axes,coef):
    for a,c in zip(axes,coef):F=win.jets(F,a,c)
    return F


def dual_rows(X,T,axes,top):
    v,Q=np.linalg.eigh(T@T.swapaxes(-1,-2));out=[]
    for j,sg in ((0,-1),(1,1)):
        y=sg*(v[:,j]-1);idx=np.argsort(y)[-min(top,len(y)):]
        u=np.einsum('ni,nij->nj',Q[idx,:,j],T[idx]);R=[]
        for a in axes:
            g=op.basis(X[idx],a[1:],1)[:,1:3]
            R.append((2*sg*(u@a[0]))[:,None]*np.einsum('ni,nij->nj',u@a[1:].T,g))
        out.append((np.hstack(R),y[idx],0))
    return out,[1-v[:,0].min(),v[:,1].max()-1]


def actual_laws(X,T,axes,derivative):
    d=Distribution(T);p=d.p;H=p.H;s=np.sqrt(np.linalg.det(H));value=np.array([np.log(H[0,0]/s),H[0,1]/s,d.affinity])
    if not derivative:return value
    B=d.world_gradient([-1.],[.5]);lines=[]
    for a in axes:
        g=op.basis(X,a[1:],1)[...,1:3,:]
        response=(T@a[1:].T)@g
        grad=np.einsum('na,nak->k',(B@a[0]).reshape(-1,2),response.reshape(-1,2,op.DIM),optimize=True)/np.prod(T.shape[:2])
        lines.append(np.vstack((op.period_rows(T,X,a,p),grad)))
    return value,np.hstack(lines)


def geometry(F,scale,rad,axes):
    X=F[:,0];T=F[:,1:3];H=F[:,3:];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    eig,feet=op.exposed_geometry(F,count=5)
    cuts=[]
    for p,v,q in [(i,d,None) for i,d in eig]+[(i,None,j) for i,j in feet]:
        out=[]
        for a in axes:
            den,nom,dc,ds,dv=op.numerator_rows(X,T,H,a,n,p,v,q)
            u=rad/scale*(1 if q is None else 2)/den
            signed=u*nom;out.append(u*dc-signed*(ds+dv))
        row=np.concatenate(out)[None]
        for sign in (-1,1):cuts.append((sign*row,np.array([sign*signed-1]),None))
    return cuts


def directed_endpoint(d,initial_D,base_marks,base_chord,frs,c,den):
    # The scalar cardinal weights are nonnegative and sum to at most one everywhere.
    osc=sum((arb(max(0,int(w.max()))-min(0,int(w.min())))/den for w in c[0]),arb(0))
    cap=(initial_D+osc).upper()
    def carry(x,k):
        for fr,w in zip(frs,c[k]):x=win.directed_point(x,w,den,fr)
        return x
    A=np.array([[carry(x,k) for x in base_marks[k]] for k in (0,-1)],object)
    s=[]
    for row,sign in zip(d.ep['signed'],(1,-1)):
        ix=[d.labels.index(j) for j in row['labels']];a,b,p=quadratic(A[0,ix].tolist(),A[1,ix].tolist(),dict(sign=sign,labels=list(range(len(ix))),weights=row['weights']))
        if not b>0:return dict(valid=False)
        if p/b<d.sl:h=a+b*d.sl**2-2*p*d.sl
        elif p/b>d.su:h=a+b*d.su**2-2*p*d.su
        else:h=a-p*p/b
        s.append((h.sqrt()/cap).lower() if h>0 else arb(0))
    D=(d.s0*cap).upper();v=carry(base_chord[1],-1)-carry(base_chord[0],-1)
    image=(arb(d.ep['physical_s0'][0])*(d.sl*(v@v).sqrt()-cap)/2).lower()
    return dict(valid=bool(min(s)>arb(3)/10 and image>0),signed=list(map(str,s)),D=str(D),image=str(image))
