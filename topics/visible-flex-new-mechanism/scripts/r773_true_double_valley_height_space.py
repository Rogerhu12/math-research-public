"""Finite-amplitude R773 heights on the complete R745 material, including every deep cap.

The horizontal surface never changes the full-space vertical coefficients.
The stress-free reference Z is the integral of the exact material w.
Use a positive integral rule for its values and retain a one-sided bound
on the omitted infinite integral. Its analytic derivatives are w and w'.
"""
from fractions import Fraction as Q
from math import ceil
import numpy as np
from scipy.interpolate import BSpline,BPoly
from r745_three_broad_valleys import H,CUT,MID,slopes,bump,bump_prime,physical_slope_prime
from r738_negative_tail_and_macro_source import w_actual,FIRST,RATIO
from r748_single_height_development import fourier_height
from r769_paid_native_relative_curvature_rows import B,L0,RHO,RIM,bounds

A=Q(3,40);END=Q(11,50);L=END-A;MC=Q(29,200)
CUTQ={s:RIM[s]-s*RHO[s]*L0*2**(-FIRST[s]) for s in (-1,1)}


def mesh(spans,depth,split):
    if not (spans>=2 and 0<=depth<=16 and split>=1):raise ValueError('Outside the stated physical grid.')
    e={A,END,*CUTQ.values(),Q(102,1000),MC,Q(188,1000),Q(105,1000),Q(175,1000),
       CUTQ[-1]+Q(1,5000),CUTQ[1]-Q(1,5000)}
    for i in range(spans+1):e.add(A+L*i/spans)
    for base in [Q(81,1000),Q(124,1000),Q(167,1000)]:
        for c in (base,base+Q(18,1000),base+Q(24,1000),base+Q(42,1000)):
            for d in (-1,1):e.add(c+d*Q(1,5000))
    for s in (-1,1):
        for n in range(FIRST[s],depth):
            cell=L0/Q(2)**n
            for t,u,_ in bounds(cell):
                for v in (t,u):e.add(RIM[s]-s*RHO[s]*cell*v)
        e.add(RIM[s]-s*RHO[s]*L0/Q(2)**depth)
    e=sorted(e);rr={e[-1]}
    for lo,hi in zip(e,e[1:]):
        count=1 if lo==A or hi==END else split
        rr.update(lo+(hi-lo)*i/count for i in range(count))
    return tuple(sorted(rr))


def fixed_rows(radii):
    rp=np.asarray(list(map(float,radii)))
    v=np.empty_like(rp);d=np.empty_like(rp);h=np.zeros_like(rp);dh=np.zeros_like(rp)
    sides=np.full(len(rp),-1,dtype=int)
    for i,(rr,r) in enumerate(zip(radii,rp)):
        if rr<CUTQ[-1] or rr>CUTQ[1]:
            s=-1 if rr<CUTQ[-1] else 1;x=s*(RIM[s]-rr)/RHO[s]
            v[i],d[i]=w_actual(s,float(x));d[i]/=RATIO[s]
        elif MID[0]<=r<=MID[2]:
            sides[i]=int(r>MID[1]);h[i]=bump(r);dh[i]=bump_prime(r);v[i]=d[i]=0.
        else:
            v[i]=slopes(r,[0.,0.])[0];d[i]=physical_slope_prime(r,[0.,0.])
    return rp,v,d,h,dh,sides


def matter(pack,eta):
    r,v,d,h,dh,idx=pack;dtype=np.result_type(eta,v)
    w=v.astype(dtype);wp=d.astype(dtype)
    for i in (0,1):
        choose=idx==i
        val=H/(1+np.exp(-eta[i]));p=val+(1-val/H)*h[choose]
        base=np.sqrt(1-p*p);w[choose]=p/base
        wp[choose]=(1-val/H)*dh[choose]/base**3
    return w,wp


def phi_coeff(k,x):
    """Input columns use [constant,cos1,sin1,...,cosK,sinK]."""
    shape=x.shape[:-1]+(k+1,);c=np.zeros(shape,dtype=x.dtype);s=np.zeros_like(c)
    c[...,0]=x[...,0];c[...,1:]=x[...,1::2];s[...,1:]=x[...,2::2]
    return c,s


def join(r):
    t=np.clip((r-.105)/.07,0.,1.)
    return np.stack([1-t**3*(10+t*(-15+6*t)),-30*t**2*(1-t)**2/.07,
                     -60*t*(1-t)*(1-2*t)/.07**2])


def integral_weights(x):
    return (np.r_[0.,np.diff(x)]+np.r_[np.diff(x),0.])/2


class Space:
    def __init__(self,spans,k):
        self.spans=spans;self.k=k;self.r=np.linspace(float(A),float(END),spans+1)
        self.t=np.r_[[self.r[0]]*5,self.r,[self.r[-1]]*5];dim=len(self.t)-6
        # Clamped degree five, four homogeneous traces at both genuine rims, ensuring absolute first-angle moments.
        self.ids=np.arange(4,dim-4)
        eye=np.eye(dim)[:,self.ids]
        self.basis=BSpline(self.t,eye,5,extrapolate=False)
        self.names=['theta','cx','cy','center_z_minus_source','valley0_logit','valley1_logit']
        self.names+=['native_cos2','native_cos3']
        self.size=8+len(self.ids)*(2*k+1)
    def matrices(self,r):
        out=np.stack([self.basis(r,nu=i) for i in range(3)])
        return out
    def prolong(self,old,x):
        if self.k<old.k or self.spans%old.spans:raise ValueError('Non-nested body space.')
        c=np.zeros((len(old.t)-6,2*old.k+1));c[old.ids]=x[8:].reshape(len(old.ids),-1)
        bs=BSpline(old.t,c,5)
        for ri in self.r[1:-1]:
            if not np.any(np.isclose(bs.t,ri,rtol=0.,atol=2e-15)):bs=bs.insert_knot(ri)
        if len(bs.t)!=len(self.t) or np.max(abs(bs.t-self.t))>2e-15:
            raise ValueError('Unexpected exact knot insertion.')
        y=np.zeros(self.size);y[:8]=x[:8];yc=y[8:].reshape(len(self.ids),-1)
        yc[:,:2*old.k+1]=bs.c[self.ids];return y


class Prepared:
    def __init__(self,profiles,space,radii,primitive_order,source_spline=None):
        self.rq=tuple(radii);self.r=np.asarray(list(map(float,radii)))
        self.pack=fixed_rows(radii);self.space=space;self.b=space.matrices(self.r);self.chi=join(self.r)
        # The fixed negative/central seed is ONE C2 quintic representative. Independent
        # geometry grids read the same spline. Both genuine positive modes keep their true cap field.
        if source_spline is None:raise ValueError('A common paid seed spline is required on all observation grids.')
        self.mode=np.empty((2,3,len(radii)));self.mode_zeroed_uncertainty=False
        pp=source_spline
        for k,j in enumerate((2,3)):
            for i,rr in enumerate(radii):
                s=-1 if rr<MC else 1;x=s*(RIM[s]-rr)/RHO[s]
                if x<L0:
                    v=profiles.read(j,rr)[0].copy()
                    if x>Q(7,8)*L0:
                        # The raw midpoint implementation evaluates this exact matching formula.
                        # A rigorous C2 solution must carry the positive-line uncertainty here.
                        seam=RIM[s]-s*RHO[s]*L0;gap=float(rr-seam)
                        delta=pp['seam'][s,j];p=delta[0]+gap*delta[1]+.5*gap**2*delta[2]
                        pr=delta[1]+gap*delta[2];u=float(8*x/L0-7);ur=float(-8*s/(RHO[s]*L0))
                        a=u**3*(10+u*(-15+6*u));ap=30*u*u*(1-u)**2*ur
                        app=60*u*(1-u)*(1-2*u)*ur**2
                        v+=np.array([a*p,ap*p+a*pr,app*p+2*ap*pr+a*delta[2]])
                    self.mode[k,:,i]=v
                else:
                    self.mode[k,:,i]=[pp['body'][j](float(rr),nu=d) for d in range(3)]
        self.peak=np.asarray([profiles.peak[j] for j in (2,3)])
        self.cut=np.array([pp['body'][j](float(CUTQ[-1])) for j in (2,3)])/self.peak
        self.bc=space.matrices(np.array([float(CUTQ[-1])]))[0,0]
        self.base_psi=profiles.eta
        x,weight=np.polynomial.legendre.leggauss(primitive_order)
        # Material primitive uses the very same literal nodes on all calls in this grid.
        pts=[];self.qw=[];self.depth_bound=0.;self.total_z_error=0.;subdiv=12
        smoothing=[]
        for beg in [Q(81,1000),Q(124,1000),Q(167,1000)]:
            for k0 in (0,Q(18,1000),Q(24,1000),Q(42,1000)):
                smoothing.append((beg+k0-Q(1,5000),beg+k0+Q(1,5000)))
        smoothing.extend([(CUTQ[-1],CUTQ[-1]+Q(1,5000)),(CUTQ[1]-Q(1,5000),CUTQ[1])])
        for i,(l,h) in enumerate(zip(radii,radii[1:])):
            half=(h-l)/2;mid=(l+h)/2
            if l==A or h==END:
                s=-1 if l==A else 1;xi=float((h-l)/RHO[s])
                self.depth_bound+=2*float(RHO[s])*xi**4
            if l>=CUTQ[-1] and h<=CUTQ[1]:
                # Every true central slope is 56-Lipschitz, for all physical valleys.
                # A positive rule on each subinterval has error <= Lip*length^2/2.
                # The rule also integrates affine functions and squared distances exactly.
                # |w''|<=5000 on affine-A pieces, <=4e5 on a rounded turn.
                # |m''|<=|w''|+56^2. The same budget covers Z and meridional length.
                bound=500000 if any(l<b and a<h for a,b in smoothing) else 9000
                width=float(h-l)
                self.total_z_error+=min(28*width**2/subdiv,bound*width**3/(12*subdiv**2))
            else:
                side=-1 if h<=CUTQ[-1] else 1
                x0=abs(float((l-RIM[side])/RHO[side]));x1=abs(float((h-RIM[side])/RHO[side]))
                self.total_z_error+=2*float(RHO[side])*abs(x1**4-x0**4)
            qnodes=[l+(h-l)*i/subdiv+half*(1+Q.from_float(float(t)))/subdiv
                    for i in range(subdiv) for t in x]
            pts.extend(qnodes);self.qw.append(np.tile(weight,subdiv)*float(half)/subdiv)
        self.qpack=fixed_rows(pts);self.qw=np.asarray(self.qw)
    def evaluate(self,x,phi):
        sp=self.space;eta=x[4:6];w,wp=matter(self.pack,eta)
        qw,dq=matter(self.qpack,eta)
        areas=np.sum(self.qw*qw.reshape(self.qw.shape),axis=1)
        meridian_length=np.sum(self.qw*np.sqrt(1+qw.reshape(self.qw.shape)**2))
        z=np.r_[-np.cumsum(areas[::-1])[::-1],np.zeros(1,dtype=x.dtype)]
        Z=np.stack((z,w,wp));M=1+w*w;Mp=2*w*wp;c=self.chi;r=self.r;k=sp.k
        co=x[8:].reshape(len(sp.ids),2*k+1)
        cd=np.einsum('drb,bk->drk',self.b,co)
        cd[:,:,0]+=x[3]*c
        st=np.sin(x[0]);cd[:,:,1]-=st*np.stack((r*c[0],c[0]+r*c[1],2*c[1]+r*c[2]))
        # Exact amplitude markers at the true physical inner cut. Every B-spline
        # column remains free. Its primary evaluation is removed by the corresponding
        # mode; the two native amplitudes now give the two exact marked values.
        for m,j in enumerate((2,3)):
            raw=x[6+m]/self.peak[m]-(self.bc@co[:,2*j-1])/self.cut[m]/self.peak[m]
            cd[:,:,2*j-1]+=raw*self.mode[m]
        ccoeff,scoeff=phi_coeff(k,cd);d=fourier_height(phi,ccoeff,scoeff)
        u={ij:z0.copy() for ij,z0 in d.items()}
        for dr in range(3):u[dr,0]+=Z[dr,:,None]
        center=np.array([x[1],x[2],z[0]+x[3]],dtype=x.dtype)
        return dict(d=d,u=u,w=w,wp=wp,E=M,Ep=Mp,center=center,source_z=z,
                    target_length=meridian_length,source_z_deep_absolute_bound=self.depth_bound,source_z_quadrature_error_bound=self.total_z_error)


def common_profile(profiles,spans,depth,split):
    rr=[r for r in mesh(spans,depth,split)
        if RIM[-1]+RHO[-1]*L0<=r<=RIM[1]-RHO[1]*L0]
    b={};seam={};bridge={}
    for j in (2,3):
        rows=np.stack([profiles.read(j,r)[0] for r in rr])
        # Define which actual adjacent ray sets each joining Cauchy trace. The
        # independent central disagreement remains in the received source ledger.
        for ix,s in ((0,-1),(-1,1)):
            from r738_negative_tail_and_macro_source import mode_at
            r=float(rr[ix]);_,z=mode_at(profiles.negative[s,j],j,s,r)
            mul=1. if s==-1 else profiles.ratios[j]
            new=mul*np.array([-r*z[0,1],-z[0,1]-r*z[1,1],-2*z[1,1]-r*z[2,1]])/j
            seam[s,j]=new-rows[ix];rows[ix]=new
        b[j]=BPoly.from_derivatives(np.asarray(list(map(float,rr))),rows)
        left,right=profiles.join[j];bridge[j]=(np.asarray(left)-profiles.ratios[j]*np.asarray(right)).tolist()
    return dict(body=b,seam=seam,central_left_minus_scaled_right=bridge)
