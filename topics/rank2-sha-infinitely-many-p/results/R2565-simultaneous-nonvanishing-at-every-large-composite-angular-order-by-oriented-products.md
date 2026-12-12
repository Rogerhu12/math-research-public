# R2565 — Simultaneous nonvanishing at every large composite angular order by oriented products

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-simultaneous-nonvanishing-at-every-large-composite-angular-order-by-oriented-products.md)。以下保留全部证明正文。

# Simultaneous nonvanishing at every large composite angular order by oriented products

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\psi=\psi_E$ of type one and the normalization of the [prime-order angular moments](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md). Write $L_\chi=L_K(\psi\chi,1)$ and $c_0=2L^{(30)}(1,\varepsilon_K)>0$. A primitive $u\in\mathcal O_K$ has coprime integral basis coordinates.

The [squarefree angular inverse](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) already proves individual nonvanishing in this range, even without a conductor exceptional set, by an auxiliary polynomial. We use its orientation argument for products. The point here is the power-saving Fourier asymptotic **without that polynomial**, uniform over all exact composite orders and short frequencies outside one small exceptional set.

Fix $0<\epsilon<1/3$. There exists $\delta>0$ such that for every good split $q$ in $X<q\le 2X$ outside $O_\epsilon(X^{1-\delta})$ exceptions the following holds **simultaneously** for every
$$
                   d\mid(q-1)/6,\qquad d\ge X^{2/3+\epsilon}.
$$
On every orbit $\mathcal C$ over $K$ of exact order-$d$ ring class characters at $q$, and for every primitive $u$ prime to $30$ with $|u|\le X^\delta$,
$$
       \frac{1}{|\mathcal C|}\sum_{\chi\in\mathcal C} L_\chi\overline{\chi((u))}
             =c_0\frac{\psi((u))}{|u|^2}+O_\epsilon(X^{-\delta}).       \tag{1}
$$
In particular **every** such central value and the corresponding integral quaternionic period are nonzero. No condition on the largest prime factor of $d$ or on its square factors is imposed.

For example, on the relative density-one part of $\mathcal P_+$ of [the three-quarters estimate](../notes/2026-12-12-three-quarters-of-the-split-angular-modulus-with-trivial-entire-quadratic-selmer-components.md) this gives both exact orders $D_B(q)$ and $2D_B(q)$ on the very same orbit table. Indeed $D_B(q)$ is prime to six and $12\mid q-1$. This also works for all divisors of $D_B(q)$ obtained by removing a factor at most $q^{1/12-\eta}$ for fixed $0<\eta<1/12$, and their doubles.

## Exact order and the two possible orbits

The projection of ideals to the cyclic angular group uses $v/\bar v$ at one split place over $q$, modulo the cube roots of unity. All the characters tested kill $-1$ in that coordinate, since $d\mid(q-1)/6$. Thus they are trivial at the old prime over three (use the generator $\sqrt{-3}$), as well as the inert old primes. The two Gauss sums at $q$ have normalized product one. The sign and Mellin calculation of the prime-order formula therefore gives
$$
       L_\chi=2\sum_{(\mathfrak a,30q)=1}
          \frac{\psi(\mathfrak a)\chi(\mathfrak a)}{N\mathfrak a}
                    \exp(-cN\mathfrak a/q),\qquad c=2\pi/\sqrt{N_E}.
$$
The primitive direction of $u$ contributes the main term of (1) up to $O(X^{-1/2})$ by summing the rational multiples as in that calculation. On any other primitive direction $v$ modulo units the absolute weight, before the character multiplier, is
$$
                 \ll \log(2X)e^{-c'|v|^2/X}/|v| .
$$
We can truncate at $|v|\le \sqrt X\log X$ with negligible error.

Write a character of order dividing $d$ by its exponent $a\bmod d$ on a generator. For $3\nmid d$ the primitive exponents form a single orbit over $K$. For $3\mid d$ there are two, given by $a\equiv b\bmod3$, $b=1,2$. In the latter case insert $3^{-1}\sum_{j=0}^2 e^{2\pi i j(a-b)/3}$ in the sum. In either case use $\sum_{s\mid(a,d)}\mu(s)$ for primitivity. In the term $s\mid d$, summing over all multiples of $s$ imposes a single coset of the kernel of the order-$(d/s)$ projection, possibly translated by the exponent filter. In the split coordinate this means
$$
                  \frac{v\bar u}{\bar v u}\bmod\mathfrak q\ \in h H_m,
            \qquad m=(q-1)s/d,\quad |H_m|=m,\quad h^3\in H_m .       \tag{2}
$$
Indeed if the class has discrete logarithm $t$ on the full angular group the test is $t+jd/3\equiv0\bmod d/s$ when the filter is present. The absolute prefactor of each term after division by the orbit size is $\ll d/(s\varphi(d))\ll_\nu X^\nu/s$ for every $\nu>0$. When $d/s=1$ the same bound applies to the unrestricted sum. We always remove the diagonal **before** this inversion.

## An oriented product estimate for every coset

Take $M\le m<2M$, $Y\le |v|<2Y$ in dyadic ranges starting at one. Let $N$ count the off-diagonal primitive vectors in (2) in this shell, prime to $30q$. Put $W=N/Y$. Uniformly in the coset, for every $\nu>0$,
$$
       W\ll_\nu X^\nu\min\left(Y,\frac M Y,\
                        \frac{\sqrt M}Y+\frac{\sqrt M\,Y}{\sqrt X}\right).
                                                                       \tag{3}
$$
The first estimate is the disk count. For the second, each projective direction modulo $q$ defines an index-$q$ lattice containing $O(1+Y^2/q)$ primitive vectors of length at most $2Y$, using the second minimum as in the prime-order calculation. Here $Y^2/q\ll\log^2 X$.

For the third estimate choose one of the prime ideals above each split rational prime occurring in these vectors, independently with equal probabilities. Retain only vectors supported on the chosen primes. A primitive vector has no inert factors, no ramified prime by the exclusions and at most one of the two orientations over every split prime. The divisor bound on its norm gives retention probability $2^{-\omega(N_{K/\mathbf Q}v)}\gg_\nu X^{-\nu}$, so some choice retains $\gg_\nu N X^{-\nu}$ vectors. Every product of two retained vectors is still primitive. Each product has $O_\nu(X^\nu)$ ordered representations, by ideal factorization and the six units. The products have length at most $4Y^2$ and lie on at most $m$ projective directions, by multiplying the coset for $v/\bar v$ by itself. Applying the primitive lattice bound to this new disk gives
$$
                 N^2\ll_\nu X^{3\nu}M(1+Y^4/X).
$$
Renaming the small exponent proves (3). Selecting orientations is needed to apply the primitive count even when some directions have very small first minimum.

## A uniform estimate at the small end

Take $\delta=\epsilon/100$. For each fixed allowed $u$ and each $M,Y$, sum over primes $q$ the number of off-diagonal directions satisfying (2) for **some** $m\in[M,2M)$ and some allowed translate. The result is $O(M^2Y^2)$. Indeed for each such $v$ the fraction in (2) is not a root of unity in $K$. The sixth roots would force associates or the direction differing by $\sqrt{-3}$ times a rational number, excluded by primitivity and the prime over three. The prime $\mathfrak q$ must divide the nonzero product
$$
             \prod_{1\le j\le6M}\big((v\bar u)^j-(\bar v u)^j\big)
$$
whose log absolute norm is $O(M^2\log X)$. This bounds the count of possible rational primes per $v$ by $O(M^2)$. Taking the union over $u$ and dyadic intervals, outside $O(X^{1-6\delta})$ primes we have
$$
               W\ll X^{10\delta} M^2Y/X                               \tag{4}
$$
at once for every term. In fact the exception count before the union is $O(X^{1-10\delta})$ and there are $O(X^{2\delta}\log^2 X)$ choices.

Combine (3) and (4) with $\nu=\delta$. Apart from $O(X^{10\delta})$ as a multiplicative factor we now bound $W$ by
$$
 \min\left(Y\min(1,M^2/X),\ M/Y,\ \sqrt M/Y+\sqrt M\,Y/\sqrt X\right)
                       \ \le\ 2 M^{3/4} X^{-1/4}.
$$
For the first summand in the last entry take the geometric mean with $Y\min(1,M^2/X)$ and use $\min(1,M^2/X)\le M/\sqrt X$. For the second take the geometric mean with $M/Y$. This proves the inequality by subadditivity of truncation. Consequently
$$
        W/s\ll X^{10\delta}\left(\frac{((q-1)/d)^3}{X}\right)^{1/4}
                       s^{-1/4}\ll X^{10\delta-3\epsilon/4}s^{-1/4}.
$$
This absorbs the logarithms, $d/\varphi(d)$ and all divisor counts, proving (1).

At $u=1$ the main term is strictly positive. Equivariance of the algebraic CM values over $K$ gives nonvanishing throughout each orbit separately. Equivalently one can use the common marked evaluation on the conductor-$q$ division points. An automorphism fixing $K$ changes the primitive division label by a unit of the residue ring, translating the sum and multiplying the character evaluation by a nonzero scalar, while acting on the character coefficients. The two possible orbits have both been tested, so inversion causes no exception. The unaveraged split Waldspurger formula with the old types just checked gives the claimed integral period nonvanishing.

The estimate concerns complete primitive orders. In particular, nonvanishing at a large composite order need not imply a nonzero second binomial moment at a prime dividing that order.
