"""Evaluate the fixed keep metric's radial slope and its derivative for Cartesian readback."""
from affine_macro_model import modification
from annulus_lobatto import fl


def background(r, R, coef):
    x2 = (r/R)**2
    w = float(fl.K)*r*(1-2*x2/3+x2*x2/5)
    wp = float(fl.K)*(1-x2)**2
    dw, dp = modification(r,w,wp,coef)
    return w+dw, wp+dp
