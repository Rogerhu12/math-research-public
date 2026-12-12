"""Rational registered strain witnesses for both complete metrics on the attained dyadic torus."""
from fractions import Fraction
import numpy as np
from scipy.optimize import minimize
from direct_accepted_dyadic_world_and_protected_controls import cert,geom,parent,SH


def extreme(x,e):
    w=np.linalg.inv(np.linalg.cholesky(e@e.swapaxes(1,2)))
    y=w@x;values,Q=np.linalg.eigh(y@y.swapaxes(1,2))
    return values,Q.swapaxes(1,2)@w


def search(K,tk,den,K0,den0):
    # The same true material point and real covector are used on the moving and the reference surface.
    q=np.vstack((parent.points((43,51),.413),parent.points((41,47),.927)))
    B=geom.Basis(q,*SH,1);E=B.jets(K0.astype(float)/den0)[:,1:3]
    candidates=[[],[]];left=B.jets(K[0].astype(float)/den)[:,1:3]
    for j in range(len(K)-1):
        right=B.jets(K[j+1].astype(float)/den)[:,1:3]
        for w in (0.,.5,1.):
            lam,vec=extreme((1-w)*left+w*right,E)
            for side,sign in ((0,-1),(1,1)):
                scores=sign*(lam[:,side]-1);i=int(scores.argmax())
                candidates[side].append([float(scores[i]),j,w,q[i].tolist()])
        left=right
    results=[]
    for side,sign in ((0,-1),(1,1)):
        best=None;starts=sorted(candidates[side],reverse=True);used=[]
        for base,j,w,pt in starts:
            if any(abs(j-i)<3 for i in used):continue
            used.append(j)
            data=K[j:j+2].astype(float)/den;ref=K0.astype(float)/den0
            def score(z,details=False):
                q1=(np.array(pt)+np.array(z[1:])/np.array(SH))%1;A=geom.Basis(q1[None],*SH,2)
                F0,F1=A.jets(data[0])[0],A.jets(data[1])[0];F=(1-z[0])*F0+z[0]*F1;G=A.jets(ref)[0]
                ev,v=extreme(F[None,1:3],G[None,1:3]);lam=ev[0,side];vv=v[0,side];x=vv@F[1:3];e=vv@G[1:3]
                if details:return dict(price=float(sign*(lam-1)),q=q1.tolist(),knot=j,frac=float(z[0]),
                                       direction=np.rint(vv*(2**29/np.linalg.norm(vv))).astype(int).tolist(),side=side)
                dr=[2*x@(vv@(F1[1:3]-F0[1:3]))]
                for k,ix in enumerate(([3,4],[4,5])):
                    dr.append((2*x@(vv@F[ix])-2*lam*e@(vv@G[ix]))/SH[k])
                return -sign*(lam-1),-sign*np.array(dr)
            v0=np.array([w,0.,0.]);opt=minimize(score,v0,jac=True,bounds=[(0.,1.),(-2.2,2.2),(-2.2,2.2)],
                                    method='L-BFGS-B',options=dict(maxiter=85,ftol=2e-15,gtol=1e-9))
            row=score(opt.x if opt.fun<=score(v0)[0] else v0,True)
            if best is None or row['price']>best['price']:best=row
            if len(used)>=6:break
        j=best['knot'];w=Fraction(best['frac']);q1=list(map(lambda x:Fraction(float(x)),best['q']))
        def exact_tangent(C,n):
            a,b=best['direction'];out=[]
            for i,l in ((1,0),(0,1)):
                out.append([v/n for v in cert.marks.exact_at(C,q1,i,l)])
            return [a*x+b*y for x,y in zip(*out)]
        x0,x1=[exact_tangent(k,den) for k in K[j:j+2]];e=exact_tangent(K0,den0)
        d=sum(v*v for v in e);value=sum(((1-w)*a+w*b)**2 for a,b in zip(x0,x1))/d
        err=sign*(value-1);unit=10**12;lo=err.numerator*unit//err.denominator
        best.update(lower_numerator=lo,lower_denominator=unit,exact_ratio_sign=sign)
        results.append(best)
    return results
