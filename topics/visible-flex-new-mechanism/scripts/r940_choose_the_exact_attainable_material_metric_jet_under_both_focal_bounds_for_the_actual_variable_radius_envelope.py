"""Prescribe a material two-jet on the positive normal-envelope branch under both focal bounds."""
import numpy as np


def target_jet(C,H,r,gamma=.42):
    inv=np.linalg.inv(C.C);M=inv@H@inv.swapaxes(-1,-2)
    ev,V=np.linalg.eigh(M);b=np.broadcast_to(getattr(C,"f",C.b),ev[:,0].shape)
    if np.min(ev)<=0 or not 0<=gamma<1:raise ArithmeticError('invalid envelope metric jet')
    lower=(r/(r+abs(b)))**2
    upper=np.full_like(b,np.inf);idx=abs(b)<r;upper[idx]=(r/(r-abs(b[idx])))**2
    q=np.clip(ev[:,0]/lower,1-gamma*gamma,1.)
    qq=np.stack((q,np.ones_like(q)),axis=1)
    y=np.minimum(upper[:,None]*qq,np.maximum(lower[:,None]*qq,ev))
    hess_coeff=np.divide(qq-y,b[:,None]*(1+np.sqrt(y/qq)),out=np.zeros_like(qq),where=b[:,None]!=0)
    hess=(V*hess_coeff[:,None,:])@V.swapaxes(-1,-2)-np.sqrt(q)[:,None,None]*C.S
    w=V[:,:,0]*np.sqrt(1-q)[:,None]
    err=np.max(abs(y/ev-1),axis=1)
    exact=np.maximum.reduce([np.zeros_like(q),lower/ev[:,1]-1,1-upper/ev[:,1],lower*(1-gamma*gamma)/ev[:,0]-1])
    if np.max(abs(err-exact))>1e-10:raise ArithmeticError('focal window attainability')
    return w,hess,err,ev


def bounds(term):
    # v and M multiply z and zz/2, where z=(X-center)/width.
    _,width,v,M,_=term;vn=np.linalg.norm(v);mn=np.linalg.norm(M,ord=2)
    return .209*vn+.041*mn,(vn+.209*mn)/width


def design(C,H,r,landmarks=None,maximum=22):
    from finite_cylindrical_world_cones import spectrum
    w,hess,ideal,ev=target_jet(C,H,r*1.008)
    errors=spectrum(C.T,H)[0].max(1)
    score=errors-ideal;order=np.argsort(-score)
    terms=[];clear=[];groups=[];records=[];scale=2**20
    for i in order:
        if score[i]<max(.01,.18*float(score[order[0]])):break
        c=np.rint(C.X[i]*scale).astype(np.int64)
        width=.1875 if len(groups)%2==0 else .15625
        ri=int(width*scale)
        if any(int((a-c)@(a-c))<=(aj+ri+2)**2 for a,aj in clear):continue
        center=c/scale
        if landmarks is not None and np.min(np.linalg.norm(landmarks-center,axis=1))<=width+.01:continue
        E=C.E[i];initial_g=C.g[i] if hasattr(C,"g") else np.zeros(2)
        initial_H=C.H[i] if hasattr(C,"H") else np.zeros((2,2))
        grad=w[i]@E;hes=E.T@(hess[i]-initial_H)@E
        group=[]
        for sign in ((1.,-1.) if np.linalg.norm(grad)>.015 else (1.,)):
            v=width*(sign*grad-initial_g@E);M=width*width*(.5*(hes+hes.T))
            term=(center.tolist(),width,v.tolist(),M.tolist(),0.)
            val,G=bounds(term)
            a=min(1.,.47/max(G,1e-30),.14/max(val+1.42*abs(C.b)*G,1e-30))
            group.append(len(terms));terms.append((center.tolist(),width,(a*v).tolist(),(a*M).tolist(),0.))
        clear.append((c,ri));groups.append(group)
        records.append([int(i),float(errors[i]),float(ideal[i]),float(ev[i,0]),float(ev[i,1])])
        if len(groups)>=maximum:break
    return terms,groups,records

def directed_bounds(term):
    """Outward bounds for the dyadic polynomial printed in the scientific artifact."""
    from flint import arb
    def num(z):
        a,b=float(z).as_integer_ratio()
        return arb(a)/b
    _,width,v,M,_=term;vmax=sum((num(x)**2 for x in v),arb(0)).sqrt().upper()
    M=np.asarray(M);u=num(np.linalg.norm(M,ord=2)*(1+1e-10)+1e-12)
    if not np.array_equal(M,M.T):raise ArithmeticError('asymmetric sphere radius polynomial')
    for s in (-1,1):
        A=[[s*num(M[i,j])+(u if i==j else 0) for j in range(3)] for i in range(3)]
        d2=A[0][0]*A[1][1]-A[0][1]**2
        d3=(d2*A[2][2]+2*A[0][1]*A[0][2]*A[1][2]-A[1][1]*A[0][2]**2-A[0][0]*A[1][2]**2)
        if not(A[0][0]>0 and d2>0 and d3>0):raise ArithmeticError('polynomial norm upper bound')
    return ((209*vmax+41*u)/1000).upper(),((vmax+arb(209)*u/1000)/num(width)).upper()
