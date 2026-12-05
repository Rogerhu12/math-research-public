"""Select and verify actual spatial and material changes using one initial induced metric."""
import numpy as np
from scipy.optimize import linprog
import r939_compute_the_registered_dirichlet_and_area_stresses_of_an_integrable_spatial_displacement_and_the_full_two_label_metric_derivative as metrics

prior=metrics.prior


class Symmetry:
    """Keep only the horizontal half-turn of the old body."""
    def __init__(self,space):
        self.space=space
        if space.na%2:
            raise ValueError('The spline half-turn must be a rotation of its control indices')
        self.sign=np.array([-1.,-1.,1.])
        self.nc=space.size*3//2

    def expand(self,a):
        c=np.asarray(a).reshape(-1,self.space.na//2,3)
        return np.concatenate((c,c*self.sign),axis=1).reshape(self.space.shape)

    def fold(self,g):
        v=g.reshape(-1,self.space.na,3)
        n=self.space.na//2
        return (v[:,:n]+v[:,n:]*self.sign).ravel()


def sample_rays(values,n):
    score=np.max(values,axis=1)
    # Include an angularly/radially dispersed set as well as the actual highest values.
    j=np.unique(np.r_[np.argsort(score)[-n:],np.arange(0,len(score),max(1,len(score)//55))])
    for i in j:
        for k in (0,1):
            yield i,k


def ball_gradient(field,W,hard,record,sign,r):
    hX,hN=hard;n=len(W['X']);count=n+len(hX);reflect=np.array([1.,1.,-1.])
    def lift(i):
        k=i%count
        refl=reflect if i>=count else np.ones(3)
        X,N=(W['X'][k],W['N'][k]) if k<n else (hX[k-n],hN[k-n])
        return k,refl*X,refl*N,refl
    i,X,N,ri=lift(record['source']);j,Y,_,rj=lift(record['target'])
    d=X+sign*r*N-Y
    e=d/np.linalg.norm(d)
    g=np.zeros(field.space.shape)
    if i<n:
        g-=field.single(0,i)[:,None]*(ri*e)
        g-=sign*r*field.normal_row(W,i,ri*e)
    if j<n:
        g+=field.single(0,j)[:,None]*(rj*e)
    return g


class Problem:
    def __init__(self,field,material,mesh,initial,hard,physical_guard,options):
        self.F=field;self.m=material;self.mesh=mesh
        self.initial=initial;self.hard=hard;self.guard=physical_guard;self.op=options
        self.sym=Symmetry(field.space)
        self.zero=np.zeros(field.space.shape)
        self.names=('gram','curvature','full_ratio','area','capacity','ball')
        self.weights=np.asarray(options['weights'])
        self.nr=self.sym.nc
        self.nl=material.layer.c.size

    def read(self,c,a,R=None):
        W=self.F.read(c)
        mu,ray=self.m.read(a,W['I'])
        H=self.guard.read(c)
        if R is None:
            R=self.mesh.read(c)
        scalars,_=self.mesh.scalars(R,self.initial,False)
        cloud=prior.phys.cloud(W['X'],W['N'],self.hard,self.op['r'])
        v=np.array([abs(mu-1).max(),max(abs(W['K']).max(),abs(H['K']).max())-self.op['B'],
                    scalars['full_ratio']-1,abs(scalars['area_error']),abs(scalars['capacity_error']),
                    max(v['depth'] for v in cloud['ordered'])])
        value=float(self.weights@np.maximum(v,0.))
        report=dict(gram=v[0],curvature=v[1]+self.op['B'],full_ratio=v[2]+1,
                    area=float(R['area']),area_error=scalars['area_error'],capacity_error=scalars['capacity_error'],
                    cloud=cloud,mu=[mu.min(),mu.max()],objective=value)
        return report,(W,H,mu,ray,R)

    def step(self,c,a,R):
        op=self.op
        old,state=self.read(c,a,R)
        W,H,mu,rays,R=state
        rows=[];rhs=[];zphys=self.zero;zlabel=np.zeros_like(a)
        def send(k,value,dc,da=zlabel):
            x=np.zeros(self.nr+self.nl+len(self.names))
            x[:self.nr]=self.sym.fold(dc)
            x[self.nr:self.nr+self.nl]=da.ravel()
            x[self.nr+self.nl+k]=-1
            rows.append(x);rhs.append(-value)
        for j,k in sample_rays(abs(mu-1),op['metric_sites']):
            dc,da=self.m.row(j,rays[j,:,k],mu[j,k],W,self.F,a)
            for s in (-1.,1.):
                send(0,s*(mu[j,k]-1),s*dc,s*da)
        for field,Y in ((self.F,W),(self.guard,H)):
            for j,k in sample_rays(abs(Y['K']),op['curvature_sites']):
                s=np.sign(Y['K'][j,k])
                send(1,abs(Y['K'][j,k])-op['B'],s*field.bend_row(Y,j,k))
        vals,cuts=self.mesh.scalars(R,self.initial,True)
        for value,gradient in cuts['energy']:
            send(2,value,gradient)
        for s in (-1.,1.):
            send(3,s*vals['area_error'],s*cuts['area'])
            send(4,s*vals['capacity_error'],s*cuts['capacity'])
        for sign,rec in zip((-1.,1.),old['cloud']['ordered']):
            send(5,rec['depth'],ball_gradient(self.F,W,self.hard,rec,sign,op['r']))
        sp=self.F.space
        widths=np.array([sp.knots[i+6]-sp.knots[i] for i in range(3,sp.nr-3)])
        scale=np.repeat(np.minimum(op['spatial_trust'],op['minimum_trust']+op['radial_trust']*widths**2),sp.na//2*3)
        az=np.minimum(self.m.layer.box,op['label_trust'])
        scale=np.r_[scale,az.ravel()]
        F=np.asarray(rows);F[:,:self.nr+self.nl]*=scale
        lower=np.maximum(-1.,(-self.m.layer.box-a).ravel()/az.ravel())
        upper=np.minimum(1.,(self.m.layer.box-a).ravel()/az.ravel())
        bounds=[(-1.,1.)]*self.nr+list(zip(lower,upper))+[(0.,None)]*len(self.names)
        result=linprog(np.r_[np.zeros(self.nr+self.nl),self.weights],A_ub=F,b_ub=rhs,bounds=bounds,method='highs')
        if not result.success:
            return c,a,R,dict(before=old,accepted=0.,reason=result.message,trials=[]),np.zeros_like(c),zlabel
        dc=self.sym.expand(scale[:self.nr]*result.x[:self.nr])
        da=az*result.x[self.nr:self.nr+self.nl].reshape(a.shape)
        trials=[]
        for f in op['rates']:
            y=c+f*dc;label=a+f*da
            bound,_=sp.bound(y)
            self.m.layer.c[:]=label
            label_bound=self.m.layer.norm_bound()
            if bound>=op['ambient_limit'] or label_bound>=op['label_limit']:
                trials.append(dict(rate=f,ambient_bound=bound,label_bound=label_bound,reason='global_differential_bound'))
                continue
            new,data=self.read(y,label)
            reason=[]
            if new['curvature']>old['curvature']+op['bend_leeway']:reason.append('curvature')
            if new['full_ratio']>old['full_ratio']+op['energy_leeway']:reason.append('energy')
            if new['gram']>old['gram']+op['gram_leeway']:reason.append('material')
            if new['objective']>=old['objective']-op['min_progress']:reason.append('objective')
            trials.append(dict(rate=f,ambient_bound=bound,label_bound=label_bound,reason=reason,**new))
            if not reason:
                return y,label,data[-1],dict(before=old,after=new,accepted=f,trials=trials,linear_value=result.fun),dc,da
        self.m.layer.c[:]=a
        return c,a,R,dict(before=old,accepted=0.,trials=trials,reason='finite_trial',linear_value=result.fun),dc,da
