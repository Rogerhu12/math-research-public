"""A directed initial error for the actual registered regular-mass comparator.

No first derivative of an interval inverse is inferred from a point DFT.
The inverse material coordinate proposed by the Fourier primitive is tested
against the true integrated curvature; a fourth derivative remainder covers
all between-node points of the turning circle.
"""
from fractions import Fraction as Q

import numpy as np
from flint import acb,arb,ctx

import r938_directed_time_and_angular_models_for_the_combined_physical_Gauss_residual as dom


def cut(x,lo,hi):
    return arb(lo).max(arb(hi).min(x))


class Turning:
    def __init__(self,panels):
        self.panels=panels
        self.d=dom.ExactDensity(panels,1,[4])
        self.path=[arb(0)]
        self.weighted_four=[]
        self.k4=arb(0)
        terms=dom.derivative_terms(4);n=panels
        for i in range(n):
            a,b=Q(i,n),Q(i+1,n)
            der=[dom.density_bound(t,a,b) for t in terms[:4]]
            self.weighted_four.append(dom.ap(b)*self.d.four[i]+4*der[3])
            self.path.append(self.path[-1]+self.weighted_integral(dom.ap(a),dom.ap(b),self.weighted_four[-1]))
            # The smaller curvature in the two material transition pieces
            # with the same |z| is at positive z=b.
            low=(self.d.b+(self.d.K-self.d.b)*(arb(1)/2-self.d.sums[i+1]/(2*self.d.mass))).lower()
            low=low.max(self.d.b.lower())
            if not low>0:raise ArithmeticError('True material curvature lower bound failed')
            size=[(self.d.K-self.d.b)*v/(2*self.d.mass*self.d.eps**(j+1)) for j,v in enumerate(der)]
            a1,a2,a3,a4=size
            k4=105*a1**4/low**9+105*a1**2*a2/low**8+(10*a2**2+15*a1*a3)/low**7+a4/low**6
            self.k4=self.k4.max(k4.upper())
        self.k4=self.k4.upper()

    def weighted_integral(self,a,b,l4):
        h=b-a;mid=(a+b)/2;off=h/(2*arb(3).sqrt())
        val=arb(0)
        for z in (mid-off,mid+off):
            if z>=0 and z<1:
                rho=self.d.density(z)
            else:
                rho=dom.box(arb(0),arb(1))
            val+=h*z*rho/2
        e=dom.ab(h)**5*l4/4320
        return val+dom.box(-e,e)

    def partial_pair(self,x):
        if x<=0:return arb(0),arb(0)
        if x>=1:return self.d.mass,self.path[-1]
        n=self.panels
        i=max(0,min(n-1,int(float(x.mid())*n)))
        a=dom.ap(Q(i,n));b=dom.ap(Q(i+1,n))
        if x>=a and x<=b:
            return (self.d.sums[i]+self.d.integral(a,x,self.d.four[i]),
                    self.path[i]+self.weighted_integral(a,x,self.weighted_four[i]))
        # Both positive integrands lie in [0,1]. This is safe even at a
        # proposed panel boundary and does not round a physical label.
        e=dom.ab(x-a)
        return self.d.sums[i]+dom.box(-e,e),self.path[i]+dom.box(-e,e)

    def geometry(self,u):
        z=(u-self.d.switch)/self.d.eps
        if z<=-1:return self.d.K,self.d.K*u
        if z>=1:return self.d.b,self.d.b*u+(self.d.K-self.d.b)*self.d.switch
        # The actual functions are monotone (theta up, kappa down). Use
        # interval integrals of rho and |z|rho for the short intermediate arc.
        m0,m1=self.partial_pair(cut(abs(z),0,1))
        cs=self.d.mass+ (m0 if z>=0 else -m0 if z<=0 else dom.box(-dom.ab(m0),dom.ab(m0)))
        cdf=cs/(2*self.d.mass)
        neg_moment=(m1-self.path[-1])/(2*self.d.mass)
        D=self.d.K-self.d.b
        return self.d.K-D*cdf,self.d.K*u-D*((u-self.d.switch)*cdf-self.d.eps*neg_moment)


def certify_initial(definition,quarter_sites=24576,density_panels=4096,bits=128):
    """Bound the normalized density error and frame initialization over S1.

    Returns U(0),V(0) upper bounds on registered mass comparison; d(0)=0.
    quarter_sites is a multiple of three for 4-node interpolation blocks.
    """
    if quarter_sites<=0 or quarter_sites%3:raise ValueError('Missing four-node complete quarter blocks')
    if int(density_panels)<64 or bits<90:raise ValueError('Unresolved proof resolution')
    raw=definition['field_time_jet'][0]
    modes=np.asarray(definition['mode'])
    if (not np.array_equal(modes,2*np.arange(len(modes))) or raw.shape!=(3,2,len(modes)) or np.any(raw[:,0].imag)
        or np.any(raw[:,1]) or np.any(raw[1:]) or raw[0,0,0]!=1 or not np.array_equal(definition['waist_parameters'],[.31,.21,.15,.01])):
        raise ValueError('Wrong registered initial position or trace jets')
    oldprec=ctx.prec;ctx.prec=bits
    try:
        c=[arb(float(v)) for v in raw[0,0].real]
        N=2*quarter_sites
        if N<=2*(len(c)-1):raise ValueError('Aliased turning-label DFT')
        spec=[acb(0) for i in range(N)];spec[0]=N*c[0];f4=arb(0)
        for i,v in enumerate(c[1:],1):
            k=2*i
            spec[i]=N*v*(1+arb(1)/k)
            spec[-i]=N*v*(1-arb(1)/k)
            f4+=2*k**4*dom.ab(v)
        vals=acb.dft(spec,inverse=True)
        turning=Turning(density_panels)
        h=arb.pi()/(2*quarter_sites)
        nodal=arb(0);nodal_coord=arb(0);init_frame=arb(0);block=[];integral=arb(0)
        # Cubic Lagrange on nodes 0,1,2,3. In [0,3] the absolute
        # interpolation product is <=1: it is (z(z-3)+1)^2-1.
        # Indeed z(z-3) lies in [-9/4,0].
        cubic=(turning.k4+f4)*h**4/24
        for j,z in enumerate(vals[:quarter_sites+1]):
            x=j*h
            C=z.real;u=x+z.imag
            if not (u> -turning.d.switch+turning.d.eps and u<arb.pi()-turning.d.switch-turning.d.eps):
                raise ArithmeticError('Proposed initial material label leaves the verified neighboring extension')
            kap,theta=turning.geometry(u)
            du=dom.ab(theta-x)/turning.d.b
            # The inverse root exists globally by true strict convexity.
            # Its interval may extend beyond a mirror only through arithmetic
            # at a very close endpoint. Evenness continues kappa there.
            left=cut(u.lower()-du,0,arb.pi()/2);right=cut(u.upper()+du,0,arb.pi()/2)
            low=turning.geometry(right)[0].lower().max(turning.d.b.lower())
            high=turning.geometry(left)[0].upper().min(turning.d.K.upper())
            if not low>0:raise ArithmeticError('Inversion lost curvature positivity')
            true=dom.box(1/high,1/low)
            local=dom.ab(C-true)
            if not (local.is_finite() and du.is_finite() and kap.is_finite()):raise ArithmeticError(f'Nonfinite registered initial site {j}')
            block.append(local)
            if j and j%3==0:
                # Mean integrals of the four absolute Lagrange basis functions
                # on [0,3] are 11/72,37/72,37/72,11/72 respectively.
                integral+=(11*(block[0]+block[3])+37*(block[1]+block[2]))/72
                block=[local]
            nodal=nodal.max(local);nodal_coord=nodal_coord.max(du)
            init_frame=init_frame.max(dom.ab(1-kap*C))
        # The sum of the absolute Lagrange weights is <2. On [0,1]
        # only L2 is negative and |L2|=z(1-z)(3-z)/2<=3/8,
        # on [1,2] both endpoint functions are negative with
        # |L0|+|L3|=(z-1)(2-z)/2<=1/8. Reflect [2,3].
        V=(2*nodal+cubic).upper()
        U=(2*(integral/(quarter_sites//3)+cubic)).upper()
        # U(x)=x+P(C-1) and the exact inverse u0(x) have zero difference
        # at both quarter endpoints. Therefore |U-u0|<= (pi/4) sup |C-C0|.
        displacement=(arb.pi()*V/4).upper()
        # |1-kappa(U) C| <= K |C-C0| + sup|kappa'| |U-u0|/b.
        ku=(turning.d.K-turning.d.b)*(-arb(1)).exp()/(2*turning.d.mass*turning.d.eps)
        frame=(turning.d.K*V+ku*displacement/turning.d.b).upper()
        enc=dom.base.encoded_upper
        checks=[U,V,frame,nodal,nodal_coord,turning.k4,f4,cubic]
        if not all(x.is_finite() for x in checks):raise ArithmeticError('Nonfinite continuum initial certificate')
        return dict(quarter_sites=quarter_sites,density_panels=density_panels,arb_bits=bits,
            initial_U=enc(U),initial_V=enc(V),initial_logmass_exact=0,
            uniform_inverse_material_displacement=enc(displacement),initial_body_frame_error=enc(frame),
            nodal_density=enc(nodal),nodal_material_inverse_error=enc(nodal_coord),nodal_frame_error=enc(init_frame),
            true_inverse_fourth_derivative=enc(turning.k4),finite_Fourier_fourth_derivative=enc(f4),
            cubic_remainder=enc(cubic),whole_registered_circle=True)
    finally:ctx.prec=oldprec
