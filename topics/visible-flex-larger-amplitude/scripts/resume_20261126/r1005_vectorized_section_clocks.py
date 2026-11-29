"""Batch evaluation of the actual R945 angular clock and its first two derivatives."""
import numpy as np
import r945_signed_return_and_moving_island_geometry as src


def weight(v):
    return v**3*(10+v*(-15+6*v))


def integral(v):
    return v**4*(2.5+v*(-3+v))


def turn_angles(turn,position):
    s=np.asarray(position)
    a=np.clip(s,0.,turn.length)
    first=a<turn.e
    last=a>turn.length-turn.e
    x=np.clip(np.minimum(a,turn.length-a)/turn.e,0.,1.)
    w=weight(x)
    y=np.where(first,turn.start+turn.rate*turn.e*integral(x),
               np.where(last,turn.end-turn.rate*turn.e*integral(x),
                        turn.start+turn.rate*(a-turn.e/2)))
    yp=turn.rate*w
    ypp=turn.rate*30*x*x*(1-x)**2*np.where(first,1.,-1.)/turn.e
    return np.stack((y,yp,ypp),-1)


def original_angles(s,arm):
    s=np.asarray(s)
    out=np.zeros((len(s),3))
    for a,b,lo,hi in ((.02,.068,0.,.02),(.068,src.A0,.02,.020001),(src.B0,11.8,.020001,.020002)):
        mask=(s>=a)&(s<=b)
        t=(s[mask]-a)/(b-a)
        out[mask]=np.stack((lo+(hi-lo)*weight(t),(hi-lo)*30*t*t*(1-t)**2/(b-a),
                            (hi-lo)*60*t*(1-t)*(1-2*t)/(b-a)**2),-1)
    for i,turn in enumerate(src.SCURVES):
        mask=(s>=src.SCUT[i])&(s<src.SCUT[i+1])
        out[mask]=arm*turn_angles(turn,s[mask]-src.SCUT[i])
        out[mask,0]+=.020001
    tail=s>=11.8
    out[tail]=turn_angles(src.TAIL,s[tail]-11.8)
    return out
