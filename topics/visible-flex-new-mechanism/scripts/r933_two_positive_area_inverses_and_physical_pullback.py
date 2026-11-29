"""The two increasing real coordinates, their full inverse two-jet and the actual measured pullback."""
import numpy as np
from r925_complete_time_flow_and_actual_metric_at_fixed_labels import push


def periodic_inverse(fun,target):
    base=2*np.pi*np.floor(target/(2*np.pi))
    wanted=target-base
    left=np.zeros_like(wanted);right=np.full_like(wanted,2*np.pi)
    for _ in range(50):
        middle=(left+right)/2;value=fun(middle)
        if not np.isfinite(value).all():raise ArithmeticError('nonfinite angular primitive')
        left=np.where(value<=wanted,middle,left);right=np.where(value>wanted,middle,right)
    return base+np.where(wanted==0.,0.,(left+right)/2)


def radial_inverse(fun,target):
    left=np.zeros_like(target);right=np.ones_like(target)
    for _ in range(50):
        middle=(left+right)/2;val=fun(middle)
        if not np.isfinite(val).all():raise ArithmeticError('nonfinite radial primitive')
        left=np.where(val<=target,middle,left);right=np.where(val>target,middle,right)
    return (left+right)/2


class Coordinates:
    def __init__(self,nu,n,twist,receipt):
        self.nu=nu;self.n=n;self.twist=twist;self.receipt=receipt
        bounds=np.array([receipt['nu_floor'],receipt['positive_n_floor']])
        if not np.isfinite(bounds).all() or np.min(bounds)<=0:
            raise ValueError('positive densities required on the complete source')

    def angle(self,t,p,derivatives=False):
        f=self.n;m=f.row(t,0)
        lift=self.twist(t,0)
        b=f.angular_primitive(t,p,0)
        val=p+lift+b/m
        if not derivatives:return val
        mt=f.row(t,1);mtt=f.row(t,2)
        g=f.value(t,p);gt=f.value(t,p,1);gp=f.value(t,p,0,1)
        bt=f.angular_primitive(t,p,1);btt=f.angular_primitive(t,p,2)
        at=self.twist(t,1)+bt/m-b*mt/m**2
        att=self.twist(t,2)+btt/m-2*bt*mt/m**2-b*mtt/m**2+2*b*mt**2/m**3
        return val,at,g/m,att,gt/m-g*mt/m**2,gp/m

    def inverse(self,t,alpha):
        t,alpha=np.broadcast_arrays(np.asarray(t,float),np.asarray(alpha,float))
        shape=t.shape;t=t.ravel();alpha=alpha.ravel()
        if not np.isfinite(t).all() or np.any((t<0)|(t>1)) or not np.isfinite(alpha).all():
            raise ValueError('coordinates outside the complete annulus')
        # At theta=0 the angular primitive has value twist(t). Keep the
        # complete lift, including the integral end winding.
        anch=self.twist(t,0)
        coeff=self.n.coefficients(t);nz=self.n.ks!=0;ik=1j*self.n.ks[nz]
        normalized=coeff[:,nz]/(ik[None,:]*coeff[:,self.n.m,None].real)
        def angular(v):
            return v+np.real(np.sum(normalized*np.expm1(v[:,None]*ik),axis=-1))
        p=periodic_inverse(angular,alpha-anch)
        N=self.n.primitive(t,p)
        x=self.nu.invert_primitive_at_angles(p,N)
        edge=(t==0.)|(t==1.);p=np.where(edge,alpha-anch,p);x=np.where(edge,t,x)
        aa,at,ap,att,atp,app=self.angle(t,p,True)
        U=self.nu;B=self.n;nu=U.value(x,p);n=B.value(t,p)
        if not np.isfinite(np.r_[nu,n,ap]).all() or np.min(np.r_[nu,n,ap])<=0:
            raise ArithmeticError('actual inverse lost its positive denominator')
        T=np.zeros((len(t),2));T[:,0]=1.
        A=np.zeros_like(T);A[:,1]=1.
        def cross(a,b):return a[:,:,None]*b[:,None,:]
        P=(A-at[:,None]*T)/ap[:,None]
        pp=-(att[:,None,None]*cross(T,T)+atp[:,None,None]*(cross(T,P)+cross(P,T))+
             app[:,None,None]*cross(P,P))/ap[:,None,None]
        delta=B.primitive(t,p,1)-U.primitive(x,p,1)
        X=(n[:,None]*T+delta[:,None]*P)/nu[:,None]
        xx=(delta[:,None,None]*pp+
            B.value(t,p,1)[:,None,None]*cross(T,T)+
            B.value(t,p,0,1)[:,None,None]*(cross(T,P)+cross(P,T))+
            (B.primitive(t,p,2)-U.primitive(x,p,2))[:,None,None]*cross(P,P)-
            U.value(x,p,1)[:,None,None]*cross(X,X)-
            U.value(x,p,0,1)[:,None,None]*(cross(X,P)+cross(P,X)))/nu[:,None,None]
        J=np.stack((X,P),axis=1);H=np.stack((xx,pp),axis=1)
        hard=np.r_[np.abs(J[edge]-np.eye(2)).ravel(),np.abs(H[edge]).ravel()]
        hard_debit=float(np.max(hard)) if len(hard) else 0.
        J[edge]=np.eye(2);H[edge]=0.
        area=nu*np.linalg.det(J)
        if not np.isfinite(J).all() or not np.isfinite(H).all() or not np.isfinite(area).all() or np.min(area)<=0:
            raise ArithmeticError('nonfinite or singular inverse two-jet')
        return dict(x=x.reshape(shape),theta=p.reshape(shape),J=J.reshape(*shape,2,2),H=H.reshape(*shape,2,2,2),
            hard_roundoff=hard_debit,angular_inverse_gap=float(np.max(np.abs(aa-alpha))),
            radial_inverse_gap=float(np.max(np.abs(U.primitive(x,p)-N))),
            finite_area_identity_debit=float(np.max(np.abs(area-B.row(t,0)))))

    def orbit(self,world,t,alpha,beta):
        v=self.inverse(t,np.asarray(alpha)+beta)
        Y=world.raw(v['x'],v['theta'])
        z=push(Y.reshape(-1,6,3),v['J'].reshape(-1,2,2),v['H'].reshape(-1,2,2,2),float(beta))
        Z=z.reshape(Y.shape)
        mu=np.linalg.norm(np.cross(Y[...,1,:],Y[...,2,:]),axis=-1)
        phys=np.linalg.norm(np.cross(Z[...,1,:],Z[...,2,:]),axis=-1)
        nu=self.nu.value(v['x'],v['theta'])
        if not np.isfinite(Z).all() or not np.isfinite(mu).all() or np.any(mu<=0):
            raise ArithmeticError('actual spatial material pullback lacks positive area')
        return dict(**v,six=Z,physical_mu=mu,surrogate_nu=nu,true_area=phys,
                    physical_to_registered_density=mu/nu)


def fixed_tensor(gf,ff,mf):
    return np.stack((np.stack(((mf**2+ff**2)/gf,ff),axis=-1),
                     np.stack((ff,gf),axis=-1)),axis=-2)


def metric_rows(Z,gf,ff,mf):
    U=Z[...,1,:];V=Z[...,2,:]
    G=np.sum(V*V,axis=-1);F=np.sum(U*V,axis=-1)
    area=np.linalg.norm(np.cross(U,V),axis=-1)
    if np.any(G<=0) or np.any(area<=0) or np.any(gf<=0) or np.any(mf<=0):
        raise ArithmeticError('nonpositive physical or frozen metric')
    u=G/gf;v=(F-u*ff)/mf;s=np.log(area/mf);anis=np.log(u)-s
    d=2*np.arcsinh(np.hypot(np.sinh(anis/2),v/(2*np.sqrt(u*np.exp(s)))))
    eigen=np.stack((np.expm1(s-d),np.expm1(s+d)),axis=-1)
    direct=np.stack((np.sum(U*U,axis=-1),F,G),axis=-1)
    if not np.isfinite(np.concatenate((direct.ravel(),eigen.ravel()))).all():
        raise ArithmeticError('nonfinite physical eigenvalue')
    return dict(rows=np.stack((anis,v,s),axis=-1),eigenvalue_minus_one=eigen,
                true_gram=direct,physical_area=area,peak_eta=float(np.max(abs(eigen))))
