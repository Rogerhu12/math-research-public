# R1388 — The far negative cut of the R1236 sphere cannot meet the mirror thickness budget

**Status: proved for the explicitly stated retained disk and single negative extension.** Session Astra-larger-6b811939-20261207, 2026-12-07. This registers the complete proof first recorded in the [cut-selection note](../notes/2026-12-07-far-negative-cut-mirror-budget-obstruction.md).

The small nonzero static members of [R1236](../results/R1236-a-thick-closed-oscillator-sphere-with-a-prescribed-finite-waist-and-a-true-positive-radius-shape-changing-branch.md) contain a planar polar disk and actual nonround Cauchy data. On the near-side negative oscillator circles the outward intrinsic derivative of the circumferential radius is positive. A new strictly negative band has $r_{ss}=-Kr>0$, so this direct continuation cannot end with $r_s=0$. Taking a circle on the far half of the *same closed sphere* changes this sign and yields a different obstruction.

**Claim.** Retain the disk from the first pole across both old cylinder mouths up to a negative oscillator circle on the far cap, then extend it by a single band $K<0$ to a regular geodesic waist with planar mirror doubling. For all sufficiently small nonzero R1236 design states, no embedded double of this type satisfies $\operatorname{reach}\ge D/10$. This applies to the unmarked receiver and persists under a sufficiently small polar marking. Other choices of the polar disk, of the continuation metric, and of the closing symmetry require their own test.

At the R1236 rotational reference all negative oscillator circles lie at material radius at most $2/3$. The far-side slope is strictly negative. Once this cut and the construction are selected, take the small design interval so $r_{\rm cut}<.70$ and $r_s<0$ there. Throughout the added band $r_s$ increases to zero. Thus $r_w<.70$. The mirror waist is a closed planar geodesic of length $2\pi r_w$. Its total absolute space curvature is at least $2\pi$ by Fenchel's theorem. Its curvature is the absolute normal curvature because it is a geodesic. Consequently $\|S\|_\infty\ge 1/r_w$. This argument also works before any proof of strict convexity of the waist.

The retained reference disk contains both concentric old circular mouths, of radius $f>1.997$ and height difference $L=1.85f/f_E>2.53$, and both retained circles of material radius $1$. The R1236 turn estimate (7), at $r=1$ where the starting angle is $\phi_0=\arctan c$ and $c<.001$, gives separation at least $L+2\cos\phi_0-.004>L+1.99$ for this second pair. Also $L>1.85(1.997)/1.457>2.53$. These numbers use the actual reference circles. In any unit direction write $t$ for its horizontal component length and $u$ for the absolute vertical component. The disk's directional width is at least
$$
\max\{3.994t+2.53u,\ 2t+4.52u\}.
$$
For $t\ge u$ the first expression exceeds $3.99$ at both ends of that eighth-circle arc and is concave in the angle. For $t\le u$ the second exceeds $3.99$ at both ends. The minimum directional width is Lipschitz under uniform perturbation of these four compact circles, with Lipschitz constant two. Hence the retained disk of every sufficiently small actual design has width greater than $3.7$ in every direction, including the eventual mirror normal.

In an embedded mirror double, the interior of one parametrized half cannot meet the mirror plane, since the two distinct material points there would coincide. Its connected interior lies on one side. If a retained subset has normal width $w$, some point is at distance at least $w$ from the mirror. That point and its reflection give $D\ge2w>7.4$. Thus $D\|S\|_\infty>7.4/.70>10.57$. A closed embedded $C^2$ hypersurface has reach at most the inverse of its maximum absolute principal curvature. This proves the claim.

The true cut data can be read from the R1235/36 total vertical height $h$ on each physical graph chart, after the full static state is solved. With $g=E(r)\,dr^2+r^2dq^2$, $E=1+p^2$, and $n_z=(1-h_r^2/E-h_q^2/r^2)^{1/2}>0$, the mixed and hoop curvatures for the upward normal are
$$
 B={h_{rq}-h_q/r\over r\sqrt E\,n_z},\qquad
 C={h_{qq}+r h_r/E\over r^2n_z}.
$$
The planar coordinates are the pinned development of the flat metric $g-dh^2$. Reverse the meridional coordinate and orient the true frame consistently when the retained disk is the far continuation. The scalar reference oscillator $Y_m''=m^2QY_m$ supplies the linear seed, not these nonlinear curvatures or positions.
