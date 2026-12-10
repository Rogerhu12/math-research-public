# The pole already uses two sheets, and each compulsory mirror extremum requires another pair

Assume the [supported positive mirror disk](R940-the-vertical-rotation-and-translation-loop-on-a-true-mouth-can-have-no-negative-winding-and-must-cover-the-pole-twice.md), with positive definite outward shape in its interior, north polar normal, vertical pole, true radial metric and the two physical mirror correspondences. All regularity assumptions there and in the [rotation chart](R940-the-angular-rotation-field-on-a-positive-disk-obeys-a-component-hull-test-and-orders-the-two-mirror-crossings.md) apply. Suppose the actual full rim image under
$$
 F=(\omega_3,t_3)
$$
avoids $(1,0)$. Its winding $w$ about that point has the following stronger lower bound.

Let $N_x,N_y$ **in this counting statement only** denote the numbers of distinct interior points on the two positive material mirror radii, excluding the pole, where $\omega_3=1$. Then
$$
 w\ \ge\ 2+2N_x+2N_y .
$$
Each off-mirror inverse orbit costs at least four more. In particular, for $w=2$ the [mirror functions](R940-the-unit-height-section-of-the-rotation-hull-controls-both-horizontal-spans-and-the-entire-mirror-defect.md)
$$
 f_i(v)=C'(s)\sec\beta+\tan\beta,\qquad v=\tan\beta
$$
are strictly monotone in the interior all the way to their zero polar limit. Their initial signs equal the signs of $\omega_3(i)-1$, hence those of $a_i-C_0$. The actual positive height $H-Z_i$ must satisfy
$$
 |a_i-C_0|< |q\sec\beta_{0i}+\tan\beta_{0i}|(H-Z_i).
$$
Here $q=C'(0)$ with distance towards the pole from the rim. More generally, violation of this strict bound with a ceiling $H_+\ge H$ forces an extra pair for each such mirror, even when the unit-height joint hull has ample room.

## Local discreteness includes the pole

Away from the pole the positive horizontal support
$P=X_1N_1+X_2N_2>0$ is locally bounded below. In the interior $d\omega=D\,dX$ in the tangent plane, $dt=X\times d\omega$, $|D|^2\le c(-\det D)$ locally by positive curvature and the trace-free conjugation. Thus $F$ is locally $W^{1,2}$ and $|dF|^2\le C J_F$ by $J_F=-P\det D$.

At the pole use the actual north Gauss chart $(p,1)$ before unit normalization. Write $B=(p,1)\cdot X$, $Q=D^2 B$, $h=(p,1)\cdot\omega$, $A=D^2h$. The two columns for the gradients are
$$
 -Ap,\quad A\,J\nabla B,\qquad J(x,y)=(-y,x).
$$
Indeed $\nabla B=X_{\rm hor}$. This vector vanishes at the pole, hence $\nabla B=Q(0)p+o(|p|)$. The determinant of the input columns $(-p,J\nabla B)$ is $-p\cdot\nabla B\le -c|p|^2$, whereas their squared norms are bounded by $C|p|^2$. The [six-field chart argument](R940-the-six-simultaneous-angular-and-translational-coordinates-of-an-infinitesimal-bending-share-one-boundary-convex-combination.md) gives $|A|^2\le C(-\det A)$, proving the same bounded distortion through the pole itself.

Use the classical open and discrete mapping theorem for nonconstant quasiregular maps; see e.g. W. Bergweiler and D. A. Nicks, [Foundations for an iteration theory of entire quasiregular maps](https://arxiv.org/abs/1210.3972), 2012 preprint, p. 7. Local constants suffice on smaller disks. A constant chart would force constancy on the connected interior by overlapping charts; this contradicts the boundary avoiding the pole value.

Thus the fiber is finite by compactness, and each isolated inverse point has positive index (equivalently apply the positive degree integral to a small isolating disk). A half-turn fixes $F$, so a small material circle around the pole traces twice and its index is even. Both mirrors fix the target point, and reflections act by ordinary material reflections. The local contributions therefore give the asserted count by degree additivity. Each positive mirror point with $\omega_3=1$ is an inverse point since $t_3=0$ on the mirror.

On each radius $f'_i=1-\omega_3$, $f_i(\infty)=0$ and $a_i-C_0=\int_{Z_i}^{H}f_i\,dZ$. If no interior unit crossing occurs then the derivative is everywhere nonzero and of the same sign as at the mouth. Strict monotonicity and the displayed strict bound follow. Contraposition completes the proof.

## Consequence for the actual numerical objective

For [the newly rolling-priced physical mouth](../notes/2026-12-10-true-rolling-center-debit-versus-a-fixed-coefficient-on-the-two-band-solve.md), run 48601404057, the 4096 polygon has full winding 2 and the long intercept requires .3573820. Its $f_{0x}=.09825337$, $Z_x\ge .20728$, $H_+=1.475$ would permit less than .12457 on the monotone branch. Thus even passing a global support area test with those values would not suffice: change the entrance ratios, obtain at least four sheets, or change the interior sign arrangement. This application to a polygon is a finite diagnostic, not an enclosure of the developed continuous trace.
