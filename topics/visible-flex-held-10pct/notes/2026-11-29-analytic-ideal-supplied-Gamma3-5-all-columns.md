# Complete physical-column ideal supplied-jet errors through Gamma5

## Scope and actual execution

**Proved conditional estimate and actual exact-rational computation.** The new source `../scripts/resume_20261128/analytic/ideal_supplied_high_core_jets.py`, SHA256 `6d32a0964328c723755a17a1992b3201169668c6bd54714030cf66b5cd8ab728`, propagated the already paid ideal inner quadrature errors through the complete supplied position-jet polynomials. Tool chunk `25cc4b` actually returned exit 0. The reported calculation time was 0.5610962540013134 seconds and the maximum process RSS was 19960 KiB. The complete 4113935-byte report, SHA256 `dbfd8459b09e8c738ed0ab8856bceade8be624cfeb43cfe5614301f16d58e95f`, remains outside Git.

The inputs are the two actual fields previously bound in [R102](../results/R102-true-material-core-finite-Fourier-tail.md): the accepted literal lambda 0.128 / M24 field and the returned literal lambda 0.256 / M32 field whose metric gate failed. The latter remains unaccepted. All original coefficients, the degree-nine/r4 window, literal S and b, k = 1/2, lambda, and source identities are retained. The complete matrices have respectively 25 and 33 columns: one geometric column and all M independent physical support-coefficient columns. No column is omitted, including q = a1 and the highest mode.

This calculation uses the already executed [weighted all-column budget](2026-11-29-analytic-weighted-gauss12-all-columns.md), report SHA256 `39d222d785a0aff82e0e4d1a2bef60ddd7766db6b22d2b0b1689096f90a6ee13`, and the [position all-column report](2026-11-29-analytic-ideal-position-Gauss12-all-columns.md), SHA256 `b935e73677369418c0a4e667832f9255155a5d9844bff863c6cd1034911cc254`. It consumes their completed bounds and verifies their identities. It does not rerun R102, the ideal Peano kernel, weighted or position quadrature budgets, a core, a field, a Jacobian, or a BVP.

The new conclusions concern orders 3, 4 and 5. Orders 1 and 2 in the external report initialize the same recurrence; they do not represent new field computations.

## Coordinates and the precise supplied-jet convention

Let u be the true material arclength variable, phi the exact material phase, kappa = phi', and nu = exp(i phi). Write Q_j = partial phi / partial a_j for the independent physical coefficient a_j. These are the columns of the original `_support_fields`, which differentiates the complete support h = 1 + sum a_j cos(3j phi_normal). In particular, this basis is not a derivative along a simultaneous rescaling of every coefficient, a solver pscale column, or a logarithmic-q column. Such a direction requires its full chain rule afterward. The frequency 3j here belongs to the normal support angle; it is not identified with a computational-psi Fourier bin.

The true complex position satisfies

$$
\Gamma_u=i\nu,\qquad
\partial_{a_j}\Gamma_u=-\nu Q_j.
\tag{1}
$$

The original material source is `../scripts/resume_transfer/material_flattened_support_core.py`, SHA256 `1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`. Its `evaluate` returns F, Ft and Ftt, parameter jets through order two, and geometric kappa, kappa_u and kappa_uu. Its returned Ft and Ftt are separately supplied formulas, not derivatives obtained by differentiating its finite Gauss position function.

For this estimate, define higher supplied jets by the explicit polynomial recurrence

$$
\nu_0=e^{i\phi},\qquad
\nu_{r+1}=i\sum_{\ell=0}^{r}\binom r\ell
             \kappa^{(\ell)}\nu_{r-\ell}.
\tag{2}
$$

For the true smooth field these are the ordinary material derivatives. For ideal quadrature-supplied data, the same polynomial defines the comparison jets. It does not assert that the approximate phase has these derivatives. Order d of position uses r = d - 1 in (2); the physical column is

$$
\partial_{a_j}\Gamma^{(d)}
 =-\sum_{\ell=0}^{d-1}\binom{d-1}\ell
        \nu_\ell Q_j^{(d-1-\ell)}.
\tag{3}
$$

Consequently geometric Gamma3 and Gamma4 are algebraic from the existing supplied phase and curvature fields. Gamma5 requires an explicit kappa_uuu extension. The higher physical columns require the corresponding derivatives of Q_j. This calculation provides a bound for that stated extension; it does not claim the current original evaluator returned those higher columns or Gamma5.

## Error inputs on all original pieces

Use the protected, transition and complementary pieces of the original r4 window, with all original periodic/reflection joins. The previous reports give, on each piece,

$$
|\kappa^{(\ell)}|\le K_\ell,\qquad
|\nu_r|\le B_r,\qquad
|Q_j^{(r)}|\le P_{j,r},\qquad B_0=1.
\tag{4}
$$

The B values are the already calculated tangent Bell majorants from the position report. No recurrence generating those true-field bounds is rerun here. For Gamma5 only K through order 3 and P through order 4 are needed.

Let e_phi and e_j denote the paid ideal phase errors of the geometric phase and its complete physical columns. Let b_0 and b_j denote their paid beta errors. All are nonnegative exact rational upper bounds inherited from the weighted report. Since k, lambda and W are fixed and curvature_blend = 1, the supplied curvature difference is exactly the beta contribution:

$$
\widetilde\kappa^{(\ell)}-\kappa^{(\ell)}
  =\lambda\,\Delta\beta\,W^{(\ell)}.
\tag{5}
$$

For a transition piece set C_l to the paid supremum of |W^(l)|. For a protected piece set every C_l to zero and every phase-error input to zero. For a complementary piece use C_0 = 1 and C_l = 0 for l greater than zero. Thus

$$
d_\ell=\lambda b_0 C_\ell,
\qquad
q_{j,0}=e_j,
\qquad
q_{j,r}=\lambda b_j C_{r-1}\quad(r\ge1)
\tag{6}
$$

bound all supplied curvature-jet and physical phase-jet errors. Equation (6) is a statement about the supplied derivative formulas. It does not differentiate the finite approximate weighted integral. On the protected pieces every one of these errors, including e_phi and e_j, is exactly zero.

The r4 window has sufficient continuity for the orders used here: the true and supplied curvature jets through order 3 and phase-column jets through order 4 extend to each join from the adjacent pieces. The piecewise estimates therefore include the joins. No jump term is dropped or replaced by an analytic-window assumption.

## Complete finite recurrences and proof

Define perturbed tangent envelopes by

$$
\widetilde B_0=1,\qquad
\widetilde B_{r+1}=
\sum_{\ell=0}^{r}\binom r\ell
       (K_\ell+d_\ell)\widetilde B_{r-\ell}.
\tag{7}
$$

Induction in (2) gives |tilde nu_r| <= tilde B_r. The zeroth error obeys the unit-circle bound D_0 = min(2, e_phi). At each next order set

$$
D_{r+1}=\min\left\{
 \sum_{\ell=0}^{r}\binom r\ell
   \left(K_\ell D_{r-\ell}+d_\ell\widetilde B_{r-\ell}\right),
 B_{r+1}+\widetilde B_{r+1}\right\}.
\tag{8}
$$

To prove the first majorant, subtract (2) for the two supplied inputs and use

$$
\widetilde\kappa^{(\ell)}\widetilde\nu_s
 -\kappa^{(\ell)}\nu_s
 =\kappa^{(\ell)}(\widetilde\nu_s-\nu_s)
  +(\widetilde\kappa^{(\ell)}-\kappa^{(\ell)})\widetilde\nu_s.
\tag{9}
$$

The triangle inequality proves the other majorant independently. Their minimum is valid without any sign or cancellation hypothesis. Hence |tilde nu_r - nu_r| <= D_r for all orders used.

The complete physical-column bound at order r + 1 is

$$
E_{j,r}=\sum_{\ell=0}^{r}\binom r\ell
   \left(D_\ell P_{j,r-\ell}
        +\widetilde B_\ell q_{j,r-\ell}\right).
\tag{10}
$$

Indeed, subtract each Leibniz product in (3) as

$$
\widetilde\nu_\ell\widetilde Q_j^{(s)}
       -\nu_\ell Q_j^{(s)}
 =(\widetilde\nu_\ell-\nu_\ell)Q_j^{(s)}
   +\widetilde\nu_\ell(\widetilde Q_j^{(s)}-Q_j^{(s)}).
\tag{11}
$$

The mixed perturbation is already included in the second term through the perturbed envelope; no product is omitted. At r = 0, tilde B_0 = 1 retains the exact unit-modulus improvement.

For each d take the maximum of D_(d-1) and each E_j,(d-1) over all three piece types, obtaining column bounds e_(0,d), ..., e_(M,d). A complex column represents its complete two-dimensional Cartesian column. Thus the complete matrix obeys

$$
\|\Delta\mathcal J_d\|_F
 \le \left(\sum_{j=0}^{M}e_{j,d}^{\,2}\right)^{1/2}.
\tag{12}
$$

The same bound also bounds its operator norm. There is no extra sqrt(2), nor any deletion of repeated endpoints or of q. All sums, products, maxima and minima are evaluated as Fractions; the square-root endpoints use outward integer-root bounds.

## Actual outward scalar results

The displayed endpoints below are terminating rational upper bounds, not rounded-to-nearest values of the unrounded formulas. Their exact numerator/denominator forms are in the small companion JSON; every complete column and every piecewise recurrence remains in the external report.

| Actual source | Position order | Geometric column upper bound | Complete matrix Frobenius upper bound |
|---|---:|---:|---:|
| accepted lambda 0.128 / M24 | 3 | 4.770394178e-11 | 2.234835325e-4 |
| accepted lambda 0.128 / M24 | 4 | 9.566567980e-10 | 4.755858477e-3 |
| accepted lambda 0.128 / M24 | 5 | 4.050253586e-8 | 2.289722938e-1 |
| returned, metric-failed lambda 0.256 / M32 | 3 | 1.265899120e-7 | 6.317987006e-1 |
| returned, metric-failed lambda 0.256 / M32 | 4 | 7.931211104e-6 | 4.523251962e1 |
| returned, metric-failed lambda 0.256 / M32 | 5 | 1.181903394e-3 | 7.819555460e3 |

The large complete-column bounds are retained. They are upper bounds produced by this proof, not measured errors or lower bounds showing a failure. They do not pay a small high-jet tolerance for the actual finite evaluator.

## Reproduction and remaining responsibilities

The actual invocation was:

```text
python -B topics/visible-flex-held-10pct/scripts/resume_20261128/analytic/ideal_supplied_high_core_jets.py
  --position-report /tmp/held10-analytic-7c4e33ee17de-20261129/ideal-position-gauss12-all-columns-a/report.json
  --weighted-report /workspace/scratch/7c4e33ee17de/held10-analytic-work/ideal-weighted-gauss12-all-columns-20261129-a/report.json
  --outdir /tmp/held10-analytic-7c4e33ee17de-20261129/ideal-supplied-Gamma3-5-all-columns-a
```

The public source exposes `propagate_supplied_core_jets` for any complete set of bounds satisfying (4)--(6), and the executable path binds the two actual reports and all their source identities. The full data are regenerable and are not committed, following root README section 15.

These derivative formulas depend on the ideal inner phase and beta budgets, not on differentiating the ideal outer position quadrature. A constant centre adjustment drops out of every positive spatial derivative; the separate zeroth-order position and centre responsibility stays with the previous position report. The finite binary Gauss rule, original affine nodes, inverse-angle/phase point arithmetic, exponential evaluation and accumulation errors remain separate [R106](../results/R106-material-core-Gauss12-measure-remainder.md) terms. No actual binary-rule capture was available to this calculation. No metric, geometry, complete-time bound, fixed-g convergence, or new accepted field is inferred.
