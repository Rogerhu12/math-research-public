"""Prescribe a material two-jet on the positive normal-envelope branch under both focal bounds."""
import numpy as np


def target_jet(C,H,r,gamma=.42):
    inv=np.linalg.inv(C.C);M=inv@H@inv.swapaxes(-1,-2)
    ev,V=np.linalg.eigh(M);b=C.b
    if np.min(ev)<=0 or b==0 or not 0<=gamma<1:raise ArithmeticError('invalid envelope metric jet')
    lower=(r/(r+abs(b)))**2
    upper=(r/(r-abs(b)))**2 if abs(b)<r else np.inf
    q=np.clip(ev[:,0]/lower,1-gamma*gamma,1.)
    qq=np.stack((q,np.ones_like(q)),axis=1)
    y=np.minimum(upper*qq,np.maximum(lower*qq,ev))
    hess_coeff=(qq-np.sqrt(qq*y))/b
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
        E=C.E[i];grad=w[i]@E;hes=E.T@hess[i]@E
        group=[]
        for sign in ((1.,-1.) if np.linalg.norm(grad)>.015 else (1.,)):
            v=width*sign*grad;M=width*width*hes
            term=(center.tolist(),width,v.tolist(),M.tolist(),0.)
            val,G=bounds(term)
            a=min(1.,.47/max(G,1e-30),.14/max(val+1.42*abs(C.b)*G,1e-30))
            group.append(len(terms));terms.append((center.tolist(),width,(a*v).tolist(),(a*M).tolist(),0.))
        clear.append((c,ri));groups.append(group)
        records.append([int(i),float(errors[i]),float(ideal[i]),float(ev[i,0]),float(ev[i,1])])
        if len(groups)>=maximum:break
    return terms,groups,records
