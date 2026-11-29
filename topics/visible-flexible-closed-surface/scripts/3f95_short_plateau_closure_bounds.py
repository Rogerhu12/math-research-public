"""Directed angular and all-point budgets for the actual R333 / R337 shell join."""
import json
from mpmath import iv


def verify():
    iv.dps=40;I=iv.mpf
    b,d,e,a=I('.523'),I('.245'),I('.012'),I('1.48');K=a/(d-e)
    step=I(1)/2000;rp=I('1.041');height=I('1.02')
    def P(t):return t**4*(I(5)/2-3*t+t*t)
    def angle(j):
        q=j*step
        if j<=24:return K*e*P(q/e)
        if j<=466:return K*(q-e/2)
        if j<=490:return a-K*e*P((d-q)/e)
        return a
    C=I(0);h=I(0);lower=height/rp
    for j in range(1036):
        q=j*step;w=I([angle(j).a,angle(j+1).b])
        C+=step*iv.cos(w);h+=step*iv.sin(w)
        Rupper=iv.sqrt((b+C)**2+rp**2-(b+q)**2)
        lower=min(lower,((height-h)/Rupper).a)
    curve=I('.87117');rad0=I('1.277');shift=I('.040')
    # R333 controls the angle from the material angular frame to the bare tangent.
    angular_det=curve-rad0*I('.210')-shift
    old_radius=rad0+shift
    old_slope=(I('.350001')+I('.162'))/(curve-shift)
    reach_side_slope=iv.sqrt((I('2.194')+old_radius)**2+(I('.233')+height)**2)
    oldnorm=iv.sqrt(old_radius**2+height**2)
    assert lower>I('.75') and old_slope<I('.617') and angular_det>I('.562')
    assert height-h>I('.598') and oldnorm<I('1.67') and reach_side_slope<I('3.73')
    return dict(capSlopeGreaterThan=float(lower.a)-1e-14,collarSlopeLessThan=float(old_slope.b)+1e-14,
                collarHorizontalAngularDeterminantGreaterThan=float(angular_det.a)-1e-14,
                capExteriorGermMinimumZGreaterThan=float((height-h).a)-1e-14,
                wholeNonarmNormLessThan=float(oldnorm.b)+1e-14,
                armNonarmDistanceLessThan=float(reach_side_slope.b)+1e-14)


if __name__=='__main__':print(json.dumps(verify(),indent=2))

