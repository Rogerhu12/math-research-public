# R1504 — continuous-time distortion floors for the exact R1475 endpoints in finite spatial coordinates

Fix any shooting root of R1475 in $[1317272177890,1317272177905]/10^{13}$, and any $m\in[1.0002,1.00041]$, including the root selected by equality of total mean curvature. Use the original analytic pair $F_+,F_-$ with $M=\operatorname{diag}(1,m,1)$, amplitude $21/10$ and skew vector $(.03,.042,.025)$. For $d=2,3,4$, let $V_d$ be the real span of all six Cartesian endpoint functions and all degree-at-most-$d$ polynomials restricted to the unit material sphere. Suppose each of the three coordinates of a continuous movie takes values in $V_d$, and its first and last states are $F_+,F_-$ up to separate rigid registrations. Time dependence and translations are free.

For any positive common metric $g$, at some time and material point the largest absolute metric-difference entry in a $g$-orthonormal basis exceeds the threshold in the last column. Each row also gives the stronger operator bounds.

$d$|Independent scalar functions modulo constants|Relative to $I_+$, operator ppm|Relative to an arbitrary common $g$, operator ppm|Largest of the three $g$-orthonormal entries, ppm
-:|-:|-:|-:|-:
2|13|444.4009|222.1511|111.07556
3|20|183.7923|91.88772|45.94386
4|29|122.8581|61.42529|30.71264

**Material-coordinate argument.** Use the six endpoint functions and monomials $x^iy^jz^k$, $k\in\{0,1\}$, $i+j+k\le d$. Omit constants and $z$, since the sum of the two third endpoint coordinates is $2Hz$. The span is independent of $m$. Indeed the six coordinates are obtained from the six functions in $X,Y$ by a constant invertible matrix for every $m>0$. Take a basis row vector $\psi$ whose first three entries are exactly the coordinates of $F_+(m)$. The remaining columns are dyadic real combinations of the basis at a fixed reference $m$. The derivative bound below certifies independence modulo constants. Any scalar dependence $k$ would give a nonzero matrix $kv^T$ in the nullspace of the derivative in the symmetric slice. Choose $v$ to be the first three entries of $k$, or any nonzero vector when those entries vanish.

Write the position as $\psi C$ up to a constant translation, and $C_0=[I_3;0]$ at the start. Minimize $r=\|CO-C_0\|_F$ over $O\in O(3)$. The optimizing difference $W=CO-C_0$ has a symmetric upper $3\times3$ block by the orthogonal Procrustes formula. The independent entries $x$ obey $\|x\|\ge r/\sqrt2$. The minimized distance $r$ depends continuously on the movie, including points with several optimizers. The two antipodal waist labels have an endpoint chord-length difference exceeding .61752 by R1475. By Cauchy–Schwarz the final $r$ is at least $.61752/\|\psi(p)-\psi(q)\|$.

At 256 material points evaluate the derivative rows $u,v$ of $\psi$ in an orthonormal round frame. Stack the three $uu,uv,vv$ entries of the metric difference. Its linear term is $Jx$. The quadratic term has Euclidean norm at most $Qr^2$, with
$$
Q^2=\sum_p(\|u\|^4+\|u\|^2\|v\|^2+\|v\|^4).
$$
Use only the first three columns to define $Q_0$ by the same sum. A relative operator error $e$ against $I_+$ bounds the stacked norm by $Q_0 e$. A verified left inverse gives $\|Jx\|\ge\sigma\|x\|$. Thus on a sphere of coefficient radius $r$,
$$
Q_0 e\ge (\sigma/1.415)r-Qr^2.
$$
Choose $r$ as the smaller of half the final lower radius and $\sigma/(2\cdot1.415Q)$. Continuity forces a crossing, irrespective of the intermediate positions or differentiability in time. If every state is within operator $\epsilon$ of a common $g$, comparison through $g$ gives $e\le2\epsilon/(1-\epsilon)$. The resulting floor on $\epsilon$ is $e/(2+e)$. The largest absolute entry in any $g$-orthonormal material frame is at least half the operator norm.

**Directed computation.** There are 16 rational latitude levels (eight in each hemisphere), four quadrants with four rational half-angle points each, and two additional antipodal waist points for the chord. Run the original 162-bit regular-mode Taylor recursion on all 337 cells at order 42, with the entire shooting bracket in both the radial polynomial and the ODE. Restore the true global $X,Y$ and their first round derivatives, including the hemisphere and angular signs. The largest basis-input interval width is below $8.55\cdot10^{-10}$. The first three spatial functions vary with $m$; the complementary functions stay fixed at the midpoint of its bracket. Compute a dyadic 34-bit matrix $J_0$ with a rigorous bound for the full matrix error. A 36-bit left-inverse candidate $L$ is tested by exact integer products using row and column sums. Only the proved inequalities $\|I-LJ\|<1$ and $\|L\|$ enter the lower bound $\sigma=(1-\|I-LJ\|)/\|L\|$.

Every spatial degree accepted the entire $m$ interval in one leaf, with zero unresolved subintervals. At degree four the 768-by-84 derivative has verified left-inverse error below .003632, $\sigma>4.0100132$, $Q<757.099$, $Q_0<21.58551$, final radius $>.1398447$ and crossing radius $>.00187157$. The displayed lower bounds were rounded down. The fixed finite endpoint word has a separate independent computation giving slightly different lower bounds. The original R1475 space of smooth immersions permits spatial functions beyond $V_4$.

The [analytic source and proof](../scripts/r1504/true-r1475-whole-shooting-and-mean-bracket-collar-source.json) and [complete outward-rounded receipt](../notes/2026-12-09-three-exact-r1475-position-space-collars.json) preserve the entire original analytic budget, run48349271338/job148464947766. The [rational finite-word source and general lemma](../scripts/r1504/finite-r1475-position-space-source-and-procrustes-lemma.json) and its [independent full receipt](../notes/2026-12-09-three-finite-r1475-position-space-collars.json) preserve the preceding separate original, run48347938996/job148460139257. All three degrees completed in both runs.

## Precise normalization, verification and remaining freedom

The entry bound is expressed in a common-g ORTHONORMAL frame. It is not silently transferred to an arbitrary material chart by dividing each unscaled coordinate entry by a chosen coordinate value. Such a transfer needs the actual chart normalization or conditioning. In the stated intrinsic norm, all three exact-analytic degrees require more than1ppm, irrespective of the chosen common metric and irrespective of temporal basis, differentiability in time, intermediate immersion or rigid registration.

The complete finite-word calculation is a separate result. Its three arbitrary-common-g entry floors are111.55878,46.22938,30.93860ppm; its endpoint metric is the first form of that exact binary input, not the true analytic R1475 metric. Its independent inverse residuals are below1.1e-8. The analytic computation instead accounts for the complete root and m intervals; its larger interval inverse errors remain below.003632. No finite-word geometry or favorable numerical singular value is transferred between these inputs.

Root reviewed both complete sources, both complete receipts, the explicit symmetric-slice column construction, the rational square-root enclosures, the integer inverse-error test, the O(3) quotient and the comparison of the two metric normalizations. The down-rounded integer entries for the true degree2/3/4 entry bounds in units10^-18 are111075567807944,45943864264286,30712648320906. All three whole m boxes were accepted with zero unknown. The256 evaluation points suffice for a lower obstruction: a small error everywhere would also have to hold at those exact material points. They are not used as evidence for an upper bound over unsampled material.

This is a restriction on these three specified spatial dictionaries. The earlier full L16 field, later spherical compact-support position fields, altered material registrations beyond a single ambient rigid map, and new mothers remain outside it. In particular, it does not prove rigidity of the original R1475 surface or invalidate its same-metric thick endpoints. No positive-K sign obstruction from the DIFFERENT R1501 boosts is used.

The finite job actually pulled at2026-12-09T16:21:23.733525449Z and read a4187ba3e5dcaf51a0fdf00da75e9990e29b4c4e; the true analytic job pulled at2026-12-09T16:27:39.203821091Z and read82a6c5a936a18586bdc12999f8af64cdf0905f95. Both complete receipts record unchanged root, topic and sister README identities and their actual prior comparison heads. The numerical left-inverse arrays are proposals checked by exact integer products; regenerable arrays are retained only as Actions artifacts.
