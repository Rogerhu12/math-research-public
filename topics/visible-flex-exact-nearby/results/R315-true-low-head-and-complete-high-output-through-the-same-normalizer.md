# R315. The true low waist head and the full high output through the same normalizer

On the actual selected reflected nonmean space, let $P=P_{96}$ and $Q=1-P$. The projections are in the target circle after the true inverse density transformation. The full original Hardy normalizer satisfies
$$
 \|P\mathcal B^{-1}P\|<1.180704,\qquad
 \|P\mathcal B^{-1}Q\|<.004062474,\qquad
 \|(\mathcal B^{-1}-1)Q\|<.004062474.                 \tag{1}
$$
These inequalities hold on every original high input, with both reflected signs and all frequencies. In particular a large high part of a terminal error can have a small effect on its low head. Its actual high output remains in the opposite matching leg.

## The full operator and the position of the projections

Use the precise operator of [R303](R303-sharp-full-L2-normalizer-and-inverse-on-the-true-Hardy-space.md). On $L^2_0$ it is
$$
 \mathcal B=1+KD,\quad
 D=|\partial_\phi|^{-1},\quad
 K=-i\mathcal T_w S,\quad
 \mathcal T_w=\Pi_+M_w\Pi_++\Pi_-M_w\Pi_- .
$$
Here $S$ is the sign of the Fourier index. The real multiplier $w$ gives a bounded skew-adjoint $K$, with $\|K\|<c=1.335$. On the original quarter-period harmonics the eigenvalues of $D$ are $1/(4|j|)$. R303 proves invertibility on the complete space, invariance of the selected reflected real space, and
$$
 \|\mathcal B^{-1}\|<h=1.180704 .
$$
No density map, incoming Cayley inverse, or physical high projection is commuted with $\mathcal B$.

For any orthogonal spectral projection $Q_m$ onto $|j|\ge m+1$, the exact bounded-operator resolvent identity is
$$
 (\mathcal B^{-1}-1)Q_m=-\mathcal B^{-1}KDQ_m .
                                                               \tag{2}
$$
It follows that
$$
 \|(\mathcal B^{-1}-1)Q_m\|
 < \frac{hc}{4(m+1)},\qquad
 \|(\mathcal B-1)Q_m\|<\frac{c}{4(m+1)} .                         \tag{3}
$$
Equation (2) follows by multiplying $\mathcal B^{-1}\mathcal B=1$, so no inverse of the compact operator $D$ occurs. Only $DQ_m=Q_mD$ is used. In particular $K$ need not preserve the low and high bands.

For $m=96$, $4(m+1)=388$. Left projection of (2) by $P$ has $PQ=0$, which proves the second inequality of (1). Left projection by any contraction proves its third. The first inequality is the compression of the full inverse bound. The exact rational suppliers obey
$$
 \frac{hc}{388}=\frac{39405996}{9700000000}<.004062474,\qquad
 \frac c{388}<.003440722 .                                      \tag{4}
$$
Also $Q\mathcal B^{-1}Q$ on $QL^2_0$ differs from its identity by less than $.004062474$. It is onto that high subspace by its own Neumann series and has least singular bound $>.995937526$. This assertion concerns only the normalizer compression; it gives no inverse for the high physical waist operator in R260.

## One terminal error and its two distinct physical readings

Let $E$ be the actual isometric injection of the 96 normalized reflected low cosines in [R242](R242-normalized-low-waist-lift-and-true-full-input-chart.md). For any fixed bounded choice of physical trial inputs, let $F$ be its entire unscaled raw primitive at the waist. It includes every raw mode of that trial. Put
$$
 X=b\mathcal B^{-1}U_{\mathcal H}^{-1}F,\qquad
 Z=bU_{\mathcal H}^{-1}F-\mathcal BE .
$$
Thus $X-E=\mathcal B^{-1}Z$ exactly on the same 96-dimensional input. The correct error is $Z$ after the true inverse density; a raw-circle Fourier cut cannot replace the projections on $Z$.

If $a\ge\|PZ\|$ and $q\ge\|QZ\|$ are legitimate full-input bounds, (1) gives
$$
 \|E^*X-1\|=\|P(X-E)\|
 < h a+\epsilon q,\qquad \epsilon=.004062474 .                  \tag{5}
$$
The equality identifies the range of $P$ with the normalized low coefficient space. Hence a rigorously received $\rho=ha+\epsilon q<1$ gives
$$
 \|(E^*X)^{-1}\|\le(1-\rho)^{-1}.
$$
No bound on the whole $\|X-E\|$ smaller than one is required for this statement.

The actual high equation has the additional left $\mathcal B$. On precisely the same inputs its entire column is
$$
 Q\mathcal BX=Q\mathcal BE+QZ .                                 \tag{6}
$$
Both terms in (6) remain, with their signs. They can be enclosed together if signed information is available. They cannot be charged at the small coefficient $\epsilon$ from (5), which belongs only to the low head. The independent characteristic density means, constraint rows, phase and height ports are separate physical outputs. Each must be composed with the same head inverse when that inverse is used. Neither mean is contained in the nonmean primitive $F$.

For a true physical source correction $R$ in raw units, the additional terminal error is $bU_{\mathcal H}^{-1}R$. Its use of (5) requires its own projections after this density inverse. If only $\|R\|$ has been received, R303's complete bound $\|b\mathcal B^{-1}U_{\mathcal H}^{-1}\|<.876$ still applies; there is no permission to treat an unexamined source as pure high data. All old radial, root, seam and endpoint costs must be evaluated on the actually chosen input lift.

## A joint Gram receiver on the same inputs

The separate operator norms $a,q$ in (5) need not retain all signed input correlations. For every rational $\theta>0$, the weighted Cauchy inequality applied to each input vector gives the positive-semidefinite form estimate
$$
 (P\mathcal B^{-1}Z)^*(P\mathcal B^{-1}Z)
 \preceq
 (1+\theta)h^2 Z^*PZ+
 (1+\theta^{-1})\epsilon^2 Z^*QZ .                              \tag{7}
$$
Indeed the triangle inequality bounds the output norm by
$h\|PZu\|+\epsilon\|QZu\|$; squaring and using
$2ab\le\theta a^2+\theta^{-1}b^2$ proves (7) for every $u$.
Consequently any exact spectral upper for the full right side of (7) gives a low-head error bound by taking its square root. The two Grams use the identical input coordinates and the same complete $Z$. Analytic Fourier tails, true-angle displacement and finite approximation errors must be included before this comparison is applied. Formula (7) does not assume orthogonality of source errors or remove any input direction.

If a new lift changes the original root-even input matrix $C_L=P_xL$, a low waist head estimate alone does not justify changing the full domain. R242's triangular map
$$
 (d,s')\longmapsto(c,s)=(C_Ld,\ s'+S_Ld)
$$
is onto only after the new $C_L$ has its own bounded inverse, or another complete domain equivalence has been established. The old numerical inverse of $C_L$ is specific to the old lift. All retained original and added finite directions, both feedback legs and every original constraint remain in the full square of [R260](R260-natural-finite-rank-columns-in-the-full-constrained-waist-square.md). Equations (1)–(7) supply a sharper receiver for that same system and do not assert its physical Schur inverse or the final closed family.

## Exact arithmetic and reproduction

The source [astra-fa7bea82-waist-low-head-and-high-normalizer.mjs](../notes/astra-fa7bea82-waist-low-head-and-high-normalizer.mjs) contains the new integer-only comparison. Its 1250 UTF-8 bytes have SHA256 370595f67764763c77de5fae1cf5b5294f4bb3720d32821727765239182be31e. The actual execution evaluated that same function in the active ECMAScript runtime with inputs $h=147588/125000$, $c=267/200$ and cutoff 388. All products and comparisons are exact BigInt operations. The three positive cross-multiplication gaps are respectively 1800000000, 27200 and 1800000000. Its complete one-line JSON receipt and one trailing newline contain 388 bytes with SHA256 f6059cc6c5e3c8ca11d8f58945394b694f7b81f883412624cfb33ede6d2b5a0e.

From the topic directory the portable command is

~~~sh
node notes/astra-fa7bea82-waist-low-head-and-high-normalizer.mjs
~~~

The full normalizer, multiplier and physical-chart suppliers are exactly R303 and R242. No earlier successful physical residual, natural source table or original input producer was rerun for this receiving calculation.
