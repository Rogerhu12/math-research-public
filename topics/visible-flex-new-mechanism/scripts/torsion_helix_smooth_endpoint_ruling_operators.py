"""Analytic material derivatives for the genuine endpoint-controlled ruling profile."""
import numpy as np
from scipy.special import expit, gamma, gammainc, logsumexp
from numpy.polynomial.legendre import leggauss


def smooth_absolute(x, eta):
    """Convolution of |x| with (35/32)(1-t^2)^3 on [-1,1], of radius eta."""
    x = np.asarray(x, dtype=float)
    t = np.clip(x/eta, -1., 1.)
    v = t*t
    a = 35/128 + (35/16)*v*(.5+v*(-.25+v*(.1-v/56)))
    ap = (35/16)*t*(1+v*(-1+v*(.6-v/7)))
    app = (35/16)*(1-v)**3/eta
    middle = abs(x)<eta
    return np.where(middle,eta*a,abs(x)),np.where(middle,ap,np.sign(x)),np.where(middle,app,0.)


class Profile:
    def __init__(self, length, curvature, eta, order):
        self.d = float(length)
        self.k = float(curvature)
        self.eta = float(eta)
        self.gx, self.gw = leggauss(order)
        if self.k<=0 or not 0<self.eta<self.d/2:
            raise ValueError("Invalid physical planar budget or rounding radius")

    def fields(self, t, b):
        """Return q_L,q_U, their first two b derivatives and their t derivatives."""
        k = self.k
        tl = (self.d-b/k)/2
        th = (self.d+b/k)/2
        if min(tl,th,self.d-tl,self.d-th)<=self.eta:
            raise ValueError("The rounded switching points intersect a protected end")
        dl, pl, hl = smooth_absolute(t-tl, self.eta)
        dh, ph, hh = smooth_absolute(t-th, self.eta)
        return np.stack((-k*tl+k*dl,k*th-k*dh,(1+pl)/2,(1+ph)/2,
                         hl/(4*k),-hh/(4*k),k*pl,-k*ph),axis=-1)

    def quadrature(self, b, ts):
        """Include both switch buffers, even when their relative order changes."""
        centers = [(self.d-b/self.k)/2, (self.d+b/self.k)/2]
        jumps = np.r_[0.,self.d,ts,[t+h for t in centers for h in (-self.eta,0.,self.eta)]]
        brackets = np.unique(np.clip(jumps,0.,self.d))
        half = np.diff(brackets)/2
        pts = (brackets[1:,None]+brackets[:-1,None])/2+half[:,None]*self.gx
        wt = half[:,None]*self.gw
        return brackets, pts, wt, self.fields(pts,b)

    @staticmethod
    def integrands(field, lam):
        l,r,lb,rb,lbb,rbb,lt,rt = np.moveaxis(field,-1,0)
        q = (1-lam)*l+lam*r
        qb = (1-lam)*lb+lam*rb
        qbb = (1-lam)*lbb+lam*rbb
        ql = r-l
        if np.any(abs(q)>=1):
            raise ValueError("A constructed material tangent reached vertical")
        w = 1/np.sqrt(1-q*q)
        G = q*w
        Gp = w**3
        Gpp = 3*q*w**5
        return np.stack((G,Gp*qb,Gp*ql,Gpp*qb*qb+Gp*qbb,
                         Gpp*qb*ql+Gp*(rb-lb),Gpp*ql*ql),axis=-1)

    def one(self, ts, b, bs, bss, Z, Zs, Zss):
        ts = np.asarray(ts,dtype=float)
        if np.any((ts < -5e-15)|(ts>self.d+5e-15)):
            raise ValueError("Ruling request outside its physical domain")
        ts = np.clip(ts,0.,self.d)
        edges,_,weights,field = self.quadrature(b,ts)
        def all_integrals(lam):
            value = self.integrands(field,lam)*weights[...,None]
            return np.vstack((np.zeros(6),np.cumsum(value.sum(axis=1),axis=0)))
        lo_height, hi_height = [all_integrals(v)[-1,0] for v in (0.,1.)]
        if not lo_height < Z < hi_height:
            return None,dict(z_lower=float(lo_height),z_upper=float(hi_height),requested_height=float(Z))
        low,high = 0.,1.
        for _ in range(52):
            mid = (low+high)/2
            if all_integrals(mid)[-1,0] < Z:
                low = mid
            else:
                high = mid
        lam = (low+high)/2
        ints = all_integrals(lam)
        z,Ib,Il,Ibb,Ibl,Ill = ints[-1]
        if Il<=0:
            raise ArithmeticError("The physical endpoint has no positive lambda variation")
        ls = (Zs-Ib*bs)/Il
        lss = (Zss-Ib*bss-Ibb*bs*bs-2*Ibl*bs*ls-Ill*ls*ls)/Il
        # Every requested station was inserted as an exact quadrature boundary.
        idx = np.searchsorted(edges,ts)
        if not np.array_equal(edges[idx],ts):
            raise ArithmeticError("A requested physical transverse station was lost")
        z,Ib,Il,Ibb,Ibl,Ill = ints[idx].T
        zs = Ib*bs+Il*ls
        zss = Ib*bss+Il*lss+Ibb*bs*bs+2*Ibl*bs*ls+Ill*ls*ls
        l,r,lb,rb,_,_,lt,rt = self.fields(ts,b).T
        q = (1-lam)*l+lam*r
        qs = ((1-lam)*lb+lam*rb)*bs+(r-l)*ls
        qt = (1-lam)*lt+lam*rt
        gp = (1-q*q)**(-1.5)
        shape = dict(z=z,zs=zs,zt=q/np.sqrt(1-q*q),zss=zss,zst=gp*qs,ztt=gp*qt)
        info = dict(lambda_value=float(lam),lambda_s=float(ls),lambda_ss=float(lss),
                    endpoint_residual=float(ints[-1,0]-Z), minimum_height_margin=float(min(Z-lo_height,hi_height-Z)),
                    actual_angular_height_derivative=float(ints[-1,2]),sampled_planar_peak=float(np.max(abs(qt))))
        return shape,info


def positive_gate(value, first, second, width):
    """C2 gate with a fixed open buffer where the candidate is identically absent."""
    if value<=width:
        return np.array([0.,0.,0.])
    if value>=2*width:
        return np.array([1.,0.,0.])
    t=(value-width)/width
    v=t*t*t*(10+t*(-15+6*t))
    d=30*t*t*(1-t)**2/width
    dd=60*t*(1-t)*(1-2*t)/(width*width)
    return np.array([v,d*first,dd*first*first+d*second])


def gate_product(gates):
    v,d,dd=1.,0.,0.
    for a,b,c in gates:
        v,d,dd=v*a,d*a+v*b,dd*a+2*d*b+v*c
    return np.array([v,d,dd])


def endpoint_gate(profile, b, bs, bss, Z, Zs, Zss, time_width, height_width):
    """All factors are true endpoint functions; their two s derivatives use no angular stencil."""
    k,d=profile.k,profile.d
    guards=[]
    for sign in (-1,1):
        guards.append(positive_gate((d+sign*b/k)/2-profile.eta,sign*bs/(2*k),sign*bss/(2*k),time_width))
        # The tangent ceiling at a tent maximum is dimensionless; convert
        # the fixed transverse guard width into the same units.
        guards.append(positive_gate(1-(k*d+sign*b)/2,-sign*bs/2,-sign*bss/2,k*time_width))
    if gate_product(guards)[0]==0:
        return np.zeros(3)
    _,_,weight,fields=profile.quadrature(b,np.array([d]))
    for sign,lam in ((1,0.),(-1,1.)):
        I,Ib,_,Ibb,_,_=np.sum(profile.integrands(fields,lam)*weight[...,None],axis=(0,1))
        guards.append(positive_gate(sign*(Z-I),sign*(Zs-Ib*bs),
                                    sign*(Zss-Ib*bss-Ibb*bs*bs),height_width))
    return gate_product(guards)


def bounded_height(shape):
    """Fixed real scalar saturation with range inside the already proved open tube."""
    edge,scale=.0421,.003
    z=shape["z"]
    t=np.maximum(0.,abs(z)-edge)/scale
    tt=t**4
    gp=np.exp(-tt)
    gpp=-np.sign(z)*4*t**3*gp/scale
    znew=np.where(t>0,np.sign(z)*(edge+scale*gamma(1/4)*gammainc(1/4,tt)/4),z)
    out=dict(z=znew,zs=gp*shape["zs"],zt=gp*shape["zt"])
    for a,b,c in (("zs","zs","zss"),("zs","zt","zst"),("zt","zt","ztt")):
        out[c]=gp*shape[c]+gpp*shape[a]*shape[b]
    return out


def angular_blend(old,new,gate):
    a,ad,add=gate
    out={k:(1-a)*old[k]+a*new[k] for k in old}
    dz=new["z"]-old["z"]
    out["zs"]+=ad*dz
    out["zss"]+=2*ad*(new["zs"]-old["zs"])+add*dz
    out["zst"]+=ad*(new["zt"]-old["zt"])
    return out


def open_collar(old,new,t,length,d0,m):
    """The original, new and returned dictionaries use physical outward t."""
    t = np.asarray(t)
    d = np.minimum(t,length-t)
    inward = np.where(t<length/2,1.,-1.)
    if not 0<d0<length/2 or m<=0:
        raise ValueError("Invalid logarithmic collar")
    x = np.ones_like(d)
    positive = d>0
    x[positive] = np.log(d0/d[positive])/m
    chi = np.where(x>=1,1.,0.)
    cp = np.zeros_like(d)
    cpp = np.zeros_like(d)
    good = (x>0)&(x<1)
    y = x[good]
    u = 1/(1-y)-1/y
    c = expit(u)
    log_y = np.log(y); log_one_minus_y = np.log1p(-y)
    log_gp = -abs(u)-2*np.log1p(np.exp(-abs(u)))
    log_up = np.logaddexp(-2*log_y,-2*log_one_minus_y)
    c1 = np.exp(log_gp+log_up)
    c2 = ((1-2*c)*np.exp(log_gp+2*log_up)
          +2*(np.exp(log_gp-3*log_one_minus_y)-np.exp(log_gp-3*log_y)))
    chi[good] = c
    cp[good] = -c1*inward[good]/(m*d[good])
    cpp[good] = c2/(m*d[good])**2+c1/(m*d[good]**2)
    out = {k:(1-chi)*v+chi*old[k] for k,v in new.items()}
    dz = old["z"]-new["z"]
    out["zt"] += cp*dz
    out["zst"] += cp*(old["zs"]-new["zs"])
    out["ztt"] += 2*cp*(old["zt"]-new["zt"])+cpp*dz
    return out


def endpoint_second_s(soft,x,normal,xs,xss,B,N,T,k,kp,sign):
    """Evaluate missing q_ss at stationary input positions using the full Gibbs third derivative."""
    scalar = lambda a,b:np.einsum("ni,ni->n",a,b)
    H0,g,K,a = soft(x,x+.24*normal)
    d = soft.d; c = soft.c; tau = soft.t
    scores = (a@c.T-d)/tau
    probs = np.exp(scores-logsumexp(scores,axis=1)[:,None])
    probs /= probs.sum(axis=1)[:,None]
    mean = probs@c
    centered = c[None,:,:]-mean[:,None,:]
    cov = np.einsum("ni,nij,nik->njk",probs,centered,centered)
    J = np.eye(3)[None,:,:]+cov/tau
    inv = lambda v:np.linalg.solve(J,v[...,None])[...,0]
    wh = inv(xs)
    aw = np.einsum("nij,nj->ni",centered,wh)
    kappa = k[:,None]
    bp = -N
    np1 = -kappa*T+B
    bpp = -np1
    npp = -kp[:,None]*T-(1+kappa*kappa)*N
    def second(u,v):
        return np.einsum("ni,nij,nj->n",u,K,v)
    def components(v,vp,vpp):
        av = np.einsum("nij,nj->ni",centered,inv(v))
        third = -8*np.sum(probs*aw*aw*av,axis=1)/(tau*tau)
        return (scalar(g,v),second(xs,v)+scalar(g,vp),
                third+second(xss,v)+2*second(xs,vp)+scalar(g,vpp))
    nb,nb1,nb2 = components(B,bp,bpp)
    dn,dn1,dn2 = components(N,np1,npp)
    if np.min(dn)<=.1:
        raise ArithmeticError("The nominal physical entropy end is not vertically transverse")
    h = -nb/dn
    hs = -(nb1+h*dn1)/dn
    hss = -(nb2+2*hs*dn1+h*dn2)/dn
    v,vs,vss = sign*h,sign*hs,sign*hss
    qss = vss/(1+v*v)**1.5-3*v*vs*vs/(1+v*v)**2.5
    kkt = np.linalg.norm(a+mean-2*x,axis=1)
    check = np.max(abs(K-(4*np.linalg.inv(J)-2*np.eye(3)[None])))
    if not np.all(np.isfinite(qss)) or kkt.max()>3e-6 or check>2e-7:
        raise ArithmeticError("The fixed-position full-site third-derivative reconstruction failed")
    return qss,dict(v=v,vs=vs,level=H0,kkt=kkt,Hessian_reconstruction_difference=float(check),
                        maximum_abs_q_ss=float(np.max(abs(qss))))
