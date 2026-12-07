"""Full angular R1304 collar on the exact c=3.82 radial metric."""
import argparse
from fractions import Fraction as F
from pathlib import Path

from r1330_radial_codazzi_budget import profile_data, read_station

C=F("3.82")
L=F(".12635")


def cos_box(x):
    assert 0<=x<=F(1)
    term=F(1);s=term
    for j in range(1,8):
        term=term*x*x/((2*j)*(2*j-1))
        s+=(-1)**j*term
        if j==6:upper=s
    return s,upper


def check(path):
    r0,_=read_station(profile_data(path),F(0));rlo,rhi=r0
    dstar=F(1)/F("3.89")
    d0=rlo/(F(1,2)+F(32768,12870))
    loss=F(0)
    for i in range(64):
        co0=cos_box(C*L*i/64)[1]
        co1=cos_box(C*L*(i+1)/64)[0]
        r=rhi+(1-co1)/(2*C)
        M=2*r/co1
        G=(C*(M-dstar)-3)/4-(dstar/4+C*dstar**2)/M
        # log(co0/co1) <= co0/co1-1. The bracket G increases in M.
        loss+=max(F(0),G)*(co0/co1-1)/C
    d=d0-loss
    assert d>dstar and 1/d<C
    waist_max=1/d0
    horizontal=C*L*L/2
    assert horizontal*waist_max<1
    foot_arc=horizontal/(1-horizontal*waist_max)
    frame_angle=C*L+waist_max*foot_arc
    assert frame_angle<F(".604")<F(3,2)
    gap=rlo*F(".6204259566573")
    diameter=2*rhi*F("1.2939521484057")+2*L
    assert gap/diameter>F(".2152")
    # The smallest .88-angle chord is centered on the high-curvature axis.
    delta=F(".88");step=delta/128;turn=F(0);component=F(0)
    for i in range(64):
        upper_cos=cos_box(i*step)[1]
        turn+=step*(F(1,2)+F(32768,12870)*upper_cos**16)
        component+=step*cos_box(turn)[0]
    short_center=2*rlo*component
    antipodal=2*rlo*F(".6735261917483")
    far=min(short_center,antipodal)-2*horizontal
    rmax=rhi+(1-cos_box(C*L)[0])/(2*C)
    scaled_length_squared=C**2*((2*L)**2+(rmax*delta)**2)
    assert far>2/C and scaled_length_squared<F("3.14")**2
    print("waist .88 chord lower",float(short_center),"far space chord lower",float(far),
          "near intrinsic (c*length)^2 upper",float(scaled_length_squared))
    print("64 exact comparison cells; loss upper",float(loss),"U,V lower",float(d),
          "positive principal upper",float(1/d),"sharp whole-collar absolute bound",float(C))
    print("plane drift upper",float(horizontal),"foot arc upper",float(foot_arc),
          "frame angle upper",float(frame_angle))
    print("initial diameter upper",float(diameter),"four-label lower",float(gap),
          "ratio lower",float(gap/diameter))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("material",type=Path)
    check(p.parse_args().material)
