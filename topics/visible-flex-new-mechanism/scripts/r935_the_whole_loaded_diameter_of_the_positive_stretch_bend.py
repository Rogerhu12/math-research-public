"""Whole endpoint enclosure for the positive-stretch center and all independent Cartesian fields."""
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import Body,F
from r935_directed_projective_diameter_after_a_piecewise_bishop_center_motion import FoldedEndpoint
from r935_a_polynomial_bishop_center_with_positive_inner_transverse_stretch import pieces


class GuardedEndpoint(FoldedEndpoint):
    def __init__(self,world,power,parameters):
        Body.__init__(self,world.model,world.axis,world.modes,world.fields,power)
        pose=[[F(float(v)) for v in x] for x in parameters[:12].reshape(4,3)]
        fraction=F(float(parameters[12]))
        self.bands=pieces(self.ax,self.b,self.alpha,pose,fraction,as_power=True)
        self.ds=2*self.ax[2]/len(self.bands)
