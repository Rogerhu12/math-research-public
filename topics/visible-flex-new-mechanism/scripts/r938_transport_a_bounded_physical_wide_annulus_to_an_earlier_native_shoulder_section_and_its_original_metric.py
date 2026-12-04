"""Transport the measured wide body to an earlier physical shoulder cut, with both complete hard end jets."""
from fractions import Fraction
from math import factorial
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq
from flint import arb,arb_series,ctx
import r938_enclose_the_continuous_curvature_budget_of_one_frozen_Codazzi_potential as native
import r938_construct_nonconvex_wide_meridians_at_one_common_physical_length_from_the_two_true_hard_graphs as G
import r938_confine_the_high_angular_components_of_the_two_true_wide_rim_jets_to_short_physical_collars as tails
import r938_restore_two_open_wide_donor_collars_through_the_same_tangent_plane_on_the_selected_canal as joins
import r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims as bounded
import r938_register_one_equal_length_wide_radial_graph_through_both_complete_physical_donor_charts as marking
from r938_choose_the_inverse_radial_lapse_and_material_radius_under_two_separate_full_bernstein_gauss_cones import Profiles

def trace_table(samples,L,index,strip):
    # The native material array stores all three missing angular traces as independent observations.
    u=samples['u'];t=samples['t'];F=samples['jets'];n=len(u)
    if n%2 or not np.allclose(u,2*np.pi*np.arange(n)/n,rtol=0,atol=3e-14):
        raise ValueError('Not the registered uniform full material circle')
    if not 2<=index<len(t)-1 or not 0<L*strip<t[index]-t[index-2]:raise ValueError('Native cut lacks its full lower material collar')
    ids=np.arange(index-2,index+2)
    def four(v):
        a=np.fft.rfft(v,axis=0)/n;a[1:(-1 if n%2==0 else None)]*=2
        return a
    k=np.arange(n//2+1)
    def nodes(c,j):
        a=c*(1j*k[:,None])**j
        half=a.copy();half[1:(-1 if n%2==0 else None)]/=2
        return np.fft.irfft(n*half,n=n,axis=0)
    def hermite(value,du=None,duu=None):
        full=np.zeros(((3*n)//2+1,3),dtype=complex)
        b=four(value);full[:len(b)]=b
        if du is None:return full
        def signed(c):
            h=c.copy()/2;h[0]=c[0].real
            return np.r_[h[:0:-1].conj(),h]
        a=four(du-nodes(b,1))
        h=signed(a);freq=np.arange(-k[-1],k[-1]+1)
        full[n+freq]+=h/(1j*n)
        if duu is not None:
            d=four(duu-nodes(b,2)-2*nodes(a,1))
            full[:len(d)]+=d/n**2
            full[n+freq]-=signed(d)/n**2
        return full
    C=np.stack([np.stack((hermite(z[0],z[2],z[5]),hermite(z[1],z[4]),hermite(z[3]))) for z in F[ids]])
    lower=joins.Collar(t[ids],C,L,t[index]-L*strip,0)
    f=lower(np.full(n,strip),u)
    scales=np.asarray([1,L,1,L*L,L,1])[:,None,None]
    delta=np.max(abs(f-F[index]*scales),axis=(1,2))
    return lower,delta

def components(F,phi):
    return bounded.cylindrical(F,phi)[0]

class World(G.World):
    """The data for the released strip and original annulus enter only through a fit of one radial graph."""
    def __init__(self,P,Q,options):
        self.P=P;self.Q=Q;self.options=options
        base=G.World(P,Q,G.Bump(.055,0.),False,None,14,end_width=options['end_width'])
        self.base_profile=tails.Localized(tails.Spectrum(base,options['boundary_spectrum']),options['end_degree'],
                                         options['end_tail_width'],1.)
        self.B=self.base_profile.B;self.end_width=base.end_width
        nodes=np.asarray(options['shape_breaks']);t=np.r_[np.zeros(5),nodes,np.ones(5)];n=len(t)-6
        if nodes[0]!=0 or nodes[-1]!=1 or not np.all(np.diff(nodes)>0):raise ValueError('Invalid physical span partition')
        self.spline=BSpline(t,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.degree=options['shape_degree'];self.frequency=2*np.arange(self.degree+1)
        self.nr=n-6;self.size=self.nr*len(self.frequency);self.coef=np.zeros(self.size)
    def basis_columns(self,x,u):
        B=[self.spline(x,nu=j) for j in range(3)]
        V=[self.frequency[:,None]**j*np.cos(self.frequency[:,None]*u+j*np.pi/2) for j in range(3)]
        return np.stack([np.einsum('ni,kn->nik',B[i],V[j]).reshape(len(x),self.size)
                         for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
    def data(self,u):
        return self.base_profile.data(u)
    def natural(self,x,u):
        d=self.data(u);co=d['co'];a=d['amp']
        J=[np.einsum('ni,ijn->jn',self.base_profile.base(x,j),co)+self.B(x,j)*a for j in range(3)]
        r=np.stack((J[0][0],J[1][0],J[0][1],J[2][0],J[1][1],2*J[0][2]))
        z=d['Z'];h=d['D'];zeros=np.zeros_like(x)
        Z=np.stack((z[0]+x*h[0],h[0],z[1]+x*h[1],zeros,h[1],2*(z[2]+x*h[2])))
        return r,Z
    def evaluated(self,x,u,c=None,derivatives=False):
        c=self.coef if c is None else c
        r,z=self.natural(x,u);cols=self.basis_columns(x,u)
        r+=cols@c
        e=np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)));a=np.column_stack((-e[:,1],e[:,0],e[:,2]))
        f=bounded.cartesian(r,e,a);f[:,:,2]=z
        if derivatives:return f,bounded.cartesian(cols.transpose(2,0,1),e,a)
        return f
    def tensor(self,x,u,c=None,derivatives=False):
        # Keep angular inverse data only once for a repeated native layout.
        fields=[];columns=[]
        for v in x:
            z=self.evaluated(np.full(len(u),v),u,c,derivatives)
            if derivatives:
                f,b=z;fields.append(f);columns.append(b)
            else:fields.append(z)
        F=np.stack(fields,axis=1)
        return (F,np.stack(columns,axis=2)) if derivatives else F
    def clear(self):
        for obj in (self.base_profile,self.base_profile.seed,self.P,self.Q):obj.cache.clear()
    def initialize(self,parent):
        ix=np.unique(np.r_[np.arange(0,len(parent['x']),4),len(parent['x'])-1]);iu=np.arange(0,len(parent['phi']),4)
        x,u=parent['x'][ix],parent['phi'][iu];target=parent['six'][:,ix][:,:,iu]
        R=np.stack([components(target[:,j],u) for j in range(len(x))],axis=1)
        # Angular and radial cell weights compensate for the intentionally clustered held layout.
        wx=np.diff(np.r_[0,(x[1:]+x[:-1])/2,1]);wu=(np.roll(u,-1)-np.roll(u,1))%(2*np.pi)/2
        w=np.sqrt(wx[:,None]*wu[None,:]);lhs=[];rhs=[]
        for j,station in enumerate(x):
            xx=np.full(len(u),station);base,_=self.natural(xx,u);col=self.basis_columns(xx,u)
            for i,a in enumerate(self.options['fit_weights']):
                lhs.append(a*w[j,:,None]*col[i]);rhs.append(a*w[j]*(R[i,j]-base[i]))
        scale=self.options['ridge'];lhs.append(scale*np.eye(self.size));rhs.append(np.zeros(self.size))
        self.coef=lstsq(np.vstack(lhs),np.concatenate(rhs),lapack_driver='gelsy')[0]
        return dict(rows=sum(len(a) for a in rhs),columns=self.size,norm=float(np.linalg.norm(self.coef)),previous_position_queries=0)

class Edges:
    def __init__(self,controls,t0,L,S,cut):
        self.mer=native.ExactMeridian(*controls)
        self.t0=t0;self.L=L;self.S=S;self.cut=cut;self.cache={}
    def original(self,s):
        mer=self.mer
        def jet(i,a,h):
            d=mer.ds[i];q=native.aq
            y=arb_series([(a-q(mer.joins[i]))/q(d*mer.T),h/q(d*mer.T)],prec=8)
            z=y*0
            for c in reversed(mer.prims[i]):z=z*y+q(c)
            A=(d.numerator*z/d.denominator+q(mer.sums[i]))*q(mer.peak/mer.unit)
            gate=(y*0 if i==0 else y**4*(35+y*(-84+y*(70-20*y))) if i==1 else 1+y*0)
            return (arb(21)/100)*(A+gate*(A.sin()-A))
        if s in self.cache:return self.cache[s]
        if not 0<s<=mer.T:raise ValueError('True shoulder clock out of range')
        p=arb(1);q=native.aq
        for i,(a,b) in enumerate(zip(mer.joins,mer.joins[1:])):
            end=min(b,s)
            if a>=end:break
            for j in range(8):
                l=a+(end-a)*j/8;r=a+(end-a)*(j+1)/8;h=q(r-l)
                left=jet(i,q(l),h);allv=jet(i,q(l).union(q(r)),h)
                tail=h*abs(allv[6])/7
                p+=h*sum(left[k]/(k+1) for k in range(6))+(-tail).union(tail)
            if s<=b:
                v=jet(i,q(s),arb(1));self.cache[s]=(p,v[0],v[1]);break
        return self.cache[s]
    def jets(self,t,side):
        ar=native.aq;L=ar(Fraction(float(self.L)));S=ar(Fraction(float(self.S)));cut=ar(Fraction(float(self.cut)))
        tt=Fraction(float(t));zero=arb(0)
        if side:
            a=cut+(1-ar(tt))*L/S;p=S*a.sin();jets=[p,-L*a.cos(),-p*(L/S)**2]
        else:
            p,v,n=self.original(Fraction(self.t0)+tt*Fraction(float(self.L)))
            jets=[p,L*v,L**2*n]
        return [1/L**2,zero,zero],jets
    def read(self,t,side):
        return np.full_like(t,1/self.L**2),np.array([float(self.jets(v,side)[1][0].mid()) for v in t])
    def outside(self,lo,hi,kmax):
        ar=native.aq;L=Fraction(float(self.L));base=Fraction(self.t0);limit=base+Fraction(float(lo))*L
        cuts=sorted({base,limit,*[q for q in self.mer.joins if base<q<limit]})
        upper=max(abs(self.mer.vdd(a,b)[1]) for a,b in zip(cuts,cuts[1:]))
        # p >= 1 because the true original velocity is nonnegative on this entire native shoulder.
        K=ar(Fraction(float(kmax)));S=ar(Fraction(float(self.S)));c=ar(Fraction(float(self.cut)))
        ok=bool(upper<K);return [str(upper),ok],bool(c>0 and c+(1-ar(Fraction(float(hi))))*ar(L)/S<arb.pi() and 1/S**2<K)

def material_coordinates(world,t,u):
    A,Z=world.P.material(u);B,W=world.Q.material(u)
    length=world.Q.t-world.P.t;y=(t-world.P.t)/length
    def state(V,V1):
        c=marking.controls(V,V1,length)
        return np.stack([scale*np.einsum('ni,in->n',G.basis(y,5,i),c[:,j])/length**i
                         for i,j,scale in ((0,0,1),(1,0,1),(0,1,1),(2,0,1),(1,1,1),(0,2,2))])
    phi=state(A,B);z=state(Z,W)
    d=world.data(phi[0]);z0=marking.bivariate(d['Z'],phi);height=marking.bivariate(d['D'],phi)
    x=bounded.product(z-z0,bounded.inverse(height))
    x[0]=np.where(abs(x[0])<2e-13,0,np.where(abs(x[0]-1)<2e-13,1,x[0]))
    if np.min(x[0])<0 or np.max(x[0])>1:raise ValueError('The original material chart left the physical height strip')
    return x,phi

class Read:
    def __init__(self,world,x,u,c,material=False):
        from r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock import pull
        self.rows=[];self.basis=[];self.ts=x;self.angles=u;self.maps=[]
        for t in x:
            v=np.full_like(u,t)
            if material:
                a,b=material_coordinates(world,v,u)
                F,C=world.evaluated(a[0],b[0],c,True);F=pull(F,a,b);C=np.stack([pull(col,a,b) for col in C]);self.maps.append((a,b))
            else:F,C=world.evaluated(v,u,c,True)
            self.rows.append(F);self.basis.append(C)
        self.rows=np.stack(self.rows,axis=1)
        self.basis=np.stack(self.basis,axis=2)
        self.base=np.array(c)
    def field(self,c):
        return self.rows+np.tensordot(c-self.base,self.basis,axes=1)
    def jacobian(self):
        a,b=np.moveaxis(np.asarray(self.maps),1,0)
        return float(np.min(a[:,1]*b[:,2]-a[:,2]*b[:,1]))
