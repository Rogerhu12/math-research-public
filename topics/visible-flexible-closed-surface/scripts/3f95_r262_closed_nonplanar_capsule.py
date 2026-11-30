"""Two exact nonplanar developable sleeves inside a complete, uniformly thick moving torus.

The angle tilt is explicit.  A single fixed moment restores exact spatial closure of
the moving spine. All geometric bounds use exact rationals and the previous R390
closed normal coordinates. No mesh or angular quadrature is used in the proof.
"""
from fractions import Fraction as Q
from math import comb
import hashlib, importlib.util, json
from pathlib import Path

def source(name,sha):
    p=Path(__file__).with_name(name+'.py')
    if hashlib.sha256(p.read_bytes()).hexdigest()!=sha:raise ValueError(name)
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

S=source('3f95_r262_thick_capsule_sleeves','c34c243d030aa85ca3d67c14d53e088d0000e88c38b5ee344a658c360fba0011')
EPS=Q(1,2**19)
N=3
def add(u,v):return [x+y for x,y in zip(u,v,strict=True)]
def product(u,v):return [sum(comb(k,i)*u[i]*v[k-i] for i in range(k+1)) for k in range(len(u))]
def constant(q):return [Q(q),Q(0),Q(0)]
def difference_of_product(u,du,v,dv):
    return add(product(u,dv),product(du,add(v,dv)))
def power_one(s,p):
    # s bounds the absolute jets of f−1 through order 2; bound those of f^p−1.
    low=1-s[0]
    assert low>0 and p in (-Q(1,2),-Q(3,2),Q(1,2))
    e0=2*s[0]/low**3
    out=[e0]
    for j in range(1,len(s)):
        Y=[1+out[0],*out[1:]]
        a=abs(p)*sum(comb(j-1,i)*s[i+1]*Y[j-1-i] for i in range(j))
        b=sum(comb(j-1,i)*s[i]*Y[j-i] for i in range(1,j))
        out.append((a+b)/low)
    return out

def prove(a=EPS):
    # Planar T0=(-sinθ,cosθ,0) and each of its real angular derivatives have norm 1.
    # For k≥2 the kth Taylor term of sin/cos(a sin2θ) times T0 or ez has
    # derivatives ≤a^k(2k+1)^j/k!, by its Fourier l1 convolution.
    # The first odd term multiplies fixed ez and hence is ≤2^j a.
    assert 0<a<Q(1,1000)
    diff=[2**j*a+5**j*a*a/(2*(1-Q(3,2)**4*a/3)) for j in range(5)]
    one=[Q(1)]*N;zero=constant(0);unit=constant(1)
    dt,dt1,dt2=diff[:3],diff[1:4],diff[2:5]
    sq=difference_of_product(one,dt1,one,dt1)
    inv=power_one(sq,-Q(1,2));K=power_one(sq,Q(1,2))
    n=difference_of_product(one,dt1,unit,inv)
    b=difference_of_product(one,dt,one,n)
    cross=add(difference_of_product(one,dt,one,dt1),zero)
    # The unperturbed T0 x T0' is the constant vector ez.
    det=difference_of_product(unit,cross,one,dt2)
    h=product(det,add(unit,power_one(sq,-Q(3,2))))
    dv=add(b,product(h,add(one,dt))) # B + h T − ez
    tau=product(h,add(unit,K))
    J=[Q(44,7)*tau[0],tau[0],tau[1]]
    un=add(n,product(J,add(unit,dv))) # N−N0−J(B+hT)
    prev=S.exact_geometry();rr=Q(prev['spine_r']);width=Q(prev['half_width_upper'])
    z=Q(3,10)+Q(prev['cap_height_upper']);curv=Q(prev['meridian_curvature_upper'])
    spine=S.spine;m=Q(spine.certificate()['maximum_absolute_radius_change_per_unit']['exact'])
    p1=0
    for lo,hi in ((0,spine.L),(spine.L,spine.H),(spine.H,1)):
        p=spine.spectrum(spine.basis(lo));dp=[(i+1)*v for i,v in enumerate(p[1:])]+[0]
        for i in range(32):p1=max(p1,*map(abs,spine.bezier(dp,lo+(hi-lo)*i/32,lo+(hi-lo)*(i+1)/32)))
    assert p1<20
    # Qcut=sgn(cosθ)(|cosθ|−1/32)_+^4, |Qcut|≤1, |Qcut'|≤4.
    # On two π/3 sectors |cosθ|> .86, cos(lambda)≥1−a²/2.
    den=Q(2)*Q(333,106)/3*Q(86,100)*(Q(86,100)-spine.L)**4*(1-a*a/2)
    xi=Q(44,7)*m*a*a/(2*den)
    d=Q(3,20)
    dc1=(1+d*m)*dt[0]+d*xi
    dc2=d*p1*dt[0]+(1+d*m)*dt1[0]+d*xi*(4+1+dt1[0])
    dc=[Q(44,7)*dc1,dc1,dc2]
    e=[dc[j]+width*un[j]+z*dv[j] for j in range(3)]
    es=un[0]+dv[0];ets=un[1]+dv[1];ess=curv*es
    base=rr-width
    # n0=(Xtheta/(r+q)) x Xs up to the common orientation.
    at=e[1]/base
    att=e[2]/base+e[1]*d*p1/base**2
    ats=ets/base+e[1]/base**2
    norm=at+es+at*es
    normtheta=att*(1+es)+at*(1+ets)+es+ets
    norms=ats*(1+es)+at*(curv+ess)+ess
    assert norm<1
    dn=2*norm/(1-norm)
    dnt=(normtheta+norm+2*dn)/(1-norm)
    dns=(norms+(norm+2*dn)*curv)/(1-norm)
    tube=Q(3,10);outer=Q(61,200)
    E=e[0]+outer*dn
    # Extend D+v(n−n0) as a physical Lipschitz displacement with cutoff
    # equal to one up to tube and zero outside outer. The base tube has known
    # orthogonal columns, hence the summed directional bound dominates its norm.
    lt=(e[1]+outer*dnt)/(base-outer)
    ls=(es+outer*dns)/(1-outer*curv)
    lv=E/(outer-tube)+dn
    lip=lt+ls+lv
    Dupper=Q(293,100)+2*e[0];held=d-2*e[0]
    H=Q(3,5)-2*e[0]
    quotient=Q(prev['euclidean_quotient_ratio_lower'])*Q(293,100)-2*e[0]
    # x_theta at y fixed in the exact flat charts on each r leaf.
    jac=rr-d*xi-(z+width*J[0])*h[1]-width*(1+K[0])*(1+h[0]**2)
    assert min(base-outer,1-outer*curv,jac)>0 and lip<1
    assert tube>Dupper/10 and held>Dupper/20 and H>Dupper/5 and quotient>0
    # Keep g fixed as the first phase in the developed (x,y) chart.  In its
    # orthogonal material frame, compare the two upper triangular tangent maps.
    gauge=source('3f95_r262_thick_tube_arclength_gauge','f99b6212826ee606edb89ec2e308f484eb0098360862e480befc7fc2930e7e03')
    assert Q(gauge.certify(8192)['outer_B_upper'])<Q(34,25)
    kbar=1+K[0];fmin=1-width*kbar
    sigma=Q(88,7)*K[0]
    bzero=sigma+kbar*((z+width*J[0])*h[0]+width*sigma)/fmin
    bdiff=kbar*d*(Q(34,25)+Q(44,7)*xi)/fmin+2*bzero
    w=bdiff/(1-J[0]);perp_err=((1+J[0])/(1-J[0]))**2-1
    gram=Q(9,25)
    assert w*w*(1+gram-perp_err)<(gram-perp_err)**2 and gram>perp_err
    # At θ=2π, h=0 by reflection. On inner sleeve y=0 the arclength-only
    # map u=A_t has actual speed |1−b K/rho+Z h'/rho|. Bound both signs.
    radius=1+d*spine.evaluate(spine.spectrum(spine.basis(spine.H)),Q(1))
    # Integrate the actual affine angle π(s−e/2)/(1−e) on [e,1/2],
    # retaining the nonnegative first short fragment as a lower bound.
    piu=Q(355,113);e0=S.E
    blo=(1-e0)*(1-(piu*e0/(2*(1-e0)))**2/2)/piu
    assert blo>Q(311,1000)
    rho_hi=radius+d*xi;rho_lo=radius-d*xi
    speed_hi=1-blo*(1-K[0])/rho_hi+width*J[0]*h[1]/rho_lo
    speed_lo=1-width*kbar/rho_lo-width*J[0]*h[1]/rho_lo
    primitive_lower=1-(speed_hi/fmin)**2
    assert speed_lo>0 and primitive_lower>gram
    return dict(developed_fixed_Gram_upper=gram,arclength_only_same_g_lower=primitive_lower,
        tilt=a,closure_moment_denominator_lower=den,closure_ratio_abs_upper=xi,
        old_planar_radius_lower=rr,spatial_angle_jacobian_lower=jac,position_change_upper=e[0],
        closed_tube_displacement_Lipschitz_upper=lip,normal_tube_radius=tube,diameter_upper=Dupper,
        reach_over_D_lower=tube/Dupper,held_over_D_lower=held/Dupper,
        H_diameter_over_D_lower=H/Dupper,euclidean_quotient_over_D_lower=quotient/Dupper,
        total_curvature_average_error=K[0],integrated_torsion_abs_upper=J[0])

if __name__=='__main__':
    v=prove();print(json.dumps({k:float(q) for k,q in v.items()},sort_keys=True))
