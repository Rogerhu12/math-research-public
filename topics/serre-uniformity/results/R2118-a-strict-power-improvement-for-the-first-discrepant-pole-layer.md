# A strict improvement on the fourth power for the first discrepant pole layer

Write $k$ for one of the fixed imaginary quadratic fields in the simultaneous CM comparison. Let $\omega$ be the nontrivial cubic character over $k$ supplied by the common two-division field. Thus $\omega^\iota=\bar\omega$ and its induction is defined over $\mathbf Q$. In this note the pair $(k,\omega)$ ranges over the finite collection in the fourth-power comparison. Write $\delta$ for the rational quadratic character cut out by the scalar coordinate of the first dyadic discrepancy, and $\lambda=\delta\circ N_{k/\mathbf Q}$. The product $T>1$ consists of the variable prime divisors of the conductor of $\delta$ outside the fixed local set $S$. Enlarge $S$ by the prime divisors of the fixed conductors and field discriminants. On ideals of $k$ coprime to $ST$ put $\nu=\lambda\omega$. An asterisk on an Euler product removes all factors above $ST$. The constants below are effective and uniform over the indicated finite collection.

There is an absolute $c>0$ for which the fourth-power conclusion strengthens to
$$
                         T\gg P^{4+c}.                                      \tag{1}
$$
Here $P$ is the product of precisely the genuine exceptional depths admitted in the same-CM fourth-power comparison. Its hypotheses include a single linear CM comparison on all those levels; the fixed finite exceptional factors previously disposed of can be absorbed in the constant. All deeper poles may have arbitrary support. The original arithmetic proof is in [Fourth-power growth of the true shallow dyadic pole support](../notes/2026-12-08-fourth-power-growth-of-the-true-shallow-dyadic-pole-support.md), frozen at commit `4e33aad4baaac3d66a5e587e7e1c62a6349f23bd`. The proof needs the two specific conclusions of that comparison listed next. They are statements concerning the original curve and its first discrepant layer.

1. If $r\notin S T$ is split in $k$ with $\omega(\mathfrak r)\ne1$ and $\delta(r)=-1$, then $r\ge P^2/16$. A split $r$ cannot be one of the chosen exceptional primes. Below this bound a split pole is impossible: the Frobenius of the one CM comparator is congruent to the same scalar $\epsilon_r$ on the actual modulus $P$, and $P^2\mid N(\pi_r-\epsilon_r)$. At a good prime the two traces agree as integers since their difference is divisible by $P$ and bounded by $4\sqrt r$. The first-discrepancy trace against the genuine three-cycle then gives $\delta(r)=1$. Changes of the CM curve between prime factors without an actual common linear identification would lose the single scalar in the pole argument.
2. With $A(s)=\zeta_k^*(s)L_k^*(s,\nu)$ and $B(s)=L_k^*(s,\lambda)L_k^*(s,\omega)$, write $A(X),B(X)$ for their sharp partial sums over rational norms, and put $\rho=\operatorname{Res}_{s=1}A(s)$. For each fixed $\epsilon>0$ the two-variable Burgess comparison gives, at $X=T^{1/2+\epsilon}$ as $T\to\infty$,
$$
                 A(X)=\rho X+o(\rho X),\qquad B(X)=o(\rho X).                \tag{2}
$$
For clarity one can take the long-variable threshold $Y=T^{1/2+\epsilon/3}$. For $A$ the short-variable contribution uses the pierced ideal count $c_T t+O_\eta(T^\eta\sqrt t)$, while $B$ uses the pierced fixed nonprincipal cubic sum $O_\eta(T^\eta\sqrt t)$. Möbius inversion over divisors of the removed modulus proves these uniform fixed-kernel estimates. In both cases the short-kernel error is $O_\eta(T^\eta\sqrt{XY})$. The remaining long sums use the uniform power saving for $\lambda$ or $\nu$ at lengths at least $Y$, with conductor norm bounded by a fixed constant times $T^2$. The truncated $L(1,\nu)$ is thereby recovered with power saving via partial summation up to $T^8$; beyond that bound period-lattice tiling gives $O(T\sqrt t+T^2)$. This is the comparison on the original modulus, not an average over discriminants. The elementary effective lower bound for $\rho$ in §2 below, or the bound for the precise sixth-order character in the fourth-power proof, absorbs logarithmic losses.

## 1. Rational norms and the missing prime

Group the Euler factors by **rational** primes, and write $A(s)=\sum a(n)n^{-s}$. At a split $r\nmid ST$ the two factors over $k$ have conjugate cubic values. The coefficient of $r^{-js}/j$ in $\log A$ equals
$$
          h_j(r)=2+2\,\delta(r)^j\Re(\omega(\mathfrak r)^j)\ \ge0.           \tag{3}
$$
At an inert rational prime the ideal has norm $r^2$ and both characters have value one: restriction of an anticyclotomic cubic character to a fixed ideal gives a value equal to its inverse. These local logarithmic coefficients are nonnegative as well. In particular $a(n)\ge0$ for all $n$. The coefficient of $n^{-s}$ in $B$ is exactly $\delta(n)a(n)$, by twisting both factors of $A$; the inert factors are supported on even powers of $r$. These positivity and exact twisting statements concern rational norms and do not hold in this form on the individual split prime ideals.

Take $0<\theta<1/4$, $y=X^{1-\theta}$ and $z=X^\theta$. Suppose that no split $r\le y$ away from $ST$ has both $\omega(\mathfrak r)\ne1$ and $\delta(r)=-1$. At a split prime with $\delta(r)=-1$ and $\omega(\mathfrak r)=1$ the local factor of $A$ is $(1-r^{-2s})^{-2}$, so all its odd coefficients vanish. If $a(n)>0$, $\delta(n)=-1$ and $n\le X$, there must consequently be a prime $r>y$ dividing $n$ to the first power with these two missing properties. There is exactly one prime factor above $y$ since $y>\sqrt X$. At this prime $a(r)=3$. Multiplicativity and the elementary upper Chebyshev bound for rational primes give
$$
 \begin{aligned}
 A(X)-B(X)
 &\le6\sum_{m\le z}a(m)\pi(X/m)\\
 &\ll {X\over\log y}\sum_{m\le z}{a(m)\over m}.                             \tag{4}
 \end{aligned}
$$
We will bound the last sum relative to $\rho$, which may tend to zero.

For real $s_X=1+1/\log X$, $s_z=1+1/\log z$, positivity gives
$$
       \sum_{m\le z}a(m)/m\le e A(s_z).
$$
There is an elementary bound that does not require an effective prime-counting asymptotic for three-cycles. For every $j$ at a split prime the inequality
$$
     2+2\,\delta(r)^j\Re(\omega(\mathfrak r)^j)
             \ \ge\ \tfrac13(2-2\Re(\omega(\mathfrak r)^j))                 \tag{5}
$$
follows by distinguishing $1$ from $-1/2$. At an inert prime the right side of the analogous ideal identity vanishes. At a removed prime both products have trivial local factor. Apply (5) to the positive weights $(r^{-js_X}-r^{-js_z})/j$ (and use the analogous even rational powers at an inert prime). Since the paired cubic product is positive at real $s>1$, one obtains
$$
 {A(s_z)\over A(s_X)}
 \le
 \left(
    {\zeta_k^*(s_z)\over\zeta_k^*(s_X)}
    {|L_k^*(s_X,\omega)|\over |L_k^*(s_z,\omega)|}
 \right)^{1/3}.                                                             \tag{6}
$$
For fixed $(k,\omega)$, as $T\to\infty$ with fixed $\theta$, this is at most $2\theta^{1/3}$. Indeed $\zeta_k$ has a simple pole at one and $L_k(1,\omega)\ne0$. The deleted factors change both ratios by $1+o(1)$. Explicitly their logarithmic derivative on $s\ge1$ is $O(1+\sum_{q\mid T}\log q/(q-1))=O(1+(\log\log(3T))^2)$: split the sum at $\log(3T)$ and use $\sum_{q\mid T}\log q\le\log T$ on the upper part. Multiplying by $s_z-s_X$ makes it $o(1)$ for every fixed $\theta$. This estimate is important when choosing $\theta$ arbitrarily small: the limiting factor $2$ can be chosen independent of $\theta$.

## 2. Effective comparison at one

We give the analytic detail that prevents a small positive residue from being lost in (4). Put $W=\log(3|d_k|N\mathfrak f_\nu)$, where $\mathfrak f_\nu$ is the primitive conductor of $\nu$. In this setting $W\asymp\log(3T)$. Uniformly for $1\le\sigma\le1+3/W$,
$$
           \left|\Re{L_k'\over L_k}(\sigma,\nu)\right|\ll W .               \tag{7}
$$
The constant is independent of $\epsilon$ for $0<\epsilon<1/4$ in (2). Here is a proof, including the exclusion of a near-real zero. For a nonprincipal primitive finite-order character $\beta$ over the fixed imaginary quadratic field, the real logarithmic derivative formula, uniformly for $1<\sigma\le2$ and $|t|\le2$, is
$$
 -\Re {L_k'\over L_k}(\sigma+it,\beta)
 =\tfrac12\log(|d_k|N\mathfrak f_\beta)+O_k(1)
       -\sum_\rho\Re(\sigma+it-\rho)^{-1}.
$$
The sum is over the nontrivial zeros and its terms are nonnegative. The principal case has the additional real pole term. This is the real part of the primitive Hecke Hadamard formula in Thorner–Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, Algebra & Number Theory 11 (2017), Lemma 2.1, (2-3)–(2-8); the fixed archimedean factor is bounded in this compact set. [Published paper](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf).

For $\nu$ of order six, the character $\nu^2=\omega^2$ is nonprincipal. The inequality $3+4\cos u+\cos(2u)\ge0$ on Euler factors and their prime powers gives
$$
 -3{\zeta'_k\over\zeta_k}(\sigma)
 -4\Re{L_k'\over L_k}(\sigma+it,\nu)
 -\Re{L_k'\over L_k}(\sigma+2it,\nu^2)\ge0.
$$
With *primitive* Euler factors this inequality still holds at ramification: when the $\nu$ term vanishes, the other coefficient is at least $3-1$. If $\beta_0+it$ is a zero of $L_k(s,\nu)$ with $|t|\le1$, the explicit formula after discarding the other nonnegative summands gives
$$
          {4\over \sigma-\beta_0}\le {3\over \sigma-1}+C W .
$$
The $C$ can be chosen uniform even if the cubic conductor varies provided $\log(|d_k|N\mathfrak f_{\nu^2})\ll W$. Choose $a>0$ sufficiently small, put $\sigma=1+a/W$ and then choose $c_0>0$ sufficiently small in comparison with $a$. The inequality excludes $\beta_0>1-c_0/W$. This proof applies verbatim to any primitive character of order three.

To verify (7), take $\sigma'=1+4/W$. Every zero with $|\Im\rho|\le1$ satisfies $1-\Re\rho\ge c_0/W$. Comparing the denominators explicitly shows $\Re(\sigma-\rho)^{-1}\le C_1\Re(\sigma'-\rho)^{-1}$ throughout $1\le\sigma\le1+3/W$. For the other zeros the same inequality holds with an absolute constant since $|\Im\rho|>1$. At $\sigma'$ the absolute logarithmic derivative is at most $-\zeta'_k(\sigma')/\zeta_k(\sigma')\ll W$, by absolute convergence. The explicit formula first bounds the full sum at $\sigma'$ by $O(W)$, and then bounds the derivative on the whole stated interval. The finitely many bounded conductors are covered by enlarging the constant. The same argument compares $1\le\sigma\le1+C_0/W$ for each fixed $C_0$, with a constant depending only on $C_0$.

In particular $|L_k(s_X,\nu)|\le C|L_k(1,\nu)|$ with an effective constant $C$ independent of $\theta$ and independent of $0<\epsilon<1/4$, since $1/\log X\ll 1/W$ in this range. The function is real positive on this line: conjugation over $\mathbf Q$ pairs the prime ideals of $\nu$, and the inert factors are positive. The same comparison from $1+1/W$ to $1$ and the elementary bound $|L_k(1+1/W,\nu)|\ge1/\zeta_k(1+1/W)$ give $L_k(1,\nu)\gg1/W$. Imprimitive factors above the fixed set $S$ contribute bounded factors. The other factors removed from $L_k(s,\nu)$ occur at its own ramified primes and have value one. The deleted zeta factors at $s_X$ have ratio $1+o(1)$ to their values at one by the bound on the logarithmic derivative of the deleted product following (6). Their product at one is $\gg(\log(3T))^{-2}$, e.g. by $\prod_{r\mid T}(1-1/r)^2$ and the elementary Mertens estimate. Thus $\rho\gg(\log(3T))^{-3}$ and
$$
                        A(s_X)\le C_2\rho\log X.                             \tag{8}
$$

Combine (4), (6) and (8). Their constants, once $T$ is sufficiently large for the **fixed** $\theta$, give
$$
                 A(X)-B(X)\le C_3\,{\theta^{1/3}\over1-\theta}\rho X .
$$
Choose a single effective $\theta\in(0,1/4)$ small enough that the coefficient is $<1/2$. This choice precedes that of $\epsilon$ and does not depend on it. Equation (2) contradicts the last upper bound as $T$ grows. Consequently there is a prime with the required two signs below $y$. For bounded $T$ the finitely many primitive characters are fixed; whenever $\delta$ has a prime of ramification in $T$, the cubic and quadratic conditions are compatible. Their fixed abelian extensions over $k$ give an effective prime bound, alternatively the already proved fourth-power bound handles all bounded $T$ at once.

Finally take $\epsilon=\theta/8$. We have
$$
 P^2/16\le y=T^{(1/2+\theta/8)(1-\theta)},\qquad
 {2\over(1/2+\theta/8)(1-\theta)}>4.
$$
This proves (1) for an absolute positive $c$, after absorbing the fixed finite constants. The denominator whose *minimal* dyadic layer is measured by $T$ is the one from the initial arithmetic comparison. The estimate does not bound the unrestricted conductor of the original curve.

## 3. What is uniform if the cubic character varies

For use with a separate variable-conductor arithmetic comparison, the rational Euler argument has the following precise uniform form. Suppose the cubic-character conductor is at most $(3U)^{C_4}$, and $S$ consists of the fixed exceptional primes together with primes dividing $U$. Suppose $U,T$ are coprime outside that fixed set, so that $\log(3|d_k|N\mathfrak f_\nu)\ll\log(3UT)$. Suppose also that on a range $X=T^{1/2+\epsilon}$ the polynomially uniform sharp partial sums in (2) have been established (including uniform recovery of $\rho$), and that the first genuine split prime with the requisite two values is at least $P^2/16$. The resulting conclusion on that range is the same $T\gg P^{4+c}$ if $T$ exceeds a sufficiently large fixed power of $3U$ depending on $\epsilon$ and $\theta$.

Indeed (3)–(6) are coefficientwise, with no density theorem for a varying extension. For the cubic character, (7) applied to $\omega$ and $\omega^2$ gives
$$
 \left|\log{|L_k(s_X,\omega)|\over |L_k(s_z,\omega)|}\right|
          \ll {\log(3U)\over\theta\log X}.
$$
When $\log(3U)\le c_1\theta\log X$ with $c_1$ a sufficiently small effective constant, the ratio is at most two. All removed factors differ across the interval by a factor $1+o(1)$ since $\log(3UT)\ll\log X$ and the rational prime divisors give $O((\log\log(3UT))^2)$ in the logarithmic derivative. In the comparison (8), the residue and the value must include the **same** fixed and variable deletions. The logarithmic derivative of their finite factors again proves they agree up to $1+o(1)$, including any extra primes omitted from $\nu$ itself. Thus (6) has an absolute constant in front of $\theta^{1/3}$ also on this range, and (4)–(8) apply as before. For small $T$ relative to $U$ one needs a separate bound with a polynomial cost in $U$. This last paragraph specifies the analytic input which the first-discrepancy argument would need if the rational cubic parameter varies; it does not assert that its matching CM curve or its dyadic lift has already been produced for those parameters.

## 4. The Gaussian cubic version

The same strict saving applies to the dual two-factor comparison over $\mathbf Q(i)$ whenever the corresponding original first-discrepancy calculation gives the analogue of inputs 1–2. Here $\eta=\chi_{-3}\circ N_{\mathbf Q(i)/\mathbf Q}$ is the fixed quadratic character, $\alpha$ is a variable anticyclotomic cubic character, and the two products are
$$
        A=\zeta_k^*L_k^*(\eta\alpha),\qquad
        B=L_k^*(\eta)L_k^*(\alpha).
$$
As functions of the rational norm, the coefficients of $B$ are the coefficients of $A$ times the **fixed** rational quadratic character $\chi_{-3}$. Thus the missing type is $r$ split in $k$ with $\chi_{-3}(r)=-1$ and $\alpha(\mathfrak r)\ne1$. Its coefficient in $A$ is $3$ and the other negative types have no odd powers, exactly as in (4).

For completeness there is a fixed-character substitute for (6) which does not involve bounds on the variation of $L(s,\alpha)$ near one. In rational-prime normalization the coefficient of $r^{-js}/j$ in $\log A$ at a retained prime is at least $1$ **whenever $r^j\equiv1\bmod12$**. For split $r$ this follows since $\chi_{-3}(r)^j=1$ and $2+2\Re(\alpha(\mathfrak r)^j)\ge1$. For inert $r$ the indicated exponent must be even; both characters are trivial at $(r)$, so its logarithmic coefficient in rational-prime normalization is $4$. All other logarithmic coefficients are nonnegative. Orthogonality for the four fixed Dirichlet characters modulo twelve, applied to every rational prime power, now yields
$$
 {A(s_z)\over A(s_X)}
 \le \left(\prod_{\chi\bmod12}
            {L_{\mathbf Q}^*(s_z,\chi)\over L_{\mathbf Q}^*(s_X,\chi)}
       \right)^{1/4}\ll\theta^{1/4}.
$$
There is one simple pole and the three fixed nonprincipal functions are nonzero at one. Removing the primes of $T$ changes the ratio by $1+o(1)$ as before. Since $\nu=\eta\alpha$ has order six and $\nu^2=\alpha^2$ is nonprincipal with conductor at most a fixed multiple of the conductor of $\nu$, (7)–(8) remain uniform. The first discrepant Gaussian layer therefore also satisfies (1) when its fourth-power arithmetic comparison holds. This uses the actual Gaussian comparison to supply the two-sign test at $P^2/16$ and (2); it does not follow from membership of an arbitrary exceptional prime in the Gaussian normalizer alone.


## Root verification, hypotheses and the absolute goal

The complete source was read at immutable commit `823cc13c144a4d325a962c251045f6cfafb3f8cc`, blob `af593266f680bd58401dc980c675c41ac486cd76`. The root independently checked the exact coefficient twist after grouping by rational norm, the unique large-prime decomposition, the one-third Euler-log inequality, the deletion factors, and the choice of `theta` before `epsilon`. It also read Thorner–Zaman's published Lemma 2.1 on printed p.1141 and checked the nonreal-character zero exclusion and the comparison of each zero kernel at `sigma` and `sigma'`. These yield a bound for the mixed value relative to its own residue, with constants independent of the subsequently chosen small exponent. That normalization is essential for the strict saving.

The complete [fourth-power theorem](R2118-fourth-power-growth-of-the-shallowest-dyadic-pole-support.md) supplies the arithmetic and sharp-sum inputs for the two fixed families in the main theorem. Its finitely many bounded or nonmatching group factors remain bounded before this proof begins. The main theorem therefore covers the entire original exceptional-depth product in those families. Sections 3 and 4 state transfers with their additional arithmetic and analytic hypotheses written out; they are not unconditional assertions about all varying cubic characters or all Gaussian exceptional curves. A later result must establish those hypotheses before consuming those transfers.

The positive absolute constant `c` is effective because the uniform analytic constants, the fixed finite field list, and the choice of `theta` are effective. An explicit numerical optimization of `c` is not needed for the strict inequality. The argument does not bound the genuine shallow support from above, and all arbitrary-support and general-curve quantifiers in [open.md](../open.md) and [GAPS.md](../GAPS.md) remain.
