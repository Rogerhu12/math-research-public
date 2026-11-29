"""A closed marked cone source with prescribed logarithmic transverse speed.

The finite Cartesian primitive, angle and directional coefficients form one
periodic Cartesian input. Full material derivatives use its literal fields.
"""
from copy import copy
from fractions import Fraction as Q
import numpy as np
from r884_complete_nonrotational_cone_and_all_six_jets import times
from r884_two_full_shoulders_one_registered_position import Joined


def half_mean_fit(gamma,order):
    alpha=np.pi*np.arange(order)/order
    x=np.cos(2*alpha)
    def sample(logv):
        v=np.exp(logv+gamma*x)
        return v,.75/np.sqrt(1-v*v)
    lo,hi=np.log(.625),np.log(np.sqrt(7)/4)+2.e-15
    if abs(gamma)>float(Q(3,20)):raise ValueError('log-slope input outside the proved range')
    if sample(lo)[1].mean()>1 or sample(hi)[1].mean()<1:raise ArithmeticError('missing mean-turn bracket')
    for unused in range(60):
        m=(lo+hi)/2
        if sample(m)[1].mean()<1:lo=m
        else:hi=m
    root=(lo+hi)/2
    v,k=sample(root)
    derivative=.75*v*v/(1-v*v)**1.5
    droot=-np.sum(derivative*x)/np.sum(derivative)
    dk=derivative*(droot+x)
    return root,droot,k,dk,dict(log_center=float(root),root_bracket=[float(lo),float(hi)],
                computed_mean_turn=float(np.mean(k)),mean_turn_amplitude_column=float(np.mean(dk)),
                mean_derivative_wrt_log_center=float(np.mean(derivative)))


def cos_coeff(values):
    n=len(values)
    a=np.fft.rfft(values).real*(2./n)
    a[0]/=2
    if n%2==0:a[-1]/=2
    return a


def sine_sum(coeff,modes,x,deriv=0):
    value=np.zeros_like(np.asarray(x),dtype=np.result_type(coeff,x,1.))
    for c,m in zip(coeff,modes,strict=True):
        value+=c*m**deriv*np.sin(m*x+deriv*np.pi/2)
    return value


def complex_free_integral_coefficients(kcoef,dkcoef,count):
    even=np.arange(2,2*len(kcoef)+1,2)
    grid=2*np.pi*np.arange(count)/count
    angle=grid+np.pi/2+sine_sum(kcoef/even,even,grid)
    da=sine_sum(dkcoef/even,even,grid)
    t_x=-np.sin(angle)*da;t_y=np.cos(angle)*da
    # Reflection and half-turn symmetry are part of this finite prescription.
    # Compute the real and directional Fourier series separately.
    odd=np.arange(1,count//2,2)
    def components(x,y):
        return -(2./count)*np.fft.rfft(x).imag[odd],(2./count)*np.fft.rfft(y).real[odd]
    return odd,*components(np.cos(angle),np.sin(angle)),*components(t_x,t_y)


def coefficients(gamma,half_order=64):
    if half_order<8 or half_order%2:raise ValueError('positive even angular half-order required')
    root,droot,k,dk,report=half_mean_fit(gamma,half_order)
    kc=cos_coeff(k)[1:];dc=cos_coeff(dk)[1:]
    odd,tx,ty,dtx,dty=complex_free_integral_coefficients(kc,dc,2*half_order)
    return dict(log_center=root,dlog_center=droot,kcoef=kc,dkcoef=dc,tx=tx,ty=ty,
                dtx=dtx,dty=dty,odd=odd,half_order=half_order,root_diagnostics=report)


class VerticalSlope:
    def __init__(self,d0,slope,height,gamma,record):
        if slope!=-.75:raise ValueError('different actual cone slope')
        self.d0=d0;self.u=slope;self.height=height;self.a=gamma
        self.root=record['log_center'];self.droot=record['dlog_center']
        self.k=record['kcoef'];self.dk=record['dkcoef']
        self.tx=record['tx'];self.ty=record['ty'];self.dtx=record['dtx'];self.dty=record['dty']
        self.odd=np.asarray(record['odd'],dtype=int)
        self.even=np.arange(2,2*len(self.k)+1,2)

    def move(self,direction,amount):
        if direction!='log_vertical_speed' or amount.real!=0:raise ValueError('a new real trial needs its own mean-turn root')
        obj=copy(self);obj.a+=amount;obj.root+=amount*self.droot;obj.k=self.k+amount*self.dk
        obj.tx=self.tx+amount*self.dtx;obj.ty=self.ty+amount*self.dty
        return obj

    def ruling(self,alpha):
        factor=2*self.a/self.u
        return factor*np.sin(2*alpha),2*factor*np.cos(2*alpha),-4*factor*np.sin(2*alpha)

    def trace(self,alpha):
        theta=alpha+np.pi/2+sine_sum(self.k/self.even,self.even,alpha)
        kt=1+sine_sum(self.k/self.even,self.even,alpha,1)
        ktp=sine_sum(self.k/self.even,self.even,alpha,2)
        sn,cs=np.sin(2*alpha),np.cos(2*alpha)
        v=np.exp(self.root+self.a*cs);vp=-2*self.a*sn*v
        vpp=(-4*self.a*cs+4*self.a**2*sn**2)*v
        A=np.sqrt(1-v*v);Ap=-v*vp/A;App=-(vp**2+v*vpp+Ap**2)/A
        zero=np.zeros_like(theta);one=zero+1
        t=np.stack((np.cos(theta),np.sin(theta),zero),axis=-1)
        n=np.stack((-np.sin(theta),np.cos(theta),zero),axis=-1)
        b=np.stack((zero,zero,one),axis=-1)
        p=times(A,n)-times(v,b)
        pp=times(Ap,n)-times(A*kt,t)-times(vp,b)
        ppp=times(App-A*kt**2,n)-times(2*Ap*kt+A*ktp,t)-times(vpp,b)
        G=[]
        for j in range(3):
            xx=np.zeros_like(theta)
            yy=np.zeros_like(theta)
            for m,ax,ay in zip(self.odd,self.tx,self.ty,strict=True):
                scale=self.d0*float(m)**(j-1)
                xx-=scale*ax*np.cos(m*alpha+j*np.pi/2)
                yy+=scale*ay*np.sin(m*alpha+j*np.pi/2)
            G.append(np.stack((xx,yy,zero+(self.height if j==0 else 0)),axis=-1))
        return G,(p,pp,ppp),(t,times(kt,n),times(ktp,n)-times(kt*kt,t))


class SlopeShoulders(Joined):
    def __init__(self,book,clock,zcut,half_order):
        super().__init__(clock,zcut,port_id=f'calibrated-log-transverse-speed-v1-order-{half_order}')
        self.book=book;self.half_order=half_order

    def source(self,amplitude):
        key=[self.port_id,self.half_order,float(amplitude)]
        source=self.book.unit('R884_log_speed_true_turn_and_periodic_primitive_coefficients',key,
                              lambda:coefficients(float(amplitude),self.half_order))
        return VerticalSlope(self.clock['d0'],-.75,self.zcut,float(amplitude),source)

    def prepare(self,t,phi,amplitude,port=None,port_direction=None):
        if port is not None:
            return super().prepare(t,phi,amplitude,port,port_direction)
        return super().prepare(t,phi,amplitude,self.source(amplitude),'log_vertical_speed')

def continuous_port_certificate(d0,width):
    a,width=map(Q,(d0,width))
    if not Q(867,1000)<a<Q(972,1000) or not Q(88,100)<width<Q(149,100):
        raise ValueError('different R877 cone')
    def exact(x):return [x.numerator,x.denominator]
    return dict(ideal_input='complete gamma in [-.15,.15]',width=exact(width),
        developed_no_focus_C_lower=exact(a-width/20),
        extended_outward_C_lower=exact(Q(741,1000)),extended_other_C_lower=exact(Q(435,1000)),
        two_sided_closed_cone_self_ball_radius=exact(Q(81,1000)),both_orders=True,
        exact_gamma15_outgoing_marked_circle_to_circular_rim_rigid_lower=exact(Q(183,2000)*width),
        complete_shell_lower_bound_from_rim=None)
