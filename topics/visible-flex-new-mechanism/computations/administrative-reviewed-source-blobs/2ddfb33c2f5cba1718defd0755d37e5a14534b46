"""A verified equatorial rank-one augmentation of the nearly resonant thirteenth meridian."""
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.chebyshev import chebmul
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box,DEN,ZERO
from r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation import column,upper,global_green,tail_green
from r935_verified_meridian_residuals_with_a_saved_analytic_inverse_norm import Solver,green,nominal_green


def augmented_columns(V,n,cut,cap,threshold,e):
    """Certify I-T13 V+T_e phi on the even weighted coefficient space, with finite and infinite columns."""
    k=13;g=V.g;r=g.r
    if e not in (0,2) or n<8 or n%2 or cut>g.degree or cap<=n+cut+1:
        raise ValueError('invalid thirteenth channel proof dimensions')
    nominal=V.c[:cut+1]
    if any(nominal[1::2]):raise ValueError('the meridian potential has odd coefficients')
    while len(nominal)>1 and nominal[-1]==0:nominal.pop()
    coef=[Box.exact(Q(a,g.D)) for a in nominal]
    tail=Q(V.e,g.D)+sum(Q(abs(v),g.D)*r**i for i,v in enumerate(V.c) if i>=len(coef))
    norm=sum(upper(v)*r**i for i,v in enumerate(coef));ids=list(range(0,n+1,2))
    def col(j):
        c=column(k,j,coef)
        while len(c)<=e:c.append(ZERO)
        c[e]=c[e]+(-1)**(j//2)
        return c
    finite={j:col(j) for j in ids}
    mat=np.array([[float(Q(v[i].a+v[i].b,2*DEN)*r**(i-j)) if i<len(v) else 0.
                   for j,v in finite.items()] for i in ids])
    A=np.linalg.inv(mat)
    left=[[Box.exact(Q.from_float(float(A[a,b]))*r**(j-i)) for b,j in enumerate(ids)]
          for a,i in enumerate(ids)]
    lm=max([Q(1)]+[sum(upper(row[b])*r**(i-j) for i,row in zip(ids,left)) for b,j in enumerate(ids)])
    tn=global_green(k,r);common=lm*tn*tail
    def high(j):return common+lm*(norm*tail_green(k,j-len(coef)+1,r)+r**(e-j))
    j=n+len(coef)+1
    while j<cap and high(j)>=threshold:j+=32
    peak=high(j);where='infinite'
    for v in range(0,j,2):
        c=finite[v] if v in finite else col(v)
        if v>n:
            fast=common+lm*sum(upper(w-int(t==v))*r**(t-v) for t,w in enumerate(c) if not t%2)
            if fast<threshold:
                if fast>peak:peak,where=fast,v
                continue
        short=[c[i] if i<len(c) else ZERO for i in ids]
        b=common+sum(upper(sum((x*y for x,y in zip(row,short) if x.mag() and y.mag()),ZERO)-int(i==v))*r**(i-v)
                     for i,row in zip(ids,left))
        b+=sum(upper(c[i]-int(i==v))*r**(i-v) for i in range(n+2,len(c),2))
        if b>peak:peak,where=b,v
    def up(x):
        D=1<<120
        return str(Q(-((-x.numerator*D)//x.denominator),D))
    ans=dict(harmonic=k,radius=str(r),size=n,border_T=e,proved=peak<1,
             left_defect=up(peak),peak=str(where),tail_cut=len(coef)-1,first_uncomputed=j,
             inverse_trial_norm=up(lm),potential_tail=up(tail))
    if peak<1:ans['augmented_inverse_bound']=up(lm/(1-peak))
    return ans


class Border(Solver):
    def __init__(self,g,V,report,opts,cache):
        self.g=g;self.k=13;self.euler=report['border_T']
        if not report['proved'] or Q(report['radius'])!=g.r:raise ValueError('wrong bordered norm')
        self.norm=Q(report['augmented_inverse_bound']);self.V=V;self.V0=V.nominal()
        self.repeat=opts['iterations'];self.T=global_green(13,g.r);self.err=[]
        self.unit=g.polynomial([0]*self.euler+[1])
        key=13,self.euler,g.r,opts['section']
        if key not in cache:
            deg=opts['section'];ids=list(range(0,deg+1,2))
            v=np.array([float(Q(x,g.D)) for x in V.c[:2*deg+2]])
            wt=float(g.r)**np.array(ids);K=np.empty((len(ids),len(ids)))
            for j,J in enumerate(ids):
                vv=nominal_green(13,chebmul(v,np.r_[np.zeros(J),1.]))
                col=np.array([-vv[i] if i<len(vv) else 0. for i in ids]);col[j]+=1.
                col[self.euler//2]+=(-1)**j
                K[:,j]=col*wt/wt[j]
            m=np.linalg.inv(K)
            cache[key]=[[int(round(float(m[i,j]*wt[j]/wt[i])*(1<<78))) for j in range(len(ids))] for i in range(len(ids))]
        self.R=cache[key];self.u=self.solve(self.unit)
        a,b=self.u.at0();self.gamma=1-b,1-a;self.coefficient=None

    def residual(self,y,a,V):
        # Every candidate a used by the Richardson steps and the final residual is a nominal polynomial.
        low,high=a.at0()
        if low!=high:raise ValueError('non-nominal trial in a bordered residual')
        return y-a+green(self.g,13,V*a,self.T)-self.unit.scale(low)

    def apply(self,rhs,center=0):
        if center:raise ValueError('the thirteenth forcing has no chosen homogeneous component')
        w=self.solve(-green(self.g,13,rhs,self.T))
        self.coefficient=w.at0()
        return w
