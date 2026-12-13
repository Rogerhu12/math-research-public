# Seven marks give more than .304 of the initial diameter without the lower diagonal or any of the four upper corner labels

**Proved by exact integer inequalities.** Use the [travelling box](./R940-a-travelling-twist-on-a-fixed-box-preserves-every-parallel-volume-and-keeps-the-twelve-end-marks.md). Retain only the **four side marks** of row I. Add **two central lower edge marks** and **one central upper edge mark** as specified below. Their paired displacement after every rigid alignment is greater than $3.03199$, and after every orientation-reversing alignment greater than $3.06999$. Even with errors up to $.002$ on the marks and in Hausdorff distance at both ends, these comparisons give
$$
             D_0<9.94941,\qquad \delta_{\rm mat}>.304 D_0,\qquad
                             \delta_{\rm E}>.0023 .
$$
The final and initial bodies in the linked construction, including its [smooth version](./R940-an-axial-strip-and-two-rigid-caps-on-one-C2-travelling-twist-with-fixed-volume-area-form-and-total-mean-curvature.md), can use these seven individual mark neighborhoods. The gain for a new construction is the freedom to change the rest of the end correspondence. In particular neither end of the [short lower diagonal](./R940-the-lower-diagonal-is-too-short-on-the-initial-box-even-for-a-travelling-twist.md) is prescribed. All four of the old upper row II marks are free too. Keeping the entire original end patches rigid would bring those constraints back. The estimate does not assert that these seven marks alone permit a common metric.

## Actual feet

Use the constants $a=1.74$, $B=2.26$, $H=2.9$, $b=1.01$ and $T=.318(2H)/\pi$. In a transverse end frame let $(x,z)$ and $Y>0$ be given by the following table. The end sign is $j$, and $m_s=b/\sqrt{1+s^2}$.

| marks | $j$ | $x$ | $z$ | $Y$ |
| --- | --- | --- | --- | --- |
| side | $\pm1$ | $\pm(a+m_{.325})$ | $-b$ | $H+.325m_{.325}$ |
| lower | $\pm1$ | $0$ | $-B-m_{.01}$ | $H+.01m_{.01}$ |
| upper | $-1$ | $0$ | $-b+m_{.01}$ | $H+.01m_{.01}$ |

Use both side signs at each end. The last three feet have zero transverse pairing with the angular velocity at the corresponding core edge point. Thus their slope $.01$ gives a strict end cone at all poses, and a small open neighborhood of each remains an actual rigid part of the local end rounding. These are away from the axial entrance near $y=\pm(H-\epsilon)$ for sufficiently small $\epsilon$. When smoothing, take the corresponding marks on the nearby fixed local levels. Off-patch integral adjustments can use smaller supports away from this finite set.

In ordinary $(x,y,z)$ order, put the rotated transverse vector in the first and third coordinates, with second coordinate $jY$. The rotations for the two positions are $-jT$ and $j(T-.01)$. The seven pairs of integer triples at the top of the [verifier](../scripts/r940_seven_rigid_marks.js) approximate these positions in units of $10^{-9}$. The order on the positive end is side plus, side minus, lower. On the negative end it is side plus, side minus, upper, lower. The Euclidean error of each triple is below $10^{-7}$. For instance substituting $3.14159265358<\pi<3.14159265360$, bounding each positive square root by consecutive multiples of $10^{-10}$ by squaring, and using alternating series through sine power 13 and cosine power 14 with the next term bounds gives component errors below $10^{-8}$.

## A certificate for maximum displacement

For either prescribed determinant multiply the first position's first coordinate by that determinant. Denote the resulting integer position and the second one by $P_i,Q_i$. Identify vectors with pure imaginary quaternions. Every remaining rotation is conjugation by a unit quaternion $q$, since an axis and angle give scalar and vector components $\cos(\theta/2)$ and $\sin(\theta/2)$ times the axis. Right multiplication of every residual by $q$ preserves lengths and gives
$$
               M_i q + t q,\qquad M_i q=qP_i-Q_i q,
$$
with translation $t$. The matrices in the script use scalar first. The scalar part is minus the dot product of the vector component with $P_i-Q_i$. The vector part is the scalar times this difference plus the vector component crossed with $P_i+Q_i$.

For nonnegative integer weights $w_i$ of total $W>0$ define
$$
   A=W\sum_i w_i M_i^t M_i-
                       \Big(\sum_i w_i M_i\Big)^t\Big(\sum_i w_i M_i\Big).
$$
This is positive semidefinite. Subtracting the weighted mean shows that the largest residual norm squared for a unit $q$ is at least $q^t A q/W^2$, for every translation. Different weights can be used in different quaternion boxes.

By homogeneity and overall sign it suffices to put any one largest absolute coordinate equal to $1$ and let the other three range over $[-1,1]$. In a dyadic subbox rescale so the free half widths equal one. Write $q_0$ for its integer center. For target $d$ in integer position units the test at each of the eight integer vertices $v$ is
$$
 q_0^t A q_0>0,\qquad v^t A q_0>0,\qquad
 (v^t A q_0)^2 > |v|^2 W^2 d^2 (q_0^t A q_0).
$$
Thus $v^t A q_0> W d\sqrt{q_0^t A q_0}|v|$. By linearity and the triangle inequality this last strict inequality holds on the whole box. Cauchy–Schwarz for the positive semidefinite form gives $v^t A v>W^2d^2 |v|^2$ throughout. This proves the required strict bound after normalization.

Run `node r940_seven_rigid_marks.js` in the scripts directory. Floating-point iterations toward the farthest residual from the current mean only suggest weights and can cause extra subdivision. All successful boxes require the integer tests in `verify` with $W=1048576$. All vertex and center coordinates before the integer conversion are exact dyadic-grid integers with absolute values at most $2^{16}$. All matrix entries before conversion are small integers in binary64's exact range. A box that fails to pass by depth 16 causes an error. The run gave

| determinant | $d/10^9$ | boxes visited | accepted leaves | maximum depth |
| --- | ---: | ---: | ---: | ---: |
| $+1$ | 3.032 | 732 | 641 | 10 |
| $-1$ | 3.070 | 1452 | 1271 | 8 |

The coordinate rounding loses less than $2\cdot10^{-7}$ in either bound. With the allowed perturbations, the marked lower estimate loses another $.004$, the initial diameter rises by at most $.004$ from the wave bound $9.94541$, and the rigid Hausdorff lower bound loses at most $.004$ from the strict $.0063$ in that proof. This proves all three claims.