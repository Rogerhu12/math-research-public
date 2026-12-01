# Fitting a double-pole rotation arc between two measured material tangent frames

Consider one interval of the positive rational helical family. At a regular material point whiten each measured endpoint tangent pair with the same fixed metric and take its polar factor with orthonormal tangent rows. Complete each pair by the consistently oriented cross product. There is a unique proper rotation from the first completed frame to the second. This construction commutes with changing the common oriented orthonormal material basis. The frames below are targets for the first derivative of a physical position; the measured endpoints themselves can still have nonzero strain.

Let $q=(c,v)$ be a unit quaternion for the relative endpoint rotation, with $c\ge0$. We seek all two-axis factorizations with each rotation having angle $2\arctan s$ at time $s\in[0,1]$. At $s=1$ this requires
$$
 \frac{(1,a)(1,b)}{2}=q,\qquad |a|=|b|=1.
$$
Given $a$, multiply on the left by $(1,-a)/\sqrt2$. The scalar equation and imaginary solution are exactly
$$
 a\cdot v=1-c,\qquad b=v-ca-a\times v .
$$
The unit quaternion multiplication and the scalar equation ensure $|b|=1$. If $0<c<1$, the admissible $a$ form a circle with component $|v|/(1+c)=\tan(\gamma/4)$ along $v/|v|$, where $\gamma\in(0,\pi)$ is the angle between completed endpoint frames. The transverse radius is $\sqrt{2c/(1+c)}$. These formulas avoid division by $1-c$. If $q=(1,0)$ every admissible pair is $b=-a$, producing the identity at all times. A half turn has $c=0$, so its two possible unit quaternion lifts give $a=b=\pm v$; they give the same endpoint and may give different interiors. The scalar part of $(1,a)(1,b)/2$ is nonnegative for every pair, so there is no missing long lift for $0<c<1$.

Choose orthonormal transverse axes for this circle and denote its angle by $\chi$. The unit quaternion at an arbitrary interior time is
$$
 q_s=\frac{(1-s^2 a\cdot b,\;s(1-s)(a+b)+2s^2v)}{1+s^2}.
$$
Here $a\cdot b=1-2c$ is fixed at the material point, while $a+b$ is affine in $\cos\chi,\sin\chi$. Thus every entry of its rotation matrix is a trigonometric polynomial of degree at most two in $\chi$. For any positive weighted set of true interior times, the squared Frobenius mismatch between these rotated initial polar tangent rows and the observed tangent rows has the same degree: the norm squared of the rotated initial rows is constant. Singular values of the measured interior rows need not be one. Five equispaced angles recover this real objective exactly in real arithmetic. A scalar objective $A_0+A_1\cos\chi+B_1\sin\chi+A_2\cos2\chi+B_2\sin2\chi$ has finite critical parameters $z=\tan(\chi/2)$ given by the polynomial with coefficients in ascending powers
$$
 (B_1+2B_2,\;-2A_1-8A_2,\;-12B_2,\;-2A_1+8A_2,\;-B_1+2B_2).
$$
Testing the real roots and $\chi=\pi$ gives a global minimizer, with constant and lower-degree cases treated directly. A floating root solver supplies a numerical choice; certification of a minimum would require root enclosures. The physical step below needs only a proposed choice.

For the chosen axes write $L_a z=a\times z$, $S_a=2aa^\top-I$ and use the analogous definitions for $b$. The numerator of the product rotation in increasing powers of $s$ is
$$
 I,\quad 2(L_a+L_b),\quad S_a+S_b+4L_aL_b,\quad 2(L_aS_b+S_aL_b),\quad S_aS_b
$$
over $(1+s^2)^2$. Consequently it is inexpensive to form all eight rational Bernstein tangent controls exactly from these five matrices: a degree-four power coefficient $M_j$ contributes $\binom ij M_j/\binom7j$ to the $i$-th degree-seven numerator control for $i\ge j$. Apply the matrix to the left orthonormal frame, then divide by the $i$-th positive denominator weight. Both end controls agree with their prescribed polar tangent rows. [Finite temporal Fourier coframes and their material rotation axes](R940B-finite-temporal-Fourier-coframes-and-their-material-rotation-axes.md) · [Eight positive rational controls for the physical helical surface](R938-a-double-time-pole-and-eight-positive-rational-controls-on-the-helical-sphere.md)

The material point calculations need not define two global continuous axes or a closed vector-valued differential. In the whole-surface proposal, one fits the resulting tangent controls at both actual grids to derivatives of one globally defined $C^2$ Cartesian field on the original material sphere. Neighboring time edges share their node coefficient. A frozen initial embedding contributes zero increment at that node. The material first form and the spatial second derivatives of the fitted position determine the actual strain and curvature, including on the overlap between regions which preferred different axes. All ordered partners, both macro measurements and the complete time coefficients must still be read for that fitted position. A choice of independent pointwise orthonormal frames is a source of shape directions, regardless of whether those unconstrained frames meet the global integrability equations.
