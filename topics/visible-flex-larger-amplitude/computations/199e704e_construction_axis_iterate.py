"""Two-setting numerical check of a second cylindrical chord correction."""
import json
from importlib import import_module
from math import factorial

import numpy as np
from numpy.polynomial.legendre import leggauss

axis = import_module("199e704e_construction_axis_chord")


def products(a, b):
    return np.einsum("...ai,...bi->...ab", a, b)


def negative_stress(z, y, kappa):
    _, first = axis.correction(z, y, kappa, order=20)
    return -products(first, first)


def second_jet(z, y, kappa, distance, step_fraction, order):
    """Numerically differentiate the input tensor before the ruling integrals."""
    z, y = np.broadcast_arrays(z, y)
    lower = np.sign(y)*np.minimum(abs(y), np.sqrt(np.maximum(
        0., (axis.RIM-abs(z))*(axis.RIM+abs(z)))))
    half = (y-lower)/2
    nodes, weights = leggauss(order)
    inside = lower[..., None] + half[..., None]*(1+nodes)
    all_y = np.concatenate((inside, y[..., None]), axis=-1)
    all_z = z[..., None] + np.zeros_like(all_y)
    dz = step_fraction*distance
    shifts = np.arange(-3, 4, dtype=float)
    stencil = np.vstack([shifts**d for d in range(7)])
    samples = np.stack([negative_stress(all_z+i*dz, all_y, kappa) for i in shifts])

    def derivative(degree):
        rhs = np.zeros(7)
        rhs[degree] = factorial(degree)
        coeff = np.linalg.solve(stencil, rhs)
        return np.einsum("i,i...jk->...jk", coeff, samples)/dz**degree

    def integral(values):
        return half*np.sum(values*weights, axis=-1)

    tensor, first, second, third = samples[3], derivative(1), derivative(2), derivative(3)
    remaining = y[..., None] - inside
    u = integral(tensor[..., :-1, 0, 1] - .5*remaining*first[..., :-1, 1, 1])
    uz = integral(first[..., :-1, 0, 1] - .5*remaining*second[..., :-1, 1, 1])
    uzz = integral(second[..., :-1, 0, 1] - .5*remaining*third[..., :-1, 1, 1])
    vz = .5*integral(first[..., :-1, 1, 1])
    vzz = .5*integral(second[..., :-1, 1, 1])
    uy = tensor[..., -1, 0, 1]-vz
    vy = tensor[..., -1, 1, 1]/2
    w = (uz-tensor[..., -1, 0, 0]/2)/kappa
    wz = (uzz-first[..., -1, 0, 0]/2)/kappa
    dy = step_fraction*np.sqrt(distance*axis.RIM)
    coeff_y = np.array([1., -8., 0., 8., -1.])/(12*dy)
    stress_y = sum(c*negative_stress(z, y+j*dy, kappa)[..., 0, 0]
                   for j,c in zip(range(-2, 3), coeff_y) if c)
    wy = (first[..., -1, 0, 1]-vzz-.5*stress_y)/kappa
    z_jet = np.stack((uz-kappa*w, vz, wz+kappa*u), axis=-1)
    y_jet = np.stack((uy, vy, wy), axis=-1)
    return np.stack((z_jet, y_jet), axis=-2)


def maximum(a):
    return float(np.max(abs(np.linalg.eigvalsh(a))))


def main():
    for kappa in (-.58, -.125):
        for distance in (1e-7, 1e-9, 1e-10):
            angles = np.linspace(0., min(.08, 3*np.sqrt(distance/axis.RIM)), 33)
            r = axis.RIM+distance
            z, y = r*np.cos(angles), r*np.sin(angles)
            _, first = axis.correction(z, y, kappa, order=20)
            estimates = []
            for step, order in ((.002, 22), (.001, 28)):
                second = second_jet(z, y, kappa, distance, step, order)
                cross = products(first, second)
                estimates.append(maximum(cross+cross.swapaxes(-1, -2)+products(second, second)))
            print(json.dumps(dict(curvature=kappa, arclength=distance,
                                 pure=float(r*r*np.max(abs(axis.fjet(z, y)[0]))),
                                 first=maximum(products(first, first)),
                                 second_estimates=estimates)), flush=True)


if __name__=="__main__":
    main()
