# R2131. Exact whole-time matching of both mirror arcs and the waist on the R2118 sphere

**Proved on the actual R2118 input.** There is a unique positive diagonal map $T_t=\operatorname{diag}(e^{z_1(t)},e^{z_2(t)},e^{z_3(t)})$ making both marked pole-to-waist arc lengths and the full waist length of $T_tP_t$ equal to their initial values. It is continuous on $[0,1]$, has $T_0=I$, and $\sup_t\|z(t)\|_\infty<.000073$. The new closed spatial-$C^2$ movie has the original initial metric and diameter, all-time reach $>.33072$, material displacement $>.6648$ and unlabelled image change $>.0664$. It removes the explicit arc-ratio obstruction of [R2127](R2127-two-mirror-arc-lengths-obstruct-refinement-of-the-unchanged-images.md) by changing the physical images. A full metric estimate at one ppm and fixed-input refinement to the solver tolerance are open for this corrected movie.

## Size of the unperturbed arcs

Use $X_t,Y_t,L_t$ as defined in R2127. Write $R=.3308$ and $\eta=.99999\cdot10^{-6}$. The R2118 tensor bound gives, for each of these three lengths $\ell$,
$$
 \sqrt{1-\eta}\le\ell_t/\ell_0\le\sqrt{1+\eta}.
$$
In particular all phases are within the factor $\sqrt{(1+\eta)/(1-\eta)}<1.000002$ of the terminal lengths. At that phase R2127 gives $X_1<2.469$, $Y_1<2.624$, $L_1<7.038$. Hence $X_t,Y_t<2.7$ and $L_t<7.1$ throughout.

Each of the three positive axis marks has radius at least $R$. Indeed the reflections in the two planes containing such a point preserve the bounded interior of the embedded sphere. Its outward normal is fixed by both and is along the axis. The antipodal axis mark is also on the surface. If the common radius were smaller than $R$, the two normal fibers would meet at the origin at distances less than the certified reach. Equivalently the secant characterization of reach, applied to that pair and its normal chord of length $2r$, gives $r\ge R$.

## Quantitative inverse for the three global lengths

At a fixed phase send $z=(z_1,z_2,z_3)$ to $\Phi_t(z)$, the three **logarithms** of $X,Y,L$ after the corresponding positive diagonal transformation. The map is smooth in $z$. For a curve of length $\ell$, the derivative of $\log\ell$ with respect to $z_i$ is the arclength mean of the squared $i$th component of its current unit tangent. The first marked arc is in the $xz$ plane, the second is in the $yz$ plane, and the waist is in the $xy$ plane. Consequently
$$
 J_t(z)=D\Phi_t(z)=
 \begin{pmatrix}a&0&1-a\\0&b&1-b\\c&1-c&0\end{pmatrix}.
$$
Put $d=.00008$. For $\|z\|_\infty\le d$, Cauchy–Schwarz and total variation bound both directional means on each meridian arc below by $e^{-4d}(R/2.7)^2>.014$. For example the $x$ coordinate varies by at least $e^{-d}R$ between the pole and the positive $x$ mark, while the total length is at most $2.7e^d$. The $z$ coordinate enjoys the same estimate. On the closed waist each of the two coordinate variations is at least $4e^{-d}R$ by the opposing axis marks, giving both horizontal means at least $e^{-4d}(4R/7.1)^2>.03$. Thus
$$
 .014\le a,b\le .986,\qquad .03\le c\le .97 .
$$
The absolute determinant is $a(1-b)(1-c)+(1-a)bc$. This multi-affine expression attains its minimum on the box at a vertex. Put $m=.014$, $M=.986$. At $a=b=m$ or $a=b=M$ the value is $mM=.013804$, independently of $c$. At $(a,b)=(m,M)$ it is $m^2(1-c)+M^2c$, minimized at $c=.03$. At $(a,b)=(M,m)$ it is $M^2(1-c)+m^2c$, minimized at $c=.97$. Both mixed minima are $.97m^2+.03M^2=.029356$. This exhausts all eight vertices, giving $|\det J_t|\ge .013804>.0138$. The sums of the absolute cofactors in the three rows of the adjugate are
$$
 (1-c)(2-a-b)+b(1-a),\quad c(2-a-b)+a(1-b),\quad bc+a(1-c)+ab .
$$
Each is at most two, as can also be checked at the vertices of $[0,1]^3$. This gives $\|J_t^{-1}\|_{\infty\to\infty}<145$.

Let $\Delta_t=\Phi_0(0)-\Phi_t(0)$. The original length comparison gives $\|\Delta_t\|_\infty\le-\tfrac12\log(1-\eta)<5.00001\cdot10^{-7}$. Lift the straight segment of logarithmic lengths by solving, with parameter $v$,
$$
 z'(v)=J_t(z(v))^{-1}\Delta_t,\qquad z(0)=0,\quad 0\le v\le1.
$$
Until it leaves the box the solution has $\|z(v)\|_\infty\le145\|\Delta_t\|_\infty<.000073<d$. It therefore exists to $v=1$ and reaches exactly $\Phi_0(0)$. The coefficients and targets depend continuously on the physical time, and the inverse and its spatial derivatives are uniformly bounded on compact subsets of this box, so the solutions vary continuously with $t$. At $t=0$ the right side vanishes. Global uniqueness among positive scales follows directly from the three curve planes. If the vertical scale increases, equality of each meridian length forces both horizontal scales to decrease, which strictly decreases waist length. If the vertical scales are equal, each meridian uniquely fixes its horizontal scale. The strict monotonicity follows from positive coordinate variation on the curves.

## Geometry, metric and reproduction

A linear isomorphism with smallest and largest singular values $m,M$ sends a surface of reach $r$ to one of reach at least $m^2r/M$. Indeed the normal distance of a secant to the tangent plane increases by at most $M$, and its squared length is at least $m^2$ times the original value in Federer's reach formula (H. Federer, *Curvature measures*, 1959, Theorem 4.18). Hence the new movie has reach at least $R e^{-3d}>.33072>.1\operatorname{diam}P_0$. The R2118 initial positive waist radius exceeds $1.3751$ and the terminal radius is below $.7102e^d$ after correction. Their difference exceeds $.6648$, giving the full-Euclidean material witness by the opposite waist marks. The terminal diameter exceeds $3.44e^{-d}$ while the initial diameter is below $3.3068$. Half their difference exceeds $.0664$. Invertible spatial linear maps preserve the embeddings and the time continuity just proved gives continuity into spatial $C^2$.

The original Gram bounds and $m\ge e^{-d},M\le e^d$ give a global bound $e^{2d}(1+\eta)-1<.000162$ for this corrected movie. This coarse bound does not establish one ppm. With both arcs and waist now exact, the three global length tests alone cannot measure its remaining spatial metric error.

The construction uses the fixed R2118 coefficients, the [certified three-length reader](https://github.com/Rogerhu12/math-research-public/blob/242a9287b1e2e0e99073bcd3efd4616253ec71a2/.github/workflows/larger-6b811939-registered-mirror-lengths.yml), and the three-dimensional segment lift above. To evaluate $\Phi_t(z)$, multiply the three components of each differentiated meridian or waist curve by $e^{z_i}$ before forming its speed. To evaluate the row of $J_t$, integrate the corresponding squared component divided by that speed and by the arc length. The proof of existence and the displayed global bounds require only the published R2118 tensor and tube bounds and the R2127 terminal arc enclosures.
