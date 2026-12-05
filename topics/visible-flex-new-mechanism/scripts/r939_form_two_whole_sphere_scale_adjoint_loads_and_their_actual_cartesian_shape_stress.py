"""Whole-sphere log-scale mismatch and its two-chart adjoint stress.

The caller supplies one and the same forward Galerkin operator, its actual
periodic basis with exact harmonic tails, and the target log factor in the
common chart. Core and tail quadrature loads are added before solving the
two adjoints. This module never replaces the full metric eigenvalue test
by an area-factor test when the finite chart is not exactly conformal.
"""
import numpy as np


def round_weight(coordinates):
    coordinates = np.asarray(coordinates, dtype=float)
    U = coordinates[:, 0]
    exp = np.exp(-2 * np.abs(U))
    value = 4 * exp / (1 + exp) ** 2
    gradient = np.zeros_like(coordinates)
    gradient[:, 0] = -2 * np.tanh(U) * value
    return value, gradient


def terms(metric, coordinates, map_gradient, target_log,
          target_gradient, weight=None, weight_gradient=None):
    """Point fields for J=integral omega(y)*(log(rho)-log(rho_*))^2/2 dy.

    metric: (N,2,2) in the original x,u coordinates.
    map_gradient: (N,2,2), common-coordinate row and material column.
    target_gradient: (N,2) in the common coordinates, not material ones.
    Quadrature weights are not included in the returned point fields.
    """
    I = np.asarray(metric, dtype=float)
    y = np.asarray(coordinates, dtype=float)
    B = np.asarray(map_gradient, dtype=float)
    log_target = np.asarray(target_log, dtype=float)
    target_gradient = np.asarray(target_gradient, dtype=float)
    if I.ndim != 3 or I.shape[1:] != (2, 2):
        raise ValueError("Expected full actual two-dimensional metrics")
    count = len(I)
    if (y.shape != (count, 2) or B.shape != I.shape or
            log_target.shape != (count,) or target_gradient.shape != y.shape):
        raise ValueError("Metric, chart and target labels do not match")
    if any(not np.isfinite(v).all()
           for v in (I, y, B, log_target, target_gradient)):
        raise ArithmeticError("A physical metric or chart value is not finite")
    eigenvalue = np.linalg.eigvalsh(I)[:, 0]
    determinant = np.linalg.det(I)
    j = np.linalg.det(B)
    if np.any(eigenvalue <= 0) or np.any(j <= 0):
        raise ArithmeticError("The actual metric or supplied chart is not positive")
    if weight is None and weight_gradient is None:
        weight, weight_gradient = round_weight(y)
    elif weight is None or weight_gradient is None:
        raise ValueError("Supply both the weight and its common-coordinate gradient")
    weight = np.asarray(weight, dtype=float)
    weight_gradient = np.asarray(weight_gradient, dtype=float)
    if weight.shape != (count,) or weight_gradient.shape != y.shape:
        raise ValueError("Weight fields have incorrect labels")
    if np.any(weight < 0) or not np.isfinite(weight).all() or not np.isfinite(weight_gradient).all():
        raise ValueError("Invalid common-coordinate quadrature weight")
    d = np.sqrt(determinant)
    inv = np.linalg.inv(I)
    inverse_map = np.linalg.inv(B)
    log_area = np.log(d) - np.log(j)
    error = log_area - log_target
    phi = .5 * error * error
    t = j * weight * error
    q = j * weight * (phi - error)
    h = j[:, None] * (phi[:, None] * weight_gradient
         - (weight * error)[:, None] * target_gradient)
    return dict(
        metric=I, inverse_metric=inv, physical_area=d, conductivity=d[:, None, None] * inv,
        coordinates=y, map_gradient=B, inverse_map_gradient=inverse_map,
        chart_jacobian=j, log_area=log_area, log_error=error,
        objective_density=j * weight * phi, t=t, q=q, h=h,
        target_log=log_target, weight=weight, weight_gradient=weight_gradient,
        objective_kind='log_area',
        direct_metric_stress=.5 * t[:, None, None] * inv,
        chart_flux=q[:, None, None] * inverse_map)


def tensor_terms(metric, coordinates, map_gradient, target_log,
                 target_gradient, weight=None, weight_gradient=None):
    """Full relative-Gram objective, including finite-chart anisotropy.

    J = integral omega(y) * ||K(y)-Id||_F^2 / 4 dy.
    K = (Dchi)^(-T) I (Dchi)^(-1) / rho_*(chi).
    The two adjoints and physical-stress calls are otherwise unchanged.
    """
    point = terms(metric, coordinates, map_gradient, target_log,
                  target_gradient, weight, weight_gradient)
    C = point["inverse_map_gradient"]
    I = point["metric"]
    inverse_factor = np.exp(-point["target_log"])
    K = (C.swapaxes(1, 2) @ I @ C) * inverse_factor[:, None, None]
    if not np.isfinite(K).all():
        raise ArithmeticError("The full relative metric is not finite")
    difference = K - np.eye(2)
    phi = .25 * np.sum(difference * difference, axis=(1, 2))
    derivative = .5 * difference
    trace = np.einsum("nij,nij->n", derivative, K)
    j, weight = point["chart_jacobian"], point["weight"]
    density = j * weight
    flux = density[:, None, None] * (
        C @ (phi[:, None, None] * np.eye(2) - 2 * (derivative @ K)))
    direct = (density * inverse_factor)[:, None, None] * (
        C @ derivative @ C.swapaxes(1, 2))
    target_gradient = np.asarray(target_gradient, dtype=float)
    h = j[:, None] * (
        phi[:, None] * point["weight_gradient"]
        - (weight * trace)[:, None] * target_gradient)
    point.update(
        objective_kind="complete_relative_tensor",
        relative_tensor=K, tensor_objective_derivative=derivative,
        objective_density=density * phi, t=density * trace, q=None, h=h,
        direct_metric_stress=direct, chart_flux=flux)
    return point


def adjoint_load(point, basis, dx, du, weights):
    """Two right sides, including any supplied core or harmonic-tail batch.

    All basis matrices have shape (N,number_of_forward_coefficients).
    The return has shape (number_of_forward_coefficients,2).
    """
    basis, dx, du = (np.asarray(v, dtype=float) for v in (basis, dx, du))
    weights = np.asarray(weights, dtype=float)
    count = len(point["t"])
    if basis.shape != dx.shape or basis.shape != du.shape or basis.shape[0] != count:
        raise ValueError("Adjoint basis and actual quadrature points differ")
    if weights.shape != (count,):
        raise ValueError("Incorrect material quadrature weights")
    flux = point["chart_flux"]
    load = (dx.T @ (weights[:, None] * flux[:, 0, :])
            + du.T @ (weights[:, None] * flux[:, 1, :])
            + basis.T @ (weights[:, None] * point["h"]))
    return load


def core_stress(point, adjoint_coefficients, dx, du):
    """S for deltaJ=integral S:deltaI at the original material core points."""
    coefficients = np.asarray(adjoint_coefficients, dtype=float)
    dx, du = np.asarray(dx, dtype=float), np.asarray(du, dtype=float)
    if coefficients.shape != (dx.shape[1], 2) or du.shape != dx.shape:
        raise ValueError("The two adjoints use a different forward trial space")
    gradient = np.stack((dx @ coefficients, du @ coefficients), axis=1)
    tensor = gradient @ point["map_gradient"]
    tensor = .5 * (tensor + tensor.swapaxes(1, 2))
    contraction = np.einsum("nij,nij->n", tensor, point["conductivity"])
    inverse = point["inverse_metric"]
    S = (point["direct_metric_stress"]
         - .5 * contraction[:, None, None] * inverse
         + point["physical_area"][:, None, None] * (inverse @ tensor @ inverse))
    return S, gradient


def physical_stress(cartesian_first_jets, metric_stress):
    """Return 2 DX S, with actual x,u first jets of shape (N,3,2)."""
    P = np.asarray(cartesian_first_jets, dtype=float)
    S = np.asarray(metric_stress, dtype=float)
    if P.ndim != 3 or P.shape[1:] != (3, 2) or S.shape != (len(P), 2, 2):
        raise ValueError("Expected actual Cartesian first jets and a symmetric metric stress")
    return 2 * (P @ S)


def project_physical(stress, displacement_first_jets, weights):
    """One true physical-column derivative, with all column derivatives included."""
    stress = np.asarray(stress, dtype=float)
    displacement = np.asarray(displacement_first_jets, dtype=float)
    weights = np.asarray(weights, dtype=float)
    if displacement.shape != stress.shape or weights.shape != (len(stress),):
        raise ValueError("The physical column and retained stress use different labels")
    return float(np.einsum("n,nci,nci->", weights, stress, displacement))


def reference_gradient(point, target_basis_at_chart, weights):
    basis = np.asarray(target_basis_at_chart, dtype=float)
    weights = np.asarray(weights, dtype=float)
    return -(basis.T @ (weights * point["t"]))


def shift_gradient(point, weights):
    """Derivative of the two post-chart constants; sum over core and tails."""
    return np.einsum("n,na->a", np.asarray(weights), point["h"])


def read(point, weights):
    """Small finite-quadrature diagnostics, including the separate true anisotropy."""
    weights = np.asarray(weights, dtype=float)
    C = point["inverse_map_gradient"]
    induced = C.swapaxes(1, 2) @ point["metric"] @ C
    area = point["physical_area"] / point["chart_jacobian"]
    relative = np.linalg.eigvalsh(induced / area[:, None, None])
    K = point.get("relative_tensor")
    if K is None:
        K = induced * np.exp(-point["target_log"])[:, None, None]
    return dict(
        quadrature_points=len(weights),
        objective_kind=point["objective_kind"],
        weighted_objective=float(weights @ point["objective_density"]),
        maximum_sampled_relative_metric_error=float(np.max(abs(np.linalg.eigvalsh(K) - 1.))),
        maximum_sampled_log_scale_error=float(np.max(abs(point["log_error"]))),
        minimum_sampled_chart_jacobian=float(point["chart_jacobian"].min()),
        maximum_sampled_anisotropy=float(np.max(abs(relative - 1.))),
        finite_quadrature_only=True,
        positive_samples_do_not_certify_a_global_chart=True,
        small_integral_error_does_not_certify_uniform_metric_error=True)


def general_tensor_terms(metric, coordinates, map_gradient, target_tensor,
                         target_tensor_gradient, weight=None, weight_gradient=None,
                         spectral_temperature=0., exponent_shift=0.):
    """Use one frozen general positive tensor G and its true two derivatives.

    target_tensor_gradient[n,i,j,a] is d G_ij / d y^a in the same
    common coordinates as target_tensor. The objective is
    tr((G^{-1} H-Id)^2)/4, H=(Dchi)^{-T} I (Dchi)^{-1}.
    """
    G = np.asarray(target_tensor, dtype=float)
    dG = np.asarray(target_tensor_gradient, dtype=float)
    I = np.asarray(metric, dtype=float)
    if G.shape != I.shape or dG.shape != I.shape + (2,):
        raise ValueError("The common tensor and both derivatives use different material labels")
    if (not np.isfinite(G).all() or not np.isfinite(dG).all()
            or np.max(abs(G - G.swapaxes(1, 2))) > 1e-10 * max(1., float(np.max(abs(G))))):
        raise ValueError("The reference tensor must be finite and symmetric")
    if np.any(np.linalg.eigvalsh(G)[:, 0] <= 0):
        raise ArithmeticError("The one common reference tensor is not positive")
    R = np.linalg.inv(G)
    log_scale = .5 * np.linalg.slogdet(G)[1]
    scale_gradient = .5 * np.einsum("nij,njia->na", R, dG)
    point = terms(I, coordinates, map_gradient, log_scale, scale_gradient,
                  weight, weight_gradient)
    C = point["inverse_map_gradient"]
    H = C.swapaxes(1, 2) @ I @ C
    white = np.linalg.inv(np.linalg.cholesky(G))
    K = white @ H @ white.swapaxes(1, 2)
    temperature = float(spectral_temperature)
    shift = float(exponent_shift)
    if temperature < 0 or not np.isfinite([temperature, shift]).all():
        raise ValueError("Invalid fixed spectral penalty")
    if temperature == 0:
        difference = K - np.eye(2)
        phi = .25 * np.sum(difference * difference, axis=(1, 2))
        RHR = R @ H @ R
        DH = .5 * (RHR - R)
        DG = .5 * (RHR - RHR @ H @ R)
    else:
        eigenvalue, eigenvector = np.linalg.eigh(K)
        error = eigenvalue - 1.
        argument = .5 * temperature * error * error
        with np.errstate(over="ignore", invalid="ignore"):
            phi = np.exp(-shift) * np.sum(np.expm1(argument), axis=1) / temperature
            slope = np.exp(argument - shift) * error
        DK = (eigenvector * slope[:, None, :]) @ eigenvector.swapaxes(1, 2)
        DH = white.swapaxes(1, 2) @ DK @ white
        DG = -.5 * (R @ H @ DH + DH @ H @ R)
    if any(not np.isfinite(v).all() for v in (phi, DH, DG)):
        raise ArithmeticError("The full spectral penalty is not finite on this actual candidate")
    DH = .5 * (DH + DH.swapaxes(1, 2))
    DG = .5 * (DG + DG.swapaxes(1, 2))
    j, omega = point["chart_jacobian"], point["weight"]
    density = j * omega
    flux = density[:, None, None] * (C @ (phi[:, None, None] * np.eye(2) - 2 * (DH @ H)))
    direct = density[:, None, None] * (C @ DH @ C.swapaxes(1, 2))
    reference_evaluation = np.einsum("nij,nija->na", DG, dG)
    h = j[:, None] * (phi[:, None] * point["weight_gradient"]
                     + omega[:, None] * reference_evaluation)
    trace = np.einsum("nij,nij->n", DH, H)
    point.update(
        objective_kind=("complete_general_reference_tensor" if temperature == 0
                        else "exponential_full_relative_spectrum"),
        spectral_temperature=temperature, fixed_exponent_shift=shift,
        relative_tensor=K, common_induced_tensor=H, target_tensor=G,
        target_tensor_gradient=dG, induced_tensor_objective_derivative=DH,
        target_tensor_objective_derivative=DG,
        objective_density=density * phi, t=density * trace, q=None,
        h=h, direct_metric_stress=direct, chart_flux=flux)
    return point


def general_reference_gradient(point, variation_at_chart, weights):
    """Variation of the one shared target tensor, already in common coordinates."""
    dG = np.asarray(variation_at_chart, dtype=float)
    if dG.shape != point["target_tensor"].shape:
        raise ValueError("The one reference variation uses different material points")
    density = point["chart_jacobian"] * point["weight"] * np.asarray(weights)
    return float(np.einsum("n,nij,nij->", density,
                          point["target_tensor_objective_derivative"], dG))
