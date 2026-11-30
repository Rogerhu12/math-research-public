"""Enclose the complex area moment and both energies for an actual conforming harmonic-coordinate trial."""
from fractions import Fraction as Q
from functools import lru_cache
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,interval,hull,wave
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT
from r937_directed_two_open_collars_and_frozen_target import norm2,cross

ZERO=interval(0)
def root_area(tri):
    (x,y),(a,b),(d,e)=tri
    return ((a-x)*(e-y)-(d-x)*(b-y))/2

def divide(tri):
    a,b,c=tri
    mid=lambda i,j:tuple((x+y)/2 for x,y in zip(i,j,strict=True))
    p,q,r=mid(a,b),mid(b,c),mid(c,a)
    return (a,p,r),(p,b,q),(r,q,c),(p,q,r)


class Trial:
    """Radial points are original rational endpoints plus actual binary interior nodes; angles are rational turns."""
    def __init__(self,r,na,constant,angle_turn,scale):
        self.r=[LEFT,*[Q.from_float(float(t)) for t in r[1:-1]],RIGHT];self.na=na
        if any(l>=h for l,h in zip(self.r[:-1],self.r[1:],strict=True)):raise ValueError('reversed radial grid')
        self.u=tuple(Q.from_float(float(v)) for v in constant)
        self.a=tuple(Q.from_float(float(v)) for v in angle_turn)
        self.full=(RIGHT-LEFT);self.scale=Q(scale)
        if self.scale<=0:raise ValueError('a single positive Hodge scale is required for the whole annulus')
        if len(self.r)*na!=len(self.u) or len(self.a)!=len(self.u):raise ValueError('registered node count changed')
        if any(self.u[j] or self.u[len(self.u)-na+j] for j in range(na)):raise ValueError('scalar correction requires exact zero boundary trace')
    def cell(self,i,j,side):
        r,s=self.r[i:i+2];a,b=Q(j,self.na),Q(j+1,self.na)
        return ((r,a),(s,a),(s,b)) if side==0 else ((r,a),(s,b),(r,b))
    @lru_cache(maxsize=4096)
    def affine(self,i,j,side,angle):
        k=(j+1)%self.na;T=self.a if angle else self.u
        value=lambda d,p:T[(i+d)*self.na+p]
        v=value(0,j);delta=(self.r[i+1]-self.r[i])
        dt=(value(1,j)-v if side==0 else value(1,k)-value(0,k))/delta
        dp=(value(1,k)-value(1,j) if side==0 else value(0,k)-v)*self.na
        if angle:v+=Q(j,self.na);dp+=1
        else:v+=(self.r[i]-LEFT)/self.full;dt+=1/self.full
        return v,dt,dp
    def read(self,i,j,side,tri,field,observations,goals=()):
        # Both trial amplitudes are affine on each original FE triangle. Across the
        # periodic seam the phase gains one exact turn and hence gives the same exponential.
        t,q=self.r[i],Q(j,self.na)
        def jet(angle):
            v,dr,dp=self.affine(i,j,side,angle)
            corners=[v+dr*(x-t)+dp*(p-q) for x,p in tri]
            iv=hull(min(corners),max(corners))
            return (iv,2*PI*dr,interval(dp)) if angle else (iv,interval(dr),interval(dp)/(2*PI))
        U,ut,up=jet(False);turn,at,ap=jet(True)
        rr,pp=zip(*tri,strict=True)
        _,Xt,Xp,*_=field.field(min(rr),max(rr),min(pp),max(pp))
        normal=cross(Xt,Xp);density=norm2(normal).sqrt()
        if density.lo<=0:raise ArithmeticError('split physical cell to certify positive area')
        normal=[b/density for b in normal]
        W=[ut*y-up*x for x,y in zip(Xt,Xp,strict=True)]
        Z=[at*y-ap*x for x,y in zip(Xt,Xp,strict=True)]
        defect=[v+self.scale*b for v,b in zip(W,cross(normal,Z),strict=True)]
        total=[density,norm2(W)/density,norm2(Z)/density,norm2(defect)/density]
        for n,name in observations:
            f={'one':interval(1)}
            if name!='one':
                c,s=wave(U.lo,U.hi,1);f.update(first=s,second=c)
            co,si=wave(turn.lo,turn.hi,n)
            total.extend((density*f[name]*co,density*f[name]*si))
        for goal in goals:
            total.extend(goal.add(i,j,side,tri,self.cell(i,j,side),turn,normal,Z,Xt,Xp,density))
        return [x*(2*PI)*root_area(tri) for x in total]

def verdict(total,coverage,observations,scale,eta,B,R,goals=()):
    """B encloses the actual frozen conformal width and R is an exact upper bound for Dmax/rmsD."""
    if coverage!=RIGHT-LEFT:return dict(complete=False,covered=str(coverage),full=str(RIGHT-LEFT))
    k=(interval(1+eta)/(1-eta)).sqrt();s=interval(eta)/(1-interval(eta).sq()).sqrt()
    area,U,A,defect=total[:4];period=2*PI
    if scale<=0:raise ValueError('invalid common Hodge scale')
    if min(area.lo,U.lo,A.lo,B.lo,R)<=0:raise ArithmeticError('unresolved full area, energy or target radius')
    U=interval(U.hi);A=interval(A.hi);cg=period/B;ag=period*B
    e1=U-period.sq()/A;e2=A-period.sq()/U
    if min(e1.hi,e2.hi)<0:raise ValueError('inconsistent energies for conforming trials')
    e1=interval(min(max(Q(0),e1.hi),defect.hi));e2=interval(min(max(Q(0),e2.hi),(defect/(scale*scale)).hi))
    def error(E,Eg,debit):
        direct=(k*E/Eg-1).hi
        if direct<0:return None
        return min(interval(direct).sqrt().hi,(s+(k*debit/Eg).sqrt()).hi)
    u=error(U,cg,e1);a=error(A,ag,e2)
    if u is None or a is None:return dict(complete=True,strict_exclusion=True,reason='energy below the fixed target comparison')
    rows=[]
    for i,(n,name) in enumerate(observations):
        re,im=total[4+2*i:6+2*i]
        length=(re.sq()+im.sq()).sqrt()/area
        lip=ZERO if name=='one' else 2*PI
        right=interval(eta)+R*(lip*u/PI+interval(abs(n)*a)*max(Q(1),(B/PI).hi))
        rows.append(dict(frequency=n,profile=name,moment_low=str(length.lo),rhs_upper=str(right.hi),
                         excludes=bool((1-eta)*length.lo>right.hi)))
    base=4+2*len(observations);posterior=[]
    for j,goal in enumerate(goals):
        trial,b2,t2,projection=total[base+4*j:base+4*j+4]
        # P and sigma here represent the unnormalized area source rho*(c-c0).
        # A different c0 has no effect on the angular error with zero physical mean.
        d=(k*k*k*R*R*max(Q(1),(B/PI).hi)**2*e2/ag).sqrt()
        n=abs(goal.n);charge=(b2/area).sqrt()*d+t2.sqrt()*e2.sqrt()/area+d.sq()*Q(n*n,2)
        lower=(trial-projection)/area-charge
        target=(interval(eta)+R*s*n*max(Q(1),(B/PI).hi))/(1-eta)
        posterior.append(dict(frequency=goal.n,phase_turn=str(goal.phase),goal_lower=str(lower.lo),target_upper=str(target.hi),
                              angular_rms_bound=str(d.hi),adjoint_remainder_upper=str(charge.hi),excludes=lower.lo>target.hi))
    return dict(complete=True,strict_exclusion=any(z['excludes'] for z in rows+posterior),rows=rows,posterior=posterior,coverage=str(coverage),
                common_hodge_scale=str(scale),hodge_defect_upper=str(defect.hi),area=[str(area.lo),str(area.hi)],trial_energy_upper=list(map(str,(U.hi,A.hi))))
