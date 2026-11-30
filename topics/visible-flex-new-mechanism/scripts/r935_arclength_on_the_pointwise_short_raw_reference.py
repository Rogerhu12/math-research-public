"""Arclength registration and endpoint-compatible twist on one fixed circumference metric."""
import numpy as np
from scipy.interpolate import CubicSpline,BPoly
from r885_complete_named_scientific_operands import aid,sha,raw
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push
from r933_two_positive_area_inverses_and_physical_pullback import Coordinates,periodic_inverse
from r933_positive_fourier_density_and_both_marginals import Field,frequencies,h_basis,prod
from r935_postregistered_shell_and_clamped_spatial_jets import Shell


def pull(six,p_y,p_a,p_yy,p_ya,p_aa,beta):
    """Pull an actual Cartesian two-jet through (y,a) -> (y,p); retain the original rotation convention."""
    shape=six.shape[:-2]
    n=int(np.prod(shape))
    J=np.zeros((n,2,2));J[:,0,0]=1.;J[:,1,0]=np.ravel(p_y);J[:,1,1]=np.ravel(p_a)
    H=np.zeros((n,2,2,2));H[:,1,0,0]=np.ravel(p_yy);H[:,1,1,1]=np.ravel(p_aa)
    H[:,1,0,1]=np.ravel(p_ya);H[:,1,1,0]=np.ravel(p_ya)
    out=push(six.reshape(n,6,3),J,H,float(beta)).reshape(*shape,6,3)
    if not np.isfinite(out).all():raise ArithmeticError('nonfinite arclength pullback')
    return out


class RawSurface:
    """Read the accepted shape in the original physical angle before its frozen reference chart."""
    def __init__(self,shell):
        self.shell=shell;self.base=shell.base;self.book=shell.book;self.old=self.base.prepared()
    def read(self,y,theta):
        y,theta=np.broadcast_arrays(y,theta)
        if isinstance(self.shell,Shell) and not self.shell.labels:
            return self.base.raw(y,theta)
        def compute():
            a,ay,ap,ayy,ayp,app=self.old.angle(y,theta,True)
            z=self.shell.orbit(y,a,0.)['six']
            return pull(z,ay,ap,ayy,ayp,app,0.)
        return self.book.unit('actual accepted shape in the original physical angle',
                              [self.shell.tag(),aid(y),aid(theta)],compute)


def constant_normalized(c):
    """All nonconstant Fourier coefficients vanish in a hard boundary two-jet."""
    m=c.shape[-1]//2
    c[...,:m]=0.;c[...,m+1:]=0.
    return c


def arclength_field(surface,cuts,modes,count,floor):
    p=2*np.pi*np.arange(count)/count
    if modes*2>=count or floor<=0:raise ValueError('invalid speed approximation')
    Y=surface.read(cuts[:,None],p[None,:]);t=Y[...,2,:];v=np.linalg.norm(t,axis=-1)
    if not np.isfinite(v).all() or v.min()<=floor:raise ArithmeticError('invalid actual speed at fit nodes')
    h=np.sqrt(v-floor);hy=np.sum(t*Y[...,4,:],axis=-1)/(2*v*h)
    values=frequencies(h,modes);slopes=frequencies(hy,modes)
    curvature=np.gradient(slopes,cuts,axis=0,edge_order=2)
    jets=np.stack((values,slopes,curvature),axis=1)
    for i in (0,-1):constant_normalized(jets[i])
    jets[:,:,modes]=jets[:,:,modes].real
    for i in range(1,modes+1):
        c=.5*(jets[:,:,modes+i]+jets[:,:,modes-i].conj())
        jets[:,:,modes+i]=c;jets[:,:,modes-i]=c.conj()
    parts=[]
    for i,(a,b) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        c=h_basis(a,b,jets[i],jets[i+1]);sq=prod(c,c);sq[0,2*modes]+=floor;parts.append(sq)
    f=Field(cuts,parts)
    return Coordinates(f,f,lambda y,d:np.zeros_like(y),dict(nu_floor=floor,positive_n_floor=floor)),Y,p


def normalized_modes(chart,y,order):
    f=chart.n;c=f.coefficients(y)
    out=np.zeros((len(y),2*order+1),complex)
    nonzero=f.ks!=0
    out[:,f.ks[nonzero]+order]=c[:,nonzero]/(1j*f.ks[nonzero][None,:]*c[:,f.m,None].real)
    return out


class Registration:
    def __init__(self,shell,nodes,modes,count,floor,blend,twist,identity=False,normalize=0.):
        self.parent=shell;self.base=shell.base;self.book=shell.book
        self.raw_surface=RawSurface(shell);self.old=self.raw_surface.old
        self.blend=float(blend);self.twist=float(twist);self.identity=bool(identity)
        self.normalize=float(normalize);self.anchor_xyz=np.array([.25,0.,47./40])
        if not 0.<=self.normalize<=1.:raise ValueError('invalid physical circumference scale')
        self.nodes=np.asarray(nodes,float)
        if not (0<=self.blend<=1 and np.isfinite(self.twist)):raise ValueError('angle map must remain positive')
        self.arc,Y,p=arclength_field(self.raw_surface,self.nodes,modes,count,floor)
        self.mode_count=max(self.arc.n.m,self.old.n.m)
        fixed=self.base.reference(self.nodes)
        self.scale_poly=None;self.scale_bound=0.
        if self.normalize:
            radius=fixed['material_radius']
            parent_speed=np.linalg.norm(Y[...,2,:],axis=-1)
            length=parent_speed.mean(axis=1)
            length_prime=np.mean(np.sum(Y[...,2,:]*Y[...,4,:],axis=-1)/parent_speed,axis=1)
            # This clamped finite fit is an actual spatial candidate. Its interior
            # scale-derivative data are selected from the NEW fixed radius values.
            dprime=np.gradient(radius,self.nodes,edge_order=2)
            val=np.log(radius/length);first=dprime/radius-length_prime/length
            second=np.gradient(first,self.nodes,edge_order=2)
            data=np.stack((val,first,second),axis=1)*self.normalize;data[[0,-1]]=0.
            self.scale_poly=BPoly.from_derivatives(self.nodes,data)
            self.scale_bound=float(np.expm1(np.max(abs(self.scale_poly.c))))
            if not np.isfinite(self.scale_bound):raise ArithmeticError('unbounded physical scale polynomial')
            Y=self.scaled(Y,self.nodes[:,None])
        _,ay,ap,*_=self.angle(self.nodes[:,None],p[None,:])
        g=np.sum(Y[...,2,:]**2,axis=-1);f=np.sum(Y[...,1,:]*Y[...,2,:],axis=-1)
        mixed=np.mean(f-(ay/ap)*g,axis=1);mean_g=np.mean(g/ap,axis=1)
        vel=(fixed['F']-mixed)/mean_g
        if not np.isfinite(vel).all() or mean_g.min()<=0:raise ArithmeticError('invalid angular mean Gram')
        vel[[0,-1]]=0.
        speed=CubicSpline(self.nodes,vel,bc_type=((1,0.),(1,0.)))
        self.primitive=speed.antiderivative();self.anchor=float(self.primitive(0.))
        self.debt=float(self.primitive(1.)-self.anchor)
        self._tag=['R935 short rotational tensor, physical arclength registration and clamped radius adjustment',
                   shell.tag(),aid(self.nodes),modes,count,floor,blend,twist,identity,self.normalize]
        scale=1. if self.scale_poly is None else np.exp(self.scale_poly(self.nodes))[:,None]
        self.fit=dict(max_fit_speed_error=float(abs(scale*self.arc.n.value(self.nodes[:,None],p[None,:])-np.sqrt(g)).max()),
                      unconstrained_scalar_twist=self.debt,scale_ratio_bound=self.scale_bound,
                      chord_speed_range=[float(np.sqrt(g).min()),float(np.sqrt(g).max())],
                      fixed_target_radius=fixed['material_radius'].tolist(),nodes=self.nodes.tolist(),
                      raw_mean_speed=np.sqrt(g).mean(axis=1).tolist(),raw_schur_range=None)
        # Invariant of every angular re-registration that preserves this family of parallels.
        v=Y[...,1,:]-f[...,None]*Y[...,2,:]/g[...,None]
        ratio=np.sum(v*v,axis=-1)/(fixed['m']/fixed['material_radius'])[:,None]**2
        idx=np.unravel_index(abs(ratio-1.).argmax(),ratio.shape)
        self.fit['raw_schur_range']=[float(ratio.min()),float(ratio.max())]
        self.fit['raw_schur_peak']=dict(y=float(self.nodes[idx[0]]),raw_angle=float(p[idx[1]]),ratio=float(ratio[idx]))
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):
        old=self.parent.added_displacement()
        # The fixed cap contains a stationary point within .10 of this anchor at phase zero.
        parent_d=1./65536+.07*float(np.sum(abs(self.base.q)))+abs(self.base.amplitude())+old
        return old+self.scale_bound*(2.919+2*parent_d+.10)
    def scaled(self,Y,y):
        if self.scale_poly is None:return Y
        l=self.scale_poly(y);ly=self.scale_poly(y,1);lyy=self.scale_poly(y,2)
        a=np.exp(l)[...,None];b=a*ly[...,None];c=a*(lyy+ly*ly)[...,None]
        P=Y[...,0,:]-self.anchor_xyz
        return np.stack((self.anchor_xyz+a*P,b*P+a*Y[...,1,:],a*Y[...,2,:],
                         c*P+2*b*Y[...,1,:]+a*Y[...,3,:],
                         b*Y[...,2,:]+a*Y[...,4,:],a*Y[...,5,:]),axis=-2)
    def angle(self,y,p):
        y,p=np.broadcast_arrays(y,p)
        old=self.old.angle(y,p,True)
        if self.identity:
            z=np.zeros_like(p);new=(p,z,np.ones_like(p),z,z,z)
        else:new=self.arc.angle(y,p,True)
        return tuple((1.-self.blend)*a+self.blend*b for a,b in zip(old,new,strict=True))
    def shift(self,y):
        a,b=self.primitive,self.debt
        vals=(a(y)-self.anchor-b*y**3*(10-15*y+6*y*y),
              a(y,1)-30*b*y*y*(1-y)**2,a(y,2)-60*b*y*(1-y)*(1-2*y))
        return tuple(self.twist*np.where((y==0.)|(y==1.),0.,v) for v in vals)
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def compute():
            x=y.ravel();want=p.ravel()+beta
            shift,d,dd=self.shift(x)
            h=(1.-self.blend)*normalized_modes(self.old,x,self.mode_count)
            if not self.identity:h+=self.blend*normalized_modes(self.arc,x,self.mode_count)
            ks=1j*np.arange(-self.mode_count,self.mode_count+1)
            def forward(v):return v+np.real(np.sum(h*np.expm1(v[:,None]*ks),axis=1))
            theta=periodic_inverse(forward,want+shift)
            edge=(x==0.)|(x==1.);theta[edge]=want[edge]
            a,ay,ap,ayy,ayp,app=self.angle(x,theta)
            if not np.isfinite(ap).all() or np.any(ap<=0):raise ArithmeticError('nonpositive complete angle map')
            py=(d-ay)/ap;pa=1./ap
            pyy=(dd-ayy-2.*ayp*py-app*py*py)/ap
            pya=-(ayp+app*py)*pa/ap;paa=-app*pa*pa/ap
            hard=max((float(abs(z[edge]-w).max()) for z,w in
                      ((py,0.),(pa,1.),(pyy,0.),(pya,0.),(paa,0.))),default=0.) if edge.any() else 0.
            for z,w in ((py,0.),(pa,1.),(pyy,0.),(pya,0.),(paa,0.)):z[edge]=w
            raw=self.scaled(self.raw_surface.read(x,theta),x)
            six=pull(raw,py,pa,pyy,pya,paa,beta).reshape(*y.shape,6,3)
            return dict(six=six,hard_end_debit=hard,angle_root_residual=float(abs(a-want-shift).max()))
        return self.book.unit('positive full actual circumferential re-registration and shell six-jet',
                              [self.tag(),aid(y),aid(p),float(beta)],compute)
