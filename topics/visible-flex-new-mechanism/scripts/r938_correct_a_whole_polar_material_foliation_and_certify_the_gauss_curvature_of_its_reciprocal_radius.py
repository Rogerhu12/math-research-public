"""A moving material foliation and a certified target reciprocal radius on the polar annulus."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
import r938_solve_for_a_whole_positive_angular_material_label_and_a_free_latitude_radius_in_two_exact_finite_amplitude_cones as cone
import r938_reconstruct_a_radial_conformal_metric_from_the_full_polar_capacity_area_profile_and_both_principal_stretches as original


def identity(q,a):
    Q=np.zeros((6,len(q)));A=np.zeros_like(Q)
    Q[0],Q[1],A[0],A[2]=q,1.,a,1.
    return Q,A


def radial_map(q,a,basis,coef):
    Q,_=identity(q,a)
    for start in range(0,len(q),384):
        i=slice(start,min(len(q),start+384))
        Q[:,i]+=basis.design(q[i],a[i],0)@coef
    return Q


def bounds_on_orientation(basis,rho,angle,angle_nodes=512):
    """Lower bounds from radial B-spline controls and an angular second derivative interpolation remainder."""
    def bound(table,freq,cosine=True):
        alpha=np.arange(angle_nodes)*2*np.pi/angle_nodes
        wave=np.cos(alpha[:,None]*freq) if cosine else np.sin(alpha[:,None]*freq)
        values=table@wave.T
        return float(1+(values.min(axis=1)-(2*np.pi/angle_nodes)**2*(abs(table)*(freq**2)).sum(axis=1)/8).min())
    f=basis.freq[0];coef=basis.B.c@rho.reshape(basis.rad,-1)
    rad=BSpline(basis.B.t,coef,5).derivative().c
    f2=basis.freq[1];az=(basis.B.c@angle.reshape(basis.rad,-1))*f2
    return bound(rad,f),bound(az,f2)


def select_radial(stations,basis,clock,rounds=8):
    """Reduce the transverse-speed obstruction shared by all possible positive angular registrations."""
    Fs=[];records=[]
    for W,q,a in stations:
        P,T=W[1:3];D=np.sum(np.cross(P,T)**2,axis=1)
        E=np.sum(P*P,axis=1);F=np.sum(P*T,axis=1);G=np.sum(T*T,axis=1)
        parts=[[],[],[]]
        for start in range(0,len(q),384):
            i=slice(start,min(len(q),start+384))
            B=basis.design(q[i],a[i],0)
            for k in range(3):parts[k].append(csr_matrix(B[k]))
        Fs.append((q,E/D,-F/D,G/D,*[vstack(p,format='csr') for p in parts]))
    def read(c,grad=False):
        val=[];mats=[]
        for q,eu,fu,gu,B,Bq,Ba in Fs:
            w=q+B@c;wx=1+Bq@c;wu=Ba@c
            U=gu*wx+fu*wu;V=fu*wx+eu*wu;b2=wx*U+wu*V
            _,L,_,logL=clock.first(w)
            v=1/(L**2*b2)
            val.append(v-1)
            if grad:
                J=(B.multiply(logL[:,None])+Bq.multiply((U/b2)[:,None])+Ba.multiply((V/b2)[:,None])).multiply((-2*v)[:,None])
                mats.append(J.tocsr())
        return np.concatenate(val),(vstack(mats,format='csr') if grad else None)
    c=np.zeros(basis.count[0]);zero=np.zeros(basis.count[1])
    r,_=read(c);best=float(abs(r).max());size=.022;starts=[c.copy()]
    for j in range(rounds):
        r,J=read(c,True);ids=np.argsort(-abs(r))[:min(500,len(r))]
        rr=r[ids];JJ=J[ids].toarray()
        A=np.vstack((np.c_[JJ,-np.ones(len(ids))],np.c_[-JJ,-np.ones(len(ids))]))
        lp=linprog(np.r_[np.zeros(len(c)),1.],A_ub=A,b_ub=np.r_[-rr,rr],
                   bounds=[(-size,size)]*len(c)+[(0,None)],method='highs')
        if not lp.success:break
        move=lp.x[:-1];accepted=None;trials=[]
        for amp in (1.,.5,.25,.125,.05,.02):
            y=c+amp*move;lower,_=bounds_on_orientation(basis,y,zero)
            if lower<.32:trials.append(dict(amplitude=amp,radial_derivative_lower=lower));continue
            v=float(abs(read(y)[0]).max());trials.append(dict(amplitude=amp,maximum=v))
            if v<best-1e-7 and (accepted is None or v<accepted[0]):accepted=(v,y,amp)
        records.append(dict(index=j,previous=best,trials=trials,accepted=None if accepted is None else accepted[2]))
        if accepted is None:
            size*=.45
            if size<.0006:break
        else:
            best,c,_=accepted
            starts.append(c.copy())
    return c,records


class Radius:
    """Use the previous complete lapse and a finite B-spline multiplier of its reciprocal latitude radius."""
    def __init__(self,base,knots):
        self.old=base;self.L=base.L;self.xh=base.xh
        self.carrier=original.schur.Metric(base.old.old,knots)
        self.c=self.carrier.co[0]
        self.rk=np.unique(np.r_[base.rk,self.carrier.rk])

    def first(self,x):
        P,L,dp,dl=self.old.first(x)
        d=1+self.carrier.basis(x)@self.c
        if d.min()<=0:raise ValueError('Nonpositive reciprocal-radius factor')
        first=self.carrier.basis(x,1)@self.c
        return P/d,L,dp-first/d,dl

    def curvature(self,x):
        _,L,dp,dl=self.old.first(x)
        d=1+self.carrier.basis(x)@self.c
        ds=self.carrier.basis(x,1)@self.c
        A=self.carrier.basis(x,2)@self.c+(2*dp-dl)*ds
        return self.old.curvature(x)+(A/d-2*(ds/d)**2)/L**2

    def certificate(self,parameters,depth):
        proof=original.rigorous
        old=proof.Piece(self.old.old);conformal=proof.Piece(self.old.carrier);scale=proof.Piece(self.carrier)
        edges=sorted({Fraction(0),Fraction(1)}|set(old.knots)|set(conformal.knots)|set(scale.knots))
        lower=upper=dmin=None;cells=[]
        for left,right in zip(edges,edges[1:]):
            for j in range(2**depth):
                x=left+(right-left)*j/2**depth;y=left+(right-left)*(j+1)/2**depth
                P,Px,K=old.evaluate(x,y)
                v,vx,_=old.jet(0,x,y);b,bx,_=old.jet(1,x,y)
                c,cx,cxx=conformal.jet(0,x,y);d,ds,dss=scale.jet(0,x,y)
                if not(c>0 and d>0 and b>0 and v>0 and P>0):raise ArithmeticError('A radial interval lost positivity')
                L0=old.L/(v*b).sqrt();dl0=-(vx/v+bx/b)/2
                baseK=K/c-((cxx+(Px/P-dl0)*cx)/c**2-cx**2/c**3)/(2*L0**2)
                L=L0*c.sqrt();dp=Px/P+cx/(2*c);dl=dl0+cx/(2*c)
                newP=P*c.sqrt()/d
                newK=baseK+((dss+(2*dp-dl)*ds)/d-2*(ds/d)**2)/L**2
                if x>=old.xh:cells.append((x,y,newP,newP*(dp-ds/d),newK))
                lower=newK.lower() if lower is None else min(lower,newK.lower())
                upper=newK.upper() if upper is None else max(upper,newK.upper())
                dmin=d.lower() if dmin is None else min(dmin,d.lower())
        B2=proof.a(Fraction(625,81))
        return dict(gauss=[str(lower),str(upper)],scale_lower=str(dmin),radial_cells=(len(edges)-1)*2**depth,
                    inside_curvature=bool(lower>-B2 and upper<B2),latitude=original.latitude_window(cells,parameters))
