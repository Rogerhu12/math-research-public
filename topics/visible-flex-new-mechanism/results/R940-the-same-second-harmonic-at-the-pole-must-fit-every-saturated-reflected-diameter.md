# One second harmonic at the pole must agree with every saturated reflected diameter

**Proved.** Use the [shifted-pair index calculation](R940-every-nonvanishing-shifted-curvature-pair-on-a-radial-positive-cap-winds-at-most-minus-two.md) for a smooth positive radial disk, with a possibly parabolic rim. Normalize the positive boundary arclength angle to $\theta=2\pi s/P$. For every material diameter of angle $\psi$, define the complex curve
$$
 B_\psi(\theta)=b(\theta)-\overline{b(2\psi-\theta)},\qquad b=k+i m ,
$$
using the same orientation of $T,V$ as there. The conjugation is essential. The diameter reflection is an isometry taking $T$ to $-T$ and the inward meridian $V$ to $V$, so this is exactly the first row of the second-form difference. Its interior comparison still has equal determinant, and the Codazzi calculation and the frame turn do not require the isometry to preserve orientation. For a nowhere-zero boundary curve we therefore have
$$
 {\rm wind}(B_\psi)=-2-\sum_j n_j .
$$
When it equals $-2$, call the diameter saturated. Then:

1. The mixed curvature has the **same strict sign** at both ends of this diameter and all along its interior in the polar frame, including its limit at the pole.
2. There must be two real numbers $A,B$, the same for **every** saturated diameter, with
$$
 m(\psi)\,[A\cos(2\psi)+B\sin(2\psi)]>0 .
$$
In particular no three signed doubled directions can positively surround the origin, nor can a pair require opposite signs in the same signed direction.

Indeed the equality $-2$ gives no interior coincidences, including at the center. Along the fixed diameter the difference has zero diagonal and mixed entry $2m$, so $m$ cannot vanish. At the center the limiting polar frames from opposite sides differ by a simultaneous sign change, which preserves the mixed entry. The differential of the standard circle action on a regular polar disk rotates that frame by $\psi$ (use geodesic polar coordinates at the center). The mixed component of a single real symmetric two by two matrix in a rotating orthonormal frame is exactly the indicated second harmonic. Its trace contributes nothing. Continuity on the diameter proves both assertions. The finite consistency test is separation of the signed vectors $\operatorname{sign}(m(\psi))(\cos2\psi,\sin2\psi)$ by an open half-plane through zero. With a continuum of angles the inequalities are pointwise strict, with no common margin assumed.

If instead a diameter has vanishing boundary difference at some angle, this argument imposes no winding test there. For exact mirror axes this exception can occur identically. A curve computed from sampled boundary data alone does not certify either the required nonvanishing or the sign for an unknown limiting cap.
