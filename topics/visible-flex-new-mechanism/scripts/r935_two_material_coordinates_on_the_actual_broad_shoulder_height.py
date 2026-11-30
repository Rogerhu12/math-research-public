"""Two material coordinates on the actual broad-shoulder metric, using the true central height polynomial."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_actual_broad_shoulder_and_shared_closed_material import A,WAIST,CENTRAL,Z0,step,step1
from r935_whole_core_sparse_cartesian_spline_differential import Basis
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap
from r937_minimax_angular_registration_by_the_two_true_spectral_cones import canonical


def radial_rate_controls(spline,coefficients):
    degree=spline.k
    raw=spline.c@coefficients
    span=spline.t[degree+1:degree+len(raw)]-spline.t[1:len(raw)]
    if np.min(span)<=0:raise ValueError('repeated unsupported interior knot')
    return degree*np.diff(raw,axis=0)/span[:,None]


class CentralField:
    def __init__(self,intervals,angles):
        self.basis=Basis(np.linspace(0.,1.,intervals+1),angles)
        self.size=self.basis.size
        self.shape=(self.basis.radial_count,angles)
        self.name=[intervals,angles]
    def matrices(self,y,p):
        y,p=np.broadcast_arrays(y,p)
        mats=self.basis.matrices(np.clip(y/A,0.,1.),p)
        return [m/c for m,c in zip(mats,(1.,A,1.,A*A,A,1.),strict=True)]
    def value(self,y,p,coeff):
        return np.stack([m@coeff.ravel() for m in self.matrices(y,p)],axis=1)
    def bounds(self,coeff):
        a=np.asarray(coeff).reshape(self.shape)
        ctrl=self.basis.radial.c@a
        hy=radial_rate_controls(self.basis.radial,a)/A
        hp=np.diff(np.column_stack((ctrl,ctrl[:,0])),axis=1)*self.shape[1]/(2*np.pi)
        return float(np.min(hy)),float(np.max(abs(hp))),float(np.max(abs(a)))


def height(F,y):
    # The extension cancels from the identity radial map beyond A.
    y=np.asarray(y,float);raw=np.minimum(y,A)
    v=F.height(raw);d=F.height(raw,1);e=F.height(raw,2)
    return v+np.maximum(0.,y-A)*d,d,np.where(y<=A,e,0.)


def composition(six,jet):
    """Apply a map with six rows of (y,p) jets to a vector-valued six-jet."""
    t=six[:,1:3];h=np.stack((six[:,3],six[:,4],six[:,4],six[:,5]),axis=1).reshape(len(six),2,2,-1)
    j=jet[:,1:3]
    first=j@t
    second=[]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        second.append(np.einsum('ni,nj,nijv->nv',j[:,a],j[:,b],h)+np.einsum('ni,niv->nv',jet[:,3+k],t))
    return np.concatenate((six[:,0:1],first,np.stack(second,axis=1)),axis=1)


def identity(y,p):
    z=np.zeros((len(y),6,2))
    z[:,0,0]=y;z[:,0,1]=p;z[:,1,0]=1.;z[:,2,1]=1.
    return z


class Chart:
    def __init__(self,F,basis,radial,nangle,radial_coeff,angular_coeff):
        self.F=F;self.radial=radial;self.rr=np.asarray(radial_coeff,float).reshape(radial.shape)
        self.angular=AngularMap(RadialClock(basis),nangle,canonical(np.asarray(angular_coeff,float)))
        if not np.isfinite(self.rr).all():raise ValueError('nonfinite central radial field')
        vel=radial_rate_controls(basis.radial,self.angular.q)
        py=np.max(abs(vel[:,0])+np.pi*np.max(abs(vel[:,1:]-vel[:,1:].mean(axis=1,keepdims=True)),axis=1))
        dr,mix,self.radius=radial.bounds(self.rr)
        hmin=float(np.min(F.height.derivative().c));lower=hmin+min(0.,dr)
        self.floor=lower*self.angular.floor-mix*py
        self.degrees=dict(height_speed_at_least=lower,angular_speed_at_least=self.angular.floor,
            radial_angular_at_most=mix,longitude_radial_at_most=float(py),determinant_at_least=float(self.floor))
        if not np.isfinite(self.floor) or self.floor<=2e-8:raise ValueError('joint positive Jacobian not established: '+str(self.degrees))

    def components(self,y,p):
        r=self.radial.value(y,p,self.rr)
        s,sy,syy=height(self.F,y)
        r[:,0]+=s;r[:,1]+=sy;r[:,3]+=syy
        return np.stack((r,self.angular.forward(y,p)),axis=-1)

    def forward(self,y,p):
        n=len(y);data=self.components(y,p);sigma=data[:,0,0]
        at=np.array(y,float,copy=True);lo=np.zeros(n);hi=np.full(n,A)
        active=(y>0.)&(y<A)&(sigma!=height(self.F,at)[0])
        for _ in range(55):
            if not active.any():break
            x=at[active];v,dy,_=height(self.F,x);w=v-sigma[active]
            idx=np.where(active)[0]
            if np.max(abs(w))<=2.5e-14:break
            lo[idx]=np.where(w<0,x,lo[idx]);hi[idx]=np.where(w>=0,x,hi[idx])
            new=x-w/dy;at[idx]=np.where((new>=lo[idx])&(new<=hi[idx]),new,(lo[idx]+hi[idx])/2)
        H,H1,H2=height(self.F,at)
        if np.max(abs(H-sigma))>2e-12:raise ArithmeticError('forward height inverse error')
        ret=data.copy();ret[:,0,0]=at;first=data[:,1:3,0]/H1[:,None];ret[:,1:3,0]=first
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            ret[:,3+k,0]=(data[:,3+k,0]-H2*first[:,a]*first[:,b])/H1
        return ret

    def inverse(self,y,p):
        y,p=np.asarray(y,float),np.asarray(p,float)
        h,h1,h2=height(self.F,y)
        t=np.array(y,copy=True);n=len(y);lo=np.zeros(n);hi=np.full(n,A)
        active=(y>0.)&(y<A)&bool(np.any(self.rr))
        for _ in range(55):
            if not active.any():break
            x=t[active];a=p[active];th,ty,*_=self.angular.inverse(x,a)
            r=self.radial.value(x,th,self.rr)
            hx,hy,_=height(self.F,x);v=hx+r[:,0]-h[active]
            if np.max(abs(v))<=2.5e-14:break
            rate=hy+r[:,1]+r[:,2]*ty
            if np.min(rate)<=0:raise ArithmeticError('nonpositive implicit radial speed')
            idx=np.where(active)[0];lo[idx]=np.where(v<0,x,lo[idx]);hi[idx]=np.where(v>=0,x,hi[idx])
            new=x-v/rate;t[idx]=np.where((new>=lo[idx])&(new<=hi[idx]),new,.5*(lo[idx]+hi[idx]))
        th=self.angular.inverse(t,p)[0]
        direct=self.components(t,th)
        if np.max(abs(direct[:,0]-np.column_stack((h,p))))>4e-12:raise ArithmeticError('coupled two-coordinate root failed')
        J=direct[:,1:3].swapaxes(1,2)
        if not np.isfinite(J).all() or np.min(np.linalg.det(J))<=0:raise ArithmeticError('invalid material Jacobian')
        rhs=np.zeros_like(J);rhs[:,0,0]=h1;rhs[:,1,1]=1.
        first=np.linalg.solve(J,rhs).swapaxes(1,2)
        out=identity(t,th);out[:,1:3]=first
        H=np.stack((direct[:,3],direct[:,4],direct[:,4],direct[:,5]),axis=1).reshape(n,2,2,2)
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            d=-np.einsum('ni,nj,nijv->nv',first[:,a],first[:,b],H)
            if k==0:d[:,0]+=h2
            out[:,3+k]=np.linalg.solve(J,d[...,None])[...,0]
        if not np.isfinite(out).all():raise ArithmeticError('nonfinite physical inverse two-jet')
        return out


def factors(F,y,span):
    """Two positive coframe multipliers at each raw location, over its whole allowed height interval."""
    ht,hp,_=height(F,y);ref=F.reference(y)['M'];m=np.sqrt(ref[:,0,0]);D=np.sqrt(ref[:,1,1])
    l=np.clip((ht-span-Z0)/F.dz,0.,1.);r=np.clip((ht+span-Z0)/F.dz,0.,1.)
    gain=CENTRAL/F.dz
    low=np.hypot(1.,gain*np.minimum(step1(l),step1(r)))
    hi=np.hypot(1.,gain*step1(np.clip(.5,l,r)))
    dlow=WAIST+(F.r1-WAIST)*step(l);dhi=WAIST+(F.r1-WAIST)*step(r)
    left=y<A
    return np.where(left,low,m/hp),np.where(left,hi,m/hp),np.where(left,dlow,D),np.where(left,dhi,D)


class FullRegistered:
    def __init__(self,parent,basis,shape,radial,nangle,rq,aq):
        self.parent=parent;self.base=parent.base;self.book=parent.book;self.basis=basis
        self.shape=np.asarray(shape,float).reshape(basis.size,3)
        self.chart=Chart(self.base,basis,radial,nangle,rq,aq)
        if not np.isfinite(self.shape).all():raise ValueError('nonfinite Cartesian field')
        self._tag=['R935 coupled Cartesian and two material coordinates using the actual central height',parent.tag(),
                   basis.name,radial.name,nangle,aid(self.shape),aid(self.chart.rr),aid(self.chart.angular.q)]
    def tag(self):return self._tag
    def original(self,*args):return self.parent.original(*args)
    def added_displacement(self):return self.parent.added_displacement()+float(np.max(np.linalg.norm(self.shape,axis=1)))
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));dims=y.shape
        def read():
            xs=y.ravel();ps=p.ravel()+beta;ans=[]
            for i in range(0,len(xs),144):
                j=self.chart.inverse(xs[i:i+144],ps[i:i+144]);u,th=j[:,0].T
                z=self.parent.orbit(u,th,0.)['six']+self.basis.value(u,th,self.shape)
                ans.append(rotate(composition(z,j),beta))
            return dict(six=np.concatenate(ans).reshape(dims+(6,3)))
        return self.book.unit('actual coupled radial and angular inverse plus Cartesian two-jet',
                  [self.tag(),aid(y),aid(p),float(beta)],read)


def map_jet(op,u,p):
    data=op.chart.forward(u,p)
    if data.ndim==3:return data
    # Earlier one-coordinate registered steps leave the radial coordinate fixed.
    j=identity(u,p);j[:,:,1]=data
    return j


class EarlierCloud:
    """Read the current physical surface on earlier material labels, with its true waist pose."""
    def __init__(self,source,operations):
        self.source=source;self.ops=list(operations)
        if not self.ops:raise ValueError('at least one actual operation is required')
        self.base=source.base;self.book=source.book
        # The static-wing builder walks the physical parent chain to recover the
        # already established rigid waist translation. Its core uses the earlier
        # labels below; the attached cylinder belongs to the same current body.
        self.parent=self.ops[-1]
        changed=[i for i,op in enumerate(self.ops) if np.any(op.shape)]
        self.active=self.ops[:changed[-1]+1] if changed else []
        if self.active:
            last=self.active[-1]
            self._tag=['R935 previously registered physical cloud with the full waist pose v2',
                source.tag(),[op.tag() for op in self.active[:-1]],last.basis.name,aid(last.shape)]
        else:
            # All operations are pure core reparametrizations that preserve both
            # hard collars. Every position and partial derivative on the old
            # labels is precisely the source value, including the static pieces.
            self._tag=source.tag()
    def tag(self):return self._tag
    def original(self,*args):return self.source.original(*args)
    def added_displacement(self):
        return self.source.added_displacement() if not self.active else self.active[-1].added_displacement()
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float));dims=y.shape
        if not self.active:return self.source.orbit(y,p,beta)
        def read():
            xs=y.ravel();ps=p.ravel()+beta
            baseline=self.source.orbit(y,p,beta)['six'].reshape(-1,6,3)
            ans=[]
            for k in range(0,len(xs),144):
                u=xs[k:k+144];a=ps[k:k+144];j=identity(u,a)
                v=np.zeros((len(u),6,3))
                for i,op in enumerate(self.active):
                    u,a=j[:,0].T
                    if np.any(op.shape):v+=composition(op.basis.value(u,a,op.shape),j)
                    if i+1<len(self.active):j=composition(map_jet(op,u,a),j)
                ans.append(baseline[k:k+144]+rotate(v,beta))
            z=np.concatenate(ans).reshape(dims+(6,3))
            if not np.isfinite(z).all():raise ArithmeticError('invalid retained physical cloud')
            return dict(six=z)
        return self.book.unit('two-coordinate physical history and original phase with complete waist pose v2',
            [self.tag(),aid(y),aid(p),float(beta)],read)
