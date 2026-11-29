"""Directed bounds for the noncylindrical rigid-donor belt, both physical arms and all phases."""
import json
import math
from math import comb
from mpmath import iv


def bounds():
    iv.dps = 50
    I = iv.mpf
    U, k, V = iv.pi / 3, I('.63'), I('.585')
    r0, rmin = 1/k, I('.16')
    W = lambda v: iv.sin(v) + iv.cos(v)/iv.tan(U)
    dW = lambda v: iv.cos(v) - iv.sin(v)/iv.tan(U)
    A = I(['.90295047326479', '.90295047327581'])
    def pulse_integrals(a, b, c, d):
        # Integral of a C2 cutoff rising across [a,b], constant up to c and falling across [c,d].
        # c=d=U means no falling edge.
        def weighted_polynomial(v,h,coef):
            unit = sum(vv/I(j+1) for j,vv in enumerate(coef))
            zeroth=h*unit
            val=I(0)
            for i in range(28):
                factor=(W(v),dW(v),-W(v),-dW(v))[i%4]
                moment=sum(vv/I(i+j+1) for j,vv in enumerate(coef))
                val+=factor*(h**i/math.factorial(i))*moment
            err=2*abs(h)**28/math.factorial(28)
            return zeroth,h*(val+I([-1,1])*err)
        up=(0,0,0,10,-15,6)
        down=(1,0,0,-10,15,-6)
        z,w=weighted_polynomial(a,b-a,up)
        z+=c-b
        w+=(iv.cos(b)-iv.cos(c))+(iv.sin(c)-iv.sin(b))/iv.tan(U)
        if d is not None:
            t,q=weighted_polynomial(c,d-c,down)
            z+=t;w+=q
        return z,w
    ones=(U,1-iv.cos(U)+iv.sin(U)/iv.tan(U))
    rest=pulse_integrals(V,I('.593'),U,None)
    low=[(r0-rmin)*(v-r)+rmin*v for v,r in zip(ones,rest)]
    b=pulse_integrals(I('.593'),I('.608'),I('.750'),I('.765'))
    c=pulse_integrals(I('.900'),I('.930'),U,None)
    det=b[0]*c[1]-b[1]*c[0]
    m,q=U-low[0],A-low[1]
    b1,b2=(m*c[1]-q*c[0])/det,(q*b[0]-m*b[1])/det
    assert det>I('.00155') and b1>I('.0172') and b1<I('.0173') and b2>I('.2742') and b2<I('.2744')
    assert rmin+b1+b2<r0
    s,coef=I('.4'),I('.01')
    f=1+coef*s**4;v=4*coef*s**3;accel=12*coef*s*s
    mu2=accel/f; M=f/iv.sqrt(k*k-v*v)
    # R333 M with actual r_max=1/k. Integral sqrt(12b)*s^2/2 bounds integral mu.
    cone=iv.sqrt(12*coef)*s*s/(2*iv.sqrt(k*k-v*v))
    aperture=iv.sin(V-k*(I('.575')+cone))/k
    assert aperture>I('.307')
    normal_z=r0*v; ntilt=iv.sqrt(12*coef)*s*s/2
    assert M<I('1.589') and mu2*M<I('.031') and normal_z<I('.00407')
    dr=r0*(f-1);dz=s*(1-iv.sqrt(1-normal_z**2))
    # Uniform bounds for the correction Delta and its physical x,z derivatives.
    width=I('.300'); r=r0*f; qb=iv.sqrt(r0*r0-width**2)
    tang=r0/qb; rz=(v/k)/iv.sqrt(1-(v/k)**2)
    rzz=(accel/k)/(1-(v/k)**2)**2
    D=dr*tang
    Dx=width*r/qb**3*dr
    Dxx=(2*r/qb**3+3*r**3/qb**5)*dr
    Dz=tang*rz; Dxz=r*width/qb**3*rz
    Dzz=tang*rzz+width**2*rz**2/qb**3
    cx1=(I(15)/8)/I('.030');cz1=(I(15)/8)/I('.047')
    cx2=(10/iv.sqrt(3))/I('.030')**2;cz2=(10/iv.sqrt(3))/I('.047')**2
    Hx=width/qb+Dx+cx1*D;Hz=Dz+cz1*D
    Hxx=r0**2/qb**3+Dxx+2*cx1*Dx+cx2*D
    Hzz=Dzz+2*cz1*Dz+cz2*D
    Hxz=Dxz+cx1*Dz+cz1*Dx+cx1*cz1*D
    assert Hxx+Hxz<5 and Hzz+Hxz<5 and Hx<I('.23') and Hz<I('.023')
    upper_old=iv.sqrt(1+I('.18')**2+I('.404')**2)
    # x_s bounds use very coarse sin(k*delta u)<=1 throughout the graph chart.
    metric_norm=upper_old*(f+v/k)
    offset=dr+I('.020164')+D
    chord=I('.2301');oldchord=chord+2*offset
    val=oldchord/(2*rmin)
    asin=lambda h:iv.atan2(h,iv.sqrt(1-h*h))
    B=asin(val)/val
    path=metric_norm*B*(chord+2*iv.sqrt(offset**2+dz**2))
    assert metric_norm<I('1.1') and path<iv.pi/I('8.65')
    raw_gap=(k*(I('.270')/f)**2)/(1+iv.sqrt(1-(k*I('.270')/f)**2))
    assert raw_gap-I('.020164')-dr>I('.0024')
    # Radial support and axial graph coordinates of the new pieces.
    # Since |T variation| <= integral(mu), |vertical normal|<=r0*v.
    high_radius=U/iv.sin(U) # integral r*cos(v) <= U
    radius=high_radius/iv.cos(iv.pi/6)
    low_support=I('.9029')*iv.cos(iv.pi/6)
    base_support=low_support*iv.sqrt(1-normal_z**2-ntilt**2)-radius*ntilt-s*normal_z-dr
    horiz_support=low_support-2*offset-radius*I('.25')
    space_support=(horiz_support-s*I('.404'))/iv.sqrt(1+I('.404')**2)
    diam_y=radius+offset
    budget=(I('2.194')+diam_y)**2+(I('.233')+s)**2
    assert I('1.915')**2>diam_y**2+s*s and budget<I('3.830')**2
    assert base_support>I('.73') and space_support>I('.19')
    vals={k:v for k,v in locals().items() if k in ('b1','b2','det','cone','aperture','f','v','M','dr','dz','D','Dx','Dxx','Dz','Dxz','Dzz','Hx','Hz','Hxx','Hxz','Hzz','metric_norm','offset','path','base_support','space_support','diam_y','budget','raw_gap')}
    return {k:[math.nextafter(float(v.a),-math.inf),math.nextafter(float(v.b),math.inf)] for k,v in vals.items()}


if __name__=='__main__':
    print(json.dumps(bounds(),indent=2))
