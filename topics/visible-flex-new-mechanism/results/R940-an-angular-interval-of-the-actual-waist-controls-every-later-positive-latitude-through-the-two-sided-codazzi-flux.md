# An angular interval controls each later positive latitude

Let a $C^2$ isometric immersion realize an annulus with smooth metric $g=d\ell^2+C(\ell)^2 d\theta^2$, $C>0$, $\theta\in\mathbb R/(2\pi\mathbb Z)$. Assume both absolute principal curvatures are at most $1/r$. Set $K=-C''/C$. In the orthonormal frame $T=C^{-1}\partial_\theta$, $V=\partial_\ell$ write $k=II(T,T)$, $m=II(T,V)$ and $n=II(V,V)$. For any fixed coordinate interval $I$ of width $\Theta$, let $Q_0=|\int_I C(0)k(0,\theta)\,d\theta|$. At every $s$ with $K(s)>0$,
$$
r^2\left[\Theta C(s)K(s)+\int_0^s K(v)\,dv\right]
\le rQ_0+s+\Theta\operatorname{TV}_{[0,s]}(C).
$$
The intermediate curvature may change sign. The same conclusion holds from any interior starting circle in the meridional direction under examination. If $I$ covers the entire circle, its side terms cancel identically and the stronger bound $r^2\Theta C(s)K(s)\le rQ_0+\Theta\operatorname{TV}(C)$ applies.

Indeed $\partial_\ell(Ck)=\partial_\theta m+C'n$. For a $C^2$ immersion the second form is continuous and this Codazzi identity holds in distributions. It follows by commuting distributional derivatives of the continuous second derivatives of the immersion in the normal projection, or by smoothing the immersion locally in $C^2$ and passing to Codazzi in its weak form. The smooth metrics and connections of the smoothed immersions converge in $C^1$ and $C^0$ respectively to those of the given immersion, which suffices for the weak identity. Approximate the characteristic functions of $I$ and $[0,s]$ by smooth cutoffs; continuity of the entries supplies all four boundary traces. At fixed determinant $K$ the difference of the two principal curvatures has magnitude at most $1/r-rK$. In fact for eigenvalues $a,b\in[-1/r,1/r]$, $(1/r-rab)^2-(a-b)^2=r^{-2}(1-r^2a^2)(1-r^2b^2)\ge0$. Rotation of the orthonormal basis therefore gives $|m|\le(1-r^2K)/(2r)$. Bound also $|n|\le1/r$. The two side integrals cost at most $s/r-r\int_0^s K$ and the radial term at most $\Theta\operatorname{TV}(C)/r$. At the terminal positive circle both eigenvalues have one sign and magnitude at least $rK(s)$. Continuity fixes that sign on $I$. These estimates prove the inequality, including the absolute value of the initial signed angular integral. At the full circle integrate the periodic $m_\theta$ directly.

For a convex cylindrical entrance of radius coordinate $R=C(0)$ and planar curvature $\kappa\ge\kappa_0>0$, one sufficient profile inequality making all these entrance-arc tests hold is
$$
-r^2 C''+C\le R+rR\kappa_0.
$$
Indeed $Q_0\ge R\kappa_0\Theta$, $\operatorname{TV}(C)\ge R-C$, and $s-r^2\int K\ge0$ under the focal bound on the target curvature. This sufficient design test reserves no contribution from the sides. From the boundary of a flat disk of radius $R_f$, $-r^2C''\le C-R_f$ throughout an adjoining annulus with $C\ge R_f$ similarly suffices for every angular interval, even without using the actual donor's initial angular integral. Both inequalities are linear in the prescribed circumference function and its second derivative. Passing the tests leaves the isometric immersion problem open.

## The third complete rotating reference fails on the actual nonround waist

The [fixed complete rotating reference](R940-the-frozen-elliptic-target-has-one-exact-thick-closed-revolution-sphere-and-a-separate-nonround-physical-realization-problem.md) had a rigorously thick circular realization. On the different prescribed elliptic parallel waist let $a=73/20$, $b=3/5$, offset $c=26/25$. The long-axis chord $2(a+c)=9.38$ requires $r\ge.938$ on the complete nonround body. Write $\psi$ for the normal angle measured from the short-axis extremum. The radius of curvature is
$$
c+\frac{(ab)^2}{[b^2+(a^2-b^2)\sin^2\psi]^{3/2}}.
$$
On $|\psi|\le\delta$ the initial curvature integral is $Q_0=2\delta$. Integration with $\sin^2\psi\le\psi^2$ gives $\Theta\ge 2\delta\{c+a^2/[b^2+(a^2-b^2)\delta^2]^{1/2}\}/R$.

At the true quintic point $\xi=k_5+(k_6-k_5)39/64$ (displayed $.03046875$), depth $.24430841$, take $\delta=7/24$. Directed evaluation gives $\Theta>2.03905531$, $.294639176068<K<.294639176083$, $\operatorname{TV}(C)<.00750052$, $\int K>.03299030$. The integral bound uses $\int K=-C'/C-\int(C'/C)^2$, because $C'(0)=0$. With $r=.938$, the necessary inequality fails by more than $1.04154092$. Its left side minus the right side has positive quadratic coefficient and negative constant, so it remains positive for all larger $r$. This strictly excludes that frozen radial metric on the given nonround waist at the task's thickness. The [comparison distance between the opposite waist points](R940-the-whole-radial-distance-between-the-two-long-waist-points-exceeds-their-extrinsic-chord-and-two-tangent-budget.md) did clear its independent endpoint-length test. No numerical positive tolerance for mere $C^0$ metric comparison follows here.

[Directed elliptic arc kernel](../scripts/r940_test_the_positive_latitude_flux_of_the_frozen_reference_against_its_actual_nonround_waist.py), trigger 64ef51a6210b2bd1f789f00bc4f8b896d78b191b, run 48271015938/job 148188609216, artifact 16267947322 (424 bytes, SHA-256 c0c97ed6e04c7179d17d9422d7aed57a54b44ba429496df3c6fb99579e8d7c88).
