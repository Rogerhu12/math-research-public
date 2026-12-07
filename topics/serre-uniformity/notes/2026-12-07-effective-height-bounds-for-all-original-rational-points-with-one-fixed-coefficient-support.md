# Effective height bounds for all original rational points with one fixed coefficient support

Let $J=m/n$ in lowest terms, $n>0$, and let $T=m-1728n$. Exclude $mT=0$. For a nonzero integer $a$, let $R(a)$ be the product of its distinct prime divisors and $R_e(a)$ the product of those primes whose valuation in $a$ is not divisible by $e$. Set
$$
 U=R(6m)R_2(T),\qquad V=R_3(m)R(6T),\qquad
 D=\min(U,V),\qquad s_D=1+\omega(D).
$$
Here $h(m/n)=\log\max(|m|,n)$. For any prime $p>37$ exceptional for an original non-CM elliptic curve over $\mathbf Q$ of invariant $J$, one has
$$
 h(J)\le 3(18s_D)^{378p^3s_D}D^{459p^2}1728^{18p^2}
                  +\log(3456D^2).                                      \tag{1}
$$
Consequently $h(J)\le (2D)^{C p^3}$ and $\log(2+h(J))\le (2D)^{C'}$ with absolute effective constants. The least exceptional prime can be used in (1). In particular a fixed bound on $D$ leaves an effectively computable finite set of **rational $j$-invariants**, with arbitrary original denominators. R2099 gives an effective bound for the exceptional prime powers and their product; that conclusion alone does not furnish an effective rational-point list.

There are two useful statements independent of the Galois hypothesis. When $n$ is a cube, $h(J)\le (2D)^C$ with an absolute effective $C$. When $n$ is a square, $h(J)\le (2V)^C$. The first assertion includes $n=1$. The same proof gives $h(J)\le(2D)^{C e^3}$ if $n$ is an $e$-th power with $e\ge3$.

## Recovering the point from each superelliptic equation

For the Galois assertion write $n=B^p$ using the original Tate denominator law at every pole. Below we may more generally put $n=B^e$ for any given $e\ge2$. The choice $B=1$ is allowed here. For an effective bound for $e$ when $B>1$ and $e=p$, we use the bound of R2099. [R2099 source and integral Tate denominator argument](2026-12-07-two-effective-denominator-free-support-bounds-for-all-original-exceptional-levels.md)

First write $m=ax^2$, $T=dy^2$, with signed squarefree $a,d$ and positive $x,y$. Set $z=y/x$, let $S$ consist of infinity and the prime divisors of $x$, and use $N_S$ for the absolute $S$-norm. Then $z,B\in\mathbf Z_S$ and
$$
 f(z)=dz^2-a=bB^e,\qquad b=-1728/x^2,\quad
 J=\frac{1728a}{a-dz^2}.                                                \tag{2}
$$
The rational function on the right eliminates both $x$ and $y$. Its denominator is nonzero because $n>0$. Both $|a|,|d|$ are at most $U$, $\prod_{q\in S,\,q<\infty}q\le U$, and $N_S(b)\le1728$. For the latter use the product formula: at all places outside $S$ the coefficient has the same valuations as $1728$.

Alternatively write $m=ax^3$, $T=dy^3$, where $a,d$ are signed cube-free integers and $x,y>0$. This time set $z=x/y$, and let $S$ contain infinity and the prime divisors of $y$. Then
$$
 f(z)=az^3-d=bB^e,\qquad b=1728/y^3,\quad
 J=\frac{1728az^3}{az^3-d}.                                             \tag{3}
$$
Here $\max(|a|,|d|)\le V^2$, the finite-prime product of $S$ is at most $V$, and $N_S(b)\le1728$. In both charts $f$ has simple roots since $ad\ne0$. For $n>1$ one also has $B\notin\mathbf Z_S^\times$: $\gcd(m,n)=\gcd(T,n)=1$ and $B>1$.

Use the chart with smaller support input $D$. Let $r=2$ or $3$ be its degree and $s=|S|\le s_D$. The multiplicative polynomial height satisfies $H(f)\le D^2$. Proposition 4.3 of Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha, specialized to $\mathbf Q$, gives for $e\ge3$
$$
 h(z)\le(6rs)^{14e^3 r^3s}H(f)^{8e^2r^3}
               Q_S^{3e^2r^2}N_S(b)^{2e^2r^2},\quad
 Q_S=\prod_{q\in S,\,q<\infty}q .
$$
It is the $S$-norm here that permits unbounded valuations at the primes dividing $x$ or $y$. The rational height inequalities applied to $J=1728/(1-T/m)$ give $h(J)\le r h(z)+\log(3456D^2)$, since $T/m=(d/a)z^{\pm r}$ in the corresponding chart. This proves (1) and the analogous assertion with $e$ in place of $p$. Since $s_D\log(18s_D)\ll\log(2D)$ (bound the product of $\omega(D)$ distinct primes by the factorial from below), the power-law statements follow. [Bérczes et al., Proposition 4.3, p. 19](https://arxiv.org/pdf/2310.09704#page=19)

For $e=2$ use only (3), even if $U$ is smaller. The three simple roots of the cubic give the LeVeque tuple $(2,2,2)$, so Theorem 2.1(i) of the same paper gives $h(z)\le (2V)^C$. Its polynomial $f^*$ is precisely $f$ for a separable polynomial, including its leading coefficient. Formula (3) gives the asserted height for $J$. The quadratic chart at exponent two does not satisfy that hypothesis. [Bérczes et al., Theorem 2.1(i), p. 4](https://arxiv.org/pdf/2310.09704#page=4)

The support distinction in the unconditional square statement is necessary. Take $m=-1$ and $n=B^2$ with $u^2-1728B^2=1$. There are infinitely many such $B>0$: the coefficients of $(2+\sqrt3)^{12k}=u+24B\sqrt3$ are integers of this form since $(2+\sqrt3)^4=97+56\sqrt3\equiv1+8\sqrt3\bmod24$ and its cube is $1\bmod24$. Then $T=-u^2$, $U=6$, and $h(-1/B^2)$ is unbounded. Under the exceptional Galois hypothesis (1) and R2099 leave only an effective finite set in this Pell sequence.

## The finite set and primitive short models

For $n>1$ and exceptional $p$, Theorem 2.2 of the same paper, as used in R2099, bounds $p\le2C_0\log C_0$ in either chart. One explicit common majorant in the smaller chart is
$$
 C_0
 =4^{108s_D}(90s_D)^{114s_D}D^{81}
       (\log^* D)^{9s_D}\log(1728),\qquad \log^*t=\max(1,\log t).
$$
This uses $r\le3$, $H(f)\le D^2$, largest finite prime at most $D$, and $N_S(b)\le1728$. Thus $C_0\le (2D)^{C''}$ effectively. For $n=1$ use (1) with $e=3$ directly. Given a bound $D\le D_0$, this yields an explicit uniform bound on $\max(|m|,n)$ by exponentiating the logarithmic height bound. Enumerate coprime $m,n$ up to it and retain the specified support. The computed list contains the full exceptional set. If that set itself is desired, R2099 bounds the relevant primes also for integral $J$; for each candidate $J$ the normalizer condition can be tested by finite division-field arithmetic. Quadratic twisting preserves this projective condition. These assertions give effectivity and impose no practical size claim on the list. [Bérczes et al., Theorem 2.2](https://arxiv.org/pdf/2310.09704#page=5)

For an integral Weierstrass equation, put $g=\gcd(|c_4|^3,|\Delta|)$. Then $m=\operatorname{sgn}(\Delta)c_4^3/g$ and $T=\operatorname{sgn}(\Delta)c_6^2/g$. Since $g$ divides both $c_4^3$ and $c_6^2$, one has $U\le R(6c_4)^2$ and $V\le R(6c_6)^2$. Hence a fixed finite prime support for **either** nonzero integral invariant permits an effective finite list of original rational $J$, with arbitrary valuations on the support and an unrestricted other invariant and denominator. The two model choices may be optimized independently on the rational twist class as in R2099.

There is also an effective finite set of actual primitive pairs $A,B$ for the short model $y^2=X^3+AX+B$, under either support restriction. Indeed an enumerated non-CM value $J$ fixes
$$
             \frac{B^2}{A^3}=\frac4{27}\left(\frac{1728}{J}-1\right).
$$
For $\gcd(A,B)=1$, the right side in lowest terms determines $|B|^2$, $|A|^3$ and the sign of $A$. There are at most two choices of the primitive pair. For arbitrary nonprimitive short models the finite statement is about $j$-invariants.
