# A small normalized quadratic residue supplies split primes immediately past the square root

Let $-D$ be any negative fundamental discriminant, $\chi=(\frac{-D}{\cdot})$, $L=L(1,\chi)$, $z=D^{1/80}$, and
$$
 V(w)=\prod_{\ell<w}(1-1/\ell)(1-\chi(\ell)/\ell),\qquad
 R=L(\log D)V(z).
$$
**Theorem (proved).** Fix $0<\epsilon<1/2$. There is $c_\epsilon>0$ such that, if $R\le c_\epsilon$ and $D$ is sufficiently large, every $D^{1/2+\epsilon}\le X\le D$ satisfies
$$
 \#\{X<q\le2X:\ q\text{ prime},\ \chi(q)=1\}
       \gg_\epsilon LX V(z)=X D^{-o(1)}.                         \tag{1}
$$
The exponent notation on the right records a lower bound. Mertens' theorem gives $R\asymp L/\prod_{\ell<z}(1-\chi(\ell)/\ell)^{-1}$ with absolute comparison constants. In particular $L\log D\to0$ suffices for (1) at every fixed $\epsilon$.

Dunn, Kerr, Shparlinski and Zaharescu (2019 preprint), *Bilinear forms in Weyl sums for modular square roots and applications*, Theorem 1.5, treat prime $D\equiv3\bmod4$ under $L\ll(\log D)^{-10}$. The proof here sieves the full ideal-norm coefficients and retains their local densities on complementary factors. [Authors' paper](https://arxiv.org/pdf/1908.10143).

**Sieved norm estimates.** Write $a=1*\chi\ge0$. The Burgess hyperbola estimate gives, for fixed $\delta>0$, uniformly on $D^{1/4+\delta}\le y\le D^{50}$,
$$
            \sum_{n\le y}a(n)=Ly+O_\delta(yD^{-c(\delta)}).
$$
Use [the shorter-interval theorem, §1](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md). Siegel's bound gives $L\gg_\delta D^{-\delta}$ for every fixed $\delta>0$.

For squarefree $d$, the Euler multiplier selecting $d\mid n$ in the series of $a$ is
$$
          \prod_{\ell\mid d}
              ((1+\chi(\ell))\ell^{-s}-\chi(\ell)\ell^{-2s}).
$$
Its term of index $m$ has $d\mid m\mid d^2$, and the sum of the absolute coefficients is at most $3^{\omega(d)}$. It follows that the sequence $a(n)1_{Y<n\le2Y}$ has total over multiples of $d$ equal to $LYg(d)+r_d$ for
$$
  g(\ell)=(1+\chi(\ell))/\ell-\chi(\ell)/\ell^2,\qquad
  |r_d|\ll_\delta YD^{-c(\delta)}3^{\omega(d)}/d
$$
whenever $Y/d^2\ge D^{1/4+\delta}$ and $2Y\le D^{50}$. Thus the sum of the absolute remainder terms up to any permitted sieve level costs $O_\delta(YD^{-c(\delta)/2})$. Bounded fixed divisor-function powers multiplying the remainders cause only extra logarithms. The dimension-two sieve hypothesis follows from $1-g(\ell)\ge(1-1/\ell)^2$. For $D^{1/2}\le Y\le D^{50}/2$ take level $D^{1/12}$, so that $Y/d^2\ge D^{1/3}$. The lower and upper fundamental sieve bounds at $z=D^{1/80}$ give
$$
    \sum_{\substack{Y<n\le2Y\\p\mid n\Rightarrow p\ge z}} a(n)
                           \asymp LY V(z).                           \tag{2}
$$
Here $80/12$ exceeds the dimension-two lower beta-sieve threshold $4.84$. See Friedlander–Iwaniec, *Opera de Cribro* (2010), Theorem 11.13 and §11.19, as applied in §5.1 of the authors' paper above. All sieve errors are absorbed using $V(z)\gg(\log D)^{-2}$ and Siegel's bound. Changing the lower edge $D^{1/2}$ by a bounded factor has no effect.

We also require the corresponding upper bound for $D^{1/4+\epsilon/2}/2\le Y\le D^{50}/2$. Sieve instead to $z'=D^{\epsilon/200}$ at level $D^{\epsilon/10}$. The exponent left after dividing by the square of that level exceeds $1/4+\epsilon/4$ for sufficiently large $D$. Also
$$
              1\le V(z')/V(z)
                 \le\prod_{z'\le\ell<z}(1-1/\ell)^{-2}
                 \ll_\epsilon1 .
$$
Using the weaker roughness condition on the cofactor gives
$$
    \sum_{\substack{Y<n\le2Y\\p\mid n\Rightarrow p\ge z}}a(n)
                              \ll_\epsilon LY V(z).                  \tag{3}
$$

**Medium split primes.** Set $B=\sum_{z\le q\le\sqrt{2X},\,\chi(q)=1}1/q$. This is $O(1)$ by Mertens' theorem. Take $k=48$. Products of $k$ distinct such primes are $z$-rough and represented by ideals. Their norms are between $D^{48/80}$ and $(2D)^{24}$, so the upper bound in (2), summed reciprocally over $O(\log D)$ dyadic blocks, gives
$$
                     B^k\ll L V(z)\log D+O(z^{-1}) .                \tag{4}
$$
The fixed factor $k!$ accounts for all orderings, and repeated primes in the ordered expansion cost $O_k(z^{-1})$. Restricting the exponent range to a slightly larger dyadic cover keeps it above $D^{1/2}$ and below $D^{50}/2$.

**Removing composites.** In the lower sum (2) at $Y=X$ every composite $n$ has a prime factor $z\le q\le\sqrt{2X}$. A split factor satisfies $a(n)\le2a(n/q)$, including repeated divisors. Applying (3) at $Y=X/q$ bounds their total weight by $O_\epsilon(LX V(z) B)$. If $\chi(q)=-1$, the support of $a$ gives $q^2\mid n$. The total for these divisors is $O(X\log D/z)$, since $a(q^2m)\le3\tau(m)$. Ramified $q\ge z$ cost $O(X(\log D)^2/z)$ by the same trivial divisor estimate over the $O(\log D)$ ramified primes. All these last errors are $o(LX V(z))$. For sufficiently small $c_\epsilon$, (4) makes the split composite contribution less than half the lower bound (2). The remaining primes of nonzero weight have $\chi(q)=1$, apart from the $O(\log D)$ ramified primes. Each split prime has $a(q)=2$. This proves (1).

**Application to the original curve.** Use the enhanced modulus $P$ for any one original rotation field $K$ of class number $>1$, with arbitrary denominators, as in [the fixed-power result](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md). The last section of [the one-quarter common-value theorem](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) applies whenever a dyadic interval of full-exponent split prime counts exists at a fixed exponent strictly between $1/2$ and $2\lim\log_D P$. Its pole removal uses the actual attained product $P_0\ge\sqrt P$. Thus $R\to0$ implies $P\le D^{1/4+o(1)}$, including the doubled modulus for integral $j$. Conversely any sequence with $\liminf\log_D P>1/4$ satisfies $R\gg1$, with the lower constant depending on the exponent gap. In particular $L(1,\chi_K)\gg1/\log D$ on that sequence. No hypotheses on the ternary radical, the binary sign or the prime factorization of $D$ enter.
