# An exact closed-sphere reduction with no planar waist

**Proved, conditional on a background and a finite kernel test.** The [large-background theorem](./R940-a-four-row-kernel-test-for-a-large-closed-background.md) extends to a half-turn symmetric sphere where the northern and southern portions are exchanged by
$$
                   \mathcal J(r,\theta)=(-r,\theta+\pi/2) .              \tag{1}
$$
Here $r$ is a signed meridian coordinate near the geodesic waist. The waist need not be planar or principal. The computational interface need not coincide with it. The assertion gives the same four analytic coefficients on the critical strip, with the same conclusion about a true common metric if they vanish. In particular no fifth, time-dependent closing condition on the waist curve arises.

Use the hypotheses of that theorem with the following replacements.

* In place of the waist-plane and reflection conditions take an actual embedded sphere with the form and metric invariant under (1). The metric is rotational, with even analytic profile across $r=0$. Require the two negative portions to have a common chart near their computational interface in which
$$
 u=\int_l^t\sqrt{-\tau}\,d\tau,\qquad
             B=\rho(-du^2+dz^2).
$$
  Continue from $u\ge0$ across $u=0$ by $(u,z)\mapsto(-u,z+\pi/2)$ and (1). Thus the actual assignment near the interface, written $Y=(r,\theta)$, obeys
$$
 r(-u,z+\pi/2)=-r(u,z),\qquad
 \theta(-u,z+\pi/2)=\theta(u,z)+\pi/2.                                   \tag{2}
$$
  It is a smooth diffeomorphism onto its image across this interface, and the full chart covers the belt without overlap of interiors of the two halves. There is no prescribed value of $r(0,z)$. Away from the interface keep $t$ and the simple turn at $t=0$ as before. Use (1) to extend the four controls and the static perturbations across the sphere. Choose the assignment normalization $\langle\theta(0,z)-z\rangle=0$ at $u=0$.
* Use the two arithmetic tests of the [interchanging strip](./R940-a-second-family-of-Airy-phases-for-a-waist-interchanging-the-two-sides.md). In the homogeneous test there and in the large-background theorem impose $p_-(l)=q_+(l)=0$, where $\pm$ refers to quarter-shift parity. Keep the optical and two polar rows. Replace the waist sine gauge by one fixed scalar gauge of the second form on a positive band where the assignment is held fixed and the direct loads vanish. For example, in material coordinates use
$$
                     \int \Psi:(B-B_*)=0
$$
  with smooth compactly supported contravariant tensor density $\Psi$ there, and use its differential $\int\Psi:L$ for the fourth row. The chosen gauge is part of the injectivity test. As before require trivial kernel of the bordered geometric system at the background.

One may choose this last test sensitive to the infinitesimal material rotation. In fact on a small positive annulus outside a sufficiently small polar disk the Lie derivative of $B_*$ by the material angular field is not identically zero. At the center its Cartesian value is the commutator of the unequal positive tensor with the infinitesimal planar rotation, which is nonzero. Use the stated annular bounds to keep this property nearby. Pair with a smooth local test, averaging over the half turn. The same construction works on the fixed strip collar by taking a sufficiently small ellipse and keeping an open subband free of loads. This observation by itself is not a proof of the full kernel test.

## Assignment and the mixed small divisors

Use the geometric differential and its two omissions from the large-background result. With $\chi=s/\rho$ and $d(t)=\sqrt{-t}$, the assignment variation $\zeta=\xi\partial_t+\omega\partial_z$ on the negative strip solves (8) of the [angle calculation](./R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md). At $u=0$ put $\nu=d\xi$. The required traces have $\nu$ anti-invariant and $\omega$ invariant under $z\mapsto z+\pi/2$. At $t=0$ require $\xi=0$. Define $U_\pm=\omega\pm d\xi$ and let $S$ denote the quarter shift. Then
$$
  (\partial_t\mp d\partial_z)U_\pm=-\chi q\pm d\chi p,\qquad
                   U_+(l)=a,\quad U_-(l)=S a .
$$
Equality of the final traces at $t=0$ determines $a_j$ at every nonzero even $j$ by the divisor
$$
           e^{ij\gamma}-e^{ij\pi/2}e^{-ij\gamma}
              =\begin{cases}
                   2i\sin(j\gamma)&j=0\bmod4,\\
                   2\cos(j\gamma)&j=2\bmod4 .
                \end{cases}
$$
Both are bounded below in modulus by $c/|j|$, using the quadratic bound for $|\sin(2j\gamma)|$. The mean condition is exactly $\int_l^0 d\langle\chi p\rangle\,dt=0$. The unused additive constant in $a$ adds the same constant to $\omega$ and none to $\xi$. Hence it fixes the linearized angular normalization, now with the full expression $\langle\theta_u\nu+\theta_z\omega\rangle=0$ and $\langle\theta_z\rangle=1$. The characteristic integration and the recovery formula for $\xi/t$ at the turn in (11)–(12) of the angle calculation prove the same bound with four derivatives to spare. This is an estimate without an amplitude restriction on $r(0,z)$.

## Preserving all interface derivatives

At every nonlinear iterate require the doubled assignment to have (2) through the orders used. This is a **linear** constraint on the changes of $r,\theta-z$. It does not require the central level to be fixed as a material curve. We prove that the corrections used by the iteration have compatible extensions, including all derivatives needed for smoothing. Enforcing only the values of $Y$ would not justify this step.

Near $u=0$ the variable $d$ is smooth and strictly positive. In the $(u,z)$ chart the geometric variation after taking out Lie and direct changes has entries
$$
          L_{uu}=L_{zz}=P=s p,\qquad L_{uz}=Q=s q/d .
$$
The scalar factors $s(l,z)$ and $\rho(l,z)$ have invariant traces by the current symmetry and the fixed value of $d(l)$. Thus $P,Q$ start with precisely the invariant and anti-invariant traces required for a tensor across (2).

The geometric differential with the omissions is equivariant in the $(u,z)$ chart. Here is a direct check of the term where this may be less apparent. Use $C_1,C_2$ with the signs of (4) of the angle calculation. Their components on a fixed second form in $t,z$ are $d C_1^{u},d^2 C_2^{u}$, where the superscript denotes the $u,z$ coordinates, since the Codazzi tensor is alternating in its two derivative slots. The omitted product in the second equation in the original unscaled Codazzi units is
$$
          s\{C_2(B)p+C_1(B)q\}/\rho .
$$
Dividing by $d^2$ gives $(C_2^u(B)P+C_1^u(B)Q)/\rho$. This is invariant under transverse reversal and quarter shift since $C_2^u$ has two transverse indices and $C_1^u$ has one. The first equation has no such product. The omitted Lie derivative is a tensor. No direct loads occur near the interface. The right side used in the Newton step is the actual residual with sign reversed, hence extends with exactly the same tensor symmetries since (2) holds on the current doubled chart.

In these coordinates the two principal equations for $P,Q$ solve for $\partial_u P,\partial_u Q$ in terms of angular derivatives, lower terms and prescribed sources. This follows either from the two curl equations for $L$ or (4) of the angle proof. Their traces therefore force the correct parity for each successive transverse derivative by differentiation, up to the available orders. This proves the equivariant extension of $L$. In the same chart the two assignment equations are
$$
             \omega_u-\nu_z=-Q/\rho,\qquad
             \nu_u-\omega_z=P/\rho .
$$
The traces already obtained thus give the full parity of their jets by the same induction. Consequently $\delta Y=dY\,\zeta$ has precisely the required extension. It is sufficient here to use right sides with the correct symmetry near zero. In the iteration only the actual residual is used, and the integral operator estimates for its solution require no restriction of the data away from this neighborhood.

Smoothing can be done in doubled coordinates near the interface. Split with a fixed cutoff equal to one there, even in $u$ and supported inside the chart. Smooth the extended changes by the kernel of the [closed construction](./R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md) in $(u,z)$, symmetrized under transverse reversal, and multiply by a second even cutoff equal to one on the first support. The remaining part is supported away from the interface, so use the original smoothing in $t,z$ there and cut it off to zero near the interface. The terminal latitude constraints are imposed as before at the turn. Subtract the angular mean at $u=0$ with a fixed even cutoff to preserve normalization. All cutoffs are fixed, the change of variable has bounded derivatives and inverse derivatives on the overlap, and the mean subtraction is bounded by the trace with no differentiation loss. Since the corresponding unsmoothed pieces sum to the original admissible variation, the same high and remainder estimates follow by addition. The fields introduced only on the positive part need no new extension.

Thus the true smoothed iterates maintain (2). For sufficiently small changes they still form a doubled diffeomorphism, by closeness to the fixed one and compactness. The gauge variation does not involve a Lie term since $Y$ is fixed there. All estimates and the analytic convergence in the large-background theorem apply with the new Fredholm and angle inverses. The boundary equalities and their linearized versions have been checked without requiring differentiability of an unknown curve of intersection with the physical waist.

## Closing the physical periods

Use the true disk and the same area-weighted mixed omission as in the large-background theorem. On the doubled strip the deck operation $(u,z)\mapsto(-u,z+\pi/2)$ develops as an orientation-reversing rigid motion $P\mapsto OP+b$. Indeed the two chart maps have the same first and second forms under pullback. Matching an initial tangent frame and the chosen normal therefore matches their developments everywhere on the simply connected cover. The determinant is negative by reversal on the tangent plane and preservation of the normal. Its fourth power is the full circuit.

At the actual background $O^4=1$ and $O^2$ is nonidentity, since a half turn of the material chart acts nontrivially on the embedded surface. More explicitly the rigid motion has fourth power identity and hence a fixed point by averaging; if its linear part squared to identity, its square would be identity. Thus its eigenvalues are $-1,i,-i$. For nearby real developments $1-O$ stays invertible with bounded inverse. With origin at a point of the joining curve the translation $b$ is bounded by development along a fixed path of bounded length. Thus $(1-O)^{-1}b$ is a uniformly bounded fixed point. The full-circuit translation is bounded by a constant times the change of its rotation from identity. The joining ellipse computation of the large-background proof now forces the omitted scalar to vanish exactly as before. It only uses the full-circuit bound, not planarity of a waist.

The second copy of the disk is obtained by (1), since the metric and the controls have been continued by this operation and the strip tensors have the same symmetry. Compatibility and frame integration on the sphere give the true closed embedding near the background. The strict tube estimates, phase covariance and the four-function conclusion follow. No macroscopic background or solution of the remaining phase equations for this new symmetry is asserted.
