"""Physical endpoint and infinitesimal image tests for a released spatial Fourier projection.

The position at theta=pi and the velocity at theta=0 are evaluated as exact
integer combinations of the saved binary Fourier coefficients. The common
mid-sphere belongs to the real projective H88 family.
"""
from fractions import Fraction as Q
import numpy as np
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,I,box
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import Body
from r935_directed_endpoints_of_both_full_material_time_numerators import Displacement


class LinearField(Body):
    """Each saved coefficient is multiplied by its original integer, with no rounded summation."""
    def __init__(self,world,terms,include_middle):
        count=len(world.modes)+3*len(world.fields)
        regular=[i for i,m in enumerate(world.modes) if m[0]>=0]
        tags=[i for i,m in enumerate(world.modes) if m[0]<0]
        args=(world.model,world.axis,[world.modes[i] for i in regular],world.fields)
        rows=[];M=[[Q(int(include_middle and i==j)) for j in range(3)] for i in range(3)]
        V=[[Q(0) for j in range(3)] for i in range(3)]
        for factor,co in terms:
            if co.shape!=(count+6,3) or int(factor)!=factor:
                raise ValueError('a true scalar basis and an integer time factor are required')
            if not factor:continue
            row=np.r_[0.,co[:count].ravel()]*np.sign(factor)
            # Body sums individual binary rows as exact rationals.
            rows.extend([row]*abs(int(factor)))
            for i in range(3):
                for j in range(3):
                    M[i][j]+=int(factor)*F(co[count+i,j])
                    V[i][j]+=int(factor)*F(co[count+3+i,j])
        if not rows:rows=[np.zeros(1+3*count)]
        keep=[0]+[1+3*i+j for i in regular for j in range(3)]+list(range(1+3*len(world.modes),1+3*count))
        self.field=Displacement(*args,[[row[i] for i in keep] for row in rows])
        self.tagged=[(world.modes[i],j,sum(F(row[1+3*i+j]) for row in rows)) for i in tags for j in range(3)]
        zero=np.zeros(len(keep))
        self.middle=Body(*args,[zero])
        first=zero.copy();first[0]=1.
        self.velocity=Displacement(*args,[first]);self.M=M;self.V=V
        self.maxk=max(self.field.maxk,self.middle.maxk,self.velocity.maxk)

    def radial(self,l,r):
        def mapped(body,mat):
            return [(j,k,t,mat[i][j]*x) for i,k,t,x in body.radial(l,r)
                    for j in range(3) if mat[i][j]]
        out=self.field.radial(l,r)+mapped(self.middle,self.M)+mapped(self.velocity,self.V)
        if self.tagged:
            z=I(l,r);body=self.middle;den=1-body.alpha*z;inv=I(1/den.b,1/den.a)
            xy=body.c*inv*(1-z.sq()).sqrt()*(body.b+(1-body.b)*z.sq()).sqrt()
            base=(xy*body.ax[0],xy*body.ax[1],body.ax[2]*(z-body.alpha)*inv)
            def square(t):return (63-6*t-9*t*t)/64
            lo=min(square(l),square(r));hi=max(square(l),square(r))
            if l<=-Q(1,3)<=r:hi=Q(1)
            k2=I(lo,hi)
            for (power,k,t),d,coef in self.tagged:
                if power not in (-1,-2):raise ValueError('unknown projective tagged scalar')
                if coef:out.append((d,k,t,coef*(k2.sqrt() if power==-1 else k2)*base[t if k else 2]))
        return out


def free_endpoint(world,co):
    return LinearField(world,[(-2,co[2*(m-1)]) for m in range(1,len(co)//2+1,2)],True)


def free_speed(world,co):
    return LinearField(world,[(m,co[2*m-1]) for m in range(1,len(co)//2+1)],False)


def image_moment(world,speed,cells):
    """Enclose the actual middle derivative of the centered third moment of ell, divided by 2*pi."""
    if int(cells)!=cells or cells<1:raise ValueError('a positive integer latitude partition is required')
    body=speed.middle;alpha=body.alpha;c=body.c;b=body.b
    sx,sy,sz=body.ax;answer=[I(0),I(0)]
    # Exact angular Fourier coefficient of e^(3ip) times the normal-area row times the velocity.
    # The first two rows are cos(p) and sin(p); the third one is constant.
    weights={}
    for k in (2,4):
        weights[0,k,0]=(Q(1,4),0);weights[0,k,1]=(0,Q(1,4))
        sign=1 if k==2 else -1
        weights[1,k,0]=(0,Q(sign,4));weights[1,k,1]=(Q(-sign,4),0)
    weights[2,3,0]=(Q(1,2),0);weights[2,3,1]=(0,Q(1,2))
    for i in range(cells):
        l=Q(2*i,cells)-1;r=Q(2*(i+1),cells)-1;z=I(l,r)
        zz=z.sq();P=(1-zz)*(b+(1-b)*zz)
        Pp=2*z*(1-2*b-2*(1-b)*zz)
        den=1-alpha*z;inv=I(1/den.b,1/den.a)
        radius=c*inv*P.sqrt()
        height_prime=c*c*inv.sq()
        radius_radius_prime=c*c*(Pp*inv.sq()*Q(1,2)+alpha*P*inv.sq()*inv)
        meridian=(sy*sz*radius*height_prime,sx*sz*radius*height_prime,-sx*sy*radius_radius_prime)
        r3=radius.sq()*radius
        part=[I(0),I(0)]
        for out,k,t,v in speed.radial(l,r):
            w=weights.get((out,k,t))
            if w:
                for j in range(2):
                    if w[j]:part[j]+=v*meridian[out]*w[j]
        for j in range(2):answer[j]+=(r-l)*r3*part[j]
    bounds=[[str(v.a),str(v.b)] for v in answer]
    return dict(latitude_cells=int(cells),full_azimuth_integrated=True,
            centered_complex_volume_moment_rate_over_two_pi=bounds,
            positive_image_discrepancy_from_true_middle=bool(any(v.a>0 or v.b<0 for v in answer)))

class ParentSpeed:
    """Actual theta derivative of retained original ordinary-power speed after s=alpha*tan(theta/2)."""
    def __init__(self,world,parent,first,second,alpha):
        from r935_directed_endpoints_of_both_full_material_time_numerators import FullEndpoint
        zero=np.zeros(world.dimension)
        self.actual=FullEndpoint(world,[parent[1],first[1]],[second[1]])
        self.middle=FullEndpoint(world,[zero],[zero])
        self.factor=F(alpha)/2

    def radial(self,l,r):
        return [(d,k,t,self.factor*v) for d,k,t,v in self.actual.radial(l,r)]+[
            (d,k,t,-self.factor*v) for d,k,t,v in self.middle.radial(l,r)]
