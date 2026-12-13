# R3163 — Normalizing the actual rank-zero block costs no primary order and the original Selmer dual is integrally free over the integers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-normalizing-the-actual-rank-zero-block-costs-no-primary-order-and-the-original-selmer-dual-is-integrally-free-over-the-integers.md)。以下保留全部证明正文。

# Normalizing the actual rank-zero block costs no primary order and the original Selmer dual is integrally free over the integers

Use the fixed curve $A=E_{225}$, a sufficiently large split strong-ray prime $p$, and the rational rank-zero blocks $B_{a,m}$ for $a\ge2$ from [the integral isogeny construction](../notes/2026-12-13-one-rational-isogeny-on-a-rank-zero-abelian-variety-realizes-every-original-finite-selmer-group-inside-usual-sha.md). Then, without any lower bound on $p^a$ in terms of an Iwasawa invariant,
$$
 |\Sha(B_{a,m}/\mathbf Q)[p^\infty]|
      =\prod_{j=a+1}^{a+m}|\Sha(B_{j-1,1}/\mathbf Q)[p^\infty]|.       \tag{1}
$$
The possible $p$-power degree of the isogeny to the product is included in (1). Put $X=\operatorname{Sel}_{\bar\pi^\infty}(A/K_\infty)^\vee$ and let $\mathcal K_A^-$ denote its anticyclotomic Katz series in the inverse CM branch. Then
$$
                X\ \simeq\ \mathbf Z_p^{\,\lambda(\mathcal K_A^-)}
                  \quad\text{as a }\mathbf Z_p\text{-module}.           \tag{2}
$$
In particular with $d=\lambda(\mathcal K_A^-)=2\lambda(Q)$ for the native point quotient $Q$, every $a\ge2$ satisfying $p^a\ge d$ gives
$$
                \Sha(B_{a,m}/\mathbf Q)[p^\infty]
                            \simeq(\mathbf Z/p^m)^d\quad(m\ge1).         \tag{3}
$$

## The integral isogeny and the local terms

Write $R=\mathbf Z[U]/\prod_{j=a+1}^{a+m}\Phi_{p^j}(U)$, and $R'=\prod_{j=a+1}^{a+m}\mathbf Z[U]/\Phi_{p^j}(U)$. The natural inclusion of multiplicity lattices induces a rational isogeny
$$
                   u:B_{a,m}\longrightarrow\prod_{j=a+1}^{a+m}B_{j-1,1}.
$$
Indeed the integral map respects deck translation and the conjugation $U\mapsto U^{-1}$. The lattice inclusion has finite $p$-power cokernel $C$, since the indicated distinct cyclotomic factors are relatively prime modulo every other prime. On geometric $p$-primary kernels the isogeny therefore has module $M=T_pA\otimes_{\mathbf Z_p} C$ with the diagonal Galois action; this follows by taking the cokernel on the Tate lattices. It has order $|C|^2$. The coefficient action over $K$ is through a finite $p$-group. At the two $p$-places of $K$ both the residual CM components of $A$ and their Cartier duals have no invariants, as in the isogeny construction. The same holds after tensoring with $C$ or its dual: filter by residual simple constituents for the finite $p$-group. In particular $M$ and its Cartier dual have no global invariants.

For the isogeny Kummer structure on $M/\mathbf Q$, compute the local factors $|\mathcal L_v|/|H^0(\mathbf Q_v,M)|$ in the finite Selmer Euler characteristic. At finite $v\ne p$ the local condition is unramified. Indeed the tower over $K$ is unramified there and the old CM inertia is potentially good of prime-to-$p$ order; prime-to-$p$ descent of the unramified condition also handles the quadratic conjugation inertia at $3$. For an unramified condition the invariants and coinvariants of Frobenius on the finite inertia-fixed group have the same cardinality. Each such factor is one.

At $p$ use $K_\pi=\mathbf Q_p$ and split $M$ into its two CM components, each of order $|C|$. The connected component has the full first cohomology as its isogeny Kummer condition, and the étale component has zero condition. To see this for an arbitrary integral multiplicity inclusion, the two source and target rational Tate modules have respectively full and zero local finite conditions by their tangent dimensions. Their integral cohomologies inherit these conditions since their residual representations have no invariants. The map from the target integral full condition to $H^1(\mathbf Q_p,M_{\rm con})$ is surjective since the source integral second cohomology vanishes by local duality. This is exactly the local isogeny Kummer map on the connected part. On the other component there are no local $p$-power point torsion or tangent directions. Both $M_{\rm con}$ and its Tate dual have no invariants, so the local Euler characteristic gives $|H^1(\mathbf Q_p,M_{\rm con})|=|C|$. Thus the local factor at $p$ is $|C|$.

At the real place the first cohomology vanishes for odd $p$. Complex conjugation acts on $T_pA$ with one positive and one negative rank-one summand. For any involution of $C$ this gives $|M^c|=|C^+||C^-|=|C|$. The local factor is $|C|^{-1}$. The finite Selmer Euler characteristic, with the exact orthogonal local conditions for the dual isogeny, now gives
$$
                   |\operatorname{Sel}_{u}|=|\operatorname{Sel}_{u^\vee}|.
$$
Only the $p$-primary groups are at issue. Both rational varieties and their duals have rank zero, and their residual components have no global invariants, by the same residual filtrations. Hence there are no rational point terms in either isogeny Kummer sequence at $p$. The kernels of the maps on the two finite usual primary groups therefore have equal orders. By Cassels–Tate duality the dual-isogeny kernel is Pontryagin dual to the cokernel of the original isogeny on usual Sha. Comparing kernel and cokernel proves (1).

## The consequence for the original integral module

The even-sign CM main conjecture and the vanishing of Katz $\mu$ imply that $X$ is finitely generated over $\mathbf Z_p$ and its $\mathbf Z_p$-rank is $\lambda(\mathcal K_A^-)$. This is the integral, sufficiently large $p$ case of [Agboola–Howard, Theorem 2.4.17(1)](https://doi.org/10.5802/aif.2206) together with [the native Katz comparison](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). Initially let $d_0=\dim_{\mathbf F_p}(X/pX)$, allowing finite $\mathbf Z_p$-torsion. Choose $a\ge2$ with $p^a\ge d_0$. For every $m$, the integral block realizes $X/p^mX$ up to Pontryagin duality. Each of its $m$ individual primitive layers realizes $X/pX$ by [the deep elementary-primary theorem](../notes/2026-12-13-every-sufficiently-deep-rank-zero-twist-has-the-same-full-elementary-primary-group-and-reads-the-whole-opposite-socle.md). Consequently (1) gives
$$
                      |X/p^mX|=p^{m d_0}\quad\text{for every }m .
$$
A nonzero finite cyclic summand of $X$ contributes its truncated instead of its linear length once $m$ exceeds its exponent. Hence $X$ has no finite $\mathbf Z_p$-torsion, proving (2), and (3) follows from the integral block identification. The paired $\tau$-elementary divisors from [the symmetric integral duality](../notes/2026-12-13-an-isogeny-of-exact-degree-and-a-symmetric-integral-duality-on-the-rank-zero-models-of-the-original-primary.md) apply to this full free lattice. The remaining original question concerns the multiplicity of the eigenvalue $1$ for $\tau$ on the lattice after inverting $p$.
