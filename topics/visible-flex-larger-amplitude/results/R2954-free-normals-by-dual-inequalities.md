# R2954. A free-normal integral test with a narrow range of curvature multipliers on the actual sphere

Use the actual R2151 movie $F$ and its initial metric $g$. Fix $0<a<10^{-11}$, $\ell=\sqrt{1-a}, b=\sqrt{1+a}$ and $K=3.024$. Here is a sufficient integral test for all the physical bounds of R2926 **without prescribing the new Gauss map**. It also bounds the range of tests one needs on this specific input.

At a tested time let $W$ be the isometric polar factor of $dF$, $n$ the old unit normal, and $\nabla$ the connection of $F^*e$ on the material indices. Use $g$ for every other pairing, measure and norm. Define $\mathcal D$ by
$$
 \int D:\mathcal D T=-\int\nabla D:T
$$
for smooth one-forms $D$ with ambient values. Thus it includes the volume conversion. Let $J$ denote oriented right-angle rotation for $g$.

Use $C^1$ tests consisting of a symmetric field $S\succeq0$, a vector potential $\phi$ and any finite list of local terms
$$
 T=\sum_i m_i(\sigma_i n+5\cdot10^{-6}w_i)\otimes v_i\otimes v_i ,
 \qquad M=\sum_i\int m_i.
$$
Here the nonnegative weights are supported inside their charts, $v_i$ are $g$-unit vectors, $\sigma_i=\pm1$, $w_i\perp n$ with $|w_i|\le1$. Set
$$
 A=WS+d\phi J+\mathcal D T,\qquad B=\int\|A\|_*,\qquad
 L=\int\operatorname{tr} S
$$
where the nuclear norm sums the two singular values.

**Criterion.** At each time of a dense set it suffices to prove
$$
 bB+KM\ge\ell
$$
only for tests with
$$
 L=1,\quad B<1,\quad M<4\cdot10^{-6},\qquad
 B-\int W:A<8.68\cdot10^{-9}.                                      \tag{1}
$$

**Restriction.** Any violation of $bB+KM\ge\ell L$ normalizes to $L=1$ and has $B<1$. Put $\delta=4.338\cdot10^{-9}$ and $D_*=dF/\sqrt{1+\delta}$. By R2292 its operator norm is at most one and $\|D_*-W\|<4.34\cdot10^{-9}$. Its covariant derivative is normal and on $g$-unit directions has norm below $3.02291$ by R2245. Thus
$$
 B\ge\int D_*:A\ge 1-4.34\cdot10^{-9}-3.02291M.
$$
The potential term vanishes by Stokes. Combining with the violated bound gives $.00109 M<4.34\cdot10^{-9}$. Also $B-\int D_*:A<4.34\cdot10^{-9}$. Replacing $D_*$ by $W$ proves (1).

**Exact interpretation of the tests.** At a fixed time take the weak-star compact convex body of measurable ambient-valued one-forms $D$ with $\|D\|_{\rm op}\le b$. The maximum of $\int D:A$ on it is $bB$ by matrix duality and measurable selection, or the countable approximation in R2930. The universal inequality is equivalent to one member satisfying
$$
 \operatorname{sym}(W^TD)\succeq\ell I,\qquad dD=0,\qquad
 |n\cdot H|+5\cdot10^{-6}|\Pi H|\le K,\quad H=(\nabla D)(v,v)
$$
for every $g$-unit direction, with $\Pi=I-nn^T$. Indeed impose all half spaces $\int D:A+KM\ge\ell L$ together. A finite incompatibility gives a strictly separating nonnegative combination, again an allowed test. Compactness gives a common member. The three sorts of tests separately give precisely the displayed conditions in distributions. Local unit fields from a frame and their normalized sums recover the symmetric derivative by polarization. Varying the two independent tangent field components and signs bounds all its components in $L^\infty$, since a distribution bounded above and below by bounded densities is such a density. The skew derivative vanishes by the potential equation and absence of torsion. Using a countable dense collection of directions then gives all inequalities almost everywhere. Conversely integration by parts gives all half spaces.

**Realization.** On the sphere $D=dz$ with $z$ spatially $C^{1,1}$ and uniform local bounds after translation. Use R2930 to integrate. The primitive agrees with $F$ at the north pole by choice. Since
$$
 \|D-W\|^2\le b^2+1-2\ell<(4.473\cdot10^{-6})^2 ,
$$
R2930 gives the same $.000137$ position allowance. For the angle between the normal of $z$ and $n$, the tangent is at most $4.473\cdot10^{-6}/\ell$, by projecting $D$ onto the old plane and using its inverse there. Thus the cone tested above contains its normal after division by the normal component. The actual normal contraction of $H$ has absolute value at most $K$.

Use $F_0$ at zero. Smooth the selected positions spatially and interpolate over successively finer finite meshes of tested times, as in R2894. The endpoint time one can be added by compactness or by extending the last value constantly. All first-order inequalities and the displayed cone constraint pass to the averages up to uniform $o(1)$ by continuity of the data and the common spatial Hessian bound. In charts one uses the same connection at the evaluation point, incurring $o(1)$ from moving its continuous coefficients. Differentiating the partition costs $o(1)$ by uniform first-jet approximation. The tilt bound retains strict slack below $5\cdot10^{-6}$. Thus the actual curvatures are bounded by $(K+o(1))/(1-a-o(1))<1/.33066$. The metric, chord and endpoint arguments of R2894 now apply.

This leaves the integral inequalities on (1) and the construction and verification of a numerical refinement sequence open.
