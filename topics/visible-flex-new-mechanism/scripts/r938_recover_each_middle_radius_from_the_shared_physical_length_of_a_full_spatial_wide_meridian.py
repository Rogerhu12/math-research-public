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

def physical_arclength_grid(world,p,y,u,order=22):
    """Read the same position over its own physical meridian arclength, with both implicit angular derivatives."""
    mid=world.middle(p);frac=p[0]
    length=world.L*np.array([frac,1-frac])
    banks=np.stack([old.controls(world.left,mid,length[0]),old.controls(mid,world.right,length[1])])
    gx,gw=leggauss(order);gx=(gx+1)/2;gw/=2
    idx=np.arange(len(u))
    def partial(side,b):
        # banks are (side,6,angular-jet,n,xyz). Each ray chooses its own side and upper integration limit.
        W=banks[side,:,:,idx,:]
        B=old.basis(b[:,None]*gx,5,1)
        V=np.einsum('nqh,nhji->jnqi',B,W)/length[side][None,:,None,None]
        sp=np.maximum(np.linalg.norm(V[0],axis=-1),1e-14);eng=inner(V[0],V[1])/sp
        d2=(inner(V[1],V[1])+inner(V[0],V[2])-eng**2)/sp
        return (np.stack((sp,eng,d2))@gw)*(b*length[side])
    def evaluate(side,s):
        C=banks[side,:,:,idx,:]
        F=[np.einsum('nh,nhji->jni',old.basis(s,5,i),C)/length[side][None,:,None]**i for i in range(3)]
        return np.stack((F[0][0],F[1][0],F[0][1],F[2][0],F[1][1],F[0][2]))
    cut=partial(np.zeros(len(u),dtype=int),np.ones(len(u)))
    total=cut+partial(np.ones(len(u),dtype=int),np.ones(len(u)))
    fields=[];residual=0.;minimum=1e100
    for t in y:
        target=t*world.L;side=(target>cut[0]).astype(int)
        pref=cut*side;span=length[side]
        a=np.zeros(len(u));b=np.ones(len(u));x=np.clip((target-pref[0])/span,0.,1.)
        for _ in range(14):
            F=evaluate(side,x);speed=np.maximum(np.linalg.norm(F[1],axis=-1),1e-14)
            defect=partial(side,x)[0]+pref[0]-target
            if max(abs(defect))<2e-12:break
            a=np.where(defect<0,x,a);b=np.where(defect>=0,x,b)
            trial=x-defect/(speed*span)
            x=np.where((trial>=a)&(trial<=b),trial,(a+b)/2)
        if t==0:x.fill(0.)
        if t==1:x.fill(1.)
        F=evaluate(side,x);P=partial(side,x)+pref;T,U,tt,tu,uu=F[1:]
        speed=np.linalg.norm(T,axis=-1);minimum=min(minimum,float(min(speed)))
        if min(speed)<=1e-10:raise ArithmeticError('Arclength map is singular')
        residual=max(residual,float(max(abs(P[0]-target))))
        vt=inner(T,tt)/speed;vu=inner(T,tu)/speed
        s1=1/speed;u1=-P[1]/speed
        a2=-vt*s1**2/speed;m2=-(vt*u1+vu)*s1/speed
        u2=-(vt*u1**2+2*vu*u1+P[2])/speed
        s1,u1,a2,m2,u2=[z[:,None] for z in (s1,u1,a2,m2,u2)]
        fields.append(np.stack((F[0],T*s1,U+T*u1,tt*s1*s1+T*a2,
                                (tt*u1+tu)*s1+T*m2,uu+2*tu*u1+tt*u1*u1+T*u2)))
    return np.stack(fields,axis=1),dict(minimum_speed=minimum,maximum_inverse_distance_residual=residual,
                               terminal_length_jet_error=[float(np.max(abs(v))) for v in (total[0]-world.L,total[1],total[2])])
