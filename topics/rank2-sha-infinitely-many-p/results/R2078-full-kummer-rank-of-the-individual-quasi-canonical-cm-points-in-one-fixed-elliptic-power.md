# R2078 — Full Kummer rank of the individual quasi-canonical CM points in one fixed elliptic power

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md)。以下保留全部证明正文。

# Full Kummer rank of the individual quasi-canonical CM points in one fixed elliptic power

Let $X,J,P_0,P_\zeta,\omega_C,\omega_V$ be the fine curve, Jacobian, and original marks and two differentials of [the shifted ordinary quotient](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md). Fix $K=\mathbf Q(\sqrt{-3})$ and $E_1:y^2=x^3+1$. We exhibit a fixed elliptic power carrying both readings, and prove saturation in a maximal abelian field at every sufficiently large study prime for each individual primitive CM point.

## A fixed CM quotient and the old markings

The two weight-two forms are the binary harmonic series $\sum H_S(a)\bar a Q^{Na}$, $S=C,V$, with the actual finite old tables. Split each periodic table on the old gcd strata. On a given stratum $a=\alpha b$ with $b$ prime to the remaining old modulus, the prefactor $\bar\alpha$ and dilation $Q\mapsto Q^{N\alpha}$ are fixed. Fourier expansion of the residual-unit function is a finite linear combination of finite characters. Summing over the six associates kills terms whose finite character times $\bar b$ is nontrivial on units. The survivors are old translates of theta series of algebraic Hecke characters of $K$ of type $(0,1)$ or, on conjugating the lattice label, $(1,0)$. The common finite root phase from the variable change is part of the table before this decomposition. In particular no weight-two non-CM constituent occurs in either differential.

Take the isogeny quotient $A$ of $J$ consisting of the fixed CM isotypic factors needed for these finite old translates, enlarged to include coefficient conjugates and the contributing old copies. There is a fixed number field $F\supset K$ over which
$$
                             A\ \sim_F\ E_1^d .                        \tag{1}
$$
Indeed the Hecke character of every newform in the list, or its conjugate, differs from the CM Hecke character of $E_1$ by a finite-order character; their infinity types agree. Pass to a fixed common field killing all these finite characters and their coefficient conjugates, containing $K$ and the fields of definitions of $X,P_0$ and all maps in question. The usual weight-two CM theta representations restricted to that field have constituents exactly the two CM lines of $E_1$, with multiplicities. More explicitly use Frobenius traces in the compatible system: at an unramified prime of this field the two Hecke values of each orbit factor become precisely the Frobenius eigenvalues of $E_1$, repeated according to its dimension. Thus $A$ and $E_1^{\dim A}$ have identical semisimple rational Tate representations there. The isogeny theorem gives (1). All choices of isogenies and their finitely many primes of bad degree are fixed once.

Choose $d$ independent maps $f_i:J\to E_1$ realizing the quotient and isogeny, and write $f_i(P)$ for $f_i([P-P_0])$ on $X$. With $\omega_E$ a fixed invariant generator on $E_1$, there are fixed algebraic coefficients with
$$
             \omega_S=\sum_{i=1}^d c_{S,i}f_i^*\omega_E,\qquad S=C,V. \tag{2}
$$
Enlarge $F$ to contain them. The two rows in (2) are independent because $g_C$ has order six at $P_0$ and $g_V$ is a unit there, with the first nonzero coefficient from the two original Hermite expansions. In particular $d\ge2$. We assert no projection-to-zero statement about the entire CM divisor in a complementary non-CM quotient of $J$. The two stated differential evaluations annihilate that complement. Nor is an arbitrary coefficient $c_{S,i}\in F$ claimed to be a CM endomorphism.

For $N=p^n$ on the original strongly split ray and every primitive $N$th root $\xi$, the point $P_\xi$ is algebraic in $F^{\rm ab}$. This follows from CM reciprocity for the fixed fine tame level and the order $\mathbf Z+N\mathcal O_K$: the CM point with its chosen prime-to-$p$ marking belongs to an abelian extension of its reflex field $K$, up to the fixed field of the curve and base marking. Compositum with $F$ preserves abelianness over $F$. Equivalently use the proper ideal and fixed-level description of [Brakočević, Lemma 8.2](https://arxiv.org/abs/1007.5124). Put $X_{\xi,i}=f_i(P_\xi)\in E_1(F^{\rm ab})$. Here we keep the actual point, not a chosen representative in its Galois orbit.

## Uniform Gram bounds and the prime of divisibility

Put $h_X=h(j(P))/\deg(j:X\to\mathbf P^1)+O(1)$, the height of a fixed rational divisor of degree one. For primitive split conductor $N=p^n$,
$$
                        h_X(P_\xi)\asymp\log N                         \tag{3}
$$
uniformly in $p,n,\xi$ once $N$ is large. Indeed the conductor adjustment of the stable Faltings height from the maximal order is exactly $\frac12\log N$ because the conductor prime splits in $K$; the local correction proportional to $1-\chi_K(p)$ is zero. The comparison of stable Faltings and absolute $j$-heights has error $O(\log(2+h(j)))$, which proves (3). See [the stable CM conductor formula, Theorem 1.3](https://doi.org/10.1186/s40993-017-0077-7) and [Habegger's singular-modulus height comparison](https://arxiv.org/abs/1402.1632).

Take an integral basis $1,\varpi$ of $\mathcal O_K$, and the $r=2d$ fixed maps $h_i$ consisting of $f_i$ and $[\varpi]f_i$. They are $\mathbf Q$-linearly independent modulo constants, since the $f_i$ are $K$-independent and all maps take $P_0$ to zero. For their Néron height pairing on a point $P$ we have entrywise
$$
            \langle h_i(P),h_j(P)\rangle
                      =D_{ij}h_X(P)+O(\sqrt{1+h_X(P)}).              \tag{4}
$$
Here the positive definite rational matrix $D$ is the degree pairing of the maps, with the fixed symmetric ample bundle of $E_1$. To see this, pull back that bundle under each $h_i$ and each $h_i+h_j$, subtract the degree times the chosen divisor of degree one on $X$, and polarize. The error for a degree-zero divisor is $O(\sqrt{1+h_X})$: after the Abel map to $J$ it is, up to $O(1)$, a pairing with one fixed point of the dual Jacobian, and Cauchy–Schwarz and ampleness give the bound. There are only finitely many such maps. The degree quadratic form is nonnegative, and every nonzero integral vector gives a nonconstant homomorphism on the Abel curve and hence a positive degree. Since its entries are rational it is positive definite. This gives constants $c,C>0$ with
$$
 c(\log N)\|\mathbf a\|^2\le
 \widehat h\left(\sum_{i=1}^{r}a_i h_i(P_\xi)\right)
 \le C(\log N)\|\mathbf a\|^2,\qquad  \mathbf a\in\mathbf Z^r,       \tag{5}
$$
for all sufficiently large $N$. In particular these $r$ individual actual points are independent in characteristic zero.

There is a constant $C_1$ independent of $N$ and the rational prime $q$ such that, whenever $q>C_1(\log N)^d$, the reductions of these $r=2d$ points are linearly independent in
$$
                         E_1(F^{\rm ab})/qE_1(F^{\rm ab}).             \tag{6}
$$
Suppose otherwise and form the full rank lattice of $\mathbf a\in\mathbf Z^r$ for which $\sum_i a_ih_i(P_\xi)\in qE_1(F^{\rm ab})$. It contains $q\mathbf Z^r$ and has index at most $q^{r-1}$. A Euclidean Minkowski bound gives a nonzero vector of length at most $C_r q^{1-1/r}$. By the lower bound in (5) its point is nontorsion. By (5) any division by $q$ of this point in $E_1(F^{\rm ab})$ would have height at most $C C_r^2(\log N)q^{-2/r}$. The [Baker–Silverman height theorem, Theorem 0.1](https://arxiv.org/abs/math/0312393) gives a strictly positive lower bound for every nontorsion point in this entire field, depending only on the fixed $E_1,F$. This proves (6). Torsion does not affect the assertion: $E_1$ has CM defined over $F$, so its whole torsion field is abelian over $F$ and has all the required division of torsion. In particular (6) holds for $q=p$, $N=p$ at all sufficiently large study primes, and uniformly on $N=p^n$ whenever $p>C_1(n\log p)^d$.

## The two actual split Kummer extensions

Return to split $q$ satisfying the bound in (6), write $q=\alpha\bar\alpha$, and remove fixed isogeny primes. The entire $E_1[q]$ is rational over $F^{\rm ab}$. For each of $\lambda=\alpha,\bar\alpha$, the compositum
$$
        F^{\rm ab}\big([\lambda]^{-1}X_{\xi,1},\ldots,
                                [\lambda]^{-1}X_{\xi,d}\big)
                    /F^{\rm ab}
$$
has degree exactly $q^d$. Indeed the free rank-$d$ span of the $X_{\xi,i}$ over $\mathcal O_K/q$ in (6) is the direct sum of its two residual idempotent parts. A relation modulo $[\lambda]E_1(F^{\rm ab})$ would give a nonzero relation in (6) by multiplying by $[\bar\lambda]$, which is a unit on the $\lambda$-component. Thus the $d$ Kummer classes modulo $\lambda$ are independent. The Kummer target $E_1[\lambda]$ is one dimensional over $\mathbf F_q$ with trivial Galois action on this base; evaluating all $d$ independent homomorphisms gives full image $\mathbf F_q^d$. This proves the asserted degrees separately and requires no linear-disjointness assumption for the two resulting extensions. In fact the same closed-subgroup argument gives full image in the corresponding $d$ copies of the $\lambda$-adic Tate line in the infinite division tower: a closed $\mathbf Z_q$-submodule of $\mathbf Z_q^d$ surjecting modulo $q$ is the whole module.

The information in (5)–(6) concerns a single CM orbit point with **all** the fixed CM coordinates, uniformly in the conductor and study prime. The signed class $Z_{\omega,p}$ instead combines its conjugates. Its local logarithm in the specified $\omega_C$ direction remains the quantity in the preceding geometric test.