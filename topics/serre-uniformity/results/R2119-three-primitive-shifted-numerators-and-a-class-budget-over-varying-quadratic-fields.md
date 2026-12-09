# Three primitive shifted numerators over a varying quadratic field

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。height_recover 冻结源 `96d6a3ea8a7198ca9d318927638fafdc2d82109b`；root 与 auxiliary_orbits 全文独立复核。原曲线及二次域可以变化；所述三个素支撑和类数预算是必要条件，未给全体原例外素数的绝对排除。

Let $J=A/D,\ D>1,\ (A,D)=1$ be an original rational invariant with an attained prime-to-6 Cartan level product $N>1$ as in the [quadratic shift bound](R2119-prime-divisors-of-rational-shifts-away-from-all-coefficient-primes-at-fixed-c4-squareclass.md). Put $H=h(J)$, $F=\mathbb Q(\sqrt{J(J-1728)})$, $u+u^{-1}=2-J/432$. The field $F$, the denominator $D$, its support size and the curve may all vary. Let $\Phi(x)=\log x/\log\log(3x)$.

Suppose $n\mid N$ and that $u=g^n$ **in $F^\times$**. For every sufficiently large $n$, each of the three integers

$$
 Z_3=|A-1296D|,\qquad Z_4=|A-864D|,\qquad Z_6=|A-432D|

$$
has primitive prime divisors $q>n\exp(b\Phi(n))$ for an effective absolute $b>0$. Quantitatively, for $h=3,4,6$, their weighted contribution satisfies

$$
 \sum_{\substack{q\mid Z_h,\ q>n\exp(b\Phi(n))\\
       \mathrm{ord}(\bar g)=hn}} v_q(Z_h)\log q
 \ \ge\ H\left\{\frac{\varphi(n)}n - C\exp(-b\Phi(n))\right\}.       \tag{1}

$$
Here $\bar g$ is the reduction at either prime above $q$ in $F$; the order is the same at both. Every prime in the displayed sum satisfies $q\equiv 1$ or $-1\bmod hn$, respectively according to the split or inert action in $F$, with the rational case using $+1$. The three sets are disjoint. For $n=N$ all these primes lie outside the entire set of coefficient primes. For $n=p$ prime, the fraction $\varphi(n)/n$ is $1-1/p$.

There is a second uniform assertion for **every** original mark, without a global root. Fix $c=r/s\in\mathbb Q\setminus\{0,1728\}$ in lowest terms and define $Z=|sA-rD|$. Put $\mathcal C_F=h_F\max(1,R_F)$, using regulator 1 for unit rank zero and $\mathcal C_{\mathbb Q}=1$. There are effective constants $b_c,C_c,N_c>0$, independent of $F$, such that for $N>N_c$ and $\mathcal E$ any collection of at most $\exp(b_c\Phi(N))$ primes $\le N\exp(b_c\Phi(N))$,

$$
 \sum_{\substack{q\mid Z,\ q\nmid N,\ q\notin\mathcal E\\
                   q>\sqrt N\exp(b_c\Phi(N))}}
              v_q(Z)\log q
 \ \ge\ H\{1-C_c\mathcal C_F^{\,3}\exp(-2b_c\Phi(N))\}.             \tag{2}

$$
In particular it suffices that $\mathcal C_F\le\exp(b_c\Phi(N)/3)$ to retain a proportion $1-O_c(\exp(-b_c\Phi(N)))$. This is one way to apply the shift obstruction with varying $c_4$. If the right hand side is negative it gives no support exclusion.

## Uniform constants for the varying quadratic

Write $c=432(2-\beta-\beta^{-1})$ as in the fixed-field proof and $F_c=\mathbb Q(\beta)$. For every prime $q$ outside the fixed support of $6sr(r-1728s)$ that divides $Z$, one has $q\nmid D$, and $J(J-1728)$ is a $q$-unit with the same quadratic residue character as $c(c-1728)$. In particular $F$ is unramified there, regardless of its discriminant. In the compositum $FF_c$, either $f=1$ or the Frobenius $\sigma$ simultaneously conjugates both fields. If $F_c=\mathbb Q$ only $f=1$ is possible. Consequently all $k$ auxiliary factors in the proof of (11) of the quadratic shift bound can be chosen in the **fixed field $F_c$**: use quotients of conjugate generators of powers of its small split prime ideals when $F_c$ is quadratic, and rational primes when it is $\mathbb Q$. They have height $\ll_c\log(2k)$; their supports are smaller than $q$ once $k=\lfloor\kappa_c\Phi(q)\rfloor$ and $q$ exceeds a threshold depending only on $c$. In degree two the involution sends them to their inverses. All residual subgroup and saturation estimates from Yu (1.5)–(1.9) now have constants independent of $F$.

For (2) one must also bound the heights of the original bases. Let $h_0=h_F,\ R=\max(1,R_F)$. In the factorization $(u)=\mathfrak a\mathfrak b^N$, all ideal valuations of $\mathfrak a$ are supported above 6 and bounded absolutely, since $2,3$ are nonpoles and $[F:\mathbb Q]\le2$. If $(z)=\mathfrak a^{h_0}$, its finite height contribution is $O(h_0)$, and the sum of its archimedean logarithms is $O(h_0)$. Balance the two real logarithms by one fundamental unit, within $O(R)$ of one another. The imaginary absolute values coincide. Thus $h(z/\bar z)\ll h_0+R$. A fundamental unit quotient has height $O(R)$. As before,

$$
 (u/\beta)^{2h_0}=\alpha\,\epsilon_0^j g_0^N,\qquad
 h(\alpha)\ll_c h_0+R,\quad 0\le j<N,\quad
 h(g_0)\ll_c (h_0+R)(1+H/N).                                       \tag{3}

$$
Its variable-height product in the ordinary and the Yu modified height bounds is therefore at most $O_c(\mathcal C_F^3(1+H/N))$, with the same three fixed powers of $\log q$ as before. For $F=\mathbb Q$ use the rational expression with exponent 1; the bounded factors over 2,3 have the same estimates. At the finitely many small and bad $q$, $N>q^2-1$ rules out a true pole. Even when $F$ is ramified there, the uniform fixed-$q$ estimate has degree at most eight after adjoining $\zeta_3$ if necessary, and the ramification and residue degrees are bounded. The bases $g_0,\epsilon_0$ are units; once $u/\beta$ is close, the combined $\alpha$ in (3) is a unit as well. The trace equations bound valuations of $u,\beta$ at these primes with constants depending only on $c$. The comparison $v_q(u/\beta-1)\le v_q((u/\beta)^{2h_0}-1)$ requires no factor depending on $h_0$. If $(u/\beta)^{2h_0}=1$, then $u/\beta$ is a root of unity of degree $\le4$, from a single absolute finite set; the resulting nonintegral rational invariants have bounded $N$ depending only on $c$.

At infinity, if $|u/\beta-1|\ge1/(4h_0)$, (3) is unnecessary and (3) of the companion paper bounds $\log^+(1/|J-c|)$ by $O_c(1+\log(2h_0))$ upon choosing the closest root. Otherwise $|(u/\beta)^{2h_0}-1|\ll h_0|u/\beta-1|$. The resulting additive $O(\log(2h_0))$ is covered by the height product. The branch logarithm correction for the linear form in the right hand side of (3) has coefficient $O(N)$, also when $h_0$ varies. Thus the fixed-field proof of (6) and (11) works with a single common prefactor $O_c(\mathcal C_F^3)$, both archimedean and finite. Its two finite sums give (2), taking a smaller $b_c$ so as to leave the exponent $2b_c$ in the error.

Under the power hypothesis the same argument works with $n$, with $\Xi=g^n/\beta$ instead of (3), **without** any $\mathcal C_F$ factor. Indeed $g$ has height $h(u)/n\ll(1+H)/n$; in a genuine quadratic field $g\bar g=1$ because $n$ is odd. At every nonpole outside 6 it is a local unit; for $n>37$ it is a unit above 6 also, since all ideal valuations of $u$ there have absolute value at most 8. In particular, for a fixed nonbranch $c$ and any good marked $q$, there exists $a_c>0$ such that

$$
 v_q(Z)\log q\ll_c(1+H/n)\max(\log(2n),\log q)\,
                          q\exp(-a_c\Phi(q)).                        \tag{4}

$$
Both the threshold in (4) and its implicit constant are independent of $F$. The auxiliary bases remain in $F_c$. The previous fixed-$q$ estimate holds with $n$ regardless of whether $q\mid n$. The elementary lower bound $H\ge \frac12N\log(N+1)$ supplies the necessary lower bound with $n$ as well.

## The primitive part and its two residue classes

Fix $h=3,4,6$. Let $\beta$ be a primitive $h$-th root of unity, so $c=432(2-\beta-\beta^{-1})$ takes the value indicated in the statement. For each $m\mid n$, let

$$
 J_m=432(2-g^m-g^{-m})=A_m/D_m,\quad (A_m,D_m)=1,\ D_m>0,\qquad
 Z(m)=|A_m-cD_m|.

$$
The traces are rational, including for the split $F$. Here $J_n=J$. None of these traces equals the target: otherwise $g$ would be a root of unity, forcing $J$ to be an integer (the rational trace of roots of unity is integral). The degree-two rational map $x\mapsto432(2-x-x^{-1})$ gives

$$
 h(J_m)=2m h(g)+O(1)=(m/n)H+O(1).                                  \tag{5}

$$
These absolute height errors also follow by taking at each place the logarithmic height of the two homogeneous polynomials $432(X-Y)^2,XY$, whose resultant is fixed. At infinity the proof of the complex estimate applies to $g^m/\beta$; $h(g)\ll(1+H)/n$ and the only other base is fixed. Hence

$$
 \left|\log Z(m)-(m/n)H\right|\ll (1+H/n)\log(2n) .                 \tag{6}

$$
For each $q=2,3$ the valuation $v_q Z(m)$ satisfies the same upper bound. Indeed $g$ is a unit there, $D_m$ is a unit, and (3) of the companion applied to $g^m$ followed by the fixed-degree local unit estimate for $g^m/\beta-1$ proves it. There are just three choices of $c$ throughout this section.

Now take the signed sum $S=\sum_{m\mid n}\mu(n/m)\log Z(m)$. From (6),

$$
 S=\frac{\varphi(n)}n H+
             O\big(2^{\omega(n)}(1+H/n)\log(2n)\big).               \tag{7}

$$
For $q\ge5$ at which $g$ is a nonunit, every $J_m$ has a true denominator there, by the unequal valuations of $g^m$ and $g^{-m}$. Thus $q$ contributes zero to every $Z(m)$. At all other $q\ge5$, $D_m$ and $g^m$ are units, and

$$
 v_q Z(m)=v_q(\Phi_h(g^m)),\qquad
 \prod_{m\mid n}\Phi_h(X^m)^{\mu(n/m)}=\Phi_{hn}(X).               \tag{8}

$$
In (8) $\Phi_d(X)$ denotes the cyclotomic polynomial, distinguished by its subscript from $\Phi(x)$. The polynomial identity follows by sorting roots by their exact orders, using $(h,n)=1$. As $\Phi_h$ is quadratic reciprocal and $\Phi_{hn}$ reciprocal, their valuations at unit $g$ agree under inversion, so either prime of $F$ above a split $q$ is allowed; use rationally normalized valuations also at a ramified $q$.

For $q\mid n$ the right hand side has $v_q(\Phi_{hn}(g))\le1$ at any unit place. Indeed $\Phi_{hn}(X)$ divides $(X^{hn}-1)/(X^{hn/q}-1)$ integrally. If $g^{hn/q}\not\equiv1$, this latter polynomial is a unit modulo $q$. Otherwise write $g^{hn/q}=1+z$; $v_q z\ge1/2>1/(q-1)$ since $q>37$ and $[F:\mathbb Q]\le2$. The binomial expansion gives $v_q(((1+z)^q-1)/z)=1$. The total loss at all $q\mid n$ is at most $\log n$. For $q\nmid 6n$, any nonzero term in (8) has exact residual order $hn$, by separability of $X^{hn}-1$. It is supported on $Z(n)=Z_h$, and $v_q\Phi_{hn}(g)\le v_q Z(n)$, by the positive local factors in $\Phi_h(X^n)=\prod_{d\mid n}\Phi_{hd}(X)$. A prime $q\nmid6n$ on this support is unramified in $F$: $J\equiv c$ and the fixed nonzero $c(c-1728)$ only has prime factors 2 and 3. Thus $g^q\equiv g$ or $g^{-1}\bmod\mathfrak q$ according as $q$ splits or is inert. All these primes lie in the two progressions $\pm1\bmod hn$.

Below $X=n\exp(b\Phi(n))$ there are at most $2+2X/(hn)$ positive integers in those progressions, each prime on their support at least $hn-1$. Thus $\Phi(q)\ge \frac12\Phi(n)$ there for all large $n$. Apply (4) with the three fixed $c$'s. The total possible contribution of these primes divided by $H$ is

$$
 \ll \log(2n)\exp\{(2b-\tfrac12\min_c a_c)\Phi(n)\}.

$$
We used $H\gg n\log n$. In (7) the relative error and the sum of the contributions at $q=2,3$ are $\ll 2^{\omega(n)}\log(2n)/n$, and the loss at $q\mid n$ is smaller. Since $2^{\omega(n)}\le n^{\log2/\log41}$, these losses are absorbed by $O(\exp(-b\Phi(n)))$ upon choosing a sufficiently small absolute $b$. This proves (1). In particular $\varphi(n)/n\ge1/(1+\omega(n))$ (order the prime divisors and telescope the elementary upper bounds for $p/(p-1)$), so a genuine prime exists at each shift. Their pairwise differences are fixed multiples of $D$ supported outside $D$ only at 2,3, giving the disjointness.

## When the global exponent is supplied by an ordinary ideal

A checkable branch with varying imaginary quadratic $F$ uses only the order of one ordinary class. Suppose $v_2(J)\ge4,\ v_3(J)\ge3$, i.e. $J/432$ is integral at 2,3. Then $(u)=\mathfrak b^N$ with no residual ideal there. Put $\mu=\operatorname{ord}[\mathfrak b]$, so $\mu\mid N$, and take $\mathfrak b^\mu=(g_1)$. All imaginary quadratic units are roots of unity of order dividing 6 or 4. As $N$ is prime to 6, they can be absorbed into an $(N/\mu)$-th power. Thus (1) holds with $n=N/\mu$ whenever this exceeds the absolute threshold; $\mu$ depends on the one actual signed divisor. More precisely this is the largest divisor of $N$ for which the power identity holds in $F$: $u=\delta^m,\ m\mid N$, forces $\mathfrak b^{N/m}=(\delta)$. In particular $(h_F,N)=1$ gives $n=N$, without fixing the imaginary field. For a single prime $N=p$, either this ordinary ideal class has exact order $p$ or each of the three shifted numerators has a genuinely new prime above $p\exp(b\Phi(p))$, with the full mass in (1). The same conclusion with $n=N$ holds in the rational split case under the stated 2,3-integrality. In a varying real field the real unit exponent remains part of the root test in (1); (2) requires no such test.

The exact order of the signed ordinary ideal and the maximal root divisor are already recorded in [R2100](R2100-the-original-ideal-class-and-complete-primitive-divisor-families.md), §§1,4. That result also supplies two distinct primitive endpoint prime families for every divisor of the remaining exponent; §5 uses nearby integral translates to obtain additional endpoint families. Those class identities and the existence of the old endpoint families are not new here. The new assertions are the three nonbranch shifts 432, 864 and 1296, their primitive weighted mass above an absolute superlinear threshold independent of the quadratic discriminant or pole support, and the explicit uniform class-regulator loss in (2).

The earlier cyclotomic norm application R2114 concerns the two rational endpoints of a specified curve, the signs at an attained prime-power level and activity modulo 3. Stewart's largest-factor theorem for Lucas and Lehmer numbers uses a threshold depending on the discriminant of the quadratic ratio field and on the number of primes of the endpoints. Here the amplification uses the fixed field of the target root of unity. Both constants in the mass bound (1) are absolute, all primes of a mixed $n$ are allowed together, and the statements concern the three true shifted numerators of the curve. They leave open inputs with large primitive primes at all three shifts or with the indicated global power or class obstruction. See C. L. Stewart, *On divisors of Lucas and Lehmer numbers*, Acta Math. **211** (2013), 291–314, Theorem 1, [primary paper](https://doi.org/10.1007/s11511-013-0105-y), and the Yu references in the quadratic shift bound.
