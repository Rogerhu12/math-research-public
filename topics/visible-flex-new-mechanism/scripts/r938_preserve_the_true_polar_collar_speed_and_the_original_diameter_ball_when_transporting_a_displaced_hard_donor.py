"""Transport an off-axis polar donor difference while keeping the entire original diameter ball."""
import numpy as np
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as cap


def constant(template, value):
    result = np.zeros_like(template)
    result[0] = value
    return result


def dot(left, right):
    return sum(cap.product(left[..., i], right[..., i]) for i in range(3))


def unit_transition(x):
    t = np.clip(x[0], 0., 1.)
    return cap.scalar(x, t**3*(10.-15.*t+6.*t*t),
                      30.*t*t*(1.-t)**2, 60.*t*(1.-t)*(1.-2.*t))


def ball_fraction(world, delta, center, radius, sigma, margin):
    """Identity on the safe interior, including all zero displacements."""
    relative = world.copy()
    relative[0] -= center
    length2 = dot(relative, relative)
    slack = constant(length2, radius**2) - length2
    gain = 2.*dot(relative, delta) + dot(delta, delta)
    if np.min(slack[0]) < -1.e-12:
        raise ValueError('Input position leaves the certified parent ball')
    norm = np.hypot(gain[0], sigma)
    hyp = cap.scalar(gain, norm, gain[0]/norm, sigma**2/norm**3)
    positive = .5*(gain+hyp)
    # Avoid cancellation when gain is large and negative, including in its derivatives.
    negative = gain[0] < 0.
    if np.any(negative):
        stable = .5*sigma**2*cap.inverse((hyp-gain)[:,negative])
        positive[:,negative] = stable
    alpha = cap.product(slack, cap.inverse(slack+positive))
    fade = unit_transition((slack-gain)/margin)
    return alpha + cap.product(fade, constant(alpha,1.)-alpha)


def field(world,s,u,L,beta,old,new,center,radius,marks,amount,recipe):
    """Construct one complete six-jet field using only the frozen parent and the two exact caps."""
    sample = recipe['difference_sample']
    source = old.collar(s,u,L,beta,sample)
    receiver = new.collar(s,u,L,beta,sample)
    start = cap.narrow_gate(s,L,recipe['carry_fraction'])
    delta = cap.multiply(start, receiver-source)
    fraction = ball_fraction(world,delta,center,radius,recipe['sigma'],recipe['margin'])
    moved = cap.guide(world+cap.multiply(fraction,delta),s,u,L,marks,amount)
    far,near = recipe['exact_collar']
    if not 0. < near < far <= recipe['certified_depth']:
        raise ValueError('Physical upper support leaves the certified hard-cap extension')
    clamp = cap.narrow_gate(s,L,[1.-far/L,1.-near/L])
    # The cap is evaluated with its true physical radius at EVERY point where clamp is nonzero.
    exact = new.collar(s,u,L,beta,(far,far+.004))
    merged = moved+cap.multiply(clamp,exact-moved)
    # Avoid subtraction of identical floating arrays on the two literal open collars.
    inside = s >= L-near
    merged[:,inside] = exact[:,inside]
    merged[:,s/L<=min(.075,recipe['carry_fraction'][0])] = world[:,s/L<=min(.075,recipe['carry_fraction'][0])]
    return merged, fraction[0]
