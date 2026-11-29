"""Physical Gauss--Newton rows at one nonzero material time, measured against one fixed F0."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
from r1028_two_chart_gram_inverse import physical
from r1057_whole_normal_ball_variation import dot, PairRows


class Metric:
    def __init__(self, j0):
        x,y = j0[:,:,1],j0[:,:,2]
        e,f = dot(x,x),dot(x,y)
        area = np.linalg.norm(np.cross(x,y),axis=-1)
        if np.min(area) <= 1e-9:
            raise ArithmeticError("initial material frame lost rank")
        self.a = 1/np.sqrt(e)
        self.b = -f/(np.sqrt(e)*area)
        self.c = np.sqrt(e)/area

    def tangents(self,j):
        return self.a[...,None]*j[:,:,1],self.b[...,None]*j[:,:,1]+self.c[...,None]*j[:,:,2]

    def adj(self, j, fv, fw):
        j[:,:,1] += self.a[...,None]*fv+self.b[...,None]*fw
        j[:,:,2] += self.c[...,None]*fw


class PhysicalRows:
    def __init__(self, base, tile, z, metric, cloud, limit, settings):
        self.j = base+tile.apply(z)
        self.z = np.array(z).ravel()
        self.tile,self.frame = tile,metric
        self.u,self.v = metric.tangents(self.j)
        u,v = self.u,self.v
        self.g = np.stack((dot(u,u)-1,np.sqrt(2)*dot(u,v),dot(v,v)-1),axis=-1)
        G = np.empty(self.g.shape[:-1]+(2,2))
        G[...,0,0],G[...,1,1] = self.g[...,0],self.g[...,2]
        G[...,0,1] = G[...,1,0] = self.g[...,1]/np.sqrt(2)
        ev,vec = np.linalg.eigh(G)
        iw = np.unravel_index(np.argmax(abs(ev)),ev.shape)
        self.ij = iw[:2]
        self.worst = float(ev[iw])
        q = vec[iw[0],iw[1],:,iw[2]]
        self.spectral = np.array([q[0]**2,np.sqrt(2)*q[0]*q[1],q[1]**2])
        n,_,gi,_,k,H = physical(self.j)
        self.k = k
        self.kres = np.sign(k)*np.maximum(0.,abs(k)-limit)
        self.kon = abs(k)>limit
        self.kgrad = np.zeros(k.shape+(6,3))
        x,y = self.j[:,:,1],self.j[:,:,2]
        for ii in range(2):
            h1,h2 = H[...,0,ii],H[...,1,ii]
            t = h1[...,None]*x+h2[...,None]*y
            h = h1[...,None]**2*self.j[:,:,3]+(2*h1*h2)[...,None]*self.j[:,:,4]+h2[...,None]**2*self.j[:,:,5]
            htan = np.einsum("...ab,...b->...a",gi,np.stack((dot(x,h),dot(y,h)),axis=-1))
            self.kgrad[...,ii,1,:] = -htan[...,0,None]*n-2*(k[...,ii]*h1)[...,None]*t
            self.kgrad[...,ii,2,:] = -htan[...,1,None]*n-2*(k[...,ii]*h2)[...,None]*t
            for col,coef in zip((3,4,5),(h1*h1,2*h1*h2,h2*h2)):
                self.kgrad[...,ii,col,:] = coef[...,None]*n
        self.pair = PairRows(cloud,self.j,n,gi,limit)
        self.sg = 1/np.sqrt(k.size/2)
        self.sk = settings["principal_weight"]*self.sg
        self.sp = settings["normal_ball_weight"]/np.sqrt(max(1,self.pair.count))
        self.peak = settings["spectral_peak_weight"]
        self.reach_peak = settings["reach_peak_weight"]
        self.ki = np.unravel_index(np.argmax(abs(self.kres)),self.kres.shape)
        self.pi = int(np.argmax(self.pair.residual)) if self.pair.residual.size else None
        self.reg = settings["coefficient_regularization"]/np.sqrt(len(self.z))

    def pack(self,g,k,c,z):
        # The last two scalar rows pay the worst mutable curvature and occupied ball.
        a = self.peak*float(g[self.ij]@self.spectral)
        b = self.reach_peak*k[self.ki]
        h = self.reach_peak*c[self.pi] if self.pi is not None else 0.
        return np.concatenate(((self.sg*g).ravel(),(self.sk*k).ravel(),self.sp*c,[a,b,h],self.reg*z))

    def residual(self):
        return self.pack(self.g,self.kres,self.pair.residual,self.z)

    def mat(self,dz):
        dj = self.tile.apply(dz)
        du,dv = self.frame.tangents(dj)
        dg = np.stack((2*dot(self.u,du),np.sqrt(2)*(dot(du,self.v)+dot(self.u,dv)),2*dot(self.v,dv)),axis=-1)
        dk = np.einsum("...ajc,...jc->...a",self.kgrad,dj)*self.kon
        return self.pack(dg,dk,self.pair.mat(dj),dz)

    def adj(self,y):
        n,m,t = self.g.size,self.k.size,len(self.pair.residual)
        fg = self.sg*y[:n].reshape(self.g.shape)
        fk = self.sk*y[n:n+m].reshape(self.k.shape)
        fp = self.sp*y[n+m:n+m+t]
        h = n+m+t
        fg[self.ij] += self.peak*y[h]*self.spectral
        fk[self.ki] += self.reach_peak*y[h+1]
        if self.pi is not None:
            fp[self.pi] += self.reach_peak*y[h+2]
        dj = self.pair.adj(fp)
        dj += np.einsum("...a,...ajc->...jc",fk*self.kon,self.kgrad)
        fu = 2*fg[...,0,None]*self.u+np.sqrt(2)*fg[...,1,None]*self.v
        fv = np.sqrt(2)*fg[...,1,None]*self.u+2*fg[...,2,None]*self.v
        self.frame.adj(dj,fu,fv)
        return self.tile.adjoint(dj)+self.reg*y[h+3:]

    def stats(self):
        return dict(metric_operator=abs(self.worst),signed_eigenvalue=self.worst,
                    material=[float(self.tile.r[self.ij[0]]),float(self.tile.q[self.ij[1]])],
                    three_true_unit_entries=(self.g[self.ij]/np.array([1.,np.sqrt(2),1.])).tolist(),
                    maximum_abs_principal=float(np.max(abs(self.k))),
                    max_tested_signed_chord=self.pair.max_value,occupied_signed_balls=self.pair.occupied,
                    worst_tested_ordered=self.pair.witness,mutable_positive_pair_rows=len(self.pair.residual))


def solve(base,tile,z,original_metric,cloud,limit,cfg,settings):
    z = np.array(z,copy=True).ravel()
    idx = np.arange(tile.shape[0])[:,None,None]
    freq = ((np.arange(tile.shape[1])+1)//2)[None,:,None]
    pc = np.broadcast_to(1./np.sqrt(1+.22*idx**2+.11*freq**2),tile.shape).ravel()
    history = []
    damp,trust = cfg["damping"],cfg["trust_radius"]
    make = lambda v:PhysicalRows(base,tile,v,original_metric,cloud,limit,settings)
    row = make(z)
    for index in range(cfg["iterations"]):
        f = row.residual()
        op = LinearOperator((len(f),len(z)),matvec=lambda v:row.mat(pc*v),
                            rmatvec=lambda v:pc*row.adj(v),dtype=float)
        step = lsmr(op,-f,damp=damp,atol=2e-6,btol=2e-6,maxiter=cfg["krylov"])
        direction = pc*step[0]
        direction /= max(1.,np.max(abs(direction),initial=0.)/trust)
        cost = best = float(f@f)
        bestrow = None
        scale = 0.
        failed = []
        for a in (1.,.5,.25,.125,.0625):
            try:
                trial = make(z+a*direction)
                ft = trial.residual()
                value = float(ft@ft)
                if np.isfinite(value) and value<best:
                    bestrow,best,scale = trial,value,a
            except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as exc:
                failed.append([a,type(exc).__name__,str(exc)])
        history.append(dict(iteration=index,old_cost=cost,new_cost=best,scale=scale,
                            lsmr_iterations=int(step[2]),lsmr_stop=int(step[1]),trials_failed=failed,
                            before=row.stats(),after=None if bestrow is None else bestrow.stats()))
        if bestrow is not None:
            row = bestrow
            z += scale*direction
            damp = max(.0004,.85*damp)
            trust = min(cfg["trust_radius"],1.2*trust)
        else:
            damp=min(2.,2.1*damp)
            trust*=.7
    return z.reshape(tile.shape),history
