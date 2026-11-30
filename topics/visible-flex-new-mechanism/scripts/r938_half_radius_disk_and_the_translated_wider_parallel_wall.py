"""R938 one-tenth-diameter world. Absolute lengths are in the physical spatial coordinates."""
import numpy as np
from scipy.special import beta, betainc
from r859_material_two_jets_with_variations import Jet, variable

RB = float(1.37)
RI = float(1.371)
TAU, ZTOP, DROP, BELT, ROUNDING = .4, -1.30, 1/32, 1/16, .003
T, EDGE, BUFFER, FLAT = .5, 1/200, .25, 1/32
MID = 1.5
END = EDGE + BUFFER + 2 + MID + FLAT
MARKS = ((.11,.02,.020), (-.15,.06,.024), (.04,-.19,.028))
SIX = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
ID = "R938-half-radius-disk-and-new-wider-wall-with-three-halves-middle-v1"
N = 45


def smooth(x):
    return x**3 * (10 + x*(-15 + 6*x))


def primitive(x):
    return x**4 * (2.5 + x*(-3 + x))


def second_primitive(x):
    return x**5 * (.5 + x*(-.5 + x/7))


def radial_root(s):
    obj = T + T**3/3 + s
    r = T + s/(1+T*T)
    for _ in range(5):
        r = r - (r+r**3/3-obj)/(1+r*r)
    return r


def material(s):
    s = np.asarray(s, dtype=float)
    ra = radial_root(EDGE)
    da = ra*(1+ra*ra)
    ua = (1+3*ra*ra)/(1+ra*ra)
    aa = 4*ra/(1+ra*ra)**3
    u = ua + .5*BUFFER*aa
    d0 = da + BUFFER*ua + 5/14*BUFFER**2*aa
    w = ((RB-FLAT)-d0-(u+1)/2)/(1+MID)
    r = radial_root(np.clip(s,0,EDGE))
    d = r*(1+r*r)
    U = (1+3*r*r)/(1+r*r)
    A = 4*r/(1+r*r)**3
    v = np.clip((s-EDGE)/BUFFER,0,1)
    def replace(mask, values):
        nonlocal d,U,A
        d,U,A = [np.where(mask,x,y) for x,y in zip(values,(d,U,A),strict=True)]
    replace(s>=EDGE, (da+BUFFER*v*ua+aa*BUFFER**2*(v*v/2-second_primitive(v)),
                     ua+aa*BUFFER*(v-primitive(v)), aa*(1-smooth(v))))
    t = s-EDGE-BUFFER
    v = np.clip(t,0,1)
    replace(t>=0,(d0+u*v+(w-u)*primitive(v), u+(w-u)*smooth(v),
                  (w-u)*30*v*v*(1-v)**2))
    dleft = d0+(u+w)/2
    replace(t>=1,(dleft+(t-1)*w, w, 0.))
    v = np.clip(t-1-MID,0,1)
    replace(t>=1+MID,(dleft+MID*w+w*v+(1-w)*primitive(v),w+(1-w)*smooth(v),
                  (1-w)*30*v*v*(1-v)**2))
    replace(t>=2+MID,(RB+s-END,1.,0.))
    return d,U,A


def side(theta):
    theta=np.asarray(theta,float)
    sn=np.sin(np.minimum(theta,np.pi-theta))
    cs=np.cos(theta)
    w0=np.sqrt(1-BELT**2)
    b=35*DROP/(32*BELT)
    v=np.clip((BELT-cs)/(2*BELT),0.,1.)
    d=np.maximum(0.,BELT**2-cs**2)/(sn+w0)
    a=2*w0
    add=b/BELT**6*d**4*(a**3/4+d*(3*a*a/5+d*(a/2+d/7)))
    lower=DROP*v**4*(1+(1-v)*(4+(1-v)*(10+20*(1-v))))
    bs=np.sqrt(2.)*beta(.75,.75)
    half=bs*betainc(.75,.75,np.sin(np.minimum(theta,np.pi-theta)/2)**2)
    integ=np.where(theta<=np.pi/2,half,bs-half)
    radius=RI+TAU*sn+2*ROUNDING*np.sqrt(sn)+add
    z=ZTOP-TAU*(1-cs)-ROUNDING*integ-lower
    w=np.sqrt(sn)
    k=w/((TAU+b*np.maximum(0.,1-(cs/BELT)**2)**3)*w+ROUNDING)
    return radius,z,sn,cs,k


def hard(r,p):
    sin,cos=p.sincos()
    s3,c3=(3*p).sincos()
    return (r*cos-r**3*c3/3,r*sin+r**3*s3/3,r*r*(2*p).sincos()[1])


def clipped(j):
    return j.where(j.value>0,0.).where(j.value<1,1.)


def continued(x, width, collar):
    t=clipped((x-collar)/width)
    middle=collar+width*(t-primitive(t))
    return x.where(x.value<=collar,middle.where(x.value<collar+width,collar+width/2))


def base(s,p):
    left=continued(s,.12,EDGE)
    right=continued(END-s,.12,FLAT)
    r=radial_root(left)
    x,y,h=hard(r,p)
    sn,cs=p.sincos()
    raw=clipped((s-EDGE)/(END-EDGE-FLAT))
    v=smooth(raw)
    re=RB-right
    return ((1-v)*x+v*re*cs, (1-v)*y+v*re*sn, (1-v)*h+v*ZTOP)


def fields(sval,phi):
    s=variable(np.asarray(sval,float)[:,None],(1,0,0))
    t=variable(np.asarray(phi,float)[None,:],(0,1,0))
    xyz=base(s,t)
    dims=np.broadcast_shapes(s.value.shape,t.value.shape)
    def six(a):
        return np.stack([np.broadcast_to(a.at(i,j),dims) for i,j in SIX],axis=-1)
    u=clipped((s-EDGE)/(END-EDGE-FLAT))
    taper=64*u**3*(1-u)**3
    si,co=t.sincos()
    si2,co2=(2*t).sincos()
    waves=(Jet(1.),co,si,co2,si2)
    x=2*u-1
    basis=np.stack([six(taper*r*m) for r in (Jet(1.),x,(3*x*x-1)/2) for m in waves],axis=-1)
    return np.stack([six(a) for a in xyz],axis=-1),basis


def sample_marks(x,y):
    z=np.zeros_like(x)
    gx=z.copy(); gy=z.copy()
    for a,b,r in MARKS:
        dx=x-a; dy=y-b; h=np.maximum(0.,1-(dx*dx+dy*dy)/r**2)
        z+=.000025*h**2.5
        c=-5*.000025*h**1.5/r**2
        gx+=c*dx; gy+=c*dy
    n=np.column_stack((-gx,-gy,-np.ones_like(x)))
    return z,n/np.linalg.norm(n,axis=1,keepdims=True)
