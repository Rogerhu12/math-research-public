"""Differentiate a composition of exact volume-preserving world shears through its complete surface two-jet."""
import numpy as np
import true_two_component_transverse_shear as shear


def third_profile_basis(height):
    """Third derivative of the primitive of the cubic cardinal spline."""
    distance = np.abs(np.asarray(height)[..., None] / shear.WIDTH - shear.CENTERS)
    return np.where(distance < 1, -2 + 3 * distance, np.maximum(0, 2 - distance)) / shear.WIDTH**2


def compose(frames, coefficients, jets):
    if len(frames) != len(coefficients):
        raise ValueError("each shear frame requires one coefficient matrix")
    for frame, field in zip(frames, coefficients):
        jets = shear.jets(frame, jets, field)
    return jets


def pullback_layer(frame, field, source, load, pointwise=False):
    """Return the incoming six world covectors and the two transverse coefficient loads."""
    numer, denom = shear.FRAMES[frame]
    axis, left, right = numer / denom
    transverse = np.stack((left, right))
    height = source[:, 0] @ axis
    derivative = source[:, 1:6] @ axis
    sx, sy = derivative[:, 0], derivative[:, 1]
    products = np.stack((sx * sx, sx * sy, sy * sy), axis=1)
    profile_loads = (load[:, 0], np.einsum("ni,nic->nc", derivative, load[:, 1:6]),
                     np.einsum("ni,nic->nc", products, load[:, 3:6]))
    basis = [shear.basis(height, order) for order in range(3)]
    coefficient_load = sum(
        (force @ transverse.T)[:, :, None] * value[:, None, :]
        for force, value in zip(profile_loads, basis)
    )
    first, second, third = ((b @ field.T) @ transverse for b in
                            (basis[1], basis[2], third_profile_basis(height)))
    incoming = load.copy()
    height_load = sum(np.einsum("nc,nc->n", f, b) for f, b in
                      zip(profile_loads, (first, second, third)))
    incoming[:, 0] += height_load[:, None] * axis
    linear_load = np.einsum("nic,nc->ni", load[:, 1:6], first)
    linear_load[:, 0] += np.einsum("nc,nc->n", 2*sx[:, None]*load[:, 3] + sy[:, None]*load[:, 4], second)
    linear_load[:, 1] += np.einsum("nc,nc->n", sx[:, None]*load[:, 4] + 2*sy[:, None]*load[:, 5], second)
    incoming[:, 1:6] += linear_load[:, :, None] * axis
    return incoming, coefficient_load if pointwise else coefficient_load.sum(axis=0)


def pullback(frames, coefficients, source, load, pointwise=False):
    if len(frames) != len(coefficients):
        raise ValueError("each shear frame requires one coefficient matrix")
    before = [source]
    for frame, field in zip(frames, coefficients):
        before.append(shear.jets(frame, before[-1], field))
    parameter_load = []
    for layer in reversed(range(len(frames))):
        load, local = pullback_layer(frames[layer], coefficients[layer], before[layer], load, pointwise)
        parameter_load.append(local)
    return load, np.stack(parameter_load[::-1])


def check_at_actual_surface(frames, source):
    if len(frames) < 2:
        raise ValueError("a noncommuting pair is required for this check")
    rng = np.random.default_rng(8013)
    subset = np.asarray(source)[::max(1, len(source)//31)][:31]
    values = rng.normal(0, .019, (len(frames), 2, shear.N))
    change = rng.normal(0, .03, values.shape)
    world = rng.normal(0, .067, subset.shape)
    load = rng.normal(size=subset.shape)
    original, control = pullback(frames, values, subset, load)
    local = pullback(frames, values, subset, load, pointwise=True)[1].sum(axis=1)
    collapse = np.max(np.abs(local - control))
    predicts = np.vdot(control, change) + np.vdot(original, world)
    h = 2**-16
    plus = compose(frames, values + h*change, subset + h*world)
    minus = compose(frames, values - h*change, subset - h*world)
    observed = np.vdot(load, (plus - minus)/(2*h))
    relative = abs(observed - predicts)/max(1., abs(observed), abs(predicts))
    if collapse > 1.e-11 or relative > 3.e-7:
        raise ArithmeticError(("composed world two-jet adjoint", collapse, relative))
    return dict(relative=float(relative), coefficient_sum=float(collapse))
