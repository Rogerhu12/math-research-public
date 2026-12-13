# R3410. A quantitative crossing estimate and a test on uncountable sets of flat contacts

In R3406 replace countability of the flat tangential exception set $E$ (including the finite exceptional vertices) by the following covering test. Work with each limiting set of marks separately. Measure direction distances by differences of world orthogonal projectors. In a ball $B$ let $\Omega(B)$ be the larger of the two diameters of the marked directions of a **single** sign there. A missing sign has diameter zero.

* For every $\delta>0$ cover $E$ by balls $B_i$ of arbitrarily small radii $h_i$ with
$$
 \sum_i\big[h_i+\Omega(100 B_i)\big]<\delta .                   \tag{1}
$$

Here balls use the round reference metric, with the same center in a dilation. For example if the two line fields on their projections are locally Hölder with exponent $\alpha>0$ near the exceptional set, one can use any $E$ of zero $\alpha$-dimensional Hausdorff measure for $0<\alpha\le1$. Only local estimates near this particular set are needed. In particular the exponent can be below $1/2$. A countable union of pieces satisfying the test still satisfies it by distributing the error. This is a sufficient condition, with the other hypotheses of R3406 unchanged.

## Separate projection estimates inside a ball

Write $B=B_h(p)$, $a=h+\Omega(100 B)$ and $M=\mu(100 B)$. For all small $h$ we have
$$
 \iint_{\substack{z,z'\in 6 B\\d(z,z')<a h}} dm(z)\,dn(z')
 \ \le\ C a^2 M^2 .                                           \tag{2}
$$
The two signed projections are compact and their fields continuous. Thus $a=o(1)$ uniformly. If both signs occur in $6B$, take one representative for each and rotate unit round normal coordinates, followed by a linear map sending their two material directions to positive multiples of the coordinate axes. There are uniform bounds for the matrices and inverses. Indeed in the limit the two directions map to orthogonal world directions under a nonsingular differential. Use round balls throughout for the supports of cutoffs. On $100B$ the material directions of each sign then differ from its chosen axis by $O(a)$ in angle. The immersion has bounded second derivatives. Choose the first coordinate $x$ along the positive direction, the second $y$ along the negative one.

For any compactly supported smooth scalar test $\phi$ inside $100 B$ we have
$$
 \left|\int \phi_x\,dm\right|+\left|\int \phi_y\,dn\right|
 \le Ca\int |d\phi|\,d\mu.                                    \tag{3}
$$
Freeze the two coefficients of the divergence equation at their respective representatives. Use constant dual world functionals to isolate the two contributions and divide by the corresponding nonzero material lengths. All errors are bounded by $Ca$. As usual the masses are pushed forward including the coordinate density.

For any horizontal band of width $C_0 a h$, the $n$ mass in its intersection with $20B$ is at most $Ca M$. Use in (3) a primitive in $y$ of a smooth nonnegative band majorant bounded by one, times a cutoff from $20B$ to $40B$ of slope $C/h$. The primitive is bounded by $Ca h$ and the gradient of the product is bounded. This works for any fixed band constant.

Now for fixed $z'=(x',y')\in6 B$ use a primitive in $x$ of such a majorant centered on $x'$, multiplied by a band majorant in $y$ centered on $y'$ and a cutoff from $6B$ to $12B$. Use widths $C_0 a h$ large enough to cover the given round distance. The gradient is bounded even after the $y$ derivative, by cancellation of the two scale factors. Both the cutoff error in the $x$ derivative and the error in (3) cost at most
$$
 Ca\,\mu\{z\in12B: |y-y'|\le C_1 a h\}.
$$
Integrate against $dn(z')$ and use the first band estimate in the reverse order. This proves (2). The distance constraint in (2) can be multiplied by any fixed constant, changing only the constants of the proof.

## Point cost

For any smooth weight $0\le w\le1$ supported in $4B$ of slope at most $C_0/h$, the chamber integral of R3406 satisfies
$$
 \limsup_{s\downarrow0}\mathcal J_s(w)
 \le C\left[aM/h+a(M/h)^2+aM\right]\le C' a .                     \tag{4}
$$
Use the two radii $s\le r=a h$ in that proof, with $h$ small so that all the fixed enlargements of $r$ fit inside the extra $h$ of room. On the coarse average the mixed coefficient is nonpositive. The like coefficient is $O(a^2)$ by the world and transported material angular factors, and the integral of the squared coarse mass on $4B$ is at most $CM/r$ by linear growth.

For the comparison term fix a positive source $z$ and project away its world line. R3406 bounds the projected difference by
$$
 C\left[a\,\mu(B_{Dr}(z))/r+n(B_{Dr}(z))/r+r\right].
$$
The cone argument is uniform. On a box containing both signs, take the scalar functional vanishing on the chosen positive source and positive on the other signed cone, augmented by $Ca$ times a functional strictly positive on both. Its derivatives along the common cone dominate the projected derivatives, and its total variation has the required two terms. On one-sign boxes the projected version of R3370 suffices. The same estimate applies with signs exchanged. After integration in the target and then the source, with weight derivative $O(1/h)$, the first and last terms cost $Ca M/h$ and $Ca M$ by linear growth. The middle term costs at most $Ca^2M^2/(hr)$ by (2). The derivative on $X$ costs no more. This proves (4) directly.

## Covering with bounded slopes

Take a finite subcover by compactness. Sort in decreasing radii and retain a ball if disjoint from all earlier retained balls. The triples of the retained balls cover $E$. For each retained ball take a cutoff equal to one on its triple and supported on its quadruple, with derivative at most $C/h_i$. Multiply each cutoff by the product of the complements of all earlier retained cutoffs. Its derivative still has bound $C'/h_i$. Indeed among earlier balls at any one dyadic size only a bounded number of quadruples meet the ball in question, by disjointness and area comparison. Sum the geometric series of inverse radii. The estimate also holds with the quadruple of the ball in question in place of that ball.

Use (4) on these finitely many weights. Their sum is one near $E$ and the upper cost is at most $C\delta$. Choose the original radii small enough to avoid any prescribed compact test set away from the parabolic set. The remaining fixed weight vanishes near $E$ and is treated exactly as at the end of R3406. The set $E$ itself has zero mass by (1) and linear growth. Let $\delta$ go to zero. The R3382 contradiction thus proves uniform relative descent with the new test.

No estimate for the size of the exceptional sets of all limiting immersions is assumed to follow from the initial spline data.
