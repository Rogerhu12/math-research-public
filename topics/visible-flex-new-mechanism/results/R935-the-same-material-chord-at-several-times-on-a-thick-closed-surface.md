# R935. The same material chord at several times on a thick closed surface

Let $F_t$ be closed embedded surfaces carrying a common material manifold. Suppose their pullback first fundamental forms lie between $(1-\eta)g$ and $(1+\eta)g$ for $0\le\eta<1$. Let their reaches be at least $\tau$. Fix *the same two labels* at two times. Write $c$ for their shorter Euclidean chord, $L$ for the longer, and $\gamma=\sqrt{(1+\eta)/(1-\eta)}$. Then
$$
c\ \ge\ h_\tau(L)=2\tau\sin\min\{L/(2\tau\gamma),\pi/2\}.
$$
Indeed if $c<2\tau$, the intrinsic distance at its time is at most $2\tau\arcsin(c/(2\tau))$ by the reach–metric distortion theorem. The ratio of the two intrinsic distances is at most $\gamma$, by measuring every complete material path in the two pullback metrics and taking infima. The longer Euclidean chord bounds its own intrinsic distance from below. Inverting the resulting inequality gives the display. If $c\ge2\tau$ the same conclusion holds for every $L$. Any possible route through a cap or the opposite side is included. [Boissonnat, Lieutier and Wintraecken, Section 2, Lemma 3](https://doi.org/10.1007/s41468-019-00029-8)

One may use $\tau_0=.1D_{\rm sampled}$ to obtain a weaker necessary inequality for a candidate required to have reach $.1D_0$. For fixed $L$, $h_\tau(L)$ is nondecreasing in $\tau$. With $a=\min\{L/(2\tau\gamma),\pi/2\}$ its derivative is $2(\sin a-a\cos a)\ge0$. A numerical violation on floating coordinates calls for verification on the corresponding true labels before any rigorous exclusion.

More specifically, $x\mapsto\sin\min(x,\pi/2)$ is concave on the nonnegative line. The display is its positively homogeneous perspective in $(L,\tau)$. At any current pair its tangent gives the global upper estimate
$$
h_{\tau'}(L')\le (\cos a/\gamma)L'+2(\sin a-a\cos a)\tau'.
$$
For a finite Cartesian trial a fixed unit vector in the old shorter chord direction gives a linear lower bound on the new shorter-leg length. Bounding the other leg by its true Euclidean norm and $\tau'$ by a legitimate diameter upper bound on the appropriate scope gives a convex sufficient condition for this one ordered constraint. Both orders may be used; a finite family of such chord constraints alone does not control curvature or all normal balls. The implemented search differentiates the real measured chord difference, including both endpoints and the diameter pair, and then measures new pairs and all previous shell criteria on the actual trial. It keeps the separate moving disk rotation nonlinearities.

For the static tilted annulus there is also an intrinsic centre test independent of the trial field in the middle. If $a$ is the radius of the round inner disk, and $(E,F,G)$ are the rotational coefficients on the annulus parametrized by $0\le u\le1$, the material distance from its centre to any point of the outer seam equals
$$
 S=a+\int_0^1\sqrt{E-F^2/G}\,du .
$$
A path reaching the seam for the first time must pay this lower bound by completion of the square. Any specified endpoint on the seam can be reached with equality by selecting the initial disk angle and taking $p'=-F/G$ on the annulus. A path entering the stationary exterior first reaches this same seam. In the static picture the farthest and closest chords to the outer circle therefore satisfy the displayed chord inequality too, even though these two outer labels differ. Their lengths are $\sqrt{(b+|c_{xy}|)^2+c_z^2}$ and $\sqrt{(b-|c_{xy}|)^2+c_z^2}$. This bound uses the explicitly round inner disk and full outer seam.

The compute stage first restores the 14-design, 11-fixed-metric checkpoint. It keeps the same material descriptor in every descendant. It adds Cartesian patches at the real independent peaks, tests finite removal of the two highly oscillatory shape fields with smooth compensating columns, and measures every pair from one set of labels at each tested time. The upper and lower chord measurements come from the same labelled endpoints. Every selected candidate also receives the actual two-handed registration, curvature, initial diameter and both source orders and signs of the full-relative-angle sampled sphere search. A separate label and time grid records the final finite observations. The scientific time of the restored computation and the new work are reported separately.
