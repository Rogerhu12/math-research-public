# An exact two-chord test on mirror curves at one fixed induced metric

**Proved.** Take a continuous family in $C^2$ of embeddings of one fixed surface inducing one and the same metric, with reach at least $R>0$. Suppose a fixed material reflection is realized throughout by a plane reflection and let $s$ be common arclength on a regular mirror arc. Choose its direction and a continuous orientation of its image plane. Write $k_t(s)$ for signed planar curvature in these conventions and $K(s)$ for intrinsic Gaussian curvature. One reference embedding at time $t_*$ supplies $k_*$ and $K$.

Consider any three ordered labels on the arc cutting out two successive intervals $I_1,I_2$ of lengths $0<h_i\le\pi R$. Write their successive directed chords as complex numbers $p_t,q_t$ in oriented orthonormal coordinates in the image plane. We will enclose their turn $\arg(q_t/p_t)$ using just the reference and $R$. The test accounts for the common endpoint of the two chords and can use intervals of unequal lengths.

## Signed curvature bounds

At a mirror point the tangent along the arc and the transverse tangent are principal directions, by reflection symmetry. The normal belongs to the mirror plane and the arc is a geodesic. Thus $K$ is the product of the signed tangential and transverse principal curvatures, with the same normal convention. This intrinsic product is available even when the same metric is only $C^1$ in coordinates. Indeed smooth local approximations of each embedding converging in $C^2$ give $C^1$ convergence of the first forms and uniform convergence of the curvature products. In the intrinsic curvature formula, the connection coefficients converge uniformly, their derivatives in distributions, and the factors of the metric multiplying the derivatives converge in $C^1$. Thus the common intrinsic curvature density in distributions recovers the continuous product.

The empty-ball inequalities of the reach bound imply both absolute curvatures are at most $1/R$. At each fixed $s$ with $K(s)\ne0$ the sign of $k_t(s)$ cannot change with time. Therefore
$$
 \begin{array}{c|cc}
       & l(s)& u(s)\\\hline
  K\ne0,\ k_*>0 & R|K| & 1/R\\
  K\ne0,\ k_*<0 & -1/R & -R|K|\\
  K=0           & -1/R & 1/R
 \end{array}
 \qquad l\le k_t\le u .                                                   \tag{1}
$$
The last row matters on zero sets of positive measure. An isolated zero contributes nothing to an integral. If additional signed information is known, the bounds there can be narrowed.

## Monotonicity up to a half-circle

For any measurable $w$ with $|w|\le1/R$, define
$$
 A_w(s)=\int_{s_0}^s w(v)\,dv,\qquad
 P_w=\int_{I_1}e^{i A_w(s)}\,ds,\quad
 Q_w=\int_{I_2}e^{i A_w(s)}\,ds,
 \qquad T(w)=\arg Q_w-\arg P_w ,
$$
where $s_0$ is the common label. Use the argument lifts from $w=0$ by radial interpolation. On an interval $I$ of length $h\le\pi R$ the chord $Z=\int_I e^{iA_w(s)}\,ds$ satisfies, in local arclength $0\le s\le h$,
$$
 \Re\big(e^{iA_w(s)}\overline Z\big)
       \ \ge\ \int_0^h \cos((s-y)/R)\,dy
       =R\left(\sin(s/R)+\sin((h-s)/R)\right).
$$
Indeed the absolute angle difference is at most $|s-y|/R\le\pi$. The lower bound is positive in the interior. Integrating gives $|Z|\ge 2R\sin(h/(2R))$. The direction at the shared endpoint is $1$, so the lifts belong to $[-\pi/2,\pi/2]$.

If $w_1\le w_2$, interpolate them linearly. The derivative of $\arg Z$ is the integral of the angle derivative against $\Re(e^{iA_w(s)}\overline Z)/|Z|^2$. On the right interval the angle derivative is nonnegative and on the left it is nonpositive. Thus $T$ is increasing. In particular the possible turn is in the closed circular image of
$$
                         [T(l),T(u)].                                   \tag{2}
$$
Both endpoints are attained by the model curves under just the measurable planar curvature bounds, without imposing any condition on the rest of the surface. For the surface this is a necessary test.

## Displacement from an observed triple

Suppose the three labels are compared in the same oriented plane with three specified positions of successive nonzero chords $p,q$. An arbitrary common translation and rotation may be used before the comparison. Let $a$ bound the three Euclidean position errors, and set
$$
 r_-=\frac{2R\sin(h_2/(2R))}{h_1},\qquad
 r_+=\frac{h_2}{2R\sin(h_1/(2R))}.
$$
Then
$$
           a\ \ge\
 \min_{\substack{r_-\le r\le r_+\\T(l)\le\tau\le T(u)}}
 \frac{|q-r e^{i\tau}p|}{1+r+|1+r e^{i\tau}|}.                        \tag{3}
$$
Indeed the new ratio of chord lengths is in this range and the new second chord equals $r e^{i\tau}$ times the new first chord. Write the three errors as $d_1,d_2,d_3$. The change in the numerator's complex residual is $d_3-(1+r e^{i\tau})d_2+r e^{i\tau}d_1$. Its modulus is bounded by $a$ times the denominator. In fact the independent three error disks map onto the complete disk of that radius. Consequently the right side is the exact minimum displacement for the relaxed complex ratio constraint when it is below $\min(|p|,|q|)/2$. In this case the chords cannot collapse.

A simpler bound uses the circular distance $d\in[0,\pi]$ of the observed turn to (2),
$$
                       a\ge \tfrac12\min(|p|,|q|)\sin(d/2).
$$
Indeed at smaller displacements each chord direction changes by at most the arcsine of twice the displacement divided by its length. In an unoriented comparison both choices of the observed plane orientation must be included.

For two equal short lengths $h$ an alternative estimate needs only two antiderivatives of the curvature bounds. For any angle on such an interval with derivative bounded by $1/R$, write $\bar A$ for its mean. Then
$$
   |\arg Z-\bar A|\le
      \arctan\!\left(\frac{(h/R)^3}{144(1-(h/R)^2/24)}\right)
$$
with consistent argument lifts. The angle variance is at most $h^2/(12R^2)$ by integrating the squared pair differences and $|A-\bar A|\le h/(2R)$ by averaging absolute pair differences. After rotation by $-\bar A$, the real part of $Z/h$ is at least $1-h^2/(24R^2)$, and the imaginary part in absolute value at most $(h/R)^3/144$ by subtracting the mean-zero linear term from the sine. The difference of the two means equals
$$
                 \frac1h\int_{s_0-h}^{s_0+h}
                           (h-|s-s_0|)\, w(s)\,ds .
$$
Thus one may enlarge the resulting mean-turn interval by twice this arctangent before using the displacement test.

The signs in (1) exploit a continuous path of exact isometries through the specified reference. A finite uniform error on the first forms alone does not give (1) with the reference curvature. The argument does not assume or establish convergence in $C^2$ from a reach bound and spectral convergence alone.
