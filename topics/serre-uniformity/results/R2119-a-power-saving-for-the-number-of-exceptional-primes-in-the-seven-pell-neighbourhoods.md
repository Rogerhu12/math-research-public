# A power saving for the number of exceptional primes in the seven Pell neighbourhoods

Use the assumptions of [the seven rows](R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md), with the actual nonsplit Cartan normalizer marking at four. Count pairs $(J,p)$, where $J$ is the invariant of a non-CM elliptic curve over $\mathbf Q$ and $167\le p\le X$ is an actual nonsplit-normalizer prime. Allow the elliptic curve and all three quadratic fields to vary, with $V\le100000$ as in that result.

**Theorem.** The total number of such pairs is
$$
                     \ll X^{15/16}(\log X)^4.                       \tag{1}
$$
In particular the set of coefficient primes realized by at least one such curve has relative density zero. The bound still permits individual arbitrarily large primes.

## 1. Many prime periods with the same cofactor

Work first with fixed positive squarefree $d>1,h$, a fixed $\alpha=u+v\sqrt d\in\mathbf Z[\sqrt d]$ of norm $-2$, and a fixed $\epsilon>1$ in the same ring of norm one. For $Z$ large, we show there is a single $c\le Z^{2/5}$ with
$$
 \gg_d \frac{Z}{c(\log Z)^2}
 \quad\text{distinct primes }\ell>Z^{3/5},\qquad
 q=1+c\ell\le Z\text{ prime},\quad q\equiv1\bmod 8d,\quad
 \operatorname{ord}_{\mathbf F_q^\times}(\epsilon^c)=\ell .            \tag{2}
$$
Either embedding at the split prime $q$ gives the same order. The threshold for $Z$ may depend on the fixed data.

Here are details of the prime estimate. Write $b=8d$. Weight the primes $q\le Z$ congruent to $1\bmod b$ by $\log(q-1)$ and expand this weight as $\sum_{\ell^a\mid q-1}\log\ell$ over prime powers. The prime number theorem in this progression gives total $(1+o(1)) Z/\varphi(b)$. Terms with $a\ge2$ have weight $o(Z)$ by convergence of $\sum_{\ell,a\ge2}\log\ell/\ell^a$ and the bound $Z/\ell^a$ for the number of multiples, since each fixed modulus contributes $o(Z)$. Primes dividing $b$ also contribute $o(Z)$.

For the remaining terms use the classical Bombieri–Vinogradov theorem (e.g. Davenport, *Multiplicative Number Theory*, chapter 28) up to $Y=Z^{1/2}(\log Z)^{-A}$ with $A$ sufficiently large. Indeed for the moduli $b\ell$ the sum of absolute prime-counting errors can be taken $O_b(Z/(\log Z)^3)$ before multiplication by $\log\ell$. Thus $\ell\le Y$ contributes at most
$$
 \frac{\operatorname{Li}(Z)}{\varphi(b)}
           \sum_{\ell\le Y}\frac{\log\ell}{\ell-1}+o(Z)
      =(1/2+o(1))Z/\varphi(b).
$$
For $Y<\ell\le Z^{3/5}$ the Brun–Titchmarsh inequality (Montgomery–Vaughan, *The large sieve*, 1973) gives an upper bound
$$
 \frac{2Z}{\varphi(b)}
    \sum_{Y<\ell\le Z^{3/5}}
        \frac{\log\ell}{(\ell-1)\log(Z/(b\ell))}
   =\big(2\log(5/4)+o(1)\big) Z/\varphi(b)
$$
by partial summation. Since $1/2+2\log(5/4)<1$, at least $\gg_b Z/\log Z$ distinct $q$ have a prime factor $\ell>Z^{3/5}$ in $q-1$.

For $c=(q-1)/\ell$, the only order to discard is one. Such $q$ divide the nonzero integer norm of $\epsilon^c-1$. The sum of the logarithms of the absolute norms for $c\le Z^{2/5}$ is $O_\epsilon(Z^{4/5})$. Discarding these primes and using $\sum_{c\le Z^{2/5}}1/c\ll\log Z$ proves (2).

## 2. A positive proportion of each period is excluded

Put
$$
 y=\alpha\epsilon^n,\qquad x=(y-2/y)/2,\qquad s=x-1,\quad
 J=[4s(4-s^3)]^3,\qquad Q(s)=s^2(s-1)^2-6s+9 .
$$
These $x,s,J$ are integers. Retain $|n|\le M$ only when for some actual exceptional $p>Z$ the Cartan quadratic field of a curve with this invariant has square class $[-3h Q(s)]$.

For any $q$ from (2) and $J\not\equiv0,1728\bmod q$, one can work with a good model at $q$. Indeed the model of coefficients $-3J/(J-1728),-2J/(J-1728)$ has unit discriminant there and is a quadratic twist of the given curve, leaving the projective representation and Cartan sign unchanged. If $-3h Q(s)$ is a nonsquare modulo $q$, the Frobenius lies outside the Cartan and has trace zero modulo $p$. Hasse's bound and $2\sqrt q<p$ force integer trace zero, so $J$ is supersingular modulo $q$.

Fix $0\le r<c$ and write $n=r+cm$. As $m$ ranges modulo $\ell$, the reduced $y$ traverses exactly once a coset of the order $\ell$ subgroup of $\mathbf F_q^\times$. It can alternatively be parametrized by $a z^c$ with $a=\alpha\epsilon^r$ and $z\in\mathbf F_q^\times$, each value taken $c$ times. The sum of the quadratic character of $-3hQ(s)$ over this coset is $O(\sqrt q)$ uniformly. Indeed
$$
              -3h z^{4c}Q\big((a z^c-2/(a z^c))/2-1\big)
$$
is a squarefree polynomial of degree $8c$ with nonzero constant coefficient for $q\nmid 6h$. The discriminant of $Q$ is $2^6 3^4$ and its resultant with $(s+1)^2+2$ is $81$. Thus its roots avoid the branch values of $y\mapsto x$, and $q\nmid c$. Apply the Weil bound for a quadratic character sum and divide by $c$.

The number of supersingular invariants in $\mathbf F_q$ is $O(\sqrt q\log q)$ by [the class number formula for the linear factors, Theorem 3](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/1931729/math0231.pdf#page=15) and the elementary bound $L(1,\chi)\ll\log q$ for the quadratic characters involved. The map $y\mapsto J$ has degree $24$, so at most $O(\sqrt q\log q)$ coset elements give these invariants or $0,1728$. There are also at most eight zeros of $Q$ on the coset. Since $\ell>Z^{3/5}$, the admissible $m$ occupy at most $3\ell/4$ residues for every prime in (2), once $Z$ is large enough.

## 3. The sieve in the exponent

Take $Z=M^{5/8}$ and fix the $c$ of (2). Let $S_r$ be the surviving integers $m$ for a given $r$. Translating their interval to begin at zero, form the exponential sum $T(\theta)$ with these translated frequencies. For each $\ell$ in (2), orthogonality and Cauchy–Schwarz on the occupied classes give
$$
              \sum_{a=1}^{\ell-1}|T(a/\ell)|^2\ge |S_r|^2/3 .
$$
The fractions in the combined sums are separated modulo one by at least $\delta=(c/Z)^2$. On the interval of length $\delta$ around each fraction the central value of $|T|^2$ is at most its average plus the integral of $2|TT'|$. Summing over disjoint intervals, Parseval and Cauchy–Schwarz bound the sum by
$$
                   \ll \big((Z/c)^2+1+M/c\big)|S_r|.
$$
Using (2) and summing over the $c$ choices of $r$ yields
$$
 \#\{n\text{ retained}\}\ll_d
              (Z+Mc/Z)(\log Z)^2\ll_d M^{5/8}(\log M)^2.           \tag{3}
$$
This part applies to any fixed data as above. It does not require the marking at four.

## 4. From exponents to all coefficient primes

For $P\le p<2P$ in the seven rows the [mixed-unit height bound](R2119-a-polynomial-upper-bound-for-all-seven-original-pell-neighbourhoods-by-mixed-siegel-units.md) gives $|n|\le M=C P^{3/2}(\log P)^2$ and $H=\log|J|\ll M$. For large $P$, $Z=M^{5/8}<P$, and the actual field is exactly the one used in §2.

At a single row and exponent the number of possible $p$ in this interval is bounded absolutely. To see this fix one elliptic curve $E$ over $\mathbf Q$ with this $J$. All twists have the same projective images. Over the common quadratic field $K$ the image at each counted $p$ centralizes a nonscalar $T_p$ on $E[p]$. For the product $b_0$ of these primes, quotient $A=E^2$ by the direct sum of the graphs of $T_p$, giving a $K$-isogeny of degree $b_0^2$. By [Gaudron–Rémond, as stated in Lombardo, Theorem 2.1](https://msp.org/ant/2015/9-10/ant-v9-n10-s.pdf#page=156), there is a $K$-isogeny back of degree at most $C_1(1+H)^{C_2}$ with absolute constants, since the stable Faltings height of $A$ is twice that of $E$ and is bounded above by $O(1+H)$ by the standard Faltings height and $j$-height comparison. Their composite is an integral two-by-two matrix since $E$ is non-CM. Each row $(a,b)$ satisfies $aI+bT_p=0\bmod p$, so all entries are divisible by $b_0$. The composite has degree at least $b_0^4$. Thus $b_0^2\le C_1(1+H)^{C_2}$, giving the assertion by taking logarithms.

Multiplying (3) by this constant and the number of rows bounds the dyadic count by $O(P^{15/16}(\log P)^{13/4})$. The bounded initial intervals have finitely many possibilities by the same height theorem. Dyadic summation gives (1).
