# R1777 — An integral rational modular-symbol moment and the size of its common conductor divisor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-an-integral-rational-modular-symbol-moment-and-the-size-of-its-common-conductor-divisor.md)。以下保留全部证明正文。

# An integral rational modular-symbol moment and the size of its common conductor divisor

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N$ the conductor of $E$, and $q\nmid 30N$ a rational prime split in $K$. Set $M=(q-1)/2$. The quotient $G_q=\mathbf F_q^\times/\{\pm1\}$ indexes the norm direction of the two-sided ray group: every even Dirichlet character $\chi$ of conductor dividing $q$ gives the Hecke character $\chi\circ N_{K/\mathbf Q}$, and
$$
              L_K(\psi_E(\chi\circ N),s)=L_{\mathbf Q}(E,\chi,s).
$$
We construct an integer quadratic moment $S_2(q)$, with one normalization for all $q$, which reads the original moment on every admissible norm quotient to the same truncated valuation. We also determine how much of $M$ must divide it if the original usual primary is infinite for all but finitely many study primes.

## An integral array over the rationals

Use the normalized integral newform $f$ of $E$. At $a\in\mathbf F_q^\times$ take the real part of the integral of $2\pi i f(z)\,dz$ from $i\infty$ to $a/q$, divided by the fixed real period. Multiplication by a single positive integer gives integers $s_q(a)$ for all $a,q$. In fact all these cusps represent the cusp $0$ on $X_0(N)$ because $(q,N)=1$. The integral to $0$ is zero by $L(E,1)=0$. Subtracting this latter integration path therefore makes a closed integral cycle without changing its value. The modular parametrization and complex conjugation identify twice the real part on such a cycle with an integral real period up to a fixed rational differential factor. Fix that factor once. Conjugation gives $s_q(-a)=s_q(a)$.

There is a uniform elementary bound $|s_q(a)|\ll_E\log(2q)$. The continued fraction of a representative $0<a/q<1$ gives $O(\log(2q))$ consecutive unimodular Farey edges. By modularity their integrals belong, with signs and orientations, to the finite set of path integrals indexed by $\Gamma_0(N)\backslash{\rm SL}_2(\mathbf Z)$. This proves the bound including the endpoint edges.

Put $s_g=\sum_{a\mapsto g}s_q(a)$. For the primitive additive character $e_q(a)=\exp(2\pi i a/q)$ the Gauss element
$$
      \mathcal T_q=\sum_{a\in\mathbf F_q^\times} e_q(a)[a^{-1}]
                          \ \in\mathbf Z[\zeta_q][G_q]
$$
has augmentation $-1$. Its evaluation at $\chi$ is $\tau(\chi^{-1})$. Fourier expansion of the cusp integral (or its Abel limit) gives
$$
        \sum_{a}\chi^{-1}(a)s_q(a)
          =c\,\tau(\chi^{-1})L(E,\chi,1)/\Omega_E
          \qquad(\chi\ne1).
$$
Here $c$ is a fixed nonzero algebraic period factor; it is a unit above every sufficiently large study prime. The real part causes no change of the twist because $\chi(-1)=1$ and $f$ has real coefficients. The augmentation of the left side is zero as well. Indeed $\sum_{a=1}^{q-1}e_q(na)$ gives $q-1$ at multiples of $q$ and $-1$ elsewhere; equivalently the $T_q$ relation on the cusps gives a scalar multiple of $L(E,1)=0$. The original imprimitive norm-axis orbit likewise has zero augmentation. In the identity of characteristic-zero group rings there is consequently no correction on the trivial component. At a nontrivial norm character both conductor-prime Euler factors are ramified. The inverse convention on the left is accounted for by using $\sum_g s_g[g^{-1}]$.

Thus on every order-$p^j$ quotient of $G_q$, $p^j\parallel M$, this integral rational array is the projected original array multiplied by $c\mathcal T_q$, with a fixed inversion or change of Tate marking if required. The augmentation $-1$ makes $\mathcal T_q$ a unit of the integral local $p$-group algebra after extending coefficients to $\mathbf Z_p[\zeta_q]$. This identifies the entire local ideals and the truncated valuations of their first surviving coefficients. The full equality need only be tested in the characters of this quotient. This avoids any identification of the old prime-to-$p$ part of the two-sided ray with the larger group $G_q$.

Choose a generator and let
$$
           S_i(q)=\sum_{l=0}^{M-1}\binom li\,s_{\sigma^{-l}}\in\mathbf Z .
$$
At every sufficiently large $p^j\parallel M$ with $p\nmid\#E(\mathbf F_q)$, $S_0=0$, $p^j\mid S_1$, and $p^j\mid S_2,S_3$ if the original usual $p$-primary is infinite. Here one applies the arbitrary-conductor determinant comparison on the norm axis: it is the same unrestricted square presentation, projected along the norm instead of one coordinate, and both local Euler obstructions disappear at an admissible $q$. Appending a disjoint successful pencil if needed gives the integral multiplier just as in [the arbitrary-conductor calculation](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md). On the selected conductors of the [exact moment theorem](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md) one has $\min(j,v_p S_2)=\min(j,t_p)$, with the convention $t_p=\infty$ when the whole primary is infinite. Passing from $M$ to the $p$-power quotient costs no precision for $i=2,3$ since the binomial weights with indices congruent modulo $p^j$ agree modulo $p^j$ for $p>3$.

On this norm axis the cubic row gives no independent residue when $p>3$. The Fricke involution yields $s_q(a)=s_q(-(Na)^{-1})$, since the global sign of $E$ is $+1$. Indeed choose integers $c,d$ with $Nac+qd=1$. The matrix with rows $(q,-a)$ and $(Nc,d)$ is in $\Gamma_0(N)$. Composing it with $W_N$ sends the oriented path $(\infty,a/q)$ to $(-c/q,\infty)$, and $f$ has Fricke eigenvalue equal to the negative of its global sign. On the even quotient the minus sign inside $s_q$ disappears. Consequently $T(X)=\sum_l s_{\sigma^{-l}}X^l$ satisfies $T(X)=X^\nu T(X^{-1})$ in the cyclic group ring, with $\sigma^\nu=[N]$. At an odd $p^j\parallel M$, the linear term and $S_0=0$ give $S_1=0\bmod p^j$. For $p>3$ the cubic term gives
$$
                    2S_3\equiv(\nu-2) S_2\pmod{p^j}.
$$
Here $((1+Z)^{-1}-1)^2=Z^2-2Z^3\bmod Z^4$ and terms involving $S_1$ vanish. This derivation applies also to the smaller even quotient below. It does not impose such a relation between the two moments on a single-sided CM axis.

## Uniform removal of the inadmissible prime divisors

Fix a finite set of rational primes $S$ including the old and comparison exceptions. In the following claim $S$ may be enlarged by **any fixed** finite set. Write
$$
 A(q)=\prod_{\substack{p^j\parallel M,\ p\notin S\\p\nmid\#E(\mathbf F_q)}}p^j,
                      \qquad R(q)=M/A(q).
$$
On the split conductor primes $R(q)$ is tight: for every $\varepsilon>0$ there is $C=C(E,S,\varepsilon)$ such that
$$
               \overline{\rm dens}_{q\ {\rm split}}\{R(q)>C\}<\varepsilon .
$$
In particular, $R(q)\le C$ on a set of positive lower density, and $R(q)\le\omega(q)$ outside a set of relative density zero for every prescribed function $\omega(q)\to\infty$.

For the proof let $\pi=\psi_E(\mathfrak q)$, so $N\pi=q$ and $\#E(\mathbf F_q)=N(1-\pi)$. For $p>3$ dividing $q-1$, if also $p\mid N(1-\pi)$ then $\pi\equiv1\bmod p\mathcal O_K$. At inert $p$ the residue algebra is a field. At split $p$ one component is one and the product of the two is $q\equiv1$, so both are one. This identifies the excluded condition with full residual splitting. We bound the upper density of the $q$ for which it occurs at some $p>Y$ by $O_E(\sum_{p>Y}p^{-2})$.

Here are the uniformity details in that tail. For $Y<p\le(\log X)^2$, the prime ideal theorem of Siegel–Walfisz type for ray classes of the fixed field $K$, with modulus $p\mathcal O_K$ of norm at most $(\log X)^4$, gives the principal ray class its usual share with error $O_B(X(\log X)^{-B})$ for arbitrary $B$. The condition $\pi\equiv1\bmod p$ places $\mathfrak q$ in that principal ray class, whose fraction is at most $6/|(\mathcal O_K/p)^\times|\ll p^{-2}$. Sum the errors with $B>5$. For $p>(\log X)^2$ count even the composite lattice points $\pi=1+p\alpha$ with $|\pi|\le\sqrt X$. For each $p$ this costs $O(X/p^2+\sqrt X/p+1)$ and $p\le\sqrt X+1$ when $\pi\ne1$. The sum is $o(X/\log X)$. These are the same CM Frobenius and lattice conditions underlying [Cojocaru, §§2–3](https://www.alinacarmencojocaru.com/cojocaru-TAMS-2003.pdf); the small-modulus estimate is the prime-ideal case of the uniform [ray-class prime theorem](https://www.math.nsysu.edu.tw/~pjwong/stuff/automorphic-Siegel-Walfisz.pdf). This proves the stated density tail. For fixed $Y$, each $p\in S$ or $p\le Y$ has $v_p(q-1)$ bounded off an arbitrarily small density, by the prime number theorem for a fixed rational progression $q\equiv1\bmod p^a$ as $a$ is increased. This proves tightness, and then the assertion for divergent $\omega$ follows by first fixing $C$ and only afterwards taking $X$ large.

There is also a positive-density set with **no** discarded factor on the smaller rational norm quotient of order $m=(q-1)/6$. To see this, impose $q\equiv7\bmod36$, and $q\not\equiv1\bmod p$ for $p\in S$, $p>3$. These conditions have a nonempty ray class of $K$: use a unit residue of norm $7$ modulo $36$ (a generator of a prime over $7$ suffices), and residues of norm different from one by CRT at the other primes. When $7\in S$ its condition is only imposed modulo $7$ independently of the condition modulo $36$. Further refine the old residue to the fixed CM conductor. For any finite set of $p\notin S$ beyond those old moduli, the CM Frobenius $\pi=\epsilon_C(c)c$ modulo those $p$ runs over the independent full groups $(\mathcal O_K/p)^\times$ on this fixed old generator class. Indeed $\epsilon_C(c)$ is fixed there; CRT and the prime theorem in each fixed ray class give the assertion, and passage from generators to ideals divides by the same old unit orbit. Consequently avoiding $\pi=1$ at those $p$ has density within the old class equal to the product of $1-|(\mathcal O_K/p)^\times|^{-1}$. Its infinite product is strictly positive. The uniform tail just proved allows passage to all $p$. Primes of $K$ of residue degree two make zero contribution, so this yields positive lower density of rational split $q$. On this set every prime dividing $m$ is outside $S$ and admissible. Pushing the symbol to $\mathbf F_q^\times/\mu_6$ leaves every relevant $p$-quotient unchanged.

If only finitely many study primes have finite usual primary, include them in $S$. Then $A(q)\mid S_2(q),S_3(q)$ for every split $q$ under consideration. On a set of lower density as near one as desired the discarded multiplier is bounded independently of $q$. These conclusions employ globally integral modular symbols, so no primes of denominators in a growing field enter this statement. Determining that one of these divisibilities fails at infinitely many different primes requires further control of the actual integer moments. In the smaller quotient the corresponding two integer moments are even divisible by the **whole** $m$ on the positive-density set just constructed. The primes in that set are specified by the CM Frobenius and the fixed exceptional set.