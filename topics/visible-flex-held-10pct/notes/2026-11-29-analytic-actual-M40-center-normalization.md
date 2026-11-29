# Actual complete M40 center normalization residual

## Scope and actual return

This record pays the algebraic center normalization component for the actual
initial M40 coefficients captured on 2026-11-29. It uses all 40 independent
physical support columns and the geometric column. It does not yet bound the
true position endpoint error, and therefore does not claim a complete center
error or transfer this initial coefficient bound to the later Newton result.

The original core computes its complex center by dividing the last stored
position integral by `expm1(1j * period)` and then projecting the result to its
real part. The source is
`scripts/resume_transfer/material_flattened_support_core.py`, SHA256
`1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`.
The present calculation reads the complete stored endpoint and the complete
real-projected center. It does not call the original phase, integral, complex
exponential, division, constructor, or any BVP routine.

The first source was actually attempted and failed during a dynamic import:
tool chunk `4bdc95`, exit 1, because the imported dataclass module was absent
from `sys.modules`. No center arithmetic had started. The independent v2
registers that module before executing it and removes it on import failure;
the mathematical calculation is unchanged. Its compilation returned exit 0
(`9ce820`). Its actual invocation returned exit 0 (`250278`), with internally
recorded elapsed time 0.37910776199714746 seconds and maximum RSS 26328 KiB.
The report was written at `2026-11-29T03:17:32.382015+00:00`.

## Exact residual and conditional transfer

Let $T=2\pi/3$ be the true material period and

$$
D=e^{iT}-1=-\frac32+i\frac{\sqrt3}{2},\qquad |D|=\sqrt3.
$$

For each column $j=0,\ldots,40$, let $\widehat P_j$ be the actual complex
endpoint read from `_position_grid[-1]`, and let $\widehat c_j$ be the actual
real value read from `_origin`. All these binary64 values are interpreted as
exact rationals. The actual source projected every center column to the real
axis; the reader verifies the stored imaginary parts are exactly zero.

An integer square-root calculation supplies exact rationals
$0<l\le\sqrt3\le h$. With $p_{r,j}=\operatorname{Re}\widehat P_j$ and
$p_{i,j}=\operatorname{Im}\widehat P_j$, define

$$
R_j=\left|-\frac32\widehat c_j-p_{r,j}\right|
 +\max\left\{
 \left|\frac l2\widehat c_j-p_{i,j}\right|,
 \left|\frac h2\widehat c_j-p_{i,j}\right|
 \right\}.
$$

The maximum bounds the absolute value of the affine imaginary residual on
the whole interval $[l,h]$. The triangle inequality for a complex number then
gives $|D\widehat c_j-\widehat P_j|\le R_j$. Thus

$$
\left|\widehat c_j-\frac{\widehat P_j}{D}\right|
 \le\frac{R_j}{\sqrt3}\le \delta_j:=\frac{R_j}{l}.
$$

This residual includes the original finite complex denominator, finite
division, and final real projection, without assuming any accuracy guarantee
for the original library complex exponential or division. The exact helper
`material_core_elementary_forward_bounds.py` supplies this previously proved
residual formula; the new work is its complete actual 41-column evaluation.

Let $P_j(T)$ be the corresponding true position integral at the **true**
period, and suppose a separate calculation gives
$|\widehat P_j-P_j(T)|\le E_j$. The true centered field uses
$c_j=P_j(T)/D$. Then

$$
|\widehat c_j-c_j|\le\delta_j+\frac{E_j}{\sqrt3},
\qquad
\|\widehat c-c\|_2\le\|\delta\|_2+\frac{\|E\|_2}{\sqrt3}.
$$

The endpoint error $E_j$ must include both the position integration error and
the collar from the literal binary period to $2\pi/3$. It is not assigned zero
here. The helper is called with its endpoint-error argument zero solely to
extract $\delta_j$ relative to $\widehat P_j/D$; the report explicitly records
that the actual true endpoint error remains unavailable. The displayed
Frobenius quantity is the Euclidean norm of all 41 complex-column error
bounds, including the geometric column and the physical $q=a_1$ column.
No solver logarithmic coordinate or `pscale` transformation is applied.

## Actual outward scalar results

All figures below are rounded upward from exact rational bounds. The complete
per-column residuals remain in the external scientific report.

| Quantity | Geometric column | Physical $q$ column | Highest physical column | Largest physical column | Complete 41-column norm |
|---|---:|---:|---:|---:|---:|
| $R_j$ | 3.69378933971e-16 | 1.53878351584e-16 | 3.40740240589e-13 | 7.51364990623e-13 | 1.16386390956e-12 |
| $\delta_j$ | 2.13261026961e-16 | 8.88417077094e-17 | 1.96726469628e-13 | 4.33800779596e-13 | 6.71957141479e-13 |

The rational upper multiplier for the separate endpoint debt is
$0.57735026919$. This is a successful normalization-component calculation,
not a complete position or center certificate.

## Complete source and input identity

The successful source is
`scripts/resume_20261128/analytic/actual_material_center_normalization_residual_v2.py`,
SHA256 `5750aed78dc0767154aa32e86a5c3514f7d6f5125b9ca7eef07960fd9d012350`.
The failed predecessor remains unchanged at
`scripts/resume_20261128/analytic/actual_material_center_normalization_residual.py`,
SHA256 `7af6dea8955a86ffa812a587bc23b67bea0893da5b8dfd034cf13bcd32843a54`.

The input actual rule capture is
`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/M40-f953-ext4-recovery-20261129-a/actual-binary-core-rule.json`,
SHA256 `fcb02c86cfdf385047b7276ddde2f2543e20e1e267a8e7d364d0fbc1799e5768`.
The actual table capture is
`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/M40-f953-ext4-one-shot-RHS-recovery-20261129-c/actual-existing-material-integral-tables.json`,
SHA256 `31e215282d52f5b2d2c7ede866c50ff5f738af0bb238f83714d6625d52b97aeb`.
Its complete NPZ has SHA256
`a6809f75febc273c6fcc08eedd59ade6698caf22c21cd7ffec25dbfddf85f018`.
The reader checks the complete 40-coefficient identity
`2ebd67611f83bd6120094a130994247fbe460883eb690c44dab7b668b6b3b411`,
all physical settings, all original arrays, the exact original period, and
the actual context/source references inherited from the table capture.

The full external report is
`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/analytic-M40-center-normalization-residual-20261129-a/report.json`,
SHA256 `3e7ff1c238ee6e7070de624ca84ec70e5637e74246011abefc0630a7517f991e`.
No complete scientific coefficient or residual array is added to Git.
