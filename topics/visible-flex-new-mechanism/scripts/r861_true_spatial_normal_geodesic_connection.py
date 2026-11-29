"""R861 physical coefficients of normal geodesics on the same R859 spatial trial.

The two radial/azimuth Taylor slots and the single variation slot are polarized
to evaluate literal mixed derivatives of the existing spatial formula. No
Fourier interpolation of the geodesic connection and no finite differences of
the spatial parameters enter this operator.
"""
from math import factorial
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet, dot, lift


RAW=((1,0),(0,1),(1,1),(0,2),(2,0))
Z=(0,0,0)
K=(0,0,1)


def probe(v,angles,angular_fifth=False):
    """Two formal slots increase raw angle; the third differentiates v or s."""
    a=np.asarray(angles,dtype=float).reshape(-1,1)
    s={Z:a,(1,0,0):1.,(0,1,0):1.}
    if angular_fifth:s[K]=1.
    radial=Jet(float(v)) if angular_fifth else Jet(coefficients={Z:float(v),K:1.})
    return radial,Jet(coefficients=s)


def angular_partial(z,n,radial=False):
    if n==5 and not radial:return z.at(2,2,1)
    if not 0<=n<=4:raise ValueError('outside true raw angular jet')
    i=min(n,2)
    return z.at(i,n-i,int(radial))


def evaluated(z,n,count,radial=False):
    return np.broadcast_to(angular_partial(z,n,radial),(count,1))[:,0]


def geometry_at(book,world,q,v,points,side):
    """One reusable true base array per distinct literal physical RK point."""
    points=np.ascontiguousarray(points,dtype=float).reshape(-1)
    def make():
        v0,s0=probe(v,points)
        field=world.field(v0,s0,q,(),side=side)
        v1,s1=probe(v,points,True)
        fifth=world.field(v1,s1,q,(),side=side)
        vv=Jet(coefficients={Z:float(v),(1,0,0):1.})
        sa=Jet(coefficients={Z:points[:,None],(0,1,0):1.,K:1.})
        radial_two=world.field(vv,sa,q,(),side=side)
        shape=(len(RAW),4,len(points),3)
        result=np.empty(shape)
        for row,(i,j) in enumerate(RAW):
            for m in range(4):
                if i==2:
                    for d,z in enumerate(radial_two):
                        result[row,m,:,d]=np.broadcast_to(z.at(2,min(m,2),int(m==3)),(len(points),1))[:,0]
                else:
                    src=fifth if j+m==5 else field
                    for d,z in enumerate(src):
                        result[row,m,:,d]=evaluated(z,j+m,len(points),bool(i))
        return result
    return book.unit('R861_actual_spatial_Polarized_geodesic_connection_jets',
                     [aid(q),float(v),aid(points),side],make)


def directions_at(book,world,q,v,points,columns,side):
    """Literal derivatives of all selected physical basis functions at fixed (v,s).

    Geometry is affine in the spatial parameters. The selected columns are
    evaluated directly as separate vector fields so the formal q slot of a
    polarizing probe can still represent a raw radial derivative.
    """
    points=np.ascontiguousarray(points,dtype=float).reshape(-1)
    columns=tuple(int(c) for c in columns)
    shape=(len(RAW),3,len(points),3,len(columns))
    if not columns:return np.zeros(shape)
    def make():
        vv,ss=probe(v,points)
        basis=world.basis(vv,side=side)
        nx,ny=world.direction(vv,ss,side=side)
        modes=world.degree[1]+1
        block=len(basis)*modes
        if len(q)!=2*block+2*(world.dd+1) or min(columns)<0 or max(columns)>=2*block:
            raise ValueError('geodesic columns must use the actual spatial basis and frozen design')
        harmonics=[(2*j*ss).sincos()[1] for j in range(modes)]
        v2=Jet(coefficients={Z:float(v),(1,0,0):1.})
        s2=Jet(coefficients={Z:points[:,None],(0,1,0):1.})
        bas2=world.basis(v2,side=side);xx,yy=world.direction(v2,s2,side=side)
        az2=[(2*j*s2).sincos()[1] for j in range(modes)]
        out=np.zeros(shape)
        for d,c in enumerate(columns):
            section,ij=divmod(c,block)
            i,j=divmod(ij,modes)
            g=.10*basis[i]*harmonics[j]
            axis_fields=((0,g*nx),(1,g*ny)) if section==0 else ((2,g),)
            for row,(dv,da) in enumerate(RAW):
                if dv==2:
                    g2=.10*bas2[i]*az2[j]
                    pieces=((0,g2*xx),(1,g2*yy)) if section==0 else ((2,g2),)
                    for a,z in pieces:
                        for k in range(3):
                            out[row,k,:,a,d]=np.broadcast_to(z.at(2,k),(len(points),1))[:,0]
                else:
                    for a,z in axis_fields:
                        for k in range(3):
                            out[row,k,:,a,d]=evaluated(z,da+k,len(points),bool(dv))
        return out
    return book.unit('R861_actual_fixed_point_spatial_column_geodesic_jets',
                     [aid(q[-2*(world.dd+1):]),float(v),aid(points),list(columns),side],make)


def compose_rows(raw,columns,s):
    """True pullback through s(phi,q) to two launch-angle orders and one q order."""
    if any(i for i,j,k in s.c):
        raise ValueError('raw flow independent variable is v, not a third launch parameter')
    ds=Jet(coefficients={k:a for k,a in s.c.items() if k!=Z})
    powers=[lift(1.)]
    for _ in range(3):powers.append(powers[-1]*ds)
    field=[]
    width=columns.shape[-1]
    for row in range(len(RAW)):
        vector=[]
        for d in range(3):
            z=Jet(0.)
            for n in range(4):
                coeff={Z:raw[row,n,:,d,None]/factorial(n)}
                if width and n<=2:coeff[K]=columns[row,n,:,d,:]/factorial(n)
                z=z+Jet(coefficients=coeff)*powers[n]
            vector.append(z)
        field.append(vector)
    return field


def operands(book,world,q,v,s,columns,side):
    raw=geometry_at(book,world,q,v,s.value,side)
    cols=directions_at(book,world,q,v,s.value,columns,side)
    yv,ys,yvs,yss,yvv=compose_rows(raw,cols,s)
    G=dot(ys,ys)
    if np.min(G.value)<=0:raise ValueError('actual raw angular rank loss')
    rootG=G.sqrt()
    shift=-dot(ys,yv)/G
    transverse=[a+shift*b for a,b in zip(yv,ys,strict=True)]
    H=dot(transverse,transverse).sqrt()
    W=[a/H for a in transverse]
    cross=[yv[(j+1)%3]*ys[(j+2)%3]-yv[(j+2)%3]*ys[(j+1)%3] for j in range(3)]
    N=[c/(H*rootG) for c in cross]
    gaussian=(dot(N,yvv)*dot(N,yss)-dot(N,yvs)**2)/(G*H**2)
    return shift,H/rootG,H,dot(W,yvs)/rootG,dot(W,yss)/rootG,rootG,gaussian


def launch_angle_derivative(z):
    """Differentiate in the actual initial material angle, including its q variation."""
    return Jet(coefficients={(0,j-1,k):j*v for (i,j,k),v in z.c.items() if i==0 and j})


def physical_sections(state,geometry):
    s,angle,length=state
    rootG,cs,sn,H=geometry
    derivative=launch_angle_derivative(s)
    return dict(signed_circumferential_Jacobi=rootG*cs*derivative,
                geodesic_first_variation_error=launch_angle_derivative(length)-rootG*sn*derivative,
                launch_angular_derivative=derivative,raw_transverse_height=H,
                upward_raw_graph_cosine=cs,angle=angle,length=length,raw_angle=s)
