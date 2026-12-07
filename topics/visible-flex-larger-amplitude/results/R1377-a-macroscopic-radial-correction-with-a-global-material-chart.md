# R1377 — A thick macroscopic closed radial correction with a global material chart

**Status: proved for the literal small correction specified below.** The same corrected closed movie has strong $C^2$ continuity, all-time embedding, positive image displacement, material displacement greater than $.2017D$ and all-time reach at least $.256926>.1D$. Its designed common metric is positive definite everywhere. The common-metric error and fixed-input convergence remain unfinished; the numerical metric decrease is recorded in the companion note.

## The actual world and material action

Start with the complete marked sphere movie of [R1330](R1330-an-opposite-transverse-roll-with-a-certified-thick-one-ppm-collar.md), including its actual Cartesian core, negative transverse roll, true polar disks and three moving marks. Its physical specification is c61fc5b83e06e20c0abfc3605035fc2d51c76c82d109473cd63afc4b79012aa3. Let $X(t,u)$ be a native north-shoulder chart and $\Psi(t,u)=(v,q)$ its original material chart. Denote its unchanged positive radial metric factors by $A(v),R(v)$.

The complete small-model generator is [r1330_chart_small.py](../computations/r1330_chart_small.py). Its native accepted runtime state has SHA-256 a072ec18d773031b7256904cae7b24683710f6b75d8b73a32fda868b323a96eb and design $(n_r,n_g,L,M)=(11,15,3,4)$, with 113 coefficients. Write its scalar world correction as $f(t,u)$, its two material corrections as $\eta(v,q),\zeta(v,q)$, and its two radial target corrections as $e(v)-1,k(v)-1$. The physical world is
$$
Y(t,u)=(1+f(t,u))X(t,u),
\qquad
\chi(v,q)=(v+\eta(v,q),q+\zeta(v,q)).
$$
The functions $f,\eta$ use the stated even cosine modes, and $\zeta$ uses odd sine modes. All first and last three cubic B-spline control rows vanish. Each correction and all its derivatives through order two therefore vanishes at both support endpoints, $0$ and the literal binary64 value of $.97$. Extend by zero, apply the original coordinate reflections, and keep the true caps unchanged.

On the corrected shoulder define the material movie by
$$
\widetilde F_h(v,p)
=Y\!\left(\Psi^{-1}\!\left(\chi^{-1}(v,p+h)\right)\right).
$$
Here the phase range and quarter-time labeling are exactly those of R1330. At the waist and on an open neighborhood of each cap this formula agrees to second order with the original material action. Use the original rigidly rotating marked-cap formula there. This specifies the entire connected closed sphere, not an open shoulder. The same target metric is used at every phase:
$$
\widetilde g=A(v)^2e(v)\,dv^2+R(v)^2k(v)\,dp^2
$$
on the shoulder, with the unchanged original marked-cap tensor on the true disks. The zero second jets make these definitions agree across their old seams.

## Exact control bounds and the global inverse

The source [r1330_whole_chart_bound.py](../computations/r1330_whole_chart_bound.py) reads the actual finite coefficients and knots as exact dyadic rationals. For a cubic spline with full controls $c_i$ and knots $t_i$, its derivative has controls
$$
d_i=\frac{3(c_{i+1}-c_i)}{t_{i+4}-t_{i+1}}.
$$
Both the original and derivative B-splines are nonnegative and form a partition of unity on their respective closed support intervals. For a Fourier sum $\sum_m c_{im}\cos(2mq)$ or $\sum_m c_{im}\sin(2mq)$, the absolute bound is consequently $\max_i\sum_m|c_{im}|$. One angular derivative inserts the factor $2m$. These are whole-domain bounds.

For the displayed literal state the exact rational checker gives the following outward decimal bounds:

| Whole-domain quantity | Bound |
|---|---:|
| $|\eta_v|$ | $\le .000096766933545$ |
| $|\eta_q|$ | $\le .000036221840773$ |
| $|\zeta_v|$ | $\le .000076741158110$ |
| $|\zeta_q|$ | $\le .000038065120866$ |
| $\det D\chi$ | $\ge .999865168849329$ |
| $1+f$ | $\ge .999996707001794$ |
| $e$ | $\ge 1$ |
| $k$ | $\ge .999996895157835$ |

For example the exact determinant lower bound is
$$
\frac{144060952515749969226793054029670790194961441449019750707537}
{144080379039044876927686919228552036306112013557239373627392}.
$$
It comes from $(1-a_v)(1-b_q)-a_qb_v$, where $a_v,a_q,b_v,b_q$ are the exact derivative bounds before decimal enclosure.

There is also a direct global inverse argument. For each fixed $q$, the first coordinate $s=v+\eta(v,q)$ increases strictly from 0 to 1. Solve uniquely for $v=v(s,q)$. At fixed $s$,
$$
\frac{d}{dq}\big(q+\zeta(v(s,q),q)\big)
=\frac{\det D\chi}{1+\eta_v}>0.
$$
Its lift increases by $2\pi$ over one full circle, so this second equation also has exactly one solution modulo $2\pi$. Thus $\chi$ is a global $C^2$ diffeomorphism of the whole annulus, and its zero boundary jets extend it through the original seams. The positive factors $e,k$ prove positivity of the actual target everywhere; the unchanged smooth disk charts handle the poles.

## Complete origin support and embedding

The full proof and authenticated inputs are given in [the origin-support note](../notes/2026-12-07-r1330-origin-support.md). For the actual R1330 world, including its negative transverse roll and marks,
$$
X_h\cdot\nu_h>\frac1{10}
$$
in outward unit normals. The directed source [r1330_origin_support.py](../computations/r1330_origin_support.py) checks all 308 raw radial pieces on 256 closed angle cells each and all ten signed joint pieces. The raw check used 78,848 boxes, all accepted without subdivision. The signed check used 2,942 boxes and 2,751 leaves, with depth at most one. Entirely unmodified boxes are covered by the raw result. Analytic bounds on both true disks include their centers. The root independently completed the same full check to exit0, with identical summary and signed stdout.

The radial projection $X_h/|X_h|$ is a local diffeomorphism of a compact connected sphere into $S^2$. Its image is open and closed, and it is a covering. Since $S^2$ is simply connected, it has one sheet. Thus each ray from the origin meets the surface exactly once.

A positive radial factor preserves this radial projection exactly. It follows that $Y_h=(1+f_h)X_h$ is an embedding, and composing with the global material diffeomorphism preserves embedding. Positivity, the finite $C^2$ spline definition and the preserved seams also give strong $C^2$ continuity over the entire original phase interval. This argument covers all points and all times.

## The same corrected movie has macroscopic material and positive image change

The source gives the exact global bound
$$
|f|\le 1-\frac{1180587733031322446695}{1180591620717411303424}.
$$
The complete R1330 diameter proof encloses the shoulder in the origin-centered ball of radius $2.56925/2$; its true caps have still smaller radius. Therefore the corrected world satisfies
$$
D\le 2.56925(1+\|f\|_\infty)<2.569258461.
$$
The waist values and its material clock are unchanged. The same two antipodal waist pairs used in R1311 and R1330 have unequal lengths; the triangle inequality after any ambient isometry, including a reflection, still gives
$$
\delta_{\rm mat}>.51840466>.2017D.
$$

The new shoulder is $C^{2,1}$ on the whole image: it is a product of finitely many $C^{2,1}$ pieces with matching second jets. The true caps and all three marked boundary circles are unchanged. Hence those unequal-radius circles remain exactly the failure locus of image $C^{2,1}$ regularity. Any endpoint image congruence would fix their matching individually and induce the same quarter-turn, possibly composed with reflection in the cap plane. As in R1311, it would take an unchanged point with a planar neighborhood to an unchanged cap point whose every neighborhood contains nonzero curvature. This is impossible. Compactness of orthogonal transformations and boundedness of translations then give $\delta_E>0$ for this very corrected movie.

The metric identity is a further equation. The three numerical grids in the companion note still have errors of order $.0038$, and no precision or convergence claim is inferred from the geometric theorem.

## Complete normal tube of this same corrected movie

The actual radial graph was checked separately from its parent. The full derivation and run identities are in [the radial-reach note](../notes/2026-12-07-r1330-radial-reach.md), with complete source [r1330_radial_reach.py](../computations/r1330_radial_reach.py). Exact rational Cox–de Boor recurrence expands each new spline on every intersection with each original radial piece. At a new knot the outward hull includes both one-sided third jets. Multiplying the entire original three-component Cartesian field by this scalar gives the actual new first and second fundamental forms.

For $C=3.892155$, $d=.256926$ and the original positive matrix
$$
Q=\operatorname{diag}(\texttt{0x1.398cfc3eb92fcp-2},1,1),
$$
all 308 raw radial pieces and all 256 closed angular cells passed the two positive curvature pencils and the outward support test
$$
C I\pm II>0,\qquad
(QY)\cdot\nu-d\,\nu^TQ\nu>0.
$$
The complete run used 283,332 boxes and 181,090 leaves, with maximum depth 11 and no unresolved box. Its minimum positive scalar row, in the raw piece's scaled coordinates, was $2.3769990034321447\,10^{-79}$. The sorted 308-line receipt SHA-256 is 436f5bc3be1fdf85b80d9f8d30e360fbeb0470cf7b1242505ee2a667a4fbeb24; the full summary SHA-256 is b2d3440e0060e480de9e88d39a5f5a6cb8e0b2ad65785b80f0f39da47941887a. The scalar packet for this exact physical correction is 1df5fc01bac42fd6cf541f9bae41136ad46c453427d893cd11982fbf648fb5ce.

The negative-roll splice can become active only above native $t=.992$. The correction already vanishes for $t\ge .97$, so the original strict signed-splice, true-cap and transported-marker bounds remain bounds on these exact unchanged pieces. Reflections and the actual material reparametrizations cover the complete movie.

Since $dC=.999995815530<1$, the global normal-flow theorem [R723](R723-directional-normal-flow-support-reach.md) applies to this very corrected closed sphere. It includes all mixed shoulder, opposite-side, cap and marked-patch pairs. Hence
$$
\inf_h\operatorname{reach}(\widetilde F_h(M))
\ge .256926>\frac{D}{10}.
$$
Together with the previous sections, the geometric conditions are now paid on a single literal corrected movie. The target tensor positivity and the remaining numerical Gram error refer to that same movie.

## Reproduction

The complete 17 authenticated parent files are restored by larger_r1330_verified_inputs.py; their original regeneration workflow and source chain remain public. The independent six-jet generator, small correction solver, exact analytic-profile audit, global chart checker, origin-support driver and radial normal-tube driver are all complete source files. The companion note gives the deterministic zero-state solve and three-grid commands. The workflow visible-larger-6b811939-r1330-chart.yml performs that calculation and the whole origin-support and corrected-graph normal-tube proofs, and retains its actual coefficient states only as runtime artifacts. A public replay reports its own literal state identities and must pass the exact checks on those words.


## Actual complete public replay

Run [47752715523](https://github.com/Rogerhu12/math-research-public/actions/runs/47752715523), job **146409014310**, completed successfully at 2026-12-07 04:59 UTC from commit **15c1c6ad493be50738304c8eb8ff91224a6e3594**. The workflow actually pulled and read **3459c1c600daa6cce39393b446e11580636f9c44**; the immediate root, topic and definition README differences were empty.

The complete zero-correction solve reproduced the identical literal state **a072ec18d773031b7256904cae7b24683710f6b75d8b73a32fda868b323a96eb**. All 17 authenticated parents were restored, the three independent grids and original analytic profiles were regenerated, and the exact chart checker returned the same whole-domain determinant and positivity bounds. The actual corrected Gram peaks on the third, base and test grids were respectively **.0038071020624884655**, **.003806235162074012** and **.003801178119123505**.

The recreated original body and material packets were exactly d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1 and 03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e. The full origin-support run returned 78,848 raw boxes plus 2,942 signed boxes with the same positive minima. The new radial correction packet was exactly **1df5fc01bac42fd6cf541f9bae41136ad46c453427d893cd11982fbf648fb5ce**. Its entire normal-tube calculation returned **308 pieces, 256 angle cells, 283,332 tested boxes, 181,090 accepted leaves, maximum depth 11**, with minimum scaled positive row **2.3769990034321447e-79**, $C=3.892155$ and $d=.256926$. The exact diameter comparison returned true.

Thus the public return proves the theorem for precisely the same coefficient word as above. The complete job's scientific log was read; it has no unresolved piece. Actions reports artifact **16030906875**, 41,791,478 bytes, ZIP digest **01c470f825dd43a9bd8afaa94fc602c2ca8495553efcb56c80a16d92f15ac12a**. The runtime contains the reconstructed states, packets and receipts; none is added as repository data. The whole-movie common-metric precision remains the unfinished equation.
