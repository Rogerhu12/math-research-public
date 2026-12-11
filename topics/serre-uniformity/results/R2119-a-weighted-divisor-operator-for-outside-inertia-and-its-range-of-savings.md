# A weighted divisor operator for outside inertia and its range of savings

**Proved.** In [the uniform outside-inertia estimate](R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md) and [the simultaneous conductor and radical bounds](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md) one can use the smaller factor
$$
               \eta=\exp\left(-c\sqrt{\frac{\log p}{\log\log p}}\right) \tag{1}
$$
for some absolute $c>0$. We give an operator inequality and a choice of weights. The norm of this particular operator on degrees at most a fixed power of $p$ is also bounded by $p^{o(1)}$. This identifies a limitation of seeking a power saving just by increasing the norm in this inequality.

## 1. Transfer to the squarefree divisor sum

Write $L=\log p$, $l=\log L$. Let $\mathcal P$ consist of primes $\ell\equiv1\bmod4$ in $[L,L^2]$, and let $\mathcal M$ consist of all squarefree $m\le p^{1/3}$ supported on $\mathcal P$, including one. Put
$$
           (Ra)_m=\sum_{f\mid m}
                       \frac{2^{\omega(m/f)}}{\sqrt{m/f}}\ a_f .
$$
Take a nonempty subset $\mathcal S\subseteq\mathcal M$ with $Y=\sum_{m\in\mathcal S}m$, and a nonnegative vector $a$ on $\mathcal M$ of Euclidean norm one. We claim that with $W$ the portion of $W_{\rm out}$ on primes outside $\mathcal P$,
$$
            W\frac{\sum_{m\in\mathcal S}\sqrt m\,(Ra)_m}{\sqrt Y}
                                         \ll H+p\log p .             \tag{2}
$$
Here $H=h(J)$, and the constants are absolute. For these indices $\psi(m)\asymp m$ and $\prod_{\ell\mid m}(1-1/\ell)\gg1$ since $\omega(m)\le L/(3l)$.

Use exactly the tests in §§2–3 of the uniform estimate, on all $m\in\mathcal S$, in each of the bounded number of inertia classes. Thus $|\mathcal T|\asymp p^2Y$ and $Y\le p^{2/3}$ up to an absolute constant. Keep only target degrees $f$ dividing at least one of these $m$ and with $a_f>0$. With $c_0$ a small absolute constant use weights
$$
                         b_f=\frac{c_0 p^2 a_f}{\sqrt{Yf}} .
$$
Indeed the sum of the retained $f$ is at most $\sum_{m\in\mathcal S}\sum_{f\mid m} f=\sum_{m\in\mathcal S}\psi(m)\ll Y$. By Cauchy–Schwarz,
$$
       \sum |Z_f| b_f\ll c_0 p^3,\qquad
       \sum |Z_f|(b_f+b_f^2)\ll p^3+p^5/Y .
$$
The first bound gives the budget in [the weighted jet inequality](R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line.md). Its right side is $O(p^3 H+p^4\log p)$, using $H\gg p$. In the subgroup sum (5) of the uniform estimate the lower bound for each matching basis and embedding is now
$$
   \sum_{f\mid m}2^{\omega(m/f)}
                   \prod_{\ell\mid f}(\ell-1)\,b_f
         \gg \frac{p^2}{\sqrt Y}\sqrt m\,(Ra)_m ,
$$
with omitted weights treated as zero. The same $p^2$ basis count and $1/(p+1)$ fraction of embeddings give (2) by summing over degrees and classes. The union of primes in $\mathcal P$ can have product far above $p$; only the individual degrees used and their divisors enter the argument.

## 2. A nonuniform choice of weights

We can use two disjoint sets $\mathcal P$ each satisfying
$$
                      \sum_{\ell\in\mathcal P}
                       \frac{1}{\ell\log\ell}\asymp \frac1l .
$$
For instance alternate the primes of the progression in increasing order in the interval. The estimate follows by partial summation of the prime number theorem in the fixed progression, and the difference of the alternating sums is bounded by the first term.

Set $u=c_1\sqrt{Ll}$ for a sufficiently small absolute constant $c_1>0$ and
$$
     \rho_\ell=\frac{u}{\sqrt\ell\log\ell},\qquad
     \rho(m)=\prod_{\ell\mid m}\rho_\ell,\qquad
     Z^2=\prod_{\ell\in\mathcal P}(1+\rho_\ell^2).
$$
On $\mathcal M$ normalize $\rho$ to a unit vector $a$. The normalizing denominator is at most $Z$. Since $\mathcal M$ is closed under divisors,
$$
              (Ra)_m\ \ge\ Z^{-1} \prod_{\ell\mid m}
                    (\rho_\ell+2/\sqrt\ell)=Z^{-1} b(m).
$$
We show that
$$
                  \sum_{m\in\mathcal M} b(m)^2
                         \gg Z^2\exp(c_2\sqrt{L/l}).                  \tag{3}
$$
In the unrestricted finite product of primes of $\mathcal P$ give a squarefree divisor probability proportional to $b(m)^2$. Its expected $\log m$ is at most
$$
  \sum_{\ell\in\mathcal P}(\rho_\ell+2/\sqrt\ell)^2\log\ell
       \le 2u^2\sum_{\ell\in\mathcal P}\frac1{\ell\log\ell}
                      +8\sum_{\ell\in\mathcal P}\frac{\log\ell}{\ell}
       \le L/6
$$
for small enough $c_1$ and large $p$, the last sum being $O(l)$ by partial summation. At least half the mass therefore remains below $p^{1/3}$. The logarithm of the unrestricted squared mass divided by $Z^2$ is
$$
 \sum_{\ell\in\mathcal P}\log\left(1+
      \frac{4\rho_\ell/\sqrt\ell+4/\ell}{1+\rho_\ell^2}\right)
       \gg u\sum_{\ell\in\mathcal P}\frac1{\ell\log\ell}
       \gg \sqrt{L/l},
$$
since $\max\rho_\ell=o(1)$. This proves (3).

To use an unweighted test set, group the $m\in\mathcal M$ by dyadic intervals for $b(m)/\sqrt m$. There are $O(L)$ possible groups because for large $p$ the quantity is between $1/m$ and $1$ by the individual factors. Take one group $\mathcal S$ carrying at least a constant times $1/L$ of (3). Within it,
$$
    \frac{\sum_{m\in\mathcal S}\sqrt m\,(Ra)_m}{\sqrt Y}
      \ \gg\ Z^{-1}\left(\sum_{m\in\mathcal S} b(m)^2\right)^{1/2}
      \ \gg\ L^{-1/2}\exp((c_2/2)\sqrt{L/l}).
$$
Insert in (2), use $p\ll H$, and absorb powers of $L$ by decreasing the constant in (1). Using the two disjoint sets covers every prime. The other conclusions follow by substitution in the simultaneous conductor and radical proof.

## 3. Limitation of this norm gain

For any squarefree divisor-closed index set up to $U$, Cauchy–Schwarz and interchange of summation give
$$
   \sum_m |(Ra)_m|^2\le
       \max_{m\le U}\tau(m)\ \sum_{d\le U}\frac{4^{\omega(d)}}d
                      \sum_f |a_f|^2 .
$$
The middle sum is at most $(1+\log U)^4$ by domination by the fourfold divisor function. Also $\tau(m)\ll_\epsilon m^\epsilon$ for every $\epsilon>0$, by comparing each prime power factor $e+1$ with $\ell^{\epsilon e}$ and retaining bounded factors at the finitely many small primes. Thus for $U=p^{O(1)}$ the operator norm is at most $p^{o(1)}$. The factor multiplying $W$ in (2) never exceeds that norm by Cauchy–Schwarz. This upper bound concerns only the stated transfer and does not limit other uses of the arithmetic data.
