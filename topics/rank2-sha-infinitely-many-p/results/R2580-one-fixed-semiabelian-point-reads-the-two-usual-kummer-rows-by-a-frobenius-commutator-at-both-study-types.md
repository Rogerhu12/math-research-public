# R2580 — One fixed semiabelian point reads the two usual Kummer rows by a Frobenius commutator at both study types

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-semiabelian-point-reads-the-two-usual-kummer-rows-by-a-frobenius-commutator-at-both-study-types.md)。以下保留全部证明正文。

# One fixed semiabelian point reads the two usual Kummer rows by a Frobenius commutator at both study types

Let $E/\mathbf Q$ have full CM by $\mathcal O_K$ over its imaginary quadratic field $K$, as in the Gaussian examples and $E:y^2=x^3+225$. Fix independent rational points $P,Q$ and take $J=i$ or $J=\sqrt{-3}$ respectively. For all sufficiently large $p$ of either splitting type, $n=p^e$ with $e\ge1$, and every sufficiently good prime $v$ of $K$ whose Frobenius fixes $V=E[n]$, write
$$
 x_v=\operatorname{Fr}_v(P/n)-P/n,\qquad
 y_v=\operatorname{Fr}_v(Q/n)-Q/n \quad\text{in }V .
$$
The two vectors are independent of the division points chosen. They are the two **usual Kummer rows**, with the same multiplier $[n]$.

There exist a fixed semiabelian variety $G/K$, a fixed point $W\in G(K)$ above $P$, and a **single** $\sigma\in G_K$, independent of $p,e,v$, such that in the division fields of $(G,W)$ the central commutator
$$
 \left[g,\sigma g\sigma^{-1}\right]
$$
is the Weil pairing $e_n(x_v,y_v)$ raised to the fixed integer $2J^2$ up to one simultaneous orientation sign. Here $g$ is a Frobenius lift over $v$ at the indicated finite level; the fixed bad places of the variety and point and the primes over $p$ are excluded. In particular this central element has exact order
$$
 p^{e-d_v},\qquad d_v=\min\{e,v_p(\det(x_v,y_v))\}.
$$
The formula applies equally when the study prime is inert. At a split rational auxiliary of full rational torsion depth $e$ the $d_v$ is precisely the determinant valuation of the two reductions in $E(\mathbf F_q)/p^e$ used in the anomalous-place criterion of R2473, provided $P,Q$ generate the rational lattice up to prime-to-$p$ index. The unramified Kummer isomorphism with $V/(\operatorname{Fr}_v-1)V=V$ preserves this determinant valuation.

## The fixed point and the center

Identify $E^\vee$ with $E$ by its principal polarization. Use the extension $1\to\mathbf G_m\to G\to E\to0$ classified by $JQ\in E^\vee(K)$. The fiber at $P$ is a $\mathbf G_m$-torsor over $K$, so Hilbert 90 supplies $W\in G(K)$ above it. The integral Tate realization of the one-motive $[\mathbf Z\longrightarrow G]$, $1\mapsto W$, has successive pieces $\mathbf Z_p,\ T_pE,\ \mathbf Z_p(1)$. It is obtained by adjoining torsion of $G$ and division points of $W$. Its first off-diagonal map is the Kummer cocycle of $P$. Its other off-diagonal map is the Weil dual of the Kummer cocycle of $JQ$, with the sign depending on the duality convention. Indeed the quotient by the toric piece is the realization of $[\mathbf Z\to E]$ with point $P$, and the semiabelian submodule is dual, into $\mathbf Z_p(1)$, to the realization of $[\mathbf Z\to E^\vee]$ with point $JQ$. The duality here is the ordinary Poincaré biextension. See [Jacquinot–Ribet, Deficient points on extensions of abelian varieties by the multiplicative group](https://doi.org/10.1016/0022-314X(87)90020-5) and [Jossen, On the Mumford–Tate conjecture for 1-motives](https://jossenpeter.ch/PdfDvi/MTConj.pdf).

The extension and $W$ extend to a semiabelian scheme and a section outside a fixed finite set of places, by spreading out the abelian scheme, Poincaré extension and point. At places outside this set and $p$, both the torsion and division torsors are finite étale over the local integer ring, hence unramified. The same one-motive gives all prime powers and all study primes. Changing $W$ by a scalar in $K^\times$ adds its ordinary torus Kummer class to the central entry and does not affect the calculation below. Alternatively the construction descends over $\mathbf Q$ after replacing $P$ by $2P$: the anti-invariant $JQ$ classifies an extension by the norm-one torus for $K/\mathbf Q$. The fiber obstruction for $P$ lies in $\mathbf Q^\times/N_{K/\mathbf Q}K^\times$, a group of exponent two. A rational lift of $2P$ in this extension gives the same reading up to an additional fixed factor two. Over $K$ no multiple of $P$ was necessary.

Write the Weil pairing additively and let
$$
 B(x,y)=e_n(x,Jy)\in\mu_n .
$$
Since the Rosati involution on $\mathcal O_K$ is conjugation, $\bar J=-J$. The form $B$ is symmetric and perfect when $p\nmid N(J)$. In upper triangular coordinates over $K(E[n])$ the central commutator of lifts of $(x,y)$ and $(x',y')$ is, up to the fixed sign,
$$
 B(x,y')-B(x',y).
 \tag{1}
$$
This follows by multiplying the two triangular matrices and subtracting their two central cross terms. Quotient coordinates are $x$ from $P$ and $y$ from $Q$, with $J$ already included in $B$. From a cohomological viewpoint the potential obstruction is the Weil cup of the Kummer classes of $P$ and $JQ$. It vanishes locally by isotropy of the local Kummer image, and globally by the Brauer local-to-global injection. The fixed semiabelian point supplies compatible lifts without any choice of cochains at successive levels.

## A common conjugating element

The image of $G_K$ on the full adelic Tate module of a CM elliptic curve as above is open in $\widehat{\mathcal O}_K^\times$ by complex multiplication. It contains the unrestricted product of unit groups away from a fixed finite set, with identity components at that set. The element whose component is $J$ away from this set and $1$ on it is thus realized by one $\sigma\in G_K$, after adding the prime divisors of the norm of $J$ to the set. In particular $\sigma$ acts by $J$ modulo $p^e$ for every remaining $p,e$.

More generally, if $\sigma$ acts by $t$ on $V$ and $g$ fixes $V$, the two quotient coordinates of $\sigma g\sigma^{-1}$ are $tx,ty$. Off-diagonal translations of $\sigma$ may alter its central coordinate but drop out of (1). Rosati then gives exactly
$$
 B(x,ty)-B(tx,y)
   =e_n(x,J(t-\bar t)y).
$$
At $t=J$ the coefficient $J(t-\bar t)=2J^2$ is a rational integer which is a unit at all the study primes retained here. This proves the reading. The use of the symmetric $B$ is essential to this calculation; the untwisted alternating Weil form in (1) would give $e_n(x,(t-\bar t)y)$ with a trace-zero coefficient at $t=J$. Conjugating the Frobenius changes the pairing by the cyclotomic action, which preserves its order. The determinant detects an actual local property independently of paths and of central lifts.

Over $K(E[n])$ the center is the entire group $\mu_n$ for these independent points and sufficiently large $p$. For completeness the linear translations of the two Kummer classes there fill $V^2$. At residual level this follows from CM-line independence of $P,Q$ in $E(K)$, the finite saturation index of their $\mathcal O_K$-span, and a nontrivial scalar killing the first cohomology of the abelian division-field group. The translation image is stable under the Cartan and hence under the algebra it spans, which is $\mathcal O_K/p$. Any proper residual image would yield a nonzero linear functional on one CM factor (or on the inert residue field) killing a nontrivial residual combination of the two points. The same argument after restriction to $K(E[p^\infty])$ gives the residual surjection there: an invariant divided point would define a residual cocycle on the abelian infinite torsion group, again killed by the same central scalar. Nakayama applied to the compact translations over this infinite field gives the full integral pair, hence all finite levels. Perfectness of $B$ in (1) now fills the center by commutators. Surjectivity is not needed for the pointwise formula.

Earlier Heisenberg constructions include [R2128](../notes/2026-12-11-fully-equivariant-unramified-heisenberg-lifts-of-two-original-strict-cm-classes-at-every-finite-precision.md), with one CM orientation and central character $\psi^2$. The determinant here uses the two complementary CM orientations, one fixed geometric point and a single conjugating element at all large study primes. It gives the ordinary determinant even at the auxiliary primes of [R2576](../notes/2026-12-12-a-same-prime-two-slot-artin-determinant-for-two-real-points-at-arbitrarily-large-fully-split-levels.md), whose abelian reciprocity formula reads a different, explicitly normalized first row. The present identity alone does not establish nonvanishing of that new central commutator on the particular supports selected by the mixed Artin product.
