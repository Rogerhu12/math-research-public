"""Actual Cartesian connector and its positive, shared radial speed representation."""
from fractions import Fraction as Q
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import (Jet,lift,variable,material_partial,dot,bernstein,positive_inverse)
from r910_complete_short_cone_and_two_spatial_shoulders import SIX
from r917_tilted_annulus_and_exact_three_connector_material import T,RM,SCALE,L1,EXTENSION
from r920_true_polar_first_shoulder_and_all_material_jets import EPS,DELTA,MODES,continuation,profile

L=float(L1)
SHAPES=[('arched',side,axis,k,odd) for side in range(2) for axis in range(3) for k,odd in MODES]
ANGULAR=((0,0),(1,0),(2,0),(0,1),(1,1),(2,1))


def radius(target,start):
    """Invert the actual cubic, including all mixed coefficients of its input."""
    value=np.asarray(target.value)
    r=start+(value-start-start**3/3)/(1+start*start)
    for _ in range(5):r-=(r+r**3/3-value)/(1+r*r)
    if np.any(abs(r+r**3/3-value)>8.e-16):raise ArithmeticError('unresolved Enneper radius')
    y=Jet(r)
    for _ in range(3):
        err=y+y**3/3-target
        y-=Jet(coefficients={k:z for k,z in err.c.items() if any(k)})/(1+y*y)
    return y


def field(x,phi,values,direction):
    al,ar=continuation(x),continuation(L-x)
    a,b=map(float,(T,RM));scale=float(SCALE)
    rl=radius(a+a**3/3+float(EXTENSION)+al,a)
    rr=radius(b+b**3/3-ar/scale,b)
    left=profile(rl,phi,False)[:3];right=profile(rr,phi,True)[:3]
    v=(x-al+ar-DELTA)/(L-2*DELTA)
    v=v.where(x.value>EPS,0.).where(x.value<L-EPS,1.)
    out=[A+(B-A)*v for A,B in zip(left,right,strict=True)]
    shape=(v*(1-v))**3
    for i,(_,side,axis,k,odd) in enumerate(SHAPES):
        c,d=values[i],direction[i]
        if c==0 and d==0:continue
        val=Jet(coefficients={(0,0,0):c,(0,0,1):d})
        mode=phi*0.+1. if not k else (k*phi).sincos()[0 if odd else 1]
        out[axis]+=val*shape*(2*v-1 if side else 1.)*mode
    return out,4*v*(1-v)


def mesh(n):
    if n<8 or n%2:raise ValueError('positive even central arclength order required')
    edges=np.unique(np.r_[0.,np.linspace(EPS,2*EPS,max(4,n//4)+1),
          np.linspace(2*EPS,L-2*EPS,n+1),np.linspace(L-2*EPS,L-EPS,max(4,n//4)+1),L])
    return edges,np.sort(np.r_[edges,(edges[:-1]+edges[1:])/2])


def chain(data):
    return Jet(coefficients={(0,j,k):data[i] for i,(j,k) in enumerate(ANGULAR)})


def array(z,shape):
    return np.stack([np.broadcast_to(z.c.get((0,j,k),0.),shape) for j,k in ANGULAR])


def primitive_sum(val,widths):
    # Full-cell mass of the degree-six density is independent of nodal slopes.
    return (widths[:,None]*(3*val[0:-2:2]+val[1::2]+3*val[2::2])/7).sum(axis=0)


def total(z,widths):
    return Jet(coefficients={k:primitive_sum(v,widths) for k,v in z.c.items()})


def read_table(book,angles,values,direction,n):
    edges,nodes=mesh(n);h=np.diff(edges)
    key=['R924-root-and-speed-v1',n,aid(angles),aid(values)]
    radial=variable(nodes[:,None],(1,0,0))
    phi=variable(angles[None,:],(0,1,0))
    def pieces(d):
        p,g=field(radial,phi,values,d)
        return ([material_partial(z,1) for z in p],[material_partial(z,2) for z in p],
                material_partial(g,1),material_partial(g,2))
    def scalar_root():
        p,_,g,_=pieces(np.zeros_like(direction))
        xx,yy,zz=[v.value for v in p]
        xy=xx*xx+yy*yy
        hard=((nodes<=EPS)|(nodes>=L-EPS))[:,None]
        def speed(b):return np.where(hard,1.,np.sqrt(xy+(zz+b*g.value)**2))
        def solve(b):return primitive_sum(speed(b),h)
        low=np.full(len(angles),.22);high=np.full(len(angles),3.)
        at_low,at_high=solve(low),solve(high)
        if np.any(at_low>=L) or np.any(at_high<=L):raise ValueError('finite length has no upward convex root within its bounds')
        for _ in range(55):
            center=(low+high)/2
            mask=solve(center)<L
            low=np.where(mask,center,low);high=np.where(mask,high,center)
        chosen=(low+high)/2
        slope=primitive_sum(np.where(hard,0.,(zz+chosen*g.value)*g.value/speed(chosen)),h)
        if np.any(slope<=0) or not np.all(np.isfinite(slope)):raise ValueError('length root lost transversality')
        return dict(b=chosen,bracket=high-low,lower_mass=at_low,upper_mass=at_high,
                    mass_residual=solve(chosen)-L,positive_slope=slope)
    root=book.unit('R924_angular_positive_quadrature_root_on_the_complete_bridge',key,scalar_root)
    def coefficients():
        p,pp,g,gg=pieces(direction)
        hard=((nodes<=EPS)|(nodes>=L-EPS))[:,None]
        horizontal=p[0]*p[0]+p[1]*p[1]
        def terms(b):
            vertical=p[2]+g*b
            speed=(horizontal+vertical*vertical).sqrt().where(~hard,1.)
            rate=(vertical*g/speed).where(~hard,0.)
            return speed,rate
        b=Jet(root['b'])
        for _ in range(3):
            speed,db=terms(b)
            error=total(speed,h)-L
            b-=Jet(coefficients={k:v for k,v in error.c.items() if any(k)})/total(db,h)
        v,_=terms(b)
        vx=(p[0]*pp[0]+p[1]*pp[1]+(p[2]+b*g)*(pp[2]+b*gg))/v
        vx=vx.where(~hard,0.)
        ns,nphi=len(nodes),len(angles)
        V=array(v,(ns,nphi));VX=array(vx,(ns,nphi))
        out=np.empty((6,len(h),7,nphi));before=np.zeros((6,len(h)+1,nphi))
        width_max=np.r_[h[0],np.maximum(h[:-1],h[1:]),h[-1]][:,None]
        node=chain(V[:,::2]);derivative=chain(VX[:,::2])
        slope=derivative/(1+(width_max*derivative/node)**2).sqrt()
        left,right=V[:,:-2:2],V[:,2::2]
        slopes=array(slope,(len(edges),nphi))
        l=h[None,:,None]*slopes[:,:-1]/6;r=h[None,:,None]*slopes[:,1:]/6
        mid=(left+right)/2
        for j,row in enumerate((left,left+l,mid-l,V[:,1::2],mid+r,right-r,right)):
            out[:,:,j]=row
        mass=out.sum(axis=2)*h[None,:,None]/7
        expected=np.zeros((6,nphi));expected[0]=L
        diff=expected-np.sum(mass,axis=1)
        ix=len(h)//2
        out[:,ix,3]+=7*diff/h[ix]
        mass[:,ix]+=diff
        if np.min(out[0])<=0 or not np.all(np.isfinite(out)):
            raise ValueError('nonpositive full angular speed polynomial')
        before[:,1:]=np.cumsum(mass,axis=1)
        # Accumulate from the matching physical end on its half.
        before[:,-1]=expected
        for j in range(len(h)-1,ix,-1):before[:,j]=before[:,j+1]-mass[:,j]
        return dict(edges=edges,density=out,before=before,b=array(b,(nphi,)),root_raw_correction=diff,
                    min_density=float(out[0].min()),root_residual=float(np.max(abs(root['mass_residual']))))
    return book.unit('R924_true_directional_shoulder_clock_and_all_angular_jets',key+[aid(direction)],coefficients)


def from_table(tab,target):
    edges=tab['edges'];pre=tab['before'];coeff=tab['density'];t=target.value
    shape=(np.shape(t)[0],coeff.shape[-1]);s=np.broadcast_to(t,shape)
    cols=np.broadcast_to(np.arange(shape[1]),shape)
    idx=np.column_stack([np.clip(np.searchsorted(pre[0,:,j],s[:,j],side='right')-1,0,len(edges)-2)
                         for j in range(shape[1])])
    base=chain(pre[:,idx,cols]);h=edges[idx+1]-edges[idx]
    speed=[chain(coeff[:,idx,j,cols]) for j in range(7)]
    integrals=[lift(0.)]
    for c in speed:integrals.append(integrals[-1]+h*c/7)
    def scalar(u):
        z=[np.broadcast_to(y.value,shape) for y in integrals]
        while len(z)>1:z=[a+u*(b-a) for a,b in zip(z[:-1],z[1:],strict=True)]
        return z[0]
    u,info=positive_inverse(target-base,0.,1.,lambda y:bernstein(integrals,y),
                            lambda y:h*bernstein(speed,y),scalar_primitive=scalar)
    X=edges[idx]+h*u
    # Exact open physical pieces are the target on both material collars.
    X=target.where((s<=EPS)|(s>=L-EPS),X)
    return X,info


def first_shoulder(book,s,phi,values,direction,n):
    values=np.asarray(values,dtype=float);direction=np.asarray(direction,dtype=float)
    if values.shape!=(len(SHAPES),) or direction.shape!=values.shape or not np.isfinite(np.r_[values,direction]).all():
        raise ValueError('invalid complete Cartesian shoulder coefficients')
    angles=np.asarray(phi.value).reshape(-1)
    tab=read_table(book,angles,values,direction,n)
    x,info=from_table(tab,s-float(EXTENSION))
    positions,bump=field(x,phi,values,direction)
    positions[2]+=chain(tab['b'])*bump
    target_shape=(len(np.asarray(s.value).reshape(-1)),len(angles),3)
    def six(d):
        return np.stack([np.stack([np.broadcast_to(z.at(i,j,d),target_shape[:2]) for z in positions],axis=-1) for i,j in SIX])
    return six(0),six(1),dict(radial_clock_cells=len(tab['edges'])-1,minimum_density=tab['min_density'],
                 arclength_root_residual=tab['root_residual'],registered_inverse=info,
                 whole_exact_analytic_result_measured_separately=True)
