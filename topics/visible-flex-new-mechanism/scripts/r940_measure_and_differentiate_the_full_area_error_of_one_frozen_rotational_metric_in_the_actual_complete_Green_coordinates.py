"""One frozen smooth radial metric and full-area powers of its registered Green conformal error."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse.linalg import splu
from curved_material_quadratic import stiffness, add_work
from curved_green_stress import cov, apply, dot
from ray_graph_world import A


def logcosh(x):
    return np.logaddexp(x, -x) - np.log(2.)


def samples(rows, green):
    values, logs, weights = [], [], []
    for ids, V, B, w, metric, area in rows:
        v = green[ids] @ V.T
        dv = cov(B, green, ids)
        speed2 = dot(dv, apply(metric, dv)) / area
        if np.min(speed2) <= 0 or not np.all(np.isfinite(speed2)):
            raise ArithmeticError('critical, singular or nonfinite Green quadrature value')
        values.append(v.ravel())
        logs.append((np.log(speed2) - 2*logcosh(v)).ravel())
        weights.append((area*w).ravel())
    return tuple(np.concatenate(a) for a in (values, logs, weights))


class LockedDensity:
    """The logarithm of the physical target multiplying the unit round sphere metric."""
    def __init__(self, sigma, collar, c, polar_radius, intervals=24):
        self.sigma, self.c = float(sigma), float(c)
        self.left = self.sigma*collar
        self.right = np.log(c/polar_radius)
        if self.left >= self.right:
            raise ValueError('reversed registered core intervals')
        edges = np.linspace(self.left, self.right, intervals+1)
        self.knots = np.r_[[self.left]*3, edges, [self.right]*3]
        count = len(self.knots)-4
        self.spline = BSpline(self.knots, np.eye(count)[:, 3:-3], 3)
        self.coeff = np.zeros(count-6)

    def basis(self, v):
        return self.spline(np.clip(v, self.left, self.right))

    def fields(self, signed):
        v = np.abs(signed)
        width = self.right-self.left
        u = np.clip((v-self.left)/width, 0., 1.)
        s = u**3*(10+u*(-15+6*u))
        ds = 30*u*u*(1-u)**2/width
        C = logcosh(v)
        waist = 2*C-2*np.log(self.sigma)
        decay = .0144*self.c**2*np.exp(-2*v)
        pole = 2*np.log(self.c)-2*v+2*C+2*np.log1p(decay)
        dpole = -2+2*np.tanh(v)-4*decay/(1+decay)
        h = waist+s*(pole-waist)+self.basis(v)@self.coeff
        dspline = self.spline(np.clip(v,self.left,self.right), nu=1)@self.coeff
        dh = 2*np.tanh(v)*(1-s)+dpole*s+ds*(pole-waist)+dspline
        return h, np.sign(signed)*dh

    def fit_once(self, tables):
        gram = np.zeros((len(self.coeff),len(self.coeff)))
        load = np.zeros_like(self.coeff)
        for v, logq, weight in tables:
            prob = weight/weight.sum()
            for start in range(0, len(v), 12000):
                sl = slice(start, start+12000)
                H = self.basis(abs(v[sl]))
                h0 = self.fields(v[sl])[0]
                gram += H.T@(prob[sl,None]*H)
                load -= H.T@(prob[sl]*(logq[sl]+h0))
        # This is construction of one fixed metric before any shape variation.
        reg = np.max(np.diag(gram))*1.e-10
        self.coeff = np.linalg.solve(gram+reg*np.eye(len(load)),load)
        return np.linalg.cond(gram+reg*np.eye(len(load)))

    def save(self,path):
        np.savez_compressed(path,sigma=self.sigma,polar_modulus=self.c,lower=self.left,upper=self.right,
                            knots=self.knots,coeff=self.coeff,metric_curvature_coefficient=.0144)


def power_parts(e,p,target_positive):
    phi=e**p/p
    prime=e**(p-1)
    if target_positive:
        positive=e>0
        weight=np.exp(np.maximum(e,0.))
        prime=weight*(prime+positive*phi)
        phi=weight*phi
    return phi,prime


def report(table, radial):
    v, logq, wt = table
    e = logq+radial.fields(v)[0]
    prob = wt/wt.sum()
    symmetric=getattr(radial,'target_positive',False)
    I = np.array([prob@power_parts(e,p,symmetric)[0] for p in (2,6)])
    im = int(np.argmax(abs(e)))
    return dict(I=I.tolist(), L2=float((2*I[0])**.5), L6=float((6*I[1])**(1/6)),
                sampled_maxlog=float(abs(e[im])), signed_extreme=float(e[im]), worst_index=im,
                log_range=[float(e.min()),float(e.max())], area=float(wt.sum()),
                target_area_estimate=float(wt@np.exp(e)), weighted_positive=symmetric), e


def green_load(rows,n,waist,green,table,radial,D,X):
    record, residual = report(table,radial)
    area_total = table[2].sum()
    rh = np.zeros((n,2))
    for ids, V, B, w, metric, area in rows:
        v = green[ids]@V.T
        dv = cov(B,green,ids)
        grad = apply(metric,dv)/area[:,:,None]
        speed2 = dot(grad,dv)
        h, dh = radial.fields(v.ravel())
        e = np.log(speed2)-2*logcosh(v)+h.reshape(v.shape)
        for j,p in enumerate((2,6)):
            _,prime=power_parts(e,p,getattr(radial,'target_positive',False))
            weight = w*area*prime/area_total
            flux = 2*grad/speed2[:,:,None]
            add_work(rh[:,j],ids,B,weight,flux)
            val = np.einsum('nq,qi->ni',weight*(dh.reshape(v.shape)-2*np.tanh(v)),V,optimize=True)
            np.add.at(rh[:,j],ids.ravel(),val.ravel())
    K=stiffness(rows,n)
    free=np.ones(n,bool);free[waist]=False
    lu=splu(K[free][:,free].tocsc())
    eta=np.zeros_like(rh);eta[free]=lu.solve(rh[free])
    defect=float(np.max(abs((K@eta-rh)[free])))
    if defect>2e-8*max(1.,float(np.max(abs(rh)))):
        raise ArithmeticError(('two radial density adjoints',defect))
    work=np.empty((len(X),2,4))
    start=0
    for ids,V,B,w,metric,area in rows:
        a=area.ravel(); count=len(a);sl=slice(start,start+count)
        inv=metric.reshape(-1,2,2)/a[:,None,None]
        dv=cov(B,green,ids).reshape(-1,2)
        g=(inv@dv[:,:,None])[:,:,0];t=np.sum(g*dv,axis=1)
        e=residual[sl]
        tang=D[sl]
        direct=(tang*A)@tang.transpose(0,2,1)
        beta=np.einsum('nji,ni->nj',tang,X[sl]*A)
        for j,p in enumerate((2,6)):
            de=cov(B,eta[:,j],ids).reshape(-1,2)
            ell=(inv@de[:,:,None])[:,:,0]
            phi,prime=power_parts(e,p,getattr(radial,'target_positive',False))
            tens=(phi-record['I'][j])[:,None,None]*inv/(2*area_total)
            tens-=(prime/(area_total*t))[:,None,None]*g[:,:,None]*g[:,None,:]
            tens+=.5*(g[:,:,None]*ell[:,None,:]+ell[:,:,None]*g[:,None,:])
            tens-=.5*np.sum(g*de,axis=1)[:,None,None]*inv
            tens*=(w.ravel()*a)[:,None,None]
            work[sl,j,0]=2*np.einsum('nij,nij->n',tens,direct)
            work[sl,j,1:]=2*np.einsum('nki,nkl,nl->ni',tang,tens,beta)
        start+=count
    if start!=len(X):raise ArithmeticError('incomplete registered world load')
    return record,eta,work,defect
