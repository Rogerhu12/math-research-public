# Exact native-mark cancellation in signed complete Gram comparisons

The four R447 native marks are static patches plus their prescribed vertical motion at a fixed material point. Their common static derivative must not be charged independently at the initial and later phases. The new consumer `3f95_root_correlated_marked_gram.cjs` retains this common derivative in the complete signed matrix comparison. It does not change a position, a frozen metric, a mark, or a solver.

## An exact identity

All matrices below have three world-Cartesian rows and two material derivative columns. Let $P$ be the derivative of the reporting plane, $M$ the derivative of the static native patch minus that plane, $R$ the original frozen correction, $C$ the later correction, and $T$ the prescribed native motion derivative. At the same material label,
$$X_0=P+M+R,\qquad X_h=P+M+C+T.$$
Set $B=P^TP$, $g_*=X_0^TX_0$, $A=X_h^TX_h-g_*$, and $S_\sigma=\sigma A-\epsilon(g_*-B)$ for $\sigma=\pm1$ and $\epsilon\ge0$. Write $\operatorname{sym}(Y)=Y+Y^T$, without a factor of one half. Put $D=C-R$ and $K=\sigma(D+T)-\epsilon(P+R)$. If $S_\sigma^{\rm bare}$ denotes the same signed comparison with $M=T=0$, then
$$
S_\sigma=S_\sigma^{\rm bare}
 +\operatorname{sym}(M^TK)
 +\sigma\operatorname{sym}((P+C)^TT)
 +\sigma T^TT-\epsilon M^TM.
$$
Expanding the two actual first forms proves the identity. No orthogonality assumption on $P$ and $T$ is required. In particular, the consumer retains the plane-motion cross term even when a particular native construction makes it vanish.

The bare difference itself is computed using
$$
(P+C)^T(P+C)-(P+R)^T(P+R)
=\operatorname{sym}((P+R)^TD)+D^TD,
$$
and the reference residual is $\operatorname{sym}(P^TR)+R^TR$. The directed implementation intersects these enclosures with the independent direct Gram subtraction. All arithmetic in this consumer uses the existing fixed-precision BigInt outward interval kernel.

Because $-\epsilon M^TM$ is negative semidefinite, omitting precisely this term gives a Loewner upper matrix. This is not an entrywise upper enclosure; the off-diagonal term cannot be compared that way. The consumer computes separate largest-eigenvalue bounds from the exact enclosure and the relaxed matrix and takes the smaller valid upper bound. A caller may first apply the same material congruence to both matrices. If that congruence whitens $B$, the result can be consumed by the signed frozen-metric comparison with its independently established lower and upper relative ranks.

When the later and frozen correction are the identical derivative function on a box, the caller may reuse the same input object. Then $D=0$ exactly. With $T=0$ and $\epsilon=0$, the result is the exact zero matrix even if $M$ has a wide interval enclosure. Equal midpoints, equal shapes, overlapping boxes, or two differently evaluated physical functions do not authorize this identity. For different phases the correction must first be expressed in the world frame at the same material label; subtracting two unrotated body-angle tables is incorrect.

## Independent executed checks

`OPENBLAS_NUM_THREADS=1 python 3f95_root_correlated_marked_gram_fixture.py` independently forms the two full Cartesian Gram matrices using Python rational arithmetic. In 257 nonzero rational examples and both signs, all 3,084 exact and relaxed entry comparisons passed. For each signed matrix the returned eigenvalue upper bound also passed an exact rational $2\times2$ positive-semidefinite test, giving 514 such tests. These examples include nonorthogonal plane-motion derivatives and both zero and positive accuracy thresholds.

The same executable evaluated all four actual native patches at 108 material/time points and added an explicitly defined nonzero local Cartesian polynomial/trigonometric correction. The independently evaluated native motion derivative differed from the static-plus-prescribed-motion expression by at most $1.8907293265757463\cdot10^{-14}$. The two direct floating Cartesian Gram differences differed by at most $6.661338147750939\cdot10^{-16}$. Treating these supplied binary derivatives as exact dyadics, an additional 1,296 interval entry comparisons and 216 exact rational eigenvalue tests passed. The native source SHA-256 was `a30ea374da7735f96ce481bf8586b20a2e4634606dd8ddc9aa8bd8e7ef2c49ba`.

These finite native evaluations check the coordinate wiring. Their quadrature implementation is not a directed continuous native-patch oracle, and its roundoff warning is not converted into a proof. A production whole-domain use still requires outward enclosures of the actual $M,C,R,T$ functions on each closed material/time box, their physical field identities, and the original fixed metric rank. No new optimized candidate, complete metric error, normal tube, or topic completion is claimed by this algebra and its fixtures.
