# Directed physical Morse prefix: the next finite certificate

This new calculation starts from the already fixed actual cells and joins in R940-the-actual-physical-morse-tail-has-unique-flat-low-mode-lines-with-a-uniform-cone-from-cell-seven.md. It is not a rerun of the numerical Magnus convergence test. The directed computation completed in run48333244819/J148407175942. Its strict infinite cut intervals and complete receipt are in [the result](../results/R940-directed-physical-prefix-transfer-encloses-the-actual-infinite-morse-cut-lines.md).

## Input and exact cells

The d_3,...,d_7 integers are stored as decimal strings, including d_7=1907346572495099690526; no JavaScript binary-number rounding is used. Directed exponential comparisons check that each is the required least nonsquare integer.

The exact Morse fundamental functions use the same even/odd basis as the earlier numerical computation. Each confluent hypergeometric function is now evaluated by a positive-term series with an explicit geometric bound on the remaining terms. In this input 0≤z<.11 and 0<a<b, so the term ratio after index k is at most .11/(k+1). The exact basis Wronskian is 1. Its adjugate can therefore be used directly, with interval evaluation of its entries. The actual scales, λ values and physical endpoint conversions remain in each transfer.

## Physical germ errors

The original falling germ is defined by the exact integral J(t)=integral_0^t S. Its short piece from 0 to 1/256 is enclosed by

\[
0\le\int_0^{1/256}S(t)\,dt
 \le (1/256)\exp(4/3-256).
\]

The rest is enclosed by Arb's analytic complex quadrature. Its callback is meromorphic, so it does not silently choose a nonanalytic square-root branch.

The old falling germ is represented on the bridge by a power series with a proved complex disk of radius 4 in the normalized bridge coordinate. The computed real coefficients and a Cauchy remainder enclose the exact germ.

At each Morse inner endpoint, use q=(physical r−right endpoint)/join length. The analytic equations are

\[
X_q={\ell\over sV},\qquad
V_q=-{\ell\,\rho(X)\,r_{\rm model}\over sV}.
\]

The source verifies that its selected complex q disk stays inside |X−X_i|<.1 and |V−V_i|<V_i/2. The disk radius is 7/4 for the entry bridge and 1/(100 A_next) for a wide join. Recursive series coefficients and the corresponding Cauchy remainder then enclose the right germ.

At a left outer endpoint, −B≤ρ≤−B+A exp(−X_o). Integrating the exact equation for V² as a function of r bounds the difference from the constant −B square-root germ by

\[
 {\lambda s\,A e^{-X_o}
   [(r_o+\Delta r)^2-r_o^2]\over V_o}.
\]

This is a directed real bound, not an assumption that the exponential part vanishes.

The source checks positive real lower bounds on both germs over every join. The omitted smooth-step endpoint slivers, at normalized distance at most 1/128, have a separate exp(4/3−128) error. All these errors enter a single explicit real coefficient perturbation bound.

## Transfer remainder and whole-cone pole exclusion

Use the balanced physical state (f,g/Q), where g=w(f_r−mf/r) and Q=sqrt(w_left w_right). The matrix in normalized join coordinate is

\[
A(t)=\ell
\begin{pmatrix}
m/r&Q/w\\-\Lambda w/(Qr^2)&-m/r
\end{pmatrix}.
\]

On each accepted segment [a,a+h], the approximate analytic coefficient is enclosed on the full complex disk of radius R=4h around a. A finite range bound certifies that all denominators and the left square-root branch are analytic. If it cannot, subdivide that segment; no unresolved disk is accepted.

Let K bound the matrix infinity norm on that disk. The fundamental matrix P with P(a)=I satisfies ||P(z)−I||≤exp(KR)−1 there. The degree-N Taylor recurrence therefore has remainder

\[
 [e^{KR}-1]{(h/R)^{N+1}\over1-h/R}.
\]

The interval Taylor matrices are multiplied in physical order. A separate Duhamel bound, ε_A exp(integral ||A||+ε_A), adds the true germ and endpoint-sliver discrepancies. Thus every accepted matrix encloses the actual smooth join, including all evaluation and truncation errors.

The true join is traceless, so its determinant is exactly one and its adjugate is its inverse. The two terminal endpoints of the proved infinite cone are propagated together. At every cell and join, both affine denominator enclosures must have the same strict sign. This excludes a projective pole between those terminal-slope parameters at the specified transfer interface. It does not exclude radial zeros of the field inside a cell. Since the true transfer determinant is positive, the two propagated endpoint intervals then enclose the whole cone image.

No conclusion about the numerical width or success is made before the native return. This finite certificate still does not supply an all-angular inverse, a nonlinear family, or the required common-metric macroscopic closure.

## Runtime references

The implementation uses python-flint 0.8.0, with directed arb/acb arithmetic and arb_series formal coefficients. Public primary documentation describes the relevant analytic-integration callback and series precision conventions:

- https://python-flint.readthedocs.io/en/latest/acb.html
- https://python-flint.readthedocs.io/en/latest/arb_series.html

The native workflow pins its runtime and verifies the actual source/config blobs against the triggering commit. Re-creatable output matrices and logs stay in its artifact.
