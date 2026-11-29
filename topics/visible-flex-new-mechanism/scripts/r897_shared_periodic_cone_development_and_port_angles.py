"""The canonical polar chart of the moved oblique cone. The directed cover is separate."""
import numpy as np
from r859_material_two_jets_with_variations import lift,variable

A=.788
B=.21
M=.02
R=.105
C=.002/A
T0=.619995
PERIOD=2*np.pi

def mode(theta,coefficients):
    g=lift(0.);gp=lift(0.);rr=lift(0.)
    for j,a,b in coefficients:
        sn,cs=(j*theta).sincos()
        part=a*cs+b*sn;g=g+part;gp=gp+j*(-a*sn+b*cs);rr=rr+(1-j*j)*part
    return g,gp,rr

def cross(p,q):
    return (p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0])

def dot(p,q):return sum((x*y for x,y in zip(p,q,strict=True)),lift(0.))

def frame(theta,pairs):
    si,co=theta.sincos();d=A-B*co
    h=d*d+(B*si)**2;l=(h+M*M).sqrt();sn=(d*d+M*M).sqrt()
    e=((A*co-B)/l,A*si/l,M/l)
    normal=(-M*co/sn,-M*si/sn,d/sn);tan=cross(normal,e)
    omega=A*sn/l**2;kg=M*l**3/(A*sn**3)
    g,gp,radius=mode(theta,pairs);v=(g*co-gp*si,g*si+gp*co,lift(R))
    j=M*M/h;chi=(B*si/d)**2
    defect=A*d/h*(j*(1-chi)+j*j)/((1+j)*(1+j+(1+j*(1+chi)).sqrt()))
    alpha=(e[0]*l/h.sqrt(),e[1]*l/h.sqrt())
    inhom=R*kg*omega+radius*(-si*tan[0]+co*tan[1])
    debt=(R*M*M/(sn*(sn+d))+M*g/sn)*kg*omega
    return l,omega,defect,alpha,debt,inhom,dot(v,e),dot(v,tan)

def primitive_table(controls,panels):
    """Approximate the specified real ODE, and retain one common 0/1/2-jet at every knot."""
    vx,vy,pairs=controls
    nodes=np.linspace(0.,PERIOD,panels+1);h=PERIOD/panels
    gx,gw=np.polynomial.legendre.leggauss(12);z=(1+gx)*.5;weight=gw*.5
    t=nodes[:-1,None]+h*z
    # The defect has no spatial coefficients. Its actual numerical Gamma
    # is identical for every q, including the separate fixed-target donor.
    def defect(theta):
        d=A-B*np.cos(theta);hor=d*d+(B*np.sin(theta))**2
        j=M*M/hor;chi=(B*np.sin(theta)/d)**2
        return A*d/hor*(j*(1-chi)+j*j)/((1+j)*(1+j+np.sqrt(1+j*(1+chi))))
    delta=np.r_[0.,np.cumsum(h*(defect(t)@weight))]
    interior=nodes[:-1,None,None]+h*z[None,:,None]*z[None,None,:]
    ds=delta[:-1,None]+h*z*(defect(interior)@weight)
    _,_,_,alpha,debt,*_=frame(lift(t),pairs)
    direction=(alpha[0].value+1j*alpha[1].value)*np.exp(-1j*ds)
    rr=np.r_[0j,np.cumsum(h*((1j*direction*debt.value)@weight))]
    rx=rr.real;ry=rr.imag;G=PERIOD-delta[-1];q=G/PERIOD
    center=rr[-1]*(.5-.5j/np.tan(delta[-1]/2))
    th=variable(nodes,(1,0,0))
    l,om,_,al,debt,k,x,y=frame(th,pairs)
    E=(al[0].value+1j*al[1].value)*np.exp(-1j*delta)
    w=x.value+1j*y.value+np.conj(E)*(rx+1j*ry-center)
    # V_theta=(g+g'') t_h also has a generator component on this
    # oblique cone. Its real component survives in the rotating frame.
    radial=mode(th,pairs)[2]*B*th.sincos()[0]/l
    wp=radial.value+1j*(k.value-om.value*w)
    wpp=radial.at(1,0)+1j*(k.at(1,0)-om.at(1,0)*w-om.value*wp)
    g=nodes+np.arctan2(B*np.sin(nodes),A-B*np.cos(nodes))-delta-q*nodes
    data=np.stack((np.stack((g,om.value-q,om.at(1,0)),axis=-1),
                   np.stack((w.real,wp.real,wpp.real),axis=-1),
                   np.stack((w.imag,wp.imag,wpp.imag),axis=-1)),axis=-2)
    endpoint_debit=data[-1]-data[0];data=data[:-1].copy()
    return dict(data=data,Gamma=float(G),center=[center.real,center.imag],
                endpoint_debit=endpoint_debit,theta_cells=panels,gauss_order=len(z),total_defect_samples=int(t.size+interior.size),total_vector_samples=int(t.size),
                integrals_and_float_conversion_certified=False)

def asin(z):
    y=z.value;ds=z-y;den=np.sqrt(1-y*y)
    return np.arcsin(y)+ds/den+.5*y*ds*ds/den**3

class Chart:
    def __init__(self,table):
        self.a=table['data'];self.q=table['Gamma']/PERIOD
        self.n=len(self.a);self.h=PERIOD/self.n

    def components(self,theta):
        n=self.n;h=self.h
        i=np.floor(theta.value/h).astype(np.int64);x=theta/h-i
        def basis(z):
            return (1-z**3*(10+z*(-15+6*z)),z*(1-z)**3*(1+3*z),.5*z*z*(1-z)**3)
        l=basis(x);r=basis(1-x);left=self.a[i%n];right=self.a[(i+1)%n]
        out=[]
        for j in range(3):
            v=lift(0.)
            for d in range(3):
                v=v+(l[d]*left[...,j,d]+(-1)**d*r[d]*right[...,j,d])*h**d
            out.append(v)
        return theta*self.q+out[0],out[1],out[2]

    def section(self,s,theta):
        gamma,a,b=self.components(theta);sn,cs=theta.sincos()
        l=((A-B*cs)**2+(B*sn)**2+M*M).sqrt()
        z=(s*s-b*b).sqrt();lam=z-a
        t=T0+M*(lam/l-C)
        ts=M*s/(l*z);tss=-M*b*b/(l*z**3)
        phi=(gamma+asin(b/s))/self.q
        return t,ts,tss,phi

    def value_angle(self,s,theta):
        # The angular root uses the same shared finite Hermite representation
        # as its material jets. Vectorized NumPy avoids 54 repeated Jet trees.
        h=self.h;i=np.floor(theta/h).astype(np.int64);x=theta/h-i;y=1-x
        p0=1-x**3*(10+x*(-15+6*x));p1=x*y**3*(1+3*x);p2=.5*x*x*y**3
        r0=1-y**3*(10+y*(-15+6*y));r1=y*x**3*(1+3*y);r2=.5*y*y*x**3
        l=self.a[i%self.n];r=self.a[(i+1)%self.n]
        def val(j):
            return (p0*l[...,j,0]+r0*r[...,j,0]+h*(p1*l[...,j,1]-r1*r[...,j,1])
                    +h*h*(p2*l[...,j,2]+r2*r[...,j,2]))
        return theta+(val(0)+np.arcsin(val(2)/s))/self.q
