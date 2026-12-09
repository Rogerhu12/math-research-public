# R1519 — 两辅助Euler因子与原Hamilton阶的全部小于一阶矩

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-both-auxiliary-euler-factors-and-the-orders-of-the-original-hamilton-residues-at-every-exponent-below-one.md)。以下保留全部证明正文。

# Both auxiliary Euler factors and the orders of the original Hamilton residues at every exponent below one

Let $E/\mathbf Q:y^2=x^3+225$, $E':y^2=x^3+400$, and $K=\mathbf Q(\delta)$ with $\delta^2=-3$. Keep the fixed principal ray $\mathcal R$ and the integral $\pi_{300}$ table of [the native-order comparison](../notes/2026-12-09-the-orders-of-the-native-hamilton-residues-on-the-full-split-ray-and-a-bounded-moment-consequence-of-the-usual-selmer-condition.md). For a rational prime $q=\lambda\bar\lambda$ in this ray the chosen generator $\lambda$ is one on the full normal old congruence. In particular both curves have arithmetic CM Frobenius $\lambda$ at the marked prime, and $n_q=\#E(\mathbf F_q)=N(1-\lambda)$. If $v_u$ is the neighbour of first-over-second slope $u$, let
$$
 W_u=\frac{s}{2\delta}\big(f(v_u)-\bar f(v_u)\big),\qquad
 v_q=V_q\bmod\lambda=\prod_{u\in\mathbf F_q^\times}u^{24W_u},
 \qquad o_q=\operatorname{ord}_{\mathbf F_q^\times}(v_q).
$$
The fixed integer $s$ clears the physical imaginary weights. The full old ray kills the exceptional first columns and the two axis weights, giving the displayed own-prime reduction with the 24 original Hurwitz generators retained. Write $\mathcal R(X)=\{q\in\mathcal R:q\le X\}$.

For all sufficiently large $p\mid q-1$, with exclusions independent of $q$, we have
$$
 p\mid n_q\quad\Longrightarrow\quad v_q\in(\mathbf F_q^\times)^p.       \tag{1}
$$
There is no finiteness hypothesis in (1). Together with the nonexceptional-prime Selmer row this gives
$$
 \Sha(E/\mathbf Q)[p]\ne0\quad\Longrightarrow\quad
 v_q\in(\mathbf F_q^\times)^p\qquad(p\mid q-1) .                       \tag{2}
$$
Consequently, if only finitely many rational primes $p$ have trivial usual $p$-primary group, then for every $0<\theta<1$,
$$
 \sup_{X:\,\#\mathcal R(X)>0}
   \frac{1}{\#\mathcal R(X)}\sum_{q\in\mathcal R(X)}o_q^\theta<\infty. \tag{3}
$$
An unbounded average in (3) for any one such exponent therefore proves infinitude of primes with trivial usual primary group for this fixed curve.

## The two first derivatives of the reference array

Let $G=C_p$ be the degree-$p$ antidiagonal quotient at the two primes $\lambda,\bar\lambda$; use compatible residue generators for its marked index $d:\mathbf F_q^\times\to\mathbf Z/p$. Put $t=[1]-1$ in additive exponent notation and $I=(t)$. The physical finite identity in the integral group ring is
$$
 \Theta^2=C_H q[j]\, Z_E Z_{E'}^\iota,\qquad
 d(v_q)=(24s/\delta)[t]\Theta \pmod p .                              \tag{4}
$$
Here $\Theta=\sum_{u\ne0}f(v_u)[d(u)]$, $\iota$ inverts the group elements, and $[j]$ is the group-like correction from the marked origin and the rational torus normalizer. The coefficient field can be enlarged unramified at $p$. Both $\Theta$ and $Z_E$ have zero augmentation, the latter by the primitive central zero of $E$. The reference $Z_{E'}$ is its primitive Betti-normalized array, retaining the two removed $q$-Euler factors at augmentation. The characterwise Waldspurger formula, the factor $q$ left by the two raw primitive Gauss sums, the reflection identifying $\Theta^\dagger$ with a translate of $\Theta$, and the local evaluation of the split and inert study-prime arrays are those of the linked native-order proof and [the divided-residue identity, (1)–(3), (8)](../notes/2026-12-09-the-divided-first-residue-on-a-deep-split-auxiliary-ray-of-the-hamilton-and-quartic-tables.md). The fixed nonzero algebraic $C_H$ is a unit away from a fixed finite set.

Suppose $p\mid n_q$. If $p$ is inert in $K$, $N(1-\lambda)$ vanishes modulo $p$ exactly if $\lambda=1$ in the residue field. If $p$ is split, the two components of $\lambda$ modulo $p$ are inverse to each other since $N\lambda=q=1\bmod p$. Thus in either case
$$
                   \lambda\equiv\bar\lambda\equiv1\bmod p\mathcal O_K.
$$
Start with the twisted smoothed Robert classes over the product of the degree-$p$ ray quotients at $\lambda,\bar\lambda$, with variables $X_1=[1]_1-1,X_2=[1]_2-1$. The fixed global units have order six, prime to $p$. On setting $X_2=0$, the class is the class at the single auxiliary prime $\lambda$ multiplied by the Euler polynomial at $\bar\lambda$, evaluated on its actual arithmetic Frobenius in the remaining group. This is the Robert distribution relation and Kummer corestriction. That single-prime class has augmented local value equal to the primitive base value times its own deleted factor at $\lambda$. Both this single-prime augmentation and the constant of the removed Euler polynomial at $\bar\lambda$ are divisible by $p$: each is a multiple of $1-\lambda^{-1}$ or $1-\bar\lambda^{-1}$ in the corresponding convention. Hence their product has both constant and linear coefficients zero modulo $p$. The coefficient of the linear term is the sum of two terms, each multiplied by one of these constants. The same calculation with $X_1=0$ gives the result on the other axis. This argument imposes no factorization of the complete two-variable element.

We specify why this comparison of the axes applies also to ordinary study primes. In each finite ray group take the semilocal integral row given by the sum of $p\exp^*_\omega$ over marked translates, with inverse group element as coefficient, for $\omega=dx/(2y)$ and the corresponding CM summand. Every completion at $p$ is unramified of $p$-power degree. At ordinary $p$ use the place of the unramified CM summand. The curve has the rational point $(0,20)$ of order three; the Hasse interval for $p>5$ has upper endpoint less than $3p$. Thus $p\nmid\#E'(\mathbf F_p)$, and the unit eigenvalue $\alpha$ remains nonanomalous on the $p$-power residue extensions. At inert $p$ the supersingular reduction also has no residual $p$-primary points. The formal logarithm and trace duality make $p\exp^*$ integral on these completions. Corestriction at any of the ray quotients sums the local traces and pushes forward the associated group elements. In particular this row commutes with specialization to either axis. [Burungale–Flach, §2, Lemma 2, and §3, (34)](https://arxiv.org/pdf/2206.09874)

In the complete two-variable group, multiplying the removed study Euler factors by $p$ gives a unit. At split $p$ this has the form $(p-\alpha Y_1)(1-\alpha^{-1}Y_2)$ with $Y_1,Y_2$ the individual Artin elements at the two $p$-places, with inverses if the Fourier convention is inverted. They need not be inverses before the antidiagonal projection. At inert $p$ the factor is $p+Y$ for the single Artin element, since the arithmetic CM parameter there is $-p$. The constants of these expressions are units. The fixed smoothing at $(11)$ has augmented factor $132$, also a unit after the fixed exclusions. These units and their inverses push forward to the corresponding units on every ray quotient. Thus undoing the integral normalization in the two-variable ring and then projecting gives precisely the normalized arrays used on its axes. This uses the finite Fourier reciprocity formula and the genuine two auxiliary Euler factors, with no splitting requirement at the study prime in either axis field. [Kato, Proposition 15.9 and (15.9.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf)

The antidiagonal pushforward substitutes $X_1=t,\ X_2=(1+t)^{-1}-1$, in the chosen orientation. Its linear coefficient is the difference of the two axis coefficients. Inversion of the resulting reference series preserves its vanishing modulo $p$. We have proved $Z_{E'}^\iota\bmod p\in I^2$. As $Z_E\in I$, (4) gives $\Theta^2\bmod p\in I^3$. The group-ring relation modulo $p$ is $t^p=0$, and $p>3$. The coefficient of $t^2$ here is $([t]\Theta)^2$, so $[t]\Theta=0$ in the residue field. This proves (1). If $p\nmid n_q$, (2) is the determinant conclusion of [the original finite Selmer row, (2)–(3)](../notes/2026-12-09-the-orders-of-the-native-hamilton-residues-on-the-full-split-ray-and-a-bounded-moment-consequence-of-the-usual-selmer-condition.md). These two cases exhaust the prime factors of $q-1$ in the stated range.

## The order bound and its density on the full old ray

Assume that the primes with $\Sha(E/\mathbf Q)[p]=0$ form a finite set. Let $S_0$ contain these primes, all fixed exclusions in (1)–(2), and the primes of the old ray modulus. For $m=q-1$ set $m_0=\prod_{p\in S_0}p^{v_p(m)}$ and $m'=m/m_0$. Since a $p$th power in $\mathbf F_q^\times$ loses at least one $p$ from the maximum possible order, (2) gives the pointwise divisibility
$$
                o_q\mid B(m):=m_0\,m'/\operatorname{rad}(m').        \tag{5}
$$
This removes the condition on the rational divisibility of $\lambda-1$ from the order bound.

Write $B(m)^\theta=\sum_{d\mid m}h(d)$ with $h$ multiplicative and nonnegative. At $p\notin S_0$ we have $h(p)=0$ and $h(p^a)=p^{(a-1)\theta}-p^{(a-2)\theta}$ for $a\ge2$. At the finite set $S_0$ take $h(p^a)=p^{a\theta}-p^{(a-1)\theta}$. The series $\sum_d h(d)d^{-\sigma}$ converges for $\sigma>\max(\theta,(1+\theta)/2)$: at the nonexceptional primes the first term is bounded by $p^{\theta-2\sigma}$ and successive terms by the same majorant times powers of $p^{\theta-\sigma}$. The finite exceptional Euler factors converge for $\sigma>\theta$. The product with denominators $\varphi(d)$ converges as well. For $d\le X^{1/2}$ the Brun–Titchmarsh inequality bounds the number of primes $q\equiv1\bmod d$ by $O(X/(\varphi(d)\log X))$; use the prime number theorem when $d=1$. For $X^{1/2}<d<X$ the integer count is at most $X/d$ because $q>1$. Choose $0<\varepsilon$ with $1-\varepsilon>(1+\theta)/2$. The large-divisor contribution is at most
$$
 X^{1-\varepsilon/2}\sum_d h(d)d^{-1+\varepsilon}.
$$
The denominator $\#\mathcal R(X)\sim\delta_{\mathcal R}X/\log X$ has fixed positive density, proving (3).

One can also prescribe the finite congruences of [the fixed-exponent criterion](../notes/2026-12-09-one-fixed-old-exponent-for-the-native-hamilton-residues-and-their-comparison-with-fixed-kummer-coordinates.md) at $S_0$, so that $m_0=M$ is fixed on the resulting positive-density subray. Require only that $m'$ be squarefree. For each $p\notin S_0$ the relative probability of $p^2\mid q-1$ in that subray is $1/\varphi(p^2)$, by CRT in the ray class group and surjectivity of the local residue norm. These conditions are independent for any fixed finite selection of primes. Their infinite tail has relative upper density tending to zero: for $Y<p\le X^{1/4}$ use Brun–Titchmarsh at $p^2$ and sum $1/\varphi(p^2)$; for $X^{1/4}<p\le\sqrt X$ use $\sum X/p^2=O(X^{3/4})$. The squarefree restriction therefore has exact relative density
$$
                      \prod_{p\notin S_0}(1-1/\varphi(p^2))>0 .
$$
On this set (5) gives $o_q\mid M$. The original residue is a $144$th power by the two Hurwitz orbit pairings in the fixed-exponent proof. Taking $2,3\in S_0$ gives $o_q\mid M/\gcd(M,144)$ on the same subray. The criterion concerns the actual varying-prime residues. A lower bound making their moments unbounded below exponent one, or showing density zero for this fixed-exponent event, would supply the additional arithmetic input needed for the infinitude conclusion.
