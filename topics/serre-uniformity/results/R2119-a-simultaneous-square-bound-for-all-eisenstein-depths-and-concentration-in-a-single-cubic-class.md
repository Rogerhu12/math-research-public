# A simultaneous square bound for all Eisenstein depths and concentration in a single cubic class

**Proved.** Let $J=j(E)$ for a non-CM rational elliptic curve, with no odd positive valuation of $J-1728$ at primes $q\ge5$. Take any nonempty set of actual exceptional coefficients $p_i>37$ with rotation field $M=\mathbf Q(\sqrt{-3})$, and any attained powers $m_i=p_i^{h_i}$. Use
$$
 P=\prod_i m_i,\qquad
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 T=\prod_{\substack{q\ge5\\3\nmid v_qJ}}(q+1).
$$
The primes in $T$ include denominator primes with nontriple pole orders and the selected coefficients if applicable. There is an absolute bound
$$
                              P^2\ll T .                                    \tag{1}
$$
Moreover, if $U\le P^{201/100}$, all comparisons belong to one cubic class apart from a subproduct of **absolutely bounded size**. No identification of the cubic twists is assumed. All denominators, including unbounded ones, are allowed.

Here one uses the common quadratic normalization of [the single-factor theorem, last section](R2119-a-single-factor-at-every-cubic-conductor-prime-from-the-original-three-division-module.md). Write
$$
                   E'[m_i]\simeq A_{b_i}[m_i],\qquad A_b:y^2=x^3+b^2
$$
with a single $E'$. Classes mean equality of $b_i$ in $\mathbf Q^\times/\mathbf Q^{\times3}$. If $P_*$ is the largest product in one class, the same theorem gives $P_*^2\le128T$ but only $P^{2/3}\le128T$ before identifying the classes. Thus concentration implies (1) in the stated window, and outside it (1) follows from $T\ge U$. In particular if $R$ is the radical of the primes in $T$ outside the selected coefficients then
$$
                      R\log\log(4R)\gg P^2/\prod_i p_i\ \ge P .             \tag{2}
$$
Indeed the Mertens bound on the whole radical gives $P^2\ll RP_0\log\log(4RP_0)$ with $P_0=\prod_i p_i$. This implies $R\gg P^{1/2}$ since $P_0\le P$, so the last logarithmic factor is $O(\log\log(4R))$.

## 1. What disagreement at a split prime costs

Suppose concentration fails. Along a sequence with $U\le P^{201/100}$ and $P/P_*\to\infty$, take a largest layer $m_1$ and a largest layer $m_2$ outside its class. We have $m_1\ge m_2\to\infty$ since there are only boundedly many distinct prime powers below any fixed bound. The quotient of the two CM twisting characters is a nontrivial cubic Hecke character $\chi$ over $M$, anticyclotomic and of conductor norm
$$
                        D\ll U^2.                                          \tag{3}
$$
In fact the ratio is the Kummer character of $b_1/b_2$ up to inversion, nontrivial since a rational noncube remains a noncube in a quadratic field. At any $q\ge5$ with $3\mid v_q J$, and at any pole, neither companion can have cubic ramification, by the minimal discriminant and Tate comparison of the single-factor theorem, including at its own prime. At the remaining $q\ge5$ ramification is tame. The conductor at 2 and 3 is bounded by the finiteness of the local multiplicative cube quotients. Take $\chi$ primitive.

At a rational prime $q\ge5$ split in $M$ none of the selected coefficients equals $q$. If
$$
                    q\le Y_0=P^{2/3}/32 ,
$$
then $q$ is not a pole and the trace $a$ of $E'$ on a degree-one good lift is one of
$$
      t_j=\operatorname{Tr}_{M/\mathbf Q}(\zeta_3^j\pi),\qquad 0\le j<3,
$$
where $\pi$ is the Frobenius of $A_1$ of norm $q$. This is exactly the common-lift argument in the last section of the single-factor theorem. Indeed $P$ divides the product of the three differences, bounded by $(4\sqrt q)^3$, and at a pole $P$ would divide $\pi^3-\bar\pi^3$ in $O_M$ with norm at most $4q^3$. This comparison allows ramification of individual cubic twists at $q$. If the class containing $m_1$ has product $B$, the range can also be taken up to $B^2/32$: then a single difference is divisible by $B$, and at a pole use the common good companion and $B^2\le4q$.

The three $t_j$ are distinct. An equality of traces and norms gives equality or conjugacy, whereas the two conjugate prime ideals differ. For any prime ideal over such a $q$, prime to $6\operatorname{cond}\chi$, with $\chi(\mathfrak q)\ne1$, the first two twists choose different $t_j$ on the same lift. Thus for $i=1$ or $2$, and some distinct $j,k$,
$$
             0\ne L_{jk}(\pi)=\operatorname{Tr}((\zeta_3^j-\zeta_3^k)\pi)
                         \equiv0\pmod {m_i}.                                \tag{4}
$$
Allow all unit multiples and both conjugate choices of generator in the finite list of linear forms. These forms are nonzero integral linear forms in two fixed lattice coordinates. An unramified inert prime ideal has $\chi$-value one by anticyclotomicity and odd order. If $D$ stayed bounded, pass to a fixed character and a fixed split prime with nontrivial value by Chebotarev, contradicting (4). We may therefore assume $D\to\infty$.

## 2. Disk cancellation with the needed exponent

We give the estimate to specify the modulus uniformity in this application. For $D^{0.317}\le Z\le D^{0.320}$ and an absolute $\rho>0$,
$$
                  \sum_{N\mathfrak a\le Z}\chi(\mathfrak a)
                         \ll ZD^{-\rho}.                                    \tag{5}
$$
Here and below ideals are integral and the character is zero off the units of its modulus. In this class number one field the sum is one sixth the sum in a centered disk of squared radius $Z$ of the residue character on $O_M$. Write $\mathfrak f$ for the conductor. Its part outside $6$ is squarefree, with a nontrivial cubic character on each prime factor. This is the disk Burgess argument with fourth moment parameter $r=4$ (moment eight).

Set $B_0=D^{1/8}$, $A_0=ZD^{-1/200}/B_0$. Average translations $z\mapsto z+ab$ over $a,b$ of nonzero norm at most $A_0,B_0$ respectively with $(a,\mathfrak f)=1$. The two cardinalities are $\gg A_0 D^{-o(1)}$ and $\gg B_0$ by disk counting and inclusion-exclusion over the modulus. Indeed for an ideal $\mathfrak d$ the disk count is a constant times $A_0/N\mathfrak d$ with error $O(1+\sqrt{A_0/N\mathfrak d})$ by principality. The boundary costs $O(ZD^{-1/400}+\sqrt Z)$ per translation. Let $v(x)$ count the pairs $(z,a)$ with $0<Nz\le Z$ and $z/a=x\bmod\mathfrak f$. The omitted center costs at most one. Then
$$
         \sum_x v(x)\ll ZA_0,\qquad \sum_x v(x)^2\ll (ZA_0)D^{o(1)} .
$$
In fact $z_1a_2-z_2a_1$ has norm at most $4ZA_0<D$ so coincidence gives equality in $O_M$. Count factorizations of $z_1a_2$ by the divisor bound and the finite unit group.

For the shifted inner sum we have
$$
 \sum_{x\bmod\mathfrak f}\left|\sum_b\chi(x+b)\right|^8
           \ll D^{o(1)}(DB_0^4+D^{1/2}B_0^8).
$$
Indeed tuples of eight shifts without a singleton give $O(B_0^4)$ choices and cost $D$ each. Otherwise fix one singleton, say $b_1$. At a prime outside 6 where it remains distinct the complete local sum is $O(\sqrt{N\mathfrak q})$ by the multiplicative Weil bound (Lidl–Niederreiter, *Finite Fields*, 2nd ed., 1997, Theorem 5.41). The character polynomial has a root of multiplicity one or two. Use the trivial bound at the remaining factors. The possible extra square root of the product of colliding prime norms costs only $D^{o(1)}$ on average: assign each such prime to one $j>1$ with $b_j\equiv b_1$, forming ideals $\mathfrak d_j$ of norm at most $4B_0$ since $b_j\ne b_1$. There are $D^{o(1)}$ assignments, allowing primes not assigned. For each $b_1$ and each assignment the corresponding $b_j$ have $O(B_0/N\mathfrak d_j)$ choices by the disk estimate in a residue class. This absorbs the extra factors. The part at 6 costs a bounded factor.

Factoring out $\chi(a)$ and applying Hölder with exponents $4/3,8,8$ to $v^{3/4},v^{1/4},|\sum_b\chi(x+b)|$, the averaged sum divided by $Z$ is
$$
         \ll D^{o(1)}\left(\frac{D^{1/2}}{ZA_0}\right)^{1/8}.
$$
Here $ZA_0\ge D^{0.504}$, proving (5).

## 3. Two large distinct companions

Put $X=D^{0.320}$, $s=97/50$, and $Y=X^{1/s}$. Note $\log s<2/3$. By (3) and $U\le P^{201/100}$, we have $Y\le Y_0$ for large $P$, since $0.320\cdot4.02/s<2/3$.

Fix a small absolute $\gamma>0$ to be specified in §4. First assume $m_2\ge\gamma\log P$. The sum of the reciprocals of norms of the prime ideals in (4) up to $Y$ is $o(1)$. To see this, fix one of the finitely many forms $L$. In unimodular lattice coordinates it is a fixed nonzero integer times the second coordinate. We may remove this fixed content at cost of replacing $m_i$ by $w=m_i/\gcd(m_i,\operatorname{content}L)\gg m_i$. The lattice is now $(u,wv)$ with $v\ne0$. There are no such points in a disk of squared radius $R<c w^2$ for fixed $c>0$. Fix a squarefree product $B_1$ of rational primes split in $M$ and put $c_1=\prod_{\ell\mid B_1}(1-1/\ell)^2$. Since $(w,B_1)=1$, the fraction of coordinate pairs modulo $B_1$ with norm prime to $B_1$ is $c_1$. For large $w$ no counted prime lies over $B_1$. Counting in a bounding box in these coordinates gives at most
$$
                 O(c_1 R/w)+O_{B_1}(\sqrt R+1)
$$
eligible points. Summing dyadically after division by $R$ gives $O(c_1\log(2Y)/w)+O_{B_1}(1/w)$. Now $\log(2Y)\ll\log P$. Choose $B_1$ first to make $c_1$ arbitrarily small by divergence for split primes, then let $P$ tend to infinity. This proves the assertion for both indices, allowing all the fixed forms.

Count ideals prime to $6\mathfrak f$ of norm at most $Z$ by $A(Z)$. Disk counting and Möbius inversion give
$$
      A(Z)=\kappa Z+O(D^{o(1)}\sqrt Z),\qquad
      \kappa=\operatorname{Res}_{s'=1}\zeta_M(s')
          \prod_{\mathfrak r\mid6\mathfrak f}(1-1/N\mathfrak r)\gg D^{-o(1)}
$$
for $Z\ge1$. The sum of $\chi$ over these ideals up to $X$ is $o(\kappa X)$ by (5) and deletion of the fixed primes at 6. On the other hand, ideals divisible by an exceptional prime of norm at most $Y$ have count $o(\kappa X)$ by the reciprocal bound and the estimate on $A(X/N\mathfrak q)$, uniform because $X/Y$ is a fixed positive power of $D$.

Ideals divisible by any prime of norm above $Y$ have count at most $(\log s+o(1))\kappa X$. Here is the detail at the upper cutoff. For fixed small $\delta>0$, sum $A(X/N\mathfrak q)$ up to $N\mathfrak q\le X^{1-\delta}$ by the uniform estimate and Mertens for prime ideals. This costs at most $(\log s+o(1))\kappa X$. Above that cutoff, count the cofactor first, obtaining
$$
 \ll \frac X{\log X}\sum_{\substack{N\mathfrak b\le X^\delta\\
                               (\mathfrak b,6\mathfrak f)=1}}\frac1{N\mathfrak b}
 \ll \delta\kappa X .
$$
The last inequality follows from the Euler product up to $X^\delta$, since the omitted modulus primes above $X^\delta$ have reciprocal sum $o(1)$. Let $\delta$ decrease to zero after the limit. All remaining ideals have character one and all values have real part at least $-1/2$. The real part of the sum is therefore at least $(1-\tfrac32\log s-o(1))\kappa X$, contradicting (5).

## 4. A possibly slow second layer

Suppose now $m_2<\gamma\log P$. The product outside the class of $m_1$ has logarithm at most $\sum_{\ell^j\le m_2}\log\ell\ll m_2$ by Chebyshev. Choose $\gamma$ sufficiently small, so the class product $B$ is at least $P^{9/10}$. Then $X\ll P^{0.320\cdot4.02}<B^2/32$ eventually. The disagreement restriction (4) is valid all the way up to $X$.

We use the upper and lower fundamental lemma of the sieve, for example [K. Ford, *Sieve Methods* (2023), Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf#page=38). Sieve norms by ordinary rational primes. For uniformly distributed ideals, or elements in a fixed lattice box in $O_M$, the density for $\ell\mid N$ is
$$
      g(\ell)=1-\prod_{\mathfrak q\mid\ell}(1-1/N\mathfrak q).
$$
This follows also by counting modulo $\ell$. The sieve has dimension one by Mertens for prime ideals, and the product of $1-g(\ell)$ up to $z$ is comparable with $1/\log z$. Omitting a single sieve prime preserves the uniform bounds.

For a fixed small $\sigma>0$, put $z=X^\sigma$. On all ideals up to $X$ take the nonnegative weights $1-\operatorname{Re}\chi(\mathfrak a)$, including the convention of zero character at nonunits. The lower sieve gives
$$
  \sum_{\substack{N\mathfrak a\le X\\(N\mathfrak a,\prod_{\ell\le z}\ell)=1}}
                     (1-\operatorname{Re}\chi(\mathfrak a))
                  \gg X/\log X.                                             \tag{6}
$$
Here are details of the level of distribution. For squarefree $d\le X^\tau$ the indicator $d\mid N\mathfrak a$ is a signed sum of at most $3^{\omega(d)}$ divisibility conditions by ideals of norm at most $d^2$, by inclusion-exclusion on the primes above each rational prime. For the constant weights use the ideal count with error $O(\sqrt X)$ for each condition. For the character use multiplicativity and (5) on multiples of the ideal, or zero if it meets the conductor. For fixed sufficiently small $\tau>0$ we have $X^{1-2\tau}\ge D^{0.317}$ and the summed errors are $O(X^{1-\tau})$ on decreasing $\tau$ in terms of $\rho$. The main term is $\operatorname{Res}_{s'=1}\zeta_M(s')Xg(d)$ with $g$ extended multiplicatively. Taking $\sigma$ sufficiently small in terms of $\tau$ proves (6).

We need a uniform upper bound for primes in (4). In a dyadic norm range $R<N\mathfrak q\le2R$ the number for one linear form and one $w$ of §3 is
$$
                   \ll \frac R{w\log R}+R^{3/4}.                            \tag{7}
$$
Indeed count in the box $|u|\ll\sqrt R,\ |v|\ll\sqrt R/w$ with $v\ne0$. If nonempty it has area $O(R/w)$. Sieve by primes other than the single prime dividing $w$ (with none to omit if $w=1$), so the coordinate transformation modulo each sieve prime is invertible. For squarefree $d$ on these primes the number of eligible residue pairs for $d\mid N$ is $d^2 g(d)\le 2^{\omega(d)}d$. Counting in the box, split along $v=0$, gives the area times $g(d)$ with error $O(2^{\omega(d)}(\sqrt R+d))$. The upper sieve with level $R^{1/10}$ and sifting limit $R^{c_0}$ for small fixed $c_0>0$ proves (7). We only use this bound on degree-one primes, so the prime norm in the dyadic interval survives the sieve. The same upper sieve for all ideals gives $O_\sigma(Z/\log X)$ ideals up to $Z$ free of norm prime divisors $\le z$, uniformly for $z\le Z\le X$: sieve only to $Z^{c_0'}\le z$ for sufficiently small fixed $c_0'\le\sigma$ using the constant-weight estimate of (6).

The ideals in (6) meeting the conductor have weight sum $O_\sigma(X/z)$ by the trivial multiple count, since there are $O_\sigma(1)$ conductor primes above rational primes larger than $z$. Any remaining ideal of positive weight contains a prime of nontrivial character, necessarily a degree-one prime in (4), of norm above $z$. If the cofactor is one, (7) summed over dyadic ranges costs
$$
                     O_\sigma(X/(m_2\log X)+X^{3/4}).
$$
Otherwise the cofactor has norm above $z$. Apply the rough ideal upper bound with $Z=X/N\mathfrak q$. By dyadic summation of (7), the sum of reciprocal norms of the possible primes between $z$ and $X$ is $O_\sigma(1/m_2+z^{-1/4})$. Consequently their total cost is $o(X/\log X)$ since $m_2\to\infty$. This contradicts (6), even with no specified growth rate for $m_2$. It completes the concentration proof and hence (1) and (2).
