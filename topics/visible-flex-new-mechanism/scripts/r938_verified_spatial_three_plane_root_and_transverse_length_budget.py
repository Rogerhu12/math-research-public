"""Verified spatial endpoint root and transverse second-length budget for the three-plane R938 construction."""
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from mpmath import iv
from scipy.optimize import least_squares

iv.dps=38
L=Q(47,40);EPS=Q(1,2048);R0=Q(1,32);RM=R0-EPS
SCALE=Q(6,5)/(R0+R0**3);C=(1-R0**2)/(1+R0**2);S=2*R0/(1+R0**2)
K=Q(41,5)
OUT=Path('three-plane-results')


def fraction(raw):
    sg,m,e,_=raw
    if e<0:return Q((-1 if sg else 1)*m,1<<(-e))
    return Q((-1 if sg else 1)*m*(1<<e))


def ends(a):return tuple(fraction(v) for v in a._mpi_)


def ih(a):
    if isinstance(a,Q):return iv.mpf(a.numerator)/iv.mpf(a.denominator)
    return iv.mpf(a)


def box(a,b):
    return iv.mpf([ih(a).a,ih(b).b])


def cubic(r):return r+r**3/3


def invert(target):
    a=Q(0);b=Q(1)
    if not cubic(a)<=target<=cubic(b):raise ValueError('different hard germ')
    for _ in range(100):
        m=(a+b)/2
        if cubic(m)<=target:a=m
        else:b=m
    return a,b


def radius(a,b,base,scale):
    return box(invert(cubic(base)+a/scale)[0],invert(cubic(base)+b/scale)[1])


LR=radius(Q(1,200),Q(1,200),Q(3,4),1)
RR=ih(RM);CS=ih(C);SN=ih(S);SCL=ih(SCALE)
ONE=ih(1);ZERO=ih(0)
D0=[-SCL*SN*RR**2,SCL*(RR-RR**3/3)-(LR-LR**3/3),ih(Q(4,25))-SCL*CS*RR**2+LR**2]
CA=(1-LR**2)/(1+LR**2);SA=-2*LR/(1+LR**2)
CB=(1-RR**2)/(1+RR**2);SB=-2*RR/(1+RR**2)
AL=iv.atan2(SA,CA);BE=iv.atan2(SB,CB)


class D:
    def __init__(self,v,d=None):self.v=v;self.d=[ZERO]*3 if d is None else d
    @staticmethod
    def cast(x):return x if isinstance(x,D) else D(x)
    def __add__(self,x):
        x=self.cast(x);return D(self.v+x.v,[a+b for a,b in zip(self.d,x.d)])
    __radd__=__add__
    def __neg__(self):return D(-self.v,[-v for v in self.d])
    def __sub__(self,x):return self+-self.cast(x)
    def __rsub__(self,x):return self.cast(x)+-self
    def __mul__(self,x):
        x=self.cast(x);return D(self.v*x.v,[a*x.v+self.v*b for a,b in zip(self.d,x.d)])
    __rmul__=__mul__
    def __truediv__(self,x):
        x=self.cast(x);v=self.v/x.v;return D(v,[(a-v*b)/x.v for a,b in zip(self.d,x.d)])
    def sin(self):return D(iv.sin(self.v),[iv.cos(self.v)*a for a in self.d])
    def cos(self):return D(iv.cos(self.v),[-iv.sin(self.v)*a for a in self.d])
    def sqrt(self):
        w=iv.sqrt(self.v);return D(w,[a/(2*w) for a in self.d])


def atan(y,x):
    return D(iv.atan2(y.v,x.v),[(x.v*a-y.v*b)/(x.v**2+y.v**2) for a,b in zip(y.d,x.d)])


def spatial(data,h,middle_radius):
    g,k,r=[D(z,[ONE if j==i else ZERO for j in range(3)]) for i,z in enumerate(data)]
    cg,sg=g.cos(),g.sin();ck,sk=k.cos(),k.sin()
    v=[D(ZERO),cg,sg];V=[sg*SN,cg,sg*CS]
    cd=cg*cg+sg*sg*CS
    # Norm of the cross product retains accuracy for the small fixed physical tilt.
    cross=[cg*sg*(CS-1),sg*sg*SN,-cg*sg*SN]
    sd=sum((z*z for z in cross),D(ZERO)).sqrt()
    de=atan(sd,cd);n=[(u-cd*z)/sd for u,z in zip(V,v)]
    w=[ck*z-sk*t for z,t in zip(v,n)]
    ll=(g-AL)*r;lr=(g-BE)*r
    rm=r if middle_radius is None else D(ih(middle_radius))
    mid=D(ih(L)-2*h)-ll-lr-rm*(k*2+de)
    left=[D(ZERO),sg-SA,D(CA)-cg]
    right=[(D(CB)-cg)*SN,sg-SB,(D(CB)-cg)*CS]
    extra=[(sk*2+sd)*z+(ck*2-1-cd)*t for z,t in zip(v,n)]
    F=[(a+b)*r+e*rm+(z+zz)*h+mid*ww-d for a,b,e,z,zz,ww,d in zip(left,right,extra,v,V,w,D0)]
    return F,(ll.v,lr.v,mid.v,de.v)


def midpoint(v):
    a,b=ends(v);return float((a+b)/2)


def bounds(v):
    a,b=ends(v);return [str(a),str(b)]


def root_test(z,h,middle_radius):
    center=[Q.from_float(float(a)) for a in z];rad=Q(1,10**8)
    F,_=spatial([ih(a) for a in center],ih(h),middle_radius)
    boxdata=[box(a-rad,a+rad) for a in center]
    J,state=spatial(boxdata,ih(h),middle_radius)
    inv=np.linalg.inv([[midpoint(w) for w in row.d] for row in F])
    inv=[[ih(Q.from_float(float(x))) for x in row] for row in inv]
    size=0;residue=0
    for i in range(3):
        err=sum((inv[i][j]*F[j].v for j in range(3)),ZERO)
        residue=max(residue,*map(abs,ends(err)))
        total=0
        for k in range(3):
            rem=ih(int(i==k))-sum((inv[i][j]*J[j].d[k] for j in range(3)),ZERO)
            total+=max(map(abs,ends(rem)))
        size=max(size,total)
    ok=size<1 and residue+rad*size<rad
    return ok,dict(center=list(map(str,center)),radius=str(rad),iteration_norm_upper=str(size),
                   residual_upper=str(residue),strict_inclusion_gap=str(rad-rad*size-residue)),boxdata,state


def jets(r,scale):return scale*r*(1+r**2),(1+3*r**2)/(1+r**2),4*r/(scale*(1+r**2)**3)


A,U,A2=jets(LR,ONE);B,V,B2=jets(RR,SCL);l=ih(L)
CTRL=[A,A+l*U/5,A+2*l*U/5+l*l*A2/20,B-2*l*V/5+l*l*B2/20,B-l*V/5,B]
DER=[5*(b-a)/l for a,b in zip(CTRL[:-1],CTRL[1:])]


def bern(c,x):
    n=len(c)-1
    return sum((comb(n,i)*w*(x**i)*((1-x)**(n-i)) for i,w in enumerate(c)),ZERO)


def metric(a,b):
    s=box(a,b);v=bern(CTRL,s/l);u=bern(DER,s/l)
    if a>=2*EPS and b<=L-2*EPS:return v,u
    right=a>=L-2*EPS
    lo,hi=(L-b,L-a) if right else (a,b)
    if hi>2*EPS:raise ArithmeticError('cell crosses physical collar')
    true,up,_=jets(radius(a-L,b-L,RM,SCALE),SCL) if right else jets(radius(a+Q(1,200),b+Q(1,200),Q(3,4),1),ONE)
    if hi<=EPS:return true,up
    if lo<EPS:raise ArithmeticError('cell crosses end of exact Enneper material')
    z=box((lo-EPS)/EPS,(hi-EPS)/EPS);w=z**3*(10-15*z+6*z*z)
    dw=30*z*z*(1-z)**2/ih(EPS)*(-1 if right else 1)
    return true+w*(v-true),up+w*(u-up)+dw*(v-true)


def integrals(n):
    edges=sorted(set([Q(0),EPS,2*EPS,L-2*EPS,L-EPS,L]+[L*Q(i,n) for i in range(n+1)]))
    out=[]
    for a,b in zip(edges[:-1],edges[1:]):
        D,U=metric(a,b)
        if ends(D)[0]<=0:raise ValueError('R924 radius lost positivity')
        out.append((a,b,ih(b-a)*D**2,ih(b-a)*U**2))
    return out


def budget(h,data,state,panels):
    ll,lr,mid,de=state;ll0,ll1=ends(ll);lr0,lr1=ends(lr)
    g,k,r=data;left=0;right=0;tw=0;cost=0
    for a,b,dd,du in panels:
        cost+=ends(du)[1]
        if b<=ll0:left+=ends(dd)[0]
        if a>=L-lr0:right+=ends(dd)[0]
        if b>ll0 and a<ll1+h or b>L-lr1-h and a<L-lr0:tw+=ends(dd)[1]
    # arcsin(1/32) < .032 follows from sin(.032)>1/32, explicitly verified below.
    maxomega=ih(Q(102,100))*(iv.pi/2+ih(Q(32,1000)))/ih(h)
    bound=ih(cost)+A*U-B*V+maxomega**2*ih(tw)
    capacity=ih(K*(left+right))/r
    tests={'positive_middle_straight':mid,'angle_gamma_lower':g-ih(1),'angle_gamma_upper':ih(Q(145,100))-g,
           'angle_xi':k,'angle_xi_upper':ih(Q(1,2))-k,'radius_margin':r-ih(Q(3,25)),
           'two_straights_above_one_fifth':ih(h-Q(1,5)),
           'end_tangent_angle_margin':iv.pi/2-(g-BE),'middle_tangent_margin':iv.pi/2-(k+de),
           'twist_speed_margin':ih(Q(25,3))-maxomega,
           'binormal_angle_margin':iv.sin(ih(Q(32,1000)))-ih(Q(1,32)),
           'endpoint_length_second_variation_positive':A*U-B*V,
           'transverse_curvature_and_length_margin':capacity-bound}
    return dict(strict=all(ends(v)[0]>0 for v in tests.values()),values={k:bounds(v) for k,v in tests.items()},
                left_capacity_weight=str(left),right_capacity_weight=str(right),twist_weight_upper=str(tw),
                fixed_radial_variation_upper=str(cost),capacity=bounds(capacity),cost_upper=bounds(bound))


def main():
    OUT.mkdir(exist_ok=True);cache=integrals(1024)
    result={'material':'R924','attempts':[],'complete_shell':False,'qualified_three_plane_sector':False}
    def save(): (OUT/'original-root-and-length-budgets.json').write_text(json.dumps(result,indent=2)+'\n')
    cases=[(Q(x),Q(243,2000)) for x in ('.23','.235','.225','.24','.22','.245','.215','.25','.21','.205','.252','.26')]
    cases += [(Q(x),None) for x in ('.245','.25','.242','.252','.255','.26','.2405','.265')]
    for h,middle_radius in cases:
        def numeric(z):
            vals,_=spatial([ih(Q.from_float(float(v))) for v in z],ih(h),middle_radius)
            return np.asarray([midpoint(y.v) for y in vals]),np.asarray([[midpoint(v) for v in y.d] for y in vals])
        for start in ([1.24,.12,.138],[1.29,.27,.132],[1.12,.4,.125]):
            row=dict(h=str(h),middle_turn_radius=str(middle_radius) if middle_radius is not None else "same as outer",initial=start);result['attempts'].append(row)
            try:
                fit=least_squares(lambda z:numeric(z)[0],start,jac=lambda z:numeric(z)[1],
                    bounds=([1.001,.0001,.108],[1.449,.499,.20]),gtol=1.e-13,xtol=1.e-13,ftol=1.e-13,max_nfev=90)
                row.update(center=fit.x.tolist(),cartesian_residual=fit.fun.tolist(),evaluations=fit.nfev)
                ok,boxdata,xyz,state=root_test(fit.x,h,middle_radius);row['verified_root']=ok;row['contraction']=boxdata
                if ok:
                    row['material_budget']=budget(h,xyz,state,cache)
                    if row['material_budget']['strict']:result['qualified_three_plane_sector']=True
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:row['error']=repr(ex)
            save()
            if result['qualified_three_plane_sector']:
                print('R938_THREE_PLANE',json.dumps(row));return
    print('R938_THREE_PLANE',json.dumps({'qualified':False,'attempts':len(result['attempts'])}))


if __name__=='__main__':main()
