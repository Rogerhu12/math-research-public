# Superpolynomial separation from the ternary field and every other actual rotation field

For a non-CM $E/\mathbf Q$ choose any collection of attained nonsplit-normalizer levels at distinct primes above 37. Let $P_K$ be the product at each actual field $K$. Choose a nontrivial product character $\lambda$ of their signs, of primitive conductor $D$, and let
$$
          W=\min_{\lambda(g)=-1}\prod_{\chi_K(g)=-1}P_K .
$$
Here $g$ runs over the absolute Galois group. Write
$$
   M=\mathbf Q(\sqrt{-3}),\quad
   T=\prod_{q\ge5,\ 3\nmid v_q(j(E))}q,\qquad
   \mathcal R=\frac{L(1,\lambda)}{L(1+1/\log D,\lambda)} .
$$

**Theorem (proved).** Suppose $D\to\infty$ and $\mathcal R\to0$. For fixed $\delta>0$ the following assertions hold along any such sequence.

1. If $W\ge D^\delta$, **every** actual rotation field $F$ at any coefficient above 37 with $\chi_F\ne\lambda$ satisfies
$$
                     \log |\operatorname{disc}F|/\log D\to\infty .
$$
This includes fields outside the original selection and coefficients staying bounded.
2. If $j(E)$ is a noncube, then
$$
                        \log T/\log D\to\infty
$$
provided only that $W_M\ge D^\delta$, where $W_M$ is the same minimum restricted to $\chi_M(g)=1$. For large $D$ this is well-defined. In particular the conclusion strengthens [the strict fourth power on this branch](R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue.md).

For $\lambda=\chi_K$ one can use $W\ge P_K$ in both assertions. No other attained coefficient or height restriction is required.

## 1. Traces below the minimum product

Work in the interval $D^{\delta/8}<q<D^{\delta/4}$. For large $D$ there are no true poles here since $q^2-1$ would be a nonzero multiple of the total selected product, which is at least the minimum being used. Discard primes dividing $6D$. At any prime with $\lambda(q)=-1$, imposing $\chi_M(q)=1$ when using $W_M$, every degree-one good-model Frobenius trace is zero. Indeed if $q$ is itself a coefficient use potential supersingularity. Otherwise a lift gives an integer trace divisible by the whole negative product, at least $D^\delta$, and of absolute value at most $2\sqrt q$. This uses no unramifiedness of the individual signs, as in [the simultaneous divisibility argument](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md).

Use [the negative-coset distribution theorem](R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) at $X=D$ throughout. In the noncube case, assume $T\le D^B$ for some fixed $B$ on a subsequence. The splitting field $M(\sqrt[3]{j(E)})$ has group $S_3$ and unique quadratic field $M$. It is unramified outside $3T$ and possibly two, by the local Kummer description away from three. Its compositum with the field of $\lambda$ therefore has bounded degree and discriminant $D^{O_B(1)}$, since in bounded degree discriminant exponents are bounded at every prime. The two fields are disjoint since $\lambda\ne\chi_M$. Thus a positive reciprocal mass of primes in the interval is negative for $\lambda$ with three-cycle Frobenius in the splitting field. Such primes split in $M$ and have nonzero trace modulo three on a degree-one good model, by the same ternary partition calculation as in the simultaneous divisibility argument. This proves assertion 2.

## 2. A second actual rotation field

Suppose $|\operatorname{disc}F|\le D^B$ on a subsequence and choose any one coefficient $p>37$ for $F$. By the negative-coset theorem applied to the biquadratic compositum, a positive reciprocal mass of primes split in $F$ and have $\lambda(q)=-1$. All have true trace zero by §1. If $p\to\infty$ this contradicts [the split zero bound, §1](R2119-an-eight-root-e-conductor-gap-for-any-two-large-actual-fields.md) or directly [the angular sparsity lemma](R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md). Indeed when the class number exceeds one the enhanced bound gives $p\le D^{O_B(1)}$. In class number one, if $p>D^{2\delta+1}$ then $4q^6<p$ and [the principal split-prime argument](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md) excludes every one of these primes. In the remaining polynomial range use the angular lemma with $Y=D$ and the projective twelfth power of order $\ge(p+1)/12$.

Otherwise pass to a fixed $p$. The same projective twelfth power on $G_F$ gives a cyclic quotient of order $m\ge(p+1)/12>2$ dividing $p+1$. Its kernel is normal over $\mathbf Q$, since conjugation takes this character to its inverse. The resulting degree-$2m$ extension is unramified over $F$ outside $p$ by the ideal character formula in the angular lemma. Its compositum with the field of $\lambda$ therefore has bounded degree and polynomial discriminant.

In this compositum there is an element with $\lambda=-1$, fixing $F$, and nonidentity in the cyclic quotient. In fact the negative half of the subgroup fixing $F$ cannot lie in a kernel of index $m>2$. By the negative-coset theorem this gives a positive reciprocal mass of primes. But trace zero at these split primes forces projective order at most two, hence trivial twelfth power. We may omit $p$ itself. This contradiction proves assertion 1.
