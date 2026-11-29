"""Outward rational jet enclosures of the actual R897 inner annulus and both sewing circles."""
from fractions import Fraction as Q

from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull,interval,wave

A=Q(788,1000)
B=Q(21,100)
M=Q(1,50)
R=Q(105,1000)
C=Q(2,1000)/A
H=Q(365,1000)
T0=Q(64,100)-M-Q(1,200000)
ZERO=interval(0)
ONE=interval(1)
K=(ZERO,ZERO,ONE)
O=(interval(B*(1+C)),ZERO,interval(H+T0-M*C))

def add(x,y):return tuple(a+b for a,b in zip(x,y,strict=True))
def sub(x,y):return tuple(a-b for a,b in zip(x,y,strict=True))
def mul(x,t):return tuple(a*t for a in x)
def dot(x,y):return sum((a*b for a,b in zip(x,y,strict=True)),ZERO)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def perp(e):return (-e[1],e[0])
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conjugate(a):return (a[0],-a[1])
def cub(x):return x*x.sq()

def small_wave(x):
    """Whole radian interval, independent of pi or reduction at a multiple of 2pi."""
    if max(abs(x.lo),abs(x.hi))>Q(1,2):raise ValueError('small-angle series domain')
    xx=x.sq();s=x;c=ONE;ss=x;cc=ONE
    for j in range(1,13):
        s=-s*xx/((2*j)*(2*j+1));c=-c*xx/((2*j-1)*(2*j))
        ss+=s;cc+=c
    # 26! > 10^26. The denominator below gives a deliberately looser bound.
    pad=I(-Q(1,10**24),Q(1,10**24))
    return cc+pad,ss+pad

def atan_scalar(v):
    if abs(v)>Q(1,2):raise ValueError('atan series domain')
    sign=1 if v>=0 else -1;x=abs(v);w=interval(x);xx=w.sq();s=w
    for j in range(1,30):
        w=-w*xx;s+=w/(2*j+1)
    return sign*(s+hull(0,x**61/61))

def atan_box(x):
    return I(atan_scalar(x.lo).lo,atan_scalar(x.hi).hi)

def asin_box(x):
    return atan_box(x/(ONE-x.sq()).sqrt())

def section(lo,hi,controls):
    co,si=wave(lo,hi,1);nh=(co,si,ZERO);th=(-si,co,ZERO)
    d=A-B*co;d2=d.sq();trans=(B*si).sq();hp=d2+trans
    L=(hp+M*M).sqrt();sn=(d2+M*M).sqrt()
    e=((A*co-B)/L,A*si/L,interval(M)/L)
    n=(-M*co/sn,-M*si/sn,d/sn)
    tan=cross(n,e);omega=A*sn/(L.sq())
    kg=M*cub(L)/(A*cub(sn))
    j=interval(M*M)/hp;chi=trans/d2
    defect=A*d/hp*(j*(1-chi)+j.sq())/((1+j)*(1+j+(1+j*(1+chi)).sqrt()))
    # Rational Fourier amplitudes. The first harmonic is paid as a rigid
    # translation of the plateau and retained in its physical position.
    vx,vy,pairs=controls
    h=ZERO;dh=ZERO;radius=ZERO
    for freq,a,b in pairs:
        cs,ss=wave(lo,hi,freq)
        part=a*cs+b*ss
        h+=part;dh+=freq*(-a*ss+b*cs);radius+=(1-freq*freq)*part
    V=add(mul(nh,h),mul(th,dh))
    return dict(nh=nh,th=th,d=d,L=L,n=n,e=e,tan=tan,omega=omega,kg=kg,delta=defect,
                alpha=((A*co-B)/hp.sqrt(),A*si/hp.sqrt()),alpha_fix=atan_box(B*si/d),
                V=V,g=h,radius=radius,vxy=(interval(vx),interval(vy),ZERO),sn=sn)

def validate(controls):
    vx,vy,pairs=controls
    if vx*vx+vy*vy>Q(4,1000)**2:raise ValueError('first harmonic outside full-shell ball')
    if any(j<0 or int(j)!=j for j,a,b in pairs):raise ValueError('invalid Fourier mode')
    # L1 budgets are sufficient at every angle. Use a sharp Euclidean
    # comparison for a single cos/sin coefficient pair when it is needed.
    # For an axial coefficient its exact modulus avoids artificial failure
    # when a prescribed perturbation sits at equality.
    def exact_upper(weight):
        result=Q(0)
        for j,a,b in pairs:
            value=abs(a or b) if a==0 or b==0 else hull(a*a+b*b,a*a+b*b).sqrt().hi
            result+=abs(weight(j))*value
        return result
    if any(exact_upper(w)>bound for w,bound in ((lambda j:1,Q(2,1000)),(lambda j:j,Q(6,1000)),
                                                (lambda j:1-j*j,Q(3,100)))):
        raise ValueError('nonrigid spatial coefficient budget exceeded')
    return (Q(vx),Q(vy),tuple((int(j),Q(a),Q(b)) for j,a,b in pairs))

def planar_dir(fr,delta):
    cs,sn=small_wave(delta);return cmul(fr['alpha'],(cs,-sn))

def integrand(fr,delta):
    E=planar_dir(fr,delta)
    # 1-d/sqrt(d^2+m^2) in a cancellation-free form.
    debt=interval(R*M*M)/(fr['sn']*(fr['sn']+fr['d']))+M*fr['g']/fr['sn']
    return mul(perp(E),debt*fr['kg']*fr['omega'])

def between(a,b):
    return I(min(a.lo,b.lo),max(a.hi,b.hi))

def fq(v):return [str(v.lo),str(v.hi)]

class PolarCover:
    def __init__(self,parts,controls=(Q(0),Q(0),())):
        if parts<32:raise ValueError('need a full angular partition')
        self.controls=validate(controls);self.parts=parts
        self.prefix=[(ZERO,(ZERO,ZERO))]
        for i in range(parts):
            lo,hi=Q(i,parts),Q(i+1,parts)
            self.prefix.append(self.integrate(lo,hi,*self.prefix[-1]))
        delta,end=self.prefix[-1];self.Gamma=2*PI-delta
        # Stable exact multiplication by 1/(1-exp(-i delta)).
        cs,sn=small_wave(delta/2)
        self.center=cmul(end,(interval(Q(1,2)),-cs/(2*sn)))

    def integrate(self,lo,hi,delta,end):
        if hi==lo:return delta,end
        fr=section(lo,hi,self.controls);h=2*PI*(hi-lo)
        nextd=delta+h*fr['delta']
        slope=integrand(fr,between(delta,nextd))
        return nextd,add(end,mul(slope,h))

    def section_at(self,t):
        turn=t.numerator//t.denominator;s=t-turn
        i=min(self.parts-1,int(s*self.parts));left=Q(i,self.parts)
        delta,end=self.integrate(left,s,*self.prefix[i])
        fr=section(s,s,self.controls);E=planar_dir(fr,delta)
        vec=add(mul(K,R),fr['V']);equ=(dot(vec,fr['e']),dot(vec,fr['tan']))
        U=add(cmul(E,equ),sub(end,self.center))
        w=cmul(conjugate(E),U)
        gamma=2*PI*s+fr['alpha_fix']-delta+turn*self.Gamma
        return fr,w,gamma

    def phi(self,rho,t):
        fr,w,gamma=self.section_at(t)
        return (gamma+asin_box(w[1]/rho))/self.Gamma

    def bracket(self,rho,turn,rounds=40):
        l,r=Q(-1,8),Q(9,8)
        if not self.phi(rho,l).hi<turn<self.phi(rho,r).lo:
            raise ArithmeticError('angular bracket not verified')
        # Inconclusive midpoint enclosure is not a direction. Verify two
        # further candidates and retain the proven bounds if both overlap.
        for i in range(rounds):
            ll,rr=l,r
            for t in ((l+r)/2,(3*l+r)/4,(l+3*r)/4):
                if not ll<t<rr:continue
                val=self.phi(rho,t)
                if val.hi<turn:ll=t
                elif val.lo>turn:rr=t
            if (ll,rr)==(l,r):break
            l,r=ll,rr
        return l,r

    def panel(self,rho,turn,l,r):
        # Keep the chart periodic while the unwrapped inverse bracket can
        # straddle zero or one. A panel is confined to one prefix slice.
        whole=l.numerator//l.denominator
        a,b=l-whole,r-whole
        i=min(self.parts-1,int(a*self.parts));edge=Q(i,self.parts)
        if b>Q(i+1,self.parts):raise ArithmeticError('spanned prefix boundary')
        dl,rl=self.integrate(edge,a,*self.prefix[i]);dr,rr=self.integrate(a,b,dl,rl)
        delta=between(dl,dr)
        # The integrand can change sign. Bound every partial primitive
        # from its actual left endpoint by the complete slope enclosure.
        fr=section(a,b,self.controls);slope=integrand(fr,delta)
        end=add(rl,mul(slope,hull(0,2*PI.hi*(b-a))))
        E=planar_dir(fr,delta);vec=add(mul(K,R),fr['V'])
        equ=(dot(vec,fr['e']),dot(vec,fr['tan']))
        w=cmul(conjugate(E),add(cmul(E,equ),sub(end,self.center)))
        rad=interval(rho);along=(rad.sq()-w[1].sq()).sqrt()
        lam=along-w[0]
        # e^{-i gamma} exp(i Gamma*turn) at the actual inverse.
        z=(along/rad,w[1]/rad);half=self.Gamma/(2*PI)
        z0=cmul(z,(ZERO,half*rad));z2=cmul(z,(ZERO,half))
        coeff=[z,z0,(ZERO,ZERO),z2,mul(z,-half.sq()*rad)]
        J=fr['omega']*(lam+R*fr['kg'])+fr['radius']*dot(fr['th'],fr['tan'])
        if J.lo<=0:raise ArithmeticError('developed orientation not certified on the inverse panel')
        bend=fr['kg']*fr['omega']/J
        def lift(v):return add(mul(fr['e'],v[0]),mul(fr['tan'],v[1]))
        def second(v,i,j):
            return add(lift(v),mul(fr['n'],bend*coeff[i][1]*coeff[j][1]))
        F=add(add(O,mul(fr['e'],lam)),add(mul(fr['n'],-R),add(fr['V'],fr['vxy'])))
        return dict(six=[F,lift(z),lift(z0),second(coeff[2],0,0),second(z2,0,1),second(coeff[4],1,1)],
                    base_progress=lam/fr['L']-C,outward=mul(fr['n'],-1),material_turn=turn,
                    second_form_scalar=bend,radial_gram=ONE,mixed_gram=ZERO,angular_gram=(half*rad).sq())

    def marked(self,rho,turn,rounds=40):
        rho,turn=Q(rho),Q(turn)
        nonzero=bool(self.controls[0] or self.controls[1] or any(a or b for _,a,b in self.controls[2]))
        lo,hi=(Q(477,1000),Q(503,1000)) if nonzero else (Q(39,100),Q(56,100))
        if not lo<=rho<=hi or not 0<=turn<=1:raise ValueError('outside common guaranteed material band')
        l,r=self.bracket(rho,turn,rounds);n=self.parts
        points=[l]+[Q(i,n) for i in range(int(l*n//1)+1,int(r*n//1)+1) if l<Q(i,n)<r]+[r]
        ans=[self.panel(rho,turn,a,b) for a,b in zip(points[:-1],points[1:],strict=True)]
        def whole(values):return I(min(v.lo for v in values),max(v.hi for v in values))
        six=[[fq(whole([p['six'][i][j] for p in ans])) for j in range(3)] for i in range(6)]
        return dict(rho=str(rho),turn=str(turn),raw_normal_turn=[str(l),str(r)],six=six,
                    base_f=fq(whole([p['base_progress'] for p in ans])),
                    normal=[fq(whole([p['outward'][j] for p in ans])) for j in range(3)],
                    exact_metric=[fq(ans[0][k]) for k in ('radial_gram','mixed_gram','angular_gram')],
                    center=[fq(x) for x in self.center],Gamma=fq(self.Gamma),
                    canonical_rational_world=True)
