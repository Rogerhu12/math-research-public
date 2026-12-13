# R3102 — Polynomially many unramified unit branches on the original 389 curve with simultaneous tests at split ideals

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-polynomially-many-unramified-unit-branches-on-the-original-389-curve-with-simultaneous-tests-at-split-ideals.md)。以下保留全部证明正文。

# Polynomially many unramified unit branches on the original 389 curve with simultaneous tests at split ideals

Let $A=389{\rm a}1$, let $p\equiv7\bmod8$ be a prime for which $389$ is inert in $K=\mathbf Q(\sqrt{-p})$, and fix an embedding of the algebraic numbers into $\overline{\mathbf Q}_p$. Write $C=\operatorname{Pic}(\mathcal O_K)$ and $h=|C|$. Use a primitive integral Brandt eigenfunction $\phi$ of $A$ at discriminant $389$. Let $x_a$, $a\in C$, be the reductions of one oriented orbit of maximal-order CM points at $389$. Set
$$
 c(a)=\phi(x_a),\qquad Y(\kappa)=\sum_{a\in C}\kappa(a)c(a)
 \quad (\kappa\in\widehat C).
$$
For all sufficiently large such $p$, and every $\epsilon>0$,
$$
  \#\{\kappa\in\widehat C:\ v_p(Y(\kappa))=0\}
                    \gg_{\epsilon,A}p^{\,1/1057-\epsilon}.           \tag{1}
$$
These are unramified characters on the original rank-two curve, with no auxiliary quadratic twist of $A$. The original trivial class character has $Y(1)=0$.

There is a simultaneous local refinement. Fix any list of distinct rational primes $l_1,\ldots,l_t\ne389$ and restrict to $p$ for which they all split in $K$. Choose either prime ideal $\mathfrak l_i$ above each $l_i$. For any fixed nonzero Laurent polynomial $P\in\mathbf Z[X_1^{\pm1},\ldots,X_t^{\pm1}]$, the bound (1), now with a constant depending on this fixed data, holds with the two simultaneous requirements
$$
 v_p(Y(\kappa))=0,\qquad
 v_p\big(P(\kappa(\mathfrak l_1),\ldots,\kappa(\mathfrak l_t))\big)=0.
                                                                    \tag{2}
$$
In particular the same polynomial lower bound holds with the orders of all the $\kappa(\mathfrak l_i)$ simultaneously greater than any prescribed fixed bound. The prime $2$ is automatically split. The compositum of the unramified fields cut out by the unit characters has degree at least the bound (1) over $K$.

For the additional ordinary primes with $a_p(A)\not\equiv\pm1\bmod p$, off a fixed finite set depending only on $A$, each character counted in (1) has a **unit two-variable Rankin measure** on the whole maximal abelian pro-$p$ extension $K^{\rm ab}_{\{p\}}/K$ unramified outside $p$. Its group is $\mathbf Z_p^2$. Specifically, for *every* finite character $\xi$ of this group, with $\operatorname{cond}_K(\xi)=\mathfrak p^s$,
$$
 L(A/K,\kappa\xi,1)\ne0,\qquad
 v_p\left(\frac{L(A/K,\kappa\xi,1)}{\Omega_A^+|\Omega_A^-|}\right)
                   =-\frac{s+1}{2}.                                 \tag{3}
$$
The signed periods are for primitive integral cycles and a minimal differential. For fixed $p$, the corresponding odd two-dimensional Artin components of the usual $\ell$-primary Selmer groups are finite, simultaneously at every finite $\xi$ and every sufficiently large ordinary prime $\ell$ inert in $K$ with $\ell\nmid h$. The argument at this second prime is given below.

## A norm argument at the moving discriminant prime

We use the archimedean bound for the **individual** periods coming from [Michel, Theorem 2 and the proof of Theorem 10, pp. 224–225](https://annals.math.princeton.edu/2004/160-1/p05):
$$
          |Y(\kappa)|\ll_{A,\epsilon}p^{1/2-1/2114+\epsilon}.         \tag{4}
$$
In the notation of his (6.2), the unnormalized period is a fixed multiple of a Gross-point coefficient, bounded by $p^{1/4}L(f\otimes g_\kappa,1/2)^{1/2}$ up to a fixed factor depending only on $f=f_A$. The level of $f$ is fixed, the theta representation has level $p$ and quadratic nebentypus of conductor $p$. The class group has odd order by genus theory since $-p$ is a prime discriminant. Thus every nontrivial character gives a cuspidal theta series. The trivial toric period vanishes by the Waldspurger formula and $L(A,1)=0$. For the positive complex nonvanishing method through first moments and subconvexity compare [Michel–Venkatesh](https://math.stanford.edu/~akshay/research/nonvanishing-Oct31.pdf).

Here the residue prime is the same varying prime as the discriminant. For large $p$, $h\ll\sqrt p\log p<p$, so the cyclotomic fields of values of the class characters are unramified at $p$. For each Galois orbit of $\kappa$ on which $Y(\kappa)\ne0$, these periods are conjugate algebraic integers. Evaluate the product over the orbit at the chosen $p$-adic embedding. The resulting nonzero rational integer has archimedean absolute value at most $(C_\epsilon p^{1/2-1/2114+\epsilon})^{|\mathcal O|}$. Every nonunit factor contributes at least one to the $p$-adic valuation. Consequently the fraction of units *in each such orbit* is at least
$$
              1/2+1/2114-\epsilon-O_{A,\epsilon}(1/\log p).           \tag{5}
$$
The integer-product argument also works for the periods multiplied by any fixed Laurent polynomial as in (2), since the roots on which the polynomial is evaluated have absolute value one at every archimedean embedding.

At level one, CM reduction equidistribution gives
$$
 \sum_{a\in C}|c(a)|^2\gg_A h,
$$
since $\phi$ is a fixed nonzero function on the finite supersingular set. With unnormalized Fourier transform, Parseval gives $\sum_\kappa |Y(\kappa)|^2=h\sum_a|c(a)|^2$. Use $h\gg_\epsilon p^{1/2-\epsilon}$ and (4) to obtain at least $\gg_\epsilon p^{1/1057-\epsilon}$ nonzero complex coefficients (adjusting the intermediate epsilons). Applying (5) proves (1). Distinct characters of an abelian extension form a set of size at most its degree, giving the claim on the degree of the compositum.

## The split-ideal tests are independent on the full CM orbit

Let $T_i c(a)=c(a\mathfrak l_i^{-1})$, so its Fourier transform is $\kappa(\mathfrak l_i)Y(\kappa)$. Multiplying $P$ by a monomial has no effect on the two unit tests or on the $L^2$ norm of its translate. We can arrange that its exponents are nonnegative. Put $M=\prod_i l_i^{d_i}$ for the maximal exponents $d_i$ in $P$.

On the finite supersingular set $X_0(M)^{\rm ss}$ in characteristic $389$, pull back $\phi$ by the maps sending an oriented cyclic $M$-isogeny to the elliptic curve at its vertex of divisor $D=\prod_i l_i^{j_i}$. The maps quotient by the unique subgroup of order $D$ in the indicated cyclic kernel. These oldforms are linearly independent in characteristic zero, for all $D\mid M$. Indeed they are translates of the local spherical newvector under the split diagonal elements at the $l_i$. In the isomorphic local representations under Jacquet–Langlands these are exactly the usual old translates of the newform. Their linear independence can be read on the classical side from the Fourier expansions of $f(Dz)$ for distinct $D$ (the least remaining initial exponent has nonzero coefficient). The nonzero normalization scalars for the individual translates do not affect independence. It follows that the linear combination with the coefficients of $P$ has strictly positive norm for the positive canonical mass on the finite supersingular set.

Choose the Heegner cyclic subgroup at each $l_i$ in the orientation which effects $\mathfrak l_i^{-1}$ on the class labels. This choice can be made at all the specified primes simultaneously by using the corresponding product of prime ideal powers as the CM level ideal (changing the ideal-action convention reverses all labels and is absorbed in that choice). At every individual divisor the CM vertex is then precisely $x_{a\prod_i\mathfrak l_i^{-j_i}}$. [Jetchev–Kane, Theorem 1.1](https://arxiv.org/abs/0908.3905) applies to this single oriented Galois orbit at fixed level $M$, including repeated prime factors in $M$. The CM conductor is one, all primes of $M$ split, and the reduction prime $389$ is inert and prime to $M$. Thus
$$
       h^{-1}\sum_{a\in C}|P(T_1,\ldots,T_t)c(a)|^2
              \ \longrightarrow\ \|P(T_1,\ldots,T_t)\phi\|_M^2>0.   \tag{6}
$$
There are only finitely many orientation choices for the fixed list. The conclusion applies to each. Each complex conjugate of its Fourier transform is bounded by (4) times the sum of the absolute coefficients of $P$. Applying Parseval to (6) and the same orbit norm argument yields the indicated number of $p$-unit products. The two factors in each product are integral at $p$, hence both are units. For a fixed integer $b\ge1$, take $P=\prod_i(X_i^{b!}-1)$ to obtain simultaneous orders greater than $b$.

## The inverse periods and the whole wild tower

The Frobenius at $389$ in the Hilbert class field acts on $C$ by inversion, since $389$ is inert in $K$ and $\operatorname{Gal}(H_K/\mathbf Q)$ is generalized dihedral. Acting on the CM orbit relative to its chosen origin changes $a$ to $a_0a^{-1}$ for a fixed $a_0\in C$. Its reduction acts on supersingular vertices by the degree-$389$ Frobenius correspondence, the quaternionic Atkin–Lehner involution at the discriminant. The eigenfunction $\phi$ has eigenvalue $w=\pm1$ under this involution. Therefore
$$
 c(a_0a^{-1})=w c(a),\qquad
 Y(\kappa^{-1})=w\,\kappa(a_0)^{-1}Y(\kappa).                        \tag{7}
$$
Both inverse periods are units at the *same* chosen embedding if either one is. The primitive conductor-one Waldspurger formula, [Cai–Shu–Tian, Theorem 1.2](https://arxiv.org/abs/1408.1733), gives
$$
 Y(\kappa)Y(\kappa^{-1})=
 \frac{\langle\phi,\phi\rangle\,\sqrt p}{8\pi^2(f,f)_{389}}\,
 L(A/K,\kappa,1).                                                     \tag{8}
$$
The rational norm of the primitive Brandt form is fixed. The modular parametrization of the fixed $A$ likewise compares $8\pi^2(f,f)_{389}$ with $\Omega_A^+|\Omega_A^-|$ up to a fixed rational factor. Equation (8) proves the unit augmentation required for (3).

For the integral convolution and the conductor normalizations we use [Van Order, §2, especially Lemmas 2.4–2.7, Proposition 2.8 and Theorem 2.9](https://arxiv.org/abs/1110.6197) as in [the complementary-curve calculation](../notes/2026-12-13-all-mixed-centers-and-their-exact-discriminant-valuation-in-the-ramified-complementary-389-tower.md). For clarity about retaining an unramified torsion character, the defining sum of the fundamental measures there is over the ring classes $a\in\operatorname{Pic}(\mathbf Z+p^n\mathcal O_K)$, prior to passage to the $\mathbf Z_p$-quotient. Multiply each summand by $\kappa(\operatorname{pr}_0 a)$, meaning the value on the image in $C$ under extension of ideals to $\mathcal O_K$. These are integral roots of unity, constant on every fiber in the distribution relations. Pushing the weighted sum to the pro-$p$ group therefore gives an integral measure with the same compatibility. Equivalently, this is the $\kappa$ component of the prime-to-$p$ torsion in the ring class variable. On evaluating at a finite angular character $\nu$ the theta series is exactly the one with coefficients weighted by $\kappa\nu$. The finite-character Rankin integral now interpolates $L(A/K,\overline{\kappa\nu}\,\bar\chi\circ N,1)$ for the cyclotomic variable $\chi$, with the same local formula. Replacing characters by their inverses is harmless by (7), and the precise conjugation convention has no bearing on (3). The ordinary congruence scalar of the rational form is a unit for these $p$ by the fixed-period comparison in the linked calculation (with no tame auxiliary twist).

The unique prime $\mathfrak p=(\sqrt{-p})$ is principal, so the unramified value of $\kappa$ at $\mathfrak p$ is one. The auxiliary smoothing integer $2$ has unit factor because $\chi_{-p}(2)=1$, a rational principal ideal has trivial $\kappa$ value, and every wild character is congruent to the trivial character. At the augmentation the normalizing square root of the theta conductor is $\sqrt p$, the normalized Artin root number is a unit, and the ordinary Euler factors are units since $a_p(A)\not\equiv\pm1$. Thus (8) gives a unit augmentation. The measure is a unit throughout the two-variable pro-$p$ Iwasawa algebra over the unramified coefficient ring. At a nontrivial $\xi$ the sole ramified place is $\mathfrak p$, the induced conductor is $p^{s+1}$, and its local primitive Gauss sum has valuation $s/2$ by complex conjugation at the unique prime of the $p$-power cyclotomic field. Tensoring by the locally trivial $\kappa_{\mathfrak p}$ leaves this calculation intact. All unramified correction factors from the global different are roots of unity. The conductor square root in the Rankin formula proves exactly (3).

## The arithmetic conclusion at independent primes

Put $\rho=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}(\kappa\xi)$. Genus theory gives odd $h$, and the tame class character is nontrivial since $Y(1)=0$. Consequently $\kappa^2\ne1$, and its prime-to-$p$ part prevents $\kappa\xi$ from being invariant under quadratic conjugation. Hence $\rho$ is irreducible, odd, and two-dimensional. Its Artin conductor is a power of $p$. Its splitting field $F$ is unramified away from $p$ and has degree dividing $2h^2p^m$ for some $m$. If $\ell\ne p$ is inert in $K$, a Frobenius element at $\ell$ interchanges the two induced character lines. Its eigenvalues are opposite roots of unity and are distinct modulo every prime above $\ell$ for odd $\ell$.

Now let $\ell\ge5$ be ordinary for $A$, inert in $K$, prime to $389ph$, and such that the $\ell$-adic image of the fixed non-CM curve $A$ is full. The Artin and elliptic conductors are coprime and neither is divisible by $\ell$. [Kings–Loeffler–Zerbes, Theorem 11.7.4](https://arxiv.org/abs/1503.02888) together with (3) proves finiteness of the $\rho$ multiplicity in the usual $\ell^\infty$-Selmer group over $F$, with coefficients in the ring of integers at the chosen $\ell$-adic embedding. The finite set of image exceptions depends only on $A$. Inert ordinary primes outside the finite exclusions have density $1/2$, and the same primes work for all the selected class characters and all wild characters at all levels for fixed $p$. The exact sequence with Mordell–Weil points shows that the rational Mordell–Weil multiplicity is zero and that the corresponding component of usual $\Sha[\ell^\infty]$ is finite.

This application keeps the rank-two rational component separate. At the discriminant prime $p$, the Artin representation is ramified; moreover $K\subset\mathbf Q(\mu_p)$, so the induced representation splits on the cyclotomic kernel. The cited independent-prime Selmer theorem does not supply a bound for the trivial class character or for the full rational $\Sha(A/\mathbf Q)[p^\infty]$.
