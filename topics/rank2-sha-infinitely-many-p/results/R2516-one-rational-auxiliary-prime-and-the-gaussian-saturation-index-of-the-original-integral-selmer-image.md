# R2516 — One rational auxiliary prime and the Gaussian saturation index of the original integral Selmer image

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-rational-auxiliary-prime-and-the-gaussian-saturation-index-of-the-original-integral-selmer-image.md)。以下保留全部证明正文。

# One rational auxiliary prime and the Gaussian saturation index of the original integral Selmer image

Fix $E=G_{137}$ or $G_{219}$ and $K=\mathbf Q(i)$. Draw a single good rational auxiliary prime $\ell$ splitting in the fixed field $F_0=K\mathbf Q(\sqrt{685},\sqrt{1095})$. For a sufficiently large study prime $p\ne\ell$ put $W_{\ell,p}\subset E(\mathbf F_\ell)[p^\infty]$ equal to the reduction image of the original compact usual Selmer group, using the canonical primary projection of the compact local Kummer group. Alternatively let $W_{\ell,p}$ be the primary projection of the actual rational point image. Write $O_p=\mathbf Z_p[i]$, acting by either choice of a place of $K$ at $\ell$. The subgroup $O_pW_{\ell,p}=W_{\ell,p}+[i]W_{\ell,p}$ and the following index are independent of this choice:
$$
                        J_{\ell,p}=[O_pW_{\ell,p}:W_{\ell,p}].
$$
For true rational points this index is exactly the $p$-part of $[\operatorname{red}_\ell E(K):\operatorname{red}_\ell E(\mathbf Q)]$. In the Selmer case only the original compact usual module over $\mathbf Q$ enters.

Write $R_p=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ for the Selmer index, or $R_p=2$ for the true point index. Put $R=R_p$ and
$$
          L_R(Q)=\frac{1}{Q-1}-\frac{1}{Q^{R+1}-1}.
$$
The quotient defining $J_{\ell,p}$ is cyclic of order $p^{b_p}$. Its exact distribution, relative to the fixed family of actual rational primes, is
$$
 \Pr(b_p\ge j)=c_{p,R}\,p^{-(R+1)(j-1)}\quad(j\ge1),\qquad
 c_{p,R}=
 \begin{cases}
 L_R(p)^2(p-1)/(p^R-1),&p\equiv1\bmod4,\\
 L_R(p^2)(p+1)/(p^R+1),&p\equiv3\bmod4.
 \end{cases}                                                     \tag{1}
$$
For one original curve these laws are independent over all sufficiently large rational study primes in the actual limiting distribution. There is only one rational auxiliary prime and no place labels or second prime to average over.

For the compact index define $J_Y(\ell)=\prod_{p>Y}J_{\ell,p}$, omitting $p=\ell$. It is an actual positive integer. The third moment of its limiting distribution is infinite precisely when at least one usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite for some $p>Y$. If all these coranks are positive, the third moment is $1+O(1/Y)$. Thus the assertion that this fixed curve works at infinitely many primes is equivalent to this moment being infinite for every sufficiently large cutoff $Y$. The moment is the supremum over bounded truncations of the limiting distribution.

## Why two conjugate observations give the square of the single index

As in [R2512](../notes/2026-12-12-the-full-integral-two-place-compatibility-index-and-the-third-moment-threshold-for-the-original-usual-primary.md), restrict the rational point or compact Selmer group to $K$ and take its $O_p$-span. At the two places of $K$ above the *same* $\ell$, identify each residue field with $\mathbf F_\ell$ and use a choice $I$ of the $[i]$ action at the first place. A rational original class has identical values at the two places, whereas $[i]$ on that class gives opposite values. The two separate images therefore both equal $H=W+IW$, where $W=W_{\ell,p}$, and the joint image is exactly
$$
                        \{(x+y,x-y):x\in W,\ y\in IW\}.
$$
For the true point version the equality with the full $K$-point images follows from $2E(K)\subseteq E(\mathbf Q)+[i]E(\mathbf Q)$ at odd $p$. Since $2$ is invertible, changing coordinates by half the sum and half the difference identifies the quotient of separate images by the joint image with
$$
                        (H/W)\ \oplus\ (H/IW)\simeq (H/W)^2 .
$$
The last isomorphism uses $I^2=-1$. In particular the index in this two-place construction is always a square. Its square root is the one-place index above.

There is a pointwise bound using just the ordinary Gaussian Frobenius. Write its endomorphism at $\ell$ as $\pi_\ell=a+bi$; the other orientation changes the sign of $b$. Frobenius acts as one on the residue group. The relations $(a-1)W+bIW=0$ pointwise and $(a-1)IW-bW=0$ show that both $b$ and $a-1$ kill $H/W$. In particular its exponent divides $d_\ell=\gcd(a-1,b)$, the first invariant factor of the finite residue group. The latter identification follows also from $\pi_\ell\equiv1\bmod d$ being equivalent to rationality of the full $d$-torsion for $d$ prime to $\ell$. Thus every nonzero $b_p$ requires full $p$-division splitting, even if $p$ is ordinary. In every instance below $H/W$ is cyclic, so the whole away-from-exceptions integer $J_Y(\ell)$ divides $d_\ell\le\sqrt\ell+1$. See also [Freiberg and Pollack, Lemma 2.1 on the first invariant factor of CM reductions](https://www.pollack-math.net/ellipticnote7.pdf).

## Ordinary and inert rows

The integral evaluation law from R2512 supplies the evaluations of the $R$ original generators as independent uniform translation coordinates at every finite precision, conditional on the linear Frobenius. For a local slot of residual size $Q$, write $e=v(\alpha-1)$ for its ambient local length. The actual image row has length $l$ with
$$
                      \Pr(l\ge j)=Q^{-(j-1)}L_R(Q).
$$
When this holds its normalized primitive row up to a unit is uniform on $\mathbf P^{R-1}(O/\mathfrak p^j)$. These assertions also follow directly by summing the probabilities $Q^{-e}(1-Q^{-R(e-j+1)})$ over $e\ge j$. Fractional-looking normalizations divide a common row content before using the actual individual image as target; in particular a row that is zero modulo $p$ can still have positive length.

For ordinary $p$ the two slots of $E(\mathbf F_\ell)[p^\infty]$ are separate cyclic $\mathbf Z_p$-modules. Their two Frobenius units and translation rows are independent. The $O_p$-span of $W$ is exactly the product of its two individual coordinate images, by the two idempotents; $W$ is the image of the same $\mathbf Z_p^R$ in both. In this pair of cyclic targets the quotient is cyclic, since the first primitive row is onto its individual image. Its length is at least $j$ exactly when both rows have length at least $j$ and their normalized projective points modulo $p^j$ agree. The projective cardinality is $(p^R-1)p^{(R-1)(j-1)}/(p-1)$. This gives the ordinary case of (1). Notice that the two slots in this calculation combine into one rational index $J_{\ell,p}$.

At inert $p$ put $O=\mathbf Z_{p^2}$, the unramified quadratic extension ring. At the second place above $\ell$, with its $O$-structure transported back to that at the first, the row is the Frobenius conjugate of the first row, up to a common unit change of target generator. Indeed complex conjugation acts semilinearly on the CM module and the classes are restricted from $\mathbf Q$. Equivalently, in a target coordinate for which the $O$-action at the first place is the scalar action, the $O$-action on the same rational group at the other place is its conjugate; applying coefficient conjugation identifies the two modules. The two lengths $l$ agree. Their joint quotient over $O$ is cyclic, and it has $O$-length at least $j$ precisely when $l\ge j$ and the projective row is fixed by coefficient conjugation modulo $p^j$.

The fixed projective points are precisely $\mathbf P^{R-1}(\mathbf Z/p^j)$. To see this, normalize any one unit coordinate to one; all the resulting coordinate ratios must be fixed, and the fixed ring in $O/p^j$ is $\mathbf Z/p^j$. The fraction of fixed projective points is
$$
                  \frac{p+1}{p^R+1}\,p^{-(R-1)(j-1)} .
$$
The preceding square identity identifies this cyclic $O$-quotient as an additive group with $(H/W)^2$. A cyclic quotient of $O$ of length $b$ has underlying group $(\mathbf Z/p^b)^2$, so $H/W$ is cyclic of order $p^b$. Multiplying the fixed fraction by $\Pr(l\ge j)=L_R(p^2)p^{-2(j-1)}$ yields the inert law. This dependence of the conjugate rows is essential at an inert study prime.

## Actual single-prime limit and the horizontal threshold

For any finite window, independence over the rational study primes follows from the joint finite-precision Cartan and translation distributions; unbounded local lengths are handled by truncating the elementary Frobenius tails. For the infinite window the first invariant factor bound above forces full division splitting at any contributing $p$. The unconditional ordinary-auxiliary tail for the fixed CM curve proved using Cojocaru's cyclicity sieve in [R2504](../notes/2026-12-12-the-actual-all-inert-prime-distribution-of-gaussian-point-generation-and-of-invisible-original-selmer-obstructions.md) applies to the full division fields for *all* sufficiently large $p$. It justifies passage to the infinite product law on rational primes. Each actual auxiliary contributes finitely many study primes.

For both splitting types $c_{p,R}\ll p^{-(R+1)}$ uniformly in $R\ge2$. From (1) the local $s$th moment of $J_{\ell,p}$ is
$$
              1+\frac{(p^s-1)c_{p,R}}{1-p^{s-R-1}}\qquad(s<R+1).
$$
It is infinite for $s\ge R+1$. At $s=3$ a single $R=2$ makes the moment infinite. If every tail primary has positive corank, parity for the original curves gives $R\ge4$ at each such prime and each local third moment is $1+O(p^{-2})$. Independence and monotone convergence for the limiting law finish the proof. The remaining global question is to obtain divergence in every tail for at least one fixed original curve. The upper bound by the explicit Frobenius invariant factor alone does not establish it.
