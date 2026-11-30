"""A positive radial material map with two fixed open hard collars and a faithful scale-four reference."""
import numpy as np
from scipy.interpolate import BSpline
from r859_material_two_jets_with_variations import variable
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    ORD,EXT,layout,base,flat_weight,integral,MUMIN,RAD,MAXANGLE,START,glyph)
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import norm

def fixed_points(s,p):
    """The original scale-four field evaluated on paired labels, including the initial bend."""
    s,p=np.broadcast_arrays(s,p);a=variable(s,(1,0,0));ang=variable(p,(0,1,0))
    x,y,z=base(a,ang);c,j=integral(x-START,RAD,MAXANGLE,MUMIN)
    low=z-flat_weight(z)*j;u=x+flat_weight(low)*(START+c-x)
    mark=glyph(x,y).where(s>=layout()[3],0.);xyz=(u,y,low+mark)
    return np.stack([np.stack([np.broadcast_to(w.at(i,k),s.shape) for w in xyz],axis=-1)
                     for i,k in ORD],axis=-2)

def radial_knots():
    a=EXT+.016;b=layout()[3]-1/64
    inner=np.unique(np.r_[np.linspace(a,b,10),layout()[:3],1.6781911155844507,1.7772140993574417])
    inner=inner[(inner>a)&(inner<b)]
    return np.r_[np.repeat(a,6),inner,np.repeat(b,6)]

class Clock:
    def __init__(self,order=4):
        self.knots=radial_knots();n=len(self.knots)-6;self.order=order
        self.rad=BSpline(self.knots,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.dim=(n-6,1+2*order)
    def basis(self,s,p):
        s,p=np.broadcast_arrays(s,p);a,b=self.knots[5],self.knots[-6]
        active=(s>a)&(s<b);x=np.clip(s,a,b)
        radial=[self.rad(x,nu=i)*active[...,None] for i in range(3)];angles=[]
        for i in range(3):
            h=[np.ones_like(p) if i==0 else np.zeros_like(p)]
            for k in range(1,self.order+1):
                h.extend([k**i*np.cos(k*p+i*np.pi/2),k**i*np.sin(k*p+i*np.pi/2)])
            angles.append(np.stack(h,axis=-1))
        return np.stack([(radial[i][...,None]*angles[j][...,None,:]).reshape(s.shape+(-1,)) for i,j in ORD],axis=-2)
    def lower_speed(self,c):
        co=np.pad(np.asarray(c).reshape(self.dim),((3,3),(0,0)))
        d=BSpline(self.knots,co,5).derivative().c[:len(co)-1]
        p=np.arange(128)*2*np.pi/128
        ang=[np.ones(128)]
        for k in range(1,self.order+1):ang.extend((np.cos(k*p),np.sin(k*p)))
        value=1+d@np.array(ang);freq=np.repeat(np.arange(1,self.order+1)**2,2)
        second=abs(d[:,1:])@freq
        # The linear-interpolation error at the minimum is bounded by h^2 max|f''|/8.
        return float(min(1.,np.min(value.min(axis=1)-second*(2*np.pi/128)**2/8)))
    def value(self,s,p,c,F=None):
        if F is None:F=self.basis(s,p)
        a=F@np.asarray(c).ravel();a[...,0]+=s;a[...,1]+=1.
        return a
    def inverse(self,target,p,c):
        a,b=self.knots[5],self.knots[-6];target,p=np.broadcast_arrays(target,p)
        take=(target>a)&(target<b);out=target.copy()
        if not np.any(take):return out
        x=target[take];ang=p[take];lo=np.full_like(x,a);hi=np.full_like(x,b)
        z=np.clip(x,a,b)
        for _ in range(40):
            P=self.value(z,ang,c);v=P[:,0]-x
            if np.max(abs(v))<2.e-13:break
            lo=np.where(v<0,z,lo);hi=np.where(v>0,z,hi)
            nz=z-v/P[:,1];good=(nz>=lo)&(nz<=hi)&np.isfinite(nz)
            z=np.where(good,nz,(lo+hi)/2)
        out[take]=z;return out

def pullback(F,P):
    X,T,V,A,B,C=np.moveaxis(F,-2,0)
    _,u,v,uu,uv,vv=[a[...,None] for a in np.moveaxis(P,-1,0)]
    return np.stack([X,T*u,V+T*v,A*u*u+T*uu,B*u+A*u*v+T*uv,
                     C+2*B*v+A*v*v+T*vv],axis=-2)

def registered_six(Y,P):
    i,ps,pp,pss,psp,ppp=np.moveaxis(P,-1,0);u=1/ps;v=-pp/ps
    return pullback(Y,np.stack((i,u,v,-pss*u**3,-(pss*v+psp)*u*u,-(pss*v*v+2*psp*v+ppp)*u),axis=-1))

def gram_data(Y,F):
    G=Y[:,1:3]@Y[:,1:3].transpose(0,2,1);g=F[:,1:3]@F[:,1:3].transpose(0,2,1)
    W=np.linalg.inv(np.linalg.cholesky(g));ev=np.linalg.eigvalsh(W@G@W.transpose(0,2,1))
    den=np.sqrt(g[:,[0,1],[0,1]]);comp=(G-g)/(den[:,:,None]*den[:,None,:])
    return G,g,ev,comp

def co_state(mesh,q,t,coeff,tau):
    old,packet=mesh.sample(q,t,tau);Y=packet[0]
    if not hasattr(mesh,'material_clock'):
        mesh.material_clock=Clock();rs=np.repeat(mesh.s,mesh.na);pp=np.tile(mesh.p,mesh.ns)
        mesh.clock_grid=rs,pp,mesh.material_clock.basis(rs,pp)
    clock=mesh.material_clock;s,p,B=mesh.clock_grid;floor=clock.lower_speed(coeff)
    if floor<=.015:raise ValueError('nonpositive or unresolved material clock derivative hull')
    P=clock.value(s,p,coeff,B);F=fixed_points(P[:,0],p);raw_reference=pullback(F,P)
    new=registered_six(Y,P);G,g,ev,comp=gram_data(new,F)
    gi,gj=np.unravel_index(np.argmax(abs(ev-1)),ev.shape);ki,ii,jj=np.unravel_index(np.argmax(abs(comp)),comp.shape)
    li=int(np.argmin(ev[:,0]));lab=lambda k:[float(P[k,0]),float(p[k])]
    metric=float(np.max(abs(ev-1)));bend=old['curvature_ratio'];ball=old['ordered_ball_ratio']
    metric_merit=float(np.sqrt(np.mean((ev-1)**2))+1.7*np.log1p(metric)+2*max(0.,.6-np.sqrt(max(ev[li,0],0.))))
    m=dict(old,old_raw_component=old['max_normalized_component'],old_raw_operator=old['max_gram_operator'],
           max_normalized_component=float(abs(comp[ki,ii,jj])),max_gram_operator=metric,component_label=[lab(ki),int(ii),int(jj)],
           worst_metric=[lab(gi),ev[gi].tolist(),mesh.label(gi)],minimum_metric=[lab(li),ev[li].tolist()],
           min_clock_speed_hull=floor,merit=metric_merit+np.log(max(1.,bend))+1.45*np.log(max(1.,ball))+8*len(old['distinct_coincidences']))
    def material(label):
        if label[0]=='pole':return label
        x,y=label
        j=int(np.argmin(abs(mesh.p-y)));i=int(np.argmin(abs(mesh.s-x)))*mesh.na+j
        return lab(i)
    ck,term,matrix=old['curvature_at'];ic=int(np.argmin(abs(mesh.s-ck[0])))*mesh.na+int(np.argmin(abs(mesh.p-ck[1])))
    h=(s<=EXT)|(s>=layout()[3])
    m['hard_metric_operator']=float(abs(ev[h]-1).max())
    m['curvature_at']=[material(ck),term,ev[ic].tolist()]
    a,b,sg=old['ordered_ball_at'];m['ordered_ball_at']=[material(a),material(b),sg]
    m['diameter_pair']=[material(x) for x in old['diameter_pair']]
    m['distinct_coincidences']=[[material(a),material(b)] for a,b in old['distinct_coincidences']]
    return m,(packet,P,F,raw_reference,new,ev,B)
