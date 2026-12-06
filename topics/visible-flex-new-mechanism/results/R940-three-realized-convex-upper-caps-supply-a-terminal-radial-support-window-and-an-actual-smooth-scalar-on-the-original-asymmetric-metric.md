# Three realized convex upper caps supply a terminal radial support window and a smooth scalar on the original asymmetric metric

The three 64-sector Alexandrov realizations provide full material overlays of the same piecewise flat upper cap. Each terminal realization contains a different auxiliary disk. Only its upper material is used here. The lower hard curve and its normals belong to the genuine $.95$ negative-curvature belt. A registered initial geodesic of length $U_s$ connects each hard foot to its corresponding upper material point. The smooth metric tested below remains the original asymmetric strong-cut sphere.

## Three translations constrained by every upper face and every paired radius

For a proper placement $p\mapsto Qp+b$, put $c=Q^Tb$. Every material radius and every outward planar face support are then functions of $c$ alone, through $|p+c|$ and $n\cdot(p+c)$. The radial construction uses $\rho=.955$ and $\psi=\sqrt{|p+c|^2-\rho^2}$. On a flat face, $|d\psi|^2=1+(\rho^2-[n\cdot(p+c)]^2)/\psi^2$. A single halfspace constraint on that face controls its entire gradient wherever $\psi>0$.

Write $\psi_H=\sqrt{|H_s|^2-\rho^2}$ and $U'=U_s\sqrt{(1+10^{-6})/(1-10^{-6})}$. Comparison with every retained hard foot requires $|\psi(p_s)-\psi_H|\le U'$. This places $p_s+c$ inside a ball of radius $\sqrt{\rho^2+(\psi_H+U')^2}$ and outside the ball of radius $\sqrt{\rho^2+(\psi_H-U')_+^2}$. The first convex solve uses all face halfspaces and upper radius bounds. Subsequent solves enforce a sufficient halfspace for each lower bound, chosen tangent at the previous center direction. The final report rereads every original inequality on the actual chosen translations. This comparison is conditional on the positive radial-support construction.

| Auxiliary disk | Minimum support at the retained nine-gate pose | Minimum support at the new center | Maximum planar $\lVert d\psi\rVert$ | Minimum ray margin |
| --- | ---: | ---: | ---: | ---: |
| Flat original | .300802 | 1.305047 | .848784 | .369605 |
| Original with height .23 | .323608 | 1.307170 | .848501 | .371910 |
| Low-curvature flat | .235424 | 1.351885 | .857213 | .414238 |

For the low-curvature cap the new body-coordinate translation is $(-2.15014623079974,-.214586210960536,3.04475454312676)$. Its positive margin in the combined halfspaces and physical upper and lower radius bounds is $.3968851$. Rotation remains free in this scalar calculation. The old tangent and normal placement constraints have separate residuals. The different translations here have not been shown to satisfy those constraints.

## Transfer to the smooth terminal metric and physical reconstruction

The original barycentric material overlay identifies the selected cap vertices with their original smooth-cap positions. The reference scalar value at each such point is estimated from its four nearest original stereographic samples. A single smooth field in $\xi=(X_{0x},X_{0z})/(|X_0|+X_{0y})$ then fits its terminal radii, holding the terminal hard two-jet through the same radial lift used at $.10$. Five successive cone-constrained fits reduce the largest sampled $|d\psi|$ from $2.415324$ to $.99995915$. On all 139699 original material samples, $\min \psi>1.22364$ and $\min[\rho^2+\psi^2(1-|d\psi|^2)]>.9124730$. The RMS mismatch from the source cap's sampled $\psi$ values is $.6384821$. This is a feasible sampled support field on the smooth reference, with a measurable change from its polyhedral target.

For this field, solving the two spherical harmonic coordinates in 225 smooth trial functions gives a full terminal candidate in every chart, pole included. Position-only and hard two-jet boundary data yield maximum actual relative Gram errors $5.25008$ and $4.37703$, principal curvatures $15.7557$ and $44.0501$, and minimum actual supports $.792927$ and $.566001$. The signed opposite-ball gaps at physical radius $.946346$ are $-.997903$ and $-1.217897$. Both candidates fail the metric and thickness requirements. The hard two-jet version has measured seam residuals below $7.54\times10^{-9}$, $1.11\times10^{-7}$, $3.91\times10^{-6}$, $3.32\times10^{-6}$, $4.78\times10^{-5}$ and $.001095$ in position, radial, angular, radial-radial, radial-angular and angular-angular order.

Run 47708066110, job 146267073042, retained the three translations, the successive smooth scalar fields and both terminal world maps in artifact 16011977451, 87757771 bytes, SHA-256 `465ecb0702e3ad386af58d2a6f08df0d1018868be8483aca7e6c8cb116ca5bab`. The original registered material overlays have SHA-256 `02ed505fd86719b85f1200668be9f63a9eb4821602d9dc4520682c9ab0e15922`.

[Complete physical data transfer and verification](../scripts/r940_price_the_radial_support_of_three_complete_registered_polyhedral_caps_and_pull_the_best_scalar_onto_the_actual_terminal_material.py) · [Positive support at the earlier phase and its actual fields](R940-a-squared-radial-distance-on-the-entire-asymmetric-upper-cap-resolves-the-polar-opening-but-exposes-a-second-geometric-defect.md)

## Every thick smoothing must change the realized upper point set

Use the exact binary64 coordinates of each saved upper-material overlay. Let $r=94634/100000$, below the lower bound on the normal radius required by the fixed initial diameter. Suppose a closed $C^2$ embedded surface of reach at least $r$ comes within $\delta$ of every retained upper point. Choose a surface point $p'$ within $\delta$ of a witness $p$ and let $N$ be its unit normal. For each retained $x$, choose any surface point $x'$ within $\delta$ of it. The two open normal balls at $p'$ imply $|(x'-p')\cdot N|\le|x'-p'|^2/(2r)$. Consequently every oriented chord $d=x-p$ must obey

$$
|d\cdot N|\le b_d=\frac{(|d|+2\delta)^2}{2r}+2\delta.
$$

On each of the three charts for unoriented normal lines take $N=(1,u,v)/\sqrt{1+u^2+v^2}$ with the coordinates cyclically permuted and $(u,v)\in[-1,1]^2$. For each dyadic rectangle choose one actual chord with a fixed sign for its scalar numerator. A proof leaf verifies by exact rational arithmetic that the squared lower bound of its numerator exceeds $b_d^2$ times the upper bound of $1+u^2+v^2$. The chord bound uses an upward 120-bit rational square root. The convex hull supplied only the proposed witness. All three square covers, including every leaf and its source chord, establish the contradiction independently of that search.

| Auxiliary cap | Upper points | Witness ID | Distance lower bound | Distinct witness chords | Exact leaves |
| --- | ---: | ---: | ---: | ---: | ---: |
| Flat original | 795 | 694 | .0086934 | 8 | 57 |
| Original with height .23 | 794 | 694 | .0086603 | 8 | 57 |
| Low-curvature flat | 758 | 121 | .0107084 | 8 | 45 |

Each chart covers area exactly four. For each cap, the one-sided Hausdorff distance from its saved upper cloud to every such surface is strictly larger than the stated bound. The proof permits arbitrary rigid placement, independent changes of normal direction and unrestricted additions to the surface elsewhere. It concerns these three individual realizations. A different embedding of the underlying smooth metric could change their positions by more.

Run 47708379730, job 146268076781, retained the exact dyadic input clouds and the three normal-direction certificates in artifact 16012236979, 61901 bytes, SHA-256 `039f7adc088e45e42a8822614362975fac94282707e7133f808dbf897b3cff1d`.

[Exact direction covers and all three physical witnesses](../scripts/r940_bound_the_true_spatial_displacement_needed_to_round_three_large_terminal_positive_stadium_caps_to_the_required_normal_radius.py)
