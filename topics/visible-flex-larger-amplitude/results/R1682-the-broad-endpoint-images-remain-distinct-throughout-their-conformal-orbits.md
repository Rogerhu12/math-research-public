# The broad torus endpoints remain different throughout their ambient conformal orbits

**Status: the endpoint Willmore bounds, the image separation and the explicit-chart test are proved within the stated scope. The redesigned full-metric movies in the numerical record are finite trials.**

Let $Y_0,Y_1$ be the two actual endpoint surfaces from [R1640](R1640-one-marked-conformal-class-for-the-whole-broad-torus-motion.md). Their material meridian is unchanged and the centerline is multiplied by $1+u$. The initial speed correction is zero. The terminal speed is the exact root from R1640, contained in the full interval $[.094,.1045]$ by [R1646](R1646-a-narrow-speed-and-area-enclosure-for-the-common-conformal-motion.md). Uniform scaling of either full surface is allowed. For $H=(k_1+k_2)/2$ put $W(Y)=\int_Y H^2\,dA$. On these actual physical inputs,
$$
 52.31878<W(Y_0)<53.71865,\qquad
 48.64728<W(Y_1)<51.09666,\qquad
 W(Y_0)-W(Y_1)>1.22212 .
$$
The last inequality uses the unrounded directed bounds below.

Consequently no two independent ambient Möbius changes of these endpoints, with poles off the surfaces, can produce congruent images. This includes every pair of admissible Euclidean similarities, reflected orientations and material registrations. In the subclass with equal area and both reaches at least one tenth of the **new initial** diameter, the Hausdorff image distance modulo all Euclidean isometries has a positive lower bound as a fraction of that diameter, uniformly over the whole subclass. It is nonempty by [R1644](R1644-the-entire-marked-conformal-broad-torus-has-the-required-normal-tube.md).

## Directed integration of the physical curvature

On a quarter longitude $q\in[0,\pi/2]$ and either complete half-meridian $r\in[0,1]$, compute true first and second jets of $Y$ with the same physical interval evaluation as R1644. Write $Z=Y_r\times Y_q$ and $\omega=|Z|$. In each box take a fixed binary scalar $t$ and use the two tangent vectors $Y_r,Y_q-tY_r$. Write $a,b,c$ for their Gram entries and $l,m,n$ for their corresponding second derivatives dotted against $Z$. For the congruence on the second tensor the entries are
$$
 l=Z\cdot Y_{rr},\quad m=Z\cdot(Y_{rq}-tY_{rr}),\quad
 n=Z\cdot(Y_{qq}-2tY_{rq}+t^2Y_{rr}).
$$
The congruence has determinant one and hence $ac-b^2=\omega^2$. Both actual integrands are therefore
$$
 H^2\,dA=\frac{(lc-2mb+na)^2}{4\omega^5}\,dr\,dq,\qquad
 K\,dA=\frac{ln-m^2}{\omega^3}\,dr\,dq .
$$
The divided denominators had strictly positive finite interval lower endpoints on every integrated panel.

Use 4096 equally spaced closed panels on one quarter in $q$ and 8192 closed panels on each complete half-meridian. The shifted center changes $Y_q$ by $uT$ and $Y_{qq}$ by $u\kappa N_{\rm Frenet}$. Replacing the true center tangent coefficient by $1+u$ before forming the differentiated moving-frame formula gives both changes, as in R1644. The angular root enclosure is the applicable endpoint of the certified R1607 root table. All profile derivatives, signed forward and backward prefix integrals, transition panels and quarter symmetries retain their original R1644 formulas. The present producer changes the observable from matrix positivity to the two displayed densities and the actual area element.

Average the interval endpoints of each radial density over the equal radial panels. For any binary64 addition order a valid absolute allowance for this average is $16n2^{-52}(1+\max_i\max(|a_i|,|b_i|))$, where $[a_i,b_i]$ are the individual interval endpoints and $n=8192$. This exceeds the standard accumulated roundoff bound for at most $n-1$ additions and the final dyadic scaling on the finite arrays here. The implementation also rounds each returned endpoint outwards. Sum the four quarter-longitude shards with Arb bounds, including the angular factor $4\pi/(2\cdot4096)$. The unchanged quarter action makes this the integral on the complete torus. The terminal longitude calculation is repeated over four disjoint-interior, meeting-endpoint subintervals of the certified speed interval; each speed enclosure is outward enlarged by the R1644 constructor.

| Endpoint and terminal speed class | Lower $W$ | Upper $W$ | Enclosure of $\int K\,dA$ | Enclosure of area before normalization |
| --- | ---: | ---: | ---: | ---: |
| Initial | 52.31878464 | 53.71864630 | $[-.51619,.51786]$ | $[24.84740,24.89081]$ |
| Terminal, first | 48.64728804 | 50.93594976 | $[-.75921,.76119]$ | $[23.96188,24.04657]$ |
| Terminal, second | 48.70163820 | 50.98940497 | $[-.75768,.75966]$ | $[24.00290,24.08761]$ |
| Terminal, third | 48.75609467 | 51.04297365 | $[-.75616,.75814]$ | $[24.04392,24.12865]$ |
| Terminal, fourth | 48.81065658 | 51.09665485 | $[-.75465,.75662]$ | $[24.08494,24.16970]$ |

Each row includes zero in its signed Gaussian integral, as required by Gauss–Bonnet for a torus. The direct inequalities on $W$ are the certificate. Each individual job's scalar interval and original archive are identified in the [quadrature and hard-wall record](../notes/2026-12-10-r1682-endpoint-curvature-and-hard-material-walls.md).

## Consequences for all new representatives

For an ambient conformal length factor $1/Q$, transport the unit normal by the orthogonal part of the differential. The pointwise signed normal-curvature transformation in [R1681](R1681-the-full-ambient-conformal-orbit-of-the-marked-broad-torus.md) gives $k_i'=Q k_i+\nabla Q\cdot n$ and $dA'=Q^{-2}dA$. It follows that $(H'^2-K')dA'=(H^2-K)dA$. The integral of $K$ is zero on each embedded closed torus. Thus $W$ survives every such transformation, including a reflection and uniform rescaling. A Euclidean congruence of compact images would preserve this integral, contradicting the separated intervals. Compactness of $O(3)$ and boundedness of any translations in a sequence with bounded Hausdorff distances imply positive Hausdorff distance modulo Euclidean isometries for each fixed pair.

Here are the uniformity details when diameter, reach and area are part of the comparison. For a fixed compact embedded $C^2$ torus, consider inversions with poles $o_j$ approaching it. Pass to a subsequence and let $p_j$ be a closest point with distance $d_j\to0$, so $o_j=X(p_j)\pm d_j n(p_j)$. In a fixed-radius tangent graph at $p_j$ the height is $O(|u|^2)$ with uniform derivative bounds. Under the material substitution $u=d_j v$, the surfaces
$$
 d_j\,\frac{X-o_j}{|X-o_j|^2}
$$
converge on bounded $v$ to the inversion of the plane at unit distance, a round sphere of diameter one with a limiting point at the origin. Points with $|X-X(p_j)|>L d_j$ map into the ball of radius $1/(L-1)$, proving convergence of the whole images in Hausdorff distance, up to a rigid rotation. Their areas converge to $\pi$. On bounded $v$ the rescaled area density tends to $(1+|v|^2)^{-2}dv$; its plane integral is $\pi$. In the local graph outside $L d_j$ the remaining mass is at most $C\int_{L d_j}^{r_0} d_j^2 s^{-3}\,ds\le C'/L^2$, and the part beyond the graph contributes $O(d_j^2)$.

An embedded torus of a uniformly positive reach cannot converge in Hausdorff distance to a round sphere of positive radius while retaining that reach. Indeed, if compact sets $A,B$ have Hausdorff distance smaller than both reaches, nearest-point maps in the two directions are homotopy inverses. On $A$ the homotopy is $x\mapsto p_A((1-t)x+t p_B(x))$, and the analogous formula applies on $B$. The connecting segments remain in the respective unique-projection neighborhoods. A torus and a sphere have different first homology.

Normalize the initial diameter to one. If its poles approached the original torus, diameter normalization would give the excluded spherical limit while its reach was at least $.1$. After choosing a rigid gauge the initial family of allowed representatives is consequently precompact with poles off the surface, including infinity as the ordinary similarity. Its areas have a finite positive range. The terminal representatives have the same areas. If their poles approached their original surface, the preceding area and diameter limits would give a sphere of finite positive radius after the required scaling, again contradicting reach at least $.1$. All endpoint transformations can now be restricted to compact subsets of the pole parameter space away from the corresponding torus. The physical maps depend continuously there after centering and scaling. Limits remain admissible for the lower reach inequality, for example by continuity of the directed chord inequalities on distinct pairs. A zero infimum of the relative image distance would force a congruent limiting pair, which the Willmore gap forbids.

Continuity of $W$ in spatial $C^2$ on immersions with a positive rank margin preserves a strict gap also on sufficiently close smooth endpoint approximations. In particular the smooth common-modulus broad source in the degree construction of R1681 can be chosen with different endpoint energies. Every regular-value connecting path supplied there has positive image separation and positive uniform reach, while keeping three full normalized material moments and the modulus. The unrestricted continuation does not provide the target reach fraction, material amplitude, or full common metric.

## An explicit chart for testing or designing both complete first forms

An alternative implementation can avoid certification of the exact harmonic coordinates. Choose two explicit smooth maps $J_i$ of the material torus with the identity periods and positive determinant everywhere. Each is a degree-one covering and hence a diffeomorphism. In their coordinates write $\widetilde\gamma_i=\sqrt{\det\widetilde g_i}$ for the actual area densities. For a chosen flat determinant-one matrix $G$, suppose
$$
 (1-\eta_i)\widetilde\gamma_i G\ \le\ \widetilde g_i\ \le\
 (1+\eta_i)\widetilde\gamma_i G,\qquad 0\le\eta_i<1.
$$
The same inequalities hold after every allowed physical conformal change, replacing $\widetilde\gamma_i$ by $\widetilde\gamma_i/Q_i^2$. If the true changed forms admit any re-registration with operator error $e$, the two surrogate scalar forms admit that same registration with lower factor $(1-e)(1-\eta_0)/(1+\eta_1)$ and upper factor $(1+e)(1+\eta_0)/(1-\eta_1)$. Apply the arbitrary-marking estimate of R1681 with the larger of the two resulting one-sided errors. Every ingredient now refers to the explicit material maps and actual physical jets.

For instance let $Z_i=(1,X_i^1,X_i^2,X_i^3,|X_i|^2)$ in original material coordinates $p$, let $D_i(p)$ denote the original physical area density and let $j_i=\det DJ_i$. The Fourier coefficients of the five surrogate half-density columns at any retained lattice mode $k$ are given directly by
$$
 \widehat f_i(k)=\int Z_i(p)\,
    \frac{j_i(p)^{3/2}}{\sqrt{D_i(p)}}\,
    e^{-2\pi i k\cdot J_i(p)}\,dp .
$$
Change of variables in the flat square proves the formula, and the full column Gram uses $Z_i^T Z_i\, j_i^2/D_i$ in the original material integral (with the outer-product convention for the five columns). Whiten the columns. For a given allowed integer marking and shift, restrict their difference to any finite set of Fourier modes, using the corresponding transported indices and phases on the second surface. If $\sigma$ is the smallest singular value of this finite concatenated difference matrix, Parseval gives a full difference norm at least $\sigma\sqrt{M_0^2+M_1^2}$ for coefficient norms $M_i$. The R1681 small-distortion bound therefore requires $\sigma\le\sqrt{b^2+\ell^2}$. This lower test has no Fourier-tail payment. Choosing an explicit map or estimating the coefficients numerically does not itself verify the continuum metric inequalities.

The three new physical normal-field inputs in the record optimized the actual developed Gram, initial diameter, focal constraints and both directed normal-chord signs using one continuous position definition. Their 17-frame checks found material chord ratios above $.205$ and sampled tube ratios between $.0929$ and $.0937$. The maximum Gram errors remained between $.623$ and $.785$. The geometry and the constant-area representative class proved above leave the full common metric as a separate requirement.
