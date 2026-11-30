"""Right-boundary convexity for the recorded finite cone under the common radial projection."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import interval,wave
from r938_certify_the_actual_conic_Fourier_and_radial_Hermite_projected_field import Cone,vec,scalar


def det(x,y):return x[0]*y[1]-x[1]*y[0]


def bounds(cone,a,b):
    j=cone.n
    P=cone.four(0,j,0,a,b);V=cone.four(0,j,1,a,b)
    acc=[interval(0) for k in (0,1,2)]
    for n in range(1,len(cone.re[0,j])):
        cos,sin=wave(a,b,n)
        for k in range(3):
            acc[k]+=-2*n*n*(cos*cone.re[0,j,n,k]-sin*cone.im[0,j,n,k])
    A=vec(*acc);rate=Q(8,5);t=-P[2];u=rate*V[2]
    d=V[:2]-scalar(u,P[:2]);dd=A[:2]-scalar(2*u,V[:2])+scalar(u.sq()-rate*A[2],P[:2])
    ray=wave(a,b,1)
    return dict(low_height=t-Q(15,100),high_height=Q(345,1000)-t,
                polar_orientation=det(P[:2],V[:2]),winding_half_plane=P[0]*ray[0]+P[1]*ray[1],
                projected_curvature_numerator_divided_by_exponential_squared=det(d,dd))


def certify_boundary(rec,bins=64,maxsplit=7):
    cone=Cone(rec);st=[(Q(i,bins),Q(i+1,bins),0) for i in range(bins)]
    cover=[]
    while st:
        a,b,depth=st.pop();v=bounds(cone,a,b);good=all(q.lo>0 for q in v.values())
        if not good and depth<maxsplit:
            m=(a+b)/2;st.extend(((a,m,depth+1),(m,b,depth+1)));continue
        cover.append(dict(turns=[str(a),str(b)],passed=good,bounds={k:[str(x.lo),str(x.hi)] for k,x in v.items()}))
    return dict(identity=cone.identity,right_circle=len(cone.rho)-1,cover=cover,
                entire_right_boundary_strictly_convex=all(v['passed'] for v in cover),
                full_interior_determinant_is_a_separate_operand=True)
