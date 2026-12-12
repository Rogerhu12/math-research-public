# The two largest prime factors of the discriminant and the quarter-power bound

Let $K$ vary through imaginary quadratic fields of fundamental discriminant $-D$, with $D\to\infty$. Write $Q_1\ge Q_2$ for the largest and second largest distinct odd prime factors of $D$, inserting 1 for a missing factor. Pass to a subsequence on which

$$
            \lambda_i=\lim\frac{\log Q_i}{\log D},\qquad
            b=\min\left\{\frac14,\ \max\left(\frac{\lambda_1}2,\lambda_2\right)\right\}.
$$

**Theorem (proved).** We use [positive logarithmic convolution](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md) and [the sharp common-ideal bound](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md).

1. If $b=0$, then for every $\epsilon>0$ there is a fixed $\delta>0$ such that some dyadic interval in $[D^{1/2+\delta},D^{1/2+\epsilon}]$ contains $T D^{-o(1)}$ split rational primes, where $T$ denotes its left endpoint.
2. If $b>0$, then some fixed $\delta>0$ gives the same prime count in a dyadic interval in $[D^{1/2+\delta},D^{1/2+b-\delta}]$.
3. In the actual enhanced product setting of §8 of the common-ideal bound, these respectively imply

$$
       P\le D^{1/4+o(1)}
       \qquad\text{or}\qquad
       P\le D^{1/4+b/2-\eta}
$$

for some fixed $\eta>0$ in the second case. In particular a sequence with $\log P/\log D\to\theta>1/4$ requires either $\lambda_1>4\theta-1$ or $\lambda_2>2\theta-1/2$. No assumption on the initial distribution of split primes enters these implications.

The character-sum input below is classical modulus differencing, as developed by S. W. Graham and C. J. Ringrose, *Lower bounds for least quadratic nonresidues* (1990), §4, and A. J. Irving, [*Estimates for character sums and Dirichlet $L$-functions to smooth moduli*](https://arxiv.org/pdf/1503.07156) (2015 preprint), §§3–4. Its purpose here is to identify the factor scales needed for the application. The quantitative estimates concern the character sums, not the constants in the final bound for $P$.

## 1. A quantitative character sum

Put $Z=\log D$. For large enough $D$ let

$$
 \frac{10^5}{\log Z}\le u\le a/4,\qquad a\le 1/4,\qquad
 Q_1\le D^{2a-u},\qquad Q_2\le D^{a-u}.
$$

For $\chi=\chi_{-D}$, every interval $I$ of length $X\ge D^a$ satisfies

$$
             \left|\sum_{n\in I}\chi(n)\right|
                     \le X D^{-c},\qquad
              c=\frac{u}{100}\,2^{-6/a}.                         \tag{1}
$$

One can take integral interval lengths and half-open intervals. Rounding changes only an absolute error.

Factor $D=d_0d_1\cdots d_k$ with relatively prime factors as follows. If $Q_1\ge D^u$ take $d_0=Q_1$. Otherwise accumulate odd primes until first crossing $D^u$, so $D^u\le d_0\le D^{2u}$. This is possible because the even part of $D$ divides eight. Thus $d_0$ is odd and squarefree, with

$$
      D^u\le d_0\le D^{2a-u}.
$$

Place every remaining prime-power block larger than $D^{a/4}$ in its own factor, treating the even part as a single block. Group the other blocks greedily until first reaching $D^{a/4}$ each time, with at most one smaller group left over. All these factors obey

$$
                 d_i\le D^{a-u},\qquad k\le 4/a+1.
$$

Write $\chi=\prod_{i=0}^k\chi_i$ accordingly. For $H=\lfloor D^{u/2}\rfloor$, apply $k$ successive van der Corput differences, the $i$-th along multiples of $d_i$ with positive shift index at most $H$. We recall the details to allow $k$ to vary. At stage $i-1$ the summand is

$$
     \prod_{S\subseteq\{1,\ldots,i-1\}}
          \prod_{j\in\{0,i,\ldots,k\}}
             \chi_j\left(n+\sum_{v\in S} d_v h_v\right).
$$

Let $B_{i-1}$ be the supremum of the absolute normalized interval sum at this stage over translates of the original interval of length $X$, keeping previous shifts fixed. Write the summand as $f(n)g(n)$ where $f$ collects the $j=i$ factors. Average the sum over the shifts $hd_i$, $1\le h\le H$. Boundary loss in normalized size is at most $2Hd_i/X$. Since $f$ is periodic modulo $d_i$, Cauchy–Schwarz removes it using $|f|\le1$. Expand the square of the average of $g(n+hd_i)$, bound diagonal terms trivially and translate each off-diagonal pair by its smaller shift. This gives, with an absolute constant $C$,

$$
            B_{i-1}^2\le C\left(D^{-u/2}
                        +\frac1H\sum_{h_i=1}^H B_i\right).
$$

All characters here are real. The supremum over translates avoids any dependence of later intervals on the discarded shifts. Averaging over all previous shifts and using Cauchy–Schwarz gives the same inequality for the means of $B_{i-1}$ and $B_i$.

At the last stage the remaining sum is a quadratic character modulo $d_0$ evaluated at

$$
        W(n)=\prod_{S\subseteq\{1,\ldots,k\}}
                     \left(n+\sum_{i\in S}d_i h_i\right).
$$

Call an odd prime $r\mid d_0$ bad if two shifts coincide modulo $r$. This means that at least one of the at most $3^k$ nonzero forms $\sum e_i d_i h_i$, $e_i\in\{-1,0,1\}$, vanishes modulo $r$. Let $B$ be the product of bad primes.

We use the following bounds on losses, valid for sufficiently large $D$:

$$
 \omega(d_0)\le 10aZ/\log Z,\qquad
 (2\cdot3^k)^{\omega(d_0)}\le D^{u/100},\qquad
 (2^k+2)^{\omega(d_0)}\le D^{u/100}.
$$

For the first, primes below $Z^{1/2}$ give at most $Z^{1/2}$ terms, and the rest give at most $2\log(d_0)/\log Z$. The other estimates follow from $k\le4/a+1$ and $u\log Z\ge10^5$.

For uniform independent $h_i$ in $[1,H]$, we claim

$$
                          \Pr(B>D^{u/8})\le D^{-u/16}.             \tag{2}
$$

A single bad prime $r>D^{u/8}$ costs at most $3^k(1/r+1/H)$ in probability, since one coefficient in each form is invertible. Sum over $r\mid d_0$. In the remaining case, some divisor $d\mid B$ lies between $D^{u/8}$ and $D^{u/4}$ by first crossing. Assign one nonzero form to each prime divisor of $d$. The resulting system has exactly $d^{k-1}$ solutions in $(\mathbf Z/d)^k$ by the Chinese remainder theorem. Its probability in the box is at most $(1+d/H)^k/d\le2^k/d$. Summing over all divisors and assignments costs at most $(2\cdot3^k)^{\omega(d_0)}$ possibilities. These bounds prove (2), with room to absorb fixed constants.

For a good prime $r\mid d_0$ the polynomial $W$ has distinct linear roots modulo $r$. The classical Weil bound for a quadratic character of a squarefree polynomial, also with a linear additive twist (compare Graham–Ringrose, Lemmas 4.2–4.3, and Irving, Lemma 4.2), therefore gives

$$
      \left|\sum_{z\bmod r}(W(z)/r)e_r(lz)\right|
                           \le(2^k+2)\sqrt r
$$

for every integer $l$, including $l\equiv0\bmod r$. Here $e_r(t)=\exp(2\pi i t/r)$. Use the trivial bound $r$ at bad primes. The Chinese remainder theorem and ordinary Fourier completion of an interval then give

$$
       B_k\ll \left(\frac1{d_0}+\frac{\log(2d_0)}{X}\right)
                 (2^k+2)^{\omega(d_0)}\sqrt{d_0 B}.
$$

Indeed full periods cost their complete sum and the residual interval costs at most $O(\log(2d_0))$ times the largest complete twisted sum by the geometric progression formula. Off (2) this is $\le D^{-u/3}$ for large $D$, by both size bounds on $d_0$ and $X\ge D^a$. Thus the mean of $B_k$ is $\le D^{-u/20}$. Iterating the inequalities for the means gives $B_0\ll D^{-(u/20)2^{-k}}$, with an absolute implied constant since the powers of $2C$ in the iteration sum to at most one. The assumed lower bound on $u$ makes $uZ2^{-6/a}$ tend to infinity, so this proves (1).

In particular, if $Q_1\le D^{C_0/\log\log D}$ for fixed $C_0$, take $u=10^5/\log Z$ and $a=(4\cdot10^5+C_0)/\log Z$. Then (1) gives a saving at least $\exp(-Z^{0.99})$ as a factor of $X$, starting at $D^a$. These constants are chosen only to make the growing number of differences harmless.

## 2. Passage to the logarithmic measures

For each fixed $\tau>b$ one has

$$
         A(x)=\sum_{n\le x}(1*\chi)(n)
                 =H_K x+O_\tau(x D^{-\kappa_\tau})
                    \quad(x\ge D^\tau),\qquad H_K=L(1,\chi),
                                                                    \tag{3}
$$

for some $\kappa_\tau>0$ along the given subsequence. For $b=1/4$ this is the Burgess input of the positive convolution theorem. Otherwise choose fixed $a\in(b,\min(\tau,1/4))$ and then fixed $u>0$ small enough for (1). Cut the character variable of the hyperbola at $D^a$. The short side contributes $x\sum_{n\le D^a}\chi(n)/n+O(D^a)$, and (1) gives $O(D^{-c}\log D+D^{-1})$ for the tail of the coefficient by partial summation to $D^2$ and periodicity thereafter. Summing (1) over the remaining variable on the long side gives $O(xD^{-c}\log D)$ for $x\le D^2$. For $x>D^2$ apply (1) when the inner upper limit is at most $D^2$, and periodicity at larger upper limits. There are at most $x/D^2$ larger ones and their unnormalized terminal sums are at most $D$. The subtracted lower sums cost $O(xD^{-c})$ in total. This proves (3).

When $b>0$, use the exact measures of the positive convolution theorem but with $L=b\log D$. By (3) and $H_K=D^{o(1)}$ in the two-sided sense from Siegel's lower bound, the ideal measure converges to Lebesgue measure on every fixed compact subinterval of $(1,\infty)$. All other inputs to the positive convolution theorem are unchanged. Apply its gap argument to the interval $(1/(2b),1/(2b)+1)$, whose left endpoint is above 1. Returning to ordinary norm exponents gives conclusion 2. For $b=0$ one may instead use any fixed $b'\in(0,\min(\epsilon,1/4))$ in this step, proving conclusion 1. In particular no quantitative shrinking version of Siegel's theorem is assumed.

For conclusion 3, if the limiting enhanced exponent exceeds $1/4$, the trace implication in §8 of the common-ideal bound excludes full-exponent counts in any fixed closed exponent interval strictly inside $(1/2,2\theta)$, where $\theta$ is the limiting enhanced exponent. In case 1 this is impossible by taking $\epsilon<2\theta-1/2$. In case 2 it forces $2\theta\le1/2+b-\delta$. Applying this on a subsequence giving the limsup proves the claimed strict saving. If $\theta>1/4$, the strict saving gives $\max(\lambda_1/2,\lambda_2)>2\theta-1/2$, as asserted.
