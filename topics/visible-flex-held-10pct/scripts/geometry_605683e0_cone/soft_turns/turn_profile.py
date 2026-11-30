"""Two smooth changes of meridian tangent, followed by a constant-angle collar."""
import math
from types import SimpleNamespace

import numpy as np
from numpy.polynomial.legendre import leggauss


NODES, WEIGHTS = leggauss(16)
NODES = (NODES + 1) / 2
WEIGHTS = WEIGHTS / 2
KIND = "two_signed_turns_reach_tenth_v1"


class Turns:
    def __init__(self, peak, cut, caps=(1.5, 1.9)):
        self.cut = float(cut["radius"])
        self.last_angle = -math.atan2(1.0, cut["backgroundSlope"])
        if not 0.10 < peak < 1.12 or cut["backgroundSecond"] != 0:
            raise ValueError("Invalid meridian peak or nonconical cut")
        pieces = []
        length, radius = 0.0, 1.0
        rounding = 0.1
        if len(caps)!=2 or min(caps)<=0 or max(caps)>2.65:
            raise ValueError("Invalid signed-turn curvature bounds")
        for start, end, cap in ((0.0, peak, caps[0]), (peak, self.last_angle, caps[1])):
            sign = 1 if end > start else -1
            t = abs(end - start) / (cap * (1 - rounding))
            angle = start
            for width, speed, acceleration in (
                (t*rounding, 0.0, sign*cap/(t*rounding)),
                (t*(1-2*rounding), sign*cap, 0.0),
                (t*rounding, sign*cap, -sign*cap/(t*rounding)),
            ):
                pieces.append((length, radius, angle, speed, acceleration))
                u = width * NODES
                radius += width * (np.sin(angle + u*(speed + 0.5*acceleration*u)) @ WEIGHTS)
                angle += width * (speed + 0.5*acceleration*width)
                length += width
            if abs(angle-end) > 1e-14:
                raise ArithmeticError("Different terminal tangent")
        pieces.append((length, radius, self.last_angle, 0.0, 0.0))
        self.pieces = np.asarray(pieces)
        self.end = length + (self.cut-radius)/math.sin(self.last_angle)
        self.join = self.end - 0.05
        if self.join <= length:
            raise ValueError("The actual constant-angle interval is too short")
        self.breaks = np.r_[self.pieces[:, 0], self.join, self.end]

    def profile(self, s):
        s = np.atleast_1d(np.asarray(s, float))
        i = np.clip(np.searchsorted(self.pieces[:, 0], s, side="right")-1, 0, len(self.pieces)-1)
        start, radius, angle, speed, accel = self.pieces[i].T
        u = s-start
        g = u[:, None]*NODES
        at = angle[:,None] + g*(speed[:,None] + 0.5*accel[:,None]*g)
        radius = radius + u*(np.sin(at) @ WEIGHTS)
        tangent = angle + u*(speed + 0.5*accel*u)
        return radius, np.sin(tangent), np.cos(tangent)*(speed + accel*u)


def install():
    import f6curve_bidirectional_bridge as bridges
    import fixed_metric_mode3_flow as flow
    base = flow.PlanarSymmetryFlow
    old_init, old_profile, old_bridge = base.__init__, base.profile, bridges.DirectionalBridge

    def bridge(cut, *args):
        if cut.get("_prefix_bridge", {}).get("kind") != KIND:
            return old_bridge(cut, *args)
        return SimpleNamespace(L=0.05, sigma=-1.0, cut=cut, breakpoints=np.array([0.0, 0.05]))

    def init(self, *args, **kwargs):
        old_init(self, *args, **kwargs)
        if self.cfg.get("prefix_bridge", {}).get("kind") == KIND:
            path = Turns(self.cfg["delta"], self.port_data["cut"], self.cfg.get("turn_caps",(1.5,1.9)))
            self.actual_turns = path
            self.prefix_end, self.end = path.join, path.end
            self.breakpoints, self.breaks = path.breaks[:-1], path.breaks
            self.period = self.prefix_end
            self.Tu = self.Td = self.prefix_end/2

    def profile(self, s):
        if hasattr(self, "actual_turns"):
            return self.actual_turns.profile(s)
        return old_profile(self, s)

    bridges.DirectionalBridge = bridge
    flow.DirectionalBridge = bridge
    base.__init__, base.profile = init, profile
