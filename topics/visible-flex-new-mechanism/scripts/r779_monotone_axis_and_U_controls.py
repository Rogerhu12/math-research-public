"""R779's two physical axial controls on the original R750 shell, in ell and native sigma."""
import numpy as np

import r733_inserted_meridian as insert
import r775_true_annulus_data as material


A=.16
START=.322
WIDTH=.610
D0=.15*np.pi/.998
D=3*D0
D1=.49*np.pi/.998
PROJECTION=2*np.sin(D)/(D+.5*np.sin(2*D))
RADIAL=(.21,.28,.37,.44)


def multiply(a,b):
    return (a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])


def inverse(a):
    if np.any(a[0]<=0):
        raise ValueError('R779 true angular or meridian speed is not positive')
    v=1./a[0]
    return v,-a[1]*v*v,2*a[1]**2*v**3-a[2]*v*v


def ramp_primitive(v):
    """Integral of the original C3 clamped R733 step from 0 to v, for 0 <= v <= 1."""
    l=np.minimum(v,1.-v)
    width=insert.SMOOTH_WIDTH
    z=np.clip((l-.0005)/width,0.,1.)
    tail=np.maximum(l-.0015,0.)
    g=z**5*(.5-.5*z+z*z/7.)
    area=(width*width*g+.5*width*tail+.5*tail*tail)/insert.SLOPE_NORM
    return np.where(v<=.5,area,v-.5+area)


def axial_step(v):
    """The position and first two literal derivatives of the wide-shoulder integral."""
    left=np.minimum(v,1.-v)
    u=np.clip(left/A,0.,1.)
    S,S1,_=insert.step_jet(u)
    outer=left<=A
    t=np.where(outer,A*ramp_primitive(u),left-A/2)/(1.-A)
    dz=np.where(outer,S,1.)/(1.-A)
    dd=np.where(outer,S1/A,0.)/(1.-A)
    return np.where(v<=.5,t,1.-t),dz,np.where(v<=.5,dd,-dd)


def bump_axis(z):
    az=abs(z)
    val,der,sec=material.scaled_step(az,D,D1)
    b=1.-val,-der*np.sign(z),-sec
    lin=z-PROJECTION*np.sin(z),1.-PROJECTION*np.cos(z),PROJECTION*np.sin(z)
    return multiply(b,lin)


def radial_amplitudes(layer,phase,LU):
    ell=layer['ell'];x0=layer['x'];cx=layer['cx'];sx=layer['sx'];cur=layer['curvature']
    d=.42*np.sqrt(phase)
    q,ql,qll=material.scaled_step(ell,.052,.598)
    arg=(x0-START)/WIDTH
    Z,Z1,Z2=axial_step(arg)
    v0=d*(q-Z)
    v1=d*(ql-Z1*cx/WIDTH)
    v2=d*(qll-Z2*(cx/WIDTH)**2+Z1*cur*sx/WIDTH)
    # In the outer fixed collar q=Z=0, so the previously paid thin axial compensation remains exact.
    axis=(v0,v1,v2)
    out=[np.zeros_like(ell) for _ in range(3)]
    live=(ell>RADIAL[0])&(ell<RADIAL[-1])
    if np.any(live) and phase:
        l=ell[live];r=(l-.052)/.546
        om=np.pi/(.998*LU)
        h=1.-om*layer['U'][live,0]
        hl=-om*sx[live];hll=-om*cur[live]*cx[live]
        # Both identities below hold on the entire compact support, even across the S midpoint.
        if np.min(arg[live])<A or np.max(arg[live])>1.-A or np.any(abs(cur[live]-.16/(.138*.998))>1.e-10):
            raise ValueError('R779 support no longer lies on the original constant meridian slope')
        speed=1.-d/(WIDTH*(1.-A))
        xp=(speed*cx[live],-speed*cur[live]*sx[live],-speed*cur[live]**2*cx[live])
        if np.min(xp[0])<=.180*np.cos(.16):
            raise ValueError('R779 original monotonically moving bulk bound failed')
        c=2*(1.-np.cos(.5074*phase))
        qq=q[live];q1=ql[live];q2=qll[live]
        g=(1.-c*qq*(1.-qq),-c*(1.-2*qq)*q1,
           c*(2*q1*q1-(1.-2*qq)*q2))
        q3=60*(1.-6*r+6*r*r)/.546**3
        v=multiply((q1,q2,q3),inverse(g))
        scale=np.sin(.5074*phase)/(om*om)
        up=material.scaled_step(l,RADIAL[0],RADIAL[1])
        dn=material.scaled_step(l,RADIAL[2],RADIAL[3])
        window=multiply(up,(1.-dn[0],-dn[1],-dn[2]))
        result=multiply(multiply(multiply(window,multiply((h,hl,hll),(h,hl,hll))),v),inverse(xp))
        for dest,value in zip(out,result,strict=True):
            dest[live]=scale*value
    return dict(axial=axis,helix=tuple(out))


def axes(rad,sigma,LU):
    half=2.+LU
    off=np.mod(sigma,half)-(2.+LU/2)
    om=np.pi/(.998*LU)
    G,Gz,Gzz=bump_axis(om*off)
    angular=(G,om*Gz,om*om*Gzz)
    n=len(sigma)
    val=[]
    for ld,sd in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        a=rad['axial'][ld][:,None]
        first=np.broadcast_to(a if sd==0 else np.zeros_like(a),(len(a),n))
        second=rad['helix'][ld][:,None]*angular[sd][None,:]
        val.append(np.stack((first,second),axis=-1))
    return np.asarray(val)


def extra_material_cuts(LU):
    om=np.pi/(.998*LU);mid=2.+LU/2.
    angles=mid+np.array([-D1,-D,-D0,0.,D0,D,D1])/om
    return np.array([*RADIAL,.325]),angles
