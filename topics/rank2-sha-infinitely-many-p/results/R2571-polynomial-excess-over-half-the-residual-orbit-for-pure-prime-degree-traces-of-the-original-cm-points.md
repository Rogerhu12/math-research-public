# R2571 — Polynomial excess over half the residual orbit for pure prime-degree traces of the original CM points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-polynomial-excess-over-half-the-residual-orbit-for-pure-prime-degree-traces-of-the-original-cm-points.md)。以下保留全部证明正文。

# Polynomial excess over half the residual orbit for pure prime-degree traces of the original CM points

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$ and $H_c$ be the ring class field of conductor $c$ over $K$. For $q\equiv-1\bmod120$ prime, let $W_q$ be the full old torus sum on $A$ at a single downward $q$-line. We use the [two-cubic-twist construction, Sections 2–5](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md). A fixed integral multiplier clearing the old normalization in the [signed formula](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) may be included in $W_q$. All the height constants below allow this multiplier.

Write $\Delta=\operatorname{Gal}(H_{90q}/H_{90})=\langle\sigma\rangle$ of order $q+1$. For a prime $p\mid q+1$ put $g=(q+1)/p$, $C=\Delta/\langle\sigma^p\rangle$, and take the ordinary, integral point trace
$$
 T=\sum_{b=0}^{g-1}\sigma^{pb}W_q \quad\in A(H_{90q}^{\langle\sigma^p\rangle}).
$$
Use bars for reduction of the torsion-free group $M=A(K^{\rm ab})/A(K^{\rm ab})_{\rm tors}$ modulo $p$. Let $L=\dim_{\mathbf F_p}\mathbf F_p[C]\bar T$ in $M/pM$. Fix any $b>2/3$. For all sufficiently large $q$ with $p\ge q^b$, the following bounds hold uniformly:
$$
 \begin{split}
 &T\text{ is nontorsion},\qquad \widehat h(T)\ll g^2\log q,\\
 &2L-p\gg \min\left\{\sqrt p,\frac{p^3}{q^2\log q}\right\}.
 \end{split}                                                    \tag{1}
$$
In particular the symmetric tensor
$$
 \mathcal T=\sum_{a=0}^{p-1}\sigma^a\bar T\otimes\sigma^a\bar T
 \quad\in (M/pM)\otimes_{\mathbf F_p}(M/pM)
                                                                    \tag{2}
$$
has rank exactly $2L-p$. There are $\gg X^{0.67}/\log X$ distinct $p$ with witnesses $q\asymp X$ for which the rank is $\gg X^{0.01}/\log X$. For some fixed $\eta>0$ the same bound holds for at least $X^{\eta/2}$ different witnesses of each retained $p$. The constants throughout may depend on the fixed old data.

## The actual trace is nontorsion

Take a nontrivial character $\theta$ of $C$. For the range under consideration $p^2>q+1$ and $p$ is prime to the fixed old group order. Hence $\theta$ extends uniquely to the character of $p$-power order of $\operatorname{Gal}(H_{90q}/K)$ with that restriction. It is trivial on the image of the product of the old local torus groups, of order dividing $324$. As a ring class character its conductor outside the fixed old primes is exactly $q$.

Recall the parametrizing curve $X_0':y^2=x^3+25$, the order-three character $\Omega$ of $K(\sqrt[3]{3})/K$, and the two cubic isomorphisms $t_i:X_0'\to A_i$, with $A_1=A$ and $A_2:y^2=x^3+2025$. On each of the two CM coefficient embeddings the product for $X_0'/K$ with character $\Omega^{\pm1}\theta$ factors into two self-dual CM Hecke $L$-functions, up to complex conjugation and inversion of the angular character. Their old factors range over a fixed list. Indeed base change of the dihedral representation is the sum of the two conjugate CM characters, and twisting by $\Omega^{\pm1}$ gives, up to conjugation, the characters of $A_1$ and $A_2$. At $q$ their angular kernels have size $g$. Choose $1-b<\delta<1/3$; then $g\le q^\delta$ for large $q$. The [squarefree angular inverse theorem](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) gives minimal central order for each factor.

We check the product sign and the test on the chosen line. The old local projections for $\Omega$ and $\Omega^{-1}$ are the nonzero ones in the two-cubic-twist construction. The new character is trivial at the old nonsplit places. At other good places away from $q$ the spherical test for an unramified character has nonzero local factor. At $q$ the $q+1$ adjacent translates of the unit spherical vector have common off-diagonal inner product, since distinct neighbors have distance two. Their sum is zero by $a_q(X_0')=0$, so the off-diagonal inner product equals $-1/q$. The unramified nonsplit torus permutes these neighbors regularly modulo the units stabilizing one neighbor. Every nontrivial character in this permutation action therefore has nonzero projection of each individual adjacent vector. Thus the split-algebra toric tests hold at all finite places, and the archimedean place has the weight-two Gross–Zagier sign. The Saito–Tunnell sign product gives global sign $-1$, so exactly one of the two factors has order one. With these test vectors the [Gross–Zagier formula on Shimura curves](https://doi.org/10.23943/princeton/9780691155913.003.0001) gives a nonzero projected point of $X_0'$ for $\Omega\theta$ and likewise for $\Omega^{-1}\theta$.

To identify the target, pull the two full old sums back by $t_i^{-1}$ and split $X_0'(H_{90q})\otimes\mathbf C$ by its two CM embeddings. The coefficients of the old translate in the two slots are $\Omega^{i}$ and $\Omega^{-i}$, in either order, since $t_i^{-1}t_i^{\rho}$ is the corresponding cubic automorphism. Consequently the two sums together, followed by the $\theta$-projection at $q$, contain both slots of each of the preceding toric projections. Explicitly, imposing the old cubic character on one slot selects its corresponding $i$, while on the conjugate slot it selects $3-i$. The full global toric projector is obtained this way because the old local images and $\Delta$ generate the ring class Galois group. The second old sum itself vanishes on every one-source component by the exact parity identity in the two-cubic-twist construction. The $\theta$-part of the first old sum is therefore nonzero. Averaging over $\langle\sigma^p\rangle$ multiplies that part by $g$; hence $T$ is nontorsion. The full $\Delta$-norm of $W_q$ vanishes by the same Hecke relation, giving $N_C T=0$.

The source of the old full-level point has conductor $2q$ and $W_q$ is evaluated by a fixed morphism. The [stable CM conductor formula](https://doi.org/10.1186/s40993-017-0077-7) gives $h_F=O(\log q)$, including the inert local correction. The Faltings and $j$ height comparison gives $h(j)=O(\log q)$, and the fixed-curve height comparison gives $\widehat h(W_q)=O(\log q)$, as in the [individual CM point calculation](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md). The triangle inequality for $\sqrt{\widehat h}$ gives the first height bound in (1).

## Saturation inside the abelian extension

The rational space $V=\mathbf Q[C]T$ is one copy of $\mathbf Q(\zeta_p)$ because $N_CT=0$ and $T\ne0$ rationally. Put $\mathcal L=V\cap M$ inside $M\otimes\mathbf Q$. It is a full lattice. Indeed the Néron–Tate form on $V$ is positive definite, as can be seen inside the Mordell–Weil group of the finite field of definition of a basis. By [Baker and Silverman, Theorem 0.1](https://arxiv.org/abs/math/0312393), every nonzero difference in $\mathcal L$ has height at least a fixed $c_A>0$, independent of $p,q$. Thus the subgroup is discrete in $V\otimes\mathbf R$ and spans it. Any Galois lift of $\sigma$ acts on $V$ via $C$ and preserves $\mathcal L$. This makes $\mathcal L$ a rank-one fractional ideal over $\mathcal O=\mathbf Z[\zeta_p]$. Its reduction modulo $p$ injects into $M/pM$ by the definition of saturation.

Put $d=p-1$, $\lambda=1-\zeta_p$, and let $i$ be the valuation of $T$ relative to the $\mathcal O_\lambda$-lattice $\mathcal L_\lambda$. The quadratic Gauss element $G=\sum_{a=1}^{p-1}(\frac ap)\sigma^a$ acts on $V$. The finite Gauss identity gives $G^*G=p$, where the adjoint is induced by $\sigma\mapsto\sigma^{-1}$ for the Néron–Tate pairing. In $\mathcal O$, $G$ generates $\lambda^{d/2}\mathcal O$ because $G^2=(\frac{-1}p)p$. If $i\ge d/2$, then $T/G\in\mathcal L$, by testing at every prime. Its height is $\widehat h(T)/p=o(1)$, contrary to the fixed lower bound. Hence $J=d/2-i>0$, and $L=d-i=d/2+J$ by the cyclic module calculation in $\mathcal L/p\mathcal L$.

## Short integral multipliers give a power saving

Suppose $1\le J\le\sqrt p$ and set $k=4J$. For large $p$ there are more than $p^J$ subsets of size $k$ of $\{0,\ldots,p-2\}$. Indeed their number is at least $((p-1)/k)^k$, and $(p-1)/k>p^{1/4}$ uniformly in this range. Store for such a subset the $J$ residues $\sum_{s}\binom{s}{h}\bmod p$, $0\le h<J$. A collision gives a nonzero polynomial $B=\sum b_s X^s$ of degree at most $p-2$, with $\sum b_s^2\le2k$, $B(1)=0$, and $B(X)\in(p,(X-1)^J)$ in $\mathbf Z[X]$. Consequently $B(\zeta_p^a)\in\lambda^J\mathcal O$ for every $a\in\mathbf F_p^\times$, and each value is nonzero by the degree bound. Each point
$$
 V_a=B(\sigma^a)T/G
$$
therefore belongs to $\mathcal L$ and is nontorsion. Parseval on $\mathbf F_p$ gives
$$
 \frac{1}{p-1}\sum_{a=1}^{p-1}|B(\zeta_p^a)|^2
    =\frac{p}{p-1}\sum_s b_s^2.
$$
Complex-diagonalize the invariant height form on $V$. Every character in it is nontrivial, so the same average applies in each slot. It follows that
$$
 c_A\le \frac{1}{p-1}\sum_a\widehat h(V_a)
 \le \frac{2k}{p-1}\widehat h(T).
$$
Thus $J\gg p/\widehat h(T)$ if $J\le\sqrt p$; the complementary range gives (1) directly.

## The rank of the invariant tensor

Use the basis $e_h=(\sigma-1)^h\bar T$, $0\le h<L$. In its tensor square the coefficient matrix of (2) has entries $\sum_{a=0}^{p-1}\binom ah\binom aj$. They vanish for $h+j<p-1$ by summing a polynomial over $\mathbf F_p$, and equal $-1/(h!j!)$ when $h+j=p-1$. All rows and columns with index $<p-L$ vanish. The remaining square of size $2L-p=2J-1$ has nonzero antidiagonal and zeros below that degree, giving the asserted exact rank. The fixed-progression [published shifted-prime bound](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) gives the counts with $p>X^{0.67}$. To keep $q\asymp X$, remove $q<cX$ for a sufficiently small fixed $c>0$ before the small-fiber deletion: these cost $O(cX/\log X)$ out of a fixed positive proportion of $X/\log X$ pairs. The same counting proof retains the two asserted multiplicities. For $q\asymp X$ take any fixed $b$ strictly between $2/3$ and $0.67$ when applying the analytic input. Formula (1) with the actual $p,q$ gives the stated $X^{0.01}/\log X$.

Finally the complete first derivative folds integrally modulo $p$ to $D_p\bar T$, with $D_p=\sum_{a=0}^{p-1}a\sigma^a$, since all lifts of $a$ modulo $p$ carry coefficient $a$ modulo $p$. On $V$, $(\sigma-1)D_p=p$. Thus $D_p\bar T\ne0$ in $M/pM$ exactly when $i=0$, equivalently when (2) has its maximal rank $p-2$. Such a witness forces $c(p)$ to be a unit by the signed formula and hence $\Sha(A/\mathbf Q)[p^\infty]=0$ at good nonexceptional $p$. The lower bound proved here leaves open whether the maximal rank occurs for infinitely many $p$.
