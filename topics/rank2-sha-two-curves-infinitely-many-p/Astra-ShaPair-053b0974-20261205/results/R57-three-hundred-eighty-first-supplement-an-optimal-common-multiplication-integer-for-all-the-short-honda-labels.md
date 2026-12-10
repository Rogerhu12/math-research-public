# R57.381. A common multiplication integer of optimal leading size for all the short Honda labels

Here all logarithms are natural. For $X$ large there is one positive integer $m=m_X$ with every prime factor below $X$ and
$$
           \log m=(1/\log 2+o(1))\log X\log\log X                 \tag{1}
$$
with the following property. Apart from $O(X/(\log X)^3)$ primes $p\in[X,2X]$, **every** $v\in\mathbf F_p^\times$ has two positive representatives dividing $m$ which are distinct modulo $p^2$. The leading constant is best possible even for one $p$ of this size and one representative per class. The integer is independent of the two curves. All exceptional sets below can in fact be made $O_A(X/(\log X)^A)$ for an arbitrary fixed $A$ by changing one logarithmic cutoff.

In particular for both curves and all nonexceptional inert primes in the interval the two full averages of R380 may be formed from the **same torsion group**
$$
                    E_d[c_0 m]
$$
for a fixed $c_0$. The characteristic-zero sums, lifted with ordinary integer coefficients and omitting the specified nonzero residue factor $u^{-2}$, have a common positive denominator $C m^8$ and house $O_d(X^2 m^4)$. Thus both logarithmic costs are $O(\log X\log\log X)$, simultaneously, for the actual third Honda coefficient. The lifts need not be the same algebraic number at different $p$. In particular the directed Frobenius in R380 (5) is not averaged away.

## Initial divisors and collision energy


Set $L=\lceil\log X/\log 2\rceil$ and let $m_0$ be the product of the first $L$ primes. The elementary Chebyshev bounds, or the prime number theorem, give $\log m_0=(1+o(1))L\log L$: the last prime is $O(L\log L)$, and the product is at least $L!$. Let $\mu_0$ be uniform on the $2^L$ positive divisors of $m_0$. For $a=1,2$ and $p\in[X,2X]$, write $\mu_{0,a}$ for its distribution on $G_a=(\mathbf Z/p^a)^\times$. Write $E(\mu)=\sum_x\mu(x)^2$, the probability that two independent samples coincide. For each $p$, $E(\mu_{0,2})\le E(\mu_{0,1})$. Moreover
$$
          \sum_{X\le p\le 2X} E(\mu_{0,1}) \ll 1+\log\log X.
$$
The diagonal costs at most $2X/2^L$. Each distinct pair of divisors contributes to at most $\log m_0/\log X$ primes, by their nonzero difference. Consequently outside $O(X/(\log X)^3)$ primes both energies are bounded above by $(\log X)^5/X$.

## A simultaneous supply of multipliers

Let $Y=(\log X)^8$, and $H$ the number of primes through $Y$. Outside at most $X^{1/2+o(1)}$ primes of the interval, every nonprincipal character of $G_1$ or $G_2$ satisfies
$$
                  \left|\sum_{\ell\le Y\ {\rm prime}}\chi(\ell)\right|
                                \le H/2.                            \tag{2}
$$


For completeness, put $k=\lfloor4\log X/\log Y\rfloor$ and write the $k$-th power of the sum as $\sum_{n\le Y^k}b_n\chi(n)$. Unique factorization gives $0\le b_n\le k!$ and $\sum b_n=H^k$. For primitive characters of moduli $r=p,p^2$, the sum over these moduli and characters of the squared absolute value of this polynomial is at most
$$
                 O(X^4+Y^k)\sum_n b_n^2.                           \tag{3}
$$
Here are details of the sieve bound. Put $S(t)=\sum b_n e^{2\pi i nt}$. For each primitive character write its polynomial using the additive expansion with vector $\overline{\chi}(a)/\tau(\overline{\chi})$ against the samples $S(a/r)$, $a$ a unit. This is the primitive Gauss sum formula: changing variables proves it on units and for a nonunit the sum vanishes by a unit trivial on its reduced denominator but nontrivial under the character. Thus additive Parseval gives $|\tau|=\sqrt r$. The vectors are orthogonal with squared norm $\varphi(r)/r\le1$. The sum over those characters is bounded by the sum of squared samples. All reduced fractions from the listed moduli are spaced on the circle by at least $\Delta=(4X^2)^{-2}$. Bound each squared sample by the average of $|S|^2$ on its centered interval of length $\Delta$ plus the integral there of $2|SS'|$. Sum over the disjoint interiors; Parseval and Cauchy give (3), since $\|S'\|_2\le2\pi Y^k\|S\|_2$.


An imprimitive nonprincipal character in the question comes from modulus $p$, with the same samples. The number of exceptional primes for (2) is therefore
$$
     \ll X^4\,4^k k!/H^k = X^{1/2+o(1)}
$$
in the upper-bound sense: use $Y^k\le X^4$, $H\gg Y/\log Y$, and $\log(H/k)=(7+o(1))\log\log X$. No unproved distribution conjecture is needed.

## Obtaining two different lifts

Keep the primes passing both tests. Set $t=\lceil\log X/\sqrt{\log\log X}\rceil$. Independently choose $t$ primes $\ell_i\le Y$ uniformly, repetitions allowed. For the resulting fixed list multiply the $\mu_0$ sample by a uniform random subproduct of the list, with independent fair binary choices. Write $\mu_a$ for the induced distribution on $G_a$. Its support consists of divisors of $m_1=m_0\prod_i\ell_i$ reduced there. On a nonprincipal character the squared Fourier multiplier of one index, averaged over the choice of that prime, is
$$
 \mathbf E_\ell |(1+\chi(\ell))/2|^2
       =\tfrac12+\tfrac1{2H}\operatorname{Re}\sum_{\ell\le Y}\chi(\ell)
       \le 3/4 .
$$
Use Parseval on both finite groups. For $D_a=E(\mu_a)-1/|G_a|$ we have
$$
                  \mathbf E_{\rm list} D_a
              \le (3/4)^t (\log X)^5/X.
$$
Fix $\delta=\log(4/3)/4$. There is a single list for which, apart from $O(X(\log X)^5 e^{-2\delta t})$ further primes, **both** $D_a\le e^{-2\delta t}/X$: this follows by bounding the expected number of failures using Markov's inequality. The added exception is $o(X/(\log X)^A)$ for every fixed $A$.


For such a prime, classes with $\mu_1(v)<1/(2(p-1))$ number at most $4(p-1)^2D_1$. If another class has just one supported lift modulo $p^2$, it contributes at least $1/(4(p-1)^2)$ to $E(\mu_2)$. The fraction of classes lacking two lifts is thus at most
$$
        4(p-1)(D_1+D_2+1/(p(p-1)))\ll e^{-2\delta t}+1/X.
$$
This use of the second energy controls genuine distinct residues, irrespective of repetitions among integer subproducts.

Finally choose $R=\lceil 5\log X/(\delta t)\rceil$ independent uniform positive integers $b_j\le X/2$. Each is a unit at all primes under discussion. For fixed $p,v$, the $v/b_j$ have point probabilities at most $1/\lfloor X/2\rfloor$, so the probability of missing the two-lift set at all $R$ trials is at most $(e^{-\delta t})^R\le X^{-5}$ for large $X$. The union over all primes and classes has probability below one. Choose a successful list and take
$$
                     m=m_1\prod_{j=1}^R b_j.
$$
If $v/b_j$ has two lifts among divisors of $m_1$, multiplying them by $b_j$ preserves distinctness modulo $p^2$ and supplies the desired pair for $v$. Since $t\log Y+R\log X=O(\log X\sqrt{\log\log X})$, (1) follows. The existence proof uses no labels from an elliptic curve.


## Optimality and application

For the reverse estimate suppose $m$ supplies even one representative per nonzero class. Thus $\tau(m)\ge p-1$. We can suppose $\log m\le 2\log X\log\log X$, else the desired lower bound already holds. For fixed $0<\epsilon<1$, prime factors below $z=(\log X)^{1-\epsilon}$ contribute at most $z\log(1+\log_2 m)=o(\log X)$ to $\log\tau(m)$, where $\log_2 m=\log m/\log 2$. For larger primes, $\log(a+1)\le a\log 2$ at exponent $a$. Hence
$$
          \log(p-1)\le o(\log X)+(\log 2)\log m/\log z.
$$
Let $\epsilon\downarrow0$ to obtain the matching lower constant.

For the stated application, use R380 after (6) for each of the two scalar directions and every $v$. Lift the interpolation weights including the averaging constants by integers of absolute value at most $p$, and use R380 (5) and (7). There are $O(X)$ terms of house $O_d(m^4)$, proving the bounds in the introduction. If the original residual Tate–Shafarevich group is nonzero, R366 forces the indicated sum to reduce to zero at the chosen place. Its difference companion is still nonzero by the exact cubic values in R294. Even a common denominator of size (1) does not settle the required horizontal nonvanishing: there is no assertion that the vanishing sum is nonzero in characteristic zero, that all its conjugates reduce to zero at that same place, or that it is the same sum at successive study primes.
