"""One-dimensional harmonic-measure transport on the frozen eight-angle material and its Cartesian adjoint."""
import numpy as np
from r937_two_harmonic_coordinate_fields_for_the_original_eight_angle_material import TargetCoordinates
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,mesh,target


def target_measure(order):
    cut=np.unique(np.r_[LEFT,[float(v) for v in mesh()],RIGHT])
    cut=np.unique(np.concatenate([np.linspace(l,h,5) for l,h in zip(cut[:-1],cut[1:],strict=True)]))
    ref=TargetCoordinates(cut,order)
    a,b=cut[:-1],cut[1:];x,w=np.polynomial.legendre.leggauss(order)
    tv=((a+b)[:,None]+(b-a)[:,None]*x)/2
    w=((b-a)[:,None]*w/2).ravel();t=tv.ravel();w0=w>0;t=t[w0];w=w[w0]
    _,m,D=np.concatenate([np.asarray(target(t[j:j+160],np.zeros(3))) for j in range(0,len(t),160)],axis=1)
    U=ref.read(t,np.zeros_like(t))[:,0]
    if not np.isfinite(U).all() or np.min(m*D)<=0:raise ValueError('nonpositive target radial measure')
    mass=w*m*D
    return np.clip(U,0.,1.),mass/mass.sum(),dict(order=order,capacity=2*np.pi/ref.width,area=float(2*np.pi*mass.sum()),
                                  sampled_Dmax=float(D.max()),physical_input='original frozen eight-angle metric')


def cdf(x,w,where):
    ids=np.argsort(x);v=x[ids];mass=np.r_[0.,np.cumsum(w[ids])]
    return mass[np.searchsorted(v,where,side='right')]


class Witness:
    # Piecewise linear slope and quadratic primitive. Both endpoint slopes vanish,
    # making the constant extension compatible with arbitrary FE overshoot.
    def __init__(self,nodes,slope):
        self.x=np.asarray(nodes);self.s=np.asarray(slope)
        if self.x[0]!=0 or self.x[-1]!=1 or self.s[0] or self.s[-1] or np.max(abs(self.s))>1:
            raise ValueError('invalid 1-Lipschitz distribution witness')
        self.h=np.diff(self.x);self.a=np.diff(self.s)/self.h
        self.F=np.r_[0.,np.cumsum(self.h*(self.s[:-1]+self.s[1:])/2)]
    def at(self,u):
        x=np.clip(u,0.,1.);i=np.clip(np.searchsorted(self.x,x,side='right')-1,0,len(self.h)-1)
        t=x-self.x[i];f=self.F[i]+self.s[i]*t+.5*self.a[i]*t*t;df=self.s[i]+self.a[i]*t
        return f,np.where((u>0)&(u<1),df,0.)


def distribution(w,target_data,windows=(32,80)):
    x=np.clip(w['u'],0.,1.);mass=w['measure']/w['measure'].sum();t,p,_=target_data
    nodes=np.unique(np.r_[0.,1.,x,t]);left=nodes[:-1];dif=cdf(x,mass,left)-cdf(t,p,left)
    width=np.diff(nodes);W1=float(width@abs(dif));i=int(np.argmax(abs(dif)))
    rough=dict(wasserstein=W1,worst_cdf=float(dif[i]),worst_harmonic_value=float(left[i]),
               clipped_physical_mass=float(mass[(w['u']<0)|(w['u']>1)].sum()),continuous_result=False)
    offers=[]
    for n in windows:
        y=np.linspace(0.,1.,n+1);mid=(y[:-1]+y[1:])/2
        # Integrate the measured CDF difference on these intervals, splitting
        # at all sample atoms, so small sign lobes survive the witness selection.
        both=np.unique(np.r_[nodes,y]);m=(both[1:]+both[:-1])/2;d=cdf(x,mass,m)-cdf(t,p,m)
        bins=np.clip(np.searchsorted(y,m,side='right')-1,0,n-1)
        means=np.bincount(bins,weights=np.diff(both)*d,minlength=n)/np.diff(y)
        slopes=-np.tanh(means/max(5.e-5,.08*np.max(abs(means))))
        s=np.r_[0.,(slopes[1:]+slopes[:-1])/2,0.]
        f=Witness(y,s);value=float(mass@f.at(w['u'])[0]-p@f.at(t)[0])
        if abs(value)>W1+2.e-10:raise ArithmeticError('finite signed witness exceeded the exact empirical transport cost')
        offers.append((value,f))
    return rough,sorted(offers,key=lambda z:-z[0])


def one_adjoint(S,w,reference,f,derivative=True):
    t,prob,_=reference;m=w['measure']/np.sum(w['measure'])
    field,slope=f.at(w['u']);physical=m@field;fixed=prob@f.at(t)[0]
    value=float(physical-fixed)
    if not derivative:return value
    load=np.zeros(w['n']);np.add.at(load,w['idx'].ravel(),((m*slope)[:,None]*w['values']).ravel())
    nodes=np.zeros(w['n']);free=w['domains'][0];nodes[free]=w['solvers'][0](load[free])
    dp=np.einsum('nki,nk->ni',w['phi'],nodes[w['idx']]);inv=w['inv']
    z=np.einsum('nij,nj->ni',inv,w['Dy'][:,0]);v=np.einsum('nij,nj->ni',inv,dp)
    cross=v[:,:,None]*z[:,None,:]
    K=.5*(m*(field-physical))[:,None,None]*inv
    K+=.5*w['measure'][:,None,None]*(cross+cross.swapaxes(1,2)-np.einsum('ni,ni->n',dp,z)[:,None,None]*inv)
    g=np.zeros_like(S.q)
    for j in range(0,len(m),128):
        sl=slice(j,j+128);r,p=w['points'][sl].T;B=np.stack([S.columns(r,p,i) for i in (1,2)],axis=1)
        g+=2*np.einsum('nij,nia,njb->ab',K[sl],B,w['T'][sl],optimize=True)
    return value,g.ravel()
