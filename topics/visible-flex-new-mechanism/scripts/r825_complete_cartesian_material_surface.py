"""One C² finite physical surface on the entire active material band of R819/823/825.

All coordinates are world positions at fixed original material (r,phi). The
primitive interpolates only velocity INCREMENTS. Its central donor and both
installed native collars are evaluated separately on every requested grid.
"""
import numpy as np
from scipy.interpolate import BSpline,CubicHermiteSpline,PPoly
from r819_true_induced_metric_and_world_curl import gram_jets,coefficients,increments
from r823_same_position_positive_radial_primitive import RadialMap,grade
from r823_world_displacement_moments import PeriodicBias,propose_circle

ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def trig(phi,k):
    p=np.asarray(phi)
    return np.stack([np.stack([np.ones_like(p) if order==0 else np.zeros_like(p)]+
               [j**order*f(j*p+order*np.pi/2) for j in range(1,k+1) for f in (np.cos,np.sin)],axis=-1)
               for order in range(3)])


def smooth(r,a,b,descending=False):
    return np.asarray(grade(np.asarray(r),a,b,descending))


def masked(six,weight):
    w,v,a=(np.asarray(x)[:,None,None] for x in weight)
    f,x,y,xx,xy,yy=six
    return np.stack((w*f,w*x+v*f,w*y,w*xx+2*v*x+a*f,w*xy+v*y,w*yy))


class Space:
    """Quintic basis with full sine/cosine/Cartesian columns over every active interval.

    Dropping three columns at each end fixes precisely the endpoint C² traces.
    A newly exposed positive cap strip has its own complete six-trace-clamped
    basis; all previous shape, bias, cap amplitude and center coordinates survive.
    """
    def __init__(self,segments,k,bias_degree):
        self.segments=[(float(a),float(b),int(n)) for a,b,n in segments]
        self.k=int(k);self.kb=int(bias_degree);self.nb=2*self.kb+1
        self.parts=[];self.slices=[];i=4+8+3*self.nb
        for a,b,n in self.segments:
            if not a<b or n<3:raise ValueError('A positive full shape interval with at least three spans is required.')
            t=np.r_[[a]*5,np.linspace(a,b,n+1),[b]*5]
            size=len(t)-6
            sp=BSpline(t,np.eye(size),5);shape=(size-6,2*self.k+1,3)
            self.parts.append(sp);self.slices.append((slice(i,i+np.prod(shape)),shape))
            i+=int(np.prod(shape))
        self.size=i

    def unpack(self,x):
        x=np.asarray(x,float)
        if x.shape!=(self.size,):raise ValueError('Incomplete physical, angular bias, cap or center vector.')
        return x[0],x[1:4],x[4:12].reshape(2,2,2),x[12:12+3*self.nb].reshape(self.nb,3),[
             x[sl].reshape(shape) for sl,shape in self.slices]

    def physical_shape(self,r,phi,body):
        out=np.zeros((6,len(r),len(phi),3));A=trig(phi,self.k)
        for (a,b,n),sp,co in zip(self.segments,self.parts,body,strict=True):
            ids=np.flatnonzero((a<r)&(r<b))
            if not len(ids):continue
            radial=[sp(r[ids],nu=i)[:,3:-3] for i in range(3)]
            for ii,(i,j) in enumerate(ORDERS):
                out[ii,ids]+=np.einsum('ri,uj,ijc->ruc',radial[i],A[j],co,optimize=True)
        return out

    def transfer(self,old,x):
        if self.k<old.k or self.kb<old.kb:raise ValueError('Refinement lost genuine old angular columns.')
        ans=np.zeros(self.size);g,c,a,b,w=old.unpack(x);g1,c1,a1,b1,w1=self.unpack(ans);ans[0]=g;c1[:]=c;a1[:]=a
        b1[:]=PeriodicBias(b).at(np.arange(self.nb)*2*np.pi/self.nb)[0]
        for spec,sp,data in zip(old.segments,old.parts,w,strict=True):
            ids=[i for i,seg in enumerate(self.segments) if seg[:2]==spec[:2]]
            if len(ids)!=1:raise ValueError('Old ordinary body or its whole exposed cap strip disappeared.')
            i=ids[0];nb=sp.c.shape[0];full=np.zeros((nb,*data.shape[1:]));full[3:-3]=data
            new=self.parts[i];curve=BSpline(sp.t,full,5)
            for t in np.unique(new.t[6:-6]):
                if not np.any(np.isclose(t,curve.t,rtol=0.,atol=1e-15)):curve=curve.insert_knot(t)
            if len(new.t)!=len(curve.t) or np.max(abs(new.t-curve.t))>1e-15:
                raise ValueError('Actual radial knot insertion failed.')
            w1[i][:,:data.shape[1]]=curve.c[3:-3]
        return ans


def target_metric(r,E,Ep,nphi):
    z=np.zeros((3,len(r),nphi,3));z[0,...,0]=E[:,None];z[0,...,2]=r[:,None]**2
    z[1,...,0]=Ep[:,None];z[1,...,2]=2*r[:,None]
    return z


def turn_to_bias(X,Y,Xr,Xp,Yr,bias,biasp,chi):
    """Proper shortest rotation and its true two material derivatives (no angular finite differences)."""
    mask,dm=chi
    def dot(x,y):return np.sum(x*y,axis=-1,keepdims=True)
    length=np.linalg.norm(X,axis=-1,keepdims=True)
    if np.any(length<=0):raise FloatingPointError('Vanishing original meridional velocity.')
    t=X/length;v=t+mask*bias;den=np.linalg.norm(v,axis=-1,keepdims=True)
    if np.any(den<=0):raise FloatingPointError('Vanishing biased meridional tangent.')
    u=v/den;cross=np.cross(t,u);s=1+dot(t,u)
    if np.any(s<=0):raise FloatingPointError('Opposite actual unit meridian tangents.')
    def rotate_increment(Z):
        c=np.cross(cross,Z)
        return c+np.cross(cross,c)/s
    def jets(dX,dY,db):
        speed=dot(t,dX);dt=(dX-t*speed)/length
        dv=dt+db;du=(dv-u*dot(u,dv))/den
        dc=np.cross(dt,u)+np.cross(t,du);ds=dot(dt,u)+dot(t,du)
        c=np.cross(cross,Y);cp=np.cross(dc,Y)+np.cross(cross,dY)
        inc=cp+(np.cross(dc,c)+np.cross(cross,cp))/s-np.cross(cross,c)*ds/s**2
        return speed*(u-t)+length*(du-dt),inc
    dr,dy=jets(Xr,Yr,dm*bias)
    dp,_=jets(Xp,np.zeros_like(Y),mask*biasp)
    return length*(u-t),dr,dp,dy


def coframe(six,design):
    old=coefficients(gram_jets(six));new=coefficients(design)
    I=np.broadcast_to(np.eye(3),(*six[0].shape[:-1],3,3));O=np.zeros_like(I)
    d=increments(six,old,new,(I,O,O))
    return (d['X'],d['Y'],six[3]+d['delta_X_r'],six[4]+d['delta_X_phi'],six[4]+d['delta_Y_r'])


class PhysicalSurface:
    """base.at(r,phi,center,weights,level) returns the original installed predictor, design Gram jets, E and E'."""
    def __init__(self,base,space,r,n,x,level):
        if n%2!=1 or n<2*max(space.k,space.kb)+1:raise ValueError('Resolution loses real Fourier columns.')
        self.base,self.space,self.x,self.level=base,space,np.asarray(x).copy(),float(level)
        self.gamma,self.center_delta,self.weights,bias,self.body=space.unpack(x)
        self.bias=PeriodicBias(bias);self.map=RadialMap(r);self.r=self.map.r;self.freq=np.fft.fftfreq(n,1/n)
        self.phi=np.arange(n)*2*np.pi/n
        if self.bias.upper()>=.96:raise FloatingPointError('Whole-angle bias chart bound exceeds 0.96.')
        seed,design,_,_=self.predictor(self.r,self.phi)
        X,Y,Xr,Xp,Yr=coframe(seed,design)
        a,b=self.r[[0,-1]]
        # C² nonnegative bump; both the core adjustment and its first radial jet vanish at either positive cap.
        h=(self.r-a)/(b-a);w=16*h**2*(1-h)**2;wr=32*h*(1-h)*(1-2*h)/(b-a)
        m=w[:,None,None];mr=wr[:,None,None];bval,bp,_=self.bias.at(self.phi)
        dx,dr,dp,dy=(tuple(np.zeros_like(X) for _ in range(4)) if not np.any(bias) else turn_to_bias(X,Y,Xr,Xp,Yr,bval[None],bp[None],(m,mr)))
        self.curl=Yr-Xp+dy-dp
        self.raw_velocity=X;self.mask=w
        self.d0=m*(X-seed[1]);self.d0r=mr*(X-seed[1])+m*(Xr-seed[3])
        self.d=self.d0+dx;self.dr=self.d0r+dr
        # dx,dr are analytically zero at the endpoints when mask,mask_r vanish.
        # Use the chart identity there to define the same edge jets literally.
        self.d[[0,-1]]=0.;self.dr[[0,-1]]=0.
        self.d0[[0,-1]]=0.;self.d0r[[0,-1]]=0.
        self.freq_nodes=self.phi
        coeff=lambda z:np.fft.fft(z,axis=1)/n
        nu=self.map.nu[:,None,None]
        self.vel=CubicHermiteSpline(np.arange(len(r)),nu*coeff(self.d),nu**2*coeff(self.dr),axis=0,extrapolate=False)
        self.prim=self.vel.antiderivative();self.lo=self.prim(0);self.hi=self.prim(len(r)-1)
        self.jump=self.hi-self.lo
        self.original_jump=np.einsum('r,rpc->pc',self.map.weights,self.d0)
        self.positive_jump=np.einsum('r,rpc->pc',self.map.weights,self.d)

    def archive(self):
        return dict(r=self.r,phi=self.phi,x=self.x,level=np.array(self.level),freq=self.freq,
                    knots=self.vel.x,vel=self.vel.c,primitive=self.prim.c,lo=self.lo,hi=self.hi,jump=self.jump,
                    mask=self.mask,raw_velocity=self.raw_velocity,original_jump=self.original_jump,
                    positive_jump=self.positive_jump,nu=self.map.nu,weights=self.map.weights,
                    edge=self.map.edge,middle=self.map.middle,mspeed=[self.map.min_speed,self.map.max_speed])

    @classmethod
    def recovered(cls,z,base,space,r,n,x,level):
        if (not np.array_equal(z['r'],r) or len(z['phi'])!=n or not np.array_equal(z['x'],x)
                or float(z['level'])!=level):raise ValueError('Different physical state, radial partition, or angular grid.')
        obj=cls.__new__(cls);obj.base=base;obj.space=space;obj.r=z['r'];obj.phi=z['phi'];obj.x=z['x'];obj.level=level
        obj.gamma,obj.center_delta,obj.weights,y,obj.body=space.unpack(obj.x);obj.bias=PeriodicBias(y)
        obj.freq=z['freq'];rm=RadialMap.__new__(RadialMap);rm.r=obj.r
        rm.nu,rm.weights,rm.edge,rm.middle=(z[k] for k in ('nu','weights','edge','middle'))
        rm.min_speed,rm.max_speed=z['mspeed'];obj.map=rm;obj.freq_nodes=obj.phi
        obj.vel=PPoly.construct_fast(z['vel'],z['knots'],extrapolate=False)
        obj.prim=PPoly.construct_fast(z['primitive'],z['knots'],extrapolate=False)
        for k in ('lo','hi','jump','mask','raw_velocity','original_jump','positive_jump'):setattr(obj,k,z[k])
        return obj

    def predictor(self,r,phi):
        six,design,E,Ep=self.base.at(r,phi,self.center_delta,self.weights,self.level)
        return six+self.space.physical_shape(r,phi,self.body),design,E,Ep

    def true_curl(self,r,phi):
        seed,design,_,_=self.predictor(r,phi)
        X,Y,Xr,Xp,Yr=coframe(seed,design)
        if not np.any(self.bias.values):return Yr-Xp
        a,b=self.r[[0,-1]];h=(r-a)/(b-a)
        mask=16*h**2*(1-h)**2;der=32*h*(1-h)*(1-2*h)/(b-a)
        bias,bp,_=self.bias.at(phi)
        _,_,dp,dy=turn_to_bias(X,Y,Xr,Xp,Yr,bias[None],bp[None],
                               (mask[:,None,None],der[:,None,None]))
        return Yr-Xp+dy-dp

    def bias_predictor(self):
        # Solve on every true independent bias control angle with one uniform circle chart.
        # Use this exact helper only when the physical construction and bias lattice coincide.
        if len(self.phi)%self.space.nb:raise ValueError('Mother grid must contain all actual bias control labels.')
        ids=np.arange(self.space.nb)*(len(self.phi)//self.space.nb)
        return propose_circle(np.swapaxes(self.raw_velocity[:,ids],0,1),self.map.weights,
                  np.broadcast_to(self.mask,(len(ids),len(self.r))),self.original_jump[ids],mask_upper=1.)

    def eval(self,c,phi,k):
        mat=(1j*self.freq[:,None])**k*np.exp(1j*self.freq[:,None]*np.asarray(phi)[None])
        return np.einsum('...hc,hp->...pc',c,mat,optimize=True).real

    def read(self,r,phi):
        r=np.asarray(r,float);phi=np.asarray(phi,float)
        seed,design,E,Ep=self.predictor(r,phi);s,v,vs,err=self.map.inverse(r)
        a,b=self.r[[0,-1]];w,wr,wrr=grade(r,a+.2*(b-a),b-.2*(b-a),True)
        w,wr,wrr=(z[:,None,None] for z in (w,wr,wrr))
        j,jp,jpp=[self.eval(self.jump,phi,k) for k in range(3)]
        A=self.prim(s)-self.hi;B=self.vel(s)/v[:,None,None]
        C=self.vel(s,1)/v[:,None,None]**2-self.vel(s)*vs[:,None,None]/v[:,None,None]**3
        inc=np.stack((self.eval(A,phi,0)+w*j,self.eval(B,phi,0)+wr*j,
                      self.eval(A,phi,1)+w*jp,self.eval(C,phi,0)+wrr*j,
                      self.eval(B,phi,1)+wr*jp,self.eval(A,phi,2)+w*jpp))
        inc*=self.gamma
        six=np.where(inc==0.,seed,seed+inc)
        return dict(unscaled=six,design=design,E=E,Ep=Ep,actual_jump=j,inverse_r_difference=err,
                    positive_mass_vs_literal_primitive=self.eval(self.jump,self.phi,0)-self.positive_jump)
