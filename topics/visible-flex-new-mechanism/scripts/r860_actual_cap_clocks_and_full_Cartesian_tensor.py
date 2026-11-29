"""R860. Transport the full vertical-plane graph into the two true material cap charts.

The projected material surface is represented by shared Cartesian nodal values and its
two radial derivatives. Its two boundary spectra are analytical. Interior data are new
paid units, and comparisons with their source graph keep a separate scientific identity.
"""
import numpy as np
from r860_all_angle_plane_meridians import T, RB, SIM, CUT, RE, ZTOP
from r860_full_circle_clock_widths import certified_widths

T0=.82
RATE=.60
RATE_OUT=SIM*CUT/(1-T0)
WORLD_ID='R860-exact-clock-moments-two-cap-radial-traces-Cartesian-v1'


class Jet:
    """Value and two ordinary derivatives of one real parameter, with broadcasting."""
    __array_priority__=1000
    def __init__(self,x,d=0.,dd=0.):
        self.x,self.d,self.dd=map(np.asarray,(x,d,dd))
    def __add__(self,b):
        b=jet(b)
        return Jet(self.x+b.x,self.d+b.d,self.dd+b.dd)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.x,-self.d,-self.dd)
    def __sub__(self,b):
        return self+(-jet(b))
    def __rsub__(self,b):
        return jet(b)-self
    def __mul__(self,b):
        b=jet(b)
        return Jet(self.x*b.x,self.d*b.x+self.x*b.d,
                   self.dd*b.x+2*self.d*b.d+self.x*b.dd)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=jet(b)
        if np.any(b.x==0):
            raise ValueError('zero denominator in material chart')
        return self*Jet(1/b.x,-b.d/b.x**2,2*b.d**2/b.x**3-b.dd/b.x**2)
    def __rtruediv__(self,b):
        return jet(b)/self
    def __pow__(self,k):
        if type(k) is not int or k<0:
            raise ValueError('nonnegative integer power expected')
        if k==0:return Jet(1.)
        a,b=self,Jet(1.)
        while k:
            if k%2:b=b*a
            k//=2
            if k:a=a*a
        return b


def jet(a):
    return a if isinstance(a,Jet) else Jet(a)


def select(c,a,b):
    a,b=jet(a),jet(b)
    return Jet(*(np.where(c,x,y) for x,y in zip((a.x,a.d,a.dd),(b.x,b.d,b.dd))))


def component(a,fn):
    return Jet(*(fn(v) for v in (a.x,a.d,a.dd)))


def dot(a,b):
    return component(component(a,np.conj)*b,np.real)


def cross(a,b):
    return np.imag(np.conj(a)*b)


def positive_root(a):
    if np.any(a.x<=0):
        raise ValueError('nonpositive projected material denominator')
    r=np.sqrt(a.x);d=a.d/(2*r)
    return Jet(r,d,(a.dd-2*d*d)/(2*r))


def mode(a,k):
    v=np.exp((1j*k)*a.x)
    return Jet(v,1j*k*a.d*v,(1j*k*a.dd-(k*a.d)**2)*v)


def clip01(a):
    return select(a.x<0,0.,select(a.x>1,1.,a))


def step(a):
    u=clip01(a)
    return u**3*(10+u*(-15+6*u))


def plane(v):
    u=T*mode(v,1)-(T**3/3)*mode(v,-3)
    ur=mode(v,1)-T**2*mode(v,-3)
    speed=positive_root(dot(ur,ur));xi=ur/speed
    along=dot(u,xi)
    disc=RE**2-dot(u,u)
    D=disc/(positive_root(along**2+disc)+along)
    return u,D*xi,D,speed,ur


def outer_angle(v):
    j=Jet(v,1.)
    u,B,_,_,_=plane(j);end=u+B
    val=v+np.angle(end.x*np.exp(-1j*v))
    der=cross(end.x,end.d)/np.abs(end.x)**2
    if np.any(der<=0):
        raise ValueError('true outer circle loses positive angle')
    return val,der


def outer_inverse(phi):
    lo=phi-np.pi
    hi=phi+np.pi
    v=np.array(phi,dtype=float)
    for _ in range(54):
        w,wp=outer_angle(v);delta=w-phi
        done=abs(delta)<2e-14
        if done.all():break
        lo=np.where(delta<0,v,lo);hi=np.where(delta>0,v,hi)
        trial=v-delta/wp
        v=np.where(done,v,np.where((lo<trial)&(trial<hi),trial,(hi+lo)/2))
    err=np.max(abs(outer_angle(v)[0]-phi))
    if err>5e-13:raise ArithmeticError('outer cap material inverse was not resolved')
    return v,float(err)


def clock_trace(v,j,phi):
    u,B,_,_,ur=plane(Jet(v,1.))
    y=u+j*B
    if j==0:
        rate=RATE*T0
        first=rate*ur.x
        second=-2*T*rate**2*np.exp(-3j*v)
    else:
        first=T0*RATE_OUT*np.exp(1j*phi)
        second=np.zeros_like(first)
    jac=cross(B.x,y.d)
    if np.any(jac<=0):
        raise ValueError('nonpositive actual plane chart at an end')
    def solve(h):
        return cross(h,y.d)/jac,cross(B.x,h)/jac
    b,dv=solve(first)
    c,dvv=solve(second-2*B.d*b*dv-y.dd*dv**2)
    if np.any(b<=0):
        raise ValueError('the radial material clock reverses at a cap')
    return b,c,dv/b,(dvv-(dv/b)*c)/b**2


def cutoff_mass(u,order):
    u=clip01(u)
    if order==0:
        return u-u**4*(2.5+u*(-3+u))
    return u**2/2-u**5*(2+u*(-2.5+(6/7)*u))


def coordinates(t,phi,widths):
    phi=np.asarray(phi)
    vo,err=outer_inverse(phi)
    bi,ci,vi,vii=clock_trace(phi,0,phi)
    bo,co,vf,vff=clock_trace(vo,1,phi)
    h,k=widths["clock"],widths["angle"]
    bulk=(1-(h/2)*(bi+bo)-(h*h/7)*(ci-co))/(1-h)
    if min(np.min(bulk),np.min(bi-h*abs(ci)),np.min(bo-h*abs(co)))<=0:
        raise ValueError('the literal material clock positivity margin failed')
    y=t/T0
    inner=y/h;outer=(1-y)/h
    x=(bulk*y+h*(bi-bulk)*cutoff_mass(inner,0)+h*h*ci*cutoff_mass(inner,1)
       +h*(bo-bulk)*(.5-cutoff_mass(outer,0))-h*h*co*(1/7-cutoff_mass(outer,1)))
    v=(phi+step(x)*(vo-phi)
       +(x*vi+(x**2/2)*vii)*(1-step(x/k))
       +((x-1)*vf+((x-1)**2/2)*vff)*(1-step((1-x)/k)))
    return x,v,err


def endpoint(v,j,mother):
    u,B,D,speed,ur=plane(v)
    c=component(mode(v,2),np.real)
    if j==0:
        grad=2*T*mode(v,-1)/(1-T**2)
        urr=-2*T*mode(v,-3)
        return T**2*c, (2*T*c/speed)*D, ((2*c-dot(grad,urr))/speed**2)*(D**2)
    end=u+B
    unit=ur/speed
    dr=dot(end,unit)/RE
    v0,v1,total=np.asarray(mother)[-3:]
    return Jet(ZTOP-SIM*total),v0*dr*D,((-v1/SIM)*(dr**2)+v0*(1-dr**2)/RE)*(D**2)


def interp5(a,b,u,h):
    x,dx,ddx=a;y,dy,ddy=b
    levels=[x,x+h*dx/5,x+2*h*dx/5+h*h*ddx/20,
            y-2*h*dy/5+h*h*ddy/20,y-h*dy/5,y]
    for n in range(5,0,-1):
        levels=[(1-u)*levels[i]+u*levels[i+1] for i in range(n)]
    return levels[0]


def graph(tensor,x,v):
    knots=tensor['x']
    cc=tensor['interior_radial_two_jets_Fourier']
    i=np.searchsorted(knots,x.x,side='right')-1
    i=np.clip(i,0,len(knots)-2)
    left=endpoint(v,0,tensor['mother']);right=endpoint(v,1,tensor['mother'])
    az=[mode(v,k) for k in range(1,len(cc))]
    def nodes(ids):
        j=np.clip(ids-1,0,len(knots)-3)
        out=[]
        for q in range(3):
            a=Jet(cc[0,q,j].real)
            for k,e in enumerate(az,1):
                a+=2*component(e*cc[k,q,j],np.real)
            out.append(select(ids==0,left[q],select(ids==len(knots)-1,right[q],a)))
        return out
    width=knots[i+1]-knots[i]
    return interp5(nodes(i),nodes(i+1),(x-knots[i])/width,width)


def source_read(tensor,t,phi,widths):
    t=Jet(np.asarray(t)[:,None],1.)
    x,v,inv=coordinates(t,np.asarray(phi)[None,:],widths)
    a,B,_,_,_=plane(v)
    u=a+x*B
    z=graph(tensor,x,v)
    f=np.stack([np.stack([getattr(u,n).real,getattr(u,n).imag,getattr(z,n)],axis=-1)
                for n in ('x','d','dd')])
    if not np.isfinite(f).all() or np.min(x.d)<=0:
        raise ValueError('nonregular purchased real material map')
    return dict(world=f,x=x.x,v=v.x,xt=x.d,outer_inverse_max=inv)


def hard_modes(n,mother,j):
    out=np.zeros((3,n,3),complex)
    v,v1,m=np.asarray(mother)[-3:]
    if not j:
        A=[T,RATE,0.];B=[-T**3/3,-RATE*T**2,-2*T*RATE**2]
        H=[T*T,2*T*RATE,2*RATE**2]
        for a in range(3):
            out[a,1,:2]=[A[a]/2,-1j*A[a]/2]
            out[a,3,:2]=[B[a]/2,1j*B[a]/2]
            out[a,2,2]=H[a]/2
    else:
        for a,val in enumerate((RE,RATE_OUT,0.)):
            out[a,1,:2]=[val/2,-1j*val/2]
        out[:,0,2]=[ZTOP-SIM*m,RATE_OUT*v,-RATE_OUT**2*v1/SIM]
    return out


def material_tensor(book,source,source_id,radial,angular,independent):
    t=np.asarray(radial,float)
    if (len(t)<3 or t[0]!=0 or t[-1]!=T0 or np.any(np.diff(t)<=0)
            or angular%2!=1 or angular<9 or independent%2!=1 or independent<=angular):
        raise ValueError('a full ordered radial tensor and two odd angular lattices are required')
    widths=certified_widths(book,source_id)
    key=[source_id,WORLD_ID,[float(v).hex() for v in t],angular,independent,widths['clock'],widths['angle']]
    def first():
        ss=np.arange(angular)*(2*np.pi/angular)
        f=source_read(source,t,ss,widths)
        C=np.fft.rfft(f['world'],axis=2)/angular
        discrepancies=[]
        for j,n in ((0,0),(1,-1)):
            hard=hard_modes(C.shape[2],source['mother'],j)
            discrepancies.append(np.max(abs(C[:,n]-hard),axis=(1,2)))
            C[:,n]=hard
        return dict(t=t,coeff=C,mother=source['mother'],angular=angular,
                    hard_transfer_radial_jets=np.array(discrepancies),source_inverse=f['outer_inverse_max'],
                    source_clock_positive_lower=widths['clock_speed_lower'],
                    source_fixed_x_angle_lower=widths['fixed_x_material_angle_derivative_lower'])
    table=book.unit('r860_one_material_C2_world_tensor_with_two_hard_spectral_caps',key,first)
    def check():
        seed=MaterialSurface(table)
        phi=(np.arange(independent)+.375)*(2*np.pi/independent)
        rr=np.unique(np.r_[t,(t[:-1]+t[1:])/2])
        original=source_read(source,rr,phi,widths)
        six=seed.evaluate(rr,phi)
        change=six[[0,1,3]]-original['world']
        comparison_grid=np.arange(independent)*(2*np.pi/independent)
        alt_source=source_read(source,rr,comparison_grid,widths)
        alt=np.fft.rfft(alt_source['world'],axis=2)/independent
        for j,n in ((0,0),(1,-1)):
            alt[:,n]=hard_modes(alt.shape[2],source['mother'],j)
        second=dict(t=rr,coeff=alt,mother=source['mother'],angular=independent)
        second_six=MaterialSurface(second).evaluate(rr,phi)
        return dict(r=rr,phi=phi,original_world_radial=original['world'],
                    second_literal_tensor=second,full_seven_jet_difference=six-second_six,
                    finite_to_finite_peak=np.max(abs(six-second_six),axis=(1,2,3)),
                    raw_transfer_angular_differentiation_certified=False,
                    same_material_world_radial_change=change,peak=np.max(abs(change),axis=(1,2,3)),
                    purchased_true_cut_and_angles=key,finite_tensor_qualification_independent=True)
    transfer=book.unit('r860_actual_second_lattice_material_projection_debit',key,check)
    return table,transfer


class MaterialSurface:
    def __init__(self,table):
        self.t=np.asarray(table['t'],float)
        self.c=np.asarray(table['coeff'])
        self.mother=table['mother']

    def evaluate(self,t,phi):
        t=np.asarray(t,float)
        if t.ndim!=1 or np.any(t<0) or np.any(t>T0):
            raise ValueError('physical shoulder evaluator expects material nodes in its own complete interval')
        phi=np.asarray(phi)
        if phi.ndim==1:
            phi=np.broadcast_to(phi[None,:],(len(t),len(phi)))
        if phi.ndim!=2 or phi.shape[0]!=len(t):
            raise ValueError('need actual physical angles at every radial station')
        k=np.arange(self.c.shape[2])
        e=np.exp(1j*phi[...,None]*k)
        i=np.clip(np.searchsorted(self.t,t,side='right')-1,0,len(self.t)-2)
        h=self.t[i+1]-self.t[i]
        h=h[:,None,None]
        u=Jet(((t-self.t[i])/(self.t[i+1]-self.t[i]))[:,None,None],1/h)
        z=interp5([Jet(v) for v in self.c[:,i]],[Jet(v) for v in self.c[:,i+1]],u,h)
        def read(c,p):
            weights=(1j*k)**p
            ans=2*np.einsum('rpk,rkc,k->rpc',e,c,weights,optimize=True).real
            return ans-c[:,None,0,:].real if p==0 else ans
        return np.stack([read(z.x,0),read(z.d,0),read(z.x,1),read(z.dd,0),
                         read(z.d,1),read(z.x,2),read(z.dd,1)])
