# R39 — Sifted inert auxiliaries and the full odd-modulus original cycle

**已证明（中间结果）。** There is a fixed finite set of primes $S_0$ with the following property. For every finite $S\supset S_0$ and every odd positive integer $B$ whose prime divisors are all $1\pmod4$ and outside $S$, there are

$$\gg_{S,B}\frac{X}{(\log X)^{3/2}}$$

primes $q\le X$ such that

$$q\equiv3\pmod8,\qquad B\mid n_q:=\frac{q-1}{2},\qquad
 p\mid n_q\Longrightarrow p\equiv1\pmod4\text{ and }p\notin S.\tag{1}$$

For every such $q$, define the actual absolute modular-symbol cycle $C_q$ below, with coefficients in $\mathbf Z/n_q$. If $C_q\ne0$, then at least one of the original usual primary groups $\Sha(E_{137}/\mathbf Q)[p^\infty]$, $\Sha(E_{219}/\mathbf Q)[p^\infty]$ is finite for some $p\notin S$. More precisely, if $p^j\Vert n_q$ and the $p$-primary component of $C_q$ has order $p^e$ with $e>0$, one of the two groups has order of $p$-adic valuation at most $j-e$.

The supply (1) is unconditional. This result does **not** prove a nonzero $C_q$ in each of these families, and so does not complete the main objective. The constant in the displayed count can depend on the fixed $S$ and $B$; no uniform estimate as $B$ grows is asserted.

## 1. A published sieve with exactly the original inert auxiliary type

Use Elena Fuchs, Catherine Hsu, James Rickards, Damaris Schindler and Katherine E. Stange, *Primes represented by shifted quadratic forms: on primitivity and congruence classes*, Acta Arithmetica **222** (2026), 371–391, Theorem 1.1. The published record is [DOI 10.4064/aa250502-24-10](https://doi.org/10.4064/aa250502-24-10); the [authors' full text](https://www.math.ucdavis.edu/~efuchs/PrimitiveShiftedPrimes.pdf), dated April 27, 2025, states the theorem on p. 1. The publication and the theorem were checked against these primary sources on December 4, 2026, Taipei time.

Here is the complete specialization of its hypotheses. Take the primitive positive definite form $f(x,y)=x^2+y^2$, with leading coefficient $1$ and discriminant $D=-4$. Take the shift parameter $A=1$ and its scale parameter equal to our $B$. Put

$$m=\prod_{r\in S,\ r\text{ odd}}r,\qquad l=-1.$$

The required conditions hold: $D$ is not a square, $(1,2D)=1$, $(A,B)=1$, and $D\not\equiv5\pmod8$. Moreover $(l,m)=1$, $(m,2DB)=1$ because $B$ has no prime factor in $S$, and $(l-A,m)=(-2,m)=1$. The theorem therefore gives the stated lower bound for primes of the form

$$q=1+B(x^2+y^2),\qquad (x,y)=1,\qquad q\equiv-1\pmod m.\tag{2}$$

Remove the finitely many primes at most $2$. Since $B$ is odd, $x^2+y^2$ is even. Primitivity forces $x,y$ both odd, so $x^2+y^2\equiv2\pmod8$. Every prime factor of $B$ is $1\pmod4$, hence $B\equiv1\pmod4$ and $q\equiv3\pmod8$. In particular $n_q$ is odd and $B\mid n_q$.

If an odd prime $p\equiv3\pmod4$ divides $x^2+y^2$, then $-1$ being a nonsquare modulo $p$ forces $p\mid x$ and $p\mid y$, contrary to $(x,y)=1$. Consequently every prime factor of $n_q=B(x^2+y^2)/2$ is $1\pmod4$. If an odd $r\in S$ divided $n_q$, then (2) would give both $q\equiv1$ and $q\equiv-1\pmod r$, which is impossible. This proves (1). We include $2,3,73,137$ in $S_0$; thus these $q$ are also prime to all fixed bad data.

For $B=1$ this is an inert-auxiliary specialization of the same published sieve used, with a different scale, in [#55 R26](../../Astra-ShaPair-83a984dc-20261204/results/R26-sifted-gaussian-auxiliaries-and-simultaneous-integral-third-differences.md). It needs no extension of R37 to split auxiliary primes. The statement with arbitrary fixed $B$ permits prescribed ordinary prime powers while retaining the full actual depth $p^j\Vert q-1$. It neither asserts exact valuations prescribed by $B$ nor assumes squarefreeness.

The same proof permits any fixed residue $l$ with $(l(l-1),m)=1$ in place of $-1$. The theorem's hypotheses remain true, and $q\not\equiv1\pmod r$ still excludes every odd $r\in S$ from $n_q$. For example require $q$ to split in $k=\mathbf Q(\sqrt{-30003})$ by choosing $l\equiv2\pmod3$, $l\equiv5\pmod {73}$, $l\equiv-1\pmod {137}$, and $l\equiv-1\pmod r$ for the remaining odd $r\in S$. CRT makes these conditions compatible; none is zero or one in its respective prime field. The discriminant factorization $-30003=(-3)\cdot73\cdot137$ gives

$$\chi_{-30003}(q)=\left(\frac q3\right)\left(\frac q{73}\right)\left(\frac q{137}\right)=(-1)(-1)(1)=1,$$

using $(5/73)=(3/5)=-1$. This variant remains inert in $\mathbf Q(i)$ by (2). In contrast, $l=-1$ makes $q$ inert in $k$. These choices concern the auxiliary $q$ only. They assert no extra splitting condition on a study prime dividing $n_q$, and do not identify cyclotomic and ring-class derivatives.

## 2. One integral cycle before choosing the study prime

Put $A_0=137\cdot219$, $D_1=137$, $D_2=-219$, and let $\eta_i=(D_i/\cdot)$ be the primitive quadratic characters. Their signs are $+1$ and $-1$. Let $q$ be any good prime congruent to $3\pmod4$, and write $n=(q-1)/2$. Choose a generator of $\mathbf F_q^\times/\{\pm1\}$ and its index map $\operatorname{ind}_q$ to $\mathbf Z/n$. Define

$$C_q=\sum_{a\in(\mathbf Z/A_0q)^\times}
 (\eta_1(a)+\eta_2(a))\binom{\operatorname{ind}_q(a)}2
 \{\infty,a/(A_0q)\}
 \quad\in H_1(X_0(32)(\mathbf C),\mathbf Z/n).\tag{3}$$

All binomial weights in this formula are well-defined modulo $n$: replacing an integer $k$ by $k+n$ changes $k(k-1)/2$ by $nk+n(n-1)/2$, divisible by the odd integer $n$. In fact choose integer lifts depending only on $a\bmod q$. Every finite endpoint represents cusp $0$ on $X_0(32)$, since its denominator is prime to $32$. At each fixed $q$-coordinate the sum of each nontrivial $\eta_i$ over the old-conductor CRT factor is exactly zero. Thus the two integer sums separately have boundary zero. Formula (3) really is a reduction of an absolute integral cycle; it is not a relative class with an unaccounted boundary.

Complex conjugation replaces $a$ by $-a$, leaves its index in $\mathbf F_q^\times/\{\pm1\}$ unchanged, and multiplies the two character factors by opposite signs. Therefore the two summands of (3) are its two conjugation components. As $n$ is odd, the projectors $(1\pm c)/2$ are integral over $\mathbf Z/n$.

For a prime power $p^j\Vert n$, reduce (3) to $\mathbf Z/p^j$ and map the chosen generator to the generator of $P=C_{p^j}$. The exact common-conductor identity (3) in [the R31 absolute-cycle supplement](R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md) holds in characteristic zero, before reducing coefficients. Consequently it applies at this entire prime-power depth, not only modulo $p$. All extra old-conductor Euler augmentations, period factors and the fixed modular-isogeny degree are nonzero constants independent of $q$. Enlarge $S_0$ to include their prime divisors and all fixed exceptions in [R37](R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md).

The genus of $X_0(32)$ is one and its two conjugation lines each have rank one. With integral bases away from those fixed constants, the two components of $C_q$ modulo $p^j$ are therefore

$$u_{d,q,p}\,b_{d,q,p},\qquad
u_{d,q,p}\in\mathbf Z_p^\times,\qquad
b_{d,q,p}=[\Theta_{d,q}]\in I^2/I^3\simeq\mathbf Z/p^j,\tag{4}$$

for $d=137,219$. Here $I$ is the augmentation ideal of the original $\mathbf Z_p[P]$. To check the degree in (4), each original $\Theta_{d,q}$ lies in $I^2$, so every factor in the common-conductor identity acts on $I^2/I^3$ by its augmentation. The coefficient of $(g-1)^2$ is exactly the binomial weight in (3). This is the same original marking as R31 and R37.

## 3. The full-depth implication and the remaining nonvanishing

The Chinese remainder decomposition of $\mathbf Z/n$ decomposes $C_q$ into its $p^j$-primary components. If its $p$-component has order $p^e$, the two coordinates (4) satisfy

$$e=\max_{d\in\{137,219\}}\bigl(j-v_p(b_{d,q,p})\bigr),$$

with the convention $v_p(0)=j$ in this finite ring. Thus some original $b_{d,q,p}$ is nonzero and has valuation $j-e$. R37 gives finiteness of the **usual** $\Sha(E_d/\mathbf Q)[p^\infty]$ and

$$v_p\bigl(\#\Sha(E_d/\mathbf Q)[p^\infty]\bigr)\le j-e.$$

When $q$ belongs to the family (2), every prime divisor of $n_q$ is ordinary and outside $S$. Hence any nonzero $C_q$, with no advance choice of $p$, supplies a study prime outside $S$ to which this implication applies. If $e=j$, that primary group is zero. If $0<e<j$, its finite order may be positive; this weaker success still meets the main question at that prime.

It is consequently sufficient for the principal objective to prove the following single nonvanishing assertion:

> For every finite $S\supset S_0$, there exists a prime $q=1+x^2+y^2$ with $(x,y)=1$ and $q\equiv-1\pmod {\prod_{r\in S,\ r\mathrm{\ odd}}r}$ for which the original cycle (3) is nonzero modulo $(q-1)/2$.

This assertion remains unproved. The quantitative sieve supplies many allowable moduli and removes the separate condition on the prime support of the cycle's order. It supplies no distribution or nonvanishing of the quadratic discrete-logarithm weighted modular-symbol sum itself. Fixed-$p$ nonzero complex twisted values, or freely assigned governing-cochain matrices from R36, are not identified with (3) and cannot be substituted here.
