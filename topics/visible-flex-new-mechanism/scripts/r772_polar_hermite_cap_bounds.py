"""Full-angle bounds on the exact cubic-Hermite Cartesian body on the two true cap sectors."""
from math import factorial
from r734_true_dyadic_tail import I,D,ZERO as Z,ONE as O,monotone_trans


def fp(x):return I(D.from_float(float(x)))
def upper(x):return I(I(x).norm())
def sqrt(x):return monotone_trans(x,'sqrt')
def hi(*xs):return I(max(I(x).hi for x in xs))


class Taylor:
    """Nonnegative majorants, normalized coefficients (r<=1, phi<=2)."""
    def __init__(self,v=Z,dr=Z):
        self.c={(0,0):I(v),(1,0):I(dr)}
    @classmethod
    def entries(cls,d):
        q=cls();q.c=d;return q
    def __add__(self,x):
        y=x if isinstance(x,Taylor) else Taylor(x)
        return Taylor.entries({k:self.c.get(k,Z)+y.c.get(k,Z) for k in self.c.keys()|y.c.keys()})
    __radd__=__add__
    def __mul__(self,x):
        y=x if isinstance(x,Taylor) else Taylor(x)
        out={}
        for (i,j),a in self.c.items():
            for (k,l),b in y.c.items():
                if i+k<=1 and j+l<=2:
                    p=(i+k,j+l);out[p]=out.get(p,Z)+a*b
        return Taylor.entries(out)
    __rmul__=__mul__
    def inc(self):
        return Taylor.entries(dict(self.c)|{(0,0):Z})
    def value(self,i,j):
        return self.c.get((i,j),Z)*factorial(j)


def exponential(inc):
    z=inc.inc()
    return 1+z+z*z*I('.5')+z*z*z*(O/6)


def square_root(arg,constant,den):
    v=arg.inc()
    return Taylor(constant)+v*(O/(2*den))+v*v*(O/(8*den**3))+v*v*v*(O/(16*den**5))


def scalar_at(jet,i,which):
    import numpy as np
    val=np.asarray(jet.jet(which,0))
    return upper(fp(val.real.ravel()[0 if val.size==1 else i]))


def endpoint(i,mat,terms):
    slopes=[]
    for (j,_),(b,d) in terms.items():
        slopes.append((j,scalar_at(b,i,0),scalar_at(b,i,1),scalar_at(d,i,0),scalar_at(d,i,1)))
    def coeff(col,n):return sum((p[col]*int(p[0])**n for p in slopes),Z)
    ds,dss,dsss=(coeff(3,n) for n in (1,2,3))
    dr,drs,drss=(coeff(4,n) for n in (0,1,2))
    low=1-ds
    if low.lo<=0:raise ArithmeticError('The full-angle physical cap speed is unseparated.')
    s1=1/low;s2=dss*s1*s1/low
    sr=dr/low;dsr=drs+dss*sr
    sr1=dsr*s1/low
    sr2=((drss+dsss*sr)*s1*s1+2*dss*s1*sr1+dsr*s2)/low
    s=Taylor.entries({(0,0):Z,(0,1):s1,(0,2):s2/2,(1,0):sr,(1,1):sr1,(1,2):sr2/2})
    b0=Taylor();d0=Taylor();bs=Taylor()
    for j,b,br,d,dd in slopes:
        wave=exponential(s*int(j));bv=Taylor(b,br)*wave
        b0+=bv;d0+=Taylor(d,dd)*wave;bs+=bv*int(j)
    ba=bs.value(0,0)
    if ba.hi>=1:raise ArithmeticError('Unseparated exact polar mass at a Hermite endpoint.')
    W=upper(fp(mat['w'][i]));Wp=upper(fp(mat['wp'][i]))
    # m-1 <= W^2/2, |p|<=W, |dp/dW|<=1, |mu'|<=W |W'|.
    small_m=Taylor(W*W/2,W*Wp);m=1+small_m
    mu=Taylor(W*W/2,W*Wp)
    rad=Taylor(W,Wp)*square_root(bs,sqrt(1+ba),sqrt(1-ba))
    kappa=mu*(b0+d0);phase=Taylor.entries({(0,1):O})
    R=exponential(phase);q=exponential(kappa)
    # |e^{ik}-1|<=|k|. Higher derivatives follow the ordinary exponential.
    rotation_diff=Taylor.entries(q.c|{(0,0):kappa.value(0,0)})
    z=rad*exponential(s)
    proj=rad*exponential(s+phase+kappa.inc())
    square=rad*rad*I('.25');den=sqrt(1-square.value(0,0))
    lam=square_root(square,O,den)
    # P_h=e^{i delta}-z (z.e_delta)/2, P_z=-lambda (z.e_delta).
    # The sum of planar modulus and absolute height bounds the Euclidean norm.
    pdiff=R*rotation_diff+z*proj*I('.5')+lam*proj
    difference=small_m*R+m*pdiff
    return ([difference.value(0,j) for j in range(3)],
            [difference.value(1,j) for j in range(3)])


def cap_report(side,depth,r,mat,frame,center):
    ratio=I(15)/44 if side==-1 else O
    width=ratio/(512*2**depth)+I('1e-16')
    pos=I('.075') if side==-1 else I('.22')
    nodes=range(len(r)) if side==-1 else range(len(r)-1,-1,-1)
    used=[]
    for i in nodes:
        used.append(i)
        if upper(fp(r[i])-pos).lo>width.hi:break
    if not all(frame['polar_mask'][i] for i in used):
        return dict(available=False,side=side,reason='A nonpolar transition intersects the Hermite cap sector.')
    try:bounds=[endpoint(i,mat,frame['polar_radial_rows']) for i in used]
    except ArithmeticError as ex:return dict(available=False,side=side,reason=str(ex))
    d=[Z,Z,Z]
    for (i,j),(left,right) in zip(zip(used,used[1:]),zip(bounds,bounds[1:])):
        h=fp(max(r[i],r[j]))-fp(min(r[i],r[j]))
        if h.lo<=0:raise ArithmeticError('Duplicate finite physical Hermite endpoints.')
        d=[hi(v,I('1.5')*(left[0][k]+right[0][k])/h+2*hi(left[1][k],right[1][k]))
           for k,v in enumerate(d)]
    rr=I('.0749')
    dp=width**2*d[0]/2;dv=width*d[0];dh=width**2*d[1]/(2*rr)
    mix=width*d[1]/rr;ph=width**2*d[2]/(2*rr**2)
    e=dv+dh;cross=e+dv*dh
    if max(e.hi,cross.hi)>=D('.4'):
        return dict(available=False,side=side,reason='Full-angle cap tangent enclosure is too wide.')
    dn=2*cross/(1-cross);k=(hi(d[0],ph+dn/rr)+mix+dn/rr)/(1-e)**2
    W=8*(2/(I(512)*2**depth))**3
    eta=W*W+2*e+e*e
    if side==-1:
        cx,cy,cz=map(fp,center);off=sqrt(cx**2+cy**2)
    else:cz=off=Z
    radius=(pos+width if side==-1 else pos)+off+dp
    height=((pos+width)*I('.271') if side==-1 else Z)+dp
    lo,hi_z=cz-height,cz+height;ht=-lo-I('.045')
    wall=radius+(I('2.914') if ht.hi>=0 else I('2.9'))*ht+I('.18492')
    ok=(3*k).hi<D(100) and dn.hi<D('.2') and (radius+I('.06')).hi<D('.28499') and wall.hi<D('.4215')
    return dict(available=bool(ok),side=side,physical_endpoint_count=len(used),
        normalized_metric_operator_upper=str(eta.hi),principal_curvature_upper=str(k.hi),
        normal_displacement_upper=str(dn.hi),max_radius_upper=str(radius.hi),
        minimum_z_lower=str(lo.lo),maximum_z_upper=str(hi_z.hi),velocity_all_angle_radial_upper=[str(p.hi) for p in d],
        object='same declared finite Hermite Cartesian surface on every underlying material point',
        IEEE_roundoff_and_full_central_certificate=False)
