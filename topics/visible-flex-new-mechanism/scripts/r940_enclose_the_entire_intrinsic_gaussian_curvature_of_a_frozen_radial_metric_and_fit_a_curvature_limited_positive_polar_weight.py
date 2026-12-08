"""A true cylindrical waist and analytic Enneper pole with a globally certified radial curvature budget."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog, minimize, LinearConstraint
from flint import arb, ctx
from frozen_registered_metric import logcosh


def bernstein(y):
    a=27*y[1]-8*y[0]-y[3];b=27*y[2]-y[0]-8*y[3]
    return [y[0],(2*a-b)/18,(2*b-a)/18,y[3]]


def controls(x,knots,p,j,t):
    a=list(x[j-p:j+1])
    for k in range(1,p+1):
        for i in range(p,k-1,-1):
            l=j-p+i
            f=(t-knots[l])/(knots[l+p+1-k]-knots[l])
            a[i]=a[i-1]+f*(a[i]-a[i-1])
    return a[p]


def diff_controls(x,k,p):
    return [p*(x[j+1]-x[j])/(k[j+p+1]-k[j+1]) for j in range(len(x)-1)]


def exact_double(x):
    n,d=float(x).as_integer_ratio()
    return arb(n)/d


def old_curvature(pin):
    ctx.prec=160
    kn=[exact_double(t) for t in pin['knots']];c0=[arb(0)]*3+[exact_double(t) for t in pin['coeff']]+[arb(0)]*3
    v=arb(13)/2
    i=max(j for j,t in enumerate(kn) if t<v)
    c1=diff_controls(c0,kn,3);c2=diff_controls(c1,kn[1:-1],2)
    lo,hi=exact_double(pin['lower']),exact_double(pin['upper'])
    f=(v-lo)/(hi-lo);a=f**3*(10-15*f+6*f*f);ap=30*f*f*(1-f)**2/(hi-lo)
    app=60*f*(1-f)*(1-2*f)/(hi-lo)**2
    sigma=exact_double(pin['sigma']);c=exact_double(pin['polar_modulus']);z=arb(144)/10000*c*c*(-2*v).exp()
    h0=-2*sigma.log();h1=2*c.log()-2*v+2*(1+z).log()
    h=h0+a*(h1-h0)+controls(c0,kn,3,i,v)
    hss=app*(h1-h0)+2*ap*(-2-4*z/(1+z))+a*8*z/(1+z)**2+controls(c2,kn[2:-2],1,i-2,v)
    curvature=-(-h).exp()*hss/2
    if not (curvature>219 and curvature<220):raise ArithmeticError(('unexpected old Gaussian curvature',str(curvature)))
    return dict(v='13/2',K=str(curvature),strict_bounds=[219,220],reach_upper='1/sqrt(219)')


class CurvatureMetric:
    target_positive=True
    def __init__(self,intervals=24):
        self.R=(np.pi-6.2/300-.12*(1+1/300)+6.2+2*.12)/np.pi
        self.sigma=1/self.R
        self.v0=1.08/self.R
        self.t0=2.**-20
        self.b=5.
        self.g=.0144*self.R*self.R*self.b
        j=np.linspace(0,1,intervals+1)
        self.edges=self.t0+(1-self.t0)*j**2
        self.knots=np.r_[[self.t0]*3,self.edges,[1.]*3]
        self.basis=BSpline(self.knots,np.eye(len(self.knots)-4),3)
        self.coeff=np.zeros(len(self.knots)-4)
        self.coeff[-3:]=self.last(self.R,self.knots,np.log)
        self.free=np.arange(3,len(self.coeff)-3)

    @staticmethod
    def last(R,K,log):
        # Endpoint limits of the cubic spline and its first two derivatives.
        g=.0144*R**2*5
        if isinstance(R,arb):g=arb(144)/10000*R**2*5
        a=-(log(5)+2*log(1+g))
        d=-1-2*g/(1+g)
        dd=1+2*g*g/(1+g)**2
        h=K[-4]-K[-5];hp=K[-5]-K[-6]
        b=a-h*d/3
        return [b-(h+hp)*(d-h*dd/2)/3,b,a]

    def fields(self,signed):
        v=np.abs(signed)
        t=np.exp(-2*np.maximum(v-self.v0,0.))
        tc=np.clip(t,self.t0,1.)
        a=np.log(5.)+2*np.log1p(self.g*t)+self.basis(tc)@self.coeff
        ap=2*self.g/(1+self.g*t)+self.basis(tc,1)@self.coeff
        h=2*np.log(self.R)-2*np.maximum(v-self.v0,0.)+a+2*logcosh(v)
        hp=2*np.tanh(v)-2*(1+t*ap)
        wall=v<=self.v0
        h=np.where(wall,2*np.log(self.R)+2*logcosh(v),h)
        hp=np.where(wall,2*np.tanh(v),hp)
        return h,hp*np.sign(signed)

    def fit(self,tables,limit=.93):
        free=self.free;nf=len(free)
        gram=np.zeros((nf,nf));load=np.zeros(nf)
        for v,logq,mass in tables:
            w=mass/mass.sum()
            for start in range(0,len(v),12000):
                sl=slice(start,start+12000);v0=abs(v[sl])
                t=np.exp(-2*np.maximum(v0-self.v0,0.))
                design=self.basis(np.clip(t,self.t0,1.))[:,free]
                h=self.fields(v[sl])[0]
                gram+=design.T@(w[sl,None]*design)
                load-=design.T@(w[sl]*(logq[sl]+h))
        norms=np.maximum(np.sqrt(np.diag(gram)),1e-10)
        model=gram/norms[:,None]/norms[None,:]+1e-11*np.eye(nf)
        linear=load/norms
        rows=[];rhs=[]
        lam=limit*self.R**2/2
        for l,r in zip(self.edges,self.edges[1:]):
            for lo,hi in zip(np.linspace(l,r,5)[:-1],np.linspace(l,r,5)[1:]):
                x=np.linspace(lo,hi,4)
                B=np.asarray(bernstein(self.basis(x)))
                Q=np.asarray(bernstein(self.basis(x,1)+x[:,None]*self.basis(x,2)))
                alow=np.log(self.b)+2*np.log1p(self.g*lo)
                for sign in (-1.,1.):
                    take=lo if sign>0 else hi
                    qhigh=sign*2*self.g/(1+self.g*take)**2
                    M=sign*Q-lam*B
                    rows.extend(M[:,free]/norms)
                    rhs.extend(lam*(1+alow)-qhigh-M@self.coeff)
        rows=np.asarray(rows);rhs=np.asarray(rhs)
        scales=np.maximum(np.linalg.norm(rows,axis=1),1.)
        rows/=scales[:,None];rhs/=scales
        feas=linprog(np.zeros(nf),A_ub=rows,b_ub=rhs,bounds=[(None,None)]*nf,method='highs')
        if not feas.success:raise ArithmeticError(('polar-smooth target cone',feas.message))
        cost=lambda y:.5*y@model@y-linear@y
        opt=minimize(cost,feas.x,jac=lambda y:model@y-linear,constraints=[LinearConstraint(rows,-np.inf,rhs)],
                     method='SLSQP',options=dict(ftol=2e-13,maxiter=600))
        y=opt.x if np.max(rows@opt.x-rhs)<3e-9 and cost(opt.x)<cost(feas.x) else feas.x
        self.coeff[free]=y/norms
        return dict(feasible=feas.success,solver=str(opt.message),scaled_linear_gap=float(np.max(rows@y-rhs)),
                    projection_objective=float(cost(y)),polar_modulus=self.R*np.sqrt(self.b)*np.exp(self.v0))

    def prove(self):
        ctx.prec=160
        pi=arb.pi()
        R=(pi-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/pi
        g=arb(144)/10000*R**2*5
        K=list(map(exact_double,self.knots))
        C=[exact_double(a) for a in self.coeff]
        C[-3:]=self.last(R,K,lambda x:arb(x).log())
        c1=diff_controls(C,K,3);c2=diff_controls(c1,K[1:-1],2)
        biggest=arb(4)*arb(144)/10000
        smallest=arb(100)
        for j in range(3,len(C)):
            lo,hi=K[j],K[j+1]
            for k in range(16):
                x=lo+(hi-lo)*k/16;y=lo+(hi-lo)*(k+1)/16
                b=[];q=[]
                for h in range(4):
                    t=x+(y-x)*h/3
                    b.append(controls(C,K,3,j,t))
                    q.append(controls(c1,K[1:-1],2,j-1,t)+t*controls(c2,K[2:-2],1,j-2,t))
                b=bernstein(b);q=bernstein(q)
                al=arb(5).log()+2*(1+g*x).log()+min(a.lower() for a in b)
                qlo=2*g/(1+g*y)**2+min(a.lower() for a in q)
                qhi=2*g/(1+g*x)**2+max(a.upper() for a in q)
                kmax=2*max(qlo.abs_upper(),qhi.abs_upper())/(R*R*al.exp())
                biggest=max(biggest,kmax.upper());smallest=min(smallest,al.lower())
        if not biggest<arb(97)/100:
            raise ArithmeticError(('actual complete directed target curvature not proved',str(biggest)))
        return dict(exact_radius=str(R),analytic_polar_t=2.**-20,open_flat_height='27/25',
                    max_abs_curvature_upper=str(biggest),slab_count=16*len(self.edges[:-1]),min_transition_a=str(smallest),
                    uniform_claim='abs(K)<.97',endpoint_control_formula='rightmost three controls rebuilt from the exact period, analytic core and actual dyadic knot intervals')

    def save(self,path):
        np.savez_compressed(path,knots=self.knots,coeff=self.coeff,independent_coeff=self.coeff[3:-3],
                            R=self.R,v0=self.v0,b=5,polar_t=self.t0)
