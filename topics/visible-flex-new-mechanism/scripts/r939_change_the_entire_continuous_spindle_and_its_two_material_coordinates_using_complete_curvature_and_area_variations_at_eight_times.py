"""A single whole-time ambient correction and two-dimensional registration, with the true initial metric."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift as old
import r939_select_joint_cartesian_and_material_changes_by_both_physical_curvatures_two_rolling_balls_and_both_hard_energy_orders as legacy

ambient=old.coupled.core.ambient
root=old.coupled.root


def clock(t,stations):
    if not 0<=t<=1:raise ValueError('Time is outside the movie')
    j=int(np.clip(np.searchsorted(stations,t,side='right')-1,0,len(stations)-2))
    u=old.ease((t-stations[j])/(stations[j+1]-stations[j]))
    w=np.zeros(len(stations));w[j]=1-u;w[j+1]=u
    return w[1:]


def mass(x,u):
    stations,ia=np.unique(x,return_inverse=True)
    az=np.unique(u)
    if len(stations)*len(az)!=len(x):raise ValueError('Uniform cyclic times an ordered radial grid is required')
    w=np.diff(stations);b=np.r_[.5*w[0],.5*(w[:-1]+w[1:]),.5*w[-1]]
    return b[ia]*old.TAU/len(az)


def block(F,idx):
    return {k:v[idx] for k,v in F.items() if k in ('X','T','acc','N','K','I')}


def sites(score,count,stable):
    order=np.argsort(score)
    return np.unique(np.r_[order[-count:],np.arange(0,len(score),max(1,len(score)//stable))])


class Frame:
    def __init__(self,space,layer,init,F,R,x,u,t,hard,weights,op):
        self.t,self.hard,self.op=t,hard,op
        self.clock=clock(t,np.asarray(op['time_stations']))
        W=np.linalg.inv(np.linalg.cholesky(R['I']))
        m=np.linalg.eigvalsh(W@F['I']@W.transpose(0,2,1))
        score=np.max(abs(np.log(m)),axis=1)
        idx=sites(score,op['hot'],op['spread'])
        self.full=space.make(F);self.sub=space.make(block(F,idx))
        self.mat=legacy.metrics.Material(init,x[idx],u[idx],layer,block(R,idx))
        self.w=weights
        self.area0=float(weights@np.sqrt(np.linalg.det(R['I'])))
        self.idx=idx

    def measure(self,c,a,r,full=True):
        Y=self.full.read(c);W={k:v[self.idx] for k,v in Y.items()}
        mu,V=self.mat.read(a,W['I'])
        den=np.sqrt(np.linalg.det(Y['I']))
        area=float(self.w@den)/self.area0-1
        cl=legacy.prior.phys.cloud(Y['X'],Y['N'],self.hard,r)
        m=float(abs(np.log(mu)).max());bend=float(abs(Y['K']).max());depth=max(d['depth'] for d in cl['ordered'])
        out=dict(t=self.t,log_gram=m,gram=float(abs(mu-1).max()),mu=[float(mu.min()),float(mu.max())],
                 peak_curvature=bend,area_error=area,ball_depths=[d['depth'] for d in cl['ordered']])
        terms=np.maximum([m,bend*r-1,abs(area),depth/r],0.)
        return out,terms,(Y,W,mu,V,den,cl)

    def cuts(self,c,a,state,r):
        Y,W,mu,V,den,cl=state
        for j in sites(np.max(abs(np.log(mu)),axis=1),self.op['metric_cuts'],19):
            for k in (0,1):
                lam=mu[j,k];v=V[j,:,k]
                dc,da=self.mat.row(j,v,lam,W,self.sub,a)
                for sign in (-1,1):
                    yield 0,sign*np.log(lam),sign*dc/lam,sign*da/lam
        score=np.max(abs(Y['K']),axis=1)
        for j in sites(score,self.op['curvature_cuts'],22):
            for k in (0,1):
                val=Y['K'][j,k];sg=1 if val>=0 else -1
                yield 1,r*abs(val)-1,r*sg*self.full.bend_row(Y,j,k),None
        factor=self.w*den/self.area0
        stress=factor[:,None,None]*(np.linalg.inv(Y['I'])@Y['T'])
        dA=self.full.pull(stress);area=float(factor.sum()-1)
        for sign in (-1,1):yield 2,sign*area,sign*dA,None
        for sign,record in zip((-1,1),cl['ordered']):
            yield 3,record['depth']/r,legacy.ball_gradient(self.full,Y,self.hard,record,sign,r)/r,None


class Fit:
    def __init__(self,frames,space,layer,op):
        self.frames,self.space,self.layer,self.op=frames,space,layer,op
        self.sym=legacy.Symmetry(space)
        self.nphys=self.sym.nc;self.n=self.nphys+layer.c.size
        self.na=len(op['time_stations'])-1
        self.nc=self.na*self.n
        widths=np.array([space.knots[i+6]-space.knots[i] for i in range(3,space.nr-3)])
        self.cs=np.repeat(op['minimum_trust']+op['width_trust']*widths**2,space.na//2*3)
        self.ls=np.minimum(layer.box,op['label_trust'])
        self.scale=np.r_[self.cs,self.ls.ravel()]

    def read(self,C,A):
        out=[];states=[];v=[]
        for f in self.frames:
            c=np.tensordot(f.clock,C,axes=1);a=np.tensordot(f.clock,A,axes=1)
            row,b,state=f.measure(c,a,self.op['r'])
            out.append(row);states.append((c,a,state));v.append(b)
        v=np.array(v);w=np.asarray(self.op['weights'])
        objective=float(w@(v.mean(axis=0)+self.op['worst_weight']*v.max(axis=0)))
        return dict(objective=objective,frames=out,component_max=v.max(axis=0).tolist()),states

    def certificates(self,C,A):
        cb=[];ab=[]
        for c,a in zip(C,A):
            cb.append(self.space.bound(c)[0]);self.layer.c[:]=a
            ab.append(self.layer.norm_bound())
        return [float(max(cb)),float(max(ab))]

    def step(self,C,A,stalls):
        oldstate,states=self.read(C,A);rows=[];rhs=[]
        nf=len(self.frames);total=self.nc+4*(nf+1)
        def push(j,kind,dc,da,val,weight):
            local=np.r_[self.sym.fold(dc),np.zeros(self.layer.c.size) if da is None else da.ravel()]*self.scale
            g=np.zeros(total)
            for i,w in enumerate(weight):
                if w:g[i*self.n:(i+1)*self.n]=w*local
            g[self.nc+4*j+kind]=-1
            rows.append(sparse.csr_matrix(g));rhs.append(-val)
        for j,(f,(c,a,st)) in enumerate(zip(self.frames,states)):
            for kind,val,dc,da in f.cuts(c,a,st,self.op['r']):push(j,kind,dc,da,val,f.clock)
            for k in range(4):
                g=np.zeros(total);g[self.nc+4*j+k]=1;g[self.nc+4*nf+k]=-1
                rows.append(sparse.csr_matrix(g));rhs.append(0.)
        w=np.asarray(self.op['weights'])
        cost=np.r_[np.zeros(self.nc),np.tile(w/nf,nf),self.op['worst_weight']*w]
        bounds=[];trust=self.op['trust_stages'][min(stalls,len(self.op['trust_stages'])-1)]
        for a in A:
            bounds.extend([(-trust,trust)]*self.nphys)
            lo=np.maximum(-trust,(-self.layer.box-a)/self.ls);hi=np.minimum(trust,(self.layer.box-a)/self.ls)
            bounds.extend(zip(lo.ravel(),hi.ravel()))
        bounds.extend([(0,None)]*(4*(nf+1)))
        # A small absolute-control cost removes undetermined saturated coefficients in weakly measured cells.
        F=sparse.vstack(rows,format='csr');Id=sparse.eye(self.nc,format='csr')
        padding=sparse.csr_matrix((self.nc,total-self.nc))
        absrows=sparse.vstack((sparse.hstack((Id,padding,-Id)),sparse.hstack((-Id,padding,-Id))))
        F=sparse.vstack((sparse.hstack((F,sparse.csr_matrix((F.shape[0],self.nc)))),absrows),format='csr')
        cost=np.r_[cost,np.full(self.nc,self.op['l1']/self.nc)]
        res=linprog(cost,A_ub=F,b_ub=np.r_[rhs,np.zeros(2*self.nc)],bounds=bounds+[(0,None)]*self.nc,method='highs')
        if not res.success:
            return C,A,dict(before=oldstate,reason=res.message,accepted=0.,trials=[]),np.zeros_like(C),np.zeros_like(A)
        vec=res.x[:self.nc].reshape(self.na,self.n)*self.scale
        dC=np.array([self.sym.expand(v[:self.nphys]) for v in vec]);dA=vec[:,self.nphys:].reshape(A.shape)
        trials=[]
        for rate in self.op['rates']:
            c=C+rate*dC;a=A+rate*dA;cert=self.certificates(c,a);reasons=[]
            if max(cert)>=self.op['derivative_limit']:
                trials.append(dict(rate=rate,certificate=cert,reasons=['global_derivative']));continue
            new,_=self.read(c,a)
            for i,name in enumerate(('spectrum','curvature','area','ordered_balls')):
                if new['component_max'][i]>oldstate['component_max'][i]+self.op['leeway'][i]:
                    reasons.append(name)
            if new['objective']>=oldstate['objective']-self.op['minimum_gain']:reasons.append('objective')
            trials.append(dict(rate=rate,certificate=cert,reasons=reasons,**new))
            if not reasons:
                return c,a,dict(before=oldstate,accepted=rate,linear=float(res.fun),trials=trials),dC,dA
        return C,A,dict(before=oldstate,accepted=0.,linear=float(res.fun),trials=trials),dC,dA
