# R3042 — Simultaneous central units for the original quadratic twist and the weight-four CM companion on a Chebotarev set of density one sixty-fourth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-simultaneous-central-units-for-the-original-quadratic-twist-and-the-weight-four-cm-companion-on-a-chebotarev-set-of-density-one-sixty-fourth.md)。以下保留全部证明正文。

# Simultaneous central units for the original quadratic twist and the weight-four CM companion on a Chebotarev set of density one sixty-fourth

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $f(z)=\eta(3z)^8$, the weight-four CM newform of level $9$ corresponding to $\psi_A^3$. For $p\equiv1\bmod12$ write
$$
                   p=a_G^2+4b_G^2,\qquad a_G,b_G>0,\quad a_G\ \text{odd}.
$$
This is the unique Gaussian representation with the odd coordinate displayed first. For **every** such $p$ with $3\mid a_G$,
$$
                            L(f\otimes\chi_p,2)\ne0,                    \tag{1}
$$
where $\chi_p$ is the primitive quadratic character. Its central value normalized in the fixed local square class as below is a $p$-unit for all sufficiently large $p$ in this set. The condition $3\mid a_G$ cuts out one central Frobenius in a fixed dihedral extension of degree eight.

It can be imposed simultaneously with the [two-descent Chebotarev condition](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md) for $L(A^{(p)},1)\ne0$. The resulting set has natural density exactly $1/64$ among all rational primes. Thus on this set both $L(A^{(p)},1)$ and $L(f\otimes\chi_p,2)$ are nonzero and both indicated algebraic normalizations are units at the study prime. The first central unit is the [previous half-index theorem](../notes/2026-12-12-one-half-index-hermite-unit-is-equivalent-to-the-nonzero-quadratic-twist-central-value.md). The second is the separate weight-four factor needed when the two angular factors are shifted together by the genus character.

## A half-integral weight form at the square level

Write $\epsilon=\chi_{-3}$, $q=\exp(2\pi i z)$, and set
$$
 g(z)=\left(\sum_{a\ge1}\epsilon(a)a q^{a^2}\right)
                 \left(\sum_{\alpha\in\mathcal O_K}q^{4N\alpha}\right)
       =\sum_{m\ge1}c(m)q^m .
$$
The first factor is the harmonic unary theta series with odd primitive character $\epsilon$ of conductor three. It has weight $3/2$, level $36$ and character $\epsilon\chi_{-4}$ in the theta-multiplier convention. Indeed the polynomial $a$ has degree one and the sum is one half of the full theta sum over $\mathbf Z$. It is cuspidal by the harmonic theta transformation (the constant at a transformed cusp vanishes by the positive-degree harmonic polynomial). The second factor is the binary theta series for the Eisenstein norm evaluated at $4z$. It has weight one, level $12$ and character $\epsilon$. If $j_\vartheta$ is the theta multiplier on $\Gamma_0(4)$ then $j_\vartheta^2=\chi_{-4}(d)(cz+d)$. Consequently the product has **trivial** character and weight $5/2$ on $\Gamma_0(36)$. Its indices are $a^2\bmod4$, so it belongs to the Kohnen plus space. It is nonzero since $c(1)=1$.

The possible nonsquarefree odd part of the level matters here. By the general odd-level theorem of [Ueda, *On twisting operators and newforms of half-integral weight II*](https://doi.org/10.1017/S0027763000006589), every good-Hecke eigensystem in the Kohnen space corresponds to an integral-weight primitive form of odd level. The ordinary Shimura–Niwa level divides $36/2=18$, with squared character trivial, so that the primitive level divides $9$. The entire space $S_4(\Gamma_0(9))$ is one-dimensional: $X_0(9)$ has index $12$, four cusps, and no elliptic stabilizers; its genus is zero and the dimension formula in weight four gives one. Its basis is the indicated newform $\eta(3z)^8$ (equivalently the fixed conductor-$\sqrt{-3}$ CM theta newform). Thus every good-Hecke component of $g$ belongs to this same Shimura eigensystem, even if a half-integral eigenpacket is presented with multiplicity.

For squarefree indices we may therefore apply Waldspurger's theorem at this level. The level of $f$ is odd, its character is trivial, and the auxiliary character in Waldspurger's central value is trivial in weight $5/2$ with trivial nebentypus. A nonzero $c(d)$ at squarefree $d\equiv1\bmod4$ implies $L(f\otimes\chi_d,2)\ne0$. For two such indices $p,d$ in the same square classes in $\mathbf Q_2$ and $\mathbf Q_3$ one has
$$
        \frac{p^{3/2}L(f\otimes\chi_p,2)}
             {d^{3/2}L(f\otimes\chi_d,2)}
                     =\frac{c(p)^2}{c(d)^2}                            \tag{2}
$$
when $c(d)\ne0$. Here the power $3/2$ is twice the Fourier factor $n^{(5-2)/4}$. This is the same-local-class formula for any vector in the eigenspace; it does not require a multiplicity-one claim about that space. See [Waldspurger's theorem, as stated with its hypotheses in Purkait, Theorem 7 and Corollary 5.2](https://www.math.titech.ac.jp/top/~purkait/Paper2_ExplicitWaldspurger.pdf#page=7).

## A parity test at every split prime

For $p\equiv1\bmod12$ the variable $a$ in a contribution to $c(p)$ is positive and odd, and $m=(p-a^2)/4$ is positive. The coefficients with $3\mid a$ vanish. For all other $a$ the multiplicity of $m$ in the second factor is $6\sum_{d\mid m}\epsilon(d)$, by the class number and six units of $\mathcal O_K$. Modulo two this divisor sum is odd exactly when the prime-to-three part of $m$ is a square. Thus $6\mid c(p)$, and its quotient modulo two is the parity of the total number of solutions of the two equations
$$
        p=a^2+4t^2,\qquad p=a^2+12t^2,\qquad a,t>0,\quad 3\nmid a .
$$
They correspond to the two parities of $v_3(m)$ and are disjoint as representations of the same positive $m$. In both equations the coefficient $\epsilon(a)a$ is odd.

The first equation contributes $1$ if $3\nmid a_G$ and zero otherwise. The second always contributes exactly $1$. For the latter assertion, a prime $p\equiv1\bmod3$ splits in $\mathcal O_K$. In each of the two conjugate prime ideals, a generator can be made congruent to $1\bmod2\mathcal O_K$ by a unit, uniquely up to sign because $\mu_6\to\mathbf F_4^\times$ is onto with kernel $\{\pm1\}$. Such a generator lies in $\mathbf Z[\sqrt{-3}]$. This yields just one representation $p=x^2+3y^2$ with positive coordinates, since the two ideals are conjugate. Now $p\equiv1\bmod4$ forces $x$ odd and $y$ even, and $3\nmid x$. This proves the claim. In particular
$$
                  c(p)/6\equiv 1+\mathbf1_{3\nmid a_G}\pmod2 .         \tag{3}
$$
It proves (1) when $3\mid a_G$. For $p\equiv1\bmod24$ take $d=1$ in (2); for $p\equiv13\bmod24$ take $d=13$. The latter has $c(13)=6$ since only $a=1$, $N\alpha=3$ contributes. The quotients $p/d$ are squares locally at both primes dividing $36$. The fixed denominator on the left of (2) is nonzero in both cases.

Finally the [Blomer–Harcos character-aspect subconvex bound](https://arxiv.org/abs/0904.2429) gives $|L(f\otimes\chi_p,2)|\ll_f p^{1/2-\eta}$ for some $\eta>0$ after fixing the epsilon in the bound. Equation (2) gives $|c(p)|\ll_f p^{1-\eta/2}$. Thus each nonzero $c(p)$ here is prime to $p$ for sufficiently large $p$, proving the claimed unit assertion for the exact algebraic normalization (2).

## The joint Frobenius set

Let $D$ be the ring class field of conductor six of $\mathbf Q(i)$, with discriminant $-144$ for the order. The reduced primitive positive binary forms are $[1,0,36]$, $[4,0,9]$, and $[5,\pm4,8]$. The last pair represents distinct inverse classes, so the class group has order four and is cyclic; the middle form represents its unique nontrivial element of order two. These four forms follow immediately by $|b|\le a\le c$, $b^2-4ac=-144$ and primitivity. Thus $D/\mathbf Q$ is dihedral of order eight. The middle form represents precisely the primes $p=4b^2+9x^2$ away from $6$, which are $1\bmod12$ and have $3\mid a_G$. They correspond to the central involution. The field $D$ contains $K$: the quadratic character $\chi_{-3}$ of the norm from $\mathbf Q(i)$ factors through the ring class group, since a generator congruent to a rational unit modulo six has norm a square modulo three. It is nontrivial, for example on the ideal $(2+i)$ of norm five.

Let $\mathcal M$ be the joint field obtained by adjoining $A[2]$ and all the halves of each of the two fixed rational basis points of $A$, as in the cited two-descent calculation. Its group is $V^2\rtimes S_3$, $V=\mathbf F_2^2$ the natural module, and its quadratic quotient gives $K$. Every quotient which is a $2$-group kills a $3$-cycle and then its commutators with $V^2$, which are all of $V^2$. Thus its maximal $2$-group quotient is precisely the sign quotient. It follows that $\mathcal M\cap D=K$. The central involution of $D/\mathbf Q$ fixes $K$ and specifies the required progression. Conditional on this element, Frobenius on $\mathcal M$ is uniform in $V^2\rtimes A_3$. The identity linear part has fraction $1/3$. Among the sixteen ordered translations, six are independent; these are exactly the remaining conditions in the original two-descent set. This gives absolute density $(1/8)(1/3)(6/16)=1/64$.

For these primes the [halfway point-lattice theorem](../notes/2026-12-13-the-prescribed-halfway-conjugate-has-zero-entire-usual-sha-and-is-the-full-local-point-lattice-through-every-wild-layer.md) already gives zero entire usual primary for the specified conjugate and all its wild layers. Equations (1)–(3) concern the other, weight-four analytic input for the fixed unmodified angular differential. They do not assert a central nonzero value for the untwisted original elliptic curve.
