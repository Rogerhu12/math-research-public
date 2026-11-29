"""C2 upper spatial cap in the original marked world. All quantities are actual 3D fields.

The last small band uses the horizontal polar coordinates of the offset
surface itself. The numerical polar inverse reports its residual.
"""
import numpy as np
from scipy.special import ellipe, ellipeinc
from r859_material_two_jets_with_variations import Jet, lift, variable

A=.86
B=.035
OFFSET=.105
HALF=.83
RISE=.32
RIM=.28
TARGET=.30
TRIM=.02
ONSET=.0001
END=.001
TAU=.081
TOP=HALF+RISE+OFFSET
TWO_PI=2*np.pi
E_PARAM=1-(B/A)**2
D0=2*A*ellipe(E_PARAM)/np.pi+OFFSET
SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
G_END=RISE*RISE-ONSET*RISE+2*ONSET**2/7


def smooth(x):
    return x**3*(10+x*(-15+6*x))


def angular_blend(x):
    # A moving material coordinate may cross this interface in a directional
    # derivative of the complete second world jet.
    return x**4*(35+x*(-84+x*(70-20*x)))


def real_cube(x):
    return (x.log()/3).exp()


def profile(t):
    x=t/ONSET
    if float(np.max(t.value))<=ONSET:
        g=ONSET**2*x**5*(1-x+2*x*x/7)
        gp=ONSET*x**4*(5-6*x+2*x*x)
    elif float(np.min(t.value))>=ONSET:
        g=t*t-ONSET*t+2*ONSET**2/7
        gp=2*t-ONSET
    else:
        raise ValueError("wrapper must evaluate one radial chart row at a time")
    return g/G_END,gp/G_END


def ellipse(theta):
    sn,cs=theta.sincos()
    H=(A*A*cs**2+B*B*sn**2).sqrt()
    return H,(B*B-A*A)*sn*cs/H,sn,cs


def named_angle(theta):
    # Extend eccentric anomaly continuously from zero through one whole turn.
    whole=np.floor(theta/TWO_PI)
    t=theta-TWO_PI*whole
    eccentric=np.mod(np.arctan2(B*np.sin(t),A*np.cos(t)),TWO_PI)
    arc=A*(ellipeinc(eccentric+np.pi/2,E_PARAM)-ellipe(E_PARAM))
    return TWO_PI*whole+(arc+OFFSET*t)/D0


def original_normal_angle(phi):
    value=np.asarray(phi.value)
    turns=np.floor(value/TWO_PI)
    p=value-turns*TWO_PI
    lo=np.zeros_like(p);hi=np.full_like(p,TWO_PI)
    for unused in range(54):
        mid=(lo+hi)/2
        low=named_angle(mid)<p
        lo=np.where(low,mid,lo);hi=np.where(low,hi,mid)
    t=np.where(p==0,0,(lo+hi)/2)+turns*TWO_PI
    cs,sn=np.cos(t),np.sin(t)
    H=np.sqrt(A*A*cs*cs+B*B*sn*sn)
    er=A*A*B*B/H**3
    R=OFFSET+er
    # Taylor coefficients of d phi/d theta to fourth order.  The last
    # retained implicit coefficient also covers two material and one
    # parameter derivative on a displaced angle.
    from math import factorial
    h2=H*H
    z=[np.zeros_like(t)]+[(A*A-B*B)*.5*2**j*np.cos(2*t+j*np.pi/2)/
                            (factorial(j)*h2) for j in range(1,5)]
    series=[np.ones_like(t)]+[np.zeros_like(t) for j in range(4)]
    term=series.copy()
    b=1.
    for k in range(1,5):
        term=[sum((term[i]*z[j-i] for i in range(j+1)),np.zeros_like(t))
              for j in range(5)]
        b*=(-1.5-(k-1))/k
        series=[a+b*c for a,c in zip(series,term)]
    arr=[(OFFSET+er)/D0]+[er*series[j]/((j+1)*D0) for j in range(1,5)]
    wanted=phi-value
    d=lift(0.)
    for unused in range(3):
        e=arr[-1]*d**5+arr[-2]*d**4+arr[-3]*d**3+arr[-4]*d**2+arr[0]*d-wanted
        de=sum(((j+1)*arr[j]*d**j for j in range(5)),lift(0.))
        d=d-e/de
    result=t+d
    return result,float(np.max(abs(named_angle(t)-value)))


def offset_core(t,dt,trim,dtrim,theta,orientation):
    h,ht,sn,cs=ellipse(theta)
    f,ft=profile(t)
    H=(1-f)*h+f*TARGET-trim
    Htheta=(1-f)*ht
    speed_h=(TARGET-h)*ft*dt-dtrim
    length=(dt*dt+speed_h*speed_h).sqrt()
    R=H+orientation*OFFSET*dt/length
    Z=HALF+t-orientation*OFFSET*speed_h/length
    return [R*cs-Htheta*sn,R*sn+Htheta*cs,Z]


def terminal_surface(y,theta):
    v=1-y**3
    t=RISE-END*y**3
    trim=TRIM*v**3*(1-y)
    dtrim=TRIM*(-9*v*v*y*y*(1-y)-v**3)
    return offset_core(t,-3*END*y*y,trim,dtrim,theta,-1.)


def radial_label(u):
    Q=1+2*u+3*u*u
    # Both endpoint evaluation orders are deliberate.
    if float(np.max(u.value))<.5:
        t=RISE*(u+u**3*(4+u*(-7+3*u)))
    else:
        t=RISE*(1-(1-u)**3*Q)
    dt=RISE*(1-u)**2*(1+2*u+15*u*u)
    y=(RISE/END)**(1./3)*(1-u)*real_cube(Q)
    return t,dt,y


def direction(z):
    coeff={(i,j,0):v for (i,j,k),v in z.c.items() if k==1}
    return Jet(coefficients=coeff)


def probe(z):
    coeff=dict(z.c)
    if any(k!=0 for _,_,k in coeff):raise ValueError("polar chart expects unvaried input")
    coeff[(0,0,1)]=1.
    return Jet(coefficients=coeff)


def terminal_derivatives(y,angle):
    a=terminal_surface(probe(y),angle)
    b=terminal_surface(y,probe(angle))
    return [[direction(a[j]),direction(b[j])] for j in range(2)]


def corrections(J,dx,dy):
    det=J[0][0]*J[1][1]-J[0][1]*J[1][0]
    if np.min(det.value)<=0:raise ValueError("actual polar graph lost horizontal orientation")
    return (J[1][1]*dx-J[0][1]*dy)/det,(-J[1][0]*dx+J[0][0]*dy)/det


def no_value(z):
    return Jet(coefficients={k:v for k,v in z.c.items() if k!=(0,0,0)})


def polar_graph(x,y,guess_t,guess_a):
    # Invert the actual horizontal components. Set every retained derivative
    # from this same analytic implicit equation at the numerical root.
    s=lift(np.asarray(guess_t.value)+np.zeros_like(x.value))
    a=lift(np.asarray(guess_a.value)+np.zeros_like(x.value))
    for unused in range(10):
        row=terminal_surface(s,a)
        dx=x.value-row[0].value;dy=y.value-row[1].value
        if max(np.max(abs(dx)),np.max(abs(dy)))<=4e-15:break
        ds,da=corrections(terminal_derivatives(s,a),lift(dx),lift(dy))
        s=lift(s.value+ds.value);a=lift(a.value+da.value)
    row=terminal_surface(s,a)
    error=max(np.max(abs(row[k].value-z.value)) for k,z in enumerate((x,y)))
    if error>2e-13 or np.max(abs(s.value))>1./64:
        raise ValueError("unresolved finite chart on the actual top graph")
    for unused in range(3):
        row=terminal_surface(s,a)
        ds,da=corrections(terminal_derivatives(s,a),no_value(x-row[0]),no_value(y-row[1]))
        s=s+ds;a=a+da
    return [x,y,terminal_surface(s,a)[2]],float(error)


def seed_row(u_value,phi_value):
    """One common material row. The hard disk has fixed Cartesian coordinates."""
    u=variable(float(u_value),(1,0,0))
    phi=variable(np.asarray(phi_value,dtype=float),(0,1,0))
    t,dt,y=radial_label(u)
    # Near the top use phi itself, avoiding a finite cancellation at u=1.
    if u_value>=.75:
        angle=phi;anchor_error=0.
    else:
        theta,anchor_error=original_normal_angle(phi)
        w=angular_blend(u/.75)
        angle=theta+w*(phi-theta)
    raw_error=0.
    if float(y.value)<1.:
        out=terminal_surface(y,angle)
        if float(y.value)<1./256:
            g=(y*512-1)
            chi=lift(1.) if float(y.value)<=1./512 else 1-smooth(g)
            sn,cs=phi.sincos()
            # True Taylor expansion of horizontal radius in y at the circular stop.
            target=RIM+TRIM*y+3*END*OFFSET/TRIM*y*y
            if float(y.value)<=1./512:
                x,yy=target*cs,target*sn
            else:
                x=out[0]+chi*(target*cs-out[0])
                yy=out[1]+chi*(target*sn-out[1])
            out,raw_error=polar_graph(x,yy,y,angle)
    else:
        out=offset_core(t,dt,lift(0.),lift(0.),angle,1.)
    return out,dict(arc_mark_error=anchor_error,polar_inverse_xy_error=raw_error)


def traces(field):
    shape=np.broadcast_shapes(*(np.shape(z.value) for z in field))
    return np.stack([np.stack([np.broadcast_to(z.at(i,j),shape) for z in field],axis=-1)
                     for i,j in SIX])


def footprint(phi):
    z,e=seed_row(0.,phi)
    return traces(z),e


def static_height(x,y,sign):
    """Record the physical marker height separately from its large base ordinate."""
    markdata=((.010,0.,1),(-.007,.008,2),(-.007,-.008,3)) if sign>0 else ((0.,0.,4),)
    h=np.zeros_like(np.asarray(x)+np.asarray(y),dtype=float)
    for a,b,k in markdata:
        R=np.hypot(np.asarray(x)-a,np.asarray(y)-b)
        v=np.clip(R/.003,0,1)
        # The cutoff is identically one near the center and flat at its outer edge.
        w=np.clip(2*v-1,0,1)
        chi=1-w**3*(10+w*(-15+6*w))
        with np.errstate(divide="ignore"):
            h+=1e-8*chi*R*R*np.maximum(1.,np.log(np.e/np.maximum(R,1e-300)))**(-k)
    return h


def static_points(x,y,sign):
    """Static material coordinates at every phase."""
    return np.stack(np.broadcast_arrays(x,y,sign*TOP+static_height(x,y,sign)),axis=-1)

def interior_seed(u,phi):
    """Scattered coordinates on the open chart used by the two material flows.

    The flows are supported in .02<u<.85, with a .01 displacement budget.
    Each onset and the terminal polar chart lie outside this range.
    """
    if np.min(u.value)<.01 or np.max(u.value)>.86:
        raise ValueError("interior material registration left its certified chart")
    t,dt,y=radial_label(u)
    theta,err=original_normal_angle(phi)
    b=angular_blend(u/.75)
    w=b.where(u.value<.75,1.)
    theta=theta+w*(phi-theta)
    return offset_core(t,dt,lift(0.),lift(0.),theta,1.),err
