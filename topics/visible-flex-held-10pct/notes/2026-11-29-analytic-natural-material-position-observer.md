# Natural finite-position observation and the true-period comparison contract

## Status and scope

The independent source `scripts/resume_20261128/analytic/observe_actual_material_position_queries.py` is a prepared optional observer. Its source SHA-256 is `94d1275bf79b7ead9c4348861a7cadfdf316bf710cfe96bbcec1755a76f4f676`. The actual source-only command returned 0: in-memory compilation, `--help`, and `--describe` succeeded. No material object was constructed, no original numerical method was called, and no finite-position capture or posterior comparison was executed.

The source was found complete after an execution-environment interruption. The preceding truncated tool output is not used as evidence of compilation. The later source-only receipt records the actual checks. This observer does not change a scientific source kind, numerical tolerance, stored field, or acceptance gate. It is not installed in an existing running process.

The paid continuous oracle in `paid_true_material_position_oracle.py` concerns the true integral field at one complete initial M40 coefficient vector. It supplies a reference for a future matching actual query. Its enclosure diameters are not errors of the original finite partial routine. A new coefficient vector or mode count requires its own paid reference; the observer is not permission to transplant the initial M40 bounds.

## What is observed

The installed method wraps the genuine, already loaded `MaterialFlattenedSupportCore.evaluate(self, theta)` from the frozen material source. It invokes that original method exactly once with the original arguments and returns its exact returned object. An original exception propagates. Only after a successful original return does optional metadata processing begin.

The actual source first flattens its input to a float64 material-coordinate array. Its `_cache_theta` is the resulting actual argument array. The observer reads that already existing array, the returned `result['F']`, and `_cache_jets[0]`. The last array contains every supplied physical **position** column, with shape `(p, n, 3)`. It is read directly: the observer does not call `jet_parameter_derivatives`, `parameter_derivatives`, `evaluate`, an inverse, an integral, a factory, or a field evaluator a second time.

The complete argument array and full-array C-order hashes are retained. At most eleven existing query rows are selected by default. The selector includes the original first, middle and last rows and existing rows bracketing binary-period multiples when available. It creates no new query point. Every selected row retains all physical columns and all three Cartesian components. This explicit selection limits the posterior claim to the selected actual queries; it is not a uniform finite-routine error certificate.

The capture also reads the complete original core rule and coefficient data using the frozen `actual_binary_gauss12_rule.py` metadata helper. This records original source identities, all physical coefficient bits, actual Gauss12 nodes and weights, literal settings, and immutable execution/context references. It neither regenerates a rule nor evaluates a core. Original cache pointers and coefficient bytes are checked before publication, and selected values are copied without a numerical coordinate conversion.

The observation does **not** capture or certify supplied `Ft` or `Ftt`. Supplied physical position columns are recorded as outputs of the finite implementation. Their agreement with true physical derivative columns can subsequently be bounded at the observed points. That comparison does not prove that these supplied columns are derivatives of the finite floating position function. No solver scaling, logarithmic-parameter chain rule, or gauge-coordinate conversion is inferred.

## Literal sector arithmetic is not true-period reduction

The original finite routine uses its stored binary64 period $\widehat T$ in the following source-defined operations:

$$
\widehat k=\operatorname{floor}(\operatorname{fl}(u/\widehat T)),
\qquad
\widehat u_0=\operatorname{fl}\bigl(u-\operatorname{fl}(\widehat k\widehat T)\bigr),
$$

followed by the original partial position call and the original complex rotation. The observer captures the original returned position and literal period. It does not recompute these intermediates, claim to have observed them, or assert a libm error guarantee. Binary multiples used by the row selector have no mathematical role in the true-field reduction.

The posterior target is the true centered material curve at the **same fixed literal material argument** $u$. Each finite captured binary64 argument is interpreted as its exact rational value. It is not replaced by the fraction $u/\widehat T$ of a true period. Nor is this material argument identified with a normal angle, a computational chart angle $\psi$, or family time.

Let the true period be $T=2\pi/3$, with a previously paid rational enclosure $0<T_-\le T\le T_+$. Form the exact rational interval

$$
[q_-,q_+]=u/[T_-,T_+].
$$

For nonnegative $u$ this is $[u/T_+,u/T_-]$; for negative $u$ the endpoint order reverses. For every integer

$$
k=\lfloor q_-\rfloor,\ldots,\lfloor q_+\rfloor,
\qquad
J_k=[q_--k,q_+-k]\cap[0,1],
$$

retain a nonempty $J_k$ and query the true oracle on that whole closed fraction interval with exact rotation sector $k\bmod3$. The componentwise hull of these returned enclosures contains the true position and every true physical position column at $u$.

Indeed, $q=u/T$ belongs to $[q_-,q_+]$. Its actual integer part $k_0$ is one of the enumerated integers and $q-k_0\in J_{k_0}$. The oracle covers every fraction in that interval. The true centered curve satisfies

$$
\Gamma(u+T)=R\Gamma(u),\qquad R=e^{2\pi i/3},
$$

and the same identity holds for all independent physical derivative columns because the true period and rotation are parameter independent. The paid true center is essential to this identity. At a sector boundary, the adjacent closed representations agree; retaining both branches is harmless. Consequently, no equality between the original binary sector and the true sector is required. Even a floating rollover on the other side of a boundary is covered by comparing the already returned output against this true-field enclosure.

For a finite query set, a practical consumer may refuse an excessively large number of possible sectors instead of truncating it. Such a refusal is an observation/verification limitation, not a numerical field rejection. It must not silently omit a possible branch.

## Pointwise posterior and all-column accounting

Suppose the true oracle encloses one column in $[x_-,x_+]\times[y_-,y_+]$ and the corresponding captured original output is the exact binary64 triple $(\widehat x,\widehat y,\widehat z)$. Define

$$
e_x=\max(|\widehat x-x_-|,|\widehat x-x_+|),\qquad
e_y=\max(|\widehat y-y_-|,|\widehat y-y_+|).
$$

The true planar component has zero third coordinate, so

$$
\|\widehat F-F_{\rm true}\|_2
\le \sqrt{e_x^2+e_y^2+\widehat z^2}.
$$

All interval arithmetic and the square-root upper enclosure can be exact rational operations. Apply this separately to geometry and every captured physical column. If $e_{ij}$ is the result for selected query $i$ and column $j$, then

$$
\max_i e_{ij},\qquad
\left(\sum_j(\max_i e_{ij})^2\right)^{1/2}
$$

give a columnwise maximum and a complete-column norm upper bound. The latter is not the Frobenius norm of the matrix of all query samples. No omitted physical column, q column, highest mode, or third Cartesian component may be silently discarded.

Before this calculation, a consumer must match the actual captured full coefficient vector, literal physical settings, core/support sources, and physical-column convention to the paid oracle. The actual node/weight bits and original finite period remain part of the finite-output provenance. Solver parameters and `pscale` are context only unless a separate complete chain rule is explicitly applied. This note executes none of these posterior comparisons.

## Optional lifecycle and publication

`install(actual_material_module, output, context_refs=refs, expected_modes=M)` returns a mutable observation record and an idempotent restore callback. Ordinary setup, capture, and metadata-storage errors are recorded and preserve the original successful numerical return. Original numerical exceptions are not converted to metadata failures. Only the first eligible successful call is observed; the observer does not retry the numerical method.

Restoration refuses to replace a method while an original call is active or when a different later hook owns the method. Successful restoration installs the exact original method. The owner should preserve the final observation record even if optional file writing failed. The loader/caller's actual invocation and restoration must be recorded separately when this prepared observer is eventually used.

Complete arrays belong in a new owned external scientific directory. The JSON capture and NPZ are written using fresh exclusive paths, file fsync and directory fsync; the original return and cache are not modified. The preparation receipt contains only source/CLI facts. No original positions, reconstructed field, new inverse sample, or accepted numerical result was generated by this preparation.

## Actual preparation receipt

Tool `4c25a4` returned exit 0. The source was compiled in memory; `--help` and `--describe` each returned 0. Maximum child RSS was 13,184 KiB. The complete external receipt is:

`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/analytic-natural-material-position-observer-preparation-20261129-a/source-only.json`

SHA-256: `77d547b47a5a3b8acb4bb804a731727fc9807a0817fe80249da05cc0e207ec8b`.

The recorded numbers of constructed material instances, original integral/evaluate calls, captured queries, and repeated old points are all zero.
