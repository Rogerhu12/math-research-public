# A monotone vertical change of a complete cap

Let $F=(X,Y,z)$ be a regular oriented material surface with metric $G$, outward unit normal $N$, and second form $B=N\cdot d^2 F$. At each movie time choose an even positive $C^1$ scalar $v(z)$ and replace height by $\psi(z)=\int_0^z\sqrt{v(w)}\,dw$. Put $v=1$ near the entire central waist and at all heights of the initial time. The initial world and its metric, the waist traces, horizontal axis marks and reflection across the equatorial plane are preserved. Continuity in time in the $C^1$ norm of $v$ gives continuity of the new positions in the spatial $C^2$ norm.

Write $P=dz\otimes dz$, $a=N_z^2$, $d=\sqrt{(1-a)v+a}$, and $s(v)=\sqrt v\,d$. The changed metric, normal and second form are
$$
G_v=G+(v-1)P,\qquad N_v=(\sqrt v N_x,\sqrt v N_y,N_z)/d,\qquad
s(v) B_v=vB+\tfrac12v_z N_zP.
$$
These follow by differentiating the actual height twice. Thus the full two-sided metric window about any fixed positive $g$ is affine in $v$. The two finite focal pencils at radius $r$ are equivalent to $s(v)G_v\pm r(vB+v_zN_zP/2)\succeq0$.

On any fixed positive interval $[v_-,v_+]$, $s$ is increasing and $s''=-a^2/(4s^3)$. Its secant $l$ is positive and has nonnegative slope. At any reference value $w$ in the interval,
$$
s(v)G_v-\{l(v)G_w+l(w)(v-w)P\}=(s(v)-l(v))G_v+l'(v-w)^2P\succeq0 .
$$
Replacing $s(v)G_v$ by the braces in both pencils gives an affine sufficient condition for the actual finite curvature bound. For coefficient-linear $v$, the metric constraints are exact and the two sufficient curvature constraints are affine $2\times2$ positive-semidefinite inequalities. When $v_-=v_+$, evaluate the exact coefficient there. Finite sites and times impose finite constraints. A continuous reach assertion requires a whole-domain argument with the actual integrated positions, or an applicable whole-sphere support and curvature certificate.

## Actual complete cap

The [physical implementation](../scripts/r940_correct_the_complete_repaired_cap_with_positive_vertical_stretches_in_exact_gram_and_convex_finite_focal_pencils.py) restores the repaired world through $.1635$. It uses positive squared stretches from a clamped cubic height basis and time interpolation with the initial coefficients fixed to zero. It prices both full Gram eigenvalues, both finite curvature pencils, the integrated positions, the pole coframe, support and the two rolling-ball signs. At a material point with $dz\ne0$, the Gram value on $\ker dz$ is unchanged by all these stretches and gives an independent numerical floor for this shape class.
