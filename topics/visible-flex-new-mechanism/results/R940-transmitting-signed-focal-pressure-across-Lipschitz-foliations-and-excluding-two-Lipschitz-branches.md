# Transmitting signed focal pressure across Lipschitz foliations and excluding two Lipschitz branches

**Proved.** In the setting of the [transverse test](./R940-any-continuous-local-rigid-symmetry-on-the-charged-sphere-forces-a-round-piece.md) the first coordinate $t$ need only be a Lipschitz first integral of a nonvanishing Lipschitz line field, with bi-Lipschitz flow coordinates. As a consequence, on the same peak sphere there is no open set where the shape operator $S=dX^{-1}dN$ a.e. takes its values in **two locally Lipschitz candidate fields** and at most one eigenvalue has absolute value $k=1/R$, with a uniform gap in the other. No regularity is imposed on the switching set or the intrinsic curvature. The candidate fields need not have the same determinant. Compare the [fixed-curvature two-sheet Codazzi argument](./R940-a-thick-negative-curvature-helicoidal-patch-has-no-continuous-active-principal-line.md).

## Projected traces in a smooth chart

On a small smooth $(x,y)$ chart off the mirrors and the finite net choose a constant unit vector $e$ with $N\cdot e>1/2$. Use velocities $e f$ with their reflected copies. The [balance](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md) reads
$$
          \int f_{ij}\,dT^{ij}=B[f],\qquad
     T^{ij}=\pi_\#\big((N\cdot e)\epsilon v^iv^j\,\rho\big) ,
$$
where $\pi$ retains just the base point and $v$ is the tagged material unit direction. The right side consists of terms of orders zero and one, with $|B[f]|\le C\|f\|_{C^1}$ on fixed compact supports. Moreover, the derivative terms other than the focal first derivatives pass under uniformly bounded first derivatives converging area-a.e., together with uniform value convergence. Indeed the net terms are order zero there, the diameter variation uses values, and the lacunary estimate uses $W^{1,1}$. The focal first derivatives integrate against measures dominated by the spatial projection of $\rho$.

For every smooth cutoff $\chi$, the projection of $\chi T^{yy}$ to $y$ has a bounded variation density. Use $\chi(x,y)g(y)$ and the [primitive argument](./R940-no-lipschitz-active-principal-line-even-with-measurable-sign-switching.md). In particular the projection of $|T^{yy}|$ to $y$ is absolutely continuous locally. For a null set on the $y$ axis the restriction of $T^{yy}$ to its inverse image integrates to zero against every smooth cutoff, so that restriction vanishes. This argument includes all bounded Borel cutoffs in the absolute continuity conclusion.

## An ordered family of graphs

Shrink to the flow box of the asserted Lipschitz line. Write its leaves as $x=l_t(y)$ with initial abscissa $t$ on $y=0$. These functions are uniformly $C^{1,1}$ in $y$ by the Lipschitz ODE, and depend continuously on $t$ in $C^1$. The maps $t\mapsto l_t(y)$ are uniformly increasing bi-Lipschitz. Assume that a.e. the active eigenvalue is $k z(t)$ for a measurable sign and the other has a fixed gap. Assume also that the active direction is uniformly transverse to the leaves.

As in the [submersion proof](./R940-any-continuous-local-rigid-symmetry-on-the-charged-sphere-forces-a-round-piece.md), calibration gives a unique tag sign above almost every charged base point, namely the negative limiting disk majority of $z$ along a common sequence of radii. Above Lebesgue values of $z$ it is $-z(t)$. On almost every tag
$$
                       |v^x-l_t'(y)v^y|\ge c>0 .
$$
Indeed the line tangent is continuous across the box and the extension of a near-tangent vector stays uniformly separated from both allowed active unit vectors throughout a small disk. The gap then contradicts [mean directional calibration](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md). These arguments use only the bi-Lipschitz bounds for the level proportions, without differentiating the first integral twice.

There is no focal mass on any one leaf. For fixed $t$ put $r_t=x-l_t(y)$, $b_t=(1,-l_t')$. Using $\chi g(r_t)$ gives a bounded variation density for the projection under $r_t$ of $\chi b_{t,i}b_{t,j} T^{ij}$. For the estimate smooth the graph function in $y$ first, using the uniform second derivative bound and $C^1$ convergence, as in the submersion proof. The restricted signed measure on $r_t=0$ therefore vanishes by varying $\chi$. Uniqueness of the sign at the base and strict transversality give the claimed zero mass.

## Moving the hinge instead of differentiating the foliation coordinate

Let $\varphi_h$ be a standard nonnegative even unit-mass mollifier on the line and $P_h=\varphi_h*(r\mapsto r_+)$. For smooth $\chi\ge0$ supported well inside the box set
$$
           I_h(t)=\int \chi\,\varphi_h(r_t)b_{t,i}b_{t,j}\,dT^{ij}.
$$
Applying the balance to $\chi P_h(r_t)$ gives
$$
 I_h(t)=B[\chi P_h(r_t)]-
 \int \big(\chi_{ij}P_h(r_t)+2\chi_i P_h'(r_t)b_{t,j}\big)\,dT^{ij}
       +\int\chi P_h'(r_t)l_t''(y)\,dT^{yy}.                        \tag{1}
$$
For justification smooth $l_t$ in $y$. At fixed $h$ all quantities except $l_t''$ converge uniformly. Its convolutions converge weak-star in $L^\infty$, sufficient for the final term by the absolute continuity just proved. Formula (1) has a uniform bound in $t,h$.

As $h\downarrow0$ its right side tends to the expression with $r_+$ and $1_{r>0}$. The moving corner is null for area and the focal measures. Denote the limit by $I(t)$. This is **continuous** in $t$. For the first two terms use uniform convergence of values and bounded convergence of the first derivatives away from the limiting leaf, with the stated structure of $B$. For the last term first replace the changing indicator by the limiting one, at error tending to zero by bounded convergence under $|T^{yy}|$. Now the projected weight is a fixed $L^1(dy)$ density. Pair it with $l_t''$, which varies weak-star continuously since $l_t$ varies in $C^1$ with uniformly bounded second derivatives. This step avoids imposing second derivatives of the flow coordinate in the transverse direction.

Some such continuous $I$ is nonzero. To see this and retain the signs, write $t_0(p)$ for the leaf label, and integrate $I_h$ against an arbitrary continuous test of $t$. The kernel restricts $|t-t_0(p)|\le C h$. Replace the test and $b_t$ by their values at $t_0(p)$ with $o(1)$ error, since
$$
                c\le w_h(p)=\int\varphi_h(x-l_t(y))\,dt\le C
$$
on a compact inner box by bi-Lipschitz monotonicity. Pass along one subsequence to a weak-star limit $w$ against the spatial focal measure there, independent of $\chi$. Thus
$$
 I(t)\,dt=(t_0)_\#\big[\chi w (N\cdot e)\epsilon
                         (v^x-l'_{t_0}(y)v^y)^2\,\rho\big].
$$
The signed spatial measure before cutoff is nonzero by full support, $w\ge c$, transversality and sign uniqueness at the base. Choose $\chi$ with nonzero signed integral. A subinterval with a single strict sign of $I$ now forces $z$ constant a.e. there, using the sign rule at Lebesgue values. The [single-sign exclusion](./R940-the-saturated-equilibrium-has-no-patch-with-one-fixed-active-sign-and-a-uniform-gap-in-the-other-curvature.md) gives the contradiction.

## Two Lipschitz candidate fields

Work with their symmetric covariant second forms. The actual form is one of the two a.e. If only one choice occurs on some open subpatch up to null sets, continuity there gives a fixed active sign on a smaller patch, already impossible. Thus both choices occur in positive area on every subpatch. By continuity each has one extreme eigenvalue of fixed sign and a uniform other gap. The signs must be opposite. Label them accordingly and write
$$
                     \mathrm{II}=B_-+uD,\qquad D=B_+-B_-,\quad u\in\{0,1\}.
$$
The trace difference is bounded below by twice the gap. In local coordinates weak Codazzi gives
$$
               D_{2j}\partial_1 u-D_{1j}\partial_2 u\in L^\infty,\qquad j=1,2 .
$$
Products of bounded-function derivatives with Lipschitz functions here act by integration by parts. The equations follow by taking the weak commutator of the two derivatives of $N$ in the Lipschitz tangent frame and using the metric connection. If $D$ were invertible anywhere, $u$ would be locally Lipschitz and constant on a smaller connected disk. Hence $D$ has rank one everywhere. Its kernel is a Lipschitz line, and either nonzero column in the displayed equations gives a bounded weak derivative of $u$ along that line. By the [flow restriction argument](./R940-no-lipschitz-active-principal-line-even-with-measurable-sign-switching.md) a binary function with this property is constant on almost every integral curve. So $u$ is a.e. a function of the Lipschitz transverse label.

Neither active eigenvector belongs to the kernel: the two operators agree on the kernel but the other operator cannot have that signed extreme eigenvalue. Continuity of the two simple eigenlines gives uniform transversality on a smaller box. This is precisely the impossible situation of (1). The proof uses no partition regularity for the two choices.
