# The whole northern cap with an Airy-weighted actual collar potential

At the same R556 P3/alpha solution, replace the northern scalar radial estimate by the actual positive collar of inward length .003. The remaining complete-cap terms are unchanged. Both raw/designed graphs, the northern adjoint, both exterior orientations and every intermediate angular and Sturm order remain present.

[Q160 source](2026-12-07-e68bc6c3-R557-weighted-langer-continuation.mjs) gives the following strict whole-cap upper bounds. H denotes 2^50 in the last two columns.

| J | South whole | North whole | South H,J block | North H,J block |
|---:|---:|---:|---:|---:|
| 32768 | 5.229677386 | 391.409286936 | .025565249199 | .373353747726 |
| 65536 | 2.011519392 | 15.432635722 | .015324260263 | .074965654590 |
| 131072 | .951511501 | 2.090074901 | .010551850483 | .023725813157 |
| 262144 | .533650334 | 1.084663125 | .008161631961 | .017711680939 |
| 524288 | .339366275 | .668422048 | .006764801208 | .014895852898 |
| 1048576 | .234149708 | .463333848 | .005828189007 | .012899861201 |

These improve the [higher finite-Sturm columns](2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.md). The large 32768 northern row is retained honestly. These prices belong to P3, not the different R571 P15 point.

## Exact weighted variational comparison

Retain the exact R525 Langer variable x, p=x', lambda=nu^(2/3), P(x)=Ai(lambda x)/Ai(0). On the entire chosen collar,
\[
 Z_{xx}=(\nu^2 x+Q(x))Z,\qquad
 D_0=p(0)D_Z+\kappa_2/(5\kappa_1).
\]
The genuine continuation beyond its end A to the old positive endpoint is kept. Its transformed terminal Robin coefficient is bounded below by -R and above by the Dirichlet limit.

Let V_- bound max(-Q,0), and put
\[
 \alpha=1-2R/\lambda-V_-/\lambda^2.
\]
For lambda A>=1 and alpha>0, the same exact zero-entrance energy as [R525](../results/R525-the-whole-radial-impedance-to-airy-comparison.md) is at least alpha times the Airy energy, which dominates lambda^2 times the squared L2 norm. No bound on the positive part of Q is needed for this coercivity.

Define
\[
 I_1\ge\int_0^A |Q|P^2\,dx,\qquad
 I_2\ge\int_0^A Q^2P^2\,dx.
\]
Use the positive 32-term lower polynomials S,D=S' from R525 at X=lambda A_lower, and set b=lambda/S+R/D. Testing on P and minimizing the complete quadratic form gives
\[
 |D_Z-r_A\lambda|
 \le I_1+\frac bD+
 \frac{\left(\sqrt{I_2}/\lambda+
                   b\sqrt{2/\lambda}\right)^2}{\alpha}. \tag{1}
\]
Indeed the interior residual is bounded by
\(\sqrt{I_2}\|v\|_2\le\sqrt{I_2}E_0[v]^{1/2}/\lambda\);
the exact far-end residual costs b sqrt(2/lambda). The trial energy difference costs I1+b/D. For the upper Dirichlet comparison the exact Airy trial lies between zero and P, so the same I1 suffices. This retains the unknown far impedance and all of Q, rather than attaching a wider width to the old uniform potential bound.

## Actual coefficient enclosure through .003

All inputs are the same original metric data, R556 moving-root brackets and full amplitude interval as the preceding wider-collar proof. The existing metric oracle includes every flat-switch derivative through order eight. No floating-point determinant or new physical-field cache is involved.

Start at t0=.0005. With k=t kappa, the identity
\[
 \frac{\kappa^{(j)}(t)}{j!}
   =(j+1)\int_0^1 r^j
      \frac{k^{(j+1)}(rt)}{(j+1)!}\,dr
\]
bounds each normalized kappa jet by the hull of the next k jet. For the square root g=sqrt(kappa), use its first six Taylor coefficients at the true root and a closed bound for the sixth derivative on [0,t0]. The latter is assembled from 64 closed cells with the actual shifted root interval. Integrating the Taylor formula gives a directed enclosure of
\[
 {\cal A}(t_0)=\int_0^{t_0}\sqrt{k(t)}dt
 =t_0^{3/2}\sum_{j=0}^{6}
       \frac{2g_j t_0^j}{2j+3},
\]
where the j=6 coefficient is an interval remainder; the other coefficients are root jets. The exact identity x=(3A/2)^(2/3) then determines the initial Langer coordinate. The known whole bound |Q|<67.316871 holds before t0.

On [t0,.003], use 1280 closed time cells. At a cell midpoint use normalized Taylor coefficients of sqrt(k) through degree five; bound the sixth coefficient on the whole cell. Integrate the even coefficients with exact weights 2 h^(j+1)/(j+1), including the sixth remainder. The accumulated action encloses every intermediate x. All operations include the actual root shift and amplitude endpoints; any flat gate is subdivided until its complete jet is enclosed. Positivity of k is checked on every cell.

Away from zero the exact identity
\[
 Q=\frac{xk''}{4k^2}
       -\frac{5x(k')^2}{16k^3}
       +\frac{5}{16x^2} \tag{2}
\]
follows from p=sqrt(k/x). It avoids estimating each large higher derivative of the Langer coordinate over the whole collar. Apply (2) to each closed cell with its enclosed x. Also calculate
\[
 p'=\frac p2\left(\frac{k'}k-\frac px\right),\qquad
 R\ge \max(p',0)/(2p^2)
\]
at the end. The resulting strict enclosures are
\[
 .0006588402502464<x(t_0)<.0006588402608434,\qquad
 .0053484758319164<A<.0053484830558131,
\]
\[
 \sup\max(-Q,0)<437557.928,\qquad R=0.
\]
The last equality is a proved nonpositive upper bound on p' in the final cell. The actual original positive continuation has nonnegative untransformed impedance, so it indeed supplies a nonnegative transformed lower Robin bound.

For each cell store only during evaluation its lower x_i, upper endpoint x_{i+1}, and absolute bound V_i. With Delta_i=x_{i+1,upper}-x_{i,lower}, positivity and monotonicity of the Airy solution give
\[
 I_1=\frac{9V_0}{16\lambda}
       +\sum_i\frac{V_i\Delta_i}{D(\lambda x_{i,lower})^2},\qquad
 I_2=\frac{9V_0^2}{16\lambda}
       +\sum_i\frac{V_i^2\Delta_i}{D(\lambda x_{i,lower})^2}. \tag{3}
\]
Here V0=67.316871. The first summands overestimate the whole Airy integral before t0; any additional overcount is harmless. The intervals enclose the images of all true cells even when their displayed endpoints overlap.

## Every spectral parameter and the complete angular operator

Multiply (1) by p(0)<=1.314920. The resulting bound B(lambda) decreases for every admitted lambda: D and S grow, lambda/S does not increase, alpha increases, and each term of (3) decreases. Thus evaluation at a lower table lambda bounds the entire interval up to the next entry. The positive 25-entry table is printed by the source; it is not an interpolation between sampled values.

For the scaled tail needed in the full angular columns, lambda B(lambda) also decreases once lambda x(t0)_lower>=1 and lambda A_lower>=2. Indeed X D'/D>=3/4 for X>=1, while X S'/S>=1. At the far endpoint X>=2 gives the stronger sum of logarithmic growth rates needed for lambda^2/(SD). Consequently lambda I1, lambda b/D, and
\[
 \lambda\left(\sqrt{I_2}/\lambda+b\sqrt{2/\lambda}\right)^2
  =\left(\sqrt{I_2}/\sqrt\lambda+\sqrt2 b\right)^2
\]
all decrease. Division by increasing alpha preserves the assertion.

Every internal cutoff K in the linked higher-derivative module is at least 65536, so both scaled-tail gates are explicitly satisfied. At a cutoff the numerical oracle may use a lower table entry. Monotonicity is applied to the **underlying continuous B at the cutoff**, then the table upper bound enlarges that value. No claim is made that lambda times a piecewise-constant lookup itself decreases. The old whole-tail oracle is still an alternative, and their minimum remains a valid bound on the true radial remainder.

For the finite Sturm column moments, use the same 640 closed index cells, real angular potential and actual inverse label derivatives already proved. Insert the improved radial bound in each complete spectral interval. For the infinite Sturm complement use the just-proved scaled monotonicity. The same Bell-polynomial derivative columns through order 16, all nonradial positive forms, angular principal remainders, conformal terms, and two true caps are then assembled. Only the radial summand changes. The unequal-frequency blocks retain its two separately priced columns and all the unchanged nonradial terms.

## Exact reproduction data

Run the linked module. The compact output data plus one LF has SHA256
e183e9ed9bb149906a818849c771933afed4a61d5b3dc0415a0936b91c963f59
and 14823 bytes. Its 1280 temporary cell records have compact-JSON-plus-LF SHA256
6c5a58c9d3db29aa349749dbe47eb2e565c147af945fe33fe3a46f81f09c0f21.
Neither regenerable output is committed. The source, existing immutable inputs, parameter list, formulas and hashes determine all directed bounds. The lower cap prices do not by themselves solve the remaining finite Schur block or the nonlinear all-angle problem.


## Disjoint finite spectral annuli

[The annulus source](2026-12-07-e68bc6c3-R557-finite-spectral-annuli.mjs) strengthens the finite-column step without changing the physical collar. For disjoint true Sturm projections E_I partitioning P_<K, write
\[
 A_I=P_{\ge J}|D_u|^{1/6}T E_I |R_0(H)|^{1/2}.
\]
The full finite radial form is the sum of A_I sign(R0) A_I*, so its norm is at most the sum of the squared column norms. For each interval I apply the preceding derivative recurrence to maxima over that interval, rather than the whole prefix. There is also the full fractional bound
\[
 \|A_I\|^2\le
 (L_{1/3}J^{-1/6})^2\beta^2
 \max_{j\in I} R_j(1+j^2+v/9)^{1/3}. \tag{4}
\]
Indeed 1-partial_x^2 <= (1+v/9)(1+H/9) as nonnegative forms. The power 1/3 preserves the inequality; the previously proved H^(1/3) norm of T and the exterior Fourier cutoff give (4), including the constant Sturm mode.

For each interval take the smaller of (4) and all sixteen derivative bounds. The 28 specified endpoints in the source give 378 possible intervals. A finite dynamic minimization chooses a partition, summing only positive proved upper bounds. The index enclosure still uses 640 closed cells; every actual Sturm mode below K belongs to one partition member, and the unchanged complete infinite tail starts at K>=65536.

The resulting **radial summands**, before adding the other full-cap terms, satisfy:

| J | South radial | North radial |
|---:|---:|---:|
| 16384 | .178283783 | 1225.274775462 |
| 32768 | .121578830 | 386.600018819 |
| 65536 | .069070513 | 11.263318558 |
| 131072 | .040656739 | .946045582 |

Thus at J=65536 the unchanged nonradial prices <1.916356374 and <2.137143646 give complete south/north bounds <1.985426887/<13.400462204. The lower northern cut is not substantially improved by this decomposition. The compact annulus output plus LF has SHA256
3e65242ffca887688b742c69839709dc3c8cc314d25b58e631c5082dbe7187c3.
Its optimizing partitions, derivative orders and full interval values are printed by the source; no additional numerical output file is stored.


## Three non-dyadic cuts for the next full angular band (2026-12-07 16:50 UTC)

[Short calculator](2026-12-07-e68bc6c3-R557-irregular-complete-cap-cuts.mjs) uses the same already certified weighted table, all sixteen finite derivative rows, all internal Sturm orders and the existing whole-cap additive decomposition. The actual R556 point, two raw/designed cap conventions and every nonradial cost are unchanged. The mixed columns below bound **each orientation** between material cuts L and H=2^50; they do not use the geometric mean of the two entire cap norms.

| L | complete south | complete north | south mixed | north mixed |
|---:|---:|---:|---:|---:|
|24576|7.851585494|630.943162105|.031598840676|.473612860528|
|26624|6.996432195|552.413065700|.029764087972|.443256403282|
|28672|6.297741465|488.470660404|.028176517863|.416904089361|

All displayed bounds are strict upward decimal enlargements. The first column of these new price computations does not assert any inverse for the remaining finite angular block. The deterministic Q160 calculation was evaluated in the live V8 cell from the retained weighted table and unchanged source modules, without replaying a physical-input producer. JSON(result)+LF SHA-256: `a73df32a349b249029aadccda638344e0b66f4392e3f18a481137633e0fe013a`. The regenerable full output is not committed.
