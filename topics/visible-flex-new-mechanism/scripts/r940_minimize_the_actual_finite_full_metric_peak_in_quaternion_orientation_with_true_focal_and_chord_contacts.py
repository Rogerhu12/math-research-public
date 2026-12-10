"""Minimize the full material Gram peak over a single proper orientation with actual contact inequalities."""
import numpy as np
from scipy.optimize import minimize

ID=np.array([0.,0.,0.,1.])
PAIRS=[(i,j) for i in range(4) for j in range(i+1,4)]
QUATS=np.vstack((np.eye(4),[(np.eye(4)[i]+np.eye(4)[j])/np.sqrt(2) for i,j in PAIRS]))

def rotation(q):
    q=np.asarray(q,float);v=q[:3];w=q[3]
    x,y,z=v
    A=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
    return np.eye(3)+2*(w*A+A@A)/(q@q)

def matrices(values):
    # values[frame, scalar row] -> the exact homogeneous quaternion form (up to arithmetic).
    v=np.array(values);c=np.zeros((v.shape[1],4,4))
    for i in range(4):c[:,i,i]=v[i]
    for k,(i,j) in enumerate(PAIRS):c[:,i,j]=c[:,j,i]=v[k+4]-(v[i]+v[j])/2
    return c

def price(E,D,q):
    T=E+D@rotation(q).T
    a,U=np.linalg.eigh(T@T.swapaxes(-1,-2))
    return np.stack((1-a[:,0],a[:,1]-1),axis=1),U

def rows(E,D,q,count=12):
    z,u=price(E,D,q);ids=np.argsort(z.ravel())[-count:];i,j=np.unravel_index(ids,z.shape)
    v=u[i,:,j];a=np.einsum('pi,pia->pa',v,E[i]);b=np.einsum('pi,pia->pa',v,D[i])
    return matrices([(2*j-1)*((a*a+b*b).sum(1)-1+2*(a*(b@rotation(w).T)).sum(1)) for w in QUATS])

def contact_rows(Y,Z,shape,aux,r,count=22):
    # Each tangent principal direction and each chord partner comes from the genuine installed baseline.
    G,n,k,v,ids,d,length,e=aux
    out=[]
    for index in np.argsort(shape.ravel())[-count:]:
        i,j=divmod(int(index),4);a=j%2
        if j<2:
            vec=v[i,:,a]
            u=vec@Y[i,1:3];du=vec@Z[i,1:3]
            b2=np.array([vec[0]**2,2*vec[0]*vec[1],vec[1]**2])
            h=b2@Y[i,3:];dh=b2@Z[i,3:];weight=r
        else:
            l=int(ids[i,a])
            u=Y[l,0]-Y[i,0];du=Z[l,0]-Z[i,0];h=u;dh=du;weight=2*r
        X=Y[i,1]+Z[i,1];V=Y[i,2]+Z[i,2]
        normal=np.cross(X,V);n0=np.linalg.norm(normal);nref=normal/n0
        d0=(u+du)@(u+du)
        if min(n0,d0)<1e-16:continue
        # At the reference state the product lower plane loses only (.01)^2 of its value.
        aa=.99*n0;bb=.99*d0;col=[]
        for q in QUATS:
            R=rotation(q);N=np.cross(Y[i,1]+R@Z[i,1],Y[i,2]+R@Z[i,2])
            rr=u+R@du;B=rr@rr;A=nref@N;C=weight*(N@(h+R@dh))
            # The product majorant and denominator are fixed constants for this original material contact.
            z=aa*B+bb*A-aa*bb
            col.append([(A-aa)/n0,(B-bb)/d0,(z-C)/(n0*d0),(z+C)/(n0*d0)])
        out.extend(matrices(col))
    return np.asarray(out).reshape(-1,4,4)

def quadratic(A,q):
    return np.einsum('i,nij,j->n',q,A,q,optimize=True)

def cheap_dual(A,I):
    # Every convex combination gives a valid lower bound on the finite rows, independently of convergence.
    ix=np.argsort(quadratic(A,I))[-min(28,len(A)):]
    a=A[ix];n=len(a);w=np.full(n,1/n);best=np.linalg.eigvalsh(np.mean(a,axis=0))[0]
    for beta in (.002,.00035,.000055):
        def fg(x):
            h,V=np.linalg.eigh(np.einsum('i,ijk->jk',x,a))
            p=np.exp(-(h-h[0])/beta);s=p.sum();p/=s
            return -(h[0]-beta*np.log(s)),-np.einsum('nij,ij->n',a,(V*p)@V.T)
        res=minimize(fg,w,jac=True,method='SLSQP',bounds=[(0.,1.)]*n,constraints=[dict(type='eq',fun=lambda x:x.sum()-1,jac=lambda x:np.ones_like(x))],options=dict(maxiter=60,ftol=2e-12))
        w=np.maximum(res.x,0);w/=w.sum()
        best=max(best,float(np.linalg.eigvalsh(np.einsum('i,ijk->jk',w,a))[0]))
    return best

def solve(E,D,Y,Z,geo,aux,r,previous,angle=.68):
    seed=ID.copy();base=price(E,D,seed)[0].max();A=rows(E,D,seed,30)
    C=contact_rows(Y,Z,geo,aux,r);limit=np.cos(angle/2)
    keep=seed.copy();actual=float(base);active=C@seed
    minimum=float(np.min(active@seed,initial=1))
    # At a new knot the signed threshold contacts can already be violated by the input.
    # Preserve their present linear-product price so that the identity remains a trial.
    zero=np.minimum(0.,quadratic(C,seed))
    history=[];q=seed
    for it in range(7):
        def g(x):return np.r_[x[4]-quadratic(A,x[:4]),quadratic(C,x[:4])-zero,x[3]-limit]
        def dg(x):
            m=len(A);l=len(C);j=np.zeros((m+l+1,5));j[:m,:4]=-2*(A@x[:4]);j[:m,4]=1.;j[m:m+l,:4]=2*(C@x[:4]);j[-1,3]=1.;return j
        penalty=.000035
        def obj(x):return x[4]+penalty*(1-(previous@x[:4])**2)
        def jo(x):return np.r_[-2*penalty*(previous@x[:4])*previous,1.]
        result=minimize(obj,np.r_[q,np.max(quadratic(A,q))],jac=jo,method='SLSQP',
            constraints=[dict(type='eq',fun=lambda x:x[:4]@x[:4]-1,jac=lambda x:np.r_[2*x[:4],0.]),dict(type='ineq',fun=g,jac=dg)],
            bounds=[(-1.,1.)]*4+[(0.,3.)],options=dict(maxiter=80,ftol=2e-12))
        q=result.x[:4];q=q/max(1e-16,np.linalg.norm(q))
        if q[3]<0:q=-q
        full=float(price(E,D,q)[0].max())
        feasible=q[3]>=limit-1e-8 and np.min(quadratic(C,q)-zero,initial=1)>=-2e-8
        history.append([int(result.status),full,float(result.x[4]),bool(feasible)])
        if feasible and full<actual:keep=q.copy();actual=full
        if not feasible:q=keep.copy();break
        if full<=result.x[4]+5e-8:break
        A=np.concatenate((A,rows(E,D,q,9)))
    lower=cheap_dual(A,keep)
    if lower>actual+2e-8:raise ArithmeticError('quaternion lower and upper out of order')
    return keep,dict(original=float(base),after=actual,dual=lower,iterations=history,contact_rows=len(C),reference_slack=minimum)
