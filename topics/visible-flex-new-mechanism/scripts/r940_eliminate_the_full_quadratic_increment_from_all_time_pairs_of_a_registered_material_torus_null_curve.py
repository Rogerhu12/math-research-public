"""Use the identical quadratic form of a material null-curve load in every temporal Gram comparison."""
import numpy as np
from scipy.optimize import linprog
from affine_conformal_rows import Periods
from full_normal_chord_prices import chords


def invroot(G):
    v,U=np.linalg.eigh(G)
    if np.min(v)<=0:raise ArithmeticError('nonpositive source Gram in a null-curve fit')
    return (U*v[:,None,:]**-.5)@U.swapaxes(1,2)


def packed(S):
    return np.stack((S[:,0,0],(S[:,0,1]+S[:,1,0])*.5,S[:,1,1]),axis=1)


def top(A):
    a,b,d=A.T
    ev=(a+d)*.5+np.hypot((a-d)*.5,b)
    angle=.5*np.arctan2(2*b,a-d)
    return ev,np.stack((np.cos(angle)**2,np.sin(2*angle),np.sin(angle)**2),axis=1)


class TensorRows:
    def __init__(self,field,I,r):
        X,T,n,N=field.raw
        self.m=field.m
        self.n=len(T)
        self.L=np.zeros((len(T),3,self.m))
        self.K=np.zeros_like(self.L)
        G=T@T.swapaxes(1,2)
        b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
        self.G=packed(I@G@I)
        self.b=packed(I@b@I)*r
        for k,ix,v,dv,h in field.parts:
            J=T[ix]@dv.swapaxes(1,2)
            self.L[ix,:,k]=packed(I[ix]@(J+J.swapaxes(1,2))@I[ix])
            self.K[ix,:,k]=packed(I[ix]@np.einsum('nijc,nc->nij',h,n[ix])@I[ix])*r

    def energies(self,form,x):
        f,L=form
        e,v=top(f+np.einsum('nvm,m->nv',L,x))
        return e,v

    def exchange(self,form,x,num=2):
        e,v=self.energies(form,x)
        ids=np.argsort(e)[-min(num,len(e)):]
        return [(float(v[i]@form[0][i]),v[i]@form[1][i],float(e[i])) for i in ids]


def harmonic(field,shape,z):
    X,T,n,N=field.raw
    p=Periods(T.reshape(*shape,2,3))
    d=p.density.ravel()
    if z is None:z=np.array([[1.,0.],[0.,1.],[.7071067811865476,.7071067811865476],[.7071067811865476,-.7071067811865476]])@np.linalg.inv(np.linalg.cholesky(p.H))
    hv=np.einsum('ji,ik,jk->j',z,p.H,z)
    A=p.D.swapaxes(-1,-2).reshape(-1,2,2)@p.inverse.reshape(-1,2,2)
    h=z@(A@T)
    dg=np.zeros((5,field.m))
    for k,ix,v,du,hh in field.parts:
        # For arbitrary material increments, contract dG with the true
        # inverse metric, with the harmonic map held at stationarity.
        dG=T[ix]@du.swapaxes(1,2)
        dG+=dG.swapaxes(1,2).copy()
        gi=p.inverse.reshape(-1,2,2)[ix]
        tr=np.einsum('nij,nij->n',dG,gi)
        w=z@A[ix]
        force=.5*tr[:,None]*np.sum(h[ix]**2,axis=2)-np.einsum('nmi,nij,nmj->nm',w,dG,w)
        dg[:4,k]=np.sum(d[ix,None]*force,axis=0)/(len(T)*hv)
        dg[4,k]=np.sum(.5*d[ix]*tr)/(len(T)*np.mean(d))
    return np.log(np.r_[hv,d.mean()]),dg,z


def near_chords(field,r):
    X,T,n,N=field.raw
    if len(X)<2:return []
    values,pairs=chords(X,n,r)
    ret=[]
    for ip,iq in pairs[:2]:
        d=X[iq]-X[ip]
        d2=float(d@d)
        if d2==0:continue
        G=T[ip]@T[ip].T
        projection=np.linalg.solve(G,T[ip]@d)
        for sign in (-1.,1.):
            offset=sign*2*r*n[ip]@d/d2
            g=np.zeros(field.m)
            for k,ix,v,du,hh in field.parts:
                ii=np.searchsorted(ix,ip)
                jj=np.searchsorted(ix,iq)
                a=np.zeros(3)
                normal=0.
                if ii<len(ix) and ix[ii]==ip:
                    a-=v[ii]
                    normal=-projection@(du[ii]@n[ip])
                if jj<len(ix) and ix[jj]==iq:a+=v[jj]
                g[k]=(sign*2*r*(normal+n[ip]@a)-2*d@a)/d2
            ret.append((offset-1,g))
    return ret


def solve(T,period_data,feet,group,limit,lo,hi,hload):
    I=T[0]
    M=I.m
    bounds=[(0.,limit)]*M+[(-2.,4.)]
    constraint=[]
    rhs=[]
    def add(c,g,soft):
        constraint.append(np.r_[g,-float(soft)])
        rhs.append(-c)
    for i in range(0,M,group):
        a=np.zeros(M)
        a[i:i+group]=1.
        add(-limit,a,False)
    for row in feet:
        for c,g in row:add(c,g,False)
    x=np.zeros(M)
    before=[d[0] for d in period_data]
    spans=np.max(np.abs(np.stack(before)-before[0]),axis=0)
    targets=np.maximum(0.,spans-np.array([.018,.018,.018,.018,.00016]))
    scales=np.array([1.6,1.6,1.6,1.6,12.])
    if hload:
        for a,j in period_data[1:]:
            a=a-period_data[0][0]
            j=j-period_data[0][1]
            for sign in (-1.,1.):
                for k in range(len(a)):add(scales[k]*(sign*a[k]-targets[k]),scales[k]*sign*j[k],True)
    history=[]
    f=0.
    for step in range(22):
        peak=-100.
        gf=-100.
        for j,obj in enumerate(T):
            if j:
                for sign,ratio in ((1,hi),(-1,lo)):
                    form=(sign*(obj.G-ratio*I.G),sign*(obj.L-ratio*I.L))
                    for c,g,v in obj.exchange(form,x,4):
                        peak=max(peak,v)
                        add(c,g,True)
            for sign in (-1,1):
                form=(sign*obj.b-obj.G,sign*obj.K-obj.L)
                for c,g,v in obj.exchange(form,x,2):
                    gf=max(gf,v)
                    add(c,g,False)
        if step and peak<=f+1e-7 and gf<=1e-7:break
        r=linprog(np.r_[np.zeros(M),1.],A_ub=np.array(constraint),b_ub=np.array(rhs),
                  bounds=bounds,method='highs')
        if not r.success:return None,dict(status=int(r.status),history=history)
        x=r.x[:-1]
        f=r.fun
        history.append([step+1,float(peak),float(gf),float(f)])
    return x,dict(status=0,history=history)
