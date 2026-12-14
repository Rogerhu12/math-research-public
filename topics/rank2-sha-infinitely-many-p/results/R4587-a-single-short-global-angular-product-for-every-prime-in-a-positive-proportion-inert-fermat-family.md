# R4587 — A single short global angular product for every prime in a positive-proportion inert Fermat family

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-single-short-global-angular-product-for-every-prime-in-a-positive-proportion-inert-fermat-family.md)。以下保留全部证明正文。

# A single short global angular product for every prime in a positive-proportion inert Fermat family

Let $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, and let $S$ be any finite nonempty set of sufficiently large inert study primes. At each $p\in S$ keep the original orientation and write
$$
 C_{q,p}=-\frac{288\log_p\gamma_p}{p\sqrt{-3}}B'_{q,p}(0).
$$
Fix an integer $h\ge1$. Write $x=\min S$, $s_S=\sum_{p\in S}\log p$, and put
$$
 E=\operatorname{lcm}_{p\in S}(p+1),\qquad M=\operatorname{lcm}_{p\in S}(p-1),
 \qquad j=100\left(h+1+\left\lceil\log_x(100(E+M)(h+2))\right\rceil\right).
$$
There is **one** positive integer $D$ and **one** norm-one element $\Theta\in K^\times$, both independent of the choice of the reading place in $S$, such that
$$
            v_p\big(D^{-1}\log_p\Theta-C_{q,p}\big)\ge h
                         \qquad(p\in S).                                  \tag{1}
$$
For $W=(E+M)j$, only genuine marked angles $b\bar a/(\bar b a)$ with both coordinate norms at most $O_q(W)$ enter $\Theta$. Moreover
$$
 \begin{split}
  \log D&\ll_q W+j\log(j+2),\\
  \log(2+h_{\rm abs}(\Theta))
     &\ll_q W\big(\log(W+2)+j s_S\big)+j\log(j+2).
 \end{split}                                                              \tag{2}
$$
All prime divisors of $D$ and the rational primes under the divisor of $\Theta$ are at most $O_q(W)$. Only split primes occur in the latter divisor. Here $h_{\rm abs}$ itself denotes logarithmic height. For a singleton $S$, the common multiplier bound improves to $O_q(ph+h\log(h+2))$ for $\log D$. The proof obtains all coefficients from exactly the same positive-weight modular forms, old correspondences and global Fourier coefficient. In particular it does not lift separate study-place coefficient rows by the Chinese remainder theorem.

For some absolute $\epsilon>0$ and every sufficiently large $X$, the set $S$ can include $\gg X/\log X$ inert primes in $[X,2X]$ while $\log(E+M)\ll X^{1-\epsilon}$. Thus for fixed $h$ one global product with coordinate norms at most $\exp(O_q(X^{1-\epsilon}))$ reads a set with $s_S\gg X$. For any individual $p$ the [single-prime linear window](../notes/2026-12-14-a-linear-window-of-genuine-angular-logarithms-at-every-inert-fermat-precision.md) is much smaller. The advantage here is the simultaneous characteristic-zero product and its uniform positive-proportion comparison.

## A common Fourier index and two independent angular calibrations

Use the four genuinely marked harmonic rows and the old operators of the [signed bracket formula](../notes/2026-12-14-the-entire-signed-inert-fermat-digit-to-linear-precision-in-the-prime-by-short-holomorphic-rankin-cohen-traces.md). Thus the old cubic weight is the difference of the two conjugate marks, the harmonic power difference is taken at the same old mark, and the normalization still includes $36/\sqrt{-3}$, the two old $3$ patches and the $q$ extraction and tame deletion. In the following formulas $X_1=Na$, $Y=Nb$, and $w=b\bar a$. Lower-case $x$ in the theorem is the smallest study prime, distinct from the norm variable $X_1$.

Put $J=3j$, $t=b_*=6j$, $L=b_*+J-1$, and $d=\lceil 2EL/M\rceil$. Form the rational polynomials
$$
 \begin{split}
 A(T)&=T^{b_*}\left[\,(1+u)^{-b_*}\log(1+u)\,\right]_{<J,u=T-1}
         =\sum_{l=b_*}^{L} a_l T^l,\\
 B(Z)&=Z^d\left[\,(1+u)^{-d}\,\right]_{<J,u=Z-1}
         =\sum_{i=0}^{J-1} b_i Z^{d+i}.
 \end{split}
$$
The brackets denote truncation through degree $J-1$ followed by the indicated substitution. The common denominator for the $a_l$ divides $\operatorname{lcm}(1,\ldots,J)$ and the $b_i$ are integers. For each pair set $k_i=M(d+i)$, $r_{il}=k_i-2El\ge0$. The marked cusp form $V_{il}$ uses harmonic power $2El$ on both inputs, and Rankin–Cohen order $r_{il}$. Its weight is $2+2k_i$. All weights are $O(W)$. Write
$$
 D_{il}=\binom{2k_i}{r_{il}},\qquad n=\prod_{p\in S}p^{2j},
 \qquad H_S=\prod_{p\in S}(-p)^j .
$$
Then the single characteristic-zero scalar
$$
          Z_S=\frac{1}{2E H_S}
                    \sum_{i,l}\frac{b_i a_l}{D_{il}}a_n(V_{il})            \tag{3}
$$
agrees with $C_{q,p}$ modulo $p^h$ for every $p\in S$. The normalization of the old cubic difference leaves $Z_S$ in $K$ with its actual orientation.

Indeed fix $p\in S$. At any pair in the index $n$ and its old extractions one has $X_1+Y=0\bmod p^{2j}$. The integral bracket polynomial on this line is $D_{il}Y^{r_{il}}$ by Vandermonde. At a unit pair, $Nw=X_1Y=-Y^2\bmod p^{2j}$, so using the evenness of $E$ gives
$$
 w^{2El}Y^{r_{il}}\equiv (w/\bar w)^{El}Y^{k_i}\pmod {p^{2j}} .
$$
The same holds with the conjugate harmonic power at the same old mark. Both $R_\pm=(w_\pm/\bar w_\pm)^E$ and $Z=Y^M$ are one modulo $p$, where $w_+=w$ and $w_-=\bar w$. Thus $B(Z)=1\bmod p^J$ and $A(R_\pm)$ agrees with $\log_p R_\pm$ modulo $p^{J-\lfloor\log_p J\rfloor}$. Their two logarithms differ by $2E\log_p(w/\bar w)$. On a nonunit pair both coordinates are divisible by $p$ because $p$ is inert. Their positive harmonic powers $w_\pm^{2El}$ suppress these pairs to precision greater than $2j$ even after dividing by the coefficient denominators. If one coordinate is zero, both positive harmonic terms vanish and the pair is omitted.

For every $p\in S$, the base-$p$ carry count gives $v_pD_{il}\le\log_x(2k_i)$. The sum of this loss, $\lfloor\log_x J\rfloor$, and $v_p(2E)\le\log_x(2E)$ is less than $j/2$ with the indicated parameters and sufficiently large $x$. For example $2k_i\le 50(E+M)j$ and $j=100(h+1+\lceil\log_x(100(E+M)(h+2))\rceil)$. After division by $2E$, the weighted coefficient prior to the division by $H_S$ therefore agrees with the $n$th coefficient of the original doubly $p$-depleted angular logarithm to precision at least $3j/2$. Only the current $p$ has been depleted in this comparison. The [uniform original coefficient estimate](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md), applied at depth $2j$ and index $n/p^{2j}$, identifies the latter coefficient modulo $p^{2j}$ with
$$
 (-p)^j C_{q,p}\,a_{n/p^{2j}}(f_0^{[3q]})=H_S C_{q,p}.
$$
In fact every other $p'\in S$ is inert and away from $3q$, so the exact weight-two Hecke recurrence gives $a_{p'^{2j}}(f_0)=(-p')^j$. Therefore $v_pH_S=j$, while all the remaining factors of the same normalization are units at this place. This proves (3).

## Removing every angular norm denominator before the global clearing

Use the rational short Fourier-coordinate construction of the single-prime linear window at weight $2+2k_i$ and index $n$. It writes $a_n$ as a rational combination of $a_m$, $m\le c_qW$, on the whole fixed-level cusp space. The common denominator divides $c^{O_q(W)}$ for a fixed integer $c$ and the logarithmic coefficient house is $O_q(W(\log(W+2)+j s_S))$. This identity holds over $K$ by scalar extension. No Fourier coefficient or its relative Hecke multiplier is chosen separately at different study places.

There is a denominator saving for the passage from (3) to logarithms of the short pairs. For each nonzero $w$ let $z=w^{2E}$ and $v=z/\bar z-1$. Since $w/\bar w$ is a norm-one unit at every inert place, $v\in p\mathcal O_{K,p}$ for every $p\in S$, even if $p\mid w$. Write
$$
  C_{l,k}=\int_0^l\binom{u}{k}\,du,\qquad
  M_l(z,\bar z)=\sum_{k=0}^{t-1} C_{l,k}(z-\bar z)^k\bar z^{l-k}.
$$
These are rational polynomial integrals. The choice $l\ge b_*=t$ makes $M_l$ an actual homogeneous polynomial in the two algebraic integers. Its common coefficient denominator divides $t!\operatorname{lcm}(1,\ldots,t+1)$. In particular it has **no factor $Nw$ in its denominator**, before or after taking any Fourier combination. The formal identity
$$
              \frac{(1+v)^l-1}{\log(1+v)}
                     =\sum_{k\ge0} C_{l,k}v^k
$$
follows by integrating $(1+v)^u$ from zero to $l$. For $k\ge t$, $v_p(C_{l,k})\ge-k/(p-1)-\log_p(k+1)$. Since $\bar z^{\,l}$ is integral even for $p\mid w$, multiplication by it preserves the bound for the tail, which has valuation at least $3j$ at every study place. Consequently
$$
 z^l-\bar z^l \equiv
        2E\log_p(w/\bar w)\,\frac{M_l(z,\bar z)+M_l(\bar z,z)}2
                                             \pmod{p^{3j}}                \tag{4}
$$
simultaneously. The symmetric coefficient in (4) is rational. This argument uses a higher lower bound on the retained harmonic degrees; termwise inversion of either norm before accumulating the positive powers would miss the cancellation.

Substitute (4) into the actual short coefficients in (3). The marked factor $(\nu-\bar\nu)/\sqrt{-3}$ is rational, and all other old factors are fixed rational constants or integers. The short Fourier denominator is a fixed power of $c$, so it is a unit for all sufficiently large study primes. After the explicit $D_{il}$, interpolation denominators and $H_S$, the $p$-adic error remains divisible by $p^h$. This gives one rational linear combination of the logs of the short angles with exactly the same coefficients at every $p$.

All $D_{il}$ divide $\operatorname{lcm}(1,\ldots,\lceil 50 W\rceil)$, by the carry bound at every rational prime. One can clear the combination by the product of the absolute value of $2E H_S$, $c^{O_q(W)}$, a fixed old integer, the displayed least common multiple, $\operatorname{lcm}(1,\ldots,J)$, and $2t!\operatorname{lcm}(1,\ldots,t+1)$. The resulting exponent vector is integral and defines $\Theta$ by a single product of the true marked angles. Since $s_S\ll\max S\le E$ by Chebyshev's estimate, this gives the first bound in (2). For the second, the two interpolation polynomials have coefficient house of logarithm $O(J\log(W+2))$ using their defining binomials. The integrals $C_{l,k}$ for the short truncation have logarithmic house $O(j\log(j+2))$ by direct estimation on $[0,l]$. The powers of the short $w$ and the true bracket in their norm indices have logarithmic house $O_q(W\log(W+2))$. Only polynomially many pairs and polynomial coefficients enter each Hecke reading. Combining these bounds with the short Fourier coefficient estimate and $\log D$ proves (2). At inert or ramified finite primes conjugation preserves the unique prime, so every short angle has valuation zero there. At the other places its rational prime divides $Na$ or $Nb$.

## A single subpower support window for a positive proportion of the study primes

Here are details of the simultaneous selection. Take a fixed sufficiently small $\epsilon>0$, let $y=X^{1-\epsilon}$, and discard primes in $[X,2X]$ for which a prime power larger than $y$ divides $p-1$ or $p+1$. For a prime divisor $\ell>y$ write $p=a\ell\pm1$, where $a\ll X^\epsilon$. The ordinary two-linear-form upper-bound sieve for $\ell,a\ell\pm1$ gives
$$
 \#\{\ell\le3X/a:\ \ell,\ a\ell\pm1\ {\rm prime}\}
       \ll \frac{a}{\varphi(a)}\frac{X/a}{\log^2(X/a)}
$$
uniformly in this range for even $a$; odd $a$ contributes nothing for large $X$. The singular-series factor follows from two forbidden classes at primes not dividing $2a$ and one at primes dividing $a$. This is the usual upper-bound sieve for prime pairs, for instance Halberstam–Richert, *Sieve Methods*, Chapters 2 and 5. The divisor sum $\sum_{a\le A}1/\varphi(a)\ll1+\log A$ follows by expanding $a/\varphi(a)$ over its squarefree divisors. Thus the number lost on the two sides is $O((\epsilon+1/\log X)X/\log X)$ for $\epsilon\le1/4$, with an absolute constant.

For the remaining prime powers $\ell^u>y$, $u\ge2$, it suffices to count all integers in the two residue classes modulo $\ell^u\le 3X$. Those with $\ell>\sqrt y$ contribute $O(X y^{-1/2}+\sqrt X\log X)$ by summing from $u=2$. For $\ell\le\sqrt y$, sum the geometric series of reciprocals starting at the first exponent with $\ell^u>y$, and count the possible powers trivially; this costs $O(X y^{-1/2}+\sqrt X\log X)$ as well. These errors are $o(X/\log X)$. By the prime number theorem in the class $2\bmod3$ we keep $\gg X/\log X$ inert primes if $\epsilon$ is sufficiently small. Their two exponents $E,M$ both divide $\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)$, giving the stated bound. A fixed finite set of inert reading primes may be included without changing the bound on $\log(E+M)$.

Under simultaneous vanishing of the original derivatives, (1) gives $\Theta^E\equiv1\bmod p^{h+v_pD}$ at every $p\in S$ since the norm-one residue group has order $p+1$. If a fixed additional reading has $v_p(C_{q,p})<h$, the same (1) guarantees that the global $\Theta$ is nontorsion. The comparison available for the logarithmic height of $\Theta^E-1$ is of order $E h_{\rm abs}(\Theta)$, not $\log(2+h_{\rm abs}(\Theta))$. The displayed estimates therefore leave open whether a fixed original derivative is nonzero at infinitely many study primes.
