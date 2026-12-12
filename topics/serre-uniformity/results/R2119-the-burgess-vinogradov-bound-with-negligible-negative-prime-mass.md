# The Burgess and Vinogradov bound when short negative primes have negligible reciprocal mass

Let $X\to\infty$ and let $\psi$ run through nonprincipal primitive quadratic Dirichlet characters of conductor $D\le X^A$ for some fixed $A$. The character and conductor may also stay fixed. Let $u>0$. Suppose for every fixed $0<v<w<u$ that
$$
                     \sum_{\substack{X^v<q<X^w\\\psi(q)=-1}}
                                       \frac1q=o(1),                 \tag{1}
$$
where $q$ runs over primes.

**Lemma (proved).** One necessarily has
$$
                    \liminf\frac{\log D}{\log X}\ \ge\ 4\sqrt e\,u. \tag{2}
$$
Thus the usual Vinogradov exponent can be used in a sign argument which permits both a growing exceptional set of primes and arbitrary behaviour below every fixed power of $X$. We give the details of this application of [the logarithmic measure argument, §1](R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md) for a rational quadratic character.

## 1. The short support

Pass to a subsequence attaining the liminf and write $d=\lim\log_X D$. Put $L=\log X$, $\sigma=1+1/L$. The signed measures
$$
       \frac1{L(\sigma,\psi)}
                \sum_{n\ge1}\frac{\psi(n)}{n^\sigma}\,
                                 \delta_{\log_X n}
$$
give a vanishing limit against every smooth compactly supported test in $(d/4,\infty)$. Indeed $1/L(\sigma,\psi)\le\zeta(\sigma)=O(L)$. On the support, lengths $Y$ satisfy $Y\ge D^{1/4}X^\eta$ for some fixed $\eta>0$.
Thus the Burgess bound for cube-free modulus gives power cancellation. Explicitly with integer $k$ the relative bound up to $Y$ is
$$
                     \ll_{k,\epsilon}Y^{-1/k}
                           D^{(k+1)/(4k^2)+\epsilon} .
$$
For the bounded two-part one sums on progressions modulo eight, using shifted sums for the odd part, or periodicity for a bounded conductor. See the Burgess input of [the dihedral witness, §2](R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md). Take $k$ large compared with $A/\eta$ and $\epsilon$ small depending on $k,A,\eta$. Partial summation now gives the asserted vanishing.

## 2. The normalized transform

After further extraction the positive measures
$$
            \Delta_X=2\sum_{\psi(q)=-1}q^{-1}\delta_{\log_X q}
$$
converge vaguely away from zero to $\Delta$, with $0\le d\Delta\le2\,dt/t$ by the prime number theorem. The hypothesis gives support in $[u,\infty)$. The measures $d\Lambda=e^{-t}d\Delta$ are therefore finite in the limit. We have
$$
 \lim\frac{L(\sigma+ix/L,\psi)}{L(\sigma,\psi)}
       =\frac1{1+ix}
          \exp\left(-\int(e^{-ixt}-1)\,d\Lambda(t)\right).          \tag{3}
$$
In fact take the ratio with $\zeta(\sigma+ix/L)/\zeta(\sigma)$, which tends to $1/(1+ix)$. In the logarithm the prime powers of exponent at least two cost $O(|x|/L)$ by absolute summation of their first moments. Ramified primes have first moment $o(1)$ since $\sum_{q\mid D}(\log q)/q=o(L)$ by splitting at $L^2$.
The unramified negative primes give precisely the exponent in (3): the contribution from $t<\alpha$ is $O(|x|(\alpha+1/L))$, and the tail beyond $t>A_1>1$ costs $O(e^{-A_1})$, by partial summation. The transforms are bounded by a fixed polynomial in $1+|x|$ uniformly in $X$. Indeed the logarithm of the quotient with zeta is bounded in modulus using $2\min(2,|x|t)$ for each scaled oscillation at a prime, with weight $q^{-\sigma}$. Splitting at $1/(1+|x|)$ gives $O(1+\log(1+|x|))$ by the prime harmonic sum and the first-moment bound. The higher powers cost $O(1)$ here, and the normalized zeta transform has modulus at most one.

Thus Fourier inversion against smooth compact tests gives limiting density
$$
                    e^{\|\Lambda\|-t}
                 \sum_{j\ge0}\frac{(-1)^j}{j!}
                                  \Delta^{*j}([0,t])
$$
on the positive half-line. This follows by expanding the exponential of the finite measure in (3) and convolving with $e^{-t}dt$ on the half-line. If $d/4<\sqrt e\,u$, then throughout $(d/4,\sqrt e\,u)$ we have $\Delta([0,t])\le 2\max(0,\log(t/u))<1$ and no convolution power of order at least two contributes since $\sqrt e<2$. The displayed density is strictly positive there, contradicting §1. This proves (2).
