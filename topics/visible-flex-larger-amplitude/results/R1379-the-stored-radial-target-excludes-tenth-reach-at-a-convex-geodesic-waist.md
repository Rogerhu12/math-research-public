# R1379. The stored R1330 and Fourier84 radial targets exclude tenth-diameter reach at every convex planar geodesic waist

Status: proved

Take the radial metric $g=A(v)^2dv^2+r(v)^2dq^2$ of the authentic R1330 material packet with SHA-256 $03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e$. The angular period is $2\pi$. Already on $0\le v\le1/40$, any exact $C^2$ isometric immersion with an embedded convex planar geodesic waist at $v=0$ has curvature too large to belong to a closed embedded surface of reach at least one tenth its diameter. The same conclusion holds for the changed target of the public Fourier84 state identified below. Both exclusions allow every convex geodesic waist with the specified material perimeter.

## Full-circle curvature budget

Write $ds=A\,dv$ and let $n,m,\ell$ be the orthonormal angular, mixed and meridian second-form entries for a continuous choice of normal. The full-circle Codazzi identity of [R1112](R1112-an-exact-spatial-turn-budget-separates-intrinsic-reserve-from-angular-and-mixed-curvature-costs.md) gives $(r\langle n\rangle)_s=r_s\langle\ell\rangle$, where the average uses the material angle. Its integrated form applies at $C^2$ regularity. At the convex planar geodesic waist, $|n|$ is the absolute curvature of the arclength-parametrized plane curve, including the value zero on any straight arc. The total absolute curvature is $2\pi$. The triangle inequality therefore gives $|r(0)\langle n(0)\rangle|\le1$. Consequently a bound $|\mathrm{II}|_{\rm op}\le C$ implies $|r(v)\langle n(v)\rangle|\le1+C\,\mathrm{TV}_{[0,v]}(r)$. On a material circle of positive $K$, definiteness gives a constant sign of $n$ around the circle and $|n|\ge K/C$ by Gauss. Hence a necessary condition is
$$
 r(v)K(v)\le C\big(1+C\,\mathrm{TV}_{[0,v]}(r)\big).
$$

The [rational packet verifier](../computations/r1330_radial_codazzi_budget.py) checks
$$
 r(0)>.85,\qquad r(1/40)>.85,\qquad K(1/40)>10,\qquad
 \mathrm{TV}_{[0,1/40]}(r)<1/20 .
$$
The convex waist has perimeter $2\pi r(0)$. The planar Cauchy perimeter formula bounds this by $\pi D$, so $D>1.7$. If the reach were at least $D/10$, both absolute principal curvatures would be bounded by $10/D<6$. The displayed necessary inequality at $v=1/40$ would give $8.5<rK\le6(1+6/20)=7.8$.

## Input and verification scope

The code hashes the uncompressed material packet, reads the 129 archived reference pieces and interprets each directed binary64 pair as exact dyadic endpoints. A piece uses local $z=(v-l)/w$, radius power polynomial $R(z)$ and meridian speed $A(z)$. For the selected station it encloses
$$
 K=\frac{R_z A_z - R_{zz} A}{w^2 R A^3}
$$
on every possibly adjacent cell. A piece with $R(z)=\sum c_i z^i$ contributes at most $\sum_{i>0}|c_i|$ to radial total variation on $0\le z\le1$, including any truncated piece. The polar replacement of [R1324](R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md) begins at $v=1993/2000$, well past this strip. The two signed physical rolls of R1330 do not alter the radial input here. The material packet is included in the public cold regeneration of [R1377](R1377-a-macroscopic-radial-correction-with-a-global-material-chart.md).

## The Fourier84 radial metric

For the public Fourier84 movie, write its radial target in its own material coordinates as $\widehat g=A^2 e\,dv^2+R^2 k\,dq^2$, where $R$ and $A$ are the same authenticated packet polynomials. The recorded B-splines $e$ and $k$ each have constant term one and 22 free coefficients. Both equal one to first order at the waist. The physical evaluator of [the chart driver](../computations/r1330_fourier_gauge.py) uses the packet profiles at the new material latitude. Its changed radius is $\widehat r=R\sqrt{k}$ and its meridian arclength derivative is $\widehat s_v=A\sqrt e$.

The [Fourier84 verifier](../computations/r1330_fourier84_codazzi.py) checks the physical payload and reads the 44 actual coefficients. It reproduces the driver's binary64 knot recipe, includes both exact dyadic and rounded products with the coefficient scale, and evaluates the two spline jets by rational de Boor recursion. It computes $\widehat K=-(\widehat r_{vv}/\widehat r-(\widehat r_v/\widehat r)(\widehat s_{vv}/\widehat s_v))/\widehat s_v^2$. Square roots are enclosed by integer square roots of scaled rationals. If $T_R$ bounds the radial variation of the original pieces and $T_k$ bounds the variation of the spline multiplier, then
$
 \mathrm{TV}(\widehat r)\le\sqrt{k_{\max}}\,T_R+\frac{R_{\max}}{2\sqrt{k_{\min}}}T_k .
$
The derivative-control hull on each intersecting spline interval bounds its contribution to $T_k$. At $v=1/40$ the verifier gives $\widehat r>.86003$, $\widehat K>9.93789$ and $\mathrm{TV}(\widehat r)<.01332$. The same waist perimeter gives $C\le5/r(0)<5.82064$. The exact rational lower bound for $\widehat r\widehat K-C(1+C\,\mathrm{TV}(\widehat r))$ exceeds $2.2750$.

## Reproduction

The original-profile replay used all 129 packet pieces and six pieces for the stated TV bound. The displayed values were $r(0)=.85901254465\ldots$, $r(1/40)=.86045996231\ldots$, $K(1/40)=10.49266228387\ldots$, and an upper TV bound of $.01185420046$. [The public Fourier84 run](https://github.com/Rogerhu12/math-research-public/actions/runs/47762484991) produced artifact 16034676663, ZIP SHA-256 `b623809e3ed0efdba09d13ce8cc68715461b8f93dafcc8b6edf0410f77725174`. Its word `state.npz` has SHA-256 `2c26c870c0c7b3595d970585dc561ee33687ec1c65482bb053aa1d4679894e8a`, with physical payload `fcd10e4ba9b5a833e5be0ecb7550d67eab7116ddbb3c4a84d7362f0c9800ade1`. The separate verifiers' complete stdout SHA-256 values were `e57a3271d359b4537388f24225431a51fd7486de1bf7144155a67f2f8a2bc691` (original) and `f98b77057e4921204442bfd2ddcc2284901770dac37ddc71ecdce80b027b4f35` (Fourier84). The directory-external workflow visible-larger-6b811939-r1330-codazzi.yml restores both authenticated public parents and runs the two complete kernels; its public return is recorded only after completion. Run each against the raw or gzip-compressed 03eed material packet, passing its path first, then additionally `state.npz --require-obstruction` for the second verifier.

The [small-core lapse test](../../visible-flex-new-mechanism/results/R938-the-outer-positive-latitude-excludes-the-frozen-small-core-clock-and-admits-a-convex-lapse-repair.md) already gives this necessary inequality, and the [two-ended test](../../visible-flex-new-mechanism/results/R938-the-phase-cleared-wide-radial-lapse-exceeds-the-two-ended-codazzi-mean-bound-on-a-positive-latitude.md) uses the corresponding bound from both rims on another annulus. The new evaluations concern two fully specified R1330 radial targets and their true early material latitude. The [earlier retained-waist obstruction](R1305-the-frozen-wide-metric-and-its-retained-geodesic-waist-exclude-tenth-diameter-reach.md) used a different fixed metric and a point on its specified waist. The altered target used by R1377 and further radial-profile designs each require their own evaluation. The result gives no quantitative lower bound for a $C^0$ error in the first form.

## Completed public replay, 2026-12-07

[Run 47766210073](https://github.com/Rogerhu12/math-research-public/actions/runs/47766210073), job 146451864544, completed successfully at 06:45:27 UTC. The actual checkout/pull read commit was `249dee3852a8aee2e1f99e796bfba9d131044e36`; the root, topic and definition README differences were all empty. Both authenticated parent ZIPs were restored, and both full kernels ran under Python 3.12.16 and NumPy 2.3.5. Their complete numerical stdout agreed with the original-profile and Fourier84 values above, including the strict Fourier84 gap greater than 2.2750. The complete decoded scientific log and uploader result were read.

The runtime artifact is `r1330-original-radial-codazzi-budget`, ID 16034999553, 1,984 bytes, ZIP SHA-256 `e250156829299ca2987672d31be28627b404eb65be59357fa50cefe5c74d331c`. These are the actual public return and its archive identity; no local ZIP download during the host outage is asserted. The two original complete sources and all independent input bindings remain in Git. This replay confirms the two stated necessary-condition contradictions; it does not exclude other radial inputs or imply a metric-error lower bound.
