"""A floating evaluator of the single canonical R858 world with all original spatial variations.

The finite arrays supplied at construction come from the donor's exact shared
Fourier/Bernstein endpoint reconstruction. This evaluator never shoots a ray
or fits the frozen material to a new surface. Physical gates need independent
readout and interval transfer as in R858.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import pi,comb,factorial
import numpy as np

from r859_material_two_jets_with_variations import Jet,bernstein,lift,power_poly
from r858_full_depth_trial_jets import lit
from r858_outer_positive_material_graph import CUT,T0,OLD,source_edges
from r858_shared_paid_Fourier_meridian_jets import unpair,pair


def constant(z):
    return float(np.asarray(lift(z).value).item())


def step(x,side='right'):
    z=constant(x)
    if z<0 or (z==0 and side=='left'):return Jet(0.)
    if z>1 or (z==1 and side=='right'):return Jet(1.)
    return x**3*(10+x*(-15+6*x))


def Cpoly(t,n):
    C=[Jet(1.)]
    if n:C.append(2*t-1)
    for _ in range(2,n+1):C.append(2*(2*t-1)*C[-1]-C[-2])
    return C


class FastCollar:
    """An exact positive polynomial approximation to the spatial primitive, with a separate true-W enclosure.

    The metric always uses the ideal R858 primary source. Only spatial height
    on the shoulder is replaced. Every surface value and derivative below comes
    from the same single function. Exact rational source knots keep the deepest
    two different physical breaks distinct.
    """
    def __init__(self,book,identity,order=2,levels=22,donor=None):
        from bisect import bisect_left
        from r858_shared_paid_Fourier_meridian_jets import pair
        if levels<1 or order<1:raise ValueError('incomplete spatial slope refinement')
        self.book=book;self.identity=identity;self.levels=levels;self.order=order;self.donor=donor
        self.rb=1.02;self.z=-.61;self.kind='R851'
        self.S=lit(self.rb)/OLD;self.A=CUT/(1-T0);self.rate=self.S*self.A
        self.rows=[];self.ends=[];self.small=CUT/2**levels
        self.prefix=[self.small**5/10]
        maxdiff=[Q(0),Q(0)];absolute=Q(0)
        for level in reversed(range(levels)):
            L=CUT/2**level;knots=source_edges(L)
            for i,(a,b) in enumerate(zip(knots,knots[1:])):
                data=book.unit('R859_exact_positive_seven_interval_slope_controls',
                       [identity,level,i,order,levels],lambda a=a,b=b,L=L,i=i:self.cell_data(a,b,L,i))
                controls=[unpair(u) for u in data['controls']]
                w0,w1,I=map(unpair,data['difference'])
                maxdiff=[max(maxdiff[0],w0),max(maxdiff[1],w1)];absolute+=I
                self.ends.append(b);self.rows.append((a,b,controls))
                self.prefix.append(self.prefix[-1]+(b-a)*sum(controls,Q(0))/6)
        self._bisect=bisect_left
        from r858_outer_positive_material_graph import remainder
        re,dr,integ=remainder(self.small)
        mx=Q.from_float(float(re.hi))+self.small**4/2
        md=max(abs(Q.from_float(float(dr.lo))),abs(Q.from_float(float(dr.hi))))+2*self.small**3
        ai=absolute+Q.from_float(float(integ.hi))+self.small**5/10
        self.discrepancy=dict(maximum_abs_slope=pair(max(mx,maxdiff[0])),
                    maximum_abs_slope_derivative=pair(max(md,maxdiff[1])),
                    maximum_abs_running_mass=pair(ai),signed_join_mass_enclosure=[pair(-ai),pair(ai)],
                    realized_exact_mass=pair(self.prefix[-1]),cut_distance=pair(self.small),
                    static_hard_edge_and_inner_disk_position_exact=True)

    def cell_data(self,a,b,L,i):
        from r858_outer_positive_material_graph import slope
        from r858_shared_paid_Fourier_meridian_jets import controls,pair
        from r857_literal_shoulder_axis_and_bottom_pairs import restrict
        exponents=(4,4,5,5,3,3,4,4);factors={3:Q(8),4:Q(1,2),5:Q(1,32)}
        def datum(d,p):
            c=factors[p]
            return c*d**p,c*p*d**(p-1),c*p*(p-1)*d**(p-2)
        h=b-a;co=controls(datum(a,exponents[i]),datum(b,exponents[i+1]),h)
        if min(co)<=0:raise ValueError('real spatial Bernstein slope lost positivity')
        err=[Q(0),Q(0)];mass=Q(0)
        if exponents[i]!=exponents[i+1]:
            for k in range(self.order):
                aa=a+h*Q(k,self.order);bb=a+h*Q(k+1,self.order)
                key=[self.donor.fp,self.kind,str(L),str(aa),str(bb)] if self.donor else None
                old=self.donor.get('R858_actual_positive_material_piece_and_integral',key) if self.donor else None
                if old is None:
                    rr=slope(aa,bb,L)
                    f=[(Q.from_float(float(z.lo)),Q.from_float(float(z.hi))) for z in rr]
                else:f=[tuple(Q.from_float(float(w)) for w in z) for z in old[:2]]
                sub=restrict(co,Q(k,self.order),Q(k+1,self.order))
                der=[5*(v-u)/(bb-aa) for u,v in zip(sub,sub[1:])]
                e=[max(abs(min(vals)-rng[1]),abs(max(vals)-rng[0]))
                   for vals,rng in zip((sub,der),f,strict=True)]
                err=[max(x,y) for x,y in zip(err,e,strict=True)];mass+=(bb-aa)*e[0]
        return dict(controls=[pair(z) for z in co],difference=[pair(x) for x in (*err,mass)])

    @staticmethod
    def _value(c,x):
        line=list(c)
        while len(line)>1:line=[(1-x)*a+x*b for a,b in zip(line,line[1:])]
        return line[0]

    @lru_cache(maxsize=8192)
    def derivatives(self,d,side='right'):
        # Ordinary derivatives of the integral, orders zero through five.
        from math import factorial
        if not 0<=d<=CUT:raise ValueError('outside true spatial collar')
        if d<=self.small:
            return tuple(Q(factorial(5),10*factorial(5-k))*d**(5-k) for k in range(6))
        i=self._bisect(self.ends,d)
        if i<len(self.ends)-1 and d==self.ends[i] and side=='right':i+=1
        a,b,row=self.rows[i];h=b-a;x=(d-a)/h
        anti=[self.prefix[i]]
        for w in row:anti.append(anti[-1]+h*w/6)
        out=[self._value(anti,x)];c=list(row)
        for k in range(5):
            out.append(self._value(c,x))
            c=[(len(c)-1)*(v-u)/h for u,v in zip(c,c[1:])]
        return tuple(out)

    @lru_cache(maxsize=8192)
    def axis_derivatives(self,v0,side='right'):
        """Ordinary radial derivatives of the one real axial curve, before any conversion."""
        d=self.A*(1-v0)
        P=self.derivatives(d,'left' if side=='right' else 'right')
        rho=(lit(self.rb)-self.S*d,self.rate,Q(0),Q(0),Q(0),Q(0))
        z=(lit(self.z)-self.S*P[0], *(-self.S*(-self.A)**j*P[j] for j in range(1,6)))
        return rho,z

    def axial(self,v,side='right'):
        v0=lit(constant(v));offset=v-constant(v)
        return tuple(power_poly([float(z/factorial(j)) for j,z in enumerate(row)],offset)
                     for row in self.axis_derivatives(v0,side))

    def seam_debits(self):
        """Real rational parent, exact one-round error, and the retired split-constant probe."""
        source={};at={}
        for name,x in [('S',self.S),('A',self.A),('B',self.rate),('T0',T0),
                       ('rb',lit(self.rb)),('ztop',lit(self.z)),('integrated_slope',self.prefix[-1])]:
            f=float(x)
            source[name]=dict(real=pair(x),binary=f.hex(),binary_minus_real=pair(lit(f)-x))
        for v0 in (T0,Q(1)):
            d=self.A*(1-v0);mom=self.derivatives(d)
            S=float(self.S);B=float(self.rate);a=float(self.A);v=float(v0)
            f=Jet(coefficients={(0,0,0):v,(1,0,0):1.})
            dd=-(f-v)*a
            old_p=power_poly([float(z/factorial(k)) for k,z in enumerate(mom)],dd)
            old=[self.rb-B*(1-f),self.z-S*old_p]
            new=self.axial(f);exact=self.axis_derivatives(v0)
            traces=[]
            for j,row in enumerate(exact):
                observed=[float(new[j].at(k,0)) for k in range(3)]
                legacy=[float(old[j].at(k,0)) for k in range(3)]
                inner=([self.rb-S*float(CUT),B,0.] if j==0 else
                       [self.z-S*float(self.prefix[-1]),B*float(CUT**4/2),-B**2/S*float(2*CUT**3)])
                traces.append(dict(real=[pair(a) for a in row[:3]],observed=[a.hex() for a in observed],
                    converted_minus_real=[pair(lit(a)-b) for a,b in zip(observed,row[:3])],
                    retired_exterior_minus_real=[pair(lit(a)-b) for a,b in zip(legacy,row[:3])],
                    retired_central_endpoint_minus_real=[pair(lit(a)-b) for a,b in zip(inner,row[:3])] if v0==T0 else [],
                    true_C2_shared_source_difference=[pair(Q(0))]*3))
            if v0==T0:
                ws=exact_weights(T0)
                if any(ws[i][k] for i in range(3) for k in range(3)):
                    raise ArithmeticError('inner Hermite channels at the outer seam')
                for row,receipt in zip(exact,traces,strict=True):
                    central=[factorial(k)*sum((h[k]*a for h,a in zip(ws[3:],row[:3],strict=True)),Q(0))
                             for k in range(3)]
                    if central!=list(row[:3]):raise ArithmeticError('unshared two-sided exact axial trace')
                    receipt['actual_common_global_outer_Hermite_jets']=[pair(z) for z in central]
            at[str(v0)]=traces
        T=Q(3,4);speed=lit(.60)
        core=((T,speed,Q(0)),(-T**3/3,-T**2*speed,-2*T*speed**2),
              (T*T,2*T*speed,2*speed**2))
        inner={str(k):dict(real=[pair(a) for a in c],
                     binary=[float(a).hex() for a in c],
                     coefficient_difference=[pair(lit(float(a))-a) for a in c])
               for k,c in zip((1,-3,2),core,strict=True)}
        return dict(root_sources=source,radial_seam_traces=at,
            true_inner_planar_complex_modes_and_real_height_mode=inner,
            hard_weight_conversion=[[[pair(a) for a in weight] for weight in exact_weights(v)]
                                    for v in (Q(0),T0)],
            primary='single exact rational radial chart; binary world evaluation is a numerical observation')


def floating_shared(net,records):
    """The exact donor is primary. Bound coefficient-conversion error and all radial derivatives
    needed by the actual metric operator; evaluation roundoff is reported separately."""

    from r858_shared_paid_Fourier_meridian_jets import validate_modes,controls,endpoint,difference
    validate_modes(net,records)
    shp=net['coefficients'].shape
    shared=np.zeros((shp[0],3,shp[2]+1,shp[3]),complex)
    err=np.zeros((2,4,4),float)
    for row in records:
        k,j=row['mode'],row['component'];bound=np.zeros(4);old_right=None
        for i,orig in enumerate(row['coefficients']):
            base=[unpair(z) for z in orig];h=lit(net['points'][i+1])-lit(net['points'][i])
            left=endpoint(base,h,False);right=endpoint(base,h,True)
            if old_right is not None and old_right!=left:raise ValueError('unshared donor jet')
            old_right=right
            for pos,values in [(i,left),(i+1,right)]:
                view=shared[k,:,pos,j].imag if row['imaginary'] else shared[k,:,pos,j].real
                view[:]=[float(x) for x in values]
            c=controls([lit(float(x)) for x in left],[lit(float(x)) for x in right],h)
            delta=[x-y for x,y in zip(c,base,strict=True)]
            for n in range(4):
                bound[n]=max(bound[n],np.nextafter(float(max(map(abs,difference(delta,h,n)))),np.inf))
        err[j]+=np.nextafter((1 if k==0 else 2)*bound[:,None]*np.array([1,k,k*k,k**3])[None,:],np.inf)
        err[j]=np.nextafter(err[j],np.inf)
    return np.asarray(net['points']),shared,err


HERMITE=((1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,.5,-1.5,1.5,-.5),
         (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,.5,-1,.5))


@lru_cache(maxsize=4096)
def exact_weights(v):
    """Taylor coefficients w_i^(j)(v)/j! of each cardinal Hermite function."""
    u=v/T0
    return tuple(tuple(T0**(i%3-j)*sum((lit(a)*comb(k,j)*u**(k-j)
                 for k,a in enumerate(poly) if k>=j),Q(0)) for j in range(6))
                 for i,poly in enumerate(HERMITE))


class CanonicalWorld:
    def __init__(self,knots,coefficients,collar,degree,design_degree):
        self.knots=np.asarray(knots);self.c=np.asarray(coefficients)
        self.tail=collar;self.degree=tuple(degree);self.dd=design_degree
        self.cut=float(T0);self.T=.75;self.I=.60
        puncture=collar.axis_derivatives(T0)
        self.hard_right=tuple(tuple(v[:3]) for v in puncture)

    def at_physical_knot(self,v):
        if v in self.knots[1:] or v in (.025,.63,.74,.78):return True
        if .63<v<1:
            angle=-np.log((1-v)/(1-self.cut))/np.log(2.)
            return any(abs((angle-a)/1.3)==1 for a in range(self.degree[2]+1))
        return False

    @lru_cache(maxsize=512)
    def radial_controls(self,i,component):
        h=self.knots[i+1]-self.knots[i]
        v,w,a=self.c[:,:,i,component].T;z,u,b=self.c[:,:,i+1,component].T
        return np.stack((v,v+h*w/5,v+2*h*w/5+h*h*a/20,z-2*h*u/5+h*h*b/20,z-h*u/5,z),axis=1)

    def modal(self,v,s,i,component):
        a,b=self.knots[i:i+2];q=(v-a)/(b-a)
        # Compute the ordinary mixed derivatives of the finite polynomial once.
        # Composition with both variable jets includes all angle/time variations.
        from math import factorial
        vv=constant(v);ss=np.asarray(s.value,float);h=b-a
        d=(vv-a)/h;c=self.radial_controls(i,component);k=np.arange(len(c))
        phase=np.exp(1j*k.reshape((-1,)+(1,)*ss.ndim)*ss)
        vp=Jet(coefficients={a:b for a,b in v.c.items() if a!=(0,0,0)});sp=Jet(coefficients={a:b for a,b in s.c.items() if a!=(0,0,0)});powers_v=[Jet(1.)];powers_s=[Jet(1.)]
        for _ in range(5):
            powers_v.append(powers_v[-1]*vp);powers_s.append(powers_s[-1]*sp)
        out=Jet(0.);w=np.r_[1.,np.full(len(k)-1,2.)]
        for m in range(6):
            z=c.copy()
            while z.shape[1]>1:z=(1.-d)*z[:,:-1]+d*z[:,1:]
            if m<=2 and vv in (a,b):z=self.c[:,m,(i if vv==a else i+1),component,None]
            for n in range(6-m):
                if not powers_v[m].c or not powers_s[n].c:continue
                weights=(w*z[:,0]*(1j*k)**n).reshape((-1,)+(1,)*ss.ndim)
                coefficient=np.real(np.sum(weights*phase,axis=0))/(factorial(m)*factorial(n))
                out=out+powers_v[m]*powers_s[n]*coefficient
            if m!=5:c=(c.shape[1]-1)*np.diff(c,axis=1)/h
        return out

    def direction(self,v,s,side='right'):
        g=self.T+self.I*v*(1-step(v/.025,side))
        sn,cs=s.sincos();s3,c3=(3*s).sincos()
        x=g*cs-g**3/3*c3;y=g*sn+g**3/3*s3
        n=(x*x+y*y).sqrt()
        return x/n,y/n

    @lru_cache(maxsize=8192)
    def central_right_taylor(self,v0):
        weight=exact_weights(v0)[3:]
        return tuple(tuple(sum((h[j]*v for h,v in zip(weight,row,strict=True)),Q(0))
                           for j in range(6)) for row in self.hard_right)

    def base(self,v,s,side='right'):
        value=constant(v);T=self.T;I=self.I
        nx,ny=self.direction(v,s,side)
        if value>self.cut or (value==self.cut and side=='right'):
            return (*self.tail.axial(v,side),nx,ny)
        i=max(0,min(len(self.knots)-2,int(np.searchsorted(self.knots,value,side=side)-1)))
        _,c4=(4*s).sincos();_,c2=(2*s).sincos()
        r=(T*T+T**6/9-2*T**4/3*c4).sqrt()
        rt=(T+T**5/3-4*T**3/3*c4)/r
        rtt=(1+5*T**4/3-4*T*T*c4-rt*rt)/r
        rho=(r,I*rt,I*I*rtt);z=(T*T*c2,2*T*I*c2,2*I*I*c2)
        offset=v-value
        weight=[power_poly([float(a) for a in row],offset) for row in exact_weights(lit(value))[:3]]
        right_r,right_z=[power_poly([float(a) for a in row],offset)
                         for row in self.central_right_taylor(lit(value))]
        return (sum((x*p for x,p in zip(weight,rho,strict=True)),right_r)+self.modal(v,s,i,0),
                sum((x*p for x,p in zip(weight,z,strict=True)),right_z)+self.modal(v,s,i,1),nx,ny)

    def basis(self,v,side='right'):
        k,j,n=self.degree;d=1-v
        if constant(v)>self.cut or (constant(v)==self.cut and side=='right'):cut=64*v**3*d**3*(d/(1-self.cut))**7
        else:cut=64*v**3*d**3*(1+step((v-.74)/(self.cut-.74),side)*((d/(1-self.cut))**7-1))
        p=Cpoly(v,k)
        if constant(v)<.63 or (constant(v)==.63 and side=='left') or constant(v)==1:
            return [cut*z for z in p]+[Jet(0.)]*(2+(n+1)*(1+k//3))
        switch=step((v-.63)/(.78-.63),side);angle=-(d/(1-self.cut)).log()/np.log(2.)
        sn,cs=(2*np.pi*angle).sincos();p.extend((switch*cs,switch*sn))
        for a in range(n+1):
            y=(angle-a)/1.3
            for j0 in range(1+k//3):
                t=constant(y)
                inside=abs(t)<1 or (t==-1 and side=='right') or (t==1 and side=='left')
                p.append(switch*(1-y*y)**3*y**j0 if inside else Jet(0.))
        return [cut*z for z in p]

    def field(self,v,s,q,columns=(),side='right'):
        v,s=lift(v),lift(s);q=np.asarray(q,float)
        k,j,n=self.degree;R=self.basis(v,side);D=(len(R),j+1)
        if len(q)!=2*D[0]*D[1]+2*(self.dd+1):raise ValueError('incomplete native q')
        if any(i<0 or i>=2*D[0]*D[1] for i in columns):raise ValueError('design is frozen')
        rr,z,nx,ny=self.base(v,s,side)
        angular=[(2*a*s).sincos()[1] for a in range(j+1)]
        delta=[]
        for d in range(2):
            val=Jet(0.)
            for m,row in enumerate(R):
                coeff=Jet(0.)
                for a,angular_row in enumerate(angular):
                    idx=(d*D[0]+m)*D[1]+a
                    flags=np.asarray([float(h==idx) for h in columns])
                    c=Jet(coefficients={(0,0,0):q[idx],(0,0,1):flags}) if np.any(flags) else Jet(q[idx])
                    coeff=coeff+c*angular_row
                val=val+row*coeff
            delta.append(.10*val)
        r=rr+delta[0]
        return (r*nx,r*ny,z+delta[1])
