"""Exact scalar height composition on the previously evaluated whole-interval spindle."""
import numpy as np
from r939_move_one_actual_bounded_spindle_for_the_whole_time_interval_and_screen_both_hard_rims_before_selecting_the_cap_lift import cap,ease


def gate(z,lo,hi):
    t=np.clip((z-lo)/(hi-lo),0.,1.);w=hi-lo
    return (t**4*(35+t*(-84+t*(70-20*t))),
            140*t**3*(1-t)**3/w,
            420*t**2*(1-t)**2*(1-2*t)/w**2)


def transport(F,time,old_lift,new_lift,window):
    a=ease(float(time));c=a*old_lift;d=a*new_lift;lo,hi=window
    if min(1+(35/16)*min(0.,c)/(hi-lo),1+(35/16)*min(0.,d)/(hi-lo))<=0:
        raise ValueError('A height map may reverse')
    target=F['X'][:,2];z=target.copy()
    for _ in range(20):
        w,wp,wpp=gate(z,lo,hi)
        res=z+c*w-target
        if np.max(abs(res))<3e-15:break
        z-=res/(1+c*wp)
    w,wp,wpp=gate(z,lo,hi)
    if np.max(abs(z+c*w-target))>2e-13:raise ArithmeticError('Saved original height did not invert')
    Y=np.array(F['X'],copy=True);T=np.array(F['T'],copy=True);A=np.array(F['acc'],copy=True)
    denom=1+c*wp;g=(1+d*wp)/denom;gg=(d-c)*wpp/denom**3
    Y[:,2]=z+d*w
    dz=T[:,:,2].copy()
    A[:,:,:,2]=g[:,None,None]*A[:,:,:,2]+gg[:,None,None]*dz[:,:,None]*dz[:,None,:]
    T[:,:,2]*=g[:,None]
    return cap.form(dict(X=Y,T=T,acc=A),F)
