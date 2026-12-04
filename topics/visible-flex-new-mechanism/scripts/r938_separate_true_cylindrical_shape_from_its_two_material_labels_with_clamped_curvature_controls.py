"""Shape at fixed world azimuth and orbit height, with two separate material labels."""
from fractions import Fraction as F
from collections import OrderedDict
import numpy as np
import r938_match_the_original_wide_rim_jets_exactly_in_an_ordered_cylindrical_annulus as rim
from scipy.interpolate import BPoly
import r938_register_the_two_wide_hard_rims_in_a_cylindrical_chart_with_controlled_azimuth_and_meridian_speed as cyl


def rational(x):return F.from_float(float(x))


class Primitives:
    """Integrate a continuous piecewise linear acceleration twice, with both end moments zero."""
    def __init__(self,knots,reserves):
        self.x=np.asarray(knots,float);self.q=list(map(rational,self.x));q=self.q
        if q[0]!=0 or q[-1]!=1 or any(b<=a for a,b in zip(q[:-1],q[1:],strict=True)):raise ValueError('Invalid curvature breakpoints')
        n=len(q);l,r=reserves;active=list(range(1,n-1))
        if l not in active or r not in active or l>=r:raise ValueError('Two ordered interior reserves required')
        self.ids=[i for i in active if i not in (l,r)]
        mass=lambda i:(q[i+1]-q[i-1])/2
        cent=lambda i:(q[i-1]+q[i]+q[i+1])/3
        self.controls=[]
        for i in self.ids:
            a=[F(0)]*n;a[i]=F(1)
            a[l]=-mass(i)*(cent(r)-cent(i))/(mass(l)*(cent(r)-cent(l)))
            a[r]=-mass(i)*(cent(i)-cent(l))/(mass(r)*(cent(r)-cent(l)))
            val=F(0);der=F(0);rows=[]
            for j,d in enumerate(np.diff(np.asarray(q,dtype=object))):
                end=val+d*der+d*d*(2*a[j]+a[j+1])/6
                rows.append([val,val+d*der/3,val+2*d*der/3+d*d*a[j]/6,end])
                der+=d*(a[j]+a[j+1])/2;val=end
            if val!=0 or der!=0 or a[0] or a[-1]:raise ArithmeticError('An exact moment or end acceleration failed')
            self.controls.append(rows)
        exact=np.transpose(np.asarray(self.controls,dtype=object),(2,1,0))
        self.exact=exact
        self.rad=BPoly(exact.astype(float),self.x,extrapolate=False)

    def at(self,x,physical_length):
        return [self.rad(x,nu=i)/physical_length**i for i in range(3)]


def channels(modes,bump=0):
    # For an even bump, cos(phi)^(2n) and sin(phi)^(2n) have a finite common cosine basis.
    from math import comb
    n=max([*modes,bump]);rows=[]
    for k in modes:
        row=[F(0)]*(n+1);row[k]=F(1);rows.append(row)
    if bump:
        full=[F(comb(2*bump,bump+k)*(1 if k==0 else 2),2**(2*bump)) for k in range(n+1)]
        rows.extend((full,[a*(-1)**k for k,a in enumerate(full)]))
    return np.asarray(rows,dtype=object)


def compose(f,a,b):
    _,s,u,ss,su,uu=f
    return np.stack((f[0],s*a[1]+u*b[1],s*a[2]+u*b[2],
        ss*a[1]**2+2*su*a[1]*b[1]+uu*b[1]**2+s*a[3]+u*b[3],
        ss*a[1]*a[2]+su*(a[1]*b[2]+a[2]*b[1])+uu*b[1]*b[2]+s*a[4]+u*b[4],
        ss*a[2]**2+2*su*a[2]*b[2]+uu*b[2]**2+s*a[5]+u*b[5]))


def identity(x,u,L):
    a=np.zeros((6,len(x),len(u)));b=np.zeros_like(a)
    a[0]=x[:,None]*L;a[1]=1.;b[0]=u[None,:];b[2]=1.
    return a,b


class Family:
    def __init__(self,knots,reserves,angular,odd,L):
        self.rad=Primitives(knots,reserves);self.ang=angular;self.af=angular.astype(float);self.odd=odd;self.L=L
        self.shape=(len(self.rad.ids),len(angular));self.n=int(np.prod(self.shape))
    def basis(self,x,phi):
        rad=self.rad.at(x,self.L)
        tr=[cyl.harmonic(phi,self.af.shape[1],self.odd,j)@self.af.T for j in range(3)]
        return np.stack([(rad[i][...,None]*tr[j][...,None,:]).reshape(*x.shape,self.n) for i,j in cyl.JETS])
    def field(self,x,phi,z):
        radial=self.rad.at(x,self.L)
        coefficients=z.reshape(self.shape)@self.af
        angular=[cyl.harmonic(phi,self.af.shape[1],self.odd,j) for j in range(3)]
        return np.stack([np.sum((radial[i]@coefficients)*angular[j],axis=-1) for i,j in cyl.JETS])

    def exact_bound(self,z,ds=0,du=0):
        if ds not in (0,1) or du not in (0,1):raise ValueError('Only the two positive coordinate derivatives are bounded here')
        a=self.rad.exact
        if ds:a=3*np.diff(a,axis=0)/np.diff(np.array(self.rad.q,dtype=object))[None,:,None]
        k=self.ang.shape[1]
        co=np.array(list(map(rational,z)),dtype=object).reshape(self.shape)@self.ang
        # Evaluate the exact angular amplitudes of each scalar Bernstein control.
        b=(a.reshape(-1,self.shape[0])@co).reshape(-1,k)
        if du:b=b*np.arange(k,dtype=object)*2
        return max(sum(abs(t) for t in row) for row in b)


class Surface:
    def __init__(self,parent,baseline,certificate,op):
        self.base=parent;self.C=np.asarray(baseline);self.L=parent.L;self.radius=parent.radius;self.lam=parent.lam
        self.cert=certificate;self.edge_cache=OrderedDict()
        self.F=[Family(op['shape_knots'],op['shape_reserves'],channels(op['shape_modes'],op['axis_bump']),False,self.L),
                Family(op['label_knots'],op['label_reserves'],channels(op['latitude_modes']),False,self.L),
                Family(op['label_knots'],op['label_reserves'],channels(op['azimuth_modes']),True,self.L)]
        sizes=[0,*np.cumsum([v.n for v in self.F])];self.parts=[slice(a,b) for a,b in zip(sizes[:-1],sizes[1:],strict=True)]
        self.n=sizes[-1];self.ref=parent.ref;self.br=parent.br;self.dyadic_source_deviation=parent.dyadic_source_deviation

    def fixed(self,a,phi,field):
        # Physical a and world phi are independent source coordinates. Flatten to
        # evaluate paired arguments without a tensor product of all radial sites.
        base=self.base;xx=a.ravel()/self.L;u=phi.ravel()
        if xx.min()<-1e-12 or xx.max()>1+1e-12:raise ValueError('Changed meridian coordinate leaves the annulus')
        xx=np.clip(xx,0.,1.)
        rd=[base.rad(xx,nu=i)/self.L**i@self.C[field] for i in range(3)]
        v=np.stack([np.sum(rd[i]*cyl.harmonic(u,self.C.shape[2],False,j),axis=-1) for i,j in cyl.JETS])
        for side in (0,1):
            ix=np.flatnonzero(xx<self.br[3] if side==0 else xx>self.br[-4])
            if not len(ix):continue
            angles,inv=np.unique(u[ix],return_inverse=True);key=(side,angles.tobytes())
            if key not in self.edge_cache:
                pieces=[rim.data(base.ports[side],angles[j:j+128],self.radius,self.lam,True)
                        for j in range(0,len(angles),128)]
                self.edge_cache[key]=np.concatenate(pieces,axis=-1)
                if len(self.edge_cache)>16:self.edge_cache.popitem(last=False)
            rows=self.edge_cache[key][field];self.edge_cache.move_to_end(key)
            k=(self.br if side==0 else 1-self.br[::-1])*self.L;sg=1-2*side
            corrections=(rows[0],rows[0]+sg*k[1]*rows[1]/5,
                rows[0]+sg*(k[1]+k[2])*rows[1]/5+k[1]*k[2]*rows[2]/20)
            rad=[base.rad(xx[ix],nu=i)/self.L**i for i in range(3)]
            for col,actual in zip((0,1,2) if side==0 else (-1,-2,-3),corrections,strict=True):
                coeff=base.fixed[field,col]
                dif=[(actual[j]-cyl.harmonic(angles,len(coeff),False,j)@coeff)[inv] for j in range(3)]
                for index,(i,j) in enumerate(cyl.JETS):v[index,ix]+=rad[i][:,col]*dif[j]
        return v.reshape((6,)+a.shape)

    def ordered(self,z):
        bound=[self.F[i].exact_bound(z[s],ds=int(i==1),du=int(i==2)) for i,s in enumerate(self.parts)]
        old_phi=rational(self.cert['azimuth']);old_eta=rational(self.cert['height_speed'])
        hb,vb,ab=bound;phi=old_phi-ab;rad=1-vb
        return dict(passed=bool(hb<1 and rad>0 and phi>0),absolute_shape_bound=str(hb),
            new_azimuth_derivative_lower=str(phi),new_latitude_derivative_lower=str(rad),
            new_height_speed_lower=str(old_eta*rad),horizontal_radius_ratio_lower=str(1-hb),
            radius_exact=str(rational(self.radius)))

    def fields(self,x,u,z,world=False):
        a0,b0=identity(np.asarray(x),np.asarray(u),self.L)
        if world:
            a,b=a0,b0
        else:
            raw=self.base.field(self.C[0],np.asarray(x),np.asarray(u),True)+self.base.true_outer(np.asarray(x),np.asarray(u),0)
            b=b0+raw+self.F[2].field(a0[0]/self.L,b0[0],z[self.parts[2]])
            d=self.F[1].field(a0[0]/self.L,b[0],z[self.parts[1]])
            a=a0+self.L*compose(d,a0,b)
        eta=self.fixed(a[0],b[0],1);gap=self.fixed(a[0],b[0],2)
        h=self.F[0].field(a[0]/self.L,b[0],z[self.parts[0]])
        M=cyl.chain(eta,*cyl.ceiling(eta[0],self.radius,self.lam))
        e=np.exp(gap[0]);dg=cyl.chain(gap,e,e,e);rho=M-dg
        r=np.exp(rho[0]);initial=cyl.chain(rho,r,r,r)
        room=-np.expm1(-dg[0]);exp=np.exp(-dg[0]);weight=cyl.chain(dg,room,exp,-exp)
        factor=cyl.multiply(h,weight);factor[0]+=1
        if factor[0].min()<=0:raise ValueError('A physical horizontal radius lost positivity')
        R=cyl.multiply(initial,factor);P=np.zeros_like(R);P[0]=b[0];P[2]=1
        power=lambda y,t:cyl.chain(y,y[0]**t,t*y[0]**(t-1),t*(t-1)*y[0]**(t-2))
        c=np.cos(P[0]);s=np.sin(P[0]);co=cyl.chain(P,c,-s,-c);si=cyl.chain(P,s,c,-s)
        outer=np.stack((cyl.multiply(R,co),cyl.multiply(R,si),cyl.multiply(eta,power(R,self.lam))),axis=-1)
        dr=cyl.multiply(initial,weight)
        slope=np.stack((cyl.multiply(dr,co),cyl.multiply(dr,si),
            self.lam*cyl.multiply(cyl.multiply(eta,power(R,self.lam-1)),dr)),axis=-1)
        X=np.stack([compose(outer[...,j],a,b) for j in range(3)],axis=-1)
        return X,dict(a=a,phi=b,eta=compose(eta,a,b),radius=compose(R,a,b),original_height=eta,
            outer=outer,shape_multiplier=slope,log_multiplier=cyl.multiply(dr,power(R,-1)),shape=h,weight=weight)

    def jets(self,x,u,z):
        X,v=self.fields(x,u,z);a=v['a'];b=v['phi'];eta=v['eta'];ss=eta[1]-eta[2]*b[1]/b[2]
        return X,dict(azimuth_u=b[2],height_s_at_fixed_azimuth=ss,height=eta[0])
