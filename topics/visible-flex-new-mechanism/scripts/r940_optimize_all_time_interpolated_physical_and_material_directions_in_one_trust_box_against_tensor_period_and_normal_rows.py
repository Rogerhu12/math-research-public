"""Full-space minimax search direction for physical and material variations, with a dual bound."""
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp


class LinearBank:
    """A material row at a true time acts on the interpolant of its two node fields."""
    def __init__(self, rows, motion, n, target, trust):
        self.support = [list(r[0].items()) for r in rows]
        self.n = n
        self.dim = rows[0][2][0].shape[1]
        self.trust = trust
        self.diam_trust = .01
        self.blocks = []
        self.ranges = []
        self.extra = []
        values = [r[1] for r in rows]
        self.h = np.stack([r[3] for r in values])
        self.dh = [r[2][3] for r in rows]
        self.pk = max(e.max() for e, _, _, _ in values)
        self.hp = np.max(abs(self.h-target))
        self.spread = np.ptp(self.h, axis=0).max()
        d0 = float(values[0][2].max())
        self.bottom = np.argmin(self.h, axis=0)
        self.top = np.argmax(self.h, axis=0)
        self.class_indices = np.arange(len(target))
        offsets = []
        for i, ((_, (e,g,d,h), (de,dg,dd,dh))) in enumerate(rows):
            slope, diameter, intercept = [], [], []
            def append(m, v, b):
                slope.append(self.trust*np.asarray(m))
                diameter.append(self.diam_trust*np.broadcast_to(v,np.shape(b)))
                intercept.append(np.asarray(b))
            append(de, 0., e-self.pk)
            append(6*dg, 6*g, 6*(g-1.))
            append(1.2*dh, 0., 1.2*(h-target-self.hp))
            append(-1.2*dh, 0., 1.2*(-h+target-self.hp))
            if i==0:
                append(2*dd/d0,-2.,2*(d/d0-1))
            matrix=np.ascontiguousarray(np.vstack(slope))
            width=len(matrix)
            self.blocks.append((matrix,np.concatenate(diameter)))
            offsets.append(np.concatenate(intercept))
            self.ranges.append(width)
        for value, a, b, safe in motion:
            self.extra.append((-3*self.trust*a,-3*self.trust*b,3*self.diam_trust*safe))
            offsets.append(np.array([3*(safe-value)]))
        # All true-time pairs which share one previously extremal phase, for each marked class.
        # This also includes the physical area character if supplied by the parent.
        offsets.append((1.2*(self.h-self.h[self.bottom,self.class_indices]-self.spread)).ravel())
        offsets.append((1.2*(self.h[self.top,self.class_indices]-self.h-self.spread)).ravel())
        self.b=np.concatenate(offsets)
        self.ends=np.cumsum([0]+self.ranges)
        if not np.isfinite(self.b).all():
            raise ArithmeticError('nonfinite physical constraint value')
    def evaluate(self,x):
        fields=x[:-1].reshape(self.n,self.dim)
        local=np.stack([sum(w*fields[k] for k,w in sup) for sup in self.support])
        vals=[A@z+d*x[-1] for z,(A,d) in zip(local,self.blocks)]
        vals += [np.array([a@fields[0]+b@fields[-1]+d*x[-1]]) for a,b,d in self.extra]
        delta=self.trust*np.stack([h@z for h,z in zip(self.dh,local)])
        vals += [(1.2*(delta-delta[self.bottom,self.class_indices])).ravel(),
                 (1.2*(delta[self.top,self.class_indices]-delta)).ravel()]
        return self.b+np.concatenate(vals)
    def adjoint(self,w):
        direct=np.zeros((self.n,self.dim));local=np.zeros((len(self.support),self.dim));d=0.
        for i,(A,diam) in enumerate(self.blocks):
            v=w[self.ends[i]:self.ends[i+1]]
            local[i]=v@A;d+=v@diam
        off=self.ends[-1]
        for a,b,diam in self.extra:
            v=w[off];off+=1
            direct[0]+=v*a;direct[-1]+=v*b;d+=v*diam
        m=self.h.size
        left=w[off:off+m].reshape(self.h.shape);right=w[off+m:].reshape(self.h.shape)
        delta=left-right
        delta[self.bottom,self.class_indices]-=left.sum(0)
        delta[self.top,self.class_indices]+=right.sum(0)
        for i,sup in enumerate(self.support):
            local[i]+=(1.2*self.trust)*(delta[i]@self.dh[i])
            for k,a in sup:
                direct[k]+=a*local[i]
        return np.r_[direct.ravel(),d]


def full_direction(rows,motion,nodes,target,trust):
    """Approximate the box primal; every reported primal/dual inequality holds for its stored bank."""
    bank=LinearBank(rows,motion,len(nodes),target,trust)
    size=bank.n*bank.dim+1
    lam=.055/size
    rng=np.random.default_rng(94007)
    x=rng.normal(size=size);w=rng.normal(size=len(bank.b))
    f=w@(bank.evaluate(x)-bank.b);g=bank.adjoint(w)@x
    dot_error=float(abs(f-g)/(1+abs(f)+abs(g)))
    if dot_error>1e-9:raise ArithmeticError(('full physical adjoint mismatch',dot_error))
    x=np.zeros(size);record=[];best=x.copy()
    def primal(x):
        return np.max(bank.evaluate(x))+.5*lam*(x@x)
    best_value=primal(x);lower=-np.inf
    for tau,it in ((.012,28),(.003,45),(.0008,60),(.0002,80)):
        def value_gradient(z):
            v=bank.evaluate(z);m=v.max();l=logsumexp((v-m)/tau)
            q=np.exp((v-m)/tau-l)
            return m+tau*l+.5*lam*(z@z),bank.adjoint(q)+lam*z
        res=minimize(value_gradient,x,jac=True,method='L-BFGS-B',bounds=[(-1.,1.)]*size,
                     options=dict(maxiter=it,maxls=25,ftol=2e-13,gtol=2e-10,maxcor=8))
        x=np.clip(res.x,-1.,1.)
        if not np.isfinite(x).all():raise ArithmeticError('nonfinite full-box iterate')
        v=bank.evaluate(x);q=np.exp((v-v.max())/tau);q/=q.sum()
        c=bank.adjoint(q);y=np.clip(-c/lam,-1.,1.)
        dual=q@bank.b+c@y+.5*lam*(y@y)
        upper=float(v.max()+.5*lam*(x@x))
        if upper<best_value:best_value=upper;best=x.copy()
        lower=max(lower,float(dual))
        if lower>best_value+5e-10:raise ArithmeticError(('crossed numerical primal and dual',best_value,lower))
        record.append(dict(temperature=tau,iterations=int(res.nit),status=int(res.status),primal=upper,
                           dual=float(dual),best_gap=float(best_value-lower),model_max=float(v.max())))
    direction=trust*best[:-1].reshape(bank.n,bank.dim)
    info=dict(rows=len(bank.b),variables=size,adjoint_error=dot_error,initial_max=float(bank.b.max()),
              best_primal=float(best_value),dual_lower=lower,model_gap=float(best_value-lower),
              direction_max=float(abs(direction).max()),diameter_change=float(bank.diam_trust*best[-1]),stages=record)
    return direction,info
