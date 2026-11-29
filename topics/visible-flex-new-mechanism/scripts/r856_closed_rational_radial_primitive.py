"""One compact C2 transverse return built from shared rational native radial labels.

The stored tensor consists of position, velocity and acceleration at common
knots. Both adjacent quintics use the identical three endpoint numbers.
No closure correction or parameter-dependent branch is applied when reading.
"""
import numpy as np

# Exact material labels (16075+85*i)/25000 = .643+.0034*i.  Both ends
# and every interior shared label undergo one conversion to binary64.
NUMERATORS = 16075 + 85*np.arange(21, dtype=np.int64)
DENOMINATOR = 25000
KNOTS = NUMERATORS / DENOMINATOR


def _via_axis(a, ndim):
    return a.reshape((len(a),) + (1,)*(ndim-1))


def weighted_jets(value, slope):
    value, slope = np.asarray(value, float), np.asarray(slope, float)
    if (value.shape != slope.shape or value.shape[0] != len(KNOTS) or
            not np.isfinite(value).all() or not np.isfinite(slope).all()):
        raise ValueError('Incomplete radial Hermite operands')
    x = (KNOTS-KNOTS[0])/(KNOTS[-1]-KNOTS[0])
    y = 4*x*(1-x)
    w = _via_axis(y**3, value.ndim)
    dw = _via_axis(12*y**2*(1-2*x)/(KNOTS[-1]-KNOTS[0]), value.ndim)
    return w*value, dw*value+w*slope


def cell_integrals(value, slope):
    width = _via_axis(np.diff(KNOTS), value.ndim)
    return width*((value[:-1]+value[1:])/2 + width*(slope[:-1]-slope[1:])/12)


def primitive(rate, slope):
    areas = cell_integrals(rate, slope)
    xp = np.concatenate((np.zeros_like(rate[:1]), np.cumsum(areas, axis=0)))
    rounding = xp[-1].copy()
    # Use an identical zero jet on the two hard open bands. The adjacent
    # literal quintic uses this exact endpoint value, including its derivative.
    xp[-1] = 0.
    if np.any(rate[[0,-1]]) or np.any(slope[[0,-1]]):
        raise ValueError('A compact return had nonzero end velocity or acceleration')
    return dict(trace=np.stack((xp, rate, slope)), integrated_endpoint=rounding)


def full_gradient_return(D, Du):
    """This map is linear, including centering, so the same routine maps every q derivative."""
    dy, dd = weighted_jets(D, Du)
    w, dw = weighted_jets(np.ones(len(KNOTS)), np.zeros(len(KNOTS)))
    denominator = np.sum(cell_integrals(w,dw))
    if not np.isfinite(denominator) or denominator <= 0.:
        raise ArithmeticError('Nonpositive represented compact window area')
    mean = np.sum(cell_integrals(dy,dd),axis=0)/denominator
    ans = primitive(_via_axis(w,dy.ndim)*mean-dy, _via_axis(dw,dy.ndim)*mean-dd)
    return dict(**ans, center=mean, window_area=denominator)


def evaluate(trace, labels):
    """Position and its two actual derivatives in physical u at each requested label."""
    trace, labels = np.asarray(trace,float), np.asarray(labels,float)
    if trace.shape[:2] != (3,len(KNOTS)) or labels.ndim != 1 or not np.isfinite(labels).all():
        raise ValueError('Different radial tensor or material topology')
    out = np.zeros((3,len(labels),*trace.shape[2:]))
    inside = (labels>KNOTS[0]) & (labels<KNOTS[-1])
    if not inside.any():
        return out
    inds = np.flatnonzero(inside)
    ell = labels[inds]
    j = np.searchsorted(KNOTS,ell,side='right')-1
    width = _via_axis(KNOTS[j+1]-KNOTS[j],trace.ndim-1)
    u = _via_axis(ell-KNOTS[j],trace.ndim-1)/width
    y,v,a = trace[:,j]
    Y,V,A = trace[:,j+1]
    # Quintic Hermite in Bernstein form. Differentiate this very polynomial;
    # endpoints are shared values and derivative data of the two cells.
    c = np.stack((y, y+width*v/5, y+2*width*v/5+width**2*a/20,
                  Y-2*width*V/5+width**2*A/20, Y-width*V/5, Y))
    def casteljau(p):
        while len(p)>1:
            p = (1-u)*p[:-1]+u*p[1:]
        return p[0]
    out[0,inds] = casteljau(c)
    out[1,inds] = casteljau(5*np.diff(c,axis=0))/width
    out[2,inds] = casteljau(20*np.diff(c,n=2,axis=0))/width**2
    at = (ell==KNOTS[j])
    if at.any():
        out[:,inds[at]] = trace[:,j[at]]
    return out
