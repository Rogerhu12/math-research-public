# R2947 — Exact Hasse poles of the genuine angular weight-one forms on one fixed old modular curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-hasse-poles-of-the-genuine-angular-weight-one-forms-on-one-fixed-old-modular-curve.md)。以下保留全部证明正文。

# Exact Hasse poles of the genuine angular weight-one forms on one fixed old modular curve

Take the scalar forms and orientation of [the characteristic-zero lift](../notes/2026-12-13-one-characteristic-zero-lift-of-all-tame-first-readings-and-a-single-conjugate-prime-ideal-clearing-its-cm-denominators.md). We now work in characteristic equal to the auxiliary conductor prime $q$. On the canonical ordinary component at the marked line, the full set of odd angular weight functions has an injective reduction into the meromorphic weight-one forms on a single curve of fixed old level. Its filtration by maximum pole order at the supersingular divisor is explicit. The reduction of the calibrated integer of [the rational line theorem](../notes/2026-12-13-a-rational-integer-line-for-the-true-cm-readings-with-one-uniform-denominator-at-all-old-primes.md) is obtained by evaluating these same forms at the fixed old CM points.

Write $M$ for the allowed odd quotient order prime to $6$, $M\mid(q-1)$, with $M>1$. Use the place at which the marked CM subgroup is multiplicative. Write $A_q$ for the Hasse invariant and $\Theta$ for the characteristic-$q$ Katz operator with expansion $Q\,d/dQ$ and weight increment $q+1$. Fix prime-to-$q$ fine old level throughout. Every nontrivial angular character is represented at the chosen coefficient place by an exponent $0<r<q-1$ via $z\mapsto z^r$ on $\mathbf F_q^\times$. These are the nonzero multiples of $(q-1)/M$. For the full quotient prime to $6$ they are multiples of six, as also for every divisor of this quotient. Put
$$
          s=\min(r,q-1-r),\qquad l=q-1-2s,\qquad k=l+1=q-2s.              \tag{1}
$$
Here $s>0$, $0<l<q-1$, and $6\mid l$. For a generator $a$ of an old-prime-to-conductor ideal $\mathfrak a$, define the old weight-$l+1$ CM forms
$$
      G_l^{+}=\sum_{\mathfrak a}\Omega(\mathfrak a)a^l Q^{N\mathfrak a},
      \qquad
      G_l^{-}=\sum_{\mathfrak a}\Omega(\mathfrak a)\bar a^l Q^{N\mathfrak a}.
                                                                            \tag{2}
$$
They are independent of the generator. Conjugating ideals represents the second as a holomorphic Hecke theta series for the opposite old finite character and the same holomorphic infinity type. Their levels are bounded independently of $q,l$ since the finite parts are fixed and $6\mid l$.

## Reduction on the canonical branch

For the primitive scalar theta newform $\theta(\Omega\eta)$ let $F_r$ denote its reduction after inserting the canonical order-$q^2$ multiplicative subgroup on the ordinary curve. It is regular on the ordinary open by the canonical-branch integrality argument in the characteristic-zero lift, also for an individual theta eigenform with integral Fourier coefficients. Then
$$
          F_r=A_q^{-(s+1)}
              \begin{cases}
                \Theta^s G_l^{-}, & r=s,\\
                \Theta^s G_l^{+}, & r=q-1-s .
              \end{cases}                                                  \tag{3}
$$
Indeed, on an ideal prime to $q$ the reduction of $\eta(\mathfrak a)$ is $(a/\bar a)^r$ in the Lie residue embedding. It can be written $a^r\bar a^{q-1-r}$. This homogeneous expression vanishes for ideals divisible by either factor above $q$, since both exponents are positive. For $r=s$ it is $N(\mathfrak a)^s\bar a^l$, and for $r=q-1-s$ it is $N(\mathfrak a)^s a^l$. Thus the expansions in (3) agree. The numerator has weight $k+s(q+1)=1+(s+1)(q-1)$, the Hasse expansion is one, and the weight after division is exactly one. Expansion on the ordinary connected old curve proves equality there, and in particular gives its meromorphic continuation.

In terms of the unit-root ordinary derivative $\partial$, whose weight increment is two, one can write (3) as $A_q^{-1}\partial^s G_l^\pm$. Indeed on the ordinary locus $\Theta=A_q\partial$, and $\partial A_q=0$ by its expansion. Thus the expressions before dividing once by $A_q$ have the same old total weight $q$, although the old holomorphic weight and the derivative order vary with $r$.

## Sharp pole order in the odd angular subspace

The difference $B_l=G_l^{-}-G_l^{+}$ is nonzero modulo $q$. To see this, choose an integral split prime ideal $(z)$ where $\Omega((z))$ is a primitive cubic root and $(z/\bar z)^l\ne1\bmod\mathfrak q$. These conditions can be set simultaneously in a ray class: first prescribe a unit residue yielding the cubic value at the old conductor, and independently prescribe the pair of nonzero residues at $\mathfrak q,\bar{\mathfrak q}$ by the Chinese remainder theorem. A ratio with the indicated property exists since $0<l<q-1$. The powered condition is independent of the generator. Chebotarev gives degree-one primes in the class, away from the finite exclusions. The difference of the two split Fourier coefficients is, up to sign, $(\Omega((z))-\Omega((z))^{-1})(z^l-\bar z^l)$ and is nonzero at $q$.

The Katz filtration of $B_l$ is exactly $k$, since $0<k<q-1$ and the nonzero form cannot be divisible by the Hasse invariant. If a form has filtration $k'$ equal to its weight and $q\nmid k'$, then its $\Theta$ has filtration $k'+q+1$. This is the theta filtration theorem on a prime-to-$q$ fine modular curve. Geometrically the failure of Hasse divisibility is detected at a supersingular zero of the Hasse invariant by the nonzero weight factor in the theta operator. See Katz, *A result on modular forms in characteristic p*, in [Modular functions of one variable V](https://doi.org/10.1007/BFb0063944), and Katz, *p-adic properties of modular schemes and modular forms*, Section 4. During the first $s$ successive applications the tested weights are $k+i(q+1)\equiv-2s+i\bmod q$, $0\le i<s$, all nonzero. Thus $\Theta^sB_l$ is not divisible by $A_q$. Its quotient by $A_q^{s+1}$ has a pole of exact order $s+1$ at some supersingular point, and has no pole of larger order anywhere, since $A_q$ has simple supersingular zeros. By (3) this quotient is the actual antisymmetric pair $F_s-F_{q-1-s}$.

As $s$ runs over
$$
          \frac{q-1}{M},\ 2\frac{q-1}{M},\ \ldots,\
                  \frac{M-1}{2}\frac{q-1}{M},
$$
the orders $s+1$ are distinct. A linear combination of the antisymmetric pairs has maximum pole order equal to the largest order having nonzero coefficient; smaller-order terms cannot cancel its leading pole. The comparison applies in particular to every odd function $w$ on the angular quotient with values in $\mathbf F_q$. Fourier inversion is invertible there and the factor $2/(\beta-\alpha)$ in the theta expansion is a unit. Thus reduction on the fixed ordinary curve is injective on the full $(M-1)/2$-dimensional odd function space, with one-dimensional successive pole steps at precisely those orders.

For the centered integer representative of the logarithm, every nontrivial Fourier coefficient remains nonzero modulo $q$. Indeed with $h=(M-1)/2$ its unnormalized Fourier value at $u\ne1$, $u^M=1$, is $\sum_{i=-h}^h i u^i$. Apply $u\,d/du$ to $u^{-h}(1-u^M)/(1-u)$ at $u$, giving $-Mu^{-h}/(1-u)$. All the factors are units in $\mathbf F_q$. Its maximum supersingular pole order is consequently
$$
                          1+\frac{(q-1)(M-1)}{2M}.                         \tag{4}
$$

Finally the oriented CM points in the rational line theorem are ordinary in this characteristic and have the prescribed canonical subgroup at the chosen place. Formula (3), combined linearly with the finite Fourier coefficients of $w$, therefore computes their actual integral values modulo $\mathfrak q$ on the fixed old curve. Since $\bar\pi$ is a unit at that place, it computes the reduction of the rational integer there after the fixed factors of the rational line theorem, outside their fixed prime divisors. A pole at a supersingular point does not give a nonvanishing assertion at these specified ordinary CM points.
