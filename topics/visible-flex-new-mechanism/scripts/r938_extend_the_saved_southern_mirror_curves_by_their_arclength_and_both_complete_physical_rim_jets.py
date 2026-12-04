"""Extend two archived physical mirrors in their normalized true arclength."""
import numpy as np
from scipy.interpolate import BPoly, PchipInterpolator
from scipy.special import roots_legendre
from r938_bound_both_real_mirror_traces_and_the_outer_diameter_of_a_single_donor_bridge_in_physical_arclength import construction, spans, angles, physical
from r938_join_the_true_smyth_and_helical_mouths_by_a_tilted_regular_graph_at_every_physical_longitude import Graph, EndFunction, tables, per, PER
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import dot, mag

def scale(s, v):
    return s[..., None]*v

def step(t):
    x=np.clip(t,0.,1.)
    return x**3*(10.-15.*x+6.*x*x),30.*x*x*(1.-x)**2,60.*x*(1.-x)*(1.-2.*x)

def masks(t, end, first, second):
    # Each row has the desired value, first derivative, or second derivative at the edge.
    sign=1. if end==0 else -1.
    y=t if end==0 else 1.-t
    a,b,c=step(y)
    yield 1.-a,-sign*b,-c
    for order,width in ((1,first),(2,second)):
        f,fp,fpp=step(y/width);fp=fp/width;fpp=fpp/width**2
        if order==1:
            yield sign*y*(1.-f),1.-f-y*fp,sign*(-2*fp-y*fpp)
        else:
            yield y*y*(1.-f)/2,sign*(y*(1.-f)-y*y*fp/2),1.-f-2*y*fp-y*y*fpp/2

def axial_curve(ends, index, B, degree, controls, samples):
    # Controls and projection were selected in the previous run. Evaluate their defining
    # transverse moment once to recover the B-spline, without an axis or layout search.
    bs,_,knots=construction(degree)
    u,amp,phase=controls[index]
    f=spans(ends,angles(ends,u),B,degree,(amp,phase),40)
    c=f['c'][index];d=f['d'][index];a=f['a'][index];b=f['b'][index]
    q0=ends[0]['q'][index]
    nodes,weights=roots_legendre(12)
    grid=np.unique(np.r_[knots,np.linspace(0,1,samples)])
    dx=np.diff(grid)
    x=(grid[:-1,None]+grid[1:,None]+dx[:,None]*nodes)/2
    v=bs(x)@c
    assert np.max(abs(v))<1
    inv=1./np.sqrt(1-v*v)
    def primitive(source):
        return np.r_[0.,np.cumsum(dx*d*(source@weights)/2)]
    arc=primitive(inv);height=primitive(v*inv);L=arc[-1]
    q=q0+scale(grid*d,a)+scale(height,b)
    v=bs(grid)@c;h=np.sqrt(1.-v*v)
    T=scale(h,a)+scale(v,b)
    N=scale(-v,a)+scale(h,b)
    curvature=bs(grid,nu=1)@c/d
    q1=L*T;q2=scale(L*L*curvature,N)
    assert min(q[:,0])>0
    Q=np.column_stack((np.log(q[:,0]),q[:,1]))
    Q1=np.column_stack((q1[:,0]/q[:,0],q1[:,1]))
    Q2=np.column_stack((q2[:,0]/q[:,0]-Q1[:,0]**2,q2[:,1]))
    return BPoly.from_derivatives(arc/L,np.stack((Q,Q1,Q2),axis=1)),dict(
        arc_length=float(L),ending_error=(q[-1]-ends[1]['q'][index]).tolist(),
        minimum_radius=float(q[:,0].min()),maximum_abs_curvature=float(abs(curvature).max()))

class MeridianExtension(Graph):
    def __init__(self, left, right, B, controls, degree, L, widths, angles_n=4096, samples=513, angular_power=1):
        self.L=L;self.widths=widths;self.angular_power=angular_power
        hard=[tables(left),tables(right)]
        ends=[physical(h,np.array([0.,np.pi/2])) for h in hard]
        recovered=[axial_curve(ends,j,B,degree,controls,samples) for j in range(2)]
        self.ax=[h for h,_ in recovered]
        self.diagnostics=dict(axis=[info for _,info in recovered],widths=widths,angular_power=angular_power)
        phi=np.arange(angles_n)*PER/angles_n
        self.rim=[]
        self.endpoint=[]
        for tab in hard:
            # Keep the original Hermite position/velocity at their native knots. The
            # acceleration trace already has a single periodic scalar representation.
            self.rim.append([tab['q'],tab['w'],tab['acc']])
            self.endpoint.append((per(phi,np.full_like(phi,1./L)),per(phi,np.zeros_like(phi))))
    def transport(self,t,phi,L):
        a=np.broadcast_to(np.asarray(t)[:,None],(len(t),len(phi)));z=np.zeros_like(a)
        return ((a,np.ones_like(a)),(z,z),(z,z))
    def angular_weights(self,phi):
        c=np.cos(2*phi);s=np.sin(2*phi)
        # Monotone cubic in cos(2phi) flattens the interpolation near both mirrors.
        if self.angular_power==1:return [(1+c)/2,-s,-2*c]
        return [(2+3*c-c**3)/4,-1.5*s**3,-9*s*s*c]
    def xyz(self,t,phi):
        t,phi=np.broadcast_arrays(t,phi);w=self.angular_weights(phi)
        def base(x, j, k):
            A=self.ax[0](x,j);C=self.ax[1](x,j)
            v=scale(w[k],A-C)
            return v+C if k==0 else v
        modes=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        res=[base(t,j,k).copy() for j,k in modes]
        for end in (0,1):
            for h,cols in enumerate(masks(t,end,*self.widths)):
                delta=[(self.L**h)*self.rim[end][h](phi,k)-base(end,h,k) for k in range(3)]
                for i,(j,k) in enumerate(modes):res[i]+=scale(cols[j],delta[k])
        Q,X,U,XX,XU,UU=res
        if np.max(abs(Q[...,0]))>8:raise ValueError('physical log-radius outside the numerical design interval')
        R=np.exp(Q[...,0]);Rx=R*X[...,0];Rp=R*U[...,0]
        Rxx=R*(XX[...,0]+X[...,0]**2);Rxp=R*(XU[...,0]+X[...,0]*U[...,0]);Rpp=R*(UU[...,0]+U[...,0]**2)
        co,si=np.cos(phi),np.sin(phi)
        def cart(r,o,z):return np.stack((r*co-o*si,r*si+o*co,z),axis=-1)
        zero=np.zeros_like(R)
        return (cart(R,zero,Q[...,1]),cart(Rx,zero,X[...,1]),cart(Rp,R,U[...,1]),
                cart(Rxx,zero,XX[...,1]),cart(Rxp,Rx,XU[...,1]),cart(Rpp-R,2*Rp,UU[...,1]))
