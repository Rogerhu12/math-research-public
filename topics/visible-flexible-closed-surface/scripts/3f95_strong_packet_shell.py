"""Outer shell and conditional inlay budget for the six alternating planar packets."""
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def load(name):
    p = Path(__file__).with_name(name + '.py')
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = load('3f95_strong_tilted_mast_proof')
I, G, rat = M.I, M.G, M.QI


def shell(n=2048):
    # T is the convex hull of these points. The waist normal section is centered at height -h.
    T = ((Q(-38,100), Q(-4,100)), (Q(38,100), Q(-4,100)),
         (Q(38,100), Q(4,100)), (Q(0), Q(67,100)), (Q(-38,100), Q(4,100)))
    poly = rat(max((x-u)**2+(y-v)**2 for x,y in T for u,v in T)).sqrt()
    rs = rat(Q(12,1000)); smooth = rat(Q(2,1000))
    outer = rat(Q(67,100))
    # Minkowski averages of rotated T preserve B_.04 and the maximum width.
    # h_{Omega} >= h_T + rs - max ||v||*d, and the remote witness (0,.67) belongs to Omega.
    inclusion_clearance = rs - outer * smooth
    inradius = rat(Q(4,100)) + rs

    L = rat(Q(18,100))
    e = rat(Q(1,40))
    nodes = I(np.arange(n+1))/n
    gam = G.PI*M.trap(nodes,e,2)/2
    co,si = G.small_trig(gam,True),G.small_trig(gam)
    q = M.prefix(co,L/n,False)
    drop = M.prefix(si,L/n,True)
    h = drop[-1]
    qc,dc,cc,ss = map(M.cell, (q,drop,co,si))
    rho = (qc.square()+(h-dc).square()).sqrt()
    support = (inradius+qc)*ss+(h-dc)*cc
    k = G.PI/(2*L*(1-e))
    reach = rat(Q(107,1000))
    theta = rat(Q(83,2000)); width = rat(Q(12,1000))
    # Every q packet is the same symmetric nonnegative function, supported away from the plateau.
    # b int q <= w(sec(theta)-1). The six projections in the yy direction exactly close.
    cos = G.small_trig(theta,True)
    wx = width*(I(1)/cos-1)
    Zamp = 3*(width+wx)*theta
    # End phases are +/-theta. By mirror and closure, Y(0)=0. Concavity sin(2z)<=2sin z.
    # Z(0) = 2 I(1/2)-I(1) <= (w+b int q)*(theta/2)^3.
    zH = (width+wx)*(theta/2).square()*(theta/2)+(width/2+wx)*theta
    yH = width/2+wx
    R = max(float(rho.h.max()),float((h+Zamp).h))
    D = poly+2*rs+2*I(R)
    # In initial body coordinates undo the moving H frame: X0 is rigid on the bottom
    # and remote at (0,.67,-2h). R_{2theta} gives a signed bottom-plane separation.
    # If q_i=(Y_H, +/-Z_H), F_0^-1 F_pi relative rotation -2theta.
    # The plane displacement accounts for both q_i by subtracting 2|Z_H|.
    held = ((outer-yH)*G.small_trig(2*theta)
            -2*h*(1-G.small_trig(2*theta,True))-2*zH)
    fixed = rat(Q(216,1000))
    # Actual inlay tangent plane is represented by unit normal (nx,ny,nz), nx,ny in abs.
    # Combined with actual projected coordinate enclosure this is a direct global support gate.
    Nx,Ny = rat(Q(24,10000)),rat(Q(43,1000))
    px,py = rat(Q(38,100)),rat(Q(4,100))
    nz=(1-Nx.square()-Ny.square()).sqrt()
    inset_support = nz*(h-Zamp)-px*Nx-py*Ny
    assert inclusion_clearance.l>0
    assert support.l.min()>reach.h and (k*reach).h<1
    checked = dict(
        radial_cells=n,quarter_width=[float(q[-1].l),float(q[-1].h)],
        half_height=[float(h.l),float(h.h)],rim_cross_radius=float(rho.h.max()),
        mouth_fit_clearance_lower=float(inclusion_clearance.l),shell_support_lower=float(support.l.min()),
        shell_curvature_upper=float(k.h),six_packet_Z_upper=float(Zamp.h),
        fixed_strip_center_Y_upper=float(yH.h),fixed_strip_center_Z_upper=float(zH.h),
        conditional_inlay_support_lower=float(inset_support.l),diameter_upper=float(D.h),
        held_lower=float(held.l),held_over_D=float((held/D).l),fixed_over_D=float((fixed/D).l),
        reach_over_D=float((reach/D).l),inlay_normal_assumptions=['abs(nx)<=.0024','abs(ny)<=.043'],
        inlay_position_assumptions=['abs(X)<=.38','abs(Y)<=.04'],
        inlay_curvature_assumption='abs(k_i)<1000/107', conditional=True)
    assert inset_support.l>reach.h and (held/D).l>.05 and (fixed/D).l>.2 and (reach/D).l>.1,checked
    return checked


if __name__=='__main__':
    print(json.dumps(dict(source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),**shell()),sort_keys=True))
