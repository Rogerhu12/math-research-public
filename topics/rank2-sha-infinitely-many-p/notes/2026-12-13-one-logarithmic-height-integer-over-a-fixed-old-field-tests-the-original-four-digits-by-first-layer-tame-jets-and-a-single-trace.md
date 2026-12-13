# One logarithmic-height integer over a fixed old field tests the original four digits by first-layer tame jets and a single trace

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $G$ be the original rational function of conductor ninety. Write $p=\pi\bar\pi$ for a large ordinary prime with $\pi$ connected, $e=p-1$ and $\Delta=\mu_e\subset\mathbf Z_p^\times$. Use a shift $V$ from the [fixed finite set of genuine translates](2026-12-13-a-fixed-finite-set-of-geometric-translates-gives-logarithmic-height-integral-four-layer-inputs-for-the-original-critical-value-at-every-large-ordinary-prime.md) such that $\partial^eG(V)$ is a unit at the chosen place over $\pi$. Use one fixed number field $F$ for all these points and for a rational function $J$ on $A$ with a zero of exact order five at $O$ and only five simple torsion poles. Such a function exists by choosing five distinct nonzero old torsion points of sum zero and applying the elliptic divisor criterion. Fix its scale once. Exclude the finite set of primes where its initial coefficient or fixed denominators are not units.

There are actual algebraic integers up to a single fixed denominator of the following two kinds:
$$
 \begin{array}{c|c|c}
    &\text{coefficient field}&\text{house}\\ \hline
 N_p & F(\mu_e) & p^{7+o(1)}\\
 N_p^{\rm old} & F & p^{16+o(1)} .
 \end{array}                                                           \tag{1}
$$
The first uses the genuine finite character. The second replaces its value only once per term of the *entire* expanded expression, by a centered integer modulo $p^9$. At the marked embedding of the first field, each of the two satisfies
$$
 \min\{v_\pi(N),9\}=
       5+\min\!\left\{v_\pi\!\left(\partial^{p-1}G(O)/(p-1)!\right),4\right\}.
                                                                         \tag{2}
$$
Thus a valuation below nine of either actual integer implies finiteness of the entire usual primary group by the [original CM bound](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). The fixed denominator does not affect (2). All the unshifted and shifted elliptic evaluations have order at most three and lie on the first connected division layer. The exponent seven in (1) applies at every complex embedding, while (2) for $N_p$ uses the embedding giving the specified Teichmüller character.

## A cubic jet and the exact five-digit calibration

For $R(Z)=G(V+Z)-G(V)$ define the integral marked formal sums
$$
       X(Z)=\sum_{a\in\Delta} R([a]Z),\qquad
       L(Z)=\sum_{a\in\Delta} G([a]Z).
$$
Let $T$ be a primitive point of $A[\pi]$. In the local invariant ring $X$ is an integral parameter and $L=W(X)$ with $W(0)=0$: this is the unit conclusion for $V$ in the cited finite-set theorem. Write $s=X(T)$ and
$$
 a=\partial X(T),\quad b=\partial^2X(T),\quad c=\partial^3X(T),\qquad
 z_j=\partial^jL(T).
$$
All these are actual global numbers at the chosen embedding. With $\omega(j)\in\mu_e$ lifting $j\bmod p$, the order-$r$ derivative for a row $f$ is $\sum_{j=1}^{p-1}\omega(j)^r(\partial^r f)([j]T)$, by the formal logarithm chain rule. The point $s$ belongs to $F$, has $v_\pi(s)=1$, and $W(s)=0$ by the exact trace of $G$ on the first kernel. If $\tau$ is a tame-linearizing formal elliptic parameter, $X$ has the form $\tau^e$ times a unit series in $\tau^e$, and $\partial\tau$ is a unit at $T$. Therefore
$$
                v_\pi(a)=1-1/e,\qquad
                W'(0)=\partial^eG(O)/\partial^eG(V).
$$
For the derivatives of $W$ at $s$ in its own integral parameter,
$$
 W'(0)\equiv-3W'(s)+s W''(s)-s^2W'''(s)/6\bmod\pi^4.                \tag{3}
$$
Indeed the quartic interpolating $W$ at the simple origin and the quadruple point $s$ differs from $W$ by $X(X-s)^4$ times an integral series. Its derivative at zero is the displayed cubic-jet expression since $W(0)=W(s)=0$.

Clearing the chain-rule denominators in (3), define
$$
 B(T)=-18a^4 z_1+6s a^2(z_2 a-z_1 b)
                  -s^2(z_3 a^2-3z_2ab+3z_1 b^2-z_1ac),\qquad
                 N_p=\sum_{T\in A[\pi]\setminus\{O\}} J(T)B(T).
$$
The expression $B(T)$ is $6a^5$ times the right side of (3). Under $T\mapsto[j]T$, each order-$r$ derivative has character $\omega(j)^{-r}$, whence $B([j]T)=\omega(j)^{-5}B(T)$. The kernel group is permuted by Galois over $F(\mu_e)$, proving the claimed descent of $N_p$. At the marked place the complementary sum $\sum_{j=1}^{p-1}\omega(j)^{-5}J([j]T)$ has valuation exactly $5/e$. Indeed the linear term of the parameter of $[j]T$ is $j t(T)$, and $J$ starts with a unit times $t^5$. After dividing by $t(T)^5$ the residual sum is $p-1$ times that nonzero unit. Combined with $5v_\pi(a)+5/e=5$, (3) proves (2).

## All archimedean embeddings and one integer representative per character

At finite places there is a fixed common denominator for each sum and monomial, independently of $p$. The poles in the elliptic evaluations are fixed torsion points and the nonzero study labels are disjoint from their reductions where the study torsion is étale, for large $p$. At the connected place the reductions are at $O$, away from these poles. A fixed good model after potential good reduction at the old primes bounds the vertical denominators of the finitely many functions and their first three derivatives. The degree of each expression in these inputs is fixed.

At any complex embedding, for a fixed torsion translate of $G$ and the primitive one-sided $p$-grid one has
$$
  \sum_T |G(T+V)|\ll p,\quad
  \sum_T |\partial G(T+V)|\ll p\log p,\quad
  \sum_T |\partial^2G(T+V)|\ll p^{3/2},\quad
  \sum_T |\partial^3G(T+V)|\ll p^2 .
$$
Indeed the poles have orders one through four, the spacing from each fixed pole is $\gg p^{-1/2}$, and the number in a radius-$r$ disk is $O(1+pr^2)$. The same estimates hold for the unshifted row. They bound the fully expanded *absolute* sums irrespective of the phases of the embedded roots of unity. In particular $|s|\ll p$ and the monomials in $B$ cost at most $p^{6+o(1)}$. Since $J$ has only simple poles, $\sum_T |J(T)|\ll p$, giving the first house bound of (1).

For the second reading, keep $s$ in $F$ and expand each product of derivative sums. In each term the entire root-of-unity coefficient is a single $\omega(\prod j_\nu^{r_\nu})$, where the order indices $r_\nu$ add up to five. Replace this single factor by the centered rational integer in its residue class modulo $p^9$ at the marked embedding. Keep the outside sum over all nonzero $T$ and the coefficient $J(T)$. This expression $N_p^{\rm old}$ is in $F$ by Galois permutation of $T$, and its fixed global denominator is unchanged. The local error is in $p^9$ since every remaining summand is integral there. The preceding absolute-sum estimates now give the second house bound with the single extra factor $p^9$, proving (1) and (2) for the old-field reading. These estimates do not imply a valuation below nine for infinitely many primes.