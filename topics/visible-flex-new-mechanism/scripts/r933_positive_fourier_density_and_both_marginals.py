"""Finite common-trace area density, both marginal constraints and area-compatible material controls."""
from math import comb
import numpy as np
from r933_two_positive_area_inverses_and_physical_pullback import Coordinates


def derivative(c,h):
    return (np.arange(1,len(c))[:,None]*c[1:]/h if len(c)>1 else np.zeros_like(c[:1]))


def antiderivative(c,h):
    z=np.zeros((len(c)+1,c.shape[-1]),dtype=complex)
    z[1:]=c*(h/np.arange(1,len(c)+1))[:,None]
    return z


def pad(c,rad,ang):
    d=(ang-c.shape[1])//2
    z=np.zeros((rad,ang),complex);z[:len(c),d:d+c.shape[1]]=c
    return z


def plus(a,b):
    r=max(len(a),len(b));k=max(a.shape[1],b.shape[1])
    return pad(a,r,k)+pad(b,r,k)


def prod(a,b):
    out=np.zeros((len(a)+len(b)-1,a.shape[1]+b.shape[1]-1),complex)
    for j,row in enumerate(a):
        for i,other in enumerate(b):out[i+j]+=np.convolve(row,other)
    return out


def reparam(c,a,b):
    out=np.zeros_like(c)
    for j in range(len(c)):
        for i in range(j+1):out[i]+=c[j]*comb(j,i)*a**(j-i)*b**i
    return out


def power_to_bernstein(c):
    n=len(c)-1;out=np.zeros_like(c)
    for i in range(n+1):
        for j in range(i+1):out[i]+=c[j]*comb(i,j)/comb(n,j)
    return out


class Field:
    def __init__(self,cuts,parts):
        self.cuts=np.asarray(cuts,float);self.parts=parts
        self.m=parts[0].shape[1]//2
        if self.cuts[0]!=0 or self.cuts[-1]!=1 or np.any(np.diff(self.cuts)<=0) or len(parts)+1!=len(cuts):
            raise ValueError('invalid area partition')
        self.ks=np.arange(-self.m,self.m+1);self.tables=[[],[],[]];self.integrals=[]
        prefix=np.zeros(2*self.m+1,complex)
        for a,b,c in zip(self.cuts[:-1],self.cuts[1:],parts,strict=True):
            if c.shape[1]!=len(prefix) or not np.isfinite(c).all():raise ValueError('inconsistent angular field')
            h=b-a;first=derivative(c,h);self.tables[0].append(c);self.tables[1].append(first)
            self.tables[2].append(derivative(first,h))
            u=antiderivative(c,h);u[0]=prefix;self.integrals.append(u);prefix=np.sum(u,axis=0)
        if not np.isfinite(prefix).all():raise ArithmeticError('nonfinite column integral')
        self.column=prefix.copy()

    def invert_primitive_at_angles(self,p,target):
        trig=np.exp(np.outer(p,1j*self.ks))
        lo=np.zeros(len(p),int);hi=np.full(len(p),len(self.parts),int)
        for _ in range((len(self.parts)+1).bit_length()):
            active=hi-lo>1
            if not np.any(active):break
            mid=(lo+hi)//2
            at=np.asarray([self.integrals[i][0] for i in mid])
            v=np.sum(at*trig,axis=1).real
            right=(v<=target)&active
            lo=np.where(right,mid,lo);hi=np.where(active&~right,mid,hi)
        result=np.empty(len(p))
        for i in np.unique(lo):
            mask=lo==i;a,b=self.cuts[i:i+2]
            poly=(self.integrals[i]@trig[mask].T).real
            wanted=target[mask];left=np.zeros_like(wanted);right=np.ones_like(wanted)
            for _ in range(50):
                middle=.5*(left+right);value=poly[-1].copy()
                for row in poly[-2::-1]:value=value*middle+row
                if not np.isfinite(value).all():raise ArithmeticError('nonfinite positive primitive')
                take=value<=wanted
                left=np.where(take,middle,left);right=np.where(take,right,middle)
            result[mask]=a+(b-a)*(.5*(left+right))
        return result

    def coefficients(self,t,order=0,primitive=False):
        shape=np.asarray(t).shape;v=np.asarray(t,float).ravel()
        if np.any((v<0)|(v>1)) or not np.isfinite(v).all():raise ValueError('outer material label')
        pos=np.clip(np.searchsorted(self.cuts,v,side='right')-1,0,len(self.parts)-1)
        z=(v-self.cuts[pos])/(self.cuts[pos+1]-self.cuts[pos]);out=np.zeros((len(v),len(self.ks)),complex)
        tables=self.integrals if primitive else self.tables[order]
        for i in np.unique(pos):
            mask=pos==i;value=np.zeros((np.count_nonzero(mask),len(self.ks)),complex)
            for row in tables[i][::-1]:value=value*z[mask,None]+row
            out[mask]=value
        return out.reshape(*shape,len(self.ks))

    def evaluate(self,t,p,rt=0,rp=0,primitive=False,angular=False):
        t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        c=self.coefficients(t,rt,primitive);k=self.ks;ik=1j*k;phase=p[...,None]*ik
        if angular:
            nz=k!=0
            return np.real(np.sum(c[...,nz]*np.expm1(phase[...,nz])/ik[nz],axis=-1))
        return np.real(np.sum(c*(ik**rp)*np.exp(phase),axis=-1))

    def value(self,t,p,rt=0,rp=0):return self.evaluate(t,p,rt,rp)
    def primitive(self,t,p,rp=0):return self.evaluate(t,p,0,rp,True)
    def angular_primitive(self,t,p,rt=0):return self.evaluate(t,p,rt,0,False,True)
    def row(self,t,rt=0):return np.real(self.coefficients(t,rt)[...,self.m])

    def refine(self,cuts):
        parts=[]
        for a,b in zip(cuts[:-1],cuts[1:],strict=True):
            i=np.clip(np.searchsorted(self.cuts,(a+b)/2)-1,0,len(self.parts)-1)
            if a<self.cuts[i] or b>self.cuts[i+1]:raise ValueError('requested genuine subdivision')
            h=self.cuts[i+1]-self.cuts[i]
            parts.append(reparam(self.parts[i],(a-self.cuts[i])/h,(b-a)/h))
        return Field(cuts,parts)


def h_basis(a,b,left,right):
    h=b-a
    # One actual common array per knot contains the value and first two derivatives.
    # The endpoint Hermite relations, not separately rounded neighboring coefficients, define the ideal spline.
    L0,L1,L2=left;R0,R1,R2=right
    c=np.stack((L0,h*L1,h*h*L2/2))
    v=R0-np.sum(c,axis=0);d=h*R1-c[1]-2*c[2];dd=h*h*R2-2*c[2]
    return np.concatenate((c,np.stack((10*v-4*d+dd/2,-15*v+7*d-dd,6*v-3*d+dd/2))))


def frequencies(values,modes):
    a=np.fft.fft(values,axis=-1)/values.shape[-1]
    return a[...,np.arange(-modes,modes+1)%values.shape[-1]]


def fit(world,cuts,modes,count,delta,offset=0.):
    if count<=2*modes or delta<=0:raise ValueError('incomplete positive density fit')
    p=2*np.pi*(np.arange(count)+offset)/count
    Y=world.raw(cuts[:,None],p[None,:])
    a,b,c,d=Y[...,1,:],Y[...,2,:],Y[...,3,:],Y[...,4,:]
    n=np.cross(a,b);nu=np.linalg.norm(n,axis=-1)
    dm=np.sum(n*(np.cross(c,b)+np.cross(a,d)),axis=-1)/nu
    if not np.isfinite(nu).all() or np.min(nu)<=delta:raise ArithmeticError('true nodes below the proposed floor')
    h=np.sqrt(nu-delta);hx=dm/(2*h)
    shifts=np.exp(-1j*np.arange(-modes,modes+1)*2*np.pi*offset/count)
    h=frequencies(h,modes)*shifts;hx=frequencies(hx,modes)*shifts
    cube=np.cbrt(2.);r1=-.78*cube;r2=2*39**2*(-.02*cube/6+.315/cube)
    for i,val,der in ((0,.78*.825,0.),(-1,-.80*r1,-r1*r1-.80*r2)):
        if val<=delta:raise ArithmeticError('floor above prescribed physical boundary density')
        h[i]=0.;hx[i]=0.;h[i,modes]=np.sqrt(val-delta);hx[i,modes]=der/(2*h[i,modes].real)
    hxx=np.gradient(hx,cuts,axis=0,edge_order=2)
    jets=np.stack((h,hx,hxx),axis=1)
    jets[:,:,modes]=jets[:,:,modes].real
    for j in range(1,modes+1):
        v=.5*(jets[:,:,modes+j]+np.conj(jets[:,:,modes-j]))
        jets[:,:,modes+j]=v;jets[:,:,modes-j]=np.conj(v)
    parts=[]
    for i,(a,b) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        c=h_basis(a,b,jets[i],jets[i+1]);v=prod(c,c);v[0,2*modes]+=delta;parts.append(v)
    N=Field(cuts,parts)
    return N,dict(knots=cuts,common_square_root_jets=jets,delta=delta,raw_node_area=nu,raw_node_area_x=dm,
                  fit_at_shared_nodes=N.value(cuts[:,None],p[None,:]),exact_boundary_formula='R933 section 3',ideal_common_fourier_data='stored conjugate pairs; prescribed two real endpoint constants evaluated algebraically')


def margin(n):
    lo=np.inf
    for part in n.parts:
        a=power_to_bernstein(part);center=a[:,n.m].real
        lower=center-np.sum(abs(a[:,:n.m]),axis=1)-np.sum(abs(a[:,n.m+1:]),axis=1)
        if not np.isfinite(lower).all():raise ArithmeticError('nonfinite polynomial density floor')
        lo=min(lo,float(np.min(lower)))
    return lo


def mass_selector(m,epsilon):
    f=np.array([0.,0.,0.,10.,-15.,6.],complex)[:,None];parts=[]
    for a,b,u in zip(m.cuts[:-1],m.cuts[1:],m.parts,strict=True):
        if b<=epsilon:chi=reparam(f,a/epsilon,(b-a)/epsilon)
        elif a>=1-epsilon:chi=reparam(f,(1-a)/epsilon,-(b-a)/epsilon)
        else:chi=np.ones((1,1),complex)
        parts.append(prod(u,chi))
    v=Field(m.cuts,parts);mass=v.column[0].real
    if mass<=0:raise ArithmeticError('interior redistribution has zero mass')
    return Field(m.cuts,[u/mass for u in parts]),m.column[0].real-mass


def free_density(labels,q,a,b):
    from numpy.polynomial import Chebyshev,Polynomial
    bands=max([abs(int(k)) for k,j in labels]+[0])
    free=np.zeros((1,2*bands+1),complex)
    z=Polynomial([a,b-a]);one=Polynomial([1.])
    shell=(z*(one-z))**4
    for (k,j),v in zip(labels,q,strict=True):
        if not v:continue
        cp=Chebyshev.basis(j).convert(kind=Polynomial)
        # Unit radial primitive has zero value and three vanishing derivatives on both hard edges.
        poly=(shell*cp(2*z-one)).deriv()/(b-a)
        c=np.zeros((len(poly.coef),2*bands+1),complex)
        c[:,bands+abs(k)]=v*poly.coef*(.5 if k>0 else -.5j)
        c[:,bands-abs(k)]=np.conj(c[:,bands+abs(k)])
        free=plus(free,c)
    return free


def construct(nu,frozen_mass,control_labels,control,twist,delta,epsilon):
    if any(k==0 or j<0 for k,j in control_labels):raise ValueError('nonzero angular mode required')
    if not 0<epsilon<.5 or len(control)!=len(control_labels):raise ValueError('invalid normalized density controls')
    cuts=np.unique(np.r_[nu.cuts,frozen_mass.cuts if frozen_mass else [],epsilon,1-epsilon])
    U=nu.refine(cuts);D=U.m
    m=(frozen_mass.refine(cuts) if frozen_mass else Field(cuts,[v[:,D:D+1] for v in U.parts]))
    A=m.column[0].real;du=U.column[D].real-A
    w,lost=mass_selector(m,epsilon)
    if frozen_mass is not None:
        if U.column[D].real<=lost:raise ArithmeticError('fixed radial area adjustment is not positive')
        m=Field(cuts,[plus(a,du*c) for a,c in zip(m.parts,w.parts,strict=True)])
        w,lost=mass_selector(m,epsilon)
    Ct=U.column.copy();Ct[D]=0.
    pieces=[];free_sup=0.
    for a,b,r,p in zip(cuts[:-1],cuts[1:],m.parts,w.parts,strict=True):
        z=free_density(control_labels,control,a,b)
        free_sup=max(free_sup,float(np.max(np.sum(abs(power_to_bernstein(z)),axis=1))))
        pieces.append(plus(plus(r,p*Ct[None,:]),z))
    N=Field(cuts,pieces);lo=margin(N)
    count=max(128,16*D+16);p=2*np.pi*np.arange(count)/count
    read=(np.exp(np.outer(1j*p,U.ks))@U.column).real
    column_floor=max(delta,float(np.min(read)-np.pi/count*np.sum(np.abs(U.column*U.ks))))
    if column_floor>lost:
        ml=max(delta,margin(m)) if frozen_mass is None else margin(m)
        if frozen_mass is not None:
            old=frozen_mass.column[0].real
            _,old_lost=mass_selector(frozen_mass.refine(cuts),epsilon)
            ml=max(ml,delta*min(1.,(old+du-old_lost)/(old-old_lost)))
        mass=m.column[0].real
        lo=max(lo,ml*min(1.,(column_floor-lost)/(mass-lost))-free_sup)
    if not np.isfinite(lo) or lo<=0:raise ArithmeticError('positive full density floor unresolved')
    nc=np.pad(N.column,((max(0,D-N.m),max(0,D-N.m))))
    uc=np.pad(U.column,((max(0,N.m-D),max(0,N.m-D))))
    receipt=dict(nu_floor=float(delta),positive_n_floor=lo,surrogate_area_difference=float(du),
                 boundary_window=epsilon,column_floor=column_floor,lost_mass=lost,free_sup=free_sup,marginal_roundoff=float(np.max(abs(nc-uc))),
                 directed_conversion_certified=False)
    return Coordinates(U,N,twist,receipt),m,receipt
