"""A scalar horizontal area correction supported between the true lower and upper physical collars."""
import numpy as np
from scipy.optimize import brentq
import r939_change_actual_horizontal_section_widths_and_vertical_material_heights_by_globally_invertible_conditional_dilations_and_two_fixed_plane_flows as general
import r939_transport_the_whole_polar_spindle_by_unconditionally_invertible_transverse_shears_which_translate_the_true_upper_cap_rigidly as shear


class Axis(general.Displacement):
    def __init__(self,k,cap,op):
        self.e=np.eye(3)[k];self.size=1;self.lo=op['lower'];self.hi=shear.safe_ceiling(cap,op['smoothing'])
    def profile(self,X):
        L=self.hi-self.lo;y=np.clip((X[:,2]-self.lo)/L,0,1);u=y*(1-y)
        return 64*u**3,192*u**2*(1-2*y)/L,384*u*((1-2*y)**2-u)/L**2
    def linear(self,X,order):
        b,b1,b2=self.profile(X);x=X@self.e
        value=x*b;g=b[:,None]*self.e;g[:,2]+=x*b1
        if order<2:return value[:,None],g[:,None,:],None
        H=np.zeros((len(X),3,3));H[:,:,2]=b1[:,None]*self.e;H[:,2,:]=H[:,:,2]
        H[:,2,2]=x*b2
        return value[:,None],g[:,None,:],H[:,None,:,:]

    def finite(self,X,c):
        b,b1,b2=self.profile(X);p=X@self.e;t=float(np.ravel(c)[0]);f=np.expm1(t*b);E=np.exp(t*b)
        g=f[:,None]*self.e;g[:,2]+=p*E*t*b1;h=np.zeros((len(X),3,3))
        h[:,:,2]=t*b1[:,None]*E[:,None]*self.e;h[:,2,:]=h[:,:,2]
        h[:,2,2]=p*E*(t*b2+(t*b1)**2)
        return p*f,g,h


def correct(F,cap,op,raw,target=1.):
    X,T=F['X'],F['T'];axes=[Axis(i,cap,op) for i in [0,1]]
    b,b1,_=axes[0].profile(X);W=raw['weights']/raw['area0'];z=T[:,:,2]
    def area(t):
        txy=np.exp(t*b[:,None,None])*(T[:,:,:2]+t*(b1[:,None]*z)[:,:,None]*X[:,None,:2])
        tang=np.concatenate((txy,z[:,:,None]),axis=2)
        return float(W@np.linalg.norm(np.cross(tang[:,0],tang[:,1]),axis=1))
    f0=area(0.)-target;d=(area(1e-5)-area(-1e-5))/2e-5
    if abs(f0)<1e-13:return 0.,d
    if abs(d)<1e-5:raise ArithmeticError('Area correction lost its transverse derivative')
    h=min(max(2e-4,abs(1.4*f0/d)),.11)
    for j in range(9):
        lo,hi=area(-h)-target,area(h)-target
        if lo*hi<=0:
            state=brentq(lambda q:area(q)-target,-h,h,xtol=2e-14,rtol=1e-14)
            if abs(area(state)-target)>2e-10:raise ArithmeticError('Area root failed on the retained chart')
            return state,d
        if h>=.11:break
        h=min(.11,2*h)
    raise ArithmeticError('No continuous area correction bracket')
