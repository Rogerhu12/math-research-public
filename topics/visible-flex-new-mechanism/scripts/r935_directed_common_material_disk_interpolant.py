"""Apply one fixed positive disk-selected tensor to a whole directed material interval."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval


def smooth9(z):
    # Nondecreasing on [0,1]. Evaluate rational endpoints before taking their hull.
    return z**5*(126+z*(-420+z*(540+z*(-315+70*z))))


def spline(t,knots,values):
    y=[Q(float(v)) for v in knots];v=[Q(float(u)) for u in values];le=[];ri=[]
    for a,b,l,r in zip(y[:-1],y[1:],v[:-1],v[1:],strict=True):
        lo=max(a,t.lo);hi=min(b,t.hi)
        if lo>hi:continue
        z0=smooth9((lo-a)/(b-a));z1=smooth9((hi-a)/(b-a))
        w0=l+(r-l)*z0;w1=l+(r-l)*z1
        le.append(min(w0,w1));ri.append(max(w0,w1))
    if not le:raise ValueError('outside the frozen radial material')
    return I(min(le),max(ri))


def target(F,t,ff,gg,mf):
    data=F.desc.get('material_disk_selection')
    if data is not None:
        wd=spline(t,data['knots'],data['v_ratio']);du=spline(t,data['knots'],data['du'])
        if wd.lo<=0 or gg.lo<=0:raise ArithmeticError('positive common target not separated on this cell')
        u=ff/gg+du;gg=gg/wd;ff=gg*u
    if gg.lo<=0:raise ArithmeticError('positive common target needs a narrower interval')
    return ((mf.sq()+ff.sq())/gg,ff,gg)
