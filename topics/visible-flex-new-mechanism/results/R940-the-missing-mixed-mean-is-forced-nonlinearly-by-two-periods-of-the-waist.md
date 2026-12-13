# The missing mixed mean is forced nonlinearly by two periods of the waist

**Proved.** In the real nonlinear strip and polar construction of the [closed sphere](./R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md), allow changes of the metric on compact positive bands and on the polar disk, retaining the fixed metric near the joining latitude and waist. Drop reflection in the angular variable but keep angular period $\pi$ in all tensors. Suppose the strip has exact Gauss and Codazzi, a planar geodesic waist with zero mixed second form, and the disk is a genuine regular isometric immersion. Suppose the angular entry of the second form agrees on the entire joining circle and the mixed entries agree except for a constant. Then they agree exactly for all sufficiently small changes about this example. This supplies the full **nonlinear** counterpart of the [omitted linear mean](./R940-one-odd-stress-test-for-the-closed-Airy-sphere-including-the-full-polar-disk.md). No initial condition prescribing the total waist turn is needed.

We require closeness of strip and disk data including their boundary traces to the small-amplitude example. Use fixed material coordinates on the strip, with angle $\theta$ of period $2\pi$ and meridian parameter $t$. The metric at the waist has unit angular speed, with orthogonal coordinates. At the joining latitude its meridian speed $a>0$ and angular speed $b>0$ are constant, with orthogonal coordinates as well. The tangent connection agrees on both sides. The conditions apply with the computational change of variables in the original proof, since it is the identity at the join and preserves the waist and its orthogonality.

## A uniform bound from the waist

Integrate the strip frame and position on a cover in angle. The circuit $\theta\mapsto\theta+2\pi$ gives one orientation-preserving rigid motion $P\mapsto QP+v$, independent of the starting point. Indeed the deck translate solves the same frame and position equations, so equality after alignment at one point persists. Use an origin at the initial point of the joining circle and fix a common oriented frame there. The starting waist point has bounded norm by the length of the meridian.

The unit meridian vector at the waist is constant by the two zero curvature conditions there. Thus the waist develops in a fixed affine plane. The period $\pi$ takes its frame by a rotation about this meridian direction with angle the half-circuit signed turn, near $\pm\pi$. The displacement of the starting waist point has length at most $\pi$ and is in the waist plane. The half-circuit rigid motion therefore has a fixed point $c$ in this plane of bounded norm. In fact on its vector plane the inverse of identity minus that rotation has norm $1/(2|\sin(\mathrm{turn}/2)|)$. The full circuit is the square of this rigid motion and fixes the same point. Consequently
$$
                              |v|\le C\|Q-I\|.                           \tag{1}
$$

## The independent translation from the joining circle

Let $X(\theta)$ be the closed disk boundary starting at the origin. Develop a frame and curve on the strip side with the same initial data and mixed entry changed from that of the disk by $d$. Denote the final rotation and translation by $Q(d),v(d)$. These are given by a frame ODE along that circle alone. The angular tangent and normal curvature coefficients are unchanged, so the skew generator differs by rotation about the instantaneous unit angular tangent at rate $\pm d/a$. For the spatial infinitesimal rotation $w$ at $d=0$ this gives
$$
             w_\theta=\pm X_\theta/(ab),\qquad w(0)=0 .
$$
For instance differentiate the frame matrix times the inverse of the unperturbed frame and cancel the common right-hand generator. Differentiating the development of the curve now gives
$$
 Q(0)=I,\quad v(0)=0,\quad Q'(0)=0,\qquad
             v'(0)=\pm\frac1{ab}\oint X\times dX .
$$
The vector area integral has norm bounded below uniformly by proximity to a positively sized round circle in the limiting rotational example. The frame equation has bounded coefficients affine in $d$ on a fixed interval, so two differentiations and the integral equation bound the Taylor remainders uniformly by $C d^2$. Thus for sufficiently small $|d|$
$$
               \|Q(d)-I\|\le C d^2,\qquad |v(d)|\ge c_0|d|
$$
with $c_0>0$ fixed. At the actual mismatch these are the same full-circuit motion as in (1). The two bounds force $d=0$.

The last meridian entry now matches by Gauss since the angular entry is positive. Periodic integration from the disk across the strip and reflection in the actual waist plane give the usual closed $C^2$ immersion. Close enough to the fixed example the strict smaller normal-layer bounds persist. The argument does not apply to a strip with an unresolved Codazzi forcing or to polar outputs with a nonzero artificial interior defect. It removes precisely the mixed-mean equation once those defects vanish.
