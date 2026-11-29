# Actual independent binary Gauss12 reference and its six moment defects

## Actual scope and return

The new source `../scripts/resume_20261128/analytic/standalone_binary_gauss12_reference.py`, SHA256 `9c1e36960aa361a1d5266da47fec7c2537e3c3a935eec0f8ca0e80cba62080ae`, executed the original constructor's rule-generation entry `np.polynomial.legendre.leggauss(12)` exactly once in the current environment. TTY `21857`, final tool chunk `b840fc`, actually returned exit 0. The source recorded 1.1098527329995704 seconds and maximum RSS 27940 KiB. No core, factory, field, Jacobian or BVP was constructed or evaluated.

The complete 16864-byte report is outside Git:

```text
/tmp/held10-analytic-7c4e33ee17de-20261129/independent-binary-Gauss12-reference-a/report.json
SHA256 7f7216d7c76e681b7d452f463424e0f4a988db9942e62c87c1d71eda1e3bfda3
```

This is an **independent current-build reference**, not an original object's `_gx` / `_gw` capture. It supplies an actual new finite rule on which exact rational calculations can proceed while the separate full BVP waits for resources. Its schema keeps these roles distinct.

## Original call and build identity

The exact original source is `../scripts/resume_transfer/material_flattened_support_core.py`, SHA256 `1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`. It sets its quadrature order from the configured integer, then calls

```python
self._gx, self._gw = np.polynomial.legendre.leggauss(self.quadrature_order)
```

The reference binds the existing actual M40 execution-context receipt `bb2b727983a75f516ca82c8e3be6ae3c60223cd897956ba5b38ac03ebd450e83`, its source map, and its original core configuration `3d2b3e2afcc8d286701f95fda2d9af6ccb417ddc71e11422985acf5bc7294aed`. That configuration declares the integer 12. The standalone process used the same resolved interpreter as that original command:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python
```

The observed current NumPy version is 2.3.5. The report binds the interpreter, the actual NumPy/Legendre/linalg source and extension files, the `leggauss` function text, six loaded numerical shared-library identities, build configuration, and relevant thread-environment values. Large binary file contents are neither copied nor put in the report; only their paths, sizes and streaming SHA256 hashes are recorded.

These observations identify this execution. They do not retrospectively establish which NumPy binary was loaded in an earlier process, and they do not assume future invocations are bitwise deterministic. In particular, the original object's rule must still be captured by the separately prepared real-core observer before these reference-rule results can be attributed to that object.

## Exact rule calculation

Let the twelve generated binary64 values be interpreted as exact rationals $x_i,w_i^{[-1,1]}$. Set

$$
u_i=\frac{x_i+1}{2},\qquad w_i=\frac{w_i^{[-1,1]}}2.
$$

The complete nodes are strictly ordered in $(0,1)$ and the complete weights are positive, as checked by the existing exact rule function. These normalized rational nodes are a mathematical interpretation of the literal rule. They do not include rounding of the original per-panel affine node expression.

The frozen helper `../scripts/resume_20261128/analytic/actual_binary_gauss12_rule.py`, SHA256 `db07ca7878830cf2259dbf2859a3ea47b6808210f3dc4140f0b231d0f3df8287`, computes all six signed defects

$$
\mu_j=\frac1{j+1}-\sum_{i=1}^{12} w_i u_i^j,
\qquad 0\le j\le5.
$$

It consumes the previously executed ideal Gauss12 certificate `864e5d833cf0fd6b22bd45993376e2cac5f8062494696ec8dfe76362cf296c85`, including the proved ordered ideal root and weight intervals. The ideal kernel, root isolation and Bernstein computation are not rerun.

For every $t\in[0,1]$, the normalized sixth-order kernel is

$$
K_{6,Q}(t)=\frac{(1-t)^6}{720}
 -\frac1{120}\sum_i w_i(u_i-t)_+^5.
$$

If an ideal node and weight lie in the paid intervals and $d_{u,i},d_{w,i}$ are the maximum distances of the reference literals from those intervals, then

$$
\|K_{6,Q}-K_{6,*}\|_\infty
 \le\frac1{120}\sum_i
       \left(d_{w,i}+5w_{*,i}^{\mathrm{upper}}d_{u,i}\right).
$$

The proof uses $0\le(u-t)_+^5\le1$ and its Lipschitz constant 5 on $[0,1]$; it does not assume either kernel is nonnegative. All twelve interval comparisons and all six moment defects are present in the external report. This is the direct application of [R106](../results/R106-material-core-Gauss12-measure-remainder.md), not a new proof of the ideal kernel.

## Actual outward scalar conclusions

The following are exact rational upper endpoints; their decimal forms terminate.

| Quantity for this independent literal rule | Exact upper endpoint | Decimal upper endpoint |
|---|---|---:|
| $\max_{0\le j\le5}|\mu_j|$ | $3816391647149/(5\cdot10^{28})$ | $7.632783294298\cdot10^{-17}$ |
| $\|K_{6,Q}-K_{6,*}\|_\infty$ | $14722464835247/10^{30}$ | $1.4722464835247\cdot10^{-17}$ |
| $\|K_{6,Q}\|_\infty$ | $17217000915485950619/(125\cdot10^{27})$ | $1.37736007323887604952\cdot10^{-10}$ |

The moment signs in increasing order are $+,+,-,-,-,-$. In particular, they have not been replaced by zero because the reference is generated by a function named `leggauss`. The complete normalized weight sum is also computed exactly and retained in the report.

For an exact affine panel $[a,a+h]$ and a function with the regularity specified in R106, this literal-rule contribution is bounded by

$$
\sum_{j=0}^5\frac{h^{j+1}}{j!}|\mu_j|\,|f^{(j)}(a)|
 +h^6\|K_{6,Q}\|_\infty
       |D^6f|([a,a+h]).
$$

The measure includes the applicable fifth-derivative jumps. Original rounded panel endpoints, rounded affine nodes and point evaluations are separate terms. No omission of those terms is hidden in the displayed small kernel perturbation.

## Binding a later actual object

The reference source provides `require_literal_actual_match(actual_capture_path, reference_path)`. A caller must first bind the reference report to the actual receipt SHA above, or to another explicitly executed standalone receipt. The function then uses the frozen original `read_capture` gate, verifies the capture's actual source and context, and requires equality of every original node/weight binary word and array identity. A mismatch raises an error; there is no fallback, regeneration or relabeling.

After a successful future match, only this rule's moment/kernel results transfer. The physical coefficients, parameter units and actual execution role continue to come from the actual-object capture. No such match has been executed in this record, and no accepted field is inferred.

## Actual command and remaining work

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python -B
  topics/visible-flex-held-10pct/scripts/resume_20261128/analytic/standalone_binary_gauss12_reference.py
  --original-execution-context /tmp/held10-M40-complete-J-7c4e33ee17de-20261128-a/strict-lambda256-M40/retained-complete-CSR-candidate.json
  --ideal-report /workspace/scratch/7c4e33ee17de/held10-analytic-work/ideal-gauss12-peano-sixth-actual-20261128/report.json
  --outdir /tmp/held10-analytic-7c4e33ee17de-20261129/independent-binary-Gauss12-reference-a
```

The reference provides a concrete finite rule for subsequent exact affine/rounding calculations without constructing a core. Application to a genuine object still requires the literal equality above. The complete core additionally needs its pointwise inverse-angle, window/phase, sin/cos/complex-exp, dot accumulation, cumsum and centre budgets. No libm accuracy constant is assumed from the NumPy version or file hashes. No statement identifies supplied jets with derivatives of the finite Gauss position function.
