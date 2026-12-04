"""Continue the saved Cauchy state along the *current* blended material reference, to its first parabolic circle."""
import numpy as np
from scipy.optimize import brentq
from flint import arb
import r938_restart_the_saved_diagonal_cauchy_fields_and_reconstruct_one_tensor_hermite_negative_shoulder_at_original_material_labels as native
from r938_measure_nonlocal_material_stretch_by_separating_the_ends_of_true_spatial_chords_on_the_full_fixed_polar_annulus import exact


def sign_box(model,a,b):
    old=model.old
    i=np.searchsorted(old.rk,(a+b)/2,side='right')-1
    x=exact(a).union(exact(b));L=exact(model.L);dx=exact(old.rk[i+1])-exact(old.rk[i])
    z=(x-exact(old.rk[i]))/dx;length=dx*L
    c=list(map(exact,old.poly[i]))
    def horner(co):
        val=arb(0)
        for t in reversed(co):val=val*z+t
        return val
    m=horner(c)
    v=exact(old.V[i])-length*z*horner([d/(j+1) for j,d in enumerate(c)])
    P=exact(old.P[i])+length*z*exact(old.V[i])-(length*z)**2*horner([d/((j+1)*(j+2)) for j,d in enumerate(c)])
    q=exact(model.hyp.q);v0=exact(model.hyp.v0);p0=exact(model.hyp.p0);arg=L*x*q
    pv=p0*arg.cosh()+v0*arg.sinh()/q
    vv=q*p0*arg.sinh()+v0*arg.cosh()
    width=exact(model.return_at)-exact(model.xh)
    t=(x-exact(model.xh))/width
    if a>=model.return_at:return m
    w=t**3*(10+t*(-15+6*t))
    ds=30*t**2*(1-t)**2/(width*L)
    dss=60*t*(1-t)*(1-2*t)/(width*L)**2
    return -(1-w)*q*q*pv+w*m-2*ds*(v-vv)-dss*(P-pv)


def negative_prefix(model,margin):
    x=np.unique(np.r_[np.linspace(model.xh,1,1401),model.rk[model.rk>=model.xh]])
    mu=model.p(x)[2];switch=np.flatnonzero(mu>=0)
    if len(switch)==0:raise ValueError('No parabolic transition at the requested end')
    i=int(switch[0]);root=brentq(lambda q:model.p(q)[2],x[i-1],x[i],xtol=8e-15)
    end=root-margin
    if not model.xh<end:raise ValueError('Cauchy band too short for the selected interior margin')
    edges=np.unique(np.r_[model.xh,model.rk[(model.rk>model.xh)&(model.rk<end)],end])
    leaves=[]
    def inspect(a,b,depth):
        box=sign_box(model,a,b)
        if box<0:
            leaves.append(float(box.upper()));return
        if depth>=24:raise ValueError('The chosen material interval has unresolved curvature sign')
        m=(a+b)/2;inspect(a,m,depth+1);inspect(m,b,depth+1)
    for a,b in zip(edges,edges[1:]):inspect(float(a),float(b),0)
    return end,dict(last_root_candidate=root,last_station=end,interval_boxes=len(leaves),
                    maximum_minus_second_upper=float(np.nextafter(max(leaves),np.inf)))


class Clock:
    def __init__(self,reference):self.M=reference
    def data(self,s):
        p,v,mu=self.M.p(s/self.M.L)
        if mu>=0:raise ValueError('An elliptic stage entered the negative evolution')
        return p,v,-mu,np.sqrt(-mu/p)


class Continue(native.Collar):
    def __init__(self,model,source,end,stations,max_step,cfl):
        f=native.original.Evolution.__new__(native.original.Evolution)
        with np.load(source) as z:
            self.u=f.u=z['u'];self.rho=f.rho=z['rho'];self.rhot=f.rhot=z['rhot']
            self.L=float(z['L']);assert self.L==model.L and abs(z['x'][-1]-model.xh)<2e-14
            f.state=z['terminal_residual'];f.body=z['terminal_frame']
            previous=z['radial_position_velocity_acceleration'][-1]
        self.n=f.n=len(self.u);f.theta=np.arange(f.n)*(2*np.pi/f.n);f.clock=Clock(model)
        f.f=np.fft.rfftfreq(f.n,1/f.n);f.filter=(f.f<=f.n//3).astype(float)
        f.max_speed=0.;f.max_cfl=0.;f.steps=f.rejections=0
        self.history=np.unique(np.r_[np.linspace(model.xh,end,stations),model.rk[(model.rk>model.xh)&(model.rk<end)]])
        self.raw=[];self.stats=[]
        for i,x in enumerate(self.history):
            if i:f.advance(float(self.L*self.history[i-1]),float(self.L*x),max_step,cfl)
            p,v,pp,q,cb,C,m,n,speed=f.physical_shapes(self.L*x,f.state)
            X,T,e,N=f.body
            raw=np.stack((X,self.L*T,self.L**2*n[:,None]*N))
            if i==0:
                self.restart_error=abs(raw-previous).max(axis=(1,2)).tolist()
                if max(self.restart_error)>1e-10:raise ValueError('The original terminal jets have not been restored')
            self.raw.append(raw)
            jets,second,stats=f.quantities(self.L*x)
            stats.update(x=float(x),s=float(.30+self.L*x),P=float(p),K=float(-pp/p),reference_v=float(v))
            self.stats.append(stats)
        self.raw=np.asarray(self.raw);self.frame=f.body;self.state=f.state;self.steps=f.steps
        self.maxcfl=f.max_cfl;self.prepare()
