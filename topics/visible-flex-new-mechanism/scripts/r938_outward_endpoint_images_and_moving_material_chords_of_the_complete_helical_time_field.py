"""Outward endpoint position values on the full cylindrical and cap material of the helical sphere."""
from fractions import Fraction
from math import comb
from types import FunctionType, SimpleNamespace
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import (
    Box,asbox,sm,primitive_smooth,negative_exponential,sincos,down,up,polynomial)
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import (
    R,L,TURN,RAMP,EDGE,SIGMA,N0,SCALE,primitive_data,rule,chart)
from r938_two_whole_unit_sphere_rotations_and_their_real_closed_polynomial_primitive import integral_spectrum
from r938_all_cartesian_controls_and_the_helical_axial_shear import spatial_columns as normalized_gaussians


def span(a,b):
    return Box(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))

def choose(mask,a,b):
    a,b=asbox(a),asbox(b)
    return Box(np.where(mask,a.lo,b.lo),np.where(mask,a.hi,b.hi))

def zero(x):return Box(np.zeros_like(x.lo))

def norm(X):
    sq=sum(z.sq() for z in X)
    return Box(np.maximum(0.,down(np.sqrt(np.maximum(0.,sq.lo)))),up(np.sqrt(np.maximum(0.,sq.hi))))

def fourier(a):
    # Binary pi is the author's frozen constant in the angle formulas. Here
    # reduction of actual sin/cos uses quadruple angles and requires no pi.
    c,s=sincos(a/32.)
    for _ in range(5):
        c,s=(c.sq()-s.sq()).clip(-1.,1.),(2*c*s).clip(-1.,1.)
    return c,s

def cmul(a,b):return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]

def plus(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def kmul(a,b):return [a*y for y in b]

def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def mat(v,C):return [dot(v,C[:,k]) for k in range(3)]

def hinge(x):
    def point(v):
        z=(v/SIGMA).clip(0.,1.)
        core=(SIGMA**2)*z.sq().sq()*z*(1.-z+2.*z.sq()/7.)
        tail=v.sq()-SIGMA*v+2.*Box(SIGMA).sq()/7.
        return choose(v.lo<=0.,0.,choose(v.lo<SIGMA,core,tail))
    return Box(np.maximum(0.,point(Box(x.lo)).lo),point(Box(x.hi)).hi)

def cylindrical(u,p):
    f=Box(R).sq()-hinge(u.abs()-L/2.)
    r=Box(np.maximum(0.,down(np.sqrt(np.maximum(0.,f.lo)))),up(np.sqrt(np.maximum(0.,f.hi))))
    c,s=fourier(p)
    return [u,r*c,r*s]

def material_label(label):
    a,sg,x,y=label
    r=[None]*3;r[a]=Box(sg)*SCALE[a]
    other=[j for j in range(3) if j!=a]
    for j,v in zip(other,(x,y),strict=True):r[j]=Box(v)*SCALE[j]
    def level(t):
        u,y,h=kmul(t,r)
        return y.sq()+h.sq()+hinge(u.abs()-L/2.)-Box(R).sq()
    bounds=[]
    for upper in (False,True):
        lo,hi=0.,2.
        for _ in range(59):
            m=(lo+hi)/2;v=level(m)
            if (v.lo<=0. if upper else v.hi<0.):lo=m
            else:hi=m
        bounds.append(hi if upper else lo)
    return kmul(Box(*bounds),r)

def angle(u):
    def point(x):
        a=primitive_smooth((x+EDGE)/RAMP)
        b=primitive_smooth((x-EDGE+RAMP)/RAMP)
        return choose(x.lo<=-EDGE,0.,choose(x.lo>=EDGE,np.pi,RAMP*(a-b)/TURN))
    # Include either one-sided value if a branch interface is in the box.
    a,b=point(Box(u.lo)),point(Box(u.hi))
    v=span(a,b)
    for boundary in (-EDGE,EDGE):
        m=(u.lo<=boundary)&(u.hi>=boundary)
        x=Box(boundary)
        inner=RAMP*(primitive_smooth((x+EDGE)/RAMP)-primitive_smooth((x-EDGE+RAMP)/RAMP))/TURN
        v=choose(m,span(v,inner),v)
    return v

def speed(x,n):
    t=6.*angle(x)/np.pi
    z=zero(t)
    lo=[Box(np.full_like(z.lo,np.inf),np.full_like(z.lo,-np.inf)) for _ in range(2)]
    data=primitive_data(float(n))[0]
    for j,(p,_) in enumerate(data):
        mask=((t.hi>=j) | (j==0)) & ((t.lo<=j+1) | (j==5))
        if not np.any(mask):continue
        v=t-j
        a=-np.inf if j==0 else 0.
        b=np.inf if j==5 else 1.
        v=v.clip(a,b)
        for k,c in enumerate((p.coef.real,p.coef.imag)):
            h=polynomial(v,c)
            lo[k]=choose(mask,span(lo[k],h),lo[k])
    return lo

class Spine:
    def __init__(self,n):
        self.n=n
        self.knots=primitive_data(float(n))[1]
        self.x,self.w=rule()
        self.total=[[Box(0.),Box(0.)]]
        for l,r in zip(self.knots,self.knots[1:]):
            self.total.append(plus(self.total[-1],self.integral(l,Box(r)-l)))

    def integral(self,left,step):
        # Positive GL80, with every binary abscissa/weight treated as declared data.
        u=left+step[...,None]*(Box(self.x)+1.)/2.
        v=speed(u,self.n)
        from r938_outward_binary_intervals_for_the_actual_registered_strip import total
        return [step*total(x*self.w,axis=-1)/2. for x in v]

    def values(self,u):
        if u.lo.ndim:
            keys=np.column_stack((np.ravel(u.lo),np.ravel(u.hi)))
            unique,ids=np.unique(keys,axis=0,return_inverse=True)
            m=[self.values(Box(*pair)) for pair in unique]
            return [Box(np.array([float(f[j].lo) for f in m])[ids].reshape(u.lo.shape),
                        np.array([float(f[j].hi) for f in m])[ids].reshape(u.lo.shape)) for j in range(2)]
        key=(float(u.lo),float(u.hi))
        if not hasattr(self,'cache'):self.cache={}
        if key in self.cache:return self.cache[key]
        low,high=self.knots[0],self.knots[-1]
        result=[Box(np.full_like(u.lo,np.inf),np.full_like(u.lo,-np.inf)) for _ in range(2)]
        def add(mask,value):
            for j in range(2):result[j]=choose(mask,span(result[j],value[j]),result[j])
        add(u.lo<=low,[u.clip(-np.inf,low)-low,zero(u)])
        for j,(left,right) in enumerate(zip(self.knots,self.knots[1:])):
            mask=(u.hi>=left)&(u.lo<=right)
            if np.any(mask):
                step=u.clip(left,right)-left
                value=plus(self.total[j],self.integral(left,step))
                add(mask,value)
        tail=u.clip(high,np.inf)-high
        add(u.hi>=high,plus(self.total[-1],kmul(tail,speed(Box(high),self.n))))
        self.cache[key]=result
        return result

def axes(n,theta):
    w=float(np.hypot(1.,n));axis=np.array([n,1.,0.])/w
    c,s=fourier(w*theta)
    frames=[]
    for e in np.eye(3):
        par=axis[np.argmax(e)]*axis
        frames.append(plus(list(par),plus(kmul(c,e-par),kmul(s,np.cross(axis,e)))))
    return axis,frames

def helical(M,n,seed,spine):
    u,y,h=M
    a=angle(u)
    axis,F=axes(n,a)
    k,wind=seed
    phi=(N0-n)*(k*a+Box(np.pi)*(Box(2*wind)/N0-k)*sm((u+L/2.)/L))
    co,si=fourier(phi)
    xy=cmul((y,h),(co,si))
    center=spine.values(u);v=np.eye(3)[0];par=axis[0]*axis
    X=plus(kmul(u+L/2.,par),plus(kmul(center[0],v-par),kmul(center[1],np.cross(axis,v))))
    circle=plus(kmul(xy[0],F[1]),kmul(xy[1],F[2]))
    return plus(X,circle),F,circle,(co,si)

def splines(u):
    knots=[-.39]*4+[-.153,.153]+[.39]*4
    env=sm((u+.389)/.051)*sm((.389-u)/.051)
    v=u.clip(-.389,.389)
    rows=[Box(((v.lo>=l)&(v.hi<r)).astype(float),((v.hi>=l)&(v.lo<r)&(l<r)).astype(float))
          for l,r in zip(knots,knots[1:])]
    for degree in (1,2,3):
        out=[]
        for i in range(len(rows)-1):
            x=zero(u)
            if knots[i+degree]>knots[i]:x=x+(v-knots[i])*rows[i]/(Box(knots[i+degree])-knots[i])
            if knots[i+degree+1]>knots[i+1]:x=x+(knots[i+degree+1]-v)*rows[i+1]/(Box(knots[i+degree+1])-knots[i+1])
            out.append(x.clip(0.,1.))
        rows=out
    return [env*p for p in rows]

def columns(M,modes):
    u,y,h=M
    z=(y/R,h/R);z2=cmul(z,z);z3=cmul(z2,z)
    out=[a for m in modes for a in (m,m*z[0],m*z[1])]
    out.extend(m*v for m in modes for v in (*z2,*z3))
    for side in (-1,1):
        cap=sm((side*u-.29)/.091)
        out.extend((cap,cap*(u-side*L/2.)/R,cap*y/R,cap*h/R))
    return out

def local(M,frames,radius):
    out=[]
    for c,e,f in frames:
        d=[a-b for a,b in zip(M,c,strict=True)]
        gap=(1.-sum(x.sq() for x in d)/Box(radius).sq()).clip(0.,1.)
        w=gap.sq().sq();v=dot(d,e)/radius;z=dot(d,f)/radius
        out.extend((w,w*v,w*z,w*v.sq()/2.,w*v*z,w*z.sq()/2.))
    return out

def cartesian(M,frames,radius):
    return [Box(1.)+zero(M[0]),M[0]/.5,M[1]/R,M[2]/R]+local(M,frames,radius)

def gaussians(witness):
    # Capture the original binary pivot positions and its actual small solve, using
    # the original primal code. The copied globals keep NumPy and SciPy untouched.
    old=normalized_gaussians.__globals__;receipt={}
    class LA:
        def __getattr__(self,name):return getattr(np.linalg,name)
        def solve(self,a,b):receipt['X']=np.linalg.solve(a,b);return receipt['X']
    class NP:
        linalg=LA()
        def __getattr__(self,name):return getattr(np,name)
    def qr(*args,**kw):
        q,r,ip=old['qr'](*args,**kw);receipt['pivot']=ip[:2];return q,r,ip
    func=FunctionType(normalized_gaussians.__code__,{**old,'qr':qr,'np':NP()})
    func(witness,[0,1]);p=receipt['pivot']
    sites=[]
    for a in (-.46,-.38,-EDGE+RAMP/2,-.17,0.,.17,EDGE-RAMP/2,.38,.46):
        for z in np.arange(8)*np.pi/4:sites.append((a,R*np.cos(z),R*np.sin(z),.09,.095))
    for a in (-EDGE+RAMP/2,EDGE-RAMP/2):
        for z in np.arange(6)*np.pi/3:sites.append((a,R*np.cos(z),R*np.sin(z),.038,.065))
    return sites,p,np.setdiff1d(np.arange(len(sites)),p),receipt['X']

def partition(M,sites):
    values=[]
    for x,y,z,ru,rp in sites:
        e=((M[0]-x)/ru).sq()+((M[1]-y)/rp).sq()+((M[2]-z)/rp).sq()
        values.append(negative_exponential(e/2.))
    return values

def deformation(M,F,circle,phase,modes,angles,spectrum):
    # Nonlinear angular terms vanish on the entire two cap regions.
    co,si=phase;u,y,h=M;arg=cmul((y/R,h/R),(co,si))
    powers=[arg]
    for _ in range(10):powers.append(cmul(powers[-1],arg))
    a,b,c=(dot(modes,angles[i:i+6]) for i in (0,6,12))
    ca,sa=fourier(a);cb,sb=fourier(b);cc,sc=fourier(c)
    factors=([Box(1.),sa,1.-ca],[Box(1.),sb,1.-cb])
    delta=[zero(u) for _ in range(3)]
    for i,j,spec in spectrum:
        fs=[]
        for column in spec.T:
            re=sum(powers[k][0]*v.real-powers[k][1]*v.imag for k,v in enumerate(column))
            fs.append(2*R*re)
        Q=[dot(fs,v) for v in zip(F[1],F[2],F[0],strict=True)]
        delta=plus(delta,kmul(factors[0][i]*factors[1][j],Q))
    V=plus(circle,delta);T=F[0]
    def cross(v,w):return [v[(j+1)%3]*w[(j+2)%3]-v[(j+2)%3]*w[(j+1)%3] for j in range(3)]
    A=cross(T,V)
    out=plus(delta,plus(kmul(sc,A),kmul(1.-cc,cross(T,A))))
    return [choose((u.hi<=-.389)|(u.lo>=.389),zero(u),v) for v in out]

class EndValues:
    def __init__(self,mesh,donor,original,node_coeff,old_frames,new_frames,new_radius):
        self.seed=tuple(donor['phase_seed']);self.spec=integral_spectrum(*tuple(donor['angle_phases']))
        self.pose=donor['registered_pose'];self.frames=old_frames;self.new_frames=new_frames
        self.rad=donor['jet_support_radius'];self.new_radius=new_radius
        self.spines=[Spine(n) for n in (N0,0.)]
        self.z=original;self.q=node_coeff
        self.gauss=gaussians(mesh.material[np.asarray(mesh.ids[2:],int)])
        self.labels=tuple(mesh.labels[i] for i in mesh.ids)

    def positions(self,M,addition):
        g0,_,_,_=helical(M,N0,(0.,0.),self.spines[0])
        g1,F,circle,phase=helical(M,0.,self.seed,self.spines[1])
        modes=splines(M[0]);simple=columns(M,modes)
        sites,p,rest,X=self.gauss;raw=partition(M,sites)
        positive=sum(raw)
        if np.any(positive.lo<=0.):raise ArithmeticError('normalized Gaussian denominator includes zero')
        z=self.z;q=self.q
        n=len(rest)+len(simple);tail=local(M,self.frames,self.rad)
        if z.shape!=(n+6,3) or q.shape!=(n+len(tail)+7+6,3) or np.any(q[-6:]):
            raise ValueError('unrecognized retained spatial field')
        def value(a):
            C=np.zeros((len(sites),3));C[rest]=a[:len(rest)]
            # Form the product outward. A new floating matrix multiply here
            # would create an extra, unaccounted change of the parent field.
            terms=[]
            for j in range(3):
                sub=dot([raw[i] for i in rest],C[rest,j])
                for i,ip in enumerate(p):
                    sub=sub-raw[ip]*dot([Box(v) for v in X[i]],C[rest,j])
                terms.append(sub/positive+dot(simple,a[len(rest):n,j]))
            return terms
        gx=plus(g1,value(z))
        if np.any(z[-6:]):gx=plus(gx,deformation(M,F,circle,phase,modes,z[-6:].ravel(),self.spec))
        E=plus(mat(gx,np.asarray(self.pose['rotation'])),list(self.pose['translation']))
        delta=[x-y for x,y in zip(E,g0,strict=True)]
        k=n+len(tail)
        final=plus(E,plus(value(q),[dot(tail,q[n:k,j]) for j in range(3)]))
        final=plus(final,plus(list(q[k]),plus(mat(g0,q[k+1:k+4]),mat(delta,q[k+4:k+7]))))
        B=cartesian(M,self.new_frames,self.new_radius)
        return g0,plus(final,[dot(B,addition[:,j]) for j in range(3)])

def packed(items):
    return Box(np.stack([x.lo for x in items],axis=-1),np.stack([x.hi for x in items],axis=-1))

def unit_directions(n):
    from itertools import product
    d=[]
    for axis in range(3):
        for i,j in product(range(n),repeat=2):
            v=np.ones(3);v[[k for k in range(3) if k!=axis]]=[(2*i+1)/n-1.,(2*j+1)/n-1.]
            d.append(v)
    d=np.array(d)
    # The normalization map has derivative at most 1 on each dominant face.
    # Squared unit chord to a cell center <=2/n^2; hence cosine >=1-1/n^2.
    if n&(n-1):raise ValueError('direction coordinates must be dyadic')
    return d,down(np.sqrt(np.sum(d*d,axis=1))),Fraction(n*n-1,n*n)

def width_bound(P):
    d,low,cos=unit_directions(16)
    high=[-np.inf]*len(d);minus=[-np.inf]*len(d)
    for k in range(0,len(P.lo),384):
        X=P[k:k+384]
        for sign,out in ((1.,high),(-1.,minus)):
            v=sign*d;lo=np.minimum(v,0.);hi=np.maximum(v,0.)
            projected=X.lo@lo.T+X.hi@hi.T
            # Each scalar support is a sum of six products. All directions
            # have exactly representable entries, and evaluation uses binary64.
            absolute=np.maximum(abs(X.lo),abs(X.hi)).sum(axis=1)
            pad=up(32.*np.finfo(float).eps*absolute+1.e-280)
            out[:]=np.maximum(out,np.max(up(projected+pad[:,None]),axis=0))
    w=(Box(high)+Box(minus))/Box(low)
    j=int(np.argmax(w.hi))
    return Fraction(float(w.hi[j]))/cos,dict(direction_index=j,cosine=str(cos),n=len(d))

class Cover:
    def __init__(self,model,levels):
        self.model=model
        self.grids=[]
        zeros=np.zeros((4+6*len(model.new_frames),3))
        for nu,nphi in levels:
            # Dyadic rectangle bounds cover the entire capsule including both tips;
            # [-4,4] covers a full turn independently of floating pi.
            axial_limit=up(up(L/2.+R)+SIGMA)
            u=np.linspace(-axial_limit,axial_limit,nu+1)
            p=np.linspace(-4.,4.,nphi+1)
            U,P=np.meshgrid(np.arange(nu),np.arange(nphi),indexing='ij')
            i,j=U.ravel(),P.ravel()
            initial=[];terminal=[];shape=[]
            for a in range(0,len(i),256):
                ii=i[a:a+256];jj=j[a:a+256]
                M=cylindrical(Box(u[ii],u[ii+1]),Box(p[jj],p[jj+1]))
                f,g=model.positions(M,zeros)
                initial.append(packed(f));terminal.append(packed(g));shape.append(packed(cartesian(M,model.new_frames,model.new_radius)))
            def cat(v):return Box(np.concatenate([p.lo for p in v]),np.concatenate([p.hi for p in v]))
            upper,meta=width_bound(cat(initial))
            self.grids.append((cat(terminal),cat(shape),upper,meta))
        self.label_cache={}

    def point(self,label):
        label=tuple(label)
        if label not in self.label_cache:
            M=material_label(label)
            zeros=np.zeros((4+6*len(self.model.new_frames),3))
            f,g=self.model.positions(M,zeros)
            self.label_cache[label]=f,g,cartesian(M,self.model.new_frames,self.model.new_radius)
        return self.label_cache[label]

    def endpoint(self,additional,labels):
        from r938_outward_binary_intervals_for_the_actual_registered_strip import linear
        candidates=[]
        for shell,B,upper,meta in self.grids:
            upper1,dir1=width_bound(shell+linear(B,additional))
            candidates.append((upper,upper1,meta,dir1))
        d0=min(r[0] for r in candidates);d1=min(r[1] for r in candidates)
        L0=L1=matlower=Fraction(0)
        witness=None
        L=sorted(set(tuple(v) for v in labels)|set(self.model.labels))
        position={}
        for k in L:
            f,g,b=self.point(k)
            t=[z+dot(b,additional[:,i]) for i,z in enumerate(g)]
            position[k]=(f,t)
        def chord(a,b):return norm([x-y for x,y in zip(a,b,strict=True)])
        for i,p in enumerate(L):
            for j in range(i):
                a,b=position[p];c,d=position[L[j]]
                v,w=chord(a,c),chord(b,d)
                L0=max(L0,Fraction(float(v.lo)));L1=max(L1,Fraction(float(w.lo)))
                difference=max(Fraction(float(v.lo))-Fraction(float(w.hi)),Fraction(float(w.lo))-Fraction(float(v.hi)))/2
                if difference>matlower:matlower=difference;witness=(p,L[j])
        image=max(Fraction(0),(L0-d1)/2,(L1-d0)/2)
        return dict(initial_diameter_upper=str(d0),initial_diameter_lower=str(L0),
                    terminal_diameter_upper=str(d1),terminal_diameter_lower=str(L1),
                    registered_material_lower=str(matlower),material_pair=witness,
                    image_lower=str(image),radius_094_suffices=Fraction(94,1000)>=d0/10,
                    material_proved=matlower>=Fraction(3,10)*d0,image_proved=image>0,
                    direction_covers=[dict(initial=str(a),terminal=str(b),initial_axis=c,terminal_axis=d) for a,b,c,d in candidates],
                    domain='Full material cylinder with both complete caps and both endpoints of the physical path.')
