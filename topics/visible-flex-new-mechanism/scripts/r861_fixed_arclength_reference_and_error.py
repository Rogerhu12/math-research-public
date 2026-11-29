"""A single fixed R858 material in arclength and quantified finite observation error."""
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid
from r858_continuous_ordered_normal_ball_blocks import bounds
from r858_full_depth_trial_jets import lit
from r858_frozen_metric_and_all_material_jets import one_metric
from r859_material_two_jets_with_variations import Jet,bernstein


def encoded(v):
    return [v.numerator,v.denominator]


def upward(q):
    v=float(q)
    return np.nextafter(v,np.inf) if lit(v)<q else v


def node_metric(book,w,source,t):
    previous=book.material_points.get(float(t).hex())
    if previous is not None:return previous
    def measure():
        m,d=one_metric(w,source,lit(t),lit(t),'binary_source_lift')
        return bounds(m),bounds(d)
    return book.unit('R861_fixed_material_point_speed_and_radius',
                     [aid(w.q[-10:]),float(t)],measure)


def segment(book,w,source,a,b):
    """For this whole material subinterval, bound actual arclength and circumference."""
    def measure():
        m,d=one_metric(w,source,lit(a),lit(b),'binary_source_lift')
        if d.lo<=0 or m.lo<=0:
            c=float(a+(b-a)*.5)
            if not a<c<b:raise ValueError('positive original material unresolved at adjacent abscissae')
            left=segment(book,w,source,a,c);right=segment(book,w,source,c,b)
            return [[min(x[0],y[0]),max(x[1],y[1])] for x,y in zip(left,right,strict=True)]
        return [bounds(m),bounds(d)]
    return book.unit('R861_positive_true_arc_increment_and_radius_range',
                     [aid(w.q[-10:]),float(a),float(b)],measure)


def central_speed_and_derivative(q,source,t):
    """Enclose the first two derivatives of the fixed arclength at a true central label."""
    from r857_complete_finite_shoulder_position_bounds import R,rational,rng,square
    from r858_frozen_metric_and_all_material_jets import material_parameters,smooth_value,bernstein as enclosure
    from r858_outer_positive_material_graph import exp_range
    t0,_,_,_,_,alpha=material_parameters('R851','binary_source_lift')
    x=lit(t)
    if not 0<x<t0:raise ValueError('original diagnostic label outside the central positive material')
    u=rational(x/t0);t=rational(x);one=rng(1.);sp=t*(one-t);p=u*(one-u)
    c=source['binary_source_lift'];amp=R(*c['amp'])
    cuts=c['m'];dc=[bounds(rational(5/t0)*(R(*b)-R(*a))) for a,b in zip(cuts,cuts[1:])]
    M=enclosure(cuts,u)+amp*square(p)*p
    Mr=enclosure(dc,u)+amp*rational(3/t0)*square(p)*(one-2*u)
    gate=one-smooth_value(u)
    w=rational(64*alpha)*square(sp)*sp*gate
    dw=rational(64*alpha)*(3*square(sp)*(one-2*t)*gate-
            square(sp)*sp*rational(30/t0)*square(p))
    y=2*t-one;cheb=[one,y];dcheb=[rng(0.),rng(2.)]
    for i in range(2,5):
        cheb.append(2*y*cheb[-1]-cheb[-2])
        dcheb.append(4*cheb[-2]+2*y*dcheb[-1]-dcheb[-2])
    coeff=np.asarray(q)[-10:-5]
    f=sum((float(a)*b for a,b in zip(coeff,cheb,strict=True)),rng(0.))
    df=sum((float(a)*b for a,b in zip(coeff,dcheb,strict=True)),rng(0.))
    factor=exp_range(w*f)
    return bounds(M*factor),bounds((Mr+M*(dw*f+w*df))*factor)


def construct(book,q,source,density):
    w=SimpleNamespace(q=np.asarray(q),design_degree=4,tail=SimpleNamespace(kind='R851'))
    cuts=np.unique(np.r_[np.linspace(0.,1.,density+1),float(.82),.7870063867460947,.7884615384615384])
    L0=L1=Q(0);prefix=[(L0,L1)];ranges=[]
    for a,b in zip(cuts,cuts[1:]):
        mh,D=segment(book,w,source,float(a),float(b))
        length=lit(b)-lit(a);L0+=length*lit(mh[0]);L1+=length*lit(mh[1])
        prefix.append((L0,L1));ranges.append(D)
    knots=np.array([float((a+b)/2) for a,b in prefix])
    if np.min(np.diff(knots))<=0:raise ValueError('unresolved increasing material arclength mesh')
    radius=np.array([np.mean(node_metric(book,w,source,float(t))[1]) for t in cuts])
    h=np.diff(knots);sec=np.diff(radius)/h
    T=Q(3,4)
    slope=np.r_[float((1+3*T*T)/(1+T*T)),
                (h[1:]*sec[:-1]+h[:-1]*sec[1:])/(h[:-1]+h[1:]),1.]
    controls=np.stack((radius[:-1],radius[:-1]+h*slope[:-1]/3,
                       radius[1:]-h*slope[1:]/3,radius[1:]),axis=1)
    # Each primary finite curb uses the binary knots, endpoint radii and slopes
    # as single shared quantities. Controls are formed as rational expressions
    # of these sources. The numerical evaluator uses the equivalent Hermite form.
    rate=Q(1)
    for a,b,A,B,u,v in zip(knots,knots[1:],radius,radius[1:],slope,slope[1:]):
        d=lit(b)-lit(a);mid=3*(lit(B)-lit(A))/d-lit(u)-lit(v)
        rate=max(rate,abs(lit(u)),abs(lit(v)),abs(mid))
    errors=[]
    for i,(D0,D1) in enumerate(ranges):
        z=lit(radius[i]);length_error=max(abs(prefix[i][0]-lit(knots[i])),
                                         abs(prefix[i+1][1]-lit(knots[i])))
        errors.append(upward(rate*length_error+max(abs(z-lit(D0)),abs(z-lit(D1)))))
    outer=max(abs(lit(radius[-1])-lit(1.02))+(1+rate)*max(abs(L0-lit(knots[-1])),abs(L1-lit(knots[-1]))),
              Q(0))
    errors.append(upward(outer))
    return dict(material_knots=cuts,arclength_knots=knots,radii=radius,slopes=slope,
                arclength_enclosures=[[encoded(a),encoded(b)] for a,b in prefix],
                radius_ranges=ranges,uniform_reference_error=max(errors),
                peak_length_derivatives={float(t).hex():book.unit('R861_true_speed_and_speed_derivative_at_original_peak',
                    [aid(q[-10:]),float(t)],lambda t=t:central_speed_and_derivative(q,source,t))
                    for t in (.7870063867460947,.7884615384615384)},
                reference_errors=np.asarray(errors),total_length_bounds=[encoded(L0),encoded(L1)],
                primary_model='R858-section-6-binary-root-lift-real-arithmetic-R851-ten-native-design-coefficients-v1',
                numerical_bernstein_controls=controls,exact_finite_model_lipschitz=encoded(rate))


def local_coordinate(z,mask):
    return Jet(coefficients={k:np.asarray(v)[mask] if np.asarray(v).ndim and
        np.asarray(v).shape[0]==len(mask) else v for k,v in z.c.items()})


def chart_radius(table,ell):
    """C1 piecewise Hermite and a flat continuation for trial rays longer than L."""
    x=table['arclength_knots'];r=table['radii'];d=table['slopes']
    value=np.asarray(ell.value);n=value.shape[0]
    if value.shape!=(n,1) or np.any(value<0):
        raise ValueError('geodesic arclength must be a forward scalar per launch')
    tags=np.searchsorted(x,value[:,0],side='right')-1
    result={}
    for cell in np.unique(tags):
        mask=tags==cell;v=local_coordinate(ell,mask)
        if cell==len(x)-1:
            f=r[-1]+v-x[-1]
        else:
            a,b=x[cell:cell+2];A,B=r[cell:cell+2];s,e=d[cell:cell+2]
            h=b-a;y=(v-a)/h
            f=bernstein([A,A+h*s/3,B-h*e/3,B],y)
        for key,z in f.c.items():
            z=np.asarray(z);width=max(1,z.shape[-1]) if z.ndim>1 else 1
            if key not in result:result[key]=np.zeros((n,width))
            result[key][mask]=np.broadcast_to(z,(np.count_nonzero(mask),width))
    return Jet(coefficients=result)
