"""Finite, explicitly invertible world shears for a full Cartesian sphere, its relative Gram, principal curvatures and normal contacts."""
import numpy as np
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

PAIRS=((0,0),(0,1),(1,1))


def plane(v):
    v=np.asarray(v,float);v=v/np.linalg.norm(v)
    axis=np.eye(3)[np.argmin(abs(v))]
    a=np.cross(v,axis);a/=np.linalg.norm(a)
    return np.stack((a,np.cross(v,a)))


class Layer:
    """A quadratic transverse profile times a Gaussian, applied to the actual current world coordinates."""
    def __init__(self,center,direction,phase,width,clock,constant,gradient,hessian):
        self.center=np.asarray(center,float);v=np.asarray(direction,float)
        self.v=v/np.linalg.norm(v);self.E=plane(self.v)
        self.phase=float(phase);self.width=float(width);self.clock=float(clock)
        if self.width<=0 or self.clock<=0:raise ValueError('positive physical and temporal widths required')
        self.f0=float(constant)
        self.b=self.E@gradient
        self.H=self.E@hessian@self.E.T+self.f0*np.eye(2)/self.width**2
        if not np.allclose(self.H,self.H.T,rtol=2.e-14,atol=2.e-14):raise ValueError('non-symmetric physical Hessian')

    def weight(self,beta):
        return np.exp(-2.*np.sin(.5*(beta-self.phase))**2/self.clock**2)

    def field(self,points,beta,order=2):
        s=(points-self.center)@self.E.T
        E=self.weight(beta)*np.exp(-.5*np.sum(s*s,axis=1)/self.width**2)
        a=self.b+s@self.H
        p=self.f0+s@self.b+.5*np.sum((s@self.H)*s,axis=1)
        f=E*p
        if order==0:return f
        l=-s/self.width**2
        d=E[:,None]*(a+p[:,None]*l)
        h=(self.H[None]+a[:,:,None]*l[:,None,:]+l[:,:,None]*a[:,None,:]
           +p[:,None,None]*(l[:,:,None]*l[:,None,:]-np.eye(2)[None]/self.width**2))
        return f,d@self.E,np.einsum('ai,nab,bj->nij',self.E,E[:,None,None]*h,self.E)

    def apply(self,y,beta):
        f,d,h=self.field(y[:,0],beta);A=y[:,1:3]
        s=np.einsum('nic,nc->ni',y,d);s[:,0]=f
        for k,(i,j) in enumerate(PAIRS,3):s[:,k]+=np.einsum('ni,nij,nj->n',A[:,i],h,A[:,j])
        return y+s[:,:,None]*self.v

    def positions(self,x,beta,inverse=False):
        return x+(-1. if inverse else 1.)*self.field(x,beta,0)[:,None]*self.v

    def chord(self,x,y,beta):
        # Evaluate both the increment and its second-order remainder without subtracting their leading linear terms.
        x=np.asarray(x,float);y=np.asarray(y,float)
        s=(x-self.center)@self.E.T;u=(y-x)@self.E.T;w2=self.width**2
        a=self.b+s@self.H
        P=self.f0+s@self.b+.5*s@(self.H@s)
        p1=a@u;p2=.5*u@(self.H@u)
        g=-(s@u+.5*u@u)/w2;W=self.weight(beta)*np.exp(-.5*(s@s)/w2)
        if g>25.:
            # The small-x series is needed only for nearly equal radial exponents.
            st=s+u;V=self.weight(beta)*np.exp(-.5*(st@st)/w2)
            delta=V*(P+p1+p2)-W*P
            rem=delta-W*(p1-P*(s@u)/w2)
        else:
            m=np.expm1(g)
            mm=g*g*(.5+g*(1./6+g*(1./24+g*(1./120+g/720)))) if abs(g)<1.e-3 else m-g
            delta=W*(P*m+(p1+p2)*(1+m))
            rem=W*(P*(mm-.5*(u@u)/w2)+(p1+p2)*m+p2)
        return float(delta),float(rem)

    def serial(self):
        proj=self.E.T@self.b
        h=self.E.T@(self.H-self.f0*np.eye(2)/self.width**2)@self.E
        return np.r_[self.center,self.v,self.phase,self.width,self.clock,self.f0,proj,h.ravel()]

    @classmethod
    def read(cls,vector):
        a=np.asarray(vector,float)
        if a.shape!=(22,) or not np.isfinite(a).all():raise ValueError('invalid saved physical shear layer')
        return cls(a[:3],a[3:6],*a[6:10],a[10:13],a[13:].reshape(3,3))


class Transverse:
    """Every factor operates in the new coordinates produced by the preceding factor."""
    finite_composition=True
    fixed_initial=False
    def __init__(self,layers,material_width,clock):
        self.layers=list(layers);self.width=float(material_width);self.clock=float(clock)
        self.centres=[];self.phases=np.array([layer.phase for layer in self.layers])
    def evaluate(self,y,beta):
        z=y
        for layer in self.layers:z=layer.apply(z,beta)
        return z
    def position_values(self,x,beta,inverse=False):
        z=x
        for layer in (reversed(self.layers) if inverse else self.layers):z=layer.positions(z,beta,inverse)
        return z
    def physical_delta(self,d,indices,j,coef,base=None):
        y=d.base(indices,j) if base is None else base
        return self.evaluate(y,2*np.pi*j/d.angles)-y
    def zero_positions(self,d,idx,coef,base):
        return self.position_values(base[:,0],0.)-base[:,0]
    def serial(self):return np.stack([layer.serial() for layer in self.layers])

    def signed_pairs(self,active):
        out=[]
        for i,j,sg in active.contacts:
            a,b=active.nodes[i],active.nodes[j];t=a['phase']
            if abs(np.angle(np.exp(1j*(b['phase']-t))))>1.e-10:raise ValueError('mismatched contact phase')
            x=a['y'][0].copy();y=b['y'][0].copy();n=a['oriented'].copy()
            dn=float(n@(y-x));parts=[]
            for layer in self.layers:
                inc,rem=layer.chord(x,y,t)
                _,df,_=layer.field(x[None],t);nv=n@layer.v
                normal=n-nv*df[0];mag=np.linalg.norm(normal)
                dn=(dn+nv*rem)/mag
                x=layer.positions(x[None],t)[0];y=layer.positions(y[None],t)[0]
                n=normal/mag
                parts.append((inc,rem,float(dn),float(np.linalg.norm(y-x))))
            direct=self.evaluate(a['y'][None],t)[0]
            normal=np.cross(direct[1],direct[2]);normal*=np.sign(a['normal']@a['oriented'])/np.linalg.norm(normal)
            rel=float(abs(dn-normal@(y-x))/(1.+np.linalg.norm(y-x)))
            tx=np.linalg.norm(y-x)**2
            out.append(dict(indices=(i,j),sign=sg,phase=t,second_order_increments=parts,
                nominal_diameter_defect=float(2*.1*active.D*sg*dn-tx),direct_normal_comparison=rel))
        return out


def single_updates(y,g,phase,width,clock,ratio,metric_power,curvature_power):
    """Two possible transverse scales followed by an exact correction in the new tangent plane."""
    T=y[1:3];x=y[0];n=np.cross(*T);n/=np.linalg.norm(n)
    _,sv,V=np.linalg.svd(np.linalg.solve(np.linalg.cholesky(g),T),full_matrices=False)
    if not np.isfinite(sv).all() or np.min(sv)<=0:raise ArithmeticError('singular physical tangent in shear model')
    layers=[];z=y.copy();zero=np.zeros((3,3))
    for value,e in zip(sv,V,strict=True):
        k=float(value**(-metric_power))
        if abs(k-1.)<1.e-13:continue
        a=np.sqrt(abs(k-1.));b=(k-1.)/a
        for v,w,rate in ((n,e,-b*k),(e,n,-a/k),(n,e,b),(e,n,a)):
            layer=Layer(x,v,phase,width,clock,0.,rate*w,zero)
            layers.append(layer);z=layer.apply(z[None],phase)[0]
    T=z[1:3];ori=np.cross(*T);ori/=np.linalg.norm(ori);I=T@T.T
    lg=np.linalg.cholesky(I);inv=np.linalg.inv(lg)
    h=z[3:]@ori;b=h[[0,1,1,2]].reshape(2,2)
    K=inv@b@inv.T
    lam,Q=np.linalg.eigh(.5*(K+K.T))
    target=lam+curvature_power*(np.clip(lam,-ratio,ratio)-lam)
    change=lg@((Q*(target-lam))@Q.T)@lg.T
    frame=plane(ori);theta=T@frame.T;left=np.linalg.inv(theta)
    H=frame.T@(left@change@left.T)@frame
    if np.any(H):
        layer=Layer(x,ori,phase,width,clock,0.,np.zeros(3),H)
        layers.append(layer);z=layer.apply(z[None],phase)[0]
    actual=z[1:3]@z[1:3].T
    measured_n=np.cross(z[1],z[2]);measured_n/=np.linalg.norm(measured_n)
    bh=(z[3:]@measured_n)[[0,1,1,2]].reshape(2,2)
    iw=np.linalg.inv(np.linalg.cholesky(actual))
    new_e=np.linalg.eigvalsh(iw@bh@iw.T)
    return layers,dict(singular_before=sv,scale_power=metric_power,
                      expected_singular_after=sv**(1.-metric_power),
                      actual_singular_after=np.linalg.svd(np.linalg.solve(np.linalg.cholesky(g),z[1:3]),compute_uv=False),
                      principal_before_Hessian=lam,requested_principal=target,actual_principal=new_e)


@measured('R940C_finite_globally_invertible_ambient_shears_at_true_curvature_and_metric_peaks_with_both_ordered_ball_signs')
def proposals(active):
    answers=[];rejected=[];sites=np.array([v['y'] for v in active.nodes])
    gt=np.array([v['g'] for v in active.nodes]);phase=np.array([v['phase'] for v in active.nodes])
    for width,clock,met,cur,rounds in ((.055*active.D,.44,.12,.83,3),(.105*active.D,.70,.36,.95,4),
                                      (.22*active.D,1.1,.60,.97,4)):
        try:
            z=sites.copy();layers=[];actions=[]
            for j in range(rounds):
                T=z[:,1:3];L=np.linalg.inv(np.linalg.cholesky(gt));C=L@T
                gram=np.max(abs(np.linalg.eigvalsh(C@C.swapaxes(1,2))-1.),axis=1)
                n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
                H=np.einsum('nac,nc->na',z[:,3:],n)
                S=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
                K=S@H[:,[0,1,1,2]].reshape(-1,2,2)@S.swapaxes(1,2)
                kr=.1*active.D*np.max(abs(np.linalg.eigvalsh(K)),axis=1)
                # Alternate actual metric and rolling hot sites, recomputing the entire slate after every factor group.
                score=gram+(.45 if j%2 else 4.)*np.maximum(0.,kr-.975)
                i=int(np.argmax(score))
                block,details=single_updates(z[i],gt[i],phase[i],width,clock,.965/(.1*active.D),met,cur)
                if not block:break
                for layer in block:z=layer.apply(z,phase)
                actions.append(dict(site=i,phase=phase[i],raw=active.nodes[i]['raw'],material=active.nodes[i]['material'],
                    physical_center=sites[i,0],current_center=block[0].center,old_metric_peak=gram[i],old_radius_times_curvature=kr[i],
                    cell_update=details,layers=len(block)))
                layers.extend(block)
            if not layers:continue
            op=Transverse(layers,.17,clock)
            back=op.position_values(z[:,0],phase,True)
            roundtrip=float(np.max(np.linalg.norm(back-sites[:,0],axis=1)))
            pairs=op.signed_pairs(active)
            if not np.isfinite(roundtrip) or roundtrip>2.e-8*max(1.,active.D) or any(p['direct_normal_comparison']>2.e-8 for p in pairs):
                raise ArithmeticError('physical inverse or short-chord normal comparison failed')
            answers.append((op,np.ones(1),dict(kind='composed globally invertible transverse physical maps',actions=actions,
                    physical_width=width,material_neighborhood_width=.17,periodic_width=clock,roundtrip_on_all_active=roundtrip,
                    exact_whole_ambient_invertibility=True,volume_preserving_each_time=True,prior_embedding_needed=True,
                    all_active_ordered_pairs=pairs,physical_candidate_gain=1.,serialization='22 coefficients per layer')))
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            rejected.append(dict(width=width,clock=clock,metric_power=met,curvature_fraction=cur,
                                 failure=type(exc).__name__+': '+str(exc)))
    active.transverse_rejected=rejected
    return answers
