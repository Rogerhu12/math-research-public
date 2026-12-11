# Five sixths and unbounded height over log conductor at every height

**Proved.** Let $p$ be a sufficiently large nonsurjective prime of a non-CM elliptic curve $E/\mathbf Q$. Write
$$
 J=j(E)=A/B,\qquad (A,B)=1,\quad B>0,\quad T=A-1728B,\qquad
 H=h(J),\qquad \eta=\exp(-c\sqrt{\log p}/\log\log p).
$$
For an absolute $c>0$ there are simultaneous bounds
$$
 \begin{aligned}
      \log\operatorname{rad}(1728ABT)
           &\le \tfrac13\log|A|+\tfrac12\log|T|+
                         \tfrac1p\log B+O(\eta H)
             \le (5/6+O(\eta))H,\\
      \log N(E_1)+\log N(E_1^K)&\ll\eta H.                           \tag{1}
 \end{aligned}
$$
Here $N$ denotes the conductor, $K$ is the actual Cartan quadratic field, and $E_1$ is one rational quadratic twist of $E$, specified below. There is **no lower height condition**. Also for every positive integer $m$, for the compositum $L_m$ of $K$ and both full $m$-division fields of these twists,
$$
            \log|\operatorname{disc}L_m|/[L_m:\mathbf Q]
                                     \ll \eta H+\log(2m).            \tag{2}
$$
In particular any sequence with $p\to\infty$ would give coprime abc triples of quality at least $6/5-o(1)$ and elliptic curves with stable Faltings height divided by log conductor tending to infinity. Either an asymptotic abc lower bound $\log\operatorname{rad}(abc)\ge(5/6+\delta)\log\max(|a|,|b|,|c|)$ for some fixed $\delta>0$ on these triples, or a bound $h_F\ll 1+\log N$ on the indicated twists, would exclude such a sequence. Neither additional bound is assumed in (1)–(2).

## 1. The two defects

For $q\nmid6p$ put $w=v_q(J)$, $u=v_q(J-1728)$ and define
$$
       W_3=\sum_{w>0,\ 3\nmid w}w\log q,\qquad
       W_2=\sum_{u>0,\ 2\nmid u}u\log q
$$
on this set of primes. By (2) of [the radical calculation](R2119-a-five-sixths-radical-bound-at-heights-above-p-log-p.md) and [the split-kernel estimate](R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md),
$$
             W_3\ll (H+\log p)/p,\qquad W_2\ll\eta H.
$$
The former calculation gives $B=b^p$ for a positive integer $b$. Away from $6p$ the logarithm of the radical of $A$ costs at most $\log|A|/3+2W_3/3$, and that of $T$ at most $\log|T|/2+W_2/2$. Here $\log(6p)=O(\eta H)$ by $p\ll H$ as recalled in [the archimedean estimate](R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md). This gives the first line of (1), since $|T|\le1729\exp H$. Cancelling the common divisor in $A=T+1728B$ costs at most $\log1728$ in log size, so the assertion about quality follows.

## 2. One twist at all primes

Take $d$ the product of the primes $q\ge5$ of the following two kinds, using the original local minimal discriminant exponent $b_q$.

* $J$ integral at $q$ and $b_q=6$.
* $J$ nonintegral at $q$ and the reduction is additive.

Set $E_1=E^{(d)}$. At an integral prime $q\ge5$ the minimal short model has $0\le b_q<12$: if $b_q\ge12$ both $c_4,c_6$ have valuations at least $4,6$, respectively, contrary to minimality. The identities $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$ imply that $3\mid w$ and $2\mid u$ force $6\mid b_q$. If $b_q=6$, twisting by a uniformizer and rescaling the short model divides out twelve from the twisted discriminant exponent, giving good reduction. Indeed the old valuations are at least $2,3$. A unit twist preserves good reduction. Thus outside $6p$ the only integral primes potentially still bad are counted by $W_3,W_2$.

At a nonintegral prime $q\ge5$ the relation $c_4^3-c_6^2=1728\Delta$ gives $3v_q(c_4)=2v_q(c_6)<b_q$. Minimality forces the pair of valuations to be $(0,0)$ or $(2,3)$. Only the latter needs a twist, and the same rescaling gives multiplicative reduction. All poles together have log radical at most $\log B/p$.

The additional twist by $K$ adds possible bad primes only at ramification in $K$, whose log radical is $O(1)+W_2$ by [the inertia description](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md). At $q\ge5$ local conductor exponents are at most two, since the potentially good inertia is tame by scaling the short model, and the potentially multiplicative case is a quadratic twist of a Tate curve. The primes two and three have absolutely bounded exponents. Indeed both are potentially good here, as true poles have $q\equiv\pm1\bmod p$. For either twist the good reduction extension at two or three can be taken Galois of bounded degree by the torsion argument of [the truncated projector proof](R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings.md). The ramification sum bounding the conductor is then bounded by twice the different exponent plus two, by the Artin conductor formula and the different formula (J.-P. Serre, *Local Fields*, 1979, Chapters III, IV and VI). The latter exponent is bounded at fixed prime and bounded degree, as also seen below. These estimates prove the second line of (1). Both twists have the same stable height as $E$, which is $H/12+O(\log(2+H))$ by the elliptic discriminant formula. Both preserve the original projective representation.

## 3. Division fields

By good reduction, $L_m$ can ramify only above $m$, the bad primes of either curve and the discriminant of $K$. This set has sum of log primes $O(\eta H+\log(2m))$. Put $d_m=[L_m:\mathbf Q]\le2m^8$ by the two matrix actions. In a local Galois completion with ramification index $e$ the different exponent is at most $e-1+e v_q(e)$. Indeed after removing the unramified part take the Eisenstein polynomial of a uniformizer. In its derivative evaluated there the nonzero terms have distinct valuations modulo $e$ in the top normalization, so the leading term supplies this upper bound. Thus each ramified prime contributes at most $(1+v_q(d_m))\log q$ to the log root discriminant. The extra terms sum to at most $\log d_m$, proving (2).
