# R3105 — Absolute zeta independence at all primes and depths, and the rational prime law of one original half field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-absolute-zeta-independence-at-all-primes-and-depths-and-the-rational-prime-law-of-one-original-half-field.md)。以下保留全部证明正文。

# Absolute zeta independence at all primes and depths, and the rational prime law of one original half field

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the [affine fields and their splitting densities](../notes/2026-12-13-sharp-minimum-splitting-density-in-a-family-of-degree-prime-power-fields-and-the-exact-size-of-the-families-attaining-it.md) on the density $1/64$ study set. At $N=p^b$ write $F=K(\sqrt p)$ and $V_b$ for the full strict group on $A[\bar\pi^b]$ over $K$. The degree-$N$ extensions $J_x/F$ are indexed by $x\in V_b$ with common normalized quadratic coordinate $z_b$. In particular $J_0$ uses only the canonical odd extension, and the fields for the square and nonsquare parts of the actual original graph use $x=\pm y_b$. We consider the ordinary **absolute** Dedekind zeta functions, of fields of degree $4N$ over $\mathbf Q$.

* Exactly the pair $x,-x$ gives the same absolute field up to isomorphism, and there are no further coincidences of zeta functions. With one representative per sign, the zeta functions are multiplicatively independent, simultaneously for **all** the indicated $p$ and $b$. In fact their rational prime coefficients are linearly independent over $\mathbf C$, even after ignoring any set of primes of natural density zero.
* Consequently the number of distinct absolute zeta functions at this level is $(1+j_b)/2$ with the multiplicity $j_b$ of the [cyclic count](../notes/2026-12-13-the-entire-usual-primary-at-every-precision-from-two-consecutive-conductor-counts-and-one-completion-of-a-cyclic-field.md). Among the fields continuing indefinitely it is
$$
                      \frac{1+p^{b(1+d_p)}}2,\qquad
                  d_p=\operatorname{corank}_{\mathbf Z_p}
                                         \Sha(A/\mathbf Q)[p^\infty].
$$
The calculations use a specified degree-$4N$ *reference field* and only rational primes in a simple Frobenius set. In particular one does not test the two conjugate halves against one another by their absolute zeta functions: these agree unconditionally.

Here is the exact prime test. At fixed $p,b$ take rational primes $\ell\nmid30p$ split in $K$ such that
$$
        p^b\mid\# A(\mathbf F_\ell),\qquad
        \left(\frac{\ell}{p}\right)=1,\qquad \ell\not\equiv1\bmod p .   \tag{1}
$$
Let $a_x(\ell)$ be the number of prime ideals of $J_x$ of norm $\ell$. If the order of $x$ in $V_b$ is $m$, the relative densities on (1) are
$$
\begin{array}{c|c}
 a_x(\ell)-a_0(\ell)&\text{relative density}\\ \hline
 -2N &(1-1/m)/N\\
 N   &2(1-1/m)/N\\
 0   &1-3(1-1/m)/N .
\end{array}                                                           \tag{2}
$$
For the square half, $m=p^{(b-k_p)_+}$ with $k_p=e_p+\frac12\ell_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$ in the earlier notation. Thus the first row alone, at any depth where it occurs, recovers the entire finite usual primary order given the rational localization index.

## A rational prime coefficient

At either prime over a split $\ell$ the two CM scalars are exchanged by conjugation and have product $\ell$. Under (1) exactly one of them equals one modulo $N$, since the other is nonidentity already modulo $p$. Orient the prime of $K$ so that $\bar\psi=1\bmod N$. In terms of the two independent CM coordinates the remaining scalar is an arbitrary unit reducing to a nonidentity square. The set has positive natural density
$$
                         \frac{p-3}{2(p-1)\varphi(N)}.
$$
Indeed the split condition costs a factor two, either orientation can realize the scalar one, and the second coordinate is as stated. The full two-line image over $K$ follows by the CM principal-ray prescription at the good study prime. The primes in (1) split completely in $F/\mathbf Q$.

At the two places of $F$ above the opposite orientation, the affine multiplier is nonidentity modulo $p$. Each has one fixed point. Above the selected orientation the multiplier is one. Choose one Frobenius lift $g$ there. The two translations, up to common scaling and signs which preserve their zero sets, are
$$
                      z_b(g)+x(g),\qquad z_b(g)-x(g).
$$
Indeed conjugation over $K$ by the quadratic involution changes sign only on the odd coordinate once the common coefficient action is removed. All translations at multiplier one are independent of changing cocycle representatives. Therefore the absolute coefficient is
$$
                 a_x(\ell)=2+N\big({\bf1}_{Z=L(x)}
                                      +{\bf1}_{Z=-L(x)}\big),           \tag{3}
$$
where $Z=z_b(g)$ and $L(x)=x(g)$. The involution also carries the normal closure and the complement of $J_x/F$ to those of $J_{-x}/F$, up to conjugation of the latter complement. Thus these two fields are isomorphic over $K$.

## Uniformity over the full abelian data

On (1), the law for (3) is that $Z$ is uniform in $R$ and $L$ is independently uniform in $\operatorname{Hom}(V_b,R)$. This follows already by varying over $G_{K^{\rm ab}}$. Indeed the restriction of the strict classes is injective on their full finite module by the scalar $-1$ argument, and the odd class retains order $N$ by the same argument. Their characters on this absolute group are homomorphisms. The odd class and even module have zero intersection: one can use a Galois element with $\bar\psi=1$ and $\chi=-1$ to separate the two, and $2$ is a unit. The joint image is the full dual of the direct sum. Otherwise its annihilator would give a nonzero linear combination restricting to zero, by perfect duality for finite abelian groups killed by $N$. On the coset of any one lift in the selected orientation the same assertion follows by translation; the initial evaluation on $V_b$ is itself linear since its coefficient character is trivial on this lift. This argument over the maximal abelian field implies the corresponding assertion on every finite abelian specification used here.

For densities one applies finite Chebotarev on a common normal closure including the conjugate actions. Restrict to elements with the stated scalar data. Averaging over the two orientations gives the same answer for (3), by conjugation; changing the choice above an orientation preserves (3). Conditional on $L(x)\ne0$, the three values $0,L(x),-L(x)$ are distinct, and (3) gives the first row of (2) at zero, the second at either other value. If $L(x)=0$ the difference always vanishes. Since $L(x)$ has a uniform image of order $m$, this proves (2).

## No further zeta coincidences even across the levels

Take a finite linear combination of the prime coefficients from the asserted collection, selecting one index per sign orbit. Suppose it is zero outside a density-zero set. Chebotarev implies that the corresponding permutation-character combination is identically zero on a common finite Galois group over $\mathbf Q$: a single exceptional conjugacy class there would already have positive density.

Choose one study prime in the combination and its largest occurring depth $b$. Restrict to one coset over $K^{\rm ab}$ of an element in $G_K$ with the oriented scalar data in (1). The translation actions for all the fields in the combination at a different study prime $p'$ factor on $G_{K^{\rm ab}}$ through a finite $p'$-group, also for the conjugate fields: over the abelian base only translations remain. The images for distinct study primes therefore form a direct product by coprimality. We may hold all the other prime data fixed while varying $(Z,L)$ freely. Each shallower field for the selected prime uses the reduction of $Z$ at its own depth and a linear evaluation at that depth. To see the latter dependence explicitly, coefficient inclusion $V_a\to V_b$ for $a<b$ is injective by absence of residual invariants and gives $p^{b-a}$ times the original evaluations in $R$. The odd coordinate reduces compatibly by the choice of normalization.

Use the normalized Fourier coefficient at frequency one in $Z\in R$, writing $\zeta=\exp(2\pi i/N)$. All terms from different primes and shallower levels disappear. By (3) the coefficients left, as functions of $L$, are
$$
                            \zeta^{L(x)}+\zeta^{-L(x)}.
$$
These functions are linearly independent for different sign orbits by character orthogonality on the full dual of $V_b$. The zero orbit gives the nonzero constant two. Therefore every scalar at this prime and largest depth vanishes. Repetition proves the claimed independence. A multiplicative relation of the absolute zeta functions would yield such a linear relation by logarithmic differentiation and uniqueness of Dirichlet series on $\Re s>1$.

The counts follow since the full finite group has order $j_b$ and its indefinitely liftable part has order $p^{b(1+d_p)}$ by the affine-field theorem. Both have odd order. The test still requires a nonzero difference from the canonical coefficient at some level for infinitely many different study primes. The independence statement treats distinct sign orbits and does not assert that the prescribed original index differs from zero.
