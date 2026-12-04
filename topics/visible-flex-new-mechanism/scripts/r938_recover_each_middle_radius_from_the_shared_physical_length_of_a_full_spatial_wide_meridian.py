"""Solve the two-dimensional family of complete spatial meridian curves at one prescribed arclength."""
import numpy as np
from numpy.polynomial.legendre import leggauss
import r938_join_two_genuine_wide_ports_through_a_free_horizontal_latitude_with_one_common_spatial_two_jet as old


def inner(a,b):return np.sum(a*b,axis=-1)


def velocity_table(world,p,y):
    f=p[0]
    # Only the middle position depends on its horizontal radius.
    base=p.copy();base[1:3]=0.
    A=world._raw_middle(base)
    basis=np.zeros_like(A)
    angle=(1-f)*world.ua+f*world.ub+p[9]*world.sin
    er=old.wave(angle)
    basis[0,:,:,0]=er.real;basis[0,:,:,1]=er.imag
    zeros=np.zeros_like(A)
    outA=[];outB=[]
    for length,begin,end,db,de in ((f*world.L,world.left,A,zeros,basis),((1-f)*world.L,A,world.right,basis,zeros)):
        W=old.basis(y,5,1)/length
        outA.append(np.einsum('xh,hjni->jxni',W,old.controls(begin,end,length)))
        outB.append(np.einsum('xh,hjni->jxni',W,old.controls(db,de,length)))
    return np.concatenate(outA,axis=1),np.concatenate(outB,axis=1),basis


class EqualLength(old.Bridge):
    def __init__(self,*args,length,sign,order,radius_window):
        super().__init__(*args)
        self.L=length;self.sign=sign;self.radius_window=tuple(radius_window)
        k,w=leggauss(order);self.nodes=(k+1)/2;self.weights=w/2
        self.last=None;self.diagnostics={}

    def _raw_middle(self,p):return super().middle(p)

    def middle(self,p):
        identity=tuple(p)
        if self.last is not None and self.last[0]==identity:return self.last[1]
        A,B,col=velocity_table(self,p,self.nodes)
        mass=self.L*np.r_[self.weights*p[0],self.weights*(1-p[0])]
        def read(r):
            V=A[0]+r[None,:,None]*B[0]
            speed=np.linalg.norm(V,axis=-1)
            if speed.min()<1e-9:raise ArithmeticError('Meridian stopped in the trial length equation')
            return mass@speed,mass@(inner(V,B[0])/speed)
        def root(l,h,test):
            for _ in range(47):
                c=(l+h)/2
                right=test(*read(c))
                l=np.where(right,l,c);h=np.where(right,c,h)
            return (l+h)/2
        lo=np.full_like(self.ua[0],self.radius_window[0]);hi=np.full_like(lo,self.radius_window[1])
        # Clamped minimization allows a strictly monotone entire radius window.
        m=root(lo,hi,lambda length,slope:slope>0.)
        minimum=read(m)[0]
        edge=hi if self.sign>0 else lo
        outer=read(edge)[0]
        if min(np.min(self.L-minimum),np.min(outer-self.L))<1e-7:
            raise ArithmeticError('No common signed root in the allowed radius box: '+str((float(minimum.max()),self.L,float(outer.min()))))
        if self.sign>0:r=root(m,hi,lambda length,slope:length>self.L)
        else:r=root(lo,m,lambda length,slope:length<self.L)
        V=A[0]+B[0]*r[None,:,None]
        Vu=A[1]+B[1]*r[None,:,None]
        Vuu=A[2]+B[2]*r[None,:,None]
        speed=np.linalg.norm(V,axis=-1)
        projector=lambda x,y:(inner(x,y)-inner(x,V)*inner(y,V)/speed**2)/speed
        side=mass@(inner(V,B[0])/speed)
        if min(self.sign*side)<1e-5:raise ArithmeticError('Nonsimple meridian length root')
        ru=-(mass@(inner(V,Vu)/speed))/side
        ruu=-(mass@(inner(V,Vuu)/speed+projector(Vu,Vu))+
              2*ru*(mass@(inner(V,B[1])/speed+projector(Vu,B[0])))+ru**2*(mass@projector(B[0],B[0])))/side
        rjet=np.stack((r,ru,ruu));base=p.copy();base[1:3]=0.;M=self._raw_middle(base)
        for i in range(2):M[0,:,:,i]+=old.product(rjet,col[0,:,:,i])
        self.last=(identity,M)
        self.diagnostics=dict(minimum_radius=float(min(r)),maximum_radius=float(max(r)),
            minimum_root_margin=float(min(self.L-minimum)),minimum_oriented_slope=float(min(self.sign*side)),
            quadrature_meridian_closure=float(max(abs(mass@speed-self.L))),
            maximum_radius_angle_acceleration=float(max(abs(ruu))))
        return M

    def lengths(self,p,other_order):
        # Independent integration on the final, frozen smooth position at these labels.
        k,w=leggauss(other_order);y=(k+1)/2;mid=self.middle(p);q=p[0]
        total=np.zeros_like(self.ua[0])
        for dt,start,end in ((q*self.L,self.left,mid),((1-q)*self.L,mid,self.right)):
            T=np.einsum('xh,hni->xni',old.basis(y,5,1)/dt,old.controls(start,end,dt)[:,0])
            total+=dt*(w@np.linalg.norm(T,axis=-1))/2
        return total


def mirror_charges(lower,S,H,theta,h,angles=129):
    """Two finite physical support estimates for choosing an opposite-axis cap, before any full phase proof."""
    from scipy.special import ellipeinc
    first=np.array([[S*h*np.sin(theta/h),H-S*h*(1-np.cos(theta/h))],
                    [S*ellipeinc(theta,h*h),H-S*h*(1-np.cos(theta))]])
    head=np.array([[-np.cos(theta/h),np.sin(theta/h)],
                   [-np.sqrt(1-(h*np.sin(theta))**2),h*np.sin(theta)]])
    points=np.column_stack((np.linalg.norm(lower[0,0,:,:2],axis=1),lower[0,0,:,2]))
    unit=lower[0,0,:,:2]/points[:,0,None]
    left=np.column_stack((inner(lower[1,0,:,:2],unit),lower[1,0,:,2]))
    left/=np.linalg.norm(left,axis=1)[:,None]
    right=head/np.linalg.norm(head,axis=1)[:,None]
    D=first-points;B=5/H
    a=np.linspace(-np.pi,np.pi,angles);w=np.stack((np.sin(a),np.cos(a)))
    def charge(t):
        beta=np.arccos(np.clip(t@w,-1,1));leg=np.minimum(np.linalg.norm(D,axis=1)[:,None]/2,beta/B)
        return leg-(np.sin(beta)-np.sin(beta-B*leg))/B
    return np.max(D@w+charge(left)+charge(right),axis=1)
