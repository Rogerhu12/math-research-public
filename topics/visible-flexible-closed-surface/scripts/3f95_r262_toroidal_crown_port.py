"""Exact rotational upper crown and inner cylinder; Cartesian jets in the rotating frame."""
import numpy as np


def coefficients(s, outer_radius, outer_height):
    """Return (rho, rho_s, rho_ss), (z, z_s, z_ss) in the common material s."""
    if not 0.90 <= outer_radius <= 1.05 or not 0.90 <= outer_height <= 1.25:
        raise ValueError("The actual crown is proved for 0.9 <= B <= 1.05 and 0.9 <= H <= 1.25")
    if not 0 <= s <= 1 + outer_height:
        raise ValueError("Material s must be on the selected physical crown or cylinder")
    if s > 1:
        return (.45, 0., 0.), (1+outer_height-s, -1., 0.)
    t=1-s
    x=t*(1-t)
    xt=1-2*t
    width=outer_radius-.45
    profile=t**3*(10-15*t+6*t*t)
    return ((.45+width*profile, -30*width*x*x, 60*width*x*xt),
            (outer_height+x+x*x, -xt*(1+2*x), -12*x))


def physical_jets(s, u, outer_radius=1., outer_height=1.05):
    rr, zz=coefficients(s,outer_radius,outer_height)
    angles=np.asarray(u)
    if angles.ndim != 1:
        raise ValueError("Provide a flat array of material angles")
    ans=np.zeros((3,3,len(angles),3))
    for a,(rho,z) in enumerate(zip(rr,zz)):
        ans[a,0,:,0]=rho
        ans[a,0,:,2]=z
        ans[a,1,:,1]=rho
        ans[a,2,:,0]=-rho
    return ans


def fixed_metric(s, outer_radius=1., outer_height=1.05):
    rr,zz=coefficients(s,outer_radius,outer_height)
    return rr[1]**2+zz[1]**2,0.,rr[0]**2


class RightPort:
    """The bridge right(end,scale,shift,u), with end equal to the crown cut s."""
    def __init__(self,outer_radius=1.,outer_height=1.05):
        coefficients(0.,outer_radius,outer_height)
        self.outer_radius=outer_radius
        self.outer_height=outer_height

    def right(self,end,scale,shift,u):
        if scale!=1 or shift!=0:
            raise ValueError("Use the certified scale and axial placement")
        return physical_jets(end,u,self.outer_radius,self.outer_height)
