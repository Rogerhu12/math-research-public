"""Adjoin the newly developed true donors to the entire registered spatial bridge, preserving its anchor two-jets."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from types import SimpleNamespace
import r939_restore_the_five_physical_area_roots_repair_their_polar_ball_diameter_and_several_principal_curvatures_and_return_to_the_original_material_coordinates as saved
from r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder import Jet
geo=saved.geo;model=saved.model;old=saved.old;mix=saved.mix;PER=2*np.pi

def step(X):
    x=np.clip(X.a[0],0.,1.);return X.chain(x**3*(10+x*(-15+6*x)),30*x**2*(1-x)**2,60*x*(1-x)*(1-2*x))

def stop(x,width):
    # Identity at the seam, followed by a finite plateau. The saturation and its first two derivatives match.
    v=np.clip(x.a[0]/width,0.,1.)
    value=width*(v-2.5*v**4+3*v**5-v**6)
    first=1-10*v**3+15*v**4-6*v**5
    second=-30*v*v*(1-v)**2/width
    return x.chain(value,first,second)

def record(H,Z):
    # H has physical slots h,h_z,h_zz,h_phi,h_zphi,rho. Z is independent of normal angle.
    h,p,k,u,b,rho=H;z,zp,zu,zpp,_,_=Z.a
    return np.stack((h,zp*p,zp*zp*k+zpp*p,u,zp*b,rho))

def weight(H,S):
    h,p,k,u,b,rho=H;w,d,_,dd,_,_=S.a
    return np.stack((h*w,p*w+h*d,k*w+2*p*d+h*dd,u*w,b*w+u*d,rho*w))

def donor(p,Z,u,side):
    return record((p.left if side==0 else p.right).section(Z.a[0],u),Z)

def family_anchor(src,i,cfg,op):
    w,body,fprev,hc=model.restore(src,i,cfg,op)
    with np.load(src/f'area-equation-{i}.npz') as a:w.delta=a['shape']
    with np.load(src/f'new-outer-and-material-{i}.npz') as a:
        if not np.array_equal(a['parent_weights'],w.inner.weights):raise ValueError('Physical parent changed')
        f=model.blank(cfg);f.c[:]=a['labels']
    with np.load(src/f'meridian-map-{i}.npz') as a:
        base=model.clock.Basis(np.unique(a['knots'])[1:-1],a['cut'])
        d=model.clock.Density(base,a['coeff']);amp=float(a['amplitude'])
    return SimpleNamespace(w=w,prev=fprev,label=f,den=d,amp=amp,hard=hc)

def new_pair(data,t,cfg):
    op=cfg['outer'];hard=model.parent.native;sh=hard.Shoulder(data)
    p=model.arcs.Pair(hard.Pair(sh,t,cfg['moving_donors']['cap'],.045,op['r']),op)
    return p,model.parent.hard_cloud(p,(data['hardX'],data['hardN']))

class Interior:
    def __init__(self,left,right,p,weight_value,collars):
        self.nodes=left,right;self.weights=1-weight_value,weight_value;self.p=p
        self.positive_mix=False;self.collars=collars;self.r=0.;self.width=.00165;self.smooth=np.array([.00047,.00255])
        endpoint=lambda side:sum(t*getattr(w.w.p,side) for t,w in zip(self.weights,self.nodes))
        # The same anchor heights are used on each side of a time knot.
        p.lo=endpoint('lo');p.hi=endpoint('hi');width=p.hi-p.lo
        self.z=p.lo+width*np.asarray([0.,.15,.4,.7,1.])
        self.raw_breaks=np.unique(np.clip(np.concatenate([p.lo+width*(w.w.raw_breaks-w.w.p.lo)/(w.w.p.hi-w.w.p.lo) for w in self.nodes]),p.lo,p.hi))
    def support(self,z,u):
        p=self.p;mid=(z>=p.lo)&(z<=p.hi);H=np.empty((6,len(z)))
        for side,sel in ((0,z<p.lo),(1,z>p.hi)):
            if sel.any():H[:,sel]=donor(p,Jet(z[sel],1.),u[sel],side)
        if not mid.any():return H
        zz=z[mid];uu=u[mid];length=p.hi-p.lo;x=(Jet(zz,1.)-p.lo)/length;S=np.zeros((6,len(zz)))
        for w,node in zip(self.weights,self.nodes):
            pp=node.w.p;Z=pp.lo+(pp.hi-pp.lo)*x
            S+=w*record(node.w.support(Z.a[0],uu),Z)
        for side in (0,1):
            start='lo' if side==0 else 'hi';sgn=1. if side==0 else -1.
            dist=x if side==0 else 1-x
            reach,sat=self.collars[side];sel=dist.a[0]<reach
            if not sel.any():continue
            d=Jet.array(dist.a[:,sel]);A=1-step(d/reach);ds=sgn*stop(d,sat)
            pp=getattr(p,start)+length*ds
            diff=donor(p,pp,uu[sel],side)
            if self.positive_mix:diff-=S[:,sel]
            else:
                for w,node in zip(self.weights,self.nodes):
                    op=node.w.p;Z=getattr(op,start)+(op.hi-op.lo)*ds
                    diff-=w*donor(op,Z,uu[sel],side)
            S[:,sel]+=weight(diff,A)
        H[:,mid]=S;return H

class PhysicalFrame:
    def __init__(self,w,fields,den,amp,hard,cfg,t):
        self.w=w;self.p=w.p;self.hard=hard;self.prev,self.free=fields
        self.base=w.support;self.bump=0.;self.sites=[];self.co=np.array([])
        # A density in the same clamped nonnegative tensor basis, from the two bounding true frames.
        self.den=den;self.amp=amp;self.t=t;self.cfg=cfg
    def support(self,z,u):
        return self.base(z,u)+self.bump*self.area_change(z,u)+saved.local.summed(z,u,self.sites,self.co)
    def area_change(self,z,u):
        p=self.p;L=p.hi-p.lo;x=(z-p.lo)/L;v=(x-.025)/.95;valid=(v>0)&(v<1);v=np.clip(v,0,1)
        B=geo.BB;f=[B.deriv(i)(v)*valid/(.95*L)**i for i in range(3)]
        a=np.sin(2*u)**2;au=2*np.sin(4*u);auu=8*np.cos(4*u)
        return np.stack((f[0]*a,f[1]*a,f[2]*a,f[0]*au,f[1]*au,f[0]*(a+auu)))
    def material(self,initial):
        self.w.support=self.support;surface=mix.PreciseOuter(self.w)
        tr=model.clock.Transport(initial,self.den,self.amp)
        return saved.parent.Registered(mix.Surface(surface,self.prev,tr),self.free)

def interpolate(left,right,data,t,cfg):
    p,hc=new_pair(data,t,cfg)
    x=4*t-np.floor(4*t);theta=x**3*(10+x*(-15+6*x))
    w=Interior(left,right,p,theta,cfg['moving_donors']['collars'])
    fields=[]
    for attr in ('prev','label'):
        f=model.blank(cfg);f.c[:]=(1-theta)*getattr(left,attr).c+theta*getattr(right,attr).c;fields.append(f)
    D=model.clock.Density(left.den.b,(1-theta)*left.den.c+theta*right.den.c)
    return PhysicalFrame(w,fields,D,(1-theta)*left.amp+theta*right.amp,hc,cfg,t)
