# R1575. An outer hard-rim orbit enlarges the certified macroscopic diameter budget

**Status: proved within the stated scope.**

Take R1524's actual quarter-screw material film with the oblique R1530 cut, initially at $h_0=3/16$. Keep the four fixed material labels generated from $q_*=39\pi/128$ on the upper edge $s=\ell(q_*)+.08=.08$. For the registered material displacement, allowing every translation and every orthogonal map of space, these four labels alone give the following strict lower bounds.

| Final $h$ | Material displacement | Sufficient upper bound on the actual initial whole diameter for $\delta_{\rm mat}>.2$ |
|---|---:|---:|
| $7/8$ | $>.3943089192703077$ | $D_0\le1.97154459635153$ |
| $57/64$ | $>.4009943884383227$ | $D_0\le2.00497194219161$ |

The last column uses the unrounded lower bounds multiplied by five. It applies to every completion that retains these hard labels in their prescribed positions. Establishing a completion with a particular $D_0$, a global common metric, image change and the required reach are separate obligations.

## Four actual labels and arbitrary registrations

In original material coordinates put
$$
 q_j=q_*+j\pi/2,\qquad s_j=(-1)^j(.08+\ell(q_*)),\qquad j=0,1,2,3 .
$$
The cut shift is anti-quarter-periodic. The improper quarter maps the upper label to the corresponding lower label, and its square is the ambient half-turn. In the true orthonormal axis frames at the two times, with the fixed point of the quarter as origin, write the first points as $(a_x,a_y,z_0)$ and $(b_x,b_y,z_1)$. The four-point centroids are zero because the horizontal part rotates by a quarter and the vertical part alternates sign. A horizontal reflection in a separate ambient frame, if needed, chooses the same sense for the quarter rotations. This preserves the full $E(3)$ registration problem.

Squared RMS over these four labelled pairs is bounded by their largest squared registered displacement. For any orthogonal $U$, centering minimizes the mean squared residual over translations. If $C=\frac14\sum_j Y_j X_j^{\mathsf T}$, then $\max_{U\in O(3)}\operatorname{tr}(U^{\mathsf T}C)$ is the sum of the singular values of $C$, by singular value decomposition. The vertical-horizontal mixed averages vanish since $\sum_j(-1)^j i^j=0$. The horizontal block has two singular values $|\bar a b|/2$ each, viewing the horizontal vectors as complex numbers, and the vertical block is $z_0z_1$. Thus the optimal squared RMS is
$$
 |X_0|^2+|Y_0|^2-2\bigl(|\bar a b|+|z_0z_1|\bigr)
 =(|a|-|b|)^2+(|z_0|-|z_1|)^2 .
$$
Choosing the horizontal rotation to align $a,b$ and the vertical sign to align $z_0,z_1$ attains the same residual at every label. In particular the RMS lower bound is also the exact minimum of the maximum displacement of these four points. The argument includes orientation-reversing registrations. It requires no constraint on which parts of the cap may move.

More generally, for nonnegative orbit weights summing to one, take the weighted sum of each squared norm, replace $|\bar a b|$ by $|\sum_i w_i\bar a_i b_i|$ and $|z_0z_1|$ by $|\sum_i w_i z_{0i}z_{1i}|$. This is the same block covariance calculation. The original search represented its proposed weights by integers summing to $2^{24}$. Both published certificates use unit weight on the single orbit above.

## Directed evaluation

The original native job used 128-bit Arb, the R1524 directed Frenet integrator on 131072 steps per quarter, and the R1534 true fixed-center and quarter-axis enclosures. The three time numerators over 64 are $12,56,57$. Starting from the original dyadic root words, the finite-difference Newton step proposes a closer denominator-$2^{40}$ center $c$. The proof uses the local R1524 certified derivative bound and radius $25|f_h(c)|_{\rm upper}$, not a finite-difference derivative bound. The verified radii are below $7.901\,10^{-8}$ at all three times. The directed trajectory enclosures include those root intervals. All axis normalizations check a strictly positive finite norm. The horizontal basis starts from the projected first coordinate axis and its perpendicular cross product.

There are 1024 angular nodes per quarter. Index 624 is exactly $624(\pi/2)/1024=39\pi/128$. The transverse indices are integers $v=-8,-6,\ldots,8$ in hundredths at $s=\ell(q)+v/100$. The search excludes the center label at this angle and keeps $v=8$. Each energy lower bound sums the squares of directed componentwise lower absolute endpoints, taking zero when the interval contains zero. Each squared modulus upper bound instead uses nonnegative upper absolute endpoints before squaring. The final radicands were proved finite and positive. The lower endpoints reported by the original run exceed
$$
 .39430891927030770286449078248303,\qquad
 .40099438843832276917663166943323 ,
$$
respectively. No grid interpolation is used for the winning labels. The whole grid only chose a candidate for this finite directed proof.

## Source and scope

The original certificate is in `scripts/r1575/wider-ruling-and-outer-rim-orbit-source.json`, file `quarter_screw_fiftyseven_marks.py`, in literal source bundle `71d216c9bb8853d9f50489a4dc5d79da71d4799b` (9673 bytes). Its native run is `48515640990`, mark job `149044872098`, artifact `16388237982` (793 bytes, SHA-256 `3ee2ac61c1b80a85547b58aa1c67efe4a3069890fb64a0878ae78882562e036e`). The companion note lists the exact producer dependencies and the original physical budgets for contraction, diagonal paths and the two longer ruled collars. Those continuum-shaped numerical trials have separate evidentiary status. The two endpoint displacement bounds above do not use their free-cap approximations.
