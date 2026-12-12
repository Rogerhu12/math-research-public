# Disappearance of a rational pole does not help when its right null line extends

**Proved.** Keep the coframe, regularity and compact labeled cover assumptions of [the arbitrary order theorem](./R940-arbitrary-orders-of-separated-moving-rotation-poles-and-a-relative-frame-along-the-tangent-axis.md), with the following relaxation at each nonconstant upper pole label $\lambda$ and its conjugate.

* In the $C^2$ partial fraction representation let $k$ be the maximum allowed order there. The coefficient $A$ of $(t-\lambda)^{-k}$ need only be nonzero on a dense set.
* Its complex row line, written $\mathbb C b^T$, must extend as a $C^2$ field of lines on the labeled cover.

There is no condition on the vanishing order in space of $A$, the lower coefficients at its zeros or the left line at its zeros. The entire pole may disappear there. The conclusion is still rigidity. This covers cancellations even along the full material trajectory used to detect a moving pole. The proof uses the right line of the highest **generic** order, without replacing it by a lower-order line at exceptional points.

## A differential equation without the size of the leading coefficient

Use the notation of the linked article. Normalize at one real time as there, which multiplies the right lines by a smooth orthogonal change of frame. On the dense open set where $A\ne0$, write $A=h b^T$. The extended row line is null by continuity. Choose a nonvanishing local representative $b$ of this extension, and use its global oriented real unit axis $m$, $s=m\cdot\nu$ and $\alpha=b\cdot dX$. The relation $d\lambda\wedge\alpha=0$ extends by continuity.

On $|s|<1$ all coefficients of order two and higher in the principal part of $\Omega=R^T dR$ vanish by the same argument on the dense open set and continuity. Indeed the coefficients of $\Omega$ are obtained by finite differentiation and multiplication of the given partial fractions and Laurent expansion at separated locations. They have at least one continuous derivative, including where $A$ vanishes. Write $\Omega_{-1},\Omega_0$ for the coefficients of orders $-1,0$ there. The identity for the residue of the second form and the fact that $\Omega_{-1}$ is a multiple of $\alpha$ as a one-form extend in exactly the same manner. In particular the residue is still the Codazzi tensor $k\,d\lambda\otimes\alpha/(b\cdot\nu)$.

In the frame of the linked proof take $V=e_2-i s e_1$. This direction annihilates $\alpha$, $d\lambda$ and $\Omega_{-1}$. Comparing the coefficients of order $-k$ in $V R=R\Omega(V)$ therefore gives
$$
 V A=A\Omega_0(V).
$$
Where $A\ne0$, differentiate $h b^T$ and reduce modulo the row line, using any nonzero entry of $h$. This yields
$$
 \big(V b^T-b^T\Omega_0(V)\big)\wedge b^T=0. \tag{1}
$$
The equation is unchanged by rescaling the representative, and is continuous on the entire band. Thus it holds even on the zero set of $A$. This eliminates the scalar size of $A$ **before** following a trajectory.

## A pole on a trajectory where the actual rational function may be regular

If a nonconstant label exists, minimize the imaginary part over such upper labels, and choose a minimizing value $p$ on the closure of the regular points of one such label. This is possible by taking the boundary of a constant region when needed. The open mapping argument off $s=0$ and transport on its closure from the [simple-pole proof](./R940-no-flex-of-a-closed-immersion-has-separated-simple-rational-rotation-poles-in-any-degree.md) apply as in the arbitrary order proof. Indeed the extended line defines the same local complex structure off $s=0$ and the residue formula supplies the same transport equation $e_2s=(1-s^2)s\omega(e_1)$ at regular points in the band. We obtain a trajectory for all $u\ge0$ with $x'=e_2$, $s=0$, $\lambda=p$ and $dX(x')=m$. This argument uses the chosen labels and the extended line even on a locus of cancellations.

Set $U(u,t)=R(x(0),t)^T R(x(u),t)$. Since $\Omega_{-1}(x')=0$, the equation $\partial_u U=U\Omega(x')$ gives holomorphic extension to a fixed disk about $p$, with $U(0,t)=I$. Separation from all other labels on this trajectory makes the disk uniform. On its boundary the partial fraction formula is uniformly bounded for all $u$, which gives a uniform bound inside as well. In particular
$$
 \partial_u U(u,p)=U(u,p)\Omega_0(x').
$$
On this trajectory $V=e_2$. Equation (1) and uniqueness for a linear ODE, allowing scalar rescaling of the row, give
$$
 \mathbb C b(x(u))^T=\mathbb C b(x(0))^T U(u,p).
$$
One can apply this on successive local line charts. Since $U(u,p)\in SO(3,\mathbb C)$, $U(u,p)m(x(u))$ is a unit vector for the complex bilinear form and is perpendicular to $b(x(0))$. In the plane spanned by this null vector and $m(x(0))$ its component along $m(x(0))$ is $1$ by continuity and the initial value.

Average $m(x(0))\cdot U(u,t)m(x(u))$ over $0\le u\le T$. The averages are one at $p$ and tend to zero on the given real interval by exactness of the coframe and bounded intrinsic diameter. They are locally uniformly bounded in the open strip $|\operatorname{Im}t|<\operatorname{Im}p$ with the finitely many fixed pole values removed, together with the disk at $p$. For the strip use the minimizing property and the uniform partial fraction bounds. Holomorphic compactness and the identity theorem give a contradiction. Only fixed possible poles remain, so the finite-space argument in the linked theorem finishes the proof.

## Consequence for products of elementary rotations

Consider a finite product of smooth rational rotation factors, each with one simple nonreal conjugate pair and nowhere zero residues, with possible smooth factors constant in time. Allow several factors to carry the same label identically and suppose distinct labels remain separated. If the coefficient at the sum of the factor orders for each moving label is nonzero on a dense set, the hypothesis on the right line is automatic. At a chosen label take the rightmost factor with that label. Its residue has a smooth row line. Multiply this line on the right by all factors farther to the right evaluated at the label, in product order. These are smooth invertible complex orthogonal matrices. Wherever the top coefficient is nonzero, its row line must be this very line because that residue has rank one. This gives the required extension everywhere. For real analytic factors the density condition holds as soon as the top coefficient is nonzero somewhere on the connected cover for each label.

Thus pointwise cancellations in such a product do not suffice to construct the exact motion. The argument leaves open collisions between distinct labels, top orders disappearing on open sets and genuine singularities of the extended line. It makes no obstruction claim for a convergent discretization of a nonrational family.
